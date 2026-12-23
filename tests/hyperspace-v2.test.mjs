import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { buildCodeGraph, resolveImportSpecifier, scanSourceStructure } from '../plugins/conceptor/lib/callgraph.mjs';
import { checkStore } from '../plugins/conceptor/lib/check.mjs';
import { computeMeaningDiff, computeParallelCollision } from '../plugins/conceptor/lib/diff.mjs';
import { loadConceptorGraph } from '../plugins/conceptor/lib/graph.mjs';
import { handleHookPayload } from '../plugins/conceptor/lib/hook-runner.mjs';
import { computeStrike } from '../plugins/conceptor/lib/strike.mjs';
import { exportStudioHtml, startStudioServer } from '../plugins/conceptor/lib/studio.mjs';
import { computeXray } from '../plugins/conceptor/lib/xray.mjs';

const REPO_ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const CLI_PATH = resolve(REPO_ROOT, 'plugins', 'conceptor', 'bin', 'conceptor.mjs');

function git(cwd, args) {
  const res = spawnSync('git', args, { cwd, encoding: 'utf8', windowsHide: true, shell: false });
  assert.equal(res.status, 0, `git ${args.join(' ')} failed: ${res.stderr}`);
  return res.stdout.trim();
}

function makeHyperspaceFixture() {
  const dir = mkdtempSync(join(tmpdir(), 'conceptor-v2-'));
  mkdirSync(join(dir, '.conceptor', 'sources'), { recursive: true });
  mkdirSync(join(dir, '.conceptor', 'meaning', 'lenses'), { recursive: true });
  mkdirSync(join(dir, 'src', 'utils'), { recursive: true });
  mkdirSync(join(dir, 'tests'), { recursive: true });

  writeFileSync(
    join(dir, '.conceptor', 'sources', '2026-12-01.md'),
    [
      '# Decisions',
      '',
      '## Holds',
      '> Held tracks stay hidden from public view and skipped during playback.',
      '',
      '## Storage',
      '> Single-owner KV writes stay cheap while writes stay under 10 per turn.',
      '',
      '## Assessment',
      '> Assessment stays completely blind to challenge scores.',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'holds.md'),
    [
      '---',
      'id: holds',
      'kind: concept',
      'title: Held tracks stay private',
      'status: accepted',
      'conditions:',
      '  - id: public-hidden',
      '    text: Public exports omit tracks with an active hold.',
      '  - id: playback-skip',
      '    text: Playback scheduler skips held tracks.',
      'relations:',
      '  - { type: constrains, target: export-feed, status: accepted }',
      '---',
      'See [Holds](../sources/2026-12-01.md#holds).',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'export-feed.md'),
    [
      '---',
      'id: export-feed',
      'kind: concept',
      'title: Librarian JSONL export',
      'status: accepted',
      'conditions:',
      '  - id: jsonl-format',
      '    text: Export emits one JSON object per line.',
      'relations:',
      '  - { type: informs, target: public-website, status: accepted }',
      '---',
      'See [Holds](../sources/2026-12-01.md#holds).',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'public-website.md'),
    [
      '---',
      'id: public-website',
      'kind: concept',
      'title: Public request website',
      'status: accepted',
      'conditions:',
      '  - id: public-catalog',
      '    text: Listeners browse non-held tracks on the public catalog.',
      '---',
      'See [Holds](../sources/2026-12-01.md#holds).',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'storage-choice.md'),
    [
      '---',
      'id: storage-choice',
      'kind: concept',
      'title: Single-owner key-value storage',
      'status: accepted',
      'reopen_when:',
      '  - id: atomic-trade',
      '    text: Gameplay requires atomic multi-player item trades or more than 10 writes per turn.',
      'conditions:',
      '  - id: single-owner',
      '    text: Storage writes affect one owner per turn.',
      '---',
      'See [Storage](../sources/2026-12-01.md#storage).',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'contextual-learning.md'),
    [
      '---',
      'id: contextual-learning',
      'kind: concept',
      'title: Assessment is blind to challenge scores',
      'status: accepted',
      'conditions:',
      '  - id: challenge-blind',
      '    text: Ability estimation never reads challenge win/loss outcomes.',
      'relations:',
      '  - { type: forbids, target: challenge-scoring, status: accepted }',
      '---',
      'See [Assessment](../sources/2026-12-01.md#assessment).',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'challenge-scoring.md'),
    [
      '---',
      'id: challenge-scoring',
      'kind: concept',
      'title: Round challenge scoring',
      'status: accepted',
      'conditions:',
      '  - id: round-score',
      '    text: Game rounds track private win/loss scores.',
      '---',
      'See [Assessment](../sources/2026-12-01.md#assessment).',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'lenses', 'export-lens.md'),
    [
      '---',
      'id: export-lens',
      'kind: lens',
      'title: Export implementation',
      'status: accepted',
      'conditions: [holds#public-hidden, export-feed#jsonl-format]',
      'selectors:',
      '  - id: export-src',
      '    patterns: ["src/export.mjs"]',
      '---',
      'Export lens.',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'lenses', 'website-lens.md'),
    [
      '---',
      'id: website-lens',
      'kind: lens',
      'title: Public website',
      'status: accepted',
      'conditions: [public-website#public-catalog]',
      'selectors:',
      '  - id: web-src',
      '    patterns: ["src/website.mjs"]',
      '---',
      'Website lens.',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'lenses', 'playback-lens.md'),
    [
      '---',
      'id: playback-lens',
      'kind: lens',
      'title: Playback scheduler',
      'status: accepted',
      'conditions: [holds#playback-skip]',
      'selectors:',
      '  - id: player-src',
      '    patterns: ["src/player.mjs"]',
      '---',
      'Playback lens.',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'lenses', 'assessment-lens.md'),
    [
      '---',
      'id: assessment-lens',
      'kind: lens',
      'title: Ability estimator',
      'status: accepted',
      'conditions: [contextual-learning#challenge-blind]',
      'selectors:',
      '  - id: assess-src',
      '    patterns: ["src/assessment.mjs"]',
      '---',
      'Assessment lens.',
    ].join('\n'),
  );

  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'lenses', 'challenge-lens.md'),
    [
      '---',
      'id: challenge-lens',
      'kind: lens',
      'title: Challenge scoring',
      'status: accepted',
      'conditions: [challenge-scoring#round-score]',
      'selectors:',
      '  - id: challenge-src',
      '    patterns: ["src/challengeScore.mjs"]',
      '---',
      'Challenge lens.',
    ].join('\n'),
  );

  writeFileSync(join(dir, 'src', 'utils', 'format.mjs'), 'export function fmt(x) { return String(x); }\n');
  writeFileSync(join(dir, 'src', 'player.mjs'), 'import { fmt } from "./utils/format.mjs";\nexport function play(t) { return fmt(t); }\n');
  writeFileSync(join(dir, 'src', 'export.mjs'), 'export function runExport(tracks) { return tracks; }\n');
  writeFileSync(join(dir, 'src', 'website.mjs'), 'export function renderCatalog() { return "ok"; }\n');
  writeFileSync(join(dir, 'src', 'bridge.mjs'), 'export function passthrough(v) { return v; }\n');
  writeFileSync(join(dir, 'src', 'assessment.mjs'), 'import { passthrough } from "./bridge.mjs";\nexport function estimate(n) { return passthrough(n); }\n');
  writeFileSync(join(dir, 'src', 'challengeScore.mjs'), 'export function scoreRound() { return 100; }\n');
  writeFileSync(join(dir, 'src', 'legacyWorkaround.mjs'), 'export function oldHack() { return 42; }\n');

  writeFileSync(join(dir, 'tests', 'export.test.mjs'), 'import { runExport } from "../src/export.mjs";\nrunExport([]);\n');
  writeFileSync(join(dir, 'tests', 'website.test.mjs'), 'import { renderCatalog } from "../src/website.mjs";\nrenderCatalog();\n');
  writeFileSync(join(dir, 'tests', 'legacyWorkaround.test.mjs'), 'import { oldHack } from "../src/legacyWorkaround.mjs";\noldHack();\n');

  return dir;
}

