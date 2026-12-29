import { existsSync, readFileSync } from 'node:fs';
import { dirname, extname, join, posix, resolve } from 'node:path';
import { matchesAnyGlob, toPosixPath } from './glob.mjs';

const CODE_EXTENSIONS = new Set([
  '.js',
  '.mjs',
  '.cjs',
  '.jsx',
  '.ts',
  '.tsx',
  '.mts',
  '.cts',
  '.py',
  '.rs',
  '.go',
  '.cs',
  '.java',
]);

const JS_EXTENSIONS = new Set(['.js', '.mjs', '.cjs', '.jsx', '.ts', '.tsx', '.mts', '.cts']);
const JS_RESOLVE_EXTS = ['.ts', '.tsx', '.mts', '.cts', '.mjs', '.js', '.jsx', '.cjs'];

const CONFIG_BASENAMES = new Set([
  'package.json',
  'package-lock.json',
  'pnpm-lock.yaml',
  'yarn.lock',
  'pyproject.toml',
  'cargo.toml',
  'cargo.lock',
  'license',
  '.gitignore',
  '.gitattributes',
]);

export function classifyFileRole(relPath) {
  const rel = toPosixPath(relPath);
  const lower = rel.toLowerCase();
  if (lower === '.conceptor' || lower.startsWith('.conceptor/')) return 'conceptor';

  if (
    /(?:^|\/)(?:tests?|__tests__|checks)\//i.test(rel) ||
    /\.(?:test|spec)\.[^/]+$/i.test(rel) ||
    /(?:^|\/)test_[^/]+\.py$/i.test(rel) ||
    /_test\.(?:py|rs|go)$/i.test(rel)
  ) {
    return 'test';
  }

  if (lower.endsWith('.md') || lower.startsWith('docs/')) return 'doc';

  const base = posix.basename(lower);
  if (
    CONFIG_BASENAMES.has(base) ||
    base.startsWith('tsconfig') ||
    base.includes('.config.') ||
    lower.startsWith('.github/') ||
    lower.startsWith('.claude-plugin/') ||
    lower.startsWith('.codex-plugin/') ||
    lower.startsWith('.agents/')
  ) {
    return 'config';
  }

  const ext = extname(lower);
  if (CODE_EXTENSIONS.has(ext)) return 'code';
  return 'other';
}

function stripCommentsPreserveStrings(sourceText, style) {
  const src = String(sourceText ?? '');
  let out = '';
  let i = 0;
  const len = src.length;

  while (i < len) {
    const ch = src[i];
    const next = src[i + 1];

    if (style === 'py') {
      if ((ch === '"' || ch === "'") && src[i + 1] === ch && src[i + 2] === ch) {
        const q = ch.repeat(3);
        out += q;
        i += 3;
        while (i < len) {
          if (src[i] === '\\' && i + 1 < len) {
            out += src[i] + src[i + 1];
            i += 2;
            continue;
          }
          if (src.slice(i, i + 3) === q) {
            out += q;
            i += 3;
            break;
          }
          out += src[i];
          i += 1;
        }
        continue;
      }
      if (ch === '"' || ch === "'") {
        out += ch;
        i += 1;
        while (i < len) {
          if (src[i] === '\\' && i + 1 < len) {
            out += src[i] + src[i + 1];
            i += 2;
            continue;
          }
          out += src[i];
          if (src[i] === ch || src[i] === '\n') {
            i += 1;
            break;
          }
          i += 1;
        }
        continue;
      }
      if (ch === '#') {
        while (i < len && src[i] !== '\n') i += 1;
        continue;
      }
      out += ch;
      i += 1;
      continue;
    }

    // JS / TS / Rust / C-like comments
    if (ch === '"' || ch === "'" || (style === 'js' && ch === '`')) {
      const quote = ch;
      out += ch;
      i += 1;
      while (i < len) {
        if (src[i] === '\\' && i + 1 < len) {
          out += src[i] + src[i + 1];
          i += 2;
          continue;
        }
        out += src[i];
        if (src[i] === quote) {
          i += 1;
          break;
        }
        if (quote !== '`' && src[i] === '\n') {
          i += 1;
          break;
        }
        i += 1;
      }
      continue;
    }

    if (ch === '/' && next === '/') {
      while (i < len && src[i] !== '\n') i += 1;
      continue;
    }
    if (ch === '/' && next === '*') {
      i += 2;
      while (i < len) {
        if (src[i] === '*' && src[i + 1] === '/') {
          i += 2;
          break;
        }
        if (src[i] === '\n') out += '\n';
        i += 1;
      }
      continue;
    }

    out += ch;
    i += 1;
  }

  return out;
}

