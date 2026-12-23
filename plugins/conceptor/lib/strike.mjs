import { basename, extname } from 'node:path';
import { buildCodeGraph } from './callgraph.mjs';
import { scoreOverlap, tokenize } from './frustum.mjs';
import { toPosixPath } from './glob.mjs';

function matchConceptIdsInClause(graph, clauseText) {
  const lower = String(clauseText ?? '').toLowerCase().trim();
  if (!lower) return [];
  const hits = new Map();

  for (const [termKey, recId] of graph.termIndex.entries()) {
    const rec = graph.recordsById.get(recId);
    if (!rec || rec.kind !== 'concept' || rec.status === 'retired') continue;
    const escaped = termKey.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const spaced = termKey.replace(/[-_]+/g, '[\\s_-]+');
    if (
      new RegExp(`\\b${escaped}\\b`, 'i').test(lower) ||
      new RegExp(`\\b${spaced}\\b`, 'i').test(lower)
    ) {
      hits.set(recId, (hits.get(recId) ?? 0) + 10);
    }
  }

  const clauseTokens = new Set(tokenize(lower));
  if (hits.size === 0 && clauseTokens.size > 0) {
    for (const rec of graph.records) {
      if (rec.kind !== 'concept' || rec.status === 'retired') continue;
      const haystack = `${rec.id.replace(/[-_]/g, ' ')} ${rec.title}`;
      const score = scoreOverlap(clauseTokens, haystack);
      if (score >= 3) hits.set(rec.id, score);
    }
  }

  return [...hits.entries()]
    .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
    .map(([id]) => id);
}

function parseStrikeIntent(graph, prompt, explicitRetireIds = []) {
  const retired = new Set();
  for (const id of explicitRetireIds) {
    const clean = String(id ?? '').trim();
    if (clean && graph.recordsById.has(clean)) retired.add(clean);
  }

  const text = String(prompt ?? '').trim();
  let replacementTarget = null;
  let preservedClause = '';

  const replaceMatch = text.match(
    /\b(?:replace|swap|migrate)\s+(.+?)\s+(?:with|for|to|into)\s+([^,;.]+)/i,
  );
  if (replaceMatch) {
    const oldPart = replaceMatch[1].trim();
    replacementTarget = replaceMatch[2].trim();
    const matched = matchConceptIdsInClause(graph, oldPart);
    if (matched.length > 0) retired.add(matched[0]);
  }

  const clauses = text.split(/[,;]+|\b(?:but|while)\b/i).map((c) => c.trim()).filter(Boolean);
  for (const clause of clauses) {
    if (/^\s*(?:keep|preserve|retain)\b/i.test(clause)) {
      preservedClause += ` ${clause}`;
      continue;
    }
    const retireMatch = clause.match(
      /\b(?:scrap|remove|drop|delete|retire|kill|sunset|close|eliminate)\s+(?:the\s+)?(.+)/i,
    );
    if (retireMatch) {
      const matched = matchConceptIdsInClause(graph, retireMatch[1]);
      if (matched.length > 0) retired.add(matched[0]);
    }
  }

  if (preservedClause) {
    const preservedIds = new Set(matchConceptIdsInClause(graph, preservedClause));
    for (const pid of preservedIds) {
      if (!explicitRetireIds.includes(pid)) retired.delete(pid);
    }
  }

  return {
    retiredConceptIds: [...retired],
    replacementTarget,
  };
}

