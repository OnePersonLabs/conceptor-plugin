import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { checkStore, runLensCheckCommand } from '../plugins/conceptor/lib/check.mjs';
import { computeFrustum } from '../plugins/conceptor/lib/frustum.mjs';
import { loadConceptorGraph } from '../plugins/conceptor/lib/graph.mjs';
import { computeHorizon, formatHorizonMarkdown } from '../plugins/conceptor/lib/horizon.mjs';

test('Git discovery distinguishes changed export paths, clean status and an unavailable scan', (t) => {
  const dir = makeFixtureRepo();
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const graph = loadConceptorGraph(dir);
  const slice = () => computeFrustum(graph, { gitDiff: true });
  assert.match(slice().text, /Git change scan unavailable/);
  const git = (...args) => execFileSync('git', args, { cwd: dir, windowsHide: true });
  git('init', '-q');
  git('add', 'src/export.mjs');
  git('-c', 'user.name=Fixture', '-c', 'user.email=test@example.org', 'commit', '--no-gpg-sign', '-qm', 'base');
  assert.equal(slice().gitDiffUnavailable, false);
  assert.deepEqual(slice().matchedLensIds, []);
  writeFileSync(join(dir, 'src', 'export.mjs'), 'export const visible = true;');
  assert.deepEqual(slice().matchedLensIds, ['export-lens']);
  assert.ok(slice().focalIds.includes('holds'));
});

function makeFixtureRepo() {
  const dir = mkdtempSync(join(tmpdir(), 'conceptor-test-'));
  mkdirSync(join(dir, '.conceptor', 'sources'), { recursive: true });
  mkdirSync(join(dir, '.conceptor', 'meaning', 'lenses'), { recursive: true });
  mkdirSync(join(dir, '.conceptor', 'meaning', 'patterns'), { recursive: true });
  mkdirSync(join(dir, 'src'), { recursive: true });

  writeFileSync(
    join(dir, '.conceptor', 'sources', '2026-12-01-rules.md'),
    '# Rules\n\n## Hold Rule\n\n> Held tracks stay out of public view.\n\n## Storage\n\n> Use simple key-value storage while writes stay under 10 per turn.\n',
  );
  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'holds.md'),
    [
      '---',
      'id: holds',
      'kind: concept',
      'title: Held tracks stay private',
      'status: accepted',
      'terms:',
      '  aliases: [track-hold]',
      '  ban:',
      '    - term: drill',
      '      reason: Avoid graded drill routines.',
      '      scope: ["src/**"]',
      '      severity: block',
      '    - term: legacy-hack',
      '      reason: Prefer clean replacement.',
      '      severity: warn',
      'conditions:',
      '  - id: public-hidden',
      '    text: Public exports omit tracks with an active hold.',
      'relations:',
      '  - { type: constrains, target: export-feed, status: accepted }',
      '---',
      'See [Hold Rule](../sources/2026-12-01-rules.md#hold-rule) and [[export-feed]].',
    ].join('\n'),
  );
  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'export-feed.md'),
    [
      '---',
      'id: export-feed',
      'kind: concept',
      'title: Public station export',
      'status: accepted',
      'conditions:',
      '  - id: jsonl-default',
      '    text: Export emits one JSON object per line.',
      'relations:',
      '  - { type: requires, target: storage-choice, status: accepted }',
      '---',
      '## Format Details',
      'See [Hold Rule](../sources/2026-12-01-rules.md#hold-rule).',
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
      '    text: Gameplay requires atomic multi-player trades or more than 10 writes per turn.',
      'conditions:',
      '  - id: single-owner',
      '    text: Storage writes affect one owner per turn.',
      '---',
      '## Cost Model',
      'See [Storage](../sources/2026-12-01-rules.md#storage).',
    ].join('\n'),
  );
  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'unbuilt-vision.md'),
    [
      '---',
      'id: unbuilt-vision',
      'kind: concept',
      'title: Future ensemble jam mode',
      'status: accepted',
      'conditions:',
      '  - id: multi-player',
      '    text: Multiple musicians jam together without latency drift.',
      '---',
      'See [Hold Rule](../sources/2026-12-01-rules.md#hold-rule).',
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
      'conditions:',
      '  - holds#public-hidden',
      '  - export-feed#jsonl-default',
      'selectors:',
      '  - id: export-src',
      '    patterns: ["src/export.mjs"]',
      'checks:',
      '  - id: smoke',
      '    command: node',
      '    args: ["-e", "process.exit(0)"]',
      '    conditions: ["holds#public-hidden"]',
      '---',
      'Maps export code.',
    ].join('\n'),
  );
  writeFileSync(
    join(dir, '.conceptor', 'meaning', 'patterns', 'clean-filter.md'),
    [
      '---',
      'id: clean-filter',
      'kind: pattern',
      'title: Filter held tracks at query boundary',
      'status: candidate',
      'concepts: [holds]',
      'lens: export-lens',
      'examples: ["src/export.mjs#filterHeld"]',
      'counterexamples: ["Filtering only in UI templates"]',
      'alternatives: ["Separate public view table"]',
      '---',
      'Filter once at the shared query.',
    ].join('\n'),
  );
  writeFileSync(join(dir, 'src', 'export.mjs'), 'export function filterHeld(items) { return items; }\n');
  return dir;
}

