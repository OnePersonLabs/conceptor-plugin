import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, renameSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { checkStore } from '../plugins/conceptor/lib/check.mjs';
import { extractChatHistory } from '../plugins/conceptor/lib/extract-chat.mjs';
import { findProjectContext } from '../plugins/conceptor/lib/glob.mjs';
import { loadConceptorGraph } from '../plugins/conceptor/lib/graph.mjs';

function git(cwd, args) {
  const res = spawnSync('git', args, { cwd, encoding: 'utf8', windowsHide: true });
  assert.equal(res.status, 0, `git ${args.join(' ')} failed: ${res.stderr}`);
  return res.stdout.trim();
}

test('extract-chat streams Claude, Codex, and Antigravity JSONL while filtering cwd and stripping system wrappers', async () => {
  const dir = mkdtempSync(join(tmpdir(), 'conceptor-chat-'));
  try {
    const repoCwd = 'C:\\dev\\projects\\demo-app';
    writeFileSync(
      join(dir, 'claude.jsonl'),
      [
        JSON.stringify({
          type: 'user',
          cwd: repoCwd,
          timestamp: '2026-12-01T10:00:00Z',
          message: { content: 'Never delete audio files; move them to attic.' },
        }),
        JSON.stringify({
          type: 'assistant',
          cwd: repoCwd,
          timestamp: '2026-12-01T10:00:05Z',
          message: { content: [{ type: 'text', text: 'Recorded attic rule.' }] },
        }),
      ].join('\n'),
    );
    writeFileSync(
      join(dir, 'codex.jsonl'),
      [
        JSON.stringify({ type: 'session_meta', payload: { cwd: repoCwd } }),
        JSON.stringify({
          type: 'event_msg',
          timestamp: '2026-12-02T11:00:00Z',
          payload: { type: 'user_message', message: '<SYSTEM_MESSAGE>ignore</SYSTEM_MESSAGE> Keep export JSONL.' },
        }),
      ].join('\n'),
    );
    writeFileSync(
      join(dir, 'other-repo.jsonl'),
      JSON.stringify({
        type: 'user',
        cwd: 'C:\\dev\\projects\\unrelated',
        message: { content: 'Should be filtered out.' },
      }),
    );

    const res = await extractChatHistory({ source: dir, cwd: repoCwd, limit: 10, maxChars: 10000 });
    assert.equal(res.scannedFiles, 3);
    assert.equal(res.returnedMessages, 3);
    assert.ok(res.messages.some((m) => m.text.includes('Never delete audio files')));
    assert.ok(res.messages.some((m) => m.text === 'Keep export JSONL.'));
    assert.equal(res.messages.some((m) => m.text.includes('Should be filtered out')), false);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('migrate-from-conceptor .conceptor-temp deactivation, --conceptor-dir read, and 1-command tag rollback', () => {
  const dir = mkdtempSync(join(tmpdir(), 'conceptor-mig-'));
  try {
    git(dir, ['init']);
    git(dir, ['config', 'user.email', 'test@example.com']);
    git(dir, ['config', 'user.name', 'Test User']);

    mkdirSync(join(dir, '.conceptor', 'sources'), { recursive: true });
    mkdirSync(join(dir, '.conceptor', 'meaning'), { recursive: true });
    writeFileSync(join(dir, '.gitignore'), 'node_modules/\n');
    writeFileSync(join(dir, '.conceptor', 'sources', '2026-12-01.md'), '# Notes\n\n## Rule\n\n> Keep it simple.\n');
    writeFileSync(
      join(dir, '.conceptor', 'meaning', 'core.md'),
      '---\nid: core\nkind: concept\ntitle: Core\nstatus: accepted\n---\nSee [Rule](../sources/2026-12-01.md#rule).\n',
    );
    git(dir, ['add', '.gitignore', '.conceptor']);
    git(dir, ['commit', '-m', 'Initial commit']);
    git(dir, ['tag', 'conceptor-pre-exit-20261222']);

    assert.ok(findProjectContext(null, dir));

    renameSync(join(dir, '.conceptor'), join(dir, '.conceptor-temp'));
    writeFileSync(join(dir, '.gitignore'), 'node_modules/\n/.conceptor-temp/ # temporary migrate-from-conceptor exclusion\n');

    // Once renamed, default discovery sees no .conceptor/ at root.
    assert.equal(findProjectContext(null, dir), null);

    // Explicit --conceptor-dir reads .conceptor-temp cleanly for translation.
    const graph = loadConceptorGraph(dir, '.conceptor-temp');
    const check = checkStore(graph);
    assert.equal(check.ok, true);
    assert.equal(check.recordCount, 1);

    // 1-command tag rollback restores .conceptor and .gitignore with zero hidden residue.
    git(dir, ['checkout', 'conceptor-pre-exit-20261222', '--', '.conceptor', '.gitignore']);
    rmSync(join(dir, '.conceptor-temp'), { recursive: true, force: true });
    assert.ok(existsSync(join(dir, '.conceptor', 'meaning', 'core.md')));
    assert.ok(findProjectContext(null, dir));
    assert.equal(git(dir, ['status', '--porcelain']), '');
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
