import { spawnSync } from 'node:child_process';
import { basename } from 'node:path';
import { matchesAnyGlob, toPosixPath } from './glob.mjs';
import { extractSourceExcerpt } from './graph.mjs';

export const FACET_TERMS = [
  ['public', 'export', 'visible', 'audience', 'listener', 'website', 'catalog', 'search'],
  ['save', 'store', 'persist', 'database', 'storage', 'offline', 'tag', 'card', 'sync'],
  ['time', 'latency', 'clock', 'audio', 'realtime', 'tempo', 'millisecond', 'expire'],
  ['cost', 'price', 'write', 'rate', 'quota', 'billing', 'token', 'economical'],
  ['auth', 'provenance', 'evidence', 'reward', 'grade', 'score', 'blind', 'assessment'],
  ['delete', 'retire', 'archive', 'hold', 'remove', 'obsolete', 'cleanup', 'resume'],
];

export function tokenize(text) {
  return String(text ?? '')
    .toLowerCase()
    .split(/[^a-z0-9_-]+/)
    .filter((t) => t.length >= 3);
}

export function scoreOverlap(queryTokens, candidateText) {
  if (queryTokens.size === 0) return 0;
  const candidateTokens = new Set(tokenize(candidateText));
  let score = 0;
  for (const token of queryTokens) {
    if (candidateTokens.has(token)) score += 3;
  }
  for (const facet of FACET_TERMS) {
    const qHit = facet.some((w) => queryTokens.has(w));
    if (!qHit) continue;
    const cHit = facet.some((w) => candidateTokens.has(w));
    if (cHit) score += 2;
  }
  return score;
}

function collectDirtyGitFiles(rootDir) {
  try {
    const res = spawnSync(
      'git',
      ['--no-optional-locks', '-c', 'core.fsmonitor=false', '--no-pager', 'status', '--porcelain=v1', '-z', '--untracked-files=all', '--no-renames'],
      { cwd: rootDir, encoding: 'utf8', timeout: 5000, windowsHide: true, shell: false },
    );
    if (res.status !== 0 || res.error) return null;
    return res.stdout.split('\0').filter(Boolean).map((line) => toPosixPath(line.slice(3)));
  } catch {
    return null;
  }
}

export function findBanHitsInText(graph, text, targetFiles = []) {
  const hits = [];
  const lower = String(text ?? '').toLowerCase();
  if (!lower) return hits;
  for (const entry of graph.banTerms) {
    const re = new RegExp(`\\b${entry.term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\b`, 'i');
    if (!re.test(lower)) continue;
    if (entry.scope && targetFiles.length > 0) {
      const scoped = targetFiles.some((f) => matchesAnyGlob(f, entry.scope));
      if (!scoped) continue;
    }
    hits.push(entry);
  }
  return hits;
}

function matchFilesToLensesAndPatterns(graph, files) {
  const lensIds = new Set();
  const patternIds = new Set();
  for (const rawFile of files) {
    const file = toPosixPath(rawFile);
    for (const record of graph.records) {
      if (record.kind === 'lens') {
        const matched = record.selectors.some((s) => matchesAnyGlob(file, s?.patterns ?? []));
        if (matched) lensIds.add(record.id);
      } else if (record.kind === 'pattern') {
        if (Array.isArray(record.data.paths) && matchesAnyGlob(file, record.data.paths)) {
          patternIds.add(record.id);
        }
      }
    }
  }
  for (const record of graph.records) {
    if (record.kind !== 'pattern') continue;
    const pLenses = [];
    if (typeof record.data.lens === 'string') pLenses.push(record.data.lens.trim());
    if (Array.isArray(record.data.lenses)) pLenses.push(...record.data.lenses);
    if (pLenses.some((lid) => lensIds.has(lid))) patternIds.add(record.id);
  }
  return { lensIds: [...lensIds], patternIds: [...patternIds] };
}

