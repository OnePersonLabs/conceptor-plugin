import { existsSync, readdirSync, statSync } from 'node:fs';
import { dirname, join, relative, resolve } from 'node:path';

const DEFAULT_SKIP_DIRS = new Set([
  '.git',
  'node_modules',
  'target',
  '__pycache__',
  '.venv',
  'venv',
  '.local',
  '.cache',
  'build',
  'out',
  'dist',
  '.next',
  '.conceptor-temp',
  '.codex-attachments',
]);

export function toPosixPath(inputPath) {
  return String(inputPath ?? '')
    .replace(/\\/g, '/')
    .replace(/\/+/g, '/')
    .replace(/^\.\//, '')
    .replace(/^\//, '');
}

function expandBraces(pattern) {
  const match = pattern.match(/\{([^{}]+)\}/);
  if (!match) return [pattern];
  const prefix = pattern.slice(0, match.index);
  const suffix = pattern.slice(match.index + match[0].length);
  const parts = match[1].split(',');
  const results = [];
  for (const part of parts) {
    for (const expanded of expandBraces(prefix + part + suffix)) {
      results.push(expanded);
    }
  }
  return results;
}

function singleGlobToRegexSource(rawPattern) {
  const pattern = toPosixPath(rawPattern);
  let out = '^';
  let i = 0;
  while (i < pattern.length) {
    const ch = pattern[i];
    if (ch === '*') {
      if (pattern[i + 1] === '*') {
        if (pattern[i + 2] === '/') {
          out += '(?:.*/)?';
          i += 3;
          continue;
        }
        out += '.*';
        i += 2;
        continue;
      }
      out += '[^/]*';
      i += 1;
      continue;
    }
    if (ch === '?') {
      out += '[^/]';
      i += 1;
      continue;
    }
    if ('\\^$.|+()[]{}'.includes(ch)) {
      out += `\\${ch}`;
    } else {
      out += ch;
    }
    i += 1;
  }
  out += '$';
  return out;
}

export function globToRegExp(pattern, options = {}) {
  const caseInsensitive =
    options.caseInsensitive ?? (process.platform === 'win32' || process.platform === 'darwin');
  const variants = expandBraces(toPosixPath(pattern));
  const combined = variants.map(singleGlobToRegexSource).join('|');
  return new RegExp(`(?:${combined})`, caseInsensitive ? 'i' : '');
}

export function matchesGlob(relPath, pattern, options = {}) {
  if (!pattern || typeof pattern !== 'string') return false;
  return globToRegExp(pattern, options).test(toPosixPath(relPath));
}

export function matchesAnyGlob(relPath, patterns, options = {}) {
  if (!Array.isArray(patterns) || patterns.length === 0) return false;
  const normalized = toPosixPath(relPath);
  for (const pattern of patterns) {
    if (typeof pattern === 'string' && globToRegExp(pattern, options).test(normalized)) {
      return true;
    }
  }
  return false;
}

export function walkProjectFiles(rootDir, options = {}) {
  const skipDirs = options.skipDirs ?? DEFAULT_SKIP_DIRS;
  const absRoot = resolve(rootDir);
  const files = [];

  function visit(currentDir) {
    let entries;
    try {
      entries = readdirSync(currentDir, { withFileTypes: true });
    } catch {
      return;
    }
    for (const entry of entries) {
      const fullPath = join(currentDir, entry.name);
      if (entry.isDirectory()) {
        if (skipDirs.has(entry.name)) continue;
        visit(fullPath);
      } else if (entry.isFile()) {
        files.push(toPosixPath(relative(absRoot, fullPath)));
      }
    }
  }

  visit(absRoot);
  files.sort();
  return files;
}

function existingDirectoryAncestor(candidatePath) {
  let current = resolve(candidatePath);
  while (true) {
    try {
      const stats = statSync(current);
      if (stats.isDirectory()) return current;
      return dirname(current);
    } catch {
      const parent = dirname(current);
      if (parent === current) return null;
      current = parent;
    }
  }
}

export function findProjectContext(startPath, cwdFallback, conceptorDirName = '.conceptor') {
  const base = cwdFallback ? resolve(cwdFallback) : process.cwd();
  const target = startPath ? resolve(base, startPath) : base;
  let dir = existingDirectoryAncestor(target);
  if (!dir) return null;

  while (true) {
    const candidate = join(dir, conceptorDirName);
    try {
      if (existsSync(candidate) && statSync(candidate).isDirectory()) {
        return { root: dir, conceptorDir: candidate };
      }
    } catch {
      // Unreadable directory entry; continue upward until repo boundary.
    }
    // Nested repositories and Git worktrees own separate meaning roots.
    if (existsSync(join(dir, '.git'))) {
      return null;
    }
    const parent = dirname(dir);
    if (parent === dir) return null;
    dir = parent;
  }
}
