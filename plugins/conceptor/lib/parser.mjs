function stripInlineComment(line) {
  let quote = null;
  for (let i = 0; i < line.length; i += 1) {
    const ch = line[i];
    if (quote) {
      if (quote === '"' && ch === '\\') {
        i += 1;
        continue;
      }
      if (quote === "'" && ch === "'" && line[i + 1] === "'") {
        i += 1;
        continue;
      }
      if (ch === quote) quote = null;
      continue;
    }
    if (ch === '"' || ch === "'") {
      quote = ch;
      continue;
    }
    if (ch === '#' && (i === 0 || /\s/.test(line[i - 1]))) {
      return line.slice(0, i).trimEnd();
    }
  }
  return line.trimEnd();
}

function coerceScalar(raw, quoted = false) {
  if (quoted) return raw;
  const trimmed = raw.trim();
  if (trimmed === '' || trimmed === 'null' || trimmed === '~') return null;
  if (trimmed === 'true') return true;
  if (trimmed === 'false') return false;
  if (/^-?(?:0|[1-9]\d*)(?:\.\d+)?$/.test(trimmed)) {
    return Number(trimmed);
  }
  return trimmed;
}

function parseQuotedString(text, startIndex) {
  const quote = text[startIndex];
  let out = '';
  let i = startIndex + 1;
  while (i < text.length) {
    const ch = text[i];
    if (quote === '"') {
      if (ch === '\\') {
        const next = text[i + 1];
        if (next === 'n') out += '\n';
        else if (next === 'r') out += '\r';
        else if (next === 't') out += '\t';
        else if (next === '"' || next === '\\' || next === '/') out += next;
        else if (next !== undefined) out += next;
        i += 2;
        continue;
      }
      if (ch === '"') return { value: out, nextIndex: i + 1 };
      out += ch;
      i += 1;
    } else {
      if (ch === "'" && text[i + 1] === "'") {
        out += "'";
        i += 2;
        continue;
      }
      if (ch === "'") return { value: out, nextIndex: i + 1 };
      out += ch;
      i += 1;
    }
  }
  throw new Error(`Unterminated ${quote} string in YAML frontmatter`);
}

function skipFlowWhitespaceAndComments(text, index) {
  let i = index;
  while (i < text.length) {
    const ch = text[i];
    if (/\s/.test(ch)) {
      i += 1;
      continue;
    }
    if (ch === '#' && (i === 0 || /\s/.test(text[i - 1]))) {
      while (i < text.length && text[i] !== '\n') i += 1;
      continue;
    }
    break;
  }
  return i;
}

function parseFlowValue(text, startIndex) {
  let i = skipFlowWhitespaceAndComments(text, startIndex);
  if (i >= text.length) throw new Error('Unexpected end of YAML flow value');
  const ch = text[i];
  if (ch === '[') return parseFlowArray(text, i);
  if (ch === '{') return parseFlowObject(text, i);
  if (ch === '"' || ch === "'") return parseQuotedString(text, i);

  let raw = '';
  while (i < text.length) {
    const c = text[i];
    if (c === ',' || c === ']' || c === '}') break;
    if (c === '#' && raw.length > 0 && /\s/.test(raw[raw.length - 1])) {
      while (i < text.length && text[i] !== '\n') i += 1;
      break;
    }
    raw += c;
    i += 1;
  }
  return { value: coerceScalar(raw, false), nextIndex: i };
}

function parseFlowArray(text, startIndex) {
  const arr = [];
  let i = startIndex + 1;
  while (true) {
    i = skipFlowWhitespaceAndComments(text, i);
    if (i >= text.length) throw new Error('Unterminated YAML flow array');
    if (text[i] === ']') return { value: arr, nextIndex: i + 1 };
    const item = parseFlowValue(text, i);
    arr.push(item.value);
    i = skipFlowWhitespaceAndComments(text, item.nextIndex);
    if (text[i] === ',') {
      i += 1;
      continue;
    }
    if (text[i] === ']') return { value: arr, nextIndex: i + 1 };
    throw new Error(`Expected ',' or ']' in YAML flow array near: ${text.slice(i, i + 24)}`);
  }
}

