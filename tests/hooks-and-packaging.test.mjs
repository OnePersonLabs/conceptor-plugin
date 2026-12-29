import assert from 'node:assert/strict';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { extractToolTargetPaths, handleHookPayload } from '../plugins/conceptor/lib/hook-runner.mjs';

const REPO_ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const PLUGIN_ROOT = resolve(REPO_ROOT, 'plugins', 'conceptor');

function makeHookFixture() {
  const dir = mkdtempSync(join(tmpdir(), 'conceptor-hook-test-'));
  mkdirSync(join(dir, '.conceptor', 'sources'), { recursive: true });
  mkdirSync(join(dir, '.conceptor', 'meaning', 'lenses'), { recursive: true });
  mkdirSync(join(dir, '.conceptor', 'meaning', 'patterns'), { recursive: true });
  mkdirSync(join(dir, 'src'), { recursive: true });

  writeFileSync(join(dir, '.conceptor', 'sources', '2026-12-01.md'), '# Notes\n\n## Rule\n\n> Archive closed records. Never purge them.\n');
  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'archive.md'),
    [
      '---',
      'id: archive',
      'kind: concept',
      'title: Closed records are archived',
      'status: accepted',
      'terms:',
      '  ban:',
      '    - term: purge',
      '      reason: Closed records must stay recoverable.',
      '      scope: ["src/**"]',
      '      severity: block',
      'conditions:',
      '  - id: always-recoverable',
      '    text: A closed record can always be restored from the archive.',
      '---',
      'See [Rule](../sources/2026-12-01.md#rule).',
    ].join('\n'),
  );
  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'lenses', 'archive-lens.md'),
    [
      '---',
      'id: archive-lens',
      'kind: lens',
      'title: Archive UI',
      'status: accepted',
      'conditions: ["archive#always-recoverable"]',
      'selectors:',
      '  - id: src-files',
      '    patterns: ["src/*.ts"]',
      '---',
      'Maps archive code.',
    ].join('\n'),
  );
  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'patterns', 'archive-pattern.md'),
    [
      '---',
      'id: archive-pattern',
      'kind: pattern',
      'title: Offer restore beside archive',
      'status: accepted',
      'concepts: [archive]',
      'lens: archive-lens',
      'examples: ["Archive (restore any time)"]',
      'counterexamples: ["Purge now"]',
      'alternatives: ["Silent archive"]',
      '---',
      'Show the way back.',
    ].join('\n'),
  );
  writeFileSync(join(dir, 'src', 'session.ts'), 'export const mode = "archive";\n');
  return dir;
}

test('extractToolTargetPaths parses Codex apply_patch headers', () => {
  const patch = '*** Begin Patch\n*** Update File: src/session.ts\n@@\n-a\n+b\n*** Add File: src/new.ts\n+x\n*** End Patch';
  const paths = extractToolTargetPaths('apply_patch', { patch }, patch);
  assert.deepEqual(paths, ['src/session.ts', 'src/new.ts']);
});

