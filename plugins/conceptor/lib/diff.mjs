import { spawnSync } from 'node:child_process';
import { dirname, posix, resolve } from 'node:path';
import { buildCodeGraph, classifyFileRole } from './callgraph.mjs';
import { checkStore, computeNegativeFirewallViolations } from './check.mjs';
import { matchesAnyGlob, toPosixPath } from './glob.mjs';
import { loadConceptorGraph } from './graph.mjs';
import { extractBodyMetadata, parseFrontmatter } from './parser.mjs';

function runGit(rootDir, args) {
  return spawnSync('git', ['--no-optional-locks', '-c', 'core.fsmonitor=false', ...args], {
    cwd: rootDir,
    encoding: 'utf8',
    timeout: 5000,
    windowsHide: true,
    shell: false,
  });
}

function readGitFile(rootDir, ref, relPath) {
  const res = runGit(rootDir, ['show', `${ref}:${toPosixPath(relPath)}`]);
  return res.status === 0 ? res.stdout : null;
}

function listGitFiles(rootDir, ref, pathPrefix = null) {
  const args = ['ls-tree', '-r', '--name-only', ref];
  if (pathPrefix) args.push('--', toPosixPath(pathPrefix));
  const res = runGit(rootDir, args);
  if (res.status !== 0 || !res.stdout) return [];
  return res.stdout
    .split(/\r?\n/)
    .map((l) => toPosixPath(l.trim()))
    .filter(Boolean);
}

export function loadConceptorGraphFromGitRef(rootDir, gitRef, conceptorDirRel = '.conceptor') {
  const absRoot = resolve(rootDir);
  const cRel = toPosixPath(conceptorDirRel).replace(/\/+$/, '');
  const projectFiles = listGitFiles(absRoot, gitRef);
  const meaningPrefix = `${cRel}/meaning/`;
  const sourcesPrefix = `${cRel}/sources/`;

  const sourceFiles = new Map();
  const records = [];
  const recordsById = new Map();
  const outgoing = new Map();
  const incoming = new Map();
  const lensMatches = new Map();

  const ensureList = (map, key) => {
    if (!map.has(key)) map.set(key, []);
    return map.get(key);
  };
  const addEdge = (from, to, type, status, stopsAt = null) => {
    if (!from || !to || from === to) return;
    ensureList(outgoing, from).push({ from, to, type, status, stopsAt });
    ensureList(incoming, to).push({ from, to, type, status, stopsAt });
  };

  for (const rel of projectFiles) {
    if (rel.startsWith(sourcesPrefix) && rel.toLowerCase().endsWith('.md')) {
      const content = readGitFile(absRoot, gitRef, rel);
      if (content === null) continue;
      const meta = extractBodyMetadata(content, 1);
      sourceFiles.set(resolve(absRoot, rel).toLowerCase(), {
        absPath: resolve(absRoot, rel),
        relPath: rel,
        content,
        lines: content.replace(/\r\n/g, '\n').split('\n'),
        headings: meta.headings,
      });
    }
  }

  for (const rel of projectFiles) {
    if (!rel.startsWith(meaningPrefix) || !rel.toLowerCase().endsWith('.md')) continue;
    const raw = readGitFile(absRoot, gitRef, rel);
    if (raw === null) continue;
    const parsed = parseFrontmatter(raw, rel);
    const meta = extractBodyMetadata(parsed.body, parsed.bodyStartLine);
    const data = parsed.data ?? {};
    const id = typeof data.id === 'string' ? data.id.trim() : '';
    const kind = typeof data.kind === 'string' ? data.kind.trim() : '';
    const status = typeof data.status === 'string' ? data.status.trim() : '';

    const record = {
      id,
      kind,
      status,
      title: typeof data.title === 'string' ? data.title.trim() : '',
      absPath: resolve(absRoot, rel),
      relPath: rel,
      data,
      body: parsed.body,
      bodyStartLine: parsed.bodyStartLine,
      headings: meta.headings,
      wikiRefs: meta.wikiRefs,
      markdownLinks: meta.markdownLinks,
      sourceCitations: [],
      conditions: Array.isArray(data.conditions) ? data.conditions : [],
      reopenWhen: Array.isArray(data.reopen_when) ? data.reopen_when : [],
      relations: Array.isArray(data.relations) ? data.relations : [],
      selectors: Array.isArray(data.selectors) ? data.selectors : [],
      checks: Array.isArray(data.checks) ? data.checks : [],
    };
    records.push(record);
    if (id && !recordsById.has(id)) recordsById.set(id, record);
  }

  for (const rec of records) {
    for (const rel of rec.relations) {
      if (rel && typeof rel === 'object' && typeof rel.target === 'string') {
        addEdge(
          rec.id,
          rel.target.trim(),
          String(rel.type ?? 'related'),
          String(rel.status ?? 'accepted'),
          rel.stops_at ? String(rel.stops_at) : null,
        );
      }
    }
    if (rec.kind === 'lens') {
      const matched = new Set();
      const selectorResults = [];
      for (const sel of rec.selectors) {
        const patterns = Array.isArray(sel?.patterns) ? sel.patterns : [];
        const files = projectFiles.filter((f) => matchesAnyGlob(f, patterns));
        selectorResults.push({ id: sel?.id ?? 'selector', role: sel?.role ?? '', patterns, files });
        files.forEach((f) => matched.add(f));
      }
      lensMatches.set(rec.id, { files: [...matched].sort(), selectors: selectorResults });
    }
  }

  return {
    rootDir: absRoot,
    conceptorDir: resolve(absRoot, cRel),
    records,
    recordsById,
    duplicateIds: [],
    parseErrors: [],
    sourceFiles,
    sourcesDirExists: sourceFiles.size > 0,
    projectFiles,
    outgoing,
    incoming,
    lensMatches,
    termIndex: new Map(),
    banTerms: [],
  };
}