function parseFlowKey(text, startIndex) {
  let i = skipFlowWhitespaceAndComments(text, startIndex);
  if (text[i] === '"' || text[i] === "'") {
    const parsed = parseQuotedString(text, i);
    return { key: parsed.value, nextIndex: parsed.nextIndex };
  }
  let raw = '';
  while (i < text.length) {
    const c = text[i];
    if (c === ':' && (i + 1 >= text.length || /\s|,|\]|\}|"|\'/.test(text[i + 1]))) break;
    if (c === '}' || c === ',') break;
    raw += c;
    i += 1;
  }
  return { key: raw.trim(), nextIndex: i };
}

function parseFlowObject(text, startIndex) {
  const obj = {};
  let i = startIndex + 1;
  while (true) {
    i = skipFlowWhitespaceAndComments(text, i);
    if (i >= text.length) throw new Error('Unterminated YAML flow object');
    if (text[i] === '}') return { value: obj, nextIndex: i + 1 };
    const { key, nextIndex } = parseFlowKey(text, i);
    i = skipFlowWhitespaceAndComments(text, nextIndex);
    if (text[i] !== ':') {
      throw new Error(`Expected ':' after key '${key}' in YAML flow object`);
    }
    i += 1;
    const val = parseFlowValue(text, i);
    obj[key] = val.value;
    i = skipFlowWhitespaceAndComments(text, val.nextIndex);
    if (text[i] === ',') {
      i += 1;
      continue;
    }
    if (text[i] === '}') return { value: obj, nextIndex: i + 1 };
    throw new Error(`Expected ',' or '}' in YAML flow object near: ${text.slice(i, i + 24)}`);
  }
}

function splitKeyValue(trimmed) {
  let quote = null;
  for (let i = 0; i < trimmed.length; i += 1) {
    const ch = trimmed[i];
    if (quote) {
      if (quote === '"' && ch === '\\') {
        i += 1;
        continue;
      }
      if (quote === "'" && ch === "'" && trimmed[i + 1] === "'") {
        i += 1;
        continue;
      }
      if (ch === quote) quote = null;
      continue;
    }
    if (ch === '"' || ch === "'") {
      quote = ch;
      continue;
    }
    if (ch === ':' && (i + 1 === trimmed.length || /\s/.test(trimmed[i + 1]))) {
      let key = trimmed.slice(0, i).trim();
      if ((key.startsWith('"') && key.endsWith('"')) || (key.startsWith("'") && key.endsWith("'"))) {
        key = parseQuotedString(key, 0).value;
      }
      const rest = trimmed.slice(i + 1).trim();
      return { key, rest };
    }
  }
  return null;
}

