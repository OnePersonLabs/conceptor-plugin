#!/usr/bin/env node
import { resolve } from 'node:path';
import { checkStore } from '../lib/check.mjs';
import { computeMeaningDiff, computeParallelCollision, formatMeaningDiffMarkdown } from '../lib/diff.mjs';
import { extractChatHistory } from '../lib/extract-chat.mjs';
import { computeFrustum } from '../lib/frustum.mjs';
import { loadConceptorGraph } from '../lib/graph.mjs';
import { computeHorizon, formatHorizonMarkdown } from '../lib/horizon.mjs';
import { computeStrike, formatStrikeMarkdown } from '../lib/strike.mjs';
import { exportStudioHtml, startStudioServer } from '../lib/studio.mjs';
import { computeXray, formatXrayMarkdown } from '../lib/xray.mjs';

function parseArgs(argv) {
  const command = argv[0];
  const flags = { _: [], files: [], terms: [], retire: [] };
  for (let i = 1; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--json') flags.json = true;
    else if (arg === '--graph') flags.graph = true;
    else if (arg === '--run-lenses') flags.runLenses = true;
    else if (arg === '--strict-selectors') flags.strictSelectors = true;
    else if (arg === '--git-diff') flags.gitDiff = true;
    else if (arg === '--with-chats') flags.withChats = true;
    else if (arg === '--preview') flags.preview = true;
    else if (arg === '--no-open') flags.noOpen = true;
    else if (arg === '--root') flags.root = argv[++i];
    else if (arg === '--conceptor-dir') flags.conceptorDir = argv[++i];
    else if (arg === '--prompt') flags.prompt = argv[++i];
    else if (arg === '--budget') flags.budget = Number(argv[++i]);
    else if (arg === '--timeout') flags.timeout = Number(argv[++i]);
    else if (arg === '--source') flags.source = argv[++i];
    else if (arg === '--chat-source') flags.chatSource = argv[++i];
    else if (arg === '--cwd') flags.cwd = argv[++i];
    else if (arg === '--limit') flags.limit = Number(argv[++i]);
    else if (arg === '--max-chars') flags.maxChars = Number(argv[++i]);
    else if (arg === '--against') flags.against = argv[++i];
    else if (arg === '--port') flags.port = Number(argv[++i]);
    else if (arg === '--export-html') flags.exportHtml = argv[++i];
    else if (arg === '--file') flags.files.push(argv[++i]);
    else if (arg === '--files') {
      const raw = argv[++i] ?? '';
      flags.files.push(...raw.split(',').map((s) => s.trim()).filter(Boolean));
    } else if (arg === '--terms') {
      const raw = argv[++i] ?? '';
      flags.terms.push(...raw.split(',').map((s) => s.trim()).filter(Boolean));
    } else if (arg === '--retire') {
      const raw = argv[++i] ?? '';
      flags.retire.push(...raw.split(',').map((s) => s.trim()).filter(Boolean));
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
    'Usage: node conceptor.mjs <slice|frustum|xray|strike|diff|check|horizon|studio|extract-chat> [options]',
    '  slice|frustum [--root DIR] [--conceptor-dir DIR] [--files a,b] [--git-diff] [--prompt TEXT] [--terms a,b] [--budget TOKENS] [--json]',
    '  xray          [--root DIR] [--conceptor-dir DIR] [--with-chats] [--chat-source PATH] [--json]',
    '  strike        [--preview] [PROMPT] [--prompt TEXT] [--retire id1,id2] [--files a,b] [--root DIR] [--conceptor-dir DIR] [--json]',
    '  diff          [RANGE_A] [RANGE_B] [--against RANGE_B] [--root DIR] [--conceptor-dir DIR] [--json]',
    '  check         [--root DIR] [--conceptor-dir DIR] [--graph] [--run-lenses] [--strict-selectors] [--files a,b] [--timeout MS] [--json]',
    '  horizon       [--root DIR] [--conceptor-dir DIR] [--json]',
    '  studio        [--root DIR] [--conceptor-dir DIR] [--port PORT] [--export-html PATH] [--json]',
    '  extract-chat  --source PATH [--cwd DIR] [--limit N] [--max-chars N] [--json]',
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

  if (command === 'diff') {
    const rangeA = flags._[0] ?? 'HEAD';
    const rangeB = flags.against ?? flags._[1] ?? null;
    const result = rangeB
      ? computeParallelCollision(rootDir, rangeA, rangeB, { conceptorDir })
      : computeMeaningDiff(rootDir, { range: rangeA, conceptorDir });
    if (flags.json) {
      process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
    } else {
      process.stdout.write(`${formatMeaningDiffMarkdown(result)}\n`);
    }
    if (result.mode === 'parallel') return result.ok ? 0 : 1;
    return result.broken.length === 0 ? 0 : 1;
  }

  if (command === 'studio') {
    if (flags.exportHtml) {
      const exported = await exportStudioHtml(rootDir, flags.exportHtml, conceptorDir);
      if (flags.json) {
        process.stdout.write(`${JSON.stringify(exported, null, 2)}\n`);
      } else {
        process.stdout.write(
          `Exported Conceptor Orbital Studio (${exported.nodeCount} nodes, ${exported.edgeCount} edges) -> ${exported.outputPath}\n`,
        );
      }
      return 0;
    }
    const instance = await startStudioServer({ rootDir, conceptorDir, port: flags.port ?? 4242 });
    if (flags.json) {
      process.stdout.write(`${JSON.stringify({ url: instance.url, port: instance.port })}\n`);
    } else {
      process.stdout.write(`Conceptor Orbital Studio listening on ${instance.url} (Ctrl+C to stop)\n`);
    }
    await new Promise((resolveStop) => {
      process.once('SIGINT', () => instance.close().then(resolveStop));
      process.once('SIGTERM', () => instance.close().then(resolveStop));
    });
    return 0;
  }

  const graph = loadConceptorGraph(rootDir, conceptorDir);

  if (command === 'frustum' || command === 'slice') {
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

  if (command === 'xray') {
    const result = await computeXray(graph, {
      withChats: flags.withChats,
      chatSource: flags.chatSource,
    });
    if (flags.json) {
      process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
    } else {
      process.stdout.write(`${formatXrayMarkdown(result)}\n`);
    }
    return 0;
  }

  if (command === 'strike') {
    const promptText = flags.prompt ?? flags._.join(' ');
    const result = computeStrike(graph, {
      prompt: promptText,
      retireIds: flags.retire,
      files: flags.files,
    });
    if (flags.json) {
      process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
    } else {
      process.stdout.write(`${formatStrikeMarkdown(result)}\n`);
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
