import { relative, resolve } from 'node:path';
import { isDeepStrictEqual } from 'node:util';
import { checkStore } from './check.mjs';
import { extractSourceExcerpt, loadConceptorGraph } from './graph.mjs';
import { commitFiles, diffStats, resolveCommit, workingFiles } from './snapshot.mjs';

function graphFor(root, directory, files) {
  const rel = relative(root, resolve(root, directory));
  if (!rel || rel === '..' || rel.startsWith('../') || rel.startsWith('..\\') || resolve(root, rel) !== resolve(root, directory)) {
    throw new Error('The meaning store must be inside the project');
  }
  return loadConceptorGraph(root, directory, files);
}

export function loadConceptorGraphFromGitRef(rootDir, gitRef, directory = '.conceptor') {
  const root = resolve(rootDir);
  return graphFor(root, directory, commitFiles(root, resolveCommit(root, gitRef)));
}

function parseRange(range = 'HEAD') {
  const parts = String(range).split('..');
  if (parts.length > 2 || parts[1]?.startsWith('.')) throw new Error('Expected BASE..HEAD or BASE for a working tree comparison');
  return { baseRef: parts[0] || 'HEAD', headRef: parts.length === 1 ? 'WORKING_TREE' : parts[1] || 'HEAD' };
}

function readRange(root, directory, range, cache) {
  const { baseRef, headRef } = parseRange(range);
  const commit = (ref) => {
    if (!cache.has('ref:' + ref)) cache.set('ref:' + ref, resolveCommit(root, ref));
    return cache.get('ref:' + ref);
  };
  const baseId = commit(baseRef);
  const headId = headRef === 'WORKING_TREE' ? null : commit(headRef);
  const snapshot = (id) => {
    if (!cache.has(id)) {
      const files = id ? commitFiles(root, id) : workingFiles(root);
      cache.set(id, graphFor(root, directory, files));
    }
    return cache.get(id);
  };
  const base = snapshot(baseId);
  const head = snapshot(headId);
  const stats = diffStats(root, baseId, headId, base.fileContents, head.fileContents);
  return { baseId, base, head, result: compare(base, head, { baseRef, headRef, stats }) };
}

function checkSnapshot(graph, label, targetFiles = []) {
  const check = checkStore(graph, { targetFiles });
  return check.errors.map((message) => ({
    kind: message.startsWith('negative-firewall:') ? 'negative-firewall' : 'store-check',
    summary: label + message,
  }));
}

function accepted(record) {
  return record?.status === 'accepted';
}

function citations(graph, record) {
  return new Map(record.sourceCitations.map((citation) => {
    const passage = extractSourceExcerpt(graph, citation, Infinity);
    return [citation.raw, passage ?? graph.fileContents.get(relative(graph.rootDir, citation.absPath).replaceAll('\\', '/'))];
  }));
}

function changedPassages(base, before, head, after) {
  const sources = citations(base, before);
  return [...citations(head, after)]
    .filter(([citation, passage]) => sources.has(citation) && !isDeepStrictEqual(sources.get(citation), passage))
    .map(([citation]) => 'cited passage ' + citation);
}

function changedFields(before, after) {
  const keys = new Set([...Object.keys(before.data), ...Object.keys(after.data)]);
  return [...keys].filter((key) => key !== 'title' && !isDeepStrictEqual(before.data[key], after.data[key]));
}

function removedEntries(before, after, key) {
  return before.filter((entry) => !after.some((other) => key(entry) === key(other)));
}