function parseYamlLines(yamlSource) {
  const rawLines = yamlSource.replace(/\r\n/g, '\n').split('\n');
  const lineOffsets = [];
  let offset = 0;
  for (const line of rawLines) {
    lineOffsets.push(offset);
    offset += line.length + 1;
  }
  const fullText = rawLines.join('\n');

  function lineIndent(line) {
    let count = 0;
    while (count < line.length && line[count] === ' ') count += 1;
    return count;
  }

  function isBlankOrComment(line) {
    const trimmed = line.trim();
    return trimmed === '' || trimmed.startsWith('#');
  }

  function advancePastOffset(targetOffset) {
    let idx = 0;
    while (idx < rawLines.length && lineOffsets[idx] + rawLines[idx].length < targetOffset) {
      idx += 1;
    }
    return idx + 1;
  }

  function parseInlineOrMultilineFlow(lineIdx, charOffsetInLine) {
    const absStart = lineOffsets[lineIdx] + charOffsetInLine;
    const { value, nextIndex } = parseFlowValue(fullText, absStart);
    const nextLineIdx = advancePastOffset(nextIndex - 1);
    return { value, nextLineIdx };
  }

  function parseBlockScalar(startLineIdx, parentIndent, styleChar, chomp) {
    const collected = [];
    let i = startLineIdx;
    let blockIndent = null;
    while (i < rawLines.length) {
      const line = rawLines[i];
      if (line.trim() === '') {
        collected.push('');
        i += 1;
        continue;
      }
      const ind = lineIndent(line);
      if (ind <= parentIndent) break;
      if (blockIndent === null) blockIndent = ind;
      collected.push(line.slice(Math.min(ind, blockIndent)));
      i += 1;
    }
    while (chomp === '-' && collected.length > 0 && collected[collected.length - 1] === '') {
      collected.pop();
    }
    const text = styleChar === '>' ? collected.join(' ').replace(/\s+/g, ' ').trim() : collected.join('\n');
    return { value: text, nextLineIdx: i };
  }

  function parseInlineValue(rest, lineIdx, parentIndent, valueCol) {
    if (rest.startsWith('[') || rest.startsWith('{')) {
      return parseInlineOrMultilineFlow(lineIdx, valueCol);
    }
    if (rest.startsWith('"') || rest.startsWith("'")) {
      const parsed = parseQuotedString(rest, 0);
      return { value: parsed.value, nextLineIdx: lineIdx + 1 };
    }
    const blockMatch = rest.match(/^([|>])([+-])?$/);
    if (blockMatch) {
      return parseBlockScalar(lineIdx + 1, parentIndent, blockMatch[1], blockMatch[2] ?? '');
    }
    let combined = rest;
    let i = lineIdx + 1;
    while (i < rawLines.length) {
      const nextRaw = rawLines[i];
      if (isBlankOrComment(nextRaw)) break;
      const ind = lineIndent(nextRaw);
      if (ind <= parentIndent) break;
      const nextTrim = stripInlineComment(nextRaw).trim();
      if (nextTrim.startsWith('- ') || nextTrim === '-' || splitKeyValue(nextTrim)) break;
      combined += ` ${nextTrim}`;
      i += 1;
    }
    return { value: coerceScalar(combined, false), nextLineIdx: i };
  }

  function parseNode(startIdx, minIndent) {
    let i = startIdx;
    while (i < rawLines.length && isBlankOrComment(rawLines[i])) i += 1;
    if (i >= rawLines.length) return { value: null, nextLineIdx: i };
    const ind = lineIndent(rawLines[i]);
    if (ind < minIndent) return { value: null, nextLineIdx: i };
    const trimmed = stripInlineComment(rawLines[i]).trim();
    if (trimmed.startsWith('[') || trimmed.startsWith('{')) {
      return parseInlineOrMultilineFlow(i, ind);
    }
    if (trimmed === '-' || trimmed.startsWith('- ')) {
      return parseSequence(i, ind);
    }
    return parseMapping(i, ind);
  }

  function parseSequence(startIdx, seqIndent) {
    const list = [];
    let i = startIdx;
    while (i < rawLines.length) {
      while (i < rawLines.length && isBlankOrComment(rawLines[i])) i += 1;
      if (i >= rawLines.length) break;
      const ind = lineIndent(rawLines[i]);
      if (ind < seqIndent) break;
      if (ind > seqIndent) {
        throw new Error(`Unexpected indentation in YAML sequence at line ${i + 1}`);
      }
      const cleaned = stripInlineComment(rawLines[i]);
      const trimmed = cleaned.trim();
      if (!(trimmed === '-' || trimmed.startsWith('- '))) break;

      const afterDash = trimmed.slice(1).trim();
      const dashCol = cleaned.indexOf('-');
      if (afterDash === '') {
        const nested = parseNode(i + 1, seqIndent + 1);
        list.push(nested.value);
        i = nested.nextLineIdx;
        continue;
      }
      if (afterDash.startsWith('[') || afterDash.startsWith('{')) {
        const valCol = cleaned.indexOf(afterDash[0], dashCol + 1);
        const parsed = parseInlineOrMultilineFlow(i, valCol);
        list.push(parsed.value);
        i = parsed.nextLineIdx;
        continue;
      }
      const kv = splitKeyValue(afterDash);
      if (kv) {
        const itemObj = {};
        const itemIndent = dashCol + 2;
        if (kv.rest === '') {
          const nested = parseNode(i + 1, itemIndent + 1);
          itemObj[kv.key] = nested.value;
          i = nested.nextLineIdx;
        } else {
          const colonIdx = cleaned.indexOf(':', dashCol + 1);
          const valCol = colonIdx + 1 + cleaned.slice(colonIdx + 1).search(/\S|$/);
          const parsed = parseInlineValue(kv.rest, i, itemIndent, valCol);
          itemObj[kv.key] = parsed.value;
          i = parsed.nextLineIdx;
        }
        const extra = parseMapping(i, itemIndent, itemObj);
        list.push(extra.value);
        i = extra.nextLineIdx;
        continue;
      }
      const valCol = cleaned.indexOf(afterDash[0], dashCol + 1);
      const parsed = parseInlineValue(afterDash, i, seqIndent, valCol);
      list.push(parsed.value);
      i = parsed.nextLineIdx;
    }
    return { value: list, nextLineIdx: i };
  }

  function parseMapping(startIdx, mapIndent, seedObj = null) {
    const obj = seedObj ?? {};
    let i = startIdx;
    while (i < rawLines.length) {
      while (i < rawLines.length && isBlankOrComment(rawLines[i])) i += 1;
      if (i >= rawLines.length) break;
      const ind = lineIndent(rawLines[i]);
      if (ind < mapIndent) break;
      if (ind > mapIndent) {
        throw new Error(`Unexpected indentation in YAML mapping at line ${i + 1}`);
      }
      const cleaned = stripInlineComment(rawLines[i]);
      const trimmed = cleaned.trim();
      if (trimmed === '-' || trimmed.startsWith('- ')) break;
      const kv = splitKeyValue(trimmed);
      if (!kv) {
        throw new Error(`Invalid YAML mapping line ${i + 1}: ${trimmed}`);
      }
      if (kv.rest === '') {
        let probe = i + 1;
        while (probe < rawLines.length && isBlankOrComment(rawLines[probe])) probe += 1;
        if (probe >= rawLines.length || lineIndent(rawLines[probe]) < mapIndent) {
          obj[kv.key] = null;
          i = probe;
          continue;
        }
        const probeInd = lineIndent(rawLines[probe]);
        const probeTrim = stripInlineComment(rawLines[probe]).trim();
        if (probeInd === mapIndent && (probeTrim === '-' || probeTrim.startsWith('- '))) {
          const seq = parseSequence(probe, probeInd);
          obj[kv.key] = seq.value;
          i = seq.nextLineIdx;
          continue;
        }
        if (probeInd <= mapIndent) {
          obj[kv.key] = null;
          i = probe;
          continue;
        }
        const nested = parseNode(probe, probeInd);
        obj[kv.key] = nested.value;
        i = nested.nextLineIdx;
        continue;
      }
      const colonIdx = cleaned.indexOf(':', ind);
      const valCol = colonIdx + 1 + cleaned.slice(colonIdx + 1).search(/\S|$/);
      const parsed = parseInlineValue(kv.rest, i, mapIndent, valCol);
      obj[kv.key] = parsed.value;
      i = parsed.nextLineIdx;
    }
    return { value: obj, nextLineIdx: i };
  }

  const root = parseNode(0, 0);
  return root.value && typeof root.value === 'object' ? root.value : {};
}