function loadCodeGraphFromGitRef(rootDir, gitRef, overlayRef = null, overlayFiles = []) {
  const projectFiles = new Set(listGitFiles(rootDir, gitRef));
  const overrides = new Map();

  for (const f of projectFiles) {
    const role = classifyFileRole(f);
    if (role !== 'code' && role !== 'test') continue;
    const text = readGitFile(rootDir, gitRef, f);
    if (text !== null) overrides.set(f, text);
  }

  if (overlayRef) {
    for (const f of overlayFiles) {
      const text = readGitFile(rootDir, overlayRef, f);
      if (text !== null) {
        projectFiles.add(f);
        overrides.set(f, text);
      } else {
        projectFiles.delete(f);
        overrides.delete(f);
      }
    }
  }

  return buildCodeGraph(rootDir, [...projectFiles], overrides);
}

function normalizeConditionMap(rec) {
  const map = new Map();
  for (const c of rec?.conditions ?? []) {
    if (typeof c === 'object' && c) {
      map.set(String(c.id ?? 'rule'), String(c.text ?? '').trim());
    } else if (typeof c === 'string') {
      map.set(c, c);
    }
  }
  return map;
}

function normalizeRelationSet(rec) {
  return new Set(
    (rec?.relations ?? [])
      .filter((r) => r && typeof r === 'object' && typeof r.target === 'string')
      .map((r) => `${r.type ?? 'related'}->${r.target.trim()}|${r.status ?? 'accepted'}|${r.stops_at ?? ''}`),
  );
}

function normalizePremiseSet(rec) {
  return new Set(
    (rec?.reopenWhen ?? []).map((rw) =>
      typeof rw === 'object' && rw ? `${rw.id ?? 'reopen'}:${String(rw.text ?? '').trim()}` : String(rw).trim(),
    ),
  );
}

function getDiffStats(rootDir, baseRef, headRef) {
  const args = headRef
    ? ['diff', '--no-renames', '--numstat', `${baseRef}..${headRef}`]
    : ['diff', '--no-renames', '--numstat', baseRef];
  const res = runGit(rootDir, args);
  const changedFiles = [];
  let insertions = 0;
  let deletions = 0;
  if (res.status === 0 && res.stdout) {
    for (const line of res.stdout.split(/\r?\n/)) {
      if (!line.trim()) continue;
      const parts = line.split('\t');
      if (parts.length < 3) continue;
      const ins = parts[0] === '-' ? 0 : Number(parts[0]) || 0;
      const del = parts[1] === '-' ? 0 : Number(parts[1]) || 0;
      const file = toPosixPath(parts[2]);
      insertions += ins;
      deletions += del;
      changedFiles.push(file);
    }
  }
  return { filesChanged: changedFiles.length, insertions, deletions, changedFiles };
}