export function scanSourceStructure(sourceText, extInput) {
  const ext = String(extInput ?? '').toLowerCase();
  const style = ext === '.py' ? 'py' : 'js';
  const cleaned = stripCommentsPreserveStrings(sourceText, style);
  const loc = cleaned
    .split(/\r?\n/)
    .map((l) => l.trim())
    .filter(Boolean).length;

  const imports = new Set();
  const symbols = new Set();

  if (JS_EXTENSIONS.has(ext)) {
    const patterns = [
      /\b(?:import|export)\s+(?:type\s+)?(?:[\s\S]*?\s+from\s+)?['"]([^'"]+)['"]/g,
      /\bimport\s*\(\s*['"]([^'"]+)['"]\s*\)/g,
      /\brequire\s*\(\s*['"]([^'"]+)['"]\s*\)/g,
    ];
    for (const re of patterns) {
      for (const m of cleaned.matchAll(re)) {
        if (m[1]) imports.add(m[1].trim());
      }
    }
    for (const m of cleaned.matchAll(
      /\bexport\s+(?:default\s+)?(?:async\s+)?(?:function|class|const|let|var|type|interface|enum)\s+([A-Za-z_$][A-Za-z0-9_$]*)/g,
    )) {
      symbols.add(m[1]);
    }
  } else if (ext === '.py') {
    for (const m of cleaned.matchAll(/^\s*from\s+(\.+[A-Za-z0-9_.]*|[A-Za-z_][A-Za-z0-9_.]*)\s+import\s+/gm)) {
      if (m[1]) imports.add(m[1].trim());
    }
    for (const m of cleaned.matchAll(/^\s*import\s+([A-Za-z_][A-Za-z0-9_.,\s]*)/gm)) {
      for (const part of m[1].split(',')) {
        const mod = part.trim().split(/\s+as\s+/i)[0]?.trim();
        if (mod) imports.add(mod);
      }
    }
    for (const m of cleaned.matchAll(/^\s*(?:async\s+)?(?:def|class)\s+([A-Za-z_][A-Za-z0-9_]*)/gm)) {
      symbols.add(m[1]);
    }
  } else if (ext === '.rs') {
    for (const m of cleaned.matchAll(/\bmod\s+([A-Za-z_][A-Za-z0-9_]*)\s*;/g)) {
      imports.add(`mod:${m[1]}`);
    }
    for (const m of cleaned.matchAll(/\buse\s+((?:crate|super|self)::[A-Za-z0-9_:]+)/g)) {
      imports.add(m[1]);
    }
    for (const m of cleaned.matchAll(/\bpub(?:\([^)]*\))?\s+(?:async\s+)?(?:fn|struct|enum|trait|type)\s+([A-Za-z_][A-Za-z0-9_]*)/g)) {
      symbols.add(m[1]);
    }
  }

  return {
    imports: [...imports],
    symbols: [...symbols],
    loc,
  };
}

function findInFileSet(candidate, fileMap) {
  const norm = toPosixPath(candidate);
  return fileMap.get(norm.toLowerCase()) ?? null;
}

export function resolveImportSpecifier(fromRelPath, specifier, projectFilesOrMap) {
  const spec = String(specifier ?? '').trim();
  if (!spec) return null;

  let fileMap;
  if (projectFilesOrMap instanceof Map) {
    fileMap = projectFilesOrMap;
  } else {
    fileMap = new Map();
    for (const f of projectFilesOrMap ?? []) {
      const norm = toPosixPath(f);
      fileMap.set(norm.toLowerCase(), norm);
    }
  }

  const fromPosix = toPosixPath(fromRelPath);
  const fromDir = posix.dirname(fromPosix) === '.' ? '' : posix.dirname(fromPosix);
  const ext = extname(fromPosix).toLowerCase();

  if (JS_EXTENSIONS.has(ext)) {
    if (spec.startsWith('node:')) return null;
    let basePath = null;
    if (spec.startsWith('./') || spec.startsWith('../')) {
      basePath = posix.normalize(fromDir ? `${fromDir}/${spec}` : spec);
    } else if (spec.startsWith('@/')) {
      basePath = posix.normalize(`src/${spec.slice(2)}`);
    } else {
      return null;
    }

    const candidates = [basePath];
    const specExt = extname(basePath).toLowerCase();
    if (specExt === '.js' || specExt === '.mjs' || specExt === '.cjs') {
      const stem = basePath.slice(0, -specExt.length);
      for (const alt of JS_RESOLVE_EXTS) candidates.push(`${stem}${alt}`);
    } else if (!specExt) {
      for (const alt of JS_RESOLVE_EXTS) candidates.push(`${basePath}${alt}`);
      for (const alt of JS_RESOLVE_EXTS) candidates.push(`${basePath}/index${alt}`);
    }

    for (const cand of candidates) {
      const hit = findInFileSet(cand, fileMap);
      if (hit) return hit;
    }
    return null;
  }

  if (ext === '.py') {
    let baseDir = fromDir;
    let remainder = spec;
    if (spec.startsWith('.')) {
      let dots = 0;
      while (dots < spec.length && spec[dots] === '.') dots += 1;
      remainder = spec.slice(dots);
      for (let up = 1; up < dots; up += 1) {
        baseDir = posix.dirname(baseDir);
        if (baseDir === '.') baseDir = '';
      }
      const relPart = remainder.replace(/\./g, '/');
      const targetBase = relPart ? (baseDir ? `${baseDir}/${relPart}` : relPart) : baseDir;
      for (const cand of [`${targetBase}.py`, `${targetBase}/__init__.py`]) {
        const hit = findInFileSet(posix.normalize(cand), fileMap);
        if (hit) return hit;
      }
      return null;
    }

    const dotted = spec.replace(/\./g, '/');
    const parts = dotted.split('/');
    for (let len = parts.length; len >= 1; len -= 1) {
      const sub = parts.slice(0, len).join('/');
      for (const prefix of ['', 'src/']) {
        for (const cand of [`${prefix}${sub}.py`, `${prefix}${sub}/__init__.py`]) {
          const hit = findInFileSet(cand, fileMap);
          if (hit) return hit;
        }
      }
    }
    return null;
  }

  if (ext === '.rs') {
    if (spec.startsWith('mod:')) {
      const name = spec.slice(4);
      const base = fromDir ? `${fromDir}/${name}` : name;
      for (const cand of [`${base}.rs`, `${base}/mod.rs`]) {
        const hit = findInFileSet(posix.normalize(cand), fileMap);
        if (hit) return hit;
      }
      return null;
    }
    if (spec.startsWith('crate::')) {
      const parts = spec.slice('crate::'.length).split('::');
      for (let len = parts.length; len >= 1; len -= 1) {
        const sub = parts.slice(0, len).join('/');
        for (const cand of [`src/${sub}.rs`, `src/${sub}/mod.rs`, `${sub}.rs`, `${sub}/mod.rs`]) {
          const hit = findInFileSet(cand, fileMap);
          if (hit) return hit;
        }
      }
    }
    return null;
  }

  return null;
}

