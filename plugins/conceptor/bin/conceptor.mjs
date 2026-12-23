#!/usr/bin/env node
import { resolve } from 'node:path';
import { checkStore } from '../lib/check.mjs';
import { extractChatHistory } from '../lib/extract-chat.mjs';
import { computeFrustum } from '../lib/frustum.mjs';
import { loadConceptorGraph } from '../lib/graph.mjs';
import { computeHorizon, formatHorizonMarkdown } from '../lib/horizon.mjs';

function parseArgs(argv) {
  const command = argv[0];
  const flags = { _: [], files: [], terms: [] };
  for (let i = 1; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--json') flags.json = true;
    else if (arg === '--graph') flags.graph = true;
    else if (arg === '--run-lenses') flags.runLenses = true;
    else if (arg === '--strict-selectors') flags.strictSelectors = true;
    else if (arg === '--git-diff') flags.gitDiff = true;
    else if (arg === '--root') flags.root = argv[++i];
    else if (arg === '--conceptor-dir') flags.conceptorDir = argv[++i];
    else if (arg === '--prompt') flags.prompt = argv[++i];
    else if (arg === '--budget') flags.budget = Number(argv[++i]);
    else if (arg === '--timeout') flags.timeout = Number(argv[++i]);
    else if (arg === '--source') flags.source = argv[++i];
    else if (arg === '--cwd') flags.cwd = argv[++i];
    else if (arg === '--limit') flags.limit = Number(argv[++i]);
    else if (arg === '--max-chars') flags.maxChars = Number(argv[++i]);
    else if (arg === '--file') flags.files.push(argv[++i]);
    else if (arg === '--files') {
      const raw = argv[++i] ?? '';
      flags.files.push(...raw.split(',').map((s) => s.trim()).filter(Boolean));
    } else if (arg === '--terms') {
      const raw = argv[++i] ?? '';
      flags.terms.push(...raw.split(',').map((s) => s.trim()).filter(Boolean));
    } else if (!arg.startsWith('-')) {
      flags._.push(arg);
    } else {
      throw new Error(`Unknown option: ${arg}`);
    }
  }
  return { command, flags };
}

function usage() {
  return [
    'Usage: node conceptor.mjs <frustum|check|horizon|extract-chat> [options]',
    '  frustum      [--root DIR] [--conceptor-dir DIR] [--files a,b] [--git-diff] [--prompt TEXT] [--terms a,b] [--budget TOKENS] [--json]',
    '  check        [--root DIR] [--conceptor-dir DIR] [--graph] [--run-lenses] [--strict-selectors] [--files a,b] [--timeout MS] [--json]',
    '  horizon      [--root DIR] [--conceptor-dir DIR] [--json]',
    '  extract-chat --source PATH [--cwd DIR] [--limit N] [--max-chars N] [--json]',
  ].join('\n');
}

async function main() {
  const argv = process.argv.slice(2);
  if (argv.length === 0 || argv.includes('--help') || argv.includes('-h')) {
    process.stdout.write(`${usage()}\n`);
    return 0;
  }

  const { command, flags } = parseArgs(argv);
  const rootDir = resolve(flags.root ?? process.cwd());
  const conceptorDir = flags.conceptorDir ?? '.conceptor';

  if (command === 'extract-chat') {
    const result = await extractChatHistory({
      source: flags.source,
      cwd: flags.cwd,
      limit: flags.limit,
      maxChars: flags.maxChars,
    });
    if (flags.json) {
      process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
    } else {
      process.stdout.write(`Scanned ${result.scannedFiles} files; returned ${result.returnedMessages} messages (${result.totalChars} chars).\n\n`);
      for (const m of result.messages) {
        process.stdout.write(`[${m.session} | ${m.role}${m.timestamp ? ` | ${m.timestamp}` : ''}]\n${m.text}\n\n`);
      }
    }
    return 0;
  }

  const graph = loadConceptorGraph(rootDir, conceptorDir);

  if (command === 'frustum') {
    const result = computeFrustum(graph, {
      files: flags.files,
      gitDiff: flags.gitDiff,
      prompt: flags.prompt ?? '',
      terms: flags.terms,
      budgetTokens: flags.budget,
    });
    if (flags.json) {
      process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
    } else {
      process.stdout.write(`${result.text}\n`);
    }
    return 0;
  }

  if (command === 'check') {
    const result = checkStore(graph, {
      strictSelectors: flags.strictSelectors,
      targetFiles: flags.files,
      runLenses: flags.runLenses,
      timeoutMs: flags.timeout,
    });
    if (flags.json) {
      process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
    } else {
      process.stdout.write(
        `Conceptor check (${result.recordCount} records, ${result.sourceCount} sources): ${result.ok ? 'OK' : 'FAILED'}\n`,
      );
      for (const err of result.errors) process.stdout.write(`  ERROR: ${err}\n`);
      for (const warn of result.warnings) process.stdout.write(`  WARN: ${warn}\n`);
      for (const note of result.notices) process.stdout.write(`  NOTICE: ${note}\n`);
      for (const chk of result.checkResults) {
        process.stdout.write(`  CHECK [${chk.ok ? 'PASS' : 'FAIL'}] ${chk.lensId}/${chk.id}\n`);
      }
    }
    return result.ok ? 0 : 1;
  }

  if (command === 'horizon') {
    const horizon = computeHorizon(graph);
    if (flags.json) {
      process.stdout.write(`${JSON.stringify(horizon, null, 2)}\n`);
    } else {
      process.stdout.write(`${formatHorizonMarkdown(horizon)}\n`);
    }
    return 0;
  }

  process.stderr.write(`Unknown command: ${command}\n${usage()}\n`);
  return 2;
}

main()
  .then((code) => {
    process.exitCode = code;
  })
  .catch((error) => {
    process.stderr.write(`Conceptor CLI error: ${error.message}\n`);
    process.exitCode = 2;
  });
