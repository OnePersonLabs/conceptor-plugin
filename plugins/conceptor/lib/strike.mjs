import { buildCodeGraph } from './callgraph.mjs';
import { scoreOverlap, tokenize } from './frustum.mjs';
import { toPosixPath } from './glob.mjs';

function acceptedConcept(record) {
  return record?.kind === 'concept' && record.status === 'accepted';
}

function normalizeTerm(text) {
  return text.trim().toLowerCase().replace(/[\s_-]+/g, ' ');
}

function conceptTerms(graph) {
  const terms = new Map();
  function add(term, id) {
    if (typeof term !== 'string' || !term.trim()) return;
    const key = normalizeTerm(term);
    if (!terms.has(key)) terms.set(key, new Set());
    terms.get(key).add(id);
  }

  // The lookup index alone loses colliding aliases.
  for (const record of graph.records) {
    if (record.kind !== 'concept') continue;
    add(record.id, record.id);
    const aliases = record.data?.terms?.aliases;
    if (Array.isArray(aliases)) for (const alias of aliases) add(alias, record.id);
  }
  for (const [term, id] of graph.termIndex ?? []) {
    if (graph.recordsById.get(id)?.kind === 'concept') add(term, id);
  }
  return terms;
}

function parseStrikeIntent(graph, prompt, explicitRetireIds) {
  const terms = conceptTerms(graph);
  const issues = [];
  const retired = new Map();
  const preserved = new Set();
  const duplicateIds = new Set((graph.duplicateIds ?? []).map((entry) => entry.id));
  let uncertainPreservation = false;

  function resolve(text, explicit = false) {
    const name = text.trim().replace(/^the\s+/i, '');
    const bracket = name.match(/^\[\[([^\]]+)\]\]$/);
    const id = bracket?.[1] ?? (explicit ? text.trim() : name);
    const exact = graph.recordsById.get(id);
    const matches = terms.get(normalizeTerm(name));
    if (explicit || bracket) {
      return exact?.kind === 'concept' ? [id] : [];
    }
    return matches ? [...matches] : [];
  }

  function select(text, target, preserve, explicit = false) {
    const whole = resolve(text, explicit);
    const names = whole.length || explicit ? [text] : text.split(/\s+and\s+|,\s*(?:and\s+)?/i);
    for (const name of names) {
      const matches = resolve(name, explicit);
      const id = matches[0];
      if (matches.length !== 1 || duplicateIds.has(id) || !acceptedConcept(graph.recordsById.get(id))) {
        const choices = matches.length ? ' (' + matches.sort().join(', ') + ')' : '';
        issues.push('Confirm an accepted concept ID for "' + name.trim() + '"' + choices + '.');
        if (preserve) uncertainPreservation = true;
        continue;
      }
      if (preserve) {
        preserved.add(id);
      } else if (retired.get(id) && target && retired.get(id) !== target) {
        issues.push('Conflicting replacements for [[' + id + ']].');
        preserved.add(id);
      } else {
        retired.set(id, target ?? retired.get(id) ?? null);
      }
    }
  }

  for (const id of explicitRetireIds) select(String(id), null, false, true);

  const preservation = 'keep|keeping|preserve|preserving|retain|retaining';
  const verbs = preservation + '|scrap|remove|drop|delete|retire|kill|sunset|close|eliminate|replace|swap|migrate';
  const negation = "never|do not|don['’]t|not";
  const directive = new RegExp('^(?:(' + negation + ')\\s+)?(' + verbs + ')\\s+(.+)$', 'i');
  const actionWord = new RegExp('\\b(?:' + verbs + ')\\b', 'i');
  const separator = new RegExp(
    '[;\\n]+|[.!?](?=\\s|$)|\\s+(?:but|while)\\s+|(?:,\\s*(?:and\\s+)?|\\s+and\\s+)(?=(?:' +
      verbs + '|' + negation + ')\\b)', 'i',
  );
  const hypothetical = /^(?:what if|suppose|imagine|if|preview|hypothetically,?|could we|should we|let['’]s)\s+(?:we\s+)?/i;
  const negatedCompound = new RegExp('\\b(?:' + negation + ')\\b[^,;.!?\\n]+\\s+and\\s+(?:' + verbs + ')\\b', 'i');
  if (negatedCompound.test(prompt)) {
    issues.push('Confirm which actions the negation covers.');
    uncertainPreservation = true;
  }
  const clauses = prompt
    .replace(hypothetical, '')
    .replace(/^(replac|retir|remov|delet|migrat|eliminat)ed\b/i, '$1e')
    .replace(/^scrapped\b/i, 'scrap')
    .split(separator);
  for (const part of clauses) {
    const clause = part.trim().replace(/^,\s*/, '').replace(/^please\s+/i, '');
    const action = clause.match(directive);
    if (!action) {
      if (actionWord.test(clause)) {
        issues.push('Confirm the intent of "' + clause + '".');
        uncertainPreservation = true;
      }
      continue;
    }
    const [, negated, verb, object] = action;
    const preserve = /^(?:keep|preserv|retain)/i.test(verb);
    const replacing = /^(?:replace|swap|migrate)$/i.test(verb);
    const replacement = replacing && object.match(/^(.+?)\s+(?:with|for|to|into)\s+(.+)$/i);
    if (negated || preserve) {
      const protectedName = replacement?.[1] ?? (resolve(object).length ? object : object.replace(/\s+internal$/i, ''));
      const linked = protectedName.replace(/\[\[([^\]#|]+)(?:[#|][^\]]*)?\]\]/g, (link, rawId) => {
        const id = rawId.trim();
        if (!acceptedConcept(graph.recordsById.get(id)) || duplicateIds.has(id)) return link;
        preserved.add(id);
        return '[[' + id + ']]';
      });
      select(linked.replace(/\s+intact$/i, ''), null, true);
      continue;
    }
    if ((replacing && !replacement) || /\b(?:not|never|except|unless|instead|without|or)\b/i.test(object)) {
      issues.push('Confirm the intent of "' + clause + '".');
      uncertainPreservation = true;
      continue;
    }
    select(replacement?.[1] ?? object, replacement?.[2] ?? null, false);
  }

  for (const id of preserved) {
    if (retired.delete(id)) issues.push('Conflicting instructions for [[' + id + ']]. Preserve pending review.');
  }
  if (uncertainPreservation) retired.clear();
  const targets = new Set([...retired.values()].filter(Boolean));
  return {
    retired,
    intentIssues: issues,
    replacementTarget: targets.size === 1 ? [...targets][0] : null,
  };
}

function findAffectedLenses(graph, retired) {
  const affected = [];
  const protectedFiles = new Set();
  const candidates = new Set();
  const checks = [];
  const inspectChecks = [];
  const lenses = [];

  function retiredCondition(ref) {
    if (typeof ref !== 'string') return false;
    const [id, condition, extra] = ref.split('#').map((part) => part.trim());
    if (!retired.has(id) || extra !== undefined) return false;
    return condition === undefined || graph.recordsById.get(id).conditions?.some((c) => c?.id === condition);
  }

  for (const lens of graph.records) {
    if (lens.kind !== 'lens' || lens.status !== 'accepted') continue;
    const files = graph.lensMatches.get(lens.id)?.files ?? [];
    const refs = lens.conditions ?? [];
    const partners = new Set(refs.filter((ref) => typeof ref === 'string')
      .map((ref) => ref.split('#')[0].trim()).filter((id) => retired.has(id)));
    const exclusive = partners.size > 0 && refs.every(retiredCondition);
    if (partners.size) affected.push({ lens, partners });
    if (exclusive) lenses.push(lens.id);
    for (const file of files) {
      if (partners.size) candidates.add(file);
      if (!exclusive) protectedFiles.add(file);
    }
    for (const check of lens.checks ?? []) {
      const scope = check.conditions ?? refs;
      if (!check.id || !partners.size) continue;
      const key = lens.id + '/' + check.id;
      if (Array.isArray(scope) && scope.length && scope.every(retiredCondition)) checks.push(key);
      else if (!Array.isArray(scope) || !scope.length || scope.some((ref) =>
        typeof ref !== 'string' || retired.has(ref.split('#')[0].trim()))) inspectChecks.push(key);
    }
  }
  return { affected, protectedFiles, candidates, checks, inspectChecks, lenses };
}

function classifyFiles(codeGraph, ownership, explicitFiles) {
  const { candidates, protectedFiles } = ownership;
  const inspect = new Set();
  const eligible = new Set();
  const role = (file) => codeGraph.roleOf.get(file);
  const canRemove = (file) => !protectedFiles.has(file) && !codeGraph.declaredEntrypoints?.has(file);

  for (const file of candidates) {
    if (role(file) !== 'code' && role(file) !== 'test') {
      inspect.add(file);
      continue;
    }
    if (canRemove(file)) eligible.add(file);
    else inspect.add(file);
  }
  for (const file of explicitFiles) {
    const path = toPosixPath(file);
    if (codeGraph.roleOf.has(path) && !eligible.has(path)) inspect.add(path);
  }

  // Close over helpers before pruning so an isolated cycle can retire together.
  for (const file of eligible) {
    if (role(file) !== 'code') continue;
    for (const dependency of codeGraph.importsOf.get(file) ?? []) {
      if (role(dependency) === 'code' && canRemove(dependency)) eligible.add(dependency);
    }
  }
  for (const file of codeGraph.files) {
    if (role(file) !== 'test' || !canRemove(file)) continue;
    const imports = [...(codeGraph.importsOf.get(file) ?? [])].filter((dep) => role(dep) === 'code');
    if (imports.length && imports.every((dep) => eligible.has(dep))) eligible.add(file);
  }

  let changed = true;
  while (changed) {
    changed = false;
    for (const file of eligible) {
      const used = [...(codeGraph.importedBy.get(file) ?? [])].some((user) => !eligible.has(user));
      const mixedTest = role(file) === 'test' && [...(codeGraph.importsOf.get(file) ?? [])]
        .some((dep) => role(dep) === 'code' && !eligible.has(dep));
      if (used || mixedTest) {
        eligible.delete(file);
        inspect.add(file);
        changed = true;
      }
    }
  }
  return {
    inspectFiles: [...inspect].filter((file) => !eligible.has(file)).sort(),
    codeFiles: [...eligible].filter((file) => role(file) === 'code').sort(),
    testFiles: [...eligible].filter((file) => role(file) === 'test').sort(),
  };
}

function reviewSurvivors(graph, retired, affected) {
  const transplants = [];
  const reopened = [];
  for (const [partner, target] of retired) {
    const neighbors = new Map();
    function neighbor(id) {
      if (!neighbors.has(id)) neighbors.set(id, { edges: [], conditions: new Set(), ambiguousHost: false });
      return neighbors.get(id);
    }
    const edges = [...(graph.outgoing.get(partner) ?? []), ...(graph.incoming.get(partner) ?? [])];
    for (const edge of edges) {
      if (edge.type === 'mentions' || (edge.status && edge.status !== 'accepted')) continue;
      const id = edge.from === partner ? edge.to : edge.from;
      if (!retired.has(id) && acceptedConcept(graph.recordsById.get(id))) neighbor(id).edges.push(edge);
    }
    for (const { lens, partners } of affected) {
      if (!partners.has(partner)) continue;
      const multipleDestinations = new Set([...partners].map((id) => retired.get(id))).size > 1;
      for (const ref of lens.conditions) {
        if (typeof ref !== 'string') continue;
        const [id, condition, extra] = ref.split('#').map((part) => part.trim());
        const rec = graph.recordsById.get(id);
        if (retired.has(id) || !acceptedConcept(rec)) continue;
        const entry = neighbor(id);
        if (multipleDestinations) entry.ambiguousHost = true;
        if (condition && extra === undefined && rec.conditions?.some((c) => c?.id === condition)) {
          entry.conditions.add(id + '#' + condition);
        }
      }
    }

    for (const [conceptId, { edges, conditions, ambiguousHost }] of neighbors) {
      const relationType = edges.map((edge) => edge.type).join(', ') || 'shared Lens';
      const boundaries = edges.filter((edge) => edge.stopsAt).map((edge) => edge.stopsAt);
      const negative = edges.some((edge) => ['forbids', 'blind_to'].includes(edge.type));
      const refs = [...conditions].sort();
      const subject = refs.join(', ') || '[[' + conceptId + ']]';
      if (target && refs.length && !negative && !boundaries.length && !ambiguousHost) {
        transplants.push({
          conceptId,
          conditions: subject,
          target,
          reason: 'Shared Lens with [[' + partner + ']]. Confirm which obligations apply to the replacement.',
        });
        continue;
      }
      const reasons = [];
      if (ambiguousHost) reasons.push('The shared Lens spans different destinations. Confirm which host carries the obligation.');
      if (boundaries.length) reasons.push('Recheck premise at stops_at: ' + boundaries.join('; '));
      if (negative) reasons.push('Review the negative boundary (' + relationType + ').');
      if (!refs.length) reasons.push('No specific surviving condition identified.');
      reasons.push('Does ' + subject + ' still apply after retiring [[' + partner + ']]?');
      reopened.push({ conceptId, retiredPartner: partner, relationType, reason: reasons.join(' ') });
    }
  }
  return { transplants, reopened };
}

export function computeStrike(graph, options = {}) {
  const prompt = String(options.prompt ?? '').trim();
  const codeGraph = options.codeGraph ?? buildCodeGraph(graph.rootDir, graph.projectFiles);
  const { retired, replacementTarget, intentIssues } = parseStrikeIntent(graph, prompt, options.retireIds ?? []);
  const ownership = findAffectedLenses(graph, retired);
  const { inspectFiles, codeFiles, testFiles } = classifyFiles(codeGraph, ownership, options.files ?? []);
  const { transplants, reopened } = reviewSurvivors(graph, retired, ownership.affected);

  const queryTokens = new Set(tokenize(prompt));
  const tripwires = [];
  const premisesToReview = [];
  for (const rec of graph.records) {
    if (!acceptedConcept(rec) || retired.has(rec.id)) continue;
    for (const rw of rec.reopenWhen ?? []) {
      const premiseId = rw?.id ?? 'reopen';
      const text = rw?.text ?? String(rw);
      const score = scoreOverlap(queryTokens, rec.id + ' ' + premiseId + ' ' + text);
      if (score >= 4) {
        tripwires.push({ conceptId: rec.id, premiseId, ref: rec.id + '#' + premiseId, text, score });
      } else premisesToReview.push(rec.id + '#' + premiseId);
    }
  }
  tripwires.sort((a, b) => b.score - a.score || a.ref.localeCompare(b.ref));

  const touchedIds = new Set([
    ...retired.keys(),
    ...transplants.map((t) => t.conceptId),
    ...reopened.map((r) => r.conceptId),
    ...tripwires.map((t) => t.conceptId),
  ]);
  const untouched = graph.records
    .filter((rec) => acceptedConcept(rec) && !touchedIds.has(rec.id))
    .map((rec) => ({ conceptId: rec.id, reason: 'No identified impact in this preview.' }));

  return {
    prompt,
    previewOnly: true,
    retiredConceptIds: [...retired.keys()],
    replacementTarget,
    intentIssues,
    inspectFiles,
    inspectChecks: ownership.inspectChecks.sort(),
    vaporize: {
      lenses: ownership.lenses.sort(),
      codeFiles,
      testFiles,
      checks: [...new Set(ownership.checks)].sort(),
    },
    transplants,
    reopened,
    tripwires,
    premisesToReview: premisesToReview.sort(),
    untouched,
  };
}

export function formatStrikeMarkdown(strike) {
  const lines = [
    `ORBITAL STRIKE PREVIEW  (0 files edited)`,
    `Prompt: "${strike.prompt || '(none)'}"`,
    '-'.repeat(75),
  ];

  if (strike.intentIssues.length) {
    lines.push('[REVIEW INTENT]', ...strike.intentIssues.map((issue) => '  ' + issue), '');
  }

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
    lines.push('[VAPORIZE]  (none identified)');
  }

  if (strike.inspectFiles.length || strike.inspectChecks.length) {
    lines.push('', '[INSPECT]  Shared, protected, or unconfirmed ownership');
    if (strike.inspectFiles.length) lines.push('  Files: ' + strike.inspectFiles.join(', '));
    if (strike.inspectChecks.length) lines.push('  Checks: ' + strike.inspectChecks.join(', '));
  }

  if (strike.transplants.length > 0) {
    lines.push('', '[TRANSPLANT]  Candidates for review');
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
    lines.push('', '[TRIPWIRE]  Possible premise changes');
    for (const tw of strike.tripwires) {
      lines.push(`  ${tw.ref}: ${tw.text}`);
    }
  }

  if (strike.premisesToReview.length) {
    lines.push('', '[OTHER PREMISES]  No lexical match. Review for indirect impacts.');
    lines.push('  ' + strike.premisesToReview.join(', '));
  }

  if (strike.untouched.length > 0) {
    lines.push('', '[UNTOUCHED]');
    for (const u of strike.untouched.slice(0, 8)) {
      lines.push(`  [[${u.conceptId}]]: ${u.reason}`);
    }
    if (strike.untouched.length > 8) {
      lines.push(`  ...and ${strike.untouched.length - 8} more accepted concepts with no identified impact.`);
    }
  }

  return lines.join('\n');
}