export function parseFrontmatter(markdown, fileLabel = '') {
  const normalized = String(markdown ?? '').replace(/^\uFEFF/, '');
  const openMatch = normalized.match(/^---\r?\n/);
  if (!openMatch) {
    return {
      data: {},
      body: normalized,
      bodyStartLine: 1,
      errors: [`${fileLabel || 'file'}: missing YAML frontmatter`],
    };
  }
  const rest = normalized.slice(openMatch[0].length);
  const closeMatch = rest.match(/\r?\n---(?:\r?\n|$)/);
  if (!closeMatch) {
    return {
      data: {},
      body: normalized,
      bodyStartLine: 1,
      errors: [`${fileLabel || 'file'}: unterminated YAML frontmatter`],
    };
  }
  const yamlSlice = rest.slice(0, closeMatch.index);
  const body = rest.slice(closeMatch.index + closeMatch[0].length);
  const headerPrefix = normalized.slice(0, openMatch[0].length + closeMatch.index + closeMatch[0].length);
  const bodyStartLine = headerPrefix.split(/\r?\n/).length;

  try {
    const data = parseYamlLines(yamlSlice);
    return { data, body, bodyStartLine, errors: [] };
  } catch (error) {
    return {
      data: {},
      body,
      bodyStartLine,
      errors: [`${fileLabel || 'file'}: ${error.message}`],
    };
  }
}

