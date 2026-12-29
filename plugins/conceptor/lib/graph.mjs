import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { dirname, isAbsolute, join, relative, resolve } from 'node:path';
import { matchesAnyGlob, toPosixPath, walkProjectFiles } from './glob.mjs';
import { extractBodyMetadata, parseFrontmatter } from './parser.mjs';

function walkMarkdown(dir) {
  if (!existsSync(dir)) return [];
  const results = [];
  function visit(current) {
    let entries;
    try {
      entries = readdirSync(current, { withFileTypes: true });
    } catch {
      return;
    }
    for (const entry of entries) {
      const full = join(current, entry.name);
      if (entry.isDirectory()) visit(full);
      else if (entry.isFile() && entry.name.toLowerCase().endsWith('.md')) results.push(full);
    }
  }
  visit(dir);
  results.sort();
  return results;
}

function normalizeConditionRef(ref) {
  if (typeof ref !== 'string') return null;
  const idx = ref.indexOf('#');
  if (idx === -1) return { conceptId: ref.trim(), conditionId: null, raw: ref.trim() };
  return {
    conceptId: ref.slice(0, idx).trim(),
    conditionId: ref.slice(idx + 1).trim(),
    raw: ref.trim(),
  };
}

function normalizeSourceEntry(entry, recordAbsPath, rootDir) {
  if (!entry) return null;
  if (typeof entry === 'string') {
    const [rawPath, rawAnchor] = entry.split('#');
    const absPath = isAbsolute(rawPath)
      ? rawPath
      : rawPath.startsWith('.')
        ? resolve(dirname(recordAbsPath), rawPath)
        : resolve(rootDir, rawPath);
    return { raw: entry, absPath, anchor: rawAnchor ?? null };
  }
  if (typeof entry === 'object' && typeof entry.path === 'string') {
    const rawPath = entry.path;
    const absPath = isAbsolute(rawPath)
      ? rawPath
      : rawPath.startsWith('./') || rawPath.startsWith('../')
        ? resolve(dirname(recordAbsPath), rawPath)
        : resolve(rootDir, rawPath);
    return {
      raw: `${entry.path}${entry.section ? `#${entry.section}` : ''}`,
      absPath,
      anchor: entry.section ? String(entry.section) : null,
    };
  }
  return null;
}

function collectFrontmatterSources(data, recordAbsPath, rootDir) {
  const out = [];
  const push = (item) => {
    const norm = normalizeSourceEntry(item, recordAbsPath, rootDir);
    if (norm) out.push(norm);
  };
  if (Array.isArray(data.sources)) data.sources.forEach(push);
  if (data.capability && typeof data.capability === 'object') {
    for (const key of ['obligations', 'scenarios', 'sources']) {
      const arr = data.capability[key];
      if (!Array.isArray(arr)) continue;
      for (const item of arr) {
        if (item && typeof item === 'object' && Array.isArray(item.sources)) {
          item.sources.forEach(push);
        } else {
          push(item);
        }
      }
    }
  }
  return out;
}