function checkLosses(base, head, before, after, broken) {
  const loss = (kind, summary) => broken.push({ kind, conceptId: before.id, summary: '[[' + before.id + ']] ' + summary });
  for (const condition of before.kind === 'concept' ? removedEntries(before.conditions, after.conditions, (c) => c?.id ?? c) : []) {
    loss('removed-condition', 'lost condition ' + (condition?.id ?? condition));
  }
  const activeRelations = (record) => record.relations.filter((r) => (r?.status ?? 'accepted') === 'accepted');
  for (const relation of removedEntries(activeRelations(before), activeRelations(after), (r) => r.type + ':' + r.target)) {
    loss('removed-relation', 'lost ' + relation.type + ' relation to [[' + relation.target + ']]');
  }
  const bans = (graph) => graph.banTerms.filter((b) => b.conceptId === before.id);
  for (const ban of removedEntries(bans(base), bans(head), (b) => b.term + ':' + b.severity)) {
    loss('removed-ban', 'lost ' + ban.severity + ' ban on ' + ban.term);
  }
  for (const ban of bans(base)) {
    if (ban.severity !== 'block') continue;
    const remaining = bans(head).filter((b) => b.term === ban.term && b.severity === 'block');
    if (!remaining.length || remaining.some((b) => !b.scope || b.scope.includes('**'))) continue;
    const patterns = new Set(remaining.flatMap((b) => b.scope));
    if (!ban.scope || ban.scope.some((p) => !patterns.has(p))) {
      loss('changed-ban-scope', 'review possible loss of blocking coverage for ' + ban.term);
    }
  }
  for (const citation of removedEntries(before.sourceCitations, after.sourceCitations, (c) => c.raw)) {
    loss('removed-source', 'lost citation ' + citation.raw);
  }
  if (before.kind !== 'lens') return;
  for (const check of removedEntries(before.checks, after.checks, (c) => c?.id ?? c?.command)) {
    loss('removed-check', 'lost check ' + (check?.id ?? check?.command));
  }
  for (const ref of removedEntries(before.conditions, after.conditions, (c) => c)) {
    if (!accepted(head.recordsById.get(String(ref).split('#')[0].trim()))) continue;
    loss('removed-coverage', 'stopped mapping ' + ref);
  }
  const prior = base.lensMatches.get(before.id);
  const current = head.lensMatches.get(after.id);
  for (const selector of prior.selectors) {
    if (!selector.files.length) continue;
    const replacement = current.selectors.find((s) => s.id === selector.id);
    if (!replacement?.files.length) loss('silent-lens-wipe', 'selector ' + selector.id + ' lost all matches');
  }
}

function compare(base, head, references) {
  const { stats } = references;
  const added = [];
  const retired = [];
  const evolved = [];
  const reworded = [];
  const broken = [
    ...checkSnapshot(base, 'Base: '),
    ...checkSnapshot(head, '', stats.changedFiles),
  ];
  const ids = new Set([...base.recordsById.keys(), ...head.recordsById.keys()]);
  for (const id of [...ids].sort()) {
    const before = base.recordsById.get(id);
    const after = head.recordsById.get(id);
    const record = after ?? before;
    const label = record.kind + ' [[' + id + ']]';
    const entry = { conceptId: id, kind: record.kind };
    if (!accepted(before) && !accepted(after)) continue;
    const risks = before && accepted(after) ? changedPassages(base, before, head, after) : [];
    if (risks.length) reworded.push({ ...entry, summary: 'Review ' + label + ' for meaning changes in ' + risks.join(', ') });
    if (!accepted(before)) {
      if (!before) added.push({ ...entry, summary: 'New accepted ' + label });
      else evolved.push({ ...entry, summary: 'Promoted ' + label + ' from ' + before.status });
      continue;
    }
    if (!accepted(after)) {
      if (after?.status === 'candidate') {
        broken.push({ ...entry, kind: 'demotion', summary: label + ' demoted from accepted to candidate' });
      } else {
        retired.push({ ...entry, summary: (after ? 'Retired ' : 'Deleted accepted ') + label });
      }
      if (before.kind === 'lens' && before.conditions.some((ref) => accepted(head.recordsById.get(String(ref).split('#')[0].trim())))) {
        broken.push({ ...entry, kind: 'removed-lens', summary: label + ' lost while its concept remains accepted' });
      }
      continue;
    }
    if (before.kind !== after.kind) {
      broken.push({ ...entry, kind: 'changed-kind', summary: label + ' replaced accepted ' + before.kind });
      continue;
    }
    checkLosses(base, head, before, after, broken);
    const changes = changedFields(before, after);
    if (changes.length) evolved.push({ ...entry, changes, summary: label + ' changed ' + changes.join(', ') });
    if (before.body.replaceAll('\r\n', '\n') !== after.body.replaceAll('\r\n', '\n') || before.title !== after.title) {
      reworded.push({ ...entry, summary: 'Review ' + label + ' for meaning changes in prose or title' });
    }
  }
  const acceptedConditions = head.records.filter((r) => r.kind === 'concept' && accepted(r))
    .reduce((sum, r) => sum + r.conditions.length, 0);
  let verdict = 'unchanged';
  if (broken.length) verdict = 'break';
  else if (added.length || retired.length || evolved.length) verdict = 'evolution';
  else if (reworded.length) verdict = 'review';
  else if (stats.filesChanged) {
    const prefix = relative(head.rootDir, head.conceptorDir).replaceAll('\\', '/') + '/';
    verdict = stats.changedFiles.every((path) => path.startsWith(prefix)) ? 'informational' : 'realization';
  }
  return { ...references, verdict, acceptedConditions, added, retired, evolved, reworded, broken, collisions: [] };
}

