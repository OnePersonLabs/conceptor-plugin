import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { relative, resolve } from 'node:path';
import { buildCodeGraph, classifyFileRole } from './callgraph.mjs';
import { matchesAnyGlob, toPosixPath } from './glob.mjs';
import { stripCodeSpans } from './parser.mjs';

const VALID_KINDS = new Set(['concept', 'lens', 'pattern']);
const VALID_STATUSES = new Set(['accepted', 'candidate', 'retired']);
const NEGATIVE_REL_TYPES = new Set(['forbids', 'blind_to']);
const WEASEL_WORDS = /\b(?:properly|appropriately|seamless(?:ly)?|robust(?:ly)?|flexibl[ey]|as needed|etc\.)\b/i;
const WINDOWS_CMD_SHIMS = new Set(['npm', 'pnpm', 'npx', 'yarn', 'corepack']);
const CMD_METACHARS = /[&|<>^%!\r\n\0"`]/;

function escapeRegex(value) {
  return String(value).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

export function matchesBannedTerm(text, term) {
  const escaped = escapeRegex(term);
  const wordRe = new RegExp(`(?:^|[^a-zA-Z0-9])${escaped}(?:$|[^a-zA-Z0-9])`, 'i');
  if (wordRe.test(text)) return true;
  if (/^[a-z][a-z0-9]+$/i.test(term)) {
    const cap = term[0].toUpperCase() + term.slice(1).toLowerCase();
    const lower = term.toLowerCase();
    const camelRe = new RegExp(`(?:^|[^a-zA-Z0-9])${lower}(?=[A-Z_])|(?<=[a-z])${cap}(?:$|[^a-z])`);
    return camelRe.test(text);
  }
  return false;
}

function isWindowsCmdShim(command) {
  if (process.platform !== 'win32') return false;
  const lower = String(command ?? '').trim().toLowerCase();
  return WINDOWS_CMD_SHIMS.has(lower) || lower.endsWith('.cmd') || lower.endsWith('.bat');
}

function hasConditionId(record, condId) {
  return record.conditions.some((c) => typeof c === 'object' && c && c.id === condId);
}

function checkSourceCitation(graph, citation, recordRelPath, errors) {
  const abs = resolve(citation.absPath);
  const rel = toPosixPath(relative(graph.rootDir, abs));
  if (graph.fileContents ? !graph.fileContents.has(rel) : !existsSync(abs)) {
    errors.push(`${recordRelPath}: broken source file '${citation.raw}'`);
    return;
  }
  const src = graph.sourceFiles.get(abs.toLowerCase());
  if (!citation.anchor) return;
  if (!src) {
    errors.push(recordRelPath + ': cannot verify source anchor ' + citation.raw);
    return;
  }
  const needle = citation.anchor.trim().toLowerCase();
  const found = src.headings.some(
    (h) => h.normalizedRaw === needle || h.slug === needle || h.raw.toLowerCase() === needle,
  );
  if (!found) {
    errors.push(`${recordRelPath}: broken source anchor '${citation.raw}' (heading '#${citation.anchor}' not found)`);
  }
}

export function runLensCheckCommand(rootDir, check, timeoutMs = 30000) {
  const command = String(check?.command ?? '').trim();
  const args = Array.isArray(check?.args) ? check.args.map(String) : [];
  if (!command) {
    return { id: check?.id ?? 'check', ok: false, exitCode: 2, output: 'Missing check command' };
  }

  if (isWindowsCmdShim(command)) {
    // Reject cmd.exe metacharacters before wrapping batch shims via ComSpec.
    if (CMD_METACHARS.test(command) || args.some((a) => CMD_METACHARS.test(a))) {
      return {
        id: check.id ?? command,
        ok: false,
        exitCode: 2,
        output: `Refused unsafe Windows batch metacharacter in check '${check.id ?? command}'`,
      };
    }
    const shim = /\.(?:cmd|bat)$/i.test(command) ? command : `${command}.cmd`;
    const res = spawnSync(
      process.env.ComSpec || 'cmd.exe',
      ['/d', '/s', '/c', shim, ...args],
      { cwd: rootDir, timeout: timeoutMs, windowsHide: true, encoding: 'utf8' },
    );
    const output = `${res.stdout ?? ''}${res.stderr ?? ''}`.trim();
    return {
      id: check.id ?? command,
      ok: res.status === 0 && !res.error,
      exitCode: res.status ?? 1,
      output: res.error ? res.error.message : output,
    };
  }

  const res = spawnSync(command, args, {
    cwd: rootDir,
    shell: false,
    timeout: timeoutMs,
    windowsHide: true,
    encoding: 'utf8',
  });
  const output = `${res.stdout ?? ''}${res.stderr ?? ''}`.trim();
  return {
    id: check.id ?? command,
    ok: res.status === 0 && !res.error,
    exitCode: res.status ?? 1,
    output: res.error ? res.error.message : output,
  };
}

export function getConceptCodeFiles(graph, conceptId) {
  const files = new Set();
  for (const rec of graph.records) {
    if (rec.kind !== 'lens' || rec.status !== 'accepted') continue;
    const coversConcept = rec.conditions.some((ref) => {
      if (typeof ref !== 'string') return false;
      return ref.split('#')[0].trim() === conceptId;
    });
    if (!coversConcept) continue;
    const matched = graph.lensMatches.get(rec.id)?.files ?? [];
    for (const f of matched) {
      if (classifyFileRole(f) === 'code') files.add(f);
    }
  }
  return files;
}

export function getNegativeFirewallRules(graph) {
  const rules = [];
  for (const rec of graph.records) {
    if (rec.kind !== 'concept' || rec.status !== 'accepted') continue;
    for (const rel of rec.relations) {
      if (!rel || typeof rel !== 'object' || typeof rel.target !== 'string') continue;
      const type = String(rel.type ?? '').trim().toLowerCase();
      const status = String(rel.status ?? 'accepted').trim().toLowerCase();
      if (!NEGATIVE_REL_TYPES.has(type) || status !== 'accepted') continue;
      const target = graph.recordsById.get(rel.target.trim());
      if (target?.kind !== 'concept' || target.status !== 'accepted') continue;
      rules.push({
        sourceConceptId: rec.id,
        targetConceptId: rel.target.trim(),
        type,
        stopsAt: rel.stops_at ? String(rel.stops_at) : null,
      });
    }
  }
  return rules;
}

function shortestImportChain(codeGraph, startFile, targetSet) {
  const visited = new Set([startFile]);
  const parent = new Map();
  const queue = [startFile];

  while (queue.length > 0) {
    const current = queue.shift();
    const nexts = codeGraph.importsOf.get(current) ?? [];
    for (const nxt of nexts) {
      if (codeGraph.roleOf.get(nxt) !== 'code') continue;
      if (visited.has(nxt)) continue;
      visited.add(nxt);
      parent.set(nxt, current);
      if (targetSet.has(nxt)) {
        const chain = [nxt];
        let cur = current;
        while (cur) {
          chain.push(cur);
          cur = parent.get(cur);
        }
        return chain.reverse();
      }
      queue.push(nxt);
    }
  }
  return null;
}

export function computeNegativeFirewallViolations(graph, codeGraphOpt = null) {
  const rules = getNegativeFirewallRules(graph);
  if (rules.length === 0) return [];

  let codeGraph = codeGraphOpt;
  const violations = [];

  for (const rule of rules) {
    const allSource = getConceptCodeFiles(graph, rule.sourceConceptId);
    const allTarget = getConceptCodeFiles(graph, rule.targetConceptId);
    const sourceExclusive = new Set([...allSource].filter((f) => !allTarget.has(f)));
    const targetExclusive = new Set([...allTarget].filter((f) => !allSource.has(f)));
    if (sourceExclusive.size === 0 || targetExclusive.size === 0) continue;

    if (!codeGraph) {
      codeGraph = buildCodeGraph(graph.rootDir, graph.projectFiles, graph.fileContents);
    }

    for (const srcFile of sourceExclusive) {
      const chain = shortestImportChain(codeGraph, srcFile, targetExclusive);
      if (chain) {
        violations.push({
          sourceConceptId: rule.sourceConceptId,
          targetConceptId: rule.targetConceptId,
          type: rule.type,
          chain,
          message: `negative-firewall: [[${rule.sourceConceptId}]] ${rule.type} [[${rule.targetConceptId}]] violated by import chain: ${chain.join(' -> ')}`,
        });
      }
    }
  }

  return violations;
}

function validateShape(record, errors) {
  const invalid = (field) => errors.push(record.relPath + ': invalid ' + field);
  for (const field of ['conditions', 'relations', 'reopen_when', 'selectors', 'checks', 'sources']) {
    if (record.data[field] !== undefined && !Array.isArray(record.data[field])) invalid(field);
  }
  const ids = new Set();
  for (const condition of record.conditions) {
    if (typeof condition === 'string' && condition.trim()) continue;
    if (record.kind !== 'concept' || typeof condition?.id !== 'string' || !condition.id.trim() || ids.has(condition.id)) {
      invalid('condition or duplicate condition id');
    } else ids.add(condition.id);
  }
  for (const relation of record.relations) {
    if (typeof relation?.target !== 'string' || !relation.target.trim() ||
        (relation.status !== undefined && !['accepted', 'observed', 'candidate', 'proposed', 'retired'].includes(relation.status))) {
      invalid('relation');
    }
  }
  for (const selector of record.selectors) {
    if (!Array.isArray(selector?.patterns) || selector.patterns.some((p) => typeof p !== 'string' || !p.trim())) {
      invalid('selector patterns');
    }
  }
  for (const check of record.checks) {
    if (typeof check?.command !== 'string' || !check.command.trim() ||
        (check.args !== undefined && !Array.isArray(check.args))) invalid('Lens check');
  }
  const terms = record.data.terms;
  if (terms !== undefined && (!terms || typeof terms !== 'object' || Array.isArray(terms))) invalid('terms');
  if (terms?.ban !== undefined && !Array.isArray(terms.ban)) invalid('terms.ban');
  if (terms?.aliases !== undefined && !Array.isArray(terms.aliases)) invalid('terms.aliases');
}

export function checkStore(graph, options = {}) {
  const strictSelectors = Boolean(options.strictSelectors);
  const runLenses = Boolean(options.runLenses);
  const timeoutMs = Number(options.timeoutMs ?? 30000);
  const targetFiles = (options.targetFiles ?? []).map(toPosixPath);
  const diffText = String(options.diffText ?? '');

  const errors = [...graph.parseErrors];
  const warnings = [];
  const notices = [];
  const checkResults = [];

  for (const dup of graph.duplicateIds) {
    errors.push(`${dup.relPath}: duplicate record id '${dup.id}'`);
  }

  for (const record of graph.records) {
    if (!record.id) errors.push(`${record.relPath}: missing frontmatter 'id'`);
    if (!VALID_KINDS.has(record.kind)) {
      errors.push(`${record.relPath}: invalid or missing 'kind' ('${record.kind}')`);
    }
    if (!VALID_STATUSES.has(record.status)) {
      errors.push(`${record.relPath}: invalid or missing 'status' ('${record.status}')`);
    }

    validateShape(record, errors);
    for (const ref of record.wikiRefs) {
      const target = graph.recordsById.get(ref.targetId);
      if (!target) {
        errors.push(`${record.relPath}:${ref.line}: unresolved [[${ref.targetId}]] reference`);
        continue;
      }
      if (ref.conditionId && !hasConditionId(target, ref.conditionId)) {
        errors.push(
          `${record.relPath}:${ref.line}: unresolved condition [[${ref.targetId}#${ref.conditionId}]]`,
        );
      }
    }

    for (const rel of record.relations) {
      if (!rel || typeof rel !== 'object' || typeof rel.target !== 'string') continue;
      if (!graph.recordsById.has(rel.target.trim())) {
        errors.push(`${record.relPath}: unresolved relation target '${rel.target}'`);
      }
    }

    if (record.data.capability && Array.isArray(record.data.capability.includes)) {
      for (const inc of record.data.capability.includes) {
        if (typeof inc === 'string' && !graph.recordsById.has(inc.trim())) {
          errors.push(`${record.relPath}: unresolved capability.includes target '${inc}'`);
        }
      }
    }

    for (const cit of record.sourceCitations) {
      checkSourceCitation(graph, cit, record.relPath, errors);
    }

    if (record.kind === 'concept' && record.status === 'accepted') {
      if (record.sourceCitations.length === 0) {
        if (graph.sourcesDirExists && graph.sourceFiles.size > 0) {
          errors.push(`${record.relPath}: accepted concept '${record.id}' has no .conceptor/sources/ citation`);
        } else {
          warnings.push(`${record.relPath}: accepted concept '${record.id}' has no .conceptor/sources/ citation`);
        }
      }
      for (const cond of record.conditions) {
        const text = typeof cond === 'object' ? String(cond?.text ?? '') : String(cond ?? '');
        const match = text.match(WEASEL_WORDS);
        if (match) {
          warnings.push(
            `${record.relPath}: advisory precision warning in condition '${cond?.id ?? 'rule'}': review '${match[0]}' for a concrete observable boundary`,
          );
        }
      }
    }

    if (record.kind === 'lens') {
      for (const condRef of record.conditions) {
        if (typeof condRef !== 'string') continue;
        const [cid, condId] = condRef.split('#');
        const target = graph.recordsById.get(cid?.trim());
        if (!target) {
          errors.push(`${record.relPath}: lens condition references unknown concept '${cid}'`);
        } else if (condId && !hasConditionId(target, condId.trim())) {
          errors.push(`${record.relPath}: lens condition references unknown condition '${condRef}'`);
        }
      }
      const matchInfo = graph.lensMatches.get(record.id);
      if (matchInfo) {
        for (const sel of matchInfo.selectors) {
          if (sel.patterns.length > 0 && sel.files.length === 0) {
            const msg = `${record.relPath}: lens selector '${sel.id}' (${sel.patterns.join(', ')}) matches 0 files`;
            if (strictSelectors) errors.push(msg);
            else notices.push(`unanchored-horizon: ${msg}`);
          }
        }
      }
    }

    if (record.kind === 'pattern') {
      if (Array.isArray(record.data.concepts)) {
        for (const cid of record.data.concepts) {
          if (typeof cid === 'string' && !graph.recordsById.has(cid.trim())) {
            errors.push(`${record.relPath}: pattern references unknown concept '${cid}'`);
          }
        }
      }
      const lensRefs = [];
      if (typeof record.data.lens === 'string') lensRefs.push(record.data.lens.trim());
      if (Array.isArray(record.data.lenses)) lensRefs.push(...record.data.lenses.map((x) => String(x).trim()));
      for (const lid of lensRefs) {
        if (!graph.recordsById.has(lid)) {
          errors.push(`${record.relPath}: pattern references unknown lens '${lid}'`);
        }
      }
    }
  }

  if (graph.banTerms.length > 0 && (targetFiles.length > 0 || diffText)) {
    const conceptorRel = toPosixPath(relative(graph.rootDir, graph.conceptorDir));
    const scanEntries = [];
    if (diffText) {
      scanEntries.push({ relPath: '<diff>', text: diffText });
    }
    for (const rel of targetFiles) {
      if (rel.startsWith(`${conceptorRel}/sources/`)) continue;
      if (graph.fileContents) {
        const content = graph.fileContents.get(rel);
        if (content !== undefined) scanEntries.push({ relPath: rel, text: content.toString('utf8') });
        continue;
      }
      const abs = resolve(graph.rootDir, rel);
      if (!existsSync(abs)) continue;
      try {
        scanEntries.push({ relPath: rel, text: readFileSync(abs, 'utf8') });
      } catch {
        // Ignore unreadable binary or transient files during advisory term scans.
      }
    }
    for (const item of scanEntries) {
      const scanBody = item.relPath.endsWith('.md') ? stripCodeSpans(item.text) : item.text;
      for (const ban of graph.banTerms) {
        if (item.relPath.startsWith(`${conceptorRel}/meaning/`)) {
          const rec = graph.records.find((r) => r.relPath === item.relPath);
          if (rec && rec.id === ban.conceptId) continue;
        }
        if (ban.scope && item.relPath !== '<diff>' && !matchesAnyGlob(item.relPath, ban.scope)) continue;
        if (matchesBannedTerm(scanBody, ban.term)) {
          const msg = `${item.relPath}: banned term '${ban.term}' (${ban.conceptId}) -- ${ban.reason}`;
          if (ban.severity === 'block') errors.push(msg);
          else warnings.push(msg);
        }
      }
    }
  }

  const firewallViolations = computeNegativeFirewallViolations(graph, options.codeGraph ?? null);
  for (const v of firewallViolations) {
    errors.push(v.message);
  }

  if (runLenses && graph.fileContents) {
    errors.push('Lens commands require a live checkout.');
  } else if (runLenses) {
    for (const record of graph.records) {
      if (record.kind !== 'lens' || record.status !== 'accepted' || record.checks.length === 0) continue;
      if (record.conditions.length && !record.conditions.some((ref) =>
        graph.recordsById.get(String(ref).split('#')[0].trim())?.status === 'accepted')) continue;
      if (targetFiles.length > 0) {
        const touched = record.selectors.some((s) =>
          targetFiles.some((f) => matchesAnyGlob(f, s?.patterns ?? [])),
        );
        if (!touched) continue;
      }
      for (const check of record.checks) {
        if (targetFiles.length > 0 && Array.isArray(check.selectors)) {
          const selected = graph.lensMatches.get(record.id)?.selectors ?? [];
          if (!selected.some((sel) => check.selectors.includes(sel.id) && sel.files.some((f) => targetFiles.includes(f)))) continue;
        }
        const result = runLensCheckCommand(graph.rootDir, check, timeoutMs);
        checkResults.push({ lensId: record.id, ...result });
        if (!result.ok) {
          errors.push(
            `lens-check '${record.id}/${result.id}' failed (exit ${result.exitCode}): ${result.output.slice(0, 300)}`,
          );
        }
      }
    }
  }

  return {
    ok: errors.length === 0,
    recordCount: graph.records.length,
    sourceCount: graph.sourceFiles.size,
    errors,
    warnings,
    notices,
    checkResults,
    firewallViolations,
  };
}