export function computeFrustum(graph, options = {}) {
  const budgetTokens = Number(options.budgetTokens ?? 3500);
  const budgetChars = Math.max(800, budgetTokens * 4);
  const prompt = String(options.prompt ?? '');
  const gitFiles = options.gitDiff ? collectDirtyGitFiles(graph.rootDir) : [];
  const files = [...new Set([...(options.files ?? []).map(toPosixPath), ...(gitFiles ?? [])])];
  const explicitTerms = (options.terms ?? []).map((t) => String(t).trim().toLowerCase()).filter(Boolean);

  const focalIds = new Set();
  const { lensIds: matchedLensIds, patternIds: matchedPatternIds } = matchFilesToLensesAndPatterns(graph, files);

  const terms = new Map([...graph.discoveryTerms, ...graph.termIndex]);
  for (const term of explicitTerms) {
    const resolved = terms.get(term);
    if (resolved) focalIds.add(resolved);
  }

  const promptLower = prompt.toLowerCase();
  for (const [termKey, recordId] of terms) {
    if (promptLower.includes(`[[${termKey}`) || new RegExp(`\\b${termKey.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\b`, 'i').test(promptLower)) {
      focalIds.add(recordId);
    }
  }

  for (const lid of matchedLensIds) {
    const lens = graph.recordsById.get(lid);
    if (!lens) continue;
    for (const condRef of lens.conditions) {
      if (typeof condRef === 'string') {
        const cid = condRef.split('#')[0].trim();
        if (graph.recordsById.has(cid)) focalIds.add(cid);
      }
    }
  }
  for (const pid of matchedPatternIds) {
    const pat = graph.recordsById.get(pid);
    if (pat && Array.isArray(pat.data.concepts)) {
      for (const cid of pat.data.concepts) {
        if (graph.recordsById.has(cid)) focalIds.add(cid);
      }
    }
  }

  const queryTokens = new Set(tokenize(`${prompt} ${explicitTerms.join(' ')} ${files.join(' ')}`));
  if (focalIds.size < 3 && queryTokens.size > 0) {
    const ranked = graph.records
      .filter((r) => r.kind === 'concept' && r.status !== 'retired')
      .map((r) => {
        const haystack = [
          r.id,
          r.title,
          ...r.conditions.map((c) => (typeof c === 'string' ? c : c?.text ?? '')),
          ...r.reopenWhen.map((rw) => (typeof rw === 'string' ? rw : rw?.text ?? '')),
          ...r.headings.map((h) => h.raw),
        ].join(' ');
        return { id: r.id, score: scoreOverlap(queryTokens, haystack) };
      })
      .filter((x) => x.score > 0)
      .sort((a, b) => b.score - a.score);
    for (const item of ranked.slice(0, 3)) focalIds.add(item.id);
  }

  const distances = new Map();
  const edgeReasons = new Map();
  const queue = [];
  for (const id of focalIds) {
    if (graph.recordsById.has(id)) {
      distances.set(id, 0);
      queue.push(id);
    }
  }

  while (queue.length > 0) {
    const current = queue.shift();
    const dist = distances.get(current);
    if (dist >= 3) continue;
    const neighbors = [
      ...(graph.outgoing.get(current) ?? []).map((e) => ({ id: e.to, edge: e, dir: '->' })),
      ...(graph.incoming.get(current) ?? []).map((e) => ({ id: e.from, edge: e, dir: '<-' })),
    ];
    for (const { id: nextId, edge, dir } of neighbors) {
      if (!graph.recordsById.has(nextId)) continue;
      if (distances.has(nextId)) continue;
      distances.set(nextId, dist + 1);
      edgeReasons.set(nextId, { via: current, dir, type: edge.type, status: edge.status, stopsAt: edge.stopsAt });
      // Do not expand past an explicit isolation boundary.
      if (!edge.stopsAt) queue.push(nextId);
    }
  }

  const lines = [];
  let usedChars = 0;
  const append = (chunk) => {
    lines.push(chunk);
    usedChars += chunk.length + 1;
  };

  if (gitFiles === null) append('Git change scan unavailable. Supply affected paths with --files before relying on this slice.');
  const banHits = findBanHitsInText(graph, prompt, files);
  if (banHits.length > 0) {
    append('## Ban Warnings');
    for (const hit of banHits) {
      append(`- [${hit.severity.toUpperCase()}] \`${hit.term}\` (${hit.conceptId}): ${hit.reason}`);
    }
  }

  const hop01 = [...distances.entries()]
    .filter(([, d]) => d <= 1)
    .map(([id]) => graph.recordsById.get(id))
    .filter(Boolean);
  const hop2 = [...distances.entries()]
    .filter(([, d]) => d === 2)
    .map(([id]) => graph.recordsById.get(id))
    .filter(Boolean);
  const hop3 = [...distances.entries()]
    .filter(([, d]) => d === 3)
    .map(([id]) => id);

  const emittedIds = new Set();
  if (hop01.length > 0) {
    append('## Near-Field Frustum (Hop 0-1)');
    const maxBodyPerRecord = Math.max(400, Math.floor(budgetChars * 0.25));
    for (const rec of hop01) {
      if (usedChars > budgetChars * 0.72) break;
      emittedIds.add(rec.id);
      append(`### [[${rec.id}]] (${rec.kind}, ${rec.status}) -- ${rec.title}`);
      if (rec.kind === 'concept') {
        for (const cond of rec.conditions) {
          if (typeof cond === 'object' && cond) {
            append(`- ${rec.id}#${cond.id}: ${cond.text}`);
          } else if (typeof cond === 'string') {
            append(`- ${cond}`);
          }
        }
        for (const rw of rec.reopenWhen) {
          const text = typeof rw === 'string' ? rw : `${rw.id ?? 'reopen'}: ${rw.text}`;
          append(`- reopen_when: ${text}`);
        }
        const trimmedBody = rec.body.trim();
        if (trimmedBody) {
          const slice = trimmedBody.length > maxBodyPerRecord
            ? `${trimmedBody.slice(0, maxBodyPerRecord - 3)}...`
            : trimmedBody;
          append(slice);
        }
        const citations = new Map();
        for (const cit of rec.sourceCitations) {
          const key = JSON.stringify([cit.absPath, cit.anchor]);
          const date = basename(cit.absPath).match(/^\d{4}-\d{2}-\d{2}(?=[^0-9]|$)/)?.[0] ?? '';
          citations.set(key, { cit, date });
        }
        const ranked = [...citations.values()].map(({ cit, date }) => {
          const ex = extractSourceExcerpt(graph, cit, 1024);
          return { cit, ex, date, relevance: scoreOverlap(queryTokens, ex?.excerpt) };
        }).sort((a, b) => b.date.localeCompare(a.date));
        const best = ranked.filter((item) => item.ex).sort((a, b) => b.relevance - a.relevance)[0];
        if (best) ranked.unshift(...ranked.splice(ranked.indexOf(best), 1));
        const shown = new Set();
        for (const { cit, ex, date } of ranked) {
          if (!ex) continue;
          const excerpt = ex.excerpt.slice(0, 260).replace(/\n+/g, ' ');
          append(`> Source (${ex.relPath}${ex.anchor ? `#${ex.anchor}` : ''}): ${date ? '' : '[undated] '}${excerpt}${ex.excerpt.length > 260 ? ' [clipped]' : ''}`);
          shown.add(cit);
          if (shown.size === 2) break;
        }
        if (citations.size > shown.size) {
          const omitted = [...citations.values()].filter(({ cit }) => !shown.has(cit))
            .map(({ cit }) => typeof cit.raw === 'string' ? cit.raw : basename(cit.absPath) + (cit.anchor ? '#' + cit.anchor : ''));
          append(`- ${omitted.length} source reference(s) not shown: ${omitted.join(', ')}. Inspect ${rec.relPath} before deciding.`);
        }
      } else if (rec.kind === 'lens') {
        const patterns = rec.selectors.flatMap((s) => s.patterns ?? []).slice(0, 8);
        append(`- Conditions: ${rec.conditions.join(', ')}`);
        if (patterns.length > 0) append(`- Selectors: ${patterns.join(', ')}`);
        if (rec.checks.length > 0) {
          append(`- Checks: ${rec.checks.map((c) => `${c.id} (${c.command} ${(c.args ?? []).join(' ')})`).join('; ')}`);
        }
      } else if (rec.kind === 'pattern') {
        if (Array.isArray(rec.data.examples)) append(`- Examples: ${rec.data.examples.join('; ')}`);
        if (Array.isArray(rec.data.counterexamples)) append(`- Counterexamples: ${rec.data.counterexamples.join('; ')}`);
        if (Array.isArray(rec.data.alternatives)) append(`- Alternatives: ${rec.data.alternatives.join('; ')}`);
      }
    }
  }

  if (matchedPatternIds.length > 0) {
    const unlistedPatterns = matchedPatternIds.filter((pid) => !distances.has(pid) || distances.get(pid) > 1);
    if (unlistedPatterns.length > 0) {
      append('## Matched Patterns');
      for (const pid of unlistedPatterns) {
        const pat = graph.recordsById.get(pid);
        if (!pat) continue;
        append(`- [[${pat.id}]] (${pat.status}): ${pat.title}`);
        if (Array.isArray(pat.data.examples)) append(`  Examples: ${pat.data.examples.slice(0, 3).join('; ')}`);
        if (Array.isArray(pat.data.counterexamples)) append(`  Counterexamples: ${pat.data.counterexamples.slice(0, 2).join('; ')}`);
      }
    }
  }

  if (hop2.length > 0) {
    append('## Connected Neighbors (Hop 2)');
    for (const rec of hop2) {
      if (usedChars > budgetChars * 0.85) break;
      emittedIds.add(rec.id);
      const edge = edgeReasons.get(rec.id);
      const edgeTag = edge ? `${edge.via} ${edge.dir}[${edge.type}]` : 'linked';
      append(`- [[${rec.id}]] (${rec.kind}, ${rec.status}, via ${edgeTag}): ${rec.title}`);
      if (edge?.stopsAt) append(`  stops_at: ${edge.stopsAt}`);
      if (rec.kind === 'concept') {
        for (const cond of rec.conditions) {
          const text = typeof cond === 'object' ? `${rec.id}#${cond.id}: ${cond.text}` : String(cond);
          append(`  - ${text}`);
        }
        const h2 = rec.headings.filter((h) => h.level === 2).map((h) => h.raw);
        if (h2.length > 0) append(`  Sections: ${h2.join(' | ')}`);
      }
    }
  }

  if (hop3.length > 0) {
    append(`[Hop-3 adjacent: ${hop3.join(', ')}]`);
  }

  const omittedNearIds = [...hop01, ...hop2].filter((r) => !emittedIds.has(r.id)).map((r) => r.id);
  if (omittedNearIds.length) {
    append(`[Near-field records omitted by budget: ${omittedNearIds.join(', ')}. Read these records directly.]`);
  }
  const unvisitedAccepted = graph.records.filter(
    (r) => r.kind === 'concept' && r.status === 'accepted' && !emittedIds.has(r.id),
  );

  const radarItems = [];
  for (const rec of unvisitedAccepted) {
    for (const rw of rec.reopenWhen) {
      const text = typeof rw === 'string' ? rw : rw?.text ?? '';
      radarItems.push({
        conceptId: rec.id,
        priority: 100 + scoreOverlap(queryTokens, `${rec.id} ${text}`),
        line: `- [reopen_when] ${rec.id}: ${text}`,
      });
    }
    for (const cond of rec.conditions) {
      const cid = typeof cond === 'object' ? cond.id : 'rule';
      const text = typeof cond === 'object' ? cond.text : String(cond);
      radarItems.push({
        conceptId: rec.id,
        priority: scoreOverlap(queryTokens, `${rec.id} ${rec.title} ${text}`),
        line: `- ${rec.id}#${cid}: ${text}`,
      });
    }
  }
  radarItems.sort((a, b) => b.priority - a.priority || a.conceptId.localeCompare(b.conceptId));

  const includedRadarConcepts = new Set();
  const emittedRadar = [];
  for (const item of radarItems) {
    if (usedChars + item.line.length + 120 > budgetChars) break;
    emittedRadar.push(item.line);
    usedChars += item.line.length + 1;
    includedRadarConcepts.add(item.conceptId);
  }

  if (emittedRadar.length > 0) {
    append('## Far-Field Premise & Invariant Radar');
    for (const line of emittedRadar) lines.push(line);
  }

  const omittedConceptIds = unvisitedAccepted
    .map((r) => r.id)
    .filter((id) => !includedRadarConcepts.has(id))
    .sort();
  if (omittedConceptIds.length > 0) {
    append(`[Unvisited accepted concepts (names only -- inspect if relevant): ${omittedConceptIds.join(', ')}]`);
  }

  const text = lines.join('\n');
  return {
    text,
    gitDiffUnavailable: gitFiles === null,
    focalIds: [...focalIds],
    matchedLensIds,
    matchedPatternIds,
    banHits,
    omittedNearIds,
    omittedConceptIds,
    estimatedTokens: Math.ceil(text.length / 4),
  };
}
