import { spawnSync } from 'node:child_process';
import { lstatSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';

const maxBytes = 256 * 1024 * 1024;

function git(root, args, input) {
  const result = spawnSync('git', [
    '--no-optional-locks', '--no-lazy-fetch', '--no-replace-objects',
    '-c', 'core.fsmonitor=false', ...args,
  ], { cwd: root, input, timeout: 10000, maxBuffer: 32 * 1024 * 1024, windowsHide: true });
  if (result.error || result.status !== 0) {
    throw new Error('Cannot read Git snapshot (' + args[0] + '): ' +
      (result.error?.message ?? result.stderr.toString().trim()));
  }
  return result.stdout;
}

function paths(data) {
  const text = data.toString('utf8');
  if (!data.equals(Buffer.from(text)) || (text && !text.endsWith('\0'))) {
    throw new Error('Invalid Git path listing');
  }
  return text.split('\0').slice(0, -1);
}

function checkPath(path) {
  if (!path || /[\\\r\n]/.test(path) || path.split('/').some((part) => ['.', '..', '.git', ''].includes(part))) {
    throw new Error('Unsupported snapshot path: ' + path);
  }
}

export function resolveCommit(root, ref) {
  const oid = git(root, ['rev-parse', '--verify', '--end-of-options', ref + '^{commit}']).toString().trim();
  if (!/^(?:[a-f0-9]{40}|[a-f0-9]{64})$/.test(oid)) throw new Error('Invalid commit: ' + ref);
  return oid;
}

function readBatch(root, batch, files) {
  const data = git(root, ['cat-file', '--batch'], batch.map((entry) => entry.oid + '\n').join(''));
  let offset = 0;
  for (const { oid, size, path } of batch) {
    const header = Buffer.from(oid + ' blob ' + size + '\n');
    if (!data.subarray(offset, offset + header.length).equals(header)) {
      throw new Error('Cannot read Git blob for ' + path);
    }
    offset += header.length;
    files.set(path, data.subarray(offset, offset + size));
    offset += size;
    if (data[offset++] !== 10) throw new Error('Incomplete Git blob for ' + path);
  }
  if (offset !== data.length) throw new Error('Unexpected Git blob output');
}

export function commitFiles(root, commit) {
  const files = new Map();
  const entries = paths(git(root, ['ls-tree', '-rlz', commit]));
  let batch = [];
  let bytes = 0;
  let total = 0;
  for (const entry of entries) {
    const tab = entry.indexOf('\t');
    const path = entry.slice(tab + 1);
    checkPath(path);
    const match = entry.slice(0, tab).match(/^100(?:644|755) blob ([a-f0-9]+) +([0-9]+)$/);
    if (!match) throw new Error('Unsupported snapshot entry: ' + path);
    const size = Number(match[2]);
    total += size;
    if (total > maxBytes || size > 16 * 1024 * 1024) throw new Error('Git snapshot exceeds read limit: ' + path);
    if (bytes + size > 16 * 1024 * 1024 || batch.length >= 4096) {
      readBatch(root, batch, files);
      batch = [];
      bytes = 0;
    }
    batch.push({ oid: match[1], size, path });
    bytes += size;
  }
  if (batch.length) readBatch(root, batch, files);
  return files;
}

export function workingFiles(root) {
  if (git(root, ['ls-files', '-u', '-z']).length) throw new Error('Unresolved index entries');
  const files = new Map();
  const entries = paths(git(root, ['ls-files', '-z', '--cached', '--others', '--exclude-standard']));
  let total = 0;
  for (const path of entries) {
    checkPath(path);
    const abs = resolve(root, path);
    const segments = path.split('/');
    for (let i = 1; i < segments.length; i++) {
      const parent = lstatSync(resolve(root, ...segments.slice(0, i)), { throwIfNoEntry: false });
      if (!parent) break;
      if (!parent.isDirectory()) throw new Error('Unsupported working tree parent: ' + path);
    }
    const stat = lstatSync(abs, { throwIfNoEntry: false });
    if (!stat) continue;
    if (!stat.isFile()) throw new Error('Unsupported working tree entry: ' + path);
    total += stat.size;
    if (total > maxBytes || stat.size > 16 * 1024 * 1024) throw new Error('Working tree exceeds read limit: ' + path);
    const content = readFileSync(abs);
    if (content.length !== stat.size) throw new Error('Working tree changed during read: ' + path);
    files.set(path, content);
  }
  return files;
}

export function diffStats(root, base, head, before, after) {
  const args = ['diff', '--no-ext-diff', '--no-textconv', '--no-renames', '--numstat', '-z', base];
  if (head) args.push(head);
  const changed = new Set();
  let insertions = 0;
  let deletions = 0;
  for (const entry of paths(git(root, args))) {
    const match = entry.match(/^([0-9]+|-)\t([0-9]+|-)\t(.+)$/);
    if (!match) throw new Error('Invalid Git numstat entry');
    changed.add(match[3]);
    insertions += Number(match[1]) || 0;
    deletions += Number(match[2]) || 0;
  }
  for (const [path, content] of after) {
    if (!before.has(path) && !changed.has(path)) {
      changed.add(path);
      if (!content.includes(0)) insertions += content.toString().split(/\n/).length - Number(content.length === 0 || content.at(-1) === 10);
    }
  }
  for (const [path, content] of before) {
    const other = after.get(path);
    if (!other) changed.add(path);
    else if (!changed.has(path) && !content.equals(other)) {
      const normalized = (value) => value.toString('utf8').replaceAll('\r\n', '\n');
      if (head || content.includes(0) || other.includes(0) || normalized(content) !== normalized(other)) changed.add(path);
    }
  }
  const changedFiles = [...changed].sort();
  return { filesChanged: changedFiles.length, insertions, deletions, changedFiles };
}
