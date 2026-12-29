# The meaning store

Conceptor gives a fresh agent an independent basis to reconstruct what the software ought to be (**XYZ**), even when the current implementation (**ABC**) is behind or has drifted into a mistake. A Conceptor project keeps that record in `.conceptor/` at its repository root. A nested repository or Git worktree has its own root.

## Anti-fossilization spine

- **Copies of one guess carry zero authority.** An agent's guess can spread into code, tests, docs, and even an unanchored concept claim. Trace disputed constraints back to the owner's words in `.conceptor/sources/`.
- **Tests protect promises, not old code shapes.** Before rewriting or keeping a failing test, name the `concept#condition` promise it witnesses. When a retired concept was a test's sole justification, delete the subsystem, flags, docs, and tests together.
- **Two-strike repair circuit breaker.** After two failed repair cycles on the same observable failure (or failures shifting horizontally across tests), stop patching and run `recover-meaning` from scratch to check whether the design premise itself is wrong.
- **Preserve user WIP and data.** Before deleting obsolete code or schemas, inspect `git status` for unrelated dirty edits and check persisted user-data compatibility.

## What is stored

```text
.conceptor/
  meaning/   accepted meaning: Concepts, Lenses, Patterns (Markdown + YAML frontmatter)
  sources/   the user's own words, verbatim and dated, with accepted clarifications
```

**The user decides what is accepted.** Keep their statements verbatim, dated, with an optional opaque `origin:` pointer (for example `chat 2026-12-22`, `Linear ENG-142`, `GitHub #42`, or `Jira PROJ-9`). Distinguish exploration, rejection, and acceptance in context. Never paraphrase a source in place.

### Concept (`kind: concept`)

One named idea the product depends on. Its identity is its relations and invariants, not its phrasing.

```yaml
---
id: contextual-learning
kind: concept
title: Ability is learned from context, blind to challenge results
status: accepted          # accepted | candidate | retired
terms:
  aliases: [contextual-assessment]
  ban:
    - term: drill
      reason: Invites graded pass/fail exercises instead of self-led practice.
      scope: ["src/**", "docs/**"]
      severity: warn      # warn (default) | block
conditions:               # checkable promises; the body prose stays authoritative too
  - id: challenge-blind
    text: Assessment never reads challenge outcomes.
    evidence: runtime     # runtime | static
reopen_when:              # stack, cost, latency, or scaling premises that reopen this choice
  - id: cross-owner-atomicity
    text: A new mechanic requires atomic cross-player transfers or more than 10 writes per turn.
relations:
  - { type: requires, target: shared-musical-path, status: accepted }   # accepted | observed
  - { type: informs, target: mind-and-body, status: accepted, stops_at: "Private rewards unless cues change." }
  - { type: forbids, target: challenge-scoring, status: accepted }      # forbids | blind_to: enforced across imports at 0 tokens
---
Why it matters, the reasons, exceptions, examples, and links to [[shared-musical-path]]
and the deciding passages in `.conceptor/sources/`.
```

### Canonical references (`[[concept-id]]`)

Use `[[concept-id]]`, `[[concept-id#condition-id]]`, or `[[concept-id|display]]` in `.conceptor/meaning/` prose to keep terminology locked across the repository without synonym drift. Fenced and inline code spans are ignored by link checks.

### 5-rule falsifiable condition guide

Apply these rules when writing `conditions[].text` and `reopen_when[].text`:

0. **No invented precision.** State only obligations supported by user decisions. Never invent arbitrary thresholds, timeouts, or ancillary test rules merely to sound testable.
1. **One cohesive promise per condition.** Multi-sentence conditions are permitted when pairing a promise with its constitutive exception, reason, or isolation boundary.
2. **Explicit actor and observable boundary.** Name who or what guarantees the behavior and where it is observed. Avoid actorless passive prose.
3. **Trigger or scope before consequence.** State when or where a rule applies before what must happen.
4. **Avoid untestable filler.** Replace vague qualifiers (`properly`, `appropriately`, `seamless`, `robust`, `flexible`, `as needed`, `etc.`) with concrete boundaries.

### What can change independently

When a distinction will matter again, put the reason beside the owning condition or relation (`stops_at:`) and name the other concept via `[[concept-id]]`. Explain what can vary, what must stay fixed, and what crosses the boundary. Label contingent implementation facts **observed** even inside an accepted record.