function parseRange(rangeStr) {
  if (!rangeStr) return { baseRef: 'HEAD', headRef: null };
  const match = String(rangeStr).match(/\.{2,3}/);
  if (!match) return { baseRef: String(rangeStr), headRef: null };
  const baseRef = String(rangeStr).slice(0, match.index) || 'HEAD';
  const headRef = String(rangeStr).slice(match.index + match[0].length) || 'HEAD';
  return { baseRef, headRef };
}

export function computeMeaningDiff(rootDir, options = {}) {
  const absRoot = resolve(rootDir);
  const conceptorDirRel = options.conceptorDir ?? '.conceptor';
  const { baseRef, headRef } = parseRange(options.range ?? 'HEAD');

  const baseGraph = loadConceptorGraphFromGitRef(absRoot, baseRef, conceptorDirRel);
  const headGraph = headRef
    ? loadConceptorGraphFromGitRef(absRoot, headRef, conceptorDirRel)
    : loadConceptorGraph(absRoot, conceptorDirRel);
  const headCodeGraph = headRef
    ? loadCodeGraphFromGitRef(absRoot, headRef)
    : buildCodeGraph(absRoot, headGraph.projectFiles);

  const stats = getDiffStats(absRoot, baseRef, headRef);

  const added = [];
  const retired = [];
  const evolved = [];
  const reworded = [];
  const broken = [];

  const allConceptIds = new Set([
    ...baseGraph.records.filter((r) => r.kind === 'concept').map((r) => r.id),
    ...headGraph.records.filter((r) => r.kind === 'concept').map((r) => r.id),
  ]);

  for (const cid of [...allConceptIds].sort()) {
    const b = baseGraph.recordsById.get(cid);
    const h = headGraph.recordsById.get(cid);

    if (!b && h && h.status === 'accepted') {
      added.push({ conceptId: cid, summary: `New accepted concept [[${cid}]]: ${h.title}` });
      continue;
    }
    if (b && b.status === 'accepted' && (!h || h.status === 'retired')) {
      retired.push({ conceptId: cid, summary: `Retired concept [[${cid}]]` });
      continue;
    }
    if (!b || !h) continue;
    if (b.status !== 'accepted' && h.status === 'accepted') {
      evolved.push({ conceptId: cid, summary: `Promoted [[${cid}]] (${b.status} -> accepted)` });
      continue;
    }
    if (b.status !== 'accepted' && h.status !== 'accepted') continue;

    const bConds = normalizeConditionMap(b);
    const hConds = normalizeConditionMap(h);
    const bRels = normalizeRelationSet(b);
    const hRels = normalizeRelationSet(h);
    const bPrem = normalizePremiseSet(b);
    const hPrem = normalizePremiseSet(h);

    const changes = [];
    for (const [k, v] of hConds.entries()) {
      if (!bConds.has(k)) changes.push(`added condition ${cid}#${k}`);
      else if (bConds.get(k) !== v) changes.push(`changed condition ${cid}#${k}`);
    }
    for (const k of bConds.keys()) {
      if (!hConds.has(k)) changes.push(`removed condition ${cid}#${k}`);
    }
    for (const r of hRels) if (!bRels.has(r)) changes.push(`added relation ${r.split('|')[0]}`);
    for (const r of bRels) if (!hRels.has(r)) changes.push(`removed relation ${r.split('|')[0]}`);
    for (const p of hPrem) if (!bPrem.has(p)) changes.push(`added reopen_when ${p.split(':')[0]}`);
    for (const p of bPrem) if (!hPrem.has(p)) changes.push(`removed reopen_when ${p.split(':')[0]}`);

    if (changes.length > 0) {
      evolved.push({ conceptId: cid, summary: `[[${cid}]]: ${changes.join('; ')}`, changes });
    } else if (b.title !== h.title || b.body.trim() !== h.body.trim()) {
      reworded.push({ conceptId: cid, summary: `Reworded prose/title in [[${cid}]] (conditions & relations unchanged)` });
    }
  }

  // Silent Lens Wipe detection: an accepted Lens matched files before, now matches 0 while concept stays accepted.
  for (const lens of headGraph.records) {
    if (lens.kind !== 'lens' || lens.status !== 'accepted') continue;
    const baseLensFiles = baseGraph.lensMatches.get(lens.id)?.files ?? [];
    const headLensFiles = headGraph.lensMatches.get(lens.id)?.files ?? [];
    if (baseLensFiles.length > 0 && headLensFiles.length === 0) {
      const stillAccepted = lens.conditions.some((ref) => {
        const cid = String(ref).split('#')[0].trim();
        return headGraph.recordsById.get(cid)?.status === 'accepted';
      });
      if (stillAccepted) {
        broken.push({
          kind: 'silent-lens-wipe',
          summary: `Lens [[${lens.id}]] lost all ${baseLensFiles.length} matched file(s) while its concept(s) remain accepted.`,
        });
      }
    }
  }

  // Negative Firewall violations on headGraph.
  const firewallViolations = computeNegativeFirewallViolations(headGraph, headCodeGraph);
  for (const v of firewallViolations) {
    broken.push({ kind: 'negative-firewall', summary: v.message });
  }

  // Working tree ban checks on changed files.
  if (!headRef && stats.changedFiles.length > 0) {
    const check = checkStore(headGraph, { targetFiles: stats.changedFiles, codeGraph: headCodeGraph });
    for (const err of check.errors) {
      if (err.startsWith('negative-firewall:')) continue;
      broken.push({ kind: 'store-check', summary: err });
    }
  }

  const verifiedConditions = headGraph.records
    .filter((r) => r.kind === 'concept' && r.status === 'accepted')
    .reduce((acc, r) => acc + r.conditions.length, 0);

  let verdict = 'unchanged';
  if (broken.length > 0) verdict = 'break';
  else if (added.length > 0 || retired.length > 0 || evolved.length > 0) verdict = 'evolution';
  else if (reworded.length > 0 && stats.filesChanged === 0) verdict = 'rewording';
  else if (stats.filesChanged > 0) verdict = 'realization';

  return {
    baseRef,
    headRef: headRef ?? 'WORKING_TREE',
    stats,
    verdict,
    verifiedConditions,
    added,
    retired,
    evolved,
    reworded,
    broken,
    collisions: [],
  };
}

