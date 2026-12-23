#!/usr/bin/env node
import { handleHookPayload } from '../lib/hook-runner.mjs';

let raw = '';
for await (const chunk of process.stdin) raw += chunk;

try {
  const payload = raw.trim() ? JSON.parse(raw) : {};
  const result = handleHookPayload(payload);
  if (result.stderr) process.stderr.write(result.stderr);
  if (result.stdout) process.stdout.write(`${result.stdout}\n`);
  if (typeof result.exitCode === 'number' && result.exitCode !== 0) {
    process.exitCode = result.exitCode;
  }
} catch {
  // Meaning hooks fail open so internal errors never brick unrelated work.
  process.stdout.write('{}\n');
}
