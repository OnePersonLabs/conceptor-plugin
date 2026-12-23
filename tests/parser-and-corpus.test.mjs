import assert from 'node:assert/strict';
import { existsSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { checkStore } from '../plugins/conceptor/lib/check.mjs';
import { matchesGlob } from '../plugins/conceptor/lib/glob.mjs';
import { loadConceptorGraph } from '../plugins/conceptor/lib/graph.mjs';
import { computeHorizon } from '../plugins/conceptor/lib/horizon.mjs';
import { extractBodyMetadata, parseFrontmatter } from '../plugins/conceptor/lib/parser.mjs';

const REPO_ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const CLIP_ROOT = resolve(REPO_ROOT, 'examples', 'clip');
const PSYCHORD_ROOT = resolve(REPO_ROOT, '..', 'psychord');

test('YAML frontmatter parser handles multi-line Prettier flow with trailing commas and mid-token #', () => {
  const sample = [
    '---',
    'id: sample',
    'kind: lens',
    'status: accepted # inline comment',
    'conditions:',
    '  - reconstruction#independent-basis',
    '  - musical-time#time-distinction',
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
    '      section: 01a03a13-ec83-7e01-a344-d64ac79b4151 / M000310,',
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
    'musical-time#time-distinction',
  ]);
  assert.equal(parsed.data.selectors.length, 1);
  assert.deepEqual(parsed.data.selectors[0].patterns, ['src/**/*.ts', '.github/workflows/*.yml']);
  assert.equal(parsed.data.sources[0].section, '01a03a13-ec83-7e01-a344-d64ac79b4151 / M000310');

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

test('real corpus: psychord .conceptor parses with 0 errors and computes honest horizon', (t) => {
  if (!existsSync(resolve(PSYCHORD_ROOT, '.conceptor'))) {
    t.skip('psychord sibling checkout not present');
    return;
  }
  const graph = loadConceptorGraph(PSYCHORD_ROOT);
  assert.deepEqual(graph.parseErrors, []);
  const check = checkStore(graph);
  assert.equal(check.ok, true, check.errors.join('\n'));
  assert.ok(graph.records.length >= 30);

  const horizon = computeHorizon(graph);
  assert.ok(horizon.anchoredUnchecked.length > 0);
  assert.ok(horizon.watchlist.candidates.length > 0);
});