export function computeParallelCollision(rootDir, rangeA, rangeB, options = {}) {
  const absRoot = resolve(rootDir);
  const conceptorDirRel = options.conceptorDir ?? '.conceptor';
  const diffA = computeMeaningDiff(absRoot, { range: rangeA, conceptorDir: conceptorDirRel });
  const diffB = computeMeaningDiff(absRoot, { range: rangeB, conceptorDir: conceptorDirRel });

  const collisions = [];
  const headGraphA =
    diffA.headRef === 'WORKING_TREE'
      ? loadConceptorGraph(absRoot, conceptorDirRel)
      : loadConceptorGraphFromGitRef(absRoot, diffA.headRef, conceptorDirRel);
  const headGraphB =
    diffB.headRef === 'WORKING_TREE'
      ? loadConceptorGraph(absRoot, conceptorDirRel)
      : loadConceptorGraphFromGitRef(absRoot, diffB.headRef, conceptorDirRel);

  const mutatedConceptsA = new Set([
    ...diffA.evolved.map((x) => x.conceptId),
    ...diffA.retired.map((x) => x.conceptId),
  ]);
  const mutatedConceptsB = new Set([
    ...diffB.evolved.map((x) => x.conceptId),
    ...diffB.retired.map((x) => x.conceptId),
  ]);

  // 1. Contradictory meaning mutation on same concept.
  for (const cid of mutatedConceptsA) {
    if (mutatedConceptsB.has(cid)) {
      collisions.push({
        kind: 'contradictory-meaning',
        conceptId: cid,
        summary: `Both ${rangeA} and ${rangeB} mutate accepted concept [[${cid}]].`,
      });
    }
  }

  // 2. Concept-code premise skew across disjoint files.
  const conceptsTouchedByCode = (graph, files) => {
    const out = new Set();
    for (const rec of graph.records) {
      if (rec.kind !== 'lens' || rec.status !== 'accepted') continue;
      const matched = graph.lensMatches.get(rec.id)?.files ?? [];
      if (matched.some((f) => files.includes(f))) {
        for (const c of rec.conditions) {
          const cid = String(c).split('#')[0].trim();
          if (cid) out.add(cid);
        }
      }
    }
    return out;
  };

  const expandOneHop = (graph, conceptIds) => {
    const out = new Set(conceptIds);
    for (const cid of conceptIds) {
      for (const e of graph.outgoing.get(cid) ?? []) out.add(e.to);
      for (const e of graph.incoming.get(cid) ?? []) out.add(e.from);
    }
    return out;
  };

  const codeConceptsB = conceptsTouchedByCode(headGraphB, diffB.stats.changedFiles);
  const blastA = expandOneHop(headGraphA, mutatedConceptsA);
  for (const cid of codeConceptsB) {
    if (blastA.has(cid) && !mutatedConceptsB.has(cid)) {
      collisions.push({
        kind: 'premise-skew',
        conceptId: cid,
        summary: `${rangeA} changes meaning of [[${[...mutatedConceptsA].join(', ')}]] while ${rangeB} edits code governed by [[${cid}]] under the old premise.`,
      });
    }
  }

  const codeConceptsA = conceptsTouchedByCode(headGraphA, diffA.stats.changedFiles);
  const blastB = expandOneHop(headGraphB, mutatedConceptsB);
  for (const cid of codeConceptsA) {
    if (blastB.has(cid) && !mutatedConceptsA.has(cid)) {
      collisions.push({
        kind: 'premise-skew',
        conceptId: cid,
        summary: `${rangeB} changes meaning of [[${[...mutatedConceptsB].join(', ')}]] while ${rangeA} edits code governed by [[${cid}]] under the old premise.`,
      });
    }
  }

  // 3. Cross-branch transitive negative firewall breach (zero git conflict, green alone, illegal combined).
  const mergedCodeGraph =
    diffA.headRef === 'WORKING_TREE'
      ? buildCodeGraph(absRoot, headGraphA.projectFiles)
      : loadCodeGraphFromGitRef(
          absRoot,
          diffA.headRef,
          diffB.headRef === 'WORKING_TREE' ? null : diffB.headRef,
          diffB.stats.changedFiles,
        );
  const mergedFirewall = computeNegativeFirewallViolations(headGraphA, mergedCodeGraph);
  const existingKeys = new Set([
    ...diffA.broken.map((b) => b.summary),
    ...diffB.broken.map((b) => b.summary),
  ]);
  for (const v of mergedFirewall) {
    if (!existingKeys.has(v.message)) {
      collisions.push({
        kind: 'cross-branch-firewall',
        conceptId: v.sourceConceptId,
        summary: `Combined branches create forbidden import chain (${v.message}) even though neither branch violated it alone.`,
      });
    }
  }

  const fileOverlap = diffA.stats.changedFiles.filter((f) => diffB.stats.changedFiles.includes(f));

  return {
    mode: 'parallel',
    rangeA,
    rangeB,
    textualFileOverlap: fileOverlap,
    diffA,
    diffB,
    collisions,
    ok: collisions.length === 0 && diffA.broken.length === 0 && diffB.broken.length === 0,
  };
}