export function computeStrike(graph, options = {}) {
  const prompt = String(options.prompt ?? '').trim();
  const explicitRetire = (options.retireIds ?? []).filter(Boolean);
  const codeGraph = options.codeGraph ?? buildCodeGraph(graph.rootDir, graph.projectFiles);

  const { retiredConceptIds, replacementTarget } = parseStrikeIntent(graph, prompt, explicitRetire);
  const retiredSet = new Set(retiredConceptIds);

  // Pass 1: [VAPORIZE] exclusive justification closure.
  const retiredLenses = [];
  const protectedBySurvivingOnlyLens = new Set();
  const mixedLensFiles = new Set();
  const candidateVaporizeFiles = new Set();
  const vaporizeChecks = [];

  for (const rec of graph.records) {
    if (rec.kind !== 'lens' || rec.status !== 'accepted') continue;
    const condConcepts = rec.conditions
      .filter((c) => typeof c === 'string')
      .map((c) => c.split('#')[0].trim())
      .filter(Boolean);
    const matchedFiles = graph.lensMatches.get(rec.id)?.files ?? [];
    const touchesRetired = condConcepts.some((cid) => retiredSet.has(cid));
    const allRetired = condConcepts.length > 0 && condConcepts.every((cid) => retiredSet.has(cid));

    if (allRetired) {
      retiredLenses.push(rec.id);
      for (const f of matchedFiles) {
        if (codeGraph.roleOf.get(f) === 'code') candidateVaporizeFiles.add(f);
      }
      for (const chk of rec.checks) {
        vaporizeChecks.push(`${rec.id}/${chk.id}`);
      }
    } else if (!touchesRetired) {
      for (const f of matchedFiles) {
        if (codeGraph.roleOf.get(f) === 'code') protectedBySurvivingOnlyLens.add(f);
      }
    } else {
      for (const f of matchedFiles) {
        if (codeGraph.roleOf.get(f) !== 'code') continue;
        const stem = basename(f, extname(f)).toLowerCase();
        const matchesRetiredHost = [...retiredSet].some((rid) => {
          const ridLower = rid.toLowerCase();
          const primary = ridLower.split('-')[0];
          return (
            (stem.length >= 4 && ridLower.includes(stem)) ||
            (primary.length >= 4 && stem.includes(primary))
          );
        });
        if (matchesRetiredHost) {
          candidateVaporizeFiles.add(f);
        } else {
          mixedLensFiles.add(f);
        }
      }
      for (const chk of rec.checks) {
        const chkConds = Array.isArray(chk?.conditions) ? chk.conditions : [];
        if (chkConds.length > 0 && chkConds.every((c) => retiredSet.has(String(c).split('#')[0].trim()))) {
          vaporizeChecks.push(`${rec.id}/${chk.id}`);
        }
      }
    }
  }

  for (const explicitFile of options.files ?? []) {
    const norm = toPosixPath(explicitFile);
    if (codeGraph.roleOf.get(norm) === 'code') candidateVaporizeFiles.add(norm);
  }

  const survivingLensFiles = new Set([...protectedBySurvivingOnlyLens, ...mixedLensFiles]);
  const vaporizeCodeSet = new Set(
    [...candidateVaporizeFiles].filter((f) => !protectedBySurvivingOnlyLens.has(f) && !mixedLensFiles.has(f)),
  );

  // Prune any file still imported by a surviving production module (fixed-point).
  let pruned = true;
  while (pruned) {
    pruned = false;
    for (const f of [...vaporizeCodeSet]) {
      const hasSurvivingImporter = [...(codeGraph.importedBy.get(f) ?? [])].some(
        (imp) => codeGraph.roleOf.get(imp) === 'code' && !vaporizeCodeSet.has(imp),
      );
      if (hasSurvivingImporter) {
        vaporizeCodeSet.delete(f);
        pruned = true;
      }
    }
  }

  // Expand downward into helper modules imported ONLY by vaporized code.
  let expanded = true;
  while (expanded) {
    expanded = false;
    for (const vf of [...vaporizeCodeSet]) {
      for (const dep of codeGraph.importsOf.get(vf) ?? []) {
        if (codeGraph.roleOf.get(dep) !== 'code' || vaporizeCodeSet.has(dep) || survivingLensFiles.has(dep)) {
          continue;
        }
        const prodImporters = [...(codeGraph.importedBy.get(dep) ?? [])].filter(
          (imp) => codeGraph.roleOf.get(imp) === 'code',
        );
        if (prodImporters.length > 0 && prodImporters.every((imp) => vaporizeCodeSet.has(imp))) {
          vaporizeCodeSet.add(dep);
          expanded = true;
        }
      }
    }
  }

  const vaporizeTestFiles = [];
  for (const f of codeGraph.files) {
    if (codeGraph.roleOf.get(f) !== 'test') continue;
    const prodImports = [...(codeGraph.importsOf.get(f) ?? [])].filter((t) => codeGraph.roleOf.get(t) === 'code');
    if (prodImports.length > 0 && prodImports.every((t) => vaporizeCodeSet.has(t))) {
      vaporizeTestFiles.push(f);
    }
  }

  // Pass 2: [TRANSPLANT] & [REOPENED] & [TRIPWIRE].
  const transplants = [];
  const reopened = [];
  const untouched = [];
  const seenReopened = new Set();
  const seenTransplant = new Set();

  for (const rid of retiredSet) {
    const neighbors = [
      ...(graph.outgoing.get(rid) ?? []).map((e) => ({ id: e.to, edge: e, dir: 'out' })),
      ...(graph.incoming.get(rid) ?? []).map((e) => ({ id: e.from, edge: e, dir: 'in' })),
    ];
    for (const { id: nid, edge } of neighbors) {
      if (retiredSet.has(nid)) continue;
      const nrec = graph.recordsById.get(nid);
      if (!nrec || nrec.kind !== 'concept' || nrec.status !== 'accepted') continue;
      if (edge.type === 'mentions') continue;

      if (edge.stopsAt) {
        untouched.push({
          conceptId: nid,
          reason: `Boundary stops_at: ${edge.stopsAt}`,
        });
        continue;
      }

      if (replacementTarget) {
        if (!seenTransplant.has(nid)) {
          seenTransplant.add(nid);
          const condSummary = nrec.conditions
            .map((c) => (typeof c === 'object' ? `${nid}#${c.id}` : String(c)))
            .join(', ');
          transplants.push({
            conceptId: nid,
            conditions: condSummary || nid,
            target: replacementTarget,
            reason: `Surviving [[${nid}]] (${edge.type} retired [[${rid}]]) must re-bind to '${replacementTarget}'.`,
          });
        }
      } else if (!seenReopened.has(nid)) {
        seenReopened.add(nid);
        reopened.push({
          conceptId: nid,
          retiredPartner: rid,
          relationType: edge.type,
          reason: `Surviving [[${nid}]] was coupled (${edge.type}) to retired [[${rid}]]. Confirm with owner whether its restriction relaxes or stays for a new reason.`,
        });
      }
    }

    // Also inspect surviving concepts that shared a Lens with a vaporized file.
    for (const rec of graph.records) {
      if (rec.kind !== 'lens' || rec.status !== 'accepted') continue;
      const matched = graph.lensMatches.get(rec.id)?.files ?? [];
      const lostFile = matched.some((f) => vaporizeCodeSet.has(f));
      if (!lostFile) continue;
      for (const condRef of rec.conditions) {
        if (typeof condRef !== 'string') continue;
        const cid = condRef.split('#')[0].trim();
        if (retiredSet.has(cid) || seenTransplant.has(cid)) continue;
        const crec = graph.recordsById.get(cid);
        if (!crec || crec.status !== 'accepted') continue;
        if (replacementTarget) {
          seenTransplant.add(cid);
          transplants.push({
            conceptId: cid,
            conditions: condRef,
            target: replacementTarget,
            reason: `Condition ${condRef} lost its host code in Lens [[${rec.id}]] and must bind to '${replacementTarget}'.`,
          });
        }
      }
    }
  }

  // Far-field reopen_when tripwires across ALL accepted concepts.
  const queryTokens = new Set(tokenize(prompt));
  const tripwires = [];
  if (queryTokens.size > 0) {
    for (const rec of graph.records) {
      if (rec.kind !== 'concept' || rec.status !== 'accepted') continue;
      for (const rw of rec.reopenWhen) {
        const rwId = typeof rw === 'object' ? rw.id ?? 'reopen' : 'reopen';
        const rwText = typeof rw === 'object' ? rw.text ?? '' : String(rw);
        const score = scoreOverlap(queryTokens, `${rec.id} ${rwId} ${rwText}`);
        if (score >= 4) {
          tripwires.push({
            conceptId: rec.id,
            premiseId: rwId,
            ref: `${rec.id}#${rwId}`,
            text: rwText,
            score,
          });
        }
      }
    }
    tripwires.sort((a, b) => b.score - a.score || a.ref.localeCompare(b.ref));
  }

  // Untouched surviving concepts outside the blast radius.
  const touchedIds = new Set([
    ...retiredSet,
    ...transplants.map((t) => t.conceptId),
    ...reopened.map((r) => r.conceptId),
    ...tripwires.map((t) => t.conceptId),
    ...untouched.map((u) => u.conceptId),
  ]);
  for (const rec of graph.records) {
    if (rec.kind !== 'concept' || rec.status !== 'accepted') continue;
    if (touchedIds.has(rec.id)) continue;
    untouched.push({
      conceptId: rec.id,
      reason: 'Unaffected by this strike.',
    });
  }

  return {
    prompt,
    previewOnly: true,
    retiredConceptIds,
    replacementTarget,
    vaporize: {
      lenses: retiredLenses.sort(),
      codeFiles: [...vaporizeCodeSet].sort(),
      testFiles: vaporizeTestFiles.sort(),
      checks: [...new Set(vaporizeChecks)].sort(),
    },
    transplants,
    reopened,
    tripwires,
    untouched,
  };
}