test('slice exposes late corrections and names records left out of near-field context', t => {
  const dir = makeFixtureRepo();
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const store = join(dir, '.conceptor');
  for (const [date, text] of [['2026-12-03', 'Reconsider only internal exports.'], ['2026-12-02', 'Check public access.']]) {
    writeFileSync(join(store, 'sources', date + '.md'), '# Choice\n> ' + text);
  }
  writeFileSync(join(store, 'meaning', 'release.md'), [
    '---', 'kind: concept', 'id: release', 'title: Release scope', 'status: accepted', '---',
    '[One](../sources/2026-12-01-rules.md#hold-rule)',
    '[Three](../sources/2026-12-03.md#choice)',
    '[Two](../sources/2026-12-02.md#choice)',
    'Approved scope. '.repeat(60),
  ].join('\n'));
  const graph = loadConceptorGraph(dir);
  const slice = computeFrustum(graph, { terms: ['release', 'holds'], budgetTokens: 200 });
  assert.match(slice.text, /Reconsider only internal exports/);
  assert.match(slice.text, /1 source reference.*not shown: .*2026-12-01-rules.md#hold-rule/);
  assert.ok(slice.omittedNearIds.includes('holds'));
  assert.match(slice.text, /Near-field records omitted by budget: .*holds/);
});

test('frustum emits Hop-2 conditions/headings, reopen_when radar, and explicit unvisited tail', () => {
  const dir = makeFixtureRepo();
  try {
    const graph = loadConceptorGraph(dir);
    const full = computeFrustum(graph, {
      files: ['src/export.mjs'],
      prompt: 'Add atomic multi-player item trade using drill mode',
      budgetTokens: 900,
    });
    assert.match(full.text, /Ban Warnings/);
    assert.match(full.text, /drill/);
    assert.match(full.text, /holds#public-hidden/);
    assert.match(full.text, /storage-choice/);
    assert.match(full.text, /Cost Model/);
    assert.match(full.text, /reopen_when/);

    const tight = computeFrustum(graph, {
      files: ['src/export.mjs'],
      prompt: 'Format export',
      budgetTokens: 200,
    });
    assert.match(tight.text, /\[Unvisited accepted concepts \(names only/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('checkStore catches ban severity block vs warn and horizon never prints Realized', () => {
  const dir = makeFixtureRepo();
  try {
    writeFileSync(join(dir, 'src', 'export.mjs'), 'export function drillExport() { return "legacy-hack"; }\n');
    const graph = loadConceptorGraph(dir);
    const check = checkStore(graph, { targetFiles: ['src/export.mjs'], runLenses: true });
    assert.equal(check.ok, false);
    assert.ok(check.errors.some((e) => e.includes("banned term 'drill'")));
    assert.ok(check.warnings.some((w) => w.includes("banned term 'legacy-hack'")));
    assert.equal(check.checkResults[0].ok, true);

    const horizon = computeHorizon(graph);
    assert.equal(horizon.anchoredChecked.length, 1);
    assert.equal(horizon.anchoredUnchecked.length, 1);
    assert.ok(horizon.unanchoredNorthStar.some((x) => x.ref === 'unbuilt-vision#multi-player'));
    const md = formatHorizonMarkdown(horizon);
    assert.equal(/\bRealized\b/.test(md), false);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('Windows .cmd shim check rejects cmd.exe metacharacters', (t) => {
  if (process.platform !== 'win32') {
    t.skip('Windows-specific batch metacharacter guard');
    return;
  }
  const res = runLensCheckCommand(process.cwd(), {
    id: 'bad-shim',
    command: 'npm',
    args: ['run', 'check&echo_pwned'],
  });
  assert.equal(res.ok, false);
  assert.match(res.output, /Refused unsafe Windows batch metacharacter/);
});