export function formatMeaningDiffMarkdown(result) {
  if (result.mode === 'parallel') {
    const lines = [
      `PARALLEL WORKTREE SEMANTIC MERGE CHECK: ${result.rangeA}  vs  ${result.rangeB}`,
      `Textual file overlap: ${result.textualFileOverlap.length} file(s)`,
      `Semantic collisions: ${result.collisions.length}`,
      '',
    ];
    if (result.collisions.length === 0) {
      lines.push('OK -- no cross-branch semantic collisions detected.');
    } else {
      for (const c of result.collisions) {
        lines.push(`!! COLLISION [${c.kind}]: ${c.summary}`);
      }
    }
    return lines.join('\n');
  }

  const lines = [
    `  ${result.stats.filesChanged} files changed (+${result.stats.insertions} / -${result.stats.deletions} LOC)`,
    `  Meaning Diff: ${result.added.length} added, ${result.evolved.length} evolved, ${result.retired.length} retired, ${result.broken.length} breaks (${result.verifiedConditions} accepted conditions)`,
  ];

  if (result.verdict === 'realization') {
    lines.push('  = REALIZATION  0 relations moved -- pure implementation change.');
  }
  for (const a of result.added) lines.push(`  + ADDED    ${a.summary}`);
  for (const e of result.evolved) lines.push(`  ~ EVOLVED  ${e.summary}`);
  for (const r of result.retired) lines.push(`  - RETIRED  ${r.summary}`);
  for (const w of result.reworded) lines.push(`  . REWORDED ${w.summary}`);
  for (const b of result.broken) lines.push(`  ! BROKEN   [${b.kind}] ${b.summary}`);

  return lines.join('\n');
}
