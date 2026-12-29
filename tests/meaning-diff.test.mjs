import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import test from 'node:test';
import { checkStore } from '../plugins/conceptor/lib/check.mjs';
import { computeMeaningDiff, computeParallelCollision, formatMeaningDiffMarkdown, loadConceptorGraphFromGitRef } from '../plugins/conceptor/lib/diff.mjs';
import { loadConceptorGraph } from '../plugins/conceptor/lib/graph.mjs';

function repo(t) {
  const root = mkdtempSync(join(tmpdir(), 'conceptor-meaning-'));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const git = (...args) => execFileSync('git', args, { cwd: root, encoding: 'utf8', stdio: 'pipe' }).trim();
  git('init', '-q');
  git('config', 'user.name', 'Test');
  git('config', 'user.email', 'test@example.com');
  git('config', 'core.autocrlf', 'false');
  const write = (path, content) => {
    const file = join(root, path);
    mkdirSync(dirname(file), { recursive: true });
    writeFileSync(file, content);
  };
  const save = (name) => {
    git('add', '-A');
    git('commit', '-qm', name);
    git('tag', name);
  };
  const record = (id, fields, body = '') => write('.conceptor/meaning/' + id + '.md', '---\nid: ' + id + '\n' + fields + '\n---\n' + body);
  const diff = (range) => computeMeaningDiff(root, { range });
  return { root, git, save, write, record, diff };
}

const concept = 'kind: concept\nstatus: accepted\nconditions: [{id: rule, text: Exclude held rows}]';
const lens = (id, path) => 'kind: lens\nstatus: accepted\nconditions: [' + id + '#rule]\nselectors: [{id: src, patterns: [' + path + ']}]';
const wall = '\nrelations: [{type: forbids, target: points}]';
const terms = '\nterms: {aliases: [score], ban: [{term: drill, severity: block}]}';
const check = '\nchecks: [{id: smoke, command: node, args: ["-e", "process.exit(0)"]}]';

test('historical authority, cited passage and lost safeguards survive unrelated checkout edits', (t) => {
  const { root, save, write, record, diff } = repo(t);
  const source = '.conceptor/sources/decision.md';
  const body = 'Exclude held rows. [Rule](../sources/decision.md#rule)';
  record('grades', concept + terms, body);
  record('mapping', lens('grades', 'grades.mjs') + check);
  write('grades.mjs', 'export const grades = [];');
  write(source, '# Rule\nExclude held rows\n# Other\nUnrelated');
  save('base');
  write(source, '# Rule\nExclude held rows\n# Other\nEdited');
  save('other');
  write(source, '# Rule\nInclude held rows\n# Other\nEdited');
  save('passage');
  record('grades', concept + terms, body.replace('Exclude', 'Include'));
  save('prose');
  record('grades', concept.replace('accepted', 'candidate') + terms, body);
  save('demoted');
  record('grades', concept, body);
  record('mapping', lens('grades', 'grades.mjs'));
  save('losses');
  record('grades', concept + terms, body);
  write('grades.mjs', 'const drill = 1;');
  save('banned');
  write('grades.mjs', 'const practice = 1;');
  write(source, '# Invalid');
  assert.equal(diff('base..base').verdict, 'unchanged');
  assert.equal(diff('base..other').verdict, 'informational');
  assert.equal(diff('other..passage').verdict, 'review');
  assert.match(formatMeaningDiffMarkdown(diff('passage..prose')), /REVIEW.*prose/);
  assert.equal(diff('base..demoted').broken[0].kind, 'demotion');
  assert.deepEqual(diff('base..losses').broken.map((b) => b.kind), ['removed-ban', 'removed-check']);
  assert.match(diff('base..banned').broken[0].summary, /banned term/);
  assert.equal(diff('base..base').acceptedConditions, 1);
  assert.equal(loadConceptorGraphFromGitRef(root, 'base').termIndex.get('score'), 'grades');
  assert.throws(() => diff('missing..missing'), /Git snapshot/);
  record('mapping', lens('grades', 'grades.mjs').replace('accepted', 'retired'));
  save('unmapped');
  assert.ok(diff('base..unmapped').broken.some((b) => b.kind === 'removed-lens'));
  record('duplicate', concept + terms, body);
  save('alias');
  assert.match(diff('alias..alias').broken.map((b) => b.summary).join('\n'), /duplicate accepted term/);
  write('.conceptor/meaning/duplicate.md', '---\nid: grades\n' + concept + '\n---\n');
  save('invalid');
  assert.match(diff('invalid..invalid').broken.map((b) => b.summary).join('\n'), /duplicate record/);
  record('duplicate', 'kind: concept\nstatus: accepted\nconditions: broken', body);
  save('malformed');
  assert.match(diff('malformed..malformed').broken.map((b) => b.summary).join('\n'), /invalid conditions/);
});

test('only accepted vocabulary and Lens checks are operational', (t) => {
  const { root, write, record } = repo(t);
  write('grades.mjs', 'const drill = 1;');
  for (const status of ['candidate', 'accepted', 'retired']) {
    record('grades', (concept + terms).replace('accepted', status));
    record('mapping', (lens('grades', 'grades.mjs') + check).replace('accepted', status));
    const graph = loadConceptorGraph(root);
    const result = checkStore(graph, { targetFiles: ['grades.mjs'], runLenses: true });
    assert.equal(graph.termIndex.has('score'), status === 'accepted');
    assert.equal(graph.discoveryTerms.has('score'), status === 'candidate');
    assert.equal(result.checkResults.length, Number(status === 'accepted'));
    assert.equal(result.ok, status !== 'accepted');
  }
});