### Teaching examples and fresh-reader checks

While context is clear, find **or invent** a short example that prevents a consequential mistake in a later session. Put the setup, deciding detail, and consequence beside the concept, and label agent illustrations clearly so they never masquerade as user decisions.

When a consequential new distinction is easy to misapply and delegation is available, give one fresh reader the record and a realistic tempting request without the conversation or your verdict. Fix any missing explanation at its owner, then stop.

### Lens (`kind: lens`)

A Lens maps one perspective of a concept to its code locations and executable checks. Use `conditions` (`concept-id#condition-id`), `selectors` (`id`, `patterns`, `role`), and optional `checks` (`id`, `command`, `args`, `conditions`, `evidence`). Point a stack Lens at manifests (`package.json`, `Cargo.toml`, `pyproject.toml`) to surface architectural ownership rules whenever dependencies change.

Selectors locate participants for navigation; matching files do not by themselves prove that full **XYZ** behavior is built or verified.

### Pattern (`kind: pattern`)

A reusable semantic or architectural idiom that mechanical linters cannot easily express (keep syntax formatting at zero tokens in native linters wired via Lens `checks`). Preserve `concepts`, `examples`, `counterexamples`, `alternatives`, and `lens` / `lenses` (plus optional `paths` globs for cross-cutting idioms). Patterns stay `candidate` until accepted.

## Statuses carry authority

- `accepted`: the user's decision. Agents follow it and evolve it only through an explicit meaning decision.
- `candidate`: a proposal, unverified migration import, or agent recommendation. Never treat it as a requirement.
- `retired`: kept for history; it no longer governs. Prefer Git history over archive files.

## What does not belong here

Task status, sprint checklists, plans, progress counters, evidence logs, and work journals. Those belong to the user's tracker (GitHub Issues, Linear, GitLab, Jira, or plain chat + Git). Never add `coverage: behind | planned` or delivery progress flags inside `.conceptor/meaning/`.

## Deterministic CLI (`bin/conceptor.mjs`)

Run from the installed plugin root (`node "<skill-dir>/../../bin/conceptor.mjs"`):

- `slice --git-diff` uses changed and untracked paths. Supply `--files a,b` when the Git scan is unavailable. Read omitted near-field IDs and check original passages, their authors and exceptions. Recency and retrieval scores never settle a disagreement.
- `xray [--with-chats] [--chat-source PATH] [--json]`: Forensic bloodline provenance scan across the import graph separating Sovereign (decision-anchored), Derived & Reachable Support (stack-backed or imported by live entrypoints), and Barnacles (test-only dead islands, retired residue, unanchored orphans). External chat directories are scanned only when explicitly passed via `--chat-source` or `--with-chats`.
- `strike --preview "Remove [[old]]. Keep [[other]]."` suggests retirements, destinations, surviving obligations and premises to reconsider. Resolve intent warnings first. Trace shared and unconfirmed ownership under `[INSPECT]`. A preview cannot authorize deletion.
- `diff base..head` compares committed snapshots. Read `review` even after a zero exit. An attribution or exception can move without a typed edge changing. Use `diff base..a base..b` to check how branches interact. Resolve inconclusive projections against the actual combined tree. Only accepted concepts and accepted negative edges govern firewalls. `proposed`, `candidate`, `observed` and `retired` relations confer no enforcement authority.
- `check [--graph] [--run-lenses] [--strict-selectors] [--files a,b] [--json]`: Validates YAML, `[[concept-id]]` links, source citations, `ban:` terms, `forbids`/`blind_to` zero-token import firewalls, advisory precision warnings, and optionally runs Lens `checks:` (CLI-only, never run inside hooks).
- `horizon [--json]`: Truthful 4-bucket XYZ-vs-ABC map (Anchored + Checked, Anchored Navigation Only, Unanchored North-Star XYZ, and Watchlist of candidates / observed relations / `reopen_when` premises).
- `studio [--port 4242] [--export-html PATH] [--json]`: Launches the local `127.0.0.1` Orbital Studio HUD (or writes a self-contained static HTML snapshot via `--export-html`) with interactive constellation, live strike preview bar, bloodline inspector, and git timeline scrubber.
- `extract-chat --source <path> [--cwd <repo>] [--limit 40] [--max-chars 24000] [--json]`: Opt-in streaming transcript reader for Claude Code, Codex, and Antigravity JSONL logs (used only with explicit user permission during migration).