export function formatStrikeMarkdown(strike) {
  const lines = [
    `ORBITAL STRIKE PREVIEW  (0 files edited)`,
    `Prompt: "${strike.prompt || '(none)'}"`,
    '-'.repeat(75),
  ];

  const hasVaporize =
    strike.vaporize.codeFiles.length > 0 ||
    strike.vaporize.testFiles.length > 0 ||
    strike.retiredConceptIds.length > 0;
  if (hasVaporize) {
    lines.push('[VAPORIZE]');
    if (strike.retiredConceptIds.length > 0) {
      lines.push(`  Concepts retiring: ${strike.retiredConceptIds.map((c) => `[[${c}]]`).join(', ')}`);
    }
    if (strike.vaporize.codeFiles.length > 0) {
      lines.push(`  Code files: ${strike.vaporize.codeFiles.join(', ')}`);
    }
    if (strike.vaporize.testFiles.length > 0) {
      lines.push(`  Orphaned witness tests: ${strike.vaporize.testFiles.join(', ')}`);
    }
    if (strike.vaporize.checks.length > 0) {
      lines.push(`  Retired checks: ${strike.vaporize.checks.join(', ')}`);
    }
  } else {
    lines.push('[VAPORIZE]  (none -- no concepts or code files lose sole justification)');
  }

  if (strike.transplants.length > 0) {
    lines.push('', '[TRANSPLANT]');
    for (const t of strike.transplants) {
      lines.push(`  ${t.conditions} -> ${t.target}`);
      lines.push(`    ${t.reason}`);
    }
  }

  if (strike.reopened.length > 0) {
    lines.push('', '[REOPENED]');
    for (const r of strike.reopened) {
      lines.push(`  [[${r.conceptId}]] (partner [[${r.retiredPartner}]] retired)`);
      lines.push(`    ${r.reason}`);
    }
  }

  if (strike.tripwires.length > 0) {
    lines.push('', '[TRIPWIRE]');
    for (const tw of strike.tripwires) {
      lines.push(`  ${tw.ref}: ${tw.text}`);
    }
  }

  if (strike.untouched.length > 0) {
    lines.push('', '[UNTOUCHED]');
    for (const u of strike.untouched.slice(0, 8)) {
      lines.push(`  [[${u.conceptId}]]: ${u.reason}`);
    }
    if (strike.untouched.length > 8) {
      lines.push(`  ...and ${strike.untouched.length - 8} more unaffected accepted concepts.`);
    }
  }

  return lines.join('\n');
}