test('callgraph strips comments before extracting imports and resolves TS/JS and Python modules', () => {
  const jsSource = [
    '// import "./forbidden.mjs";',
    '/* export { x } from "./also-commented.mjs"; */',
    'import { helper } from "./helper.js";',
    'export function run() { return helper(); }',
  ].join('\n');
  const scanned = scanSourceStructure(jsSource, '.ts');
  assert.deepEqual(scanned.imports, ['./helper.js']);
  assert.deepEqual(scanned.symbols, ['run']);

  const resolvedTs = resolveImportSpecifier('src/app.ts', './helper.js', ['src/app.ts', 'src/helper.ts']);
  assert.equal(resolvedTs, 'src/helper.ts');

  const pyScanned = scanSourceStructure('# import secret\nfrom app.core import engine\n', '.py');
  assert.deepEqual(pyScanned.imports, ['app.core']);
  const resolvedPy = resolveImportSpecifier('app/cli.py', 'app.core', ['app/cli.py', 'app/core.py']);
  assert.equal(resolvedPy, 'app/core.py');
});

test('xray keeps reachable utility helpers in derived while flagging test-only dead islands as barnacles', async () => {
  const dir = makeHyperspaceFixture();
  try {
    const graph = loadConceptorGraph(dir);
    const xray = await computeXray(graph);

    assert.ok(
      xray.derived.some((d) => d.file === 'src/utils/format.mjs' && d.kind === 'reachable-support'),
      'Reachable helper must stay in derived, not barnacles',
    );
    assert.equal(
      xray.barnacles.some((b) => b.file === 'src/utils/format.mjs'),
      false,
    );

    const island = xray.barnacles.find((b) => b.file === 'src/legacyWorkaround.mjs');
    assert.ok(island, 'Expected test-only island barnacle');
    assert.equal(island.kind, 'test-only-island');
    assert.deepEqual(island.keptAliveByTests, ['tests/legacyWorkaround.test.mjs']);

    const orphanTest = xray.barnacles.find((b) => b.file === 'tests/legacyWorkaround.test.mjs');
    assert.ok(orphanTest);
    assert.equal(orphanTest.kind, 'orphan-witness-test');
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('strike --preview handles replacement transplant, website retirement reopen, and far-field reopen_when tripwire', () => {
  const dir = makeHyperspaceFixture();
  try {
    const graph = loadConceptorGraph(dir);

    // Future A: Replace export-feed with live search -> vaporize export.mjs + test, transplant holds#public-hidden
    const futureA = computeStrike(graph, { prompt: 'Replace export-feed with live search' });
    assert.ok(futureA.retiredConceptIds.includes('export-feed'));
    assert.ok(futureA.vaporize.codeFiles.includes('src/export.mjs'));
    assert.ok(futureA.vaporize.testFiles.includes('tests/export.test.mjs'));
    assert.ok(futureA.transplants.some((t) => t.conceptId === 'holds' && t.target === 'live search'));

    // Future B: Scrap public-website, keep export-feed internal -> vaporize website, reopen export-feed
    const futureB = computeStrike(graph, { prompt: 'Scrap public-website, keep export-feed internal' });
    assert.ok(futureB.retiredConceptIds.includes('public-website'));
    assert.equal(futureB.retiredConceptIds.includes('export-feed'), false);
    assert.ok(futureB.vaporize.codeFiles.includes('src/website.mjs'));
    assert.ok(futureB.vaporize.testFiles.includes('tests/website.test.mjs'));
    assert.ok(futureB.reopened.some((r) => r.conceptId === 'export-feed'));

    // Storage tripwire: atomic multi-player item trades detonates storage-choice#atomic-trade
    const trip = computeStrike(graph, { prompt: 'Add atomic multi-player item trades' });
    assert.ok(trip.tripwires.some((tw) => tw.ref === 'storage-choice#atomic-trade'));
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('negative firewalls catch transitive forbids import in checkStore and block live edit in PreToolUse hook', () => {
  const dir = makeHyperspaceFixture();
  try {
    // Initially clean
    const cleanCheck = checkStore(loadConceptorGraph(dir));
    assert.equal(cleanCheck.ok, true, cleanCheck.errors.join('\n'));
    assert.equal(cleanCheck.firewallViolations.length, 0);

    // PreToolUse hook blocks direct forbidden import on both Claude/Codex and Antigravity
    const claudeBlock = handleHookPayload({
      hook_event_name: 'PreToolUse',
      session_id: 'fw-1',
      cwd: dir,
      tool_name: 'Edit',
      tool_input: {
        file_path: join(dir, 'src', 'assessment.mjs'),
        new_string: 'import { scoreRound } from "./challengeScore.mjs";\nexport const x = scoreRound();',
      },
    });
    assert.equal(claudeBlock.exitCode, 2);
    assert.match(claudeBlock.stderr, /forbidden coupling/i);

    const agyBlock = handleHookPayload({
      hookEventName: 'PreToolUse',
      conversationId: 'fw-agy-1',
      cwd: dir,
      toolCall: {
        name: 'edit_file',
        args: {
          Path: join(dir, 'src', 'assessment.mjs'),
          Replacement: 'import { scoreRound } from "./challengeScore.mjs";\n',
        },
      },
    });
    const agyObj = JSON.parse(agyBlock.stdout);
    assert.equal(agyObj.decision, 'deny');
    assert.match(agyObj.reason, /forbidden coupling/i);

    // Introduce 2-hop transitive breach: assessment -> bridge -> challengeScore
    writeFileSync(
      join(dir, 'src', 'bridge.mjs'),
      'import { scoreRound } from "./challengeScore.mjs";\nexport function passthrough(v) { return v + scoreRound(); }\n',
    );
    const badCheck = checkStore(loadConceptorGraph(dir));
    assert.equal(badCheck.ok, false);
    assert.equal(badCheck.firewallViolations.length, 1);
    assert.deepEqual(badCheck.firewallViolations[0].chain, [
      'src/assessment.mjs',
      'src/bridge.mjs',
      'src/challengeScore.mjs',
    ]);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('diff computes realization vs evolution and catches zero-conflict parallel worktree collisions', () => {
  const dir = makeHyperspaceFixture();
  try {
    git(dir, ['init']);
    git(dir, ['config', 'user.email', 'test@example.com']);
    git(dir, ['config', 'user.name', 'Test User']);
    git(dir, ['add', '.']);
    git(dir, ['commit', '-m', 'base']);
    const baseBranch = git(dir, ['rev-parse', '--abbrev-ref', 'HEAD']);

    // Branch A: pure code realization in player.mjs (0 meaning changes)
    git(dir, ['checkout', '-b', 'feat-realization']);
    writeFileSync(
      join(dir, 'src', 'player.mjs'),
      'import { fmt } from "./utils/format.mjs";\nexport function play(t) { return fmt(t).trim(); }\n',
    );
    git(dir, ['add', 'src/player.mjs']);
    git(dir, ['commit', '-m', 'trim output']);

    const realDiff = computeMeaningDiff(dir, { range: `${baseBranch}..feat-realization` });
    assert.equal(realDiff.verdict, 'realization');
    assert.equal(realDiff.evolved.length, 0);
    assert.equal(realDiff.broken.length, 0);

    // Parallel collision test: Branch A adds a benign helper link, Branch B wires bridge -> challengeScore
    // Neither branch alone breaches contextual-learning forbids challenge-scoring, and files are 100% disjoint!
    git(dir, ['checkout', baseBranch]);
    git(dir, ['checkout', '-b', 'wt-a']);
    writeFileSync(join(dir, 'src', 'extra.mjs'), 'import { passthrough } from "./bridge.mjs";\nexport const p = passthrough;\n');
    writeFileSync(
      join(dir, '.conceptor', 'meaning', 'holds.md'),
      readFileSync(join(dir, '.conceptor', 'meaning', 'holds.md'), 'utf8').replace(
        'Public exports omit tracks with an active hold.',
        'Public exports omit active holds and future scheduled holds.',
      ),
    );
    git(dir, ['add', '.']);
    git(dir, ['commit', '-m', 'wt-a']);

    git(dir, ['checkout', baseBranch]);
    git(dir, ['checkout', '-b', 'wt-b']);
    writeFileSync(
      join(dir, 'src', 'export.mjs'),
      'export function runExport(tracks) { return tracks.filter(Boolean); }\n',
    );
    git(dir, ['add', 'src/export.mjs']);
    git(dir, ['commit', '-m', 'wt-b']);

    const evoDiff = computeMeaningDiff(dir, { range: `${baseBranch}..wt-a` });
    assert.equal(evoDiff.verdict, 'evolution');
    assert.ok(evoDiff.evolved.some((e) => e.conceptId === 'holds'));

    const parallel = computeParallelCollision(dir, `${baseBranch}..wt-a`, `${baseBranch}..wt-b`);
    assert.equal(parallel.textualFileOverlap.length, 0);
    assert.equal(parallel.ok, false);
    assert.ok(parallel.collisions.some((c) => c.kind === 'premise-skew'));
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('studio serves live HTTP endpoints on 127.0.0.1 and CLI slice alias matches frustum', async () => {
  const dir = makeHyperspaceFixture();
  try {
    const frustumRes = spawnSync(process.execPath, [CLI_PATH, 'frustum', '--root', dir, '--prompt', 'export'], {
      encoding: 'utf8',
      windowsHide: true,
    });
    const sliceRes = spawnSync(process.execPath, [CLI_PATH, 'slice', '--root', dir, '--prompt', 'export'], {
      encoding: 'utf8',
      windowsHide: true,
    });
    assert.equal(frustumRes.status, 0);
    assert.equal(sliceRes.status, 0);
    assert.equal(sliceRes.stdout, frustumRes.stdout);

    const htmlOut = join(dir, 'studio.html');
    const exp = await exportStudioHtml(dir, htmlOut);
    assert.ok(existsSync(exp.outputPath));
    assert.ok(exp.nodeCount >= 6);
    const htmlContent = readFileSync(exp.outputPath, 'utf8');
    assert.match(htmlContent, /CONCEPTOR ORBITAL STUDIO/);
    assert.match(htmlContent, /contextual-learning/);

    const srv = await startStudioServer({ rootDir: dir, port: 0 });
    try {
      const rootRes = await fetch(`${srv.url}/`);
      assert.equal(rootRes.status, 200);
      const stateRes = await fetch(`${srv.url}/api/state`);
      assert.equal(stateRes.status, 200);
      const stateJson = await stateRes.json();
      assert.ok(Array.isArray(stateJson.nodes));
      const strikeRes = await fetch(`${srv.url}/api/strike?q=${encodeURIComponent('Scrap public-website')}`);
      assert.equal(strikeRes.status, 200);
      const strikeJson = await strikeRes.json();
      assert.ok(strikeJson.retiredConceptIds.includes('public-website'));
    } finally {
      await srv.close();
    }
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