function collectPackageEntrypoints(rootDir, fileMap, fileOverrides) {
  const entries = new Set();
  const pkgPath = join(rootDir, 'package.json');
  if (fileOverrides ? !fileOverrides.has('package.json') : !existsSync(pkgPath)) return entries;
  try {
    const pkg = JSON.parse(fileOverrides ? fileOverrides.get('package.json').toString('utf8') : readFileSync(pkgPath, 'utf8'));
    const addValue = (val) => {
      if (typeof val === 'string') {
        const hit = findInFileSet(val, fileMap);
        if (hit) entries.add(hit);
      } else if (val && typeof val === 'object') {
        for (const v of Object.values(val)) addValue(v);
      }
    };
    addValue(pkg.main);
    addValue(pkg.module);
    addValue(pkg.bin);
    addValue(pkg.exports);
  } catch {
    // Ignore malformed package.json during static entrypoint discovery.
  }
  return entries;
}

const CONVENTIONAL_ENTRYPOINT_PATTERNS = [
  'plugins/*/bin/*',
  'plugins/*/hooks/*',
  'bin/*',
  'src/index.*',
  'src/main.*',
  'src/app.*',
  'src/cli.*',
  'src/server.*',
  'src/lib.rs',
  'index.*',
  'main.py',
  'cli.py',
  'app.py',
];

export function buildCodeGraph(rootDir, projectFiles, fileOverrides = null) {
  const absRoot = resolve(rootDir);
  const files = [...new Set((projectFiles ?? []).map(toPosixPath))].sort();
  const fileMap = new Map();
  for (const f of files) fileMap.set(f.toLowerCase(), f);

  const roleOf = new Map();
  const locOf = new Map();
  const importsOf = new Map();
  const importedBy = new Map();
  const symbolsOf = new Map();
  const rawImportsOf = new Map();

  for (const f of files) {
    roleOf.set(f, classifyFileRole(f));
    importsOf.set(f, new Set());
    importedBy.set(f, new Set());
  }

  for (const f of files) {
    const role = roleOf.get(f);
    if (role !== 'code' && role !== 'test') continue;
    const ext = extname(f).toLowerCase();
    if (!CODE_EXTENSIONS.has(ext)) continue;

    let text = null;
    if (fileOverrides) {
      if (!fileOverrides.has(f)) throw new Error('Missing snapshot content for ' + f);
      text = fileOverrides.get(f).toString('utf8');
    } else {
      const abs = join(absRoot, f);
      if (!existsSync(abs)) continue;
      try {
        text = readFileSync(abs, 'utf8');
      } catch {
        continue;
      }
    }
    if (text === null || text === undefined) continue;

    const scanned = scanSourceStructure(text, ext);
    locOf.set(f, scanned.loc);
    symbolsOf.set(f, scanned.symbols);
    rawImportsOf.set(f, scanned.imports);

    for (const spec of scanned.imports) {
      const target = resolveImportSpecifier(f, spec, fileMap);
      if (target && target !== f) {
        importsOf.get(f).add(target);
        importedBy.get(target).add(f);
      }
    }
  }

  const declaredEntrypoints = collectPackageEntrypoints(absRoot, fileMap, fileOverrides);
  for (const f of files) {
    if (roleOf.get(f) !== 'code') continue;
    if (matchesAnyGlob(f, CONVENTIONAL_ENTRYPOINT_PATTERNS)) {
      declaredEntrypoints.add(f);
    }
  }

  return {
    rootDir: absRoot,
    files,
    fileMap,
    roleOf,
    locOf,
    importsOf,
    importedBy,
    symbolsOf,
    rawImportsOf,
    declaredEntrypoints,
  };
}