export function computeMeaningDiff(rootDir, options = {}) {
  return readRange(resolve(rootDir), options.conceptorDir ?? '.conceptor', options.range, new Map()).result;
}

function changedConcepts(side) {
  const ids = new Set();
  for (const event of [...side.result.added, ...side.result.retired, ...side.result.evolved, ...side.result.reworded, ...side.result.broken]) {
    if (event.conceptId && (side.head.recordsById.get(event.conceptId) ?? side.base.recordsById.get(event.conceptId))?.kind === 'concept') {
      ids.add(event.conceptId);
    }
  }
  return ids;
}

function affectedConcepts(side, ids) {
  const affected = new Set(ids);
  for (const graph of [side.base, side.head]) {
    for (const id of ids) {
      for (const edge of [...(graph.outgoing.get(id) ?? []), ...(graph.incoming.get(id) ?? [])]) {
        if (edge.status !== 'accepted' || edge.stopsAt || edge.type === 'mentions') continue;
        const neighbor = edge.from === id ? edge.to : edge.from;
        const record = graph.recordsById.get(neighbor);
        if (record?.kind === 'concept' && accepted(record)) affected.add(neighbor);
      }
    }
  }
  return affected;
}

function touchedConcepts(side) {
  const ids = new Set();
  const files = new Set(side.result.stats.changedFiles);
  for (const graph of [side.base, side.head]) {
    for (const record of graph.records) {
      if (record.kind !== 'lens' || !accepted(record)) continue;
      if (!graph.lensMatches.get(record.id).files.some((file) => files.has(file))) continue;
      for (const ref of record.conditions) ids.add(String(ref).split('#')[0].trim());
    }
  }
  return ids;
}

function checkPremises(a, b, collisions) {
  const changedA = changedConcepts(a);
  const changedB = changedConcepts(b);
  for (const id of changedA) {
    if (!changedB.has(id)) continue;
    const left = a.head.recordsById.get(id);
    const right = b.head.recordsById.get(id);
    if (isDeepStrictEqual(left, right) && (!left || isDeepStrictEqual(citations(a.head, left), citations(b.head, right)))) continue;
    collisions.push({ kind: 'contradictory-meaning', conceptId: id, summary: 'Both ranges change [[' + id + ']] differently' });
  }
  for (const [meaning, code, changed, other] of [[a, b, changedA, changedB], [b, a, changedB, changedA]]) {
    const affected = affectedConcepts(meaning, changed);
    for (const id of touchedConcepts(code)) {
      if (affected.has(id) && !other.has(id)) {
        collisions.push({ kind: 'premise-skew', conceptId: id, summary: 'One range changes a premise governing [[' + id + ']] while the other edits its implementation' });
      }
    }
  }
}