test('parallel projection resolves both branch orders, working changes and conflicting files', (t) => {
  const { root, git, write, record, save } = repo(t);
  record('grades', concept);
  record('points', concept);
  record('grades-map', lens('grades', 'grades.mjs'));
  record('points-map', lens('points', 'points*.mjs'));
  write('grades.mjs', 'import "./bridge.mjs";');
  write('bridge.mjs', 'export const bridge = 1;');
  write('points.mjs', 'export const points = 1;');
  save('base');
  record('grades', concept + wall);
  save('wall');
  git('checkout', '-q', 'base');
  write('bridge.mjs', 'import "./points-new.mjs";');
  write('points-new.mjs', 'export const points = 2;');
  const compare = (a, b) => computeParallelCollision(root, a, b);
  const verify = (link) => {
    const one = compare('base..wall', link);
    const two = compare(link, 'base..wall');
    assert.equal(one.ok, false);
    assert.deepEqual(one.collisions, two.collisions);
    assert.equal(one.collisions[0].kind, 'cross-branch-firewall');
    assert.match(one.collisions[0].summary, /grades.mjs -> bridge.mjs -> points-new.mjs/);
  };
  verify('base');
  save('link');
  verify('base..link');
  write('bridge.mjs', 'export const bridge = 3;');
  assert.equal(compare('base..link', 'base').collisions[0].kind, 'inconclusive');
  git('restore', 'bridge.mjs');
  git('checkout', '-q', 'base');
  write('independent.mjs', 'const independent = 3;');
  assert.equal(compare('base..wall', 'base').ok, true);
  assert.equal(compare('base..wall', 'wall..link').ok, false);
  git('checkout', '-q', 'wall');
  write('bridge.mjs', 'import "./points-new.mjs";');
  write('points-new.mjs', 'export const points = 2;');
  save('merged');
  const actual = computeMeaningDiff(root, { range: 'base..merged' }).broken[0].summary;
  assert.equal(compare('base..wall', 'base..link').collisions[0].summary, actual);
  git('checkout', '-q', 'wall');
  record('grades', concept);
  save('removed');
  assert.equal(compare('wall..removed', 'wall..merged').collisions.some((c) => c.kind === 'cross-branch-firewall'), false);
  assert.equal(computeMeaningDiff(root, { range: 'wall..removed' }).broken[0].kind, 'removed-relation');
  git('checkout', '-q', 'wall');
  record('points-map', lens('points', 'points.mjs'));
  save('narrow');
  record('new-map', lens('points', 'points-new.mjs'));
  save('endpoint');
  git('checkout', '-q', 'narrow');
  write('bridge.mjs', 'import "./points-new.mjs";');
  write('points-new.mjs', 'export const points = 2;');
  save('extension');
  for (const args of [['narrow..endpoint', 'narrow..extension'], ['narrow..extension', 'narrow..endpoint']]) {
    assert.equal(compare(...args).collisions[0].kind, 'cross-branch-firewall');
  }
});

test('citation review includes attribution, ancestors, exceptions and cross-branch promotions', (t) => {
  const { root, git, save, write, record, diff } = repo(t);
  const source = '.conceptor/sources/decision.md';
  const body = '[Rule](../sources/decision.md#rule)';
  const text = 'Speaker: User\n# Rules\n## Rule\nExclude held rows\n### Exception\nNever import.\n## Other\nUnrelated';
  write(source, text);
  record('grades', concept.replace('accepted', 'candidate'), body);
  save('base');
  record('grades', concept, body);
  save('promoted');
  for (const [tag, previous, replacement] of [
    ['attribution', 'User', 'Agent'],
    ['ancestor', 'Rules', 'Suggestions'],
    ['exception', 'Never', 'Always'],
    ['sibling', 'Unrelated', 'Edited'],
  ]) {
    write(source, text.replace(previous, replacement));
    save(tag);
    assert.equal(diff('promoted..' + tag).verdict, tag === 'sibling' ? 'informational' : 'review');
  }
  git('checkout', '-q', 'base');
  write(source, text.replace('Never', 'Always'));
  save('edited');
  for (const args of [['base..promoted', 'base..edited'], ['base..edited', 'base..promoted']]) {
    const result = computeParallelCollision(root, ...args);
    assert.equal(result.ok, false);
    assert.equal(result.collisions[0].kind, 'combined-source-review');
  }
  assert.match(diff('base..exception').reworded[0].summary, /cited passage/);
});

test('narrowing a blocking ban reports possible loss of coverage', (t) => {
  const { save, record, diff } = repo(t);
  const scoped = (scope) => concept + '\nterms: {ban: [{term: drill, severity: block, scope: ["' + scope + '"]}]}';
  record('grades', scoped('**'));
  save('wide');
  record('grades', scoped('src/**'));
  save('narrow');
  assert.equal(diff('wide..narrow').broken[0].kind, 'changed-ban-scope');
  assert.equal(diff('narrow..wide').broken.length, 0);
});