test('hooks no-op cleanly in non-Conceptor directories', () => {
  const dir = mkdtempSync(join(tmpdir(), 'conceptor-empty-'));
  try {
    mkdirSync(join(dir, '.git'));
    const res = handleHookPayload({ hook_event_name: 'UserPromptSubmit', cwd: dir, prompt: 'hello' });
    assert.equal(res.stdout, '{}');
    assert.equal(res.exitCode, 0);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('Claude/Codex hooks enforce <=1400 char orientation, ban block, PostCompact reset, and 1-retry Stop breaker', () => {
  const dir = makeHookFixture();
  const sessionId = `sess-${Date.now()}`;
  try {
    const start = handleHookPayload({
      hook_event_name: 'UserPromptSubmit',
      session_id: sessionId,
      cwd: dir,
      prompt: 'Update session screen without a purge button',
    });
    const startObj = JSON.parse(start.stdout);
    const ctx = startObj.hookSpecificOutput.additionalContext;
    assert.ok(ctx.length <= 1400, `Orientation exceeded 1400 chars: ${ctx.length}`);
    assert.match(ctx, /<conceptor-inert-record>/);
    assert.match(ctx, /Ban warning/);

    // PreToolUse hard block on severity: block ban term
    const blocked = handleHookPayload({
      hook_event_name: 'PreToolUse',
      session_id: sessionId,
      cwd: dir,
      tool_name: 'Edit',
      tool_input: { file_path: join(dir, 'src', 'session.ts'), new_string: 'export const purgeMode = true;' },
    });
    assert.equal(blocked.exitCode, 2);
    assert.match(blocked.stderr, /Conceptor blocked banned term 'purge'/);

    // First Read injects Lens + Pattern; second Read is deduplicated; PostCompact resets markers
    const read1 = handleHookPayload({
      hook_event_name: 'PostToolUse',
      session_id: sessionId,
      cwd: dir,
      tool_name: 'Read',
      tool_input: { file_path: join(dir, 'src', 'session.ts') },
    });
    assert.match(JSON.parse(read1.stdout).hookSpecificOutput.additionalContext, /archive-lens/);
    const read2 = handleHookPayload({
      hook_event_name: 'PostToolUse',
      session_id: sessionId,
      cwd: dir,
      tool_name: 'Read',
      tool_input: { file_path: join(dir, 'src', 'session.ts') },
    });
    assert.equal(read2.stdout, '{}');

    handleHookPayload({ hook_event_name: 'PostCompact', session_id: sessionId, cwd: dir });
    const read3 = handleHookPayload({
      hook_event_name: 'PostToolUse',
      session_id: sessionId,
      cwd: dir,
      tool_name: 'Read',
      tool_input: { file_path: join(dir, 'src', 'session.ts') },
    });
    assert.match(JSON.parse(read3.stdout).hookSpecificOutput.additionalContext, /archive-lens/);

    // Stop hook no-ops when .conceptor/ was untouched
    const stopClean = handleHookPayload({ hook_event_name: 'Stop', session_id: sessionId, cwd: dir });
    assert.equal(stopClean.stdout, '{}');

    // Break a [[link]] inside .conceptor/meaning/ -> Stop blocks once, then yields on retry
    writeFileSync(
      join(dir, '.conceptor', 'meaning', 'archive.md'),
      readFileSync(join(dir, '.conceptor', 'meaning', 'archive.md'), 'utf8') + '\nBroken [[missing-target]].\n',
    );
    const stop1 = handleHookPayload({ hook_event_name: 'Stop', session_id: sessionId, cwd: dir });
    const stop1Obj = JSON.parse(stop1.stdout);
    assert.equal(stop1Obj.decision, 'block');
    assert.match(stop1Obj.reason, /NEVER invent or paraphrase/);

    const stop2 = handleHookPayload({ hook_event_name: 'Stop', session_id: sessionId, cwd: dir });
    assert.equal(stop2.stdout, '{}');

    handleHookPayload({ hook_event_name: 'SessionEnd', session_id: sessionId, cwd: dir });
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('Antigravity hooks use PreInvocation(0) orientation and drain PostToolUse queue on PreInvocation(>0)', () => {
  const dir = makeHookFixture();
  const convId = `agy-${Date.now()}`;
  try {
    const p0 = handleHookPayload({ hookEventName: 'PreInvocation', conversationId: convId, cwd: dir, invocationNum: 0 });
    const p0Obj = JSON.parse(p0.stdout);
    assert.ok(p0Obj.injectSteps[0].systemMessage.systemMessage.includes('<conceptor-inert-record>'));

    const post = handleHookPayload({
      hookEventName: 'PostToolUse',
      conversationId: convId,
      cwd: dir,
      toolCall: { name: 'read_file', args: { Path: join(dir, 'src', 'session.ts') } },
    });
    assert.equal(post.stdout, '{}');

    const p1 = handleHookPayload({ hookEventName: 'PreInvocation', conversationId: convId, cwd: dir, invocationNum: 1 });
    const p1Obj = JSON.parse(p1.stdout);
    assert.match(p1Obj.injectSteps[0].systemMessage.systemMessage, /archive-lens/);

    const p2 = handleHookPayload({ hookEventName: 'PreInvocation', conversationId: convId, cwd: dir, invocationNum: 2 });
    assert.equal(p2.stdout, '{}');
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('3-host plugin packaging contracts hold (no hooks/hooks.json, no shipped tests, valid manifests)', () => {
  assert.equal(existsSync(join(PLUGIN_ROOT, 'hooks', 'hooks.json')), false);
  const rootManifest = JSON.parse(readFileSync(join(PLUGIN_ROOT, 'plugin.json'), 'utf8'));
  const claudeManifest = JSON.parse(readFileSync(join(PLUGIN_ROOT, '.claude-plugin', 'plugin.json'), 'utf8'));
  const codexManifest = JSON.parse(readFileSync(join(PLUGIN_ROOT, '.codex-plugin', 'plugin.json'), 'utf8'));
  assert.equal(rootManifest.version, claudeManifest.version);
  assert.equal(claudeManifest.version, codexManifest.version);
  assert.equal(claudeManifest.hooks, './hooks/claude-hooks.json');
  assert.equal(codexManifest.hooks, './hooks/codex-hooks.json');

  const claudeHooks = JSON.parse(readFileSync(join(PLUGIN_ROOT, 'hooks', 'claude-hooks.json'), 'utf8'));
  for (const entries of Object.values(claudeHooks.hooks)) {
    for (const group of entries) {
      for (const h of group.hooks) {
        assert.ok(h.command.includes('${CLAUDE_PLUGIN_ROOT}'));
        assert.equal(h.commandWindows, undefined);
        assert.equal(h.additionalContextLimit, undefined);
      }
    }
  }

  const codexHooks = JSON.parse(readFileSync(join(PLUGIN_ROOT, 'hooks', 'codex-hooks.json'), 'utf8'));
  for (const entries of Object.values(codexHooks.hooks)) {
    for (const group of entries) {
      for (const h of group.hooks) {
        assert.ok(h.command.includes('${PLUGIN_ROOT}'));
        assert.ok(h.commandWindows.includes('${PLUGIN_ROOT}'));
      }
    }
  }

  function assertNoTests(dir) {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      const full = join(dir, entry.name);
      if (entry.isDirectory()) {
        assert.notEqual(entry.name.toLowerCase(), 'tests');
        assertNoTests(full);
      } else {
        assert.equal(/\.test\.mjs$/.test(entry.name), false, `Shipped test file: ${full}`);
      }
    }
  }
  assertNoTests(PLUGIN_ROOT);

  const expectedImplicit = {
    'recover-meaning': 'true',
    'judge-change': 'true',
    'plan-change': 'true',
    'apply-change': 'true',
    'reconcile-and-learn': 'true',
    'migrate-to-conceptor': 'false',
    'migrate-from-conceptor': 'false',
  };
  for (const [skillName, expected] of Object.entries(expectedImplicit)) {
    const skillDir = join(PLUGIN_ROOT, 'skills', skillName);
    assert.ok(existsSync(join(skillDir, 'SKILL.md')), `Missing SKILL.md for ${skillName}`);
    const openaiPath = join(skillDir, 'agents', 'openai.yaml');
    assert.ok(existsSync(openaiPath), `Missing agents/openai.yaml for ${skillName}`);
    const yaml = readFileSync(openaiPath, 'utf8');
    const actual = yaml.match(/allow_implicit_invocation:\s*(true|false)/)?.[1];
    assert.equal(actual, expected, `${skillName} allow_implicit_invocation mismatch`);
  }
});