function checkCombined(root, directory, a, b, overlap, collisions) {
  if (a.baseId !== b.baseId) {
    collisions.push({ kind: 'inconclusive', summary: 'Ranges have different base commits' });
    return;
  }
  if ([a, b].some((side) => side.result.broken.some((issue) => issue.kind === 'store-check' && !issue.summary.includes('banned term')))) {
    collisions.push({ kind: 'inconclusive', summary: 'A range contains an invalid meaning store' });
    return;
  }
  for (const path of overlap) {
    if (!isDeepStrictEqual(a.head.fileContents.get(path), b.head.fileContents.get(path))) {
      collisions.push({ kind: 'inconclusive', summary: 'Different edits to ' + path + ' require a resolved merge' });
    }
  }
  if (collisions.some((c) => c.kind === 'inconclusive')) return;
  const files = new Map(a.base.fileContents);
  const changedFiles = new Set();
  for (const side of [a, b]) {
    for (const path of side.result.stats.changedFiles) {
      changedFiles.add(path);
      if (side.head.fileContents.has(path)) files.set(path, side.head.fileContents.get(path));
      else files.delete(path);
    }
  }
  for (const path of files.keys()) {
    if (path.split('/').some((_, i, parts) => i > 0 && files.has(parts.slice(0, i).join('/')))) {
      collisions.push({ kind: 'inconclusive', summary: 'File and directory conflict at ' + path });
      return;
    }
  }
  const combined = graphFor(root, directory, files);
  const passageRisks = new Set();
  for (const record of combined.records) {
    if (!accepted(record)) continue;
    for (const side of [a, b]) {
      const prior = side.head.recordsById.get(record.id);
      if (!accepted(prior)) continue;
      for (const risk of changedPassages(side.head, prior, combined, record)) {
        passageRisks.add('Review [[' + record.id + ']] after combining changes to ' + risk);
      }
    }
  }
  for (const summary of passageRisks) collisions.push({ kind: 'combined-source-review', summary });
  const projected = compare(a.base, combined, { stats: { changedFiles: [...changedFiles], filesChanged: changedFiles.size } });
  const existing = new Set([...a.result.broken, ...b.result.broken].map((issue) => issue.summary));
  for (const issue of projected.broken) {
    if (existing.has(issue.summary)) continue;
    const kind = issue.kind === 'negative-firewall' ? 'cross-branch-firewall' : 'combined-' + issue.kind;
    collisions.push({ ...issue, kind });
  }
}

export function computeParallelCollision(rootDir, rangeA, rangeB, options = {}) {
  const root = resolve(rootDir);
  const directory = options.conceptorDir ?? '.conceptor';
  const cache = new Map();
  const a = readRange(root, directory, rangeA, cache);
  const b = readRange(root, directory, rangeB, cache);
  const diffA = a.result;
  const diffB = b.result;
  const pathsB = new Set(diffB.stats.changedFiles);
  const textualFileOverlap = diffA.stats.changedFiles.filter((path) => pathsB.has(path));
  const collisions = [];
  checkCombined(root, directory, a, b, textualFileOverlap, collisions);
  if (!collisions.some((c) => c.kind === 'inconclusive')) checkPremises(a, b, collisions);
  collisions.sort((x, y) => x.summary.localeCompare(y.summary));
  const ok = collisions.length === 0 && !diffA.broken.length && !diffB.broken.length &&
    !diffA.reworded.length && !diffB.reworded.length;
  return { mode: 'parallel', rangeA, rangeB, textualFileOverlap, diffA, diffB, collisions, ok };
}

export function formatMeaningDiffMarkdown(result) {
  if (result.mode === 'parallel') {
    const lines = [
      'PARALLEL WORKTREE SEMANTIC MERGE CHECK: ' + result.rangeA + '  vs  ' + result.rangeB,
      'Textual file overlap: ' + result.textualFileOverlap.length + ' file(s)',
      'Semantic collisions: ' + result.collisions.length,
    ];
    for (const side of [result.diffA, result.diffB]) {
      for (const issue of [...side.broken, ...side.reworded]) lines.push(side.headRef + ' -- ' + issue.summary);
    }
    for (const c of result.collisions) lines.push('!! [' + c.kind + '] ' + c.summary);
    if (result.ok) lines.push('OK -- no cross-branch semantic collisions detected.');
    return lines.join('\n');
  }
  const lines = [
    `  ${result.stats.filesChanged} files changed (+${result.stats.insertions} / -${result.stats.deletions} LOC)`,
    `  Meaning Diff: ${result.added.length} added, ${result.evolved.length} evolved, ${result.retired.length} retired, ${result.broken.length} breaks (${result.acceptedConditions} accepted conditions)`,
    '  = ' + result.verdict.toUpperCase(),
  ];
  for (const a of result.added) lines.push('  + ADDED    ' + a.summary);
  for (const e of result.evolved) lines.push('  ~ EVOLVED  ' + e.summary);
  for (const r of result.retired) lines.push('  - RETIRED  ' + r.summary);
  for (const w of result.reworded) lines.push('  ? REVIEW   ' + w.summary);
  for (const b of result.broken) lines.push('  ! BROKEN   [' + b.kind + '] ' + b.summary);
  return lines.join('\n');
}
