import { spawnSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { homedir } from 'node:os';
import { basename, extname, join } from 'node:path';
import { buildCodeGraph } from './callgraph.mjs';
import { extractChatHistory } from './extract-chat.mjs';
import { toPosixPath } from './glob.mjs';

function collectGitLastCommits(rootDir) {
  const lastCommitByFile = new Map();
  try {
    const res = spawnSync(
      'git',
      [
        '--no-optional-locks',
        '-c',
        'core.fsmonitor=false',
        'log',
        '-n',
        '100',
        '--pretty=format:__COMMIT__%h\t%s',
        '--name-only',
      ],
      { cwd: rootDir, encoding: 'utf8', timeout: 3000, windowsHide: true, shell: false },
    );
    if (res.status !== 0 || !res.stdout) return lastCommitByFile;
    let current = null;
    for (const rawLine of res.stdout.split(/\r?\n/)) {
      const line = rawLine.trim();
      if (!line) continue;
      if (line.startsWith('__COMMIT__')) {
        const [hash, subject] = line.slice('__COMMIT__'.length).split('\t');
        current = { hash, subject: subject ?? '' };
        continue;
      }
      if (current) {
        const rel = toPosixPath(line);
        if (!lastCommitByFile.has(rel)) lastCommitByFile.set(rel, current);
      }
    }
  } catch {
    // Non-git directory or git unavailable; proceed without commit metadata.
  }
  return lastCommitByFile;
}

function collectLensCheckFiles(graph) {
  const wiredTests = new Map();
  for (const rec of graph.records) {
    if (rec.kind !== 'lens' || rec.status !== 'accepted') continue;
    for (const chk of rec.checks) {
      const refs = [];
      if (Array.isArray(chk?.args)) refs.push(...chk.args);
      if (Array.isArray(chk?.inputs)) refs.push(...chk.inputs);
      if (Array.isArray(chk?.coverage)) refs.push(...chk.coverage);
      for (const item of refs) {
        if (typeof item !== 'string') continue;
        const norm = toPosixPath(item);
        if (!wiredTests.has(norm)) wiredTests.set(norm, []);
        wiredTests.get(norm).push(`${rec.id}/${chk.id}`);
      }
    }
  }
  return wiredTests;
}

function buildFileProvenance(graph) {
  const map = new Map();
  const ensure = (file) => {
    if (!map.has(file)) {
      map.set(file, {
        acceptedConcepts: new Set(),
        retiredConcepts: new Set(),
        candidateConcepts: new Set(),
        reopenPremises: [],
        lenses: new Set(),
      });
    }
    return map.get(file);
  };

  for (const rec of graph.records) {
    if (rec.kind !== 'lens') continue;
    const matchedFiles = graph.lensMatches.get(rec.id)?.files ?? [];
    for (const file of matchedFiles) {
      const entry = ensure(file);
      entry.lenses.add(rec.id);
      for (const condRef of rec.conditions) {
        if (typeof condRef !== 'string') continue;
        const cid = condRef.split('#')[0].trim();
        const concept = graph.recordsById.get(cid);
        if (!concept) continue;
        if (concept.status === 'accepted' && rec.status === 'accepted') {
          entry.acceptedConcepts.add(cid);
          for (const rw of concept.reopenWhen) {
            const rwId = typeof rw === 'object' ? rw.id ?? 'reopen' : 'reopen';
            const rwText = typeof rw === 'object' ? rw.text ?? '' : String(rw);
            entry.reopenPremises.push(`${cid}#${rwId}: ${rwText}`);
          }
        } else if (concept.status === 'retired' || rec.status === 'retired') {
          entry.retiredConcepts.add(cid);
        } else {
          entry.candidateConcepts.add(cid);
        }
      }
    }
  }
  return map;
}

function countMentions(messages, relPath, symbols) {
  if (!messages || messages.length === 0) return 0;
  const stem = basename(relPath, extname(relPath)).toLowerCase();
  const needles = new Set([stem, ...(symbols ?? []).map((s) => s.toLowerCase())].filter((n) => n.length >= 4));
  if (needles.size === 0) return 0;
  let hits = 0;
  for (const m of messages) {
    if (m.role !== 'user') continue;
    const lower = m.text.toLowerCase();
    for (const n of needles) {
      if (lower.includes(n)) {
        hits += 1;
        break;
      }
    }
  }
  return hits;
}

export async function computeXray(graph, options = {}) {
  const codeGraph = options.codeGraph ?? buildCodeGraph(graph.rootDir, graph.projectFiles);
  const provenance = buildFileProvenance(graph);
  const wiredCheckFiles = collectLensCheckFiles(graph);
  const lastCommits = collectGitLastCommits(graph.rootDir);

  let chatMessages = [];
  let chatSummary = null;
  const chatSources = [];
  if (options.chatSource) {
    chatSources.push(options.chatSource);
  } else if (options.withChats) {
    const home = homedir();
    for (const candidate of [join(home, '.claude', 'projects'), join(home, '.codex', 'sessions')]) {
      if (existsSync(candidate)) chatSources.push(candidate);
    }
  }
  if (chatSources.length > 0) {
    let scannedFiles = 0;
    for (const src of chatSources) {
      const res = await extractChatHistory({ source: src, cwd: graph.rootDir, limit: 80, maxChars: 40000 });
      scannedFiles += res.scannedFiles;
      chatMessages.push(...res.messages);
    }
    chatSummary = { sources: chatSources, scannedFiles, matchedMessages: chatMessages.length };
  }

  // BFS production reachability across 'code' files from Sovereign anchors + declared entrypoints.
  const reachableFrom = new Map();
  const queue = [];

  for (const file of codeGraph.files) {
    if (codeGraph.roleOf.get(file) !== 'code') continue;
    const prov = provenance.get(file);
    const onlyRetired =
      prov && prov.acceptedConcepts.size === 0 && prov.candidateConcepts.size === 0 && prov.retiredConcepts.size > 0;
    if (onlyRetired) continue;

    if (prov && prov.acceptedConcepts.size > 0) {
      const label = [...prov.acceptedConcepts].join(', ');
      reachableFrom.set(file, `concept:${label}`);
      queue.push(file);
    } else if (codeGraph.declaredEntrypoints.has(file)) {
      reachableFrom.set(file, `entrypoint:${file}`);
      queue.push(file);
    }
  }

  while (queue.length > 0) {
    const cur = queue.shift();
    const origin = reachableFrom.get(cur);
    for (const nxt of codeGraph.importsOf.get(cur) ?? []) {
      if (codeGraph.roleOf.get(nxt) !== 'code') continue;
      if (reachableFrom.has(nxt)) continue;
      reachableFrom.set(nxt, origin);
      queue.push(nxt);
    }
  }

  const sovereign = [];
  const derived = [];
  const barnacles = [];
  const candidates = [];

  const testOnlyCodeSet = new Set();

  // Pass 1: classify production 'code' files.
  for (const file of codeGraph.files) {
    if (codeGraph.roleOf.get(file) !== 'code') continue;
    const loc = codeGraph.locOf.get(file) ?? 0;
    const prov = provenance.get(file);
    const commit = lastCommits.get(file) ?? null;

    if (prov && prov.acceptedConcepts.size > 0) {
      const concepts = [...prov.acceptedConcepts].sort();
      const premises = [...new Set(prov.reopenPremises)];
      if (premises.length > 0) {
        derived.push({ file, role: 'code', loc, kind: 'premise-backed', concepts, premises });
      } else {
        sovereign.push({ file, role: 'code', loc, concepts, lenses: [...prov.lenses].sort() });
      }
      continue;
    }

    if (prov && prov.retiredConcepts.size > 0 && prov.candidateConcepts.size === 0) {
      barnacles.push({
        file,
        role: 'code',
        loc,
        kind: 'retired-residue',
        retiredConcepts: [...prov.retiredConcepts].sort(),
        reason: `Anchored only to retired concept(s): ${[...prov.retiredConcepts].join(', ')}`,
        lastCommit: commit,
        ownerChatMentions: chatSummary ? countMentions(chatMessages, file, codeGraph.symbolsOf.get(file)) : null,
      });
      continue;
    }

    if (prov && prov.candidateConcepts.size > 0 && !reachableFrom.has(file)) {
      candidates.push({
        file,
        role: 'code',
        loc,
        concepts: [...prov.candidateConcepts].sort(),
      });
      continue;
    }

    if (reachableFrom.has(file)) {
      derived.push({
        file,
        role: 'code',
        loc,
        kind: 'reachable-support',
        via: reachableFrom.get(file),
      });
      continue;
    }

    const importers = [...(codeGraph.importedBy.get(file) ?? [])];
    const prodImporters = importers.filter((imp) => codeGraph.roleOf.get(imp) === 'code' && reachableFrom.has(imp));
    const testImporters = importers.filter((imp) => codeGraph.roleOf.get(imp) === 'test');

    if (prodImporters.length === 0 && testImporters.length > 0) {
      testOnlyCodeSet.add(file);
      barnacles.push({
        file,
        role: 'code',
        loc,
        kind: 'test-only-island',
        keptAliveByTests: testImporters.sort(),
        reason: `Unreachable from production entrypoints/Lenses; kept alive only by test file(s): ${testImporters.join(', ')}`,
        lastCommit: commit,
        ownerChatMentions: chatSummary ? countMentions(chatMessages, file, codeGraph.symbolsOf.get(file)) : null,
      });
    } else if (prodImporters.length === 0) {
      barnacles.push({
        file,
        role: 'code',
        loc,
        kind: 'unanchored-orphan',
        keptAliveByTests: [],
        reason: 'No accepted Lens anchor, not an entrypoint, and 0 production or test importers.',
        lastCommit: commit,
        ownerChatMentions: chatSummary ? countMentions(chatMessages, file, codeGraph.symbolsOf.get(file)) : null,
      });
    }
  }

  // Pass 2: classify 'test' files.
  for (const file of codeGraph.files) {
    if (codeGraph.roleOf.get(file) !== 'test') continue;
    const loc = codeGraph.locOf.get(file) ?? 0;
    const checks = wiredCheckFiles.get(file) ?? [];
    const prodImports = [...(codeGraph.importsOf.get(file) ?? [])].filter((t) => codeGraph.roleOf.get(t) === 'code');

    if (checks.length > 0) {
      sovereign.push({ file, role: 'test', loc, checks });
      continue;
    }

    if (prodImports.length > 0 && prodImports.every((t) => testOnlyCodeSet.has(t))) {
      barnacles.push({
        file,
        role: 'test',
        loc,
        kind: 'orphan-witness-test',
        targets: prodImports.sort(),
        reason: `Solely imports test-only dead island(s): ${prodImports.join(', ')}`,
        lastCommit: lastCommits.get(file) ?? null,
      });
      continue;
    }

    if (prodImports.some((t) => reachableFrom.has(t))) {
      derived.push({ file, role: 'test', loc, kind: 'active-test', targets: prodImports.sort() });
    } else if (prodImports.length > 0) {
      candidates.push({ file, role: 'test', loc, targets: prodImports.sort() });
    }
  }

  const sumLoc = (arr) => arr.reduce((acc, item) => acc + (item.loc ?? 0), 0);

  return {
    summary: {
      sovereignFiles: sovereign.length,
      sovereignLoc: sumLoc(sovereign),
      derivedFiles: derived.length,
      derivedLoc: sumLoc(derived),
      barnacleFiles: barnacles.length,
      barnacleLoc: sumLoc(barnacles),
      candidateFiles: candidates.length,
      candidateLoc: sumLoc(candidates),
    },
    sovereign,
    derived,
    barnacles,
    candidates,
    chatSummary,
  };
}

export function formatXrayMarkdown(xray) {
  const s = xray.summary;
  const lines = [
    '# Conceptor X-Ray (Code & Test Bloodline Provenance)',
    '',
    `- Sovereign (anchored to accepted decisions/checks): ${s.sovereignFiles} files (${s.sovereignLoc} LOC)`,
    `- Derived & Reachable Support (stack-backed or imported by live entrypoints): ${s.derivedFiles} files (${s.derivedLoc} LOC)`,
    `- Barnacles (test-only islands, retired residue, unanchored orphans): ${s.barnacleFiles} files (${s.barnacleLoc} LOC)`,
    `- Unverified Candidates: ${s.candidateFiles} files (${s.candidateLoc} LOC)`,
  ];

  if (xray.chatSummary) {
    lines.push(
      `- Chat provenance scan: ${xray.chatSummary.matchedMessages} messages across ${xray.chatSummary.scannedFiles} session file(s)`,
    );
  }

  lines.push('', '## Barnacles');
  if (xray.barnacles.length === 0) {
    lines.push('- (none -- zero dead islands or retired residue detected)');
  } else {
    for (const b of xray.barnacles) {
      const chatNote = b.ownerChatMentions === 0 ? ' | 0 owner chat mentions' : '';
      const commitNote = b.lastCommit ? ` | last commit ${b.lastCommit.hash}: ${b.lastCommit.subject}` : '';
      lines.push(`- [${b.kind}] \`${b.file}\` (${b.loc} LOC)${chatNote}${commitNote}`);
      lines.push(`  ${b.reason}`);
    }
  }

  const premiseBacked = xray.derived.filter((d) => d.kind === 'premise-backed');
  if (premiseBacked.length > 0) {
    lines.push('', '## Stack-Premise Derived Modules (`reopen_when`)');
    for (const d of premiseBacked) {
      lines.push(`- \`${d.file}\` (${d.concepts.join(', ')}): ${d.premises.join('; ')}`);
    }
  }

  return lines.join('\n');
}