export function stripCodeSpans(markdown) {
  const lines = String(markdown ?? '').replace(/\r\n/g, '\n').split('\n');
  const out = [];
  let fenceChar = null;
  let fenceLen = 0;

  for (const line of lines) {
    const fence = line.match(/^\s{0,3}(`{3,}|~{3,})/);
    if (fence) {
      const marker = fence[1];
      if (!fenceChar) {
        fenceChar = marker[0];
        fenceLen = marker.length;
        out.push(' '.repeat(line.length));
        continue;
      }
      if (marker[0] === fenceChar && marker.length >= fenceLen) {
        fenceChar = null;
        fenceLen = 0;
        out.push(' '.repeat(line.length));
        continue;
      }
    }
    if (fenceChar) {
      out.push(' '.repeat(line.length));
      continue;
    }
    const stripped = line.replace(/`[^`\n]+`/g, (segment) => ' '.repeat(segment.length));
    out.push(stripped);
  }
  return out.join('\n');
}

export function slugifyHeading(rawHeading) {
  return String(rawHeading ?? '')
    .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
    .replace(/[`*_~]/g, '')
    .trim()
    .toLowerCase()
    .replace(/[^\p{L}\p{N}\s_-]/gu, '')
    .replace(/\s+/g, '-')
    .replace(/-+/g, '-');
}

export function extractBodyMetadata(body, bodyStartLine = 1) {
  const sanitized = stripCodeSpans(body);
  const rawLines = String(body ?? '').replace(/\r\n/g, '\n').split('\n');
  const sanitizedLines = sanitized.split('\n');

  const headings = [];
  const wikiRefs = [];
  const markdownLinks = [];

  const wikiPattern = /\[\[([a-z0-9][a-z0-9_-]*)(?:#([a-z0-9][a-z0-9_-]*))?(?:\|([^\]]+))?\]\]/g;
  const linkPattern = /\[([^\]]*)\]\(([^)\s]+)\)/g;

  for (let i = 0; i < sanitizedLines.length; i += 1) {
    const lineNum = bodyStartLine + i;
    const sLine = sanitizedLines[i];
    const rLine = rawLines[i] ?? '';

    const headingMatch = rLine.match(/^(#{1,6})\s+(.+?)\s*$/);
    if (headingMatch && sLine.trim().startsWith('#')) {
      const raw = headingMatch[2].trim();
      headings.push({
        level: headingMatch[1].length,
        raw,
        normalizedRaw: raw.toLowerCase(),
        slug: slugifyHeading(raw),
        line: lineNum,
      });
    }

    for (const match of sLine.matchAll(wikiPattern)) {
      wikiRefs.push({
        targetId: match[1],
        conditionId: match[2] ?? null,
        display: match[3] ?? null,
        line: lineNum,
      });
    }

    for (const match of sLine.matchAll(linkPattern)) {
      markdownLinks.push({
        text: match[1],
        href: match[2],
        line: lineNum,
      });
    }
  }

  return { headings, wikiRefs, markdownLinks };
}