export function loadConceptorGraph(rootDir, conceptorDirOpt = '.conceptor', fileContents = null) {
  const absRoot = resolve(rootDir);
  const conceptorDir = isAbsolute(conceptorDirOpt)
    ? resolve(conceptorDirOpt)
    : resolve(absRoot, conceptorDirOpt);
  const meaningDir = join(conceptorDir, 'meaning');
  const sourcesDir = join(conceptorDir, 'sources');

  const projectFiles = fileContents ? [...fileContents.keys()].sort() : walkProjectFiles(absRoot);
  const markdown = (dir) => {
    if (!fileContents) return walkMarkdown(dir);
    const prefix = toPosixPath(relative(absRoot, dir)) + '/';
    return projectFiles.filter((f) => f.startsWith(prefix) && /\.md$/i.test(f))
      .map((f) => resolve(absRoot, f));
  };
  const readText = (path) => fileContents
    ? fileContents.get(toPosixPath(relative(absRoot, path))).toString('utf8')
    : readFileSync(path, 'utf8');
  const sourcePaths = markdown(sourcesDir);
  const sourcesDirExists = fileContents ? sourcePaths.length > 0 : existsSync(sourcesDir) && statSync(sourcesDir).isDirectory();
  const sourceFiles = new Map();
  for (const absPath of sourcePaths) {
    const content = readText(absPath);
    const meta = extractBodyMetadata(content, 1);
    const relPath = toPosixPath(relative(absRoot, absPath));
    sourceFiles.set(resolve(absPath).toLowerCase(), {
      absPath: resolve(absPath),
      relPath,
      content,
      lines: content.replace(/\r\n/g, '\n').split('\n'),
      headings: meta.headings,
    });
  }

  const records = [];
  const recordsById = new Map();
  const duplicateIds = [];
  const parseErrors = [];

  for (const absPath of markdown(meaningDir)) {
    const relPath = toPosixPath(relative(absRoot, absPath));
    const raw = readText(absPath);
    const parsed = parseFrontmatter(raw, relPath);
    if (parsed.errors.length > 0) parseErrors.push(...parsed.errors);
    const meta = extractBodyMetadata(parsed.body, parsed.bodyStartLine);
    const data = parsed.data ?? {};
    const id = typeof data.id === 'string' ? data.id.trim() : '';
    const kind = typeof data.kind === 'string' ? data.kind.trim() : '';
    const status = typeof data.status === 'string' ? data.status.trim() : '';

    const bodySourceLinks = [];
    for (const link of meta.markdownLinks) {
      if (/^https?:\/\//i.test(link.href) || link.href.startsWith('#')) continue;
      const [rawTarget, rawAnchor] = link.href.split('#');
      const targetAbs = resolve(dirname(absPath), rawTarget);
      const targetRel = toPosixPath(relative(conceptorDir, targetAbs));
      if (targetRel === 'sources' || targetRel.startsWith('sources/')) {
        bodySourceLinks.push({
          raw: link.href,
          absPath: targetAbs,
          anchor: rawAnchor ?? null,
          line: link.line,
        });
      }
    }

    const fmSources = collectFrontmatterSources(data, absPath, absRoot);

    const record = {
      id,
      kind,
      status,
      title: typeof data.title === 'string' ? data.title.trim() : '',
      absPath: resolve(absPath),
      relPath,
      data,
      body: parsed.body,
      bodyStartLine: parsed.bodyStartLine,
      headings: meta.headings,
      wikiRefs: meta.wikiRefs,
      markdownLinks: meta.markdownLinks,
      sourceCitations: [...fmSources, ...bodySourceLinks],
      conditions: Array.isArray(data.conditions) ? data.conditions : [],
      reopenWhen: Array.isArray(data.reopen_when) ? data.reopen_when : [],
      relations: Array.isArray(data.relations) ? data.relations : [],
      selectors: Array.isArray(data.selectors) ? data.selectors : [],
      checks: Array.isArray(data.checks) ? data.checks : [],
    };
    records.push(record);
    if (id) {
      if (recordsById.has(id)) duplicateIds.push({ id, relPath });
      else recordsById.set(id, record);
    }
  }

  const outgoing = new Map();
  const incoming = new Map();
  const ensureList = (map, key) => {
    if (!map.has(key)) map.set(key, []);
    return map.get(key);
  };

  const addEdge = (from, to, type, status, stopsAt = null) => {
    if (!from || !to || from === to) return;
    ensureList(outgoing, from).push({ from, to, type, status, stopsAt });
    ensureList(incoming, to).push({ from, to, type, status, stopsAt });
  };

  const termIndex = new Map();
  const discoveryTerms = new Map();
  const banTerms = [];
  const lensMatches = new Map();
  const filesToLenses = new Map();
  const filesToPatterns = new Map();

  for (const record of records) {
    const indexTerm = (term) => {
      if (record.status === 'accepted') {
        const previous = termIndex.get(term);
        if (previous && previous !== record.id) {
          parseErrors.push(record.relPath + ': duplicate accepted term ' + term + ' also names ' + previous);
          return;
        }
        termIndex.set(term, record.id);
      } else if (record.status === 'candidate') discoveryTerms.set(term, record.id);
    };
    if (record.id) {
      indexTerm(record.id.toLowerCase());
    }
    if (record.data.terms && typeof record.data.terms === 'object') {
      const { aliases, ban } = record.data.terms;
      if (Array.isArray(aliases)) {
        for (const alias of aliases) {
          if (typeof alias === 'string' && alias.trim()) {
            indexTerm(alias.trim().toLowerCase());
          }
        }
      }
      if (record.status === 'accepted' && Array.isArray(ban)) {
        for (const entry of ban) {
          if (typeof entry === 'string' && entry.trim()) {
            banTerms.push({
              conceptId: record.id,
              term: entry.trim(),
              reason: `Disallowed term under ${record.id}`,
              scope: null,
              severity: 'warn',
            });
          } else if (entry && typeof entry === 'object' && typeof entry.term === 'string' && entry.term.trim()) {
            banTerms.push({
              conceptId: record.id,
              term: entry.term.trim(),
              reason: String(entry.reason ?? `Disallowed term under ${record.id}`),
              scope: Array.isArray(entry.scope) ? entry.scope : null,
              severity: entry.severity === 'block' ? 'block' : 'warn',
            });
          }
        }
      }
    }

    for (const rel of record.relations) {
      if (rel && typeof rel === 'object' && typeof rel.target === 'string') {
        addEdge(
          record.id,
          rel.target.trim(),
          String(rel.type ?? 'related'),
          String(rel.status ?? 'accepted'),
          rel.stops_at ? String(rel.stops_at) : null,
        );
      }
    }

    if (record.data.capability && Array.isArray(record.data.capability.includes)) {
      for (const target of record.data.capability.includes) {
        if (typeof target === 'string') addEdge(record.id, target.trim(), 'includes', 'accepted');
      }
    }

    for (const ref of record.wikiRefs) {
      addEdge(record.id, ref.targetId, 'mentions', 'accepted');
    }

    if (record.kind === 'lens') {
      const matched = new Set();
      const selectorResults = [];
      for (const selector of record.selectors) {
        const patterns = Array.isArray(selector?.patterns) ? selector.patterns : [];
        const files = projectFiles.filter((file) => matchesAnyGlob(file, patterns));
        selectorResults.push({
          id: selector?.id ?? 'selector',
          role: selector?.role ?? '',
          patterns,
          files,
        });
        for (const file of files) {
          matched.add(file);
          ensureList(filesToLenses, file).push(record.id);
        }
      }
      lensMatches.set(record.id, { files: [...matched].sort(), selectors: selectorResults });

      for (const condRef of record.conditions) {
        const parsedRef = normalizeConditionRef(condRef);
        if (parsedRef?.conceptId) {
          addEdge(record.id, parsedRef.conceptId, 'lens-for', record.status || 'accepted');
        }
      }
    }
  }

  for (const record of records) {
    if (record.kind !== 'pattern') continue;
    const conceptIds = Array.isArray(record.data.concepts) ? record.data.concepts : [];
    for (const cid of conceptIds) {
      if (typeof cid === 'string') addEdge(record.id, cid.trim(), 'pattern-for', record.status || 'candidate');
    }
    const lensIds = [];
    if (typeof record.data.lens === 'string') lensIds.push(record.data.lens.trim());
    if (Array.isArray(record.data.lenses)) {
      for (const lid of record.data.lenses) {
        if (typeof lid === 'string') lensIds.push(lid.trim());
      }
    }
    const matchedFiles = new Set();
    for (const lid of lensIds) {
      addEdge(record.id, lid, 'uses-lens', record.status || 'candidate');
      const lm = lensMatches.get(lid);
      if (lm) lm.files.forEach((f) => matchedFiles.add(f));
    }
    if (Array.isArray(record.data.paths)) {
      for (const file of projectFiles) {
        if (matchesAnyGlob(file, record.data.paths)) matchedFiles.add(file);
      }
    }
    for (const file of matchedFiles) {
      ensureList(filesToPatterns, file).push(record.id);
    }
  }

  return {
    rootDir: absRoot,
    conceptorDir,
    meaningDir,
    sourcesDir,
    sourcesDirExists,
    records,
    recordsById,
    duplicateIds,
    parseErrors,
    sourceFiles,
    projectFiles,
    outgoing,
    incoming,
    lensMatches,
    filesToLenses,
    filesToPatterns,
    termIndex,
    discoveryTerms,
    fileContents,
    banTerms,
  };
}

export function extractSourceExcerpt(graph, citation, maxChars = 420) {
  const src = graph.sourceFiles.get(resolve(citation.absPath).toLowerCase());
  if (!src) return null;
  if (!citation.anchor) {
    const snippet = src.content.trim().slice(0, maxChars);
    return { relPath: src.relPath, anchor: null, excerpt: snippet };
  }
  const needle = citation.anchor.trim().toLowerCase();
  const headingIndex = src.headings.findIndex(
    (h) => h.normalizedRaw === needle || h.slug === needle || h.raw.toLowerCase() === needle,
  );
  if (headingIndex === -1) return null;
  const startLine = src.headings[headingIndex].line - 1;
  const heading = src.headings[headingIndex];
  const nextHeading = src.headings.slice(headingIndex + 1).find((h) => h.level <= heading.level);
  const context = [src.lines.slice(0, src.headings[0].line - 1).join('\n').trim()];
  let level = heading.level;
  for (let i = headingIndex - 1; i >= 0; i--) {
    const parent = src.headings[i];
    if (parent.level >= level) continue;
    context.splice(1, 0, src.lines[parent.line - 1]);
    level = parent.level;
  }
  const endLine = nextHeading ? nextHeading.line - 1 : src.lines.length;
  const sectionText = src.lines.slice(startLine, endLine).join('\n').trim();
  return {
    relPath: src.relPath,
    anchor: citation.anchor,
    context,
    excerpt: sectionText.length > maxChars ? `${sectionText.slice(0, maxChars - 3)}...` : sectionText,
  };
}
