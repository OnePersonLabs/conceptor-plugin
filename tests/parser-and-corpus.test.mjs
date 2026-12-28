import assert from 'node:assert/strict';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { checkStore } from '../plugins/conceptor/lib/check.mjs';
import { matchesGlob } from '../plugins/conceptor/lib/glob.mjs';
import { loadConceptorGraph } from '../plugins/conceptor/lib/graph.mjs';
import { computeHorizon } from '../plugins/conceptor/lib/horizon.mjs';
import { extractBodyMetadata, parseFrontmatter } from '../plugins/conceptor/lib/parser.mjs';

const REPO_ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const CLIP_ROOT = resolve(REPO_ROOT, 'examples', 'clip');

test('YAML frontmatter parser handles multi-line Prettier flow with trailing commas and mid-token #', () => {
  const sample = [
    '---',
    'id: sample',
    'kind: lens',
    'status: accepted # inline comment',
    'conditions:',
    '  - reconstruction#independent-basis',
    '  - delivery-window#cutoff',
    'selectors:',
    '  [',
    '    {',
    '      "id": "main",',
    '      "patterns": [',
    '        "src/**/*.ts",',
    '        ".github/workflows/*.yml",',
    '      ],',
    '    },',
    '  ]',
    'sources:',
    '  - {',
    '      path: .conceptor/sources/notes.md,',
    '      section: 00000000-0000-7000-8000-000000000001 / M000001,',
    '    }',
    '---',
    'See [[sample#cond-1]] and ignore `[[fake-inline]]` plus fenced:',
    '```bash',
    'if [[ -f foo ]]; then echo [[not-a-ref]]; fi',
    '```',
  ].join('\n');

  const parsed = parseFrontmatter(sample, 'sample.md');
  assert.deepEqual(parsed.errors, []);
  assert.equal(parsed.data.status, 'accepted');
  assert.deepEqual(parsed.data.conditions, [
    'reconstruction#independent-basis',
    'delivery-window#cutoff',
  ]);
  assert.equal(parsed.data.selectors.length, 1);
  assert.deepEqual(parsed.data.selectors[0].patterns, ['src/**/*.ts', '.github/workflows/*.yml']);
  assert.equal(parsed.data.sources[0].section, '00000000-0000-7000-8000-000000000001 / M000001');

  const meta = extractBodyMetadata(parsed.body, parsed.bodyStartLine);
  assert.equal(meta.wikiRefs.length, 1);
  assert.equal(meta.wikiRefs[0].targetId, 'sample');
  assert.equal(meta.wikiRefs[0].conditionId, 'cond-1');
});

test('glob matcher supports dotfiles and Windows case folding', () => {
  assert.equal(matchesGlob('.github/workflows/ci.yml', '.github/**', { caseInsensitive: false }), true);
  assert.equal(matchesGlob('SRC/App/Index.tsx', 'src/app/*.tsx', { caseInsensitive: true }), true);
  assert.equal(matchesGlob('src/a/b/c.mjs', 'src/**/*.{mjs,ts}', { caseInsensitive: false }), true);
  assert.equal(matchesGlob('src/a/b/c.py', 'src/**/*.{mjs,ts}', { caseInsensitive: false }), false);
});

test('real corpus: conceptor-plugin parses and passes check --graph with 0 errors', () => {
  const graph = loadConceptorGraph(REPO_ROOT);
  const result = checkStore(graph);
  assert.equal(result.ok, true, result.errors.join('\n'));
  assert.ok(result.recordCount >= 4);
});

test('real corpus: examples/clip parses and passes check --graph + lens checks', () => {
  const graph = loadConceptorGraph(CLIP_ROOT);
  const result = checkStore(graph, { runLenses: true });
  assert.equal(result.ok, true, result.errors.join('\n'));
  assert.equal(result.recordCount, 3);
  assert.ok(result.checkResults.length >= 2);
});

// A generated store at the size of a real project: Prettier-wrapped selectors,
// cross-links, candidates, observed relations and conditions no Lens reaches.
function makeLargeStore() {
  const dir = mkdtempSync(join(tmpdir(), 'conceptor-corpus-'));
  const meaning = join(dir, '.conceptor', 'meaning');
  mkdirSync(join(dir, '.conceptor', 'sources'), { recursive: true });
  mkdirSync(join(meaning, 'lenses'), { recursive: true });
  mkdirSync(join(dir, 'src'), { recursive: true });
  writeFileSync(
    join(dir, '.conceptor', 'sources', 'notes.md'),
    '# Notes\n\n## Branches\n\n> Each branch keeps its own opening hours.\n',
  );
  for (let i = 0; i < 30; i += 1) {
    const next = (i + 1) % 30;
    writeFileSync(
      join(meaning, `branch-${i}.md`),
      [
        '---',
        `id: branch-${i}`,
        'kind: concept',
        `title: "Branch ${i}: opening hours"`,
        `status: ${i < 24 ? 'accepted' : 'candidate'}`,
        'conditions:',
        '  - id: own-hours',
        '    text: >-',
        `      Branch ${i} publishes its own hours, even when`,
        '      another branch closes early.',
        'relations:',
        `  - { type: informs, target: branch-${next}, status: ${i % 5 === 0 ? 'observed' : 'accepted'} }`,
        '---',
        `See [Branches](../sources/notes.md#branches) and [[branch-${next}#own-hours|the next branch]].`,
      ].join('\n'),
    );
  }
  for (let i = 0; i < 6; i += 1) {
    writeFileSync(join(dir, 'src', `hours-${i}.mjs`), 'export const hours = [];\n');
    writeFileSync(
      join(meaning, 'lenses', `hours-lens-${i}.md`),
      [
        '---',
        `id: hours-lens-${i}`,
        'kind: lens',
        `title: Hours page ${i}`,
        'status: accepted',
        `conditions: [branch-${i}#own-hours]`,
        'selectors:',
        '  [',
        '    {',
        '      "id": "page",',
        `      "patterns": ["src/hours-${i}.mjs"],`,
        '    },',
        '  ]',
        '---',
        `Where [[branch-${i}]] is shown.`,
      ].join('\n'),
    );
  }
  return dir;
}

test('large generated store parses with 0 errors and computes a truthful horizon', () => {
  const dir = makeLargeStore();
  try {
    const graph = loadConceptorGraph(dir);
    assert.deepEqual(graph.parseErrors, []);
    const check = checkStore(graph);
    assert.equal(check.ok, true, check.errors.join('\n'));
    assert.equal(graph.records.length, 36);

    const horizon = computeHorizon(graph);
    assert.equal(horizon.anchoredChecked.length, 0);
    assert.equal(horizon.anchoredUnchecked.length, 6);
    assert.equal(horizon.unanchoredNorthStar.length, 18);
    assert.equal(horizon.watchlist.candidates.length, 6);
    assert.equal(horizon.watchlist.observedRelations.length, 6);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
