import { createReadStream, existsSync, readdirSync, statSync } from 'node:fs';
import { basename, join, resolve } from 'node:path';
import { createInterface } from 'node:readline';

function normalizeCwd(p) {
  return String(p ?? '')
    .replace(/\\/g, '/')
    .replace(/\/+$/, '')
    .toLowerCase();
}

function stripInjectedBlocks(text) {
  return String(text ?? '')
    .replace(/<SYSTEM_MESSAGE>[\s\S]*?<\/SYSTEM_MESSAGE>/gi, '')
    .replace(/<ADDITIONAL_METADATA>[\s\S]*?<\/ADDITIONAL_METADATA>/gi, '')
    .replace(/<conceptor-inert-record>[\s\S]*?<\/conceptor-inert-record>/gi, '')
    .replace(/<USER_REQUEST>/gi, '')
    .replace(/<\/USER_REQUEST>/gi, '')
    .trim();
}

function extractTextFromContent(content) {
  if (typeof content === 'string') return content;
  if (Array.isArray(content)) {
    return content
      .map((part) => {
        if (typeof part === 'string') return part;
        if (part && typeof part === 'object' && (part.type === 'text' || part.type === 'input_text' || part.type === 'output_text')) {
          return String(part.text ?? '');
        }
        return '';
      })
      .filter(Boolean)
      .join('\n');
  }
  return '';
}

function collectJsonlFiles(sourcePath) {
  const abs = resolve(sourcePath);
  if (!existsSync(abs)) return [];
  const st = statSync(abs);
  if (st.isFile()) return [abs];
  const files = [];
  function visit(dir) {
    let entries;
    try {
      entries = readdirSync(dir, { withFileTypes: true });
    } catch {
      return;
    }
    for (const entry of entries) {
      const full = join(dir, entry.name);
      if (entry.isDirectory()) visit(full);
      else if (entry.isFile() && entry.name.toLowerCase().endsWith('.jsonl')) {
        try {
          files.push({ full, mtimeMs: statSync(full).mtimeMs });
        } catch {
          // Skip transient files that disappeared during traversal.
        }
      }
    }
  }
  visit(abs);
  files.sort((a, b) => b.mtimeMs - a.mtimeMs);
  return files.map((f) => f.full);
}

function parseJsonlLine(obj) {
  if (!obj || typeof obj !== 'object') return null;

  // Claude Code session JSONL
  if ((obj.type === 'user' || obj.type === 'assistant') && obj.message) {
    const text = stripInjectedBlocks(extractTextFromContent(obj.message.content));
    if (!text) return null;
    return {
      role: obj.type,
      cwd: obj.cwd ?? null,
      timestamp: obj.timestamp ?? null,
      text,
    };
  }

  // Codex rollout JSONL
  if (obj.type === 'session_meta' && obj.payload?.cwd) {
    return { metaCwd: obj.payload.cwd };
  }
  if (obj.type === 'turn_context' && obj.payload?.cwd) {
    return { metaCwd: obj.payload.cwd };
  }
  if (obj.type === 'response_item' && obj.payload?.type === 'message') {
    const role = obj.payload.role;
    if (role !== 'user' && role !== 'assistant') return null;
    const text = stripInjectedBlocks(extractTextFromContent(obj.payload.content));
    if (!text) return null;
    return { role, cwd: null, timestamp: obj.timestamp ?? null, text };
  }
  if (obj.type === 'event_msg' && obj.payload?.type === 'user_message') {
    const text = stripInjectedBlocks(obj.payload.message ?? '');
    if (!text) return null;
    return { role: 'user', cwd: null, timestamp: obj.timestamp ?? null, text };
  }

  // Antigravity session JSONL
  if ((obj.role === 'user' || obj.role === 'assistant' || obj.role === 'model') && (obj.content || obj.text)) {
    const role = obj.role === 'model' ? 'assistant' : obj.role;
    const text = stripInjectedBlocks(extractTextFromContent(obj.content ?? obj.text));
    if (!text) return null;
    return { role, cwd: obj.cwd ?? null, timestamp: obj.timestamp ?? null, text };
  }

  return null;
}

export async function extractChatHistory(options = {}) {
  const sourcePath = options.source;
  if (!sourcePath) throw new Error('extract-chat requires --source <path>');
  const targetCwd = options.cwd ? normalizeCwd(options.cwd) : null;
  const limit = Math.max(1, Number(options.limit ?? 40));
  const maxChars = Math.max(1000, Number(options.maxChars ?? 24000));

  const files = collectJsonlFiles(sourcePath);
  const collected = [];
  let totalChars = 0;

  for (const filePath of files) {
    if (collected.length >= limit || totalChars >= maxChars) break;
    let sessionCwd = null;
    const sessionEntries = [];

    const rl = createInterface({
      input: createReadStream(filePath, { encoding: 'utf8' }),
      crlfDelay: Infinity,
    });

    for await (const line of rl) {
      if (!line.trim()) continue;
      let parsed;
      try {
        parsed = JSON.parse(line);
      } catch {
        continue;
      }
      const item = parseJsonlLine(parsed);
      if (!item) continue;
      if (item.metaCwd) {
        sessionCwd = normalizeCwd(item.metaCwd);
        continue;
      }
      if (item.cwd && !sessionCwd) sessionCwd = normalizeCwd(item.cwd);
      sessionEntries.push(item);
    }

    if (targetCwd) {
      if (!sessionCwd && files.length > 1) continue;
      if (sessionCwd && sessionCwd !== targetCwd && !sessionCwd.startsWith(`${targetCwd}/`)) continue;
    }

    const sessionLabel = basename(filePath, '.jsonl');
    for (const entry of sessionEntries) {
      if (collected.length >= limit || totalChars >= maxChars) break;
      const clipped = entry.text.length > 1200 ? `${entry.text.slice(0, 1197)}...` : entry.text;
      if (totalChars + clipped.length > maxChars && collected.length > 0) break;
      collected.push({
        session: sessionLabel,
        timestamp: entry.timestamp,
        role: entry.role,
        text: clipped,
      });
      totalChars += clipped.length;
    }
  }

  return {
    scannedFiles: files.length,
    returnedMessages: collected.length,
    totalChars,
    messages: collected,
  };
}
