export function computeHorizon(graph) {
  const anchoredChecked = [];
  const anchoredUnchecked = [];
  const unanchoredNorthStar = [];
  const watchlist = {
    candidates: [],
    observedRelations: [],
    reopenPremises: [],
  };

  const conditionCheckMap = new Map();
  const conditionFileMap = new Map();

  for (const rec of graph.records) {
    if (rec.kind !== 'lens') continue;
    const matchedFiles = graph.lensMatches.get(rec.id)?.files ?? [];
    for (const condRef of rec.conditions) {
      if (typeof condRef !== 'string') continue;
      const key = condRef.trim();
      if (!conditionFileMap.has(key)) conditionFileMap.set(key, new Set());
      for (const f of matchedFiles) conditionFileMap.get(key).add(f);
    }
    for (const check of rec.checks) {
      const refs = Array.isArray(check?.conditions) ? check.conditions : [];
      for (const ref of refs) {
        if (typeof ref !== 'string') continue;
        const key = ref.trim();
        if (!conditionCheckMap.has(key)) conditionCheckMap.set(key, []);
        conditionCheckMap.get(key).push(`${rec.id}/${check.id}`);
      }
    }
  }

  for (const rec of graph.records) {
    if (rec.status === 'candidate') {
      watchlist.candidates.push({ id: rec.id, kind: rec.kind, title: rec.title, relPath: rec.relPath });
    }
    for (const rel of rec.relations) {
      if (rel && typeof rel === 'object' && rel.status === 'observed') {
        watchlist.observedRelations.push({ from: rec.id, type: rel.type ?? 'related', target: rel.target });
      }
    }
    if (rec.kind === 'concept' && rec.status === 'accepted') {
      for (const rw of rec.reopenWhen) {
        const id = typeof rw === 'object' ? rw.id ?? 'reopen' : 'reopen';
        const text = typeof rw === 'object' ? rw.text ?? '' : String(rw);
        watchlist.reopenPremises.push({ conceptId: rec.id, id, text });
      }

      if (rec.conditions.length === 0) {
        unanchoredNorthStar.push({
          ref: `${rec.id} (prose-only concept)`,
          text: rec.title,
        });
        continue;
      }

      for (const cond of rec.conditions) {
        const condId = typeof cond === 'object' ? cond.id : 'rule';
        const text = typeof cond === 'object' ? cond.text : String(cond);
        const ref = `${rec.id}#${condId}`;
        const files = [...(conditionFileMap.get(ref) ?? [])];
        const checks = conditionCheckMap.get(ref) ?? [];

        if (files.length > 0 && checks.length > 0) {
          anchoredChecked.push({ ref, text, fileCount: files.length, checks });
        } else if (files.length > 0) {
          anchoredUnchecked.push({ ref, text, fileCount: files.length });
        } else {
          unanchoredNorthStar.push({ ref, text });
        }
      }
    }
  }

  return {
    anchoredChecked,
    anchoredUnchecked,
    unanchoredNorthStar,
    watchlist,
  };
}

export function formatHorizonMarkdown(horizon) {
  const lines = ['# Conceptor Horizon (XYZ Meaning vs. ABC Code Anchors)', ''];
  lines.push(`## 1. Anchored + Executable Check Wired (${horizon.anchoredChecked.length})`);
  lines.push('_Verifies wired check scope only; read Concept prose for full XYZ ambition vs. current ABC slice._');
  if (horizon.anchoredChecked.length === 0) lines.push('- (none)');
  for (const item of horizon.anchoredChecked) {
    lines.push(`- \`${item.ref}\` (${item.fileCount} files, checks: ${item.checks.join(', ')}): ${item.text}`);
  }
  lines.push('');

  lines.push(`## 2. Anchored in Code -- Navigation Only, No Check Wired (${horizon.anchoredUnchecked.length})`);
  if (horizon.anchoredUnchecked.length === 0) lines.push('- (none)');
  for (const item of horizon.anchoredUnchecked) {
    lines.push(`- \`${item.ref}\` (${item.fileCount} matched files): ${item.text}`);
  }
  lines.push('');

  lines.push(`## 3. Unanchored North-Star XYZ -- No Matching Code Paths Yet (${horizon.unanchoredNorthStar.length})`);
  lines.push('_Do not block or shrink these accepted obligations with short-term ABC shortcuts._');
  if (horizon.unanchoredNorthStar.length === 0) lines.push('- (none)');
  for (const item of horizon.unanchoredNorthStar) {
    lines.push(`- \`${item.ref}\`: ${item.text}`);
  }
  lines.push('');

  lines.push('## 4. Watchlist: Candidates, Observed Relations & Active Reopen Premises');
  lines.push(`- Candidates: ${horizon.watchlist.candidates.length}`);
  for (const c of horizon.watchlist.candidates) {
    lines.push(`  - \`${c.id}\` (${c.kind}): ${c.title}`);
  }
  lines.push(`- Active reopen_when premises: ${horizon.watchlist.reopenPremises.length}`);
  for (const rw of horizon.watchlist.reopenPremises) {
    lines.push(`  - \`${rw.conceptId}#${rw.id}\`: ${rw.text}`);
  }
  lines.push(`- Observed relations: ${horizon.watchlist.observedRelations.length}`);
  for (const rel of horizon.watchlist.observedRelations.slice(0, 12)) {
    lines.push(`  - \`${rel.from}\` --${rel.type}--> \`${rel.target}\``);
  }
  return lines.join('\n');
}
