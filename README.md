# Conceptor

**Conceptor helps agents recover what you meant, trace why a decision still holds, and predict what a change would disturb. It runs in Claude Code, Codex and Antigravity.**

Code, unit tests, docs, and prose specs are all flat 2D shadows of what you meant. On Monday, an agent makes a bad architectural guess, writes the code, writes six unit tests locking the guess in place, and updates the docs. On Tuesday, a fresh session wakes up to three independent witnesses swearing that trees belong in the middle of the highway. Those witnesses all descend from one guess. What would let you challenge it?

Conceptor connects dated owner statements to accepted conditions, the reasons behind them and Lenses that locate code and tests. A change to a premise (`reopen_when`) can reopen a design choice. A boundary (`forbids`, `blind_to`, `stops_at`) explains where its effects must end. If a public page goes away, the private catalog can survive. Whether staff may see a hold reason is a separate decision.

Here is a hypothetical review with those concepts mapped.

```text
$ node plugins/conceptor/bin/conceptor.mjs strike --preview "Scrap the public website, keep the catalog internal"

  ORBITAL STRIKE PREVIEW  (0 files edited)
  ---------------------------------------------------------------------------
  [VAPORIZE]    src/web/publicCatalog.ts, scripts/buildPublicFeed.ts
                tests/publicCatalog.format.test.ts (+9 orphaned witness tests)
                Reason: sole justification [[public-request-page]] retired.

  [REOPENED]    [[librarian-export#hide-active-holds]]
                Reason: public audience removed. Ask owner: reveal held tracks
                and hold reasons to staff in internal JSONL export?

  [UNTOUCHED]   [[track-holds#playback-skip]] -> src/player/scheduler.ts
                Boundary stops at: internal playback queue (unaffected).
```

## Five things flat spec files cannot do

### 1. Day-one repo provenance scan (`xray`)

Point Conceptor at an existing brownfield repository alongside git history and optional local Claude Code or Codex session logs (`--with-chats` or `--chat-source <dir>`). Use its import and history clues to investigate three kinds of origin. Confirm authorship and intent from the cited decision before treating a classification as authoritative.

| Bloodline | What it covers |
| --- | --- |
| Sovereign | Anchored to a verbatim dated decision you actually made in chat or commit history. |
| Derived | Scaffolding justified by an active tech-stack premise (such as an outbox queue required only on stateless serverless functions) or utility code reachable from live entrypoints. |
| Barnacles | Subsystems kept alive solely because their own unit tests still import them after the feature they served died, plus retired residue and unanchored orphan modules. |

### 2. Counterfactual blast-radius plans (`strike --preview`)

Separate the change from what must survive. Try `strike --preview "Remove [[public-request-page]]. Keep [[track-holds]]."` using IDs from your project. Resolve warnings about ambiguous or contradictory language before acting.

1. Review possible retirements under `VAPORIZE`. Shared files, checks with other owners and uncertain matches need inspection. Trace dynamic imports and consumers outside the graph by hand.
2. Check each surviving condition against its proposed destination. Reopen coupled decisions and inspect premise changes, including those without a word match. Preview edits nothing and grants no deletion authority.

### 3. Zero-token negative boundaries and anti-slop shields (`check`)

Unit tests check inputs against outputs. They fail to stop an agent from wiring `challenge-outcomes` into `ability-estimator` six months later, or stop LLM training-weight gravity from dragging an ungraded musical playground back into a generic SaaS app full of "drills" and "scores".

An accepted `forbids` or `blind_to` edge can expose a forbidden path through intermediate modules in the static import graph. Dynamic loading and runtime data flow need separate evidence. `terms.ban` warns or blocks within its configured scope. Candidates remain discoverable while accepted rules govern enforcement.

The North-Star Horizon lock (`horizon`) keeps unbuilt future obligations (XYZ) visible as active constraints so today's partial slice (ABC) never paints the architecture into a corner or shrinks your ambition into a toy mock.

### 4. Meaning Diff and parallel branches (`diff`)

Two parallel background agents in separate git worktrees can each ship clean commits with 100% green CI and zero textual merge conflicts -- while breaking a product invariant between them. `diff` intersects the relational deltas and merged import graphs across branches (`diff main..feat-a main..feat-b`) to flag zero-conflict semantic collisions before merge, and distills sprawling refactors into human-scale review:

```text
$ node plugins/conceptor/bin/conceptor.mjs diff main..HEAD

  74 files changed (+1,940 / -3,112 LOC)
  Meaning Diff: 0 added, 1 evolved, 0 retired, 0 breaks (21 accepted conditions)
  ~ EVOLVED  [[librarian-export]]: changed condition librarian-export#audience
```

Look at the verdict. A changed owner statement or exception merits review even when every typed edge stayed put. A demotion can remove a live obligation. Compare two committed ranges from the same base to catch an accepted boundary on one branch and a new indirect import on the other. The projection checks both contributions together. For overlapping edits or an inconclusive projection, inspect the actual combined commit. Invalid revisions fail visibly.

A `review` verdict asks for judgment and exits 0. Breaks or unresolved parallel checks exit 1. Input errors exit 2. Snapshot comparison reads regular Git files up to 16 MiB each and 256 MiB total per snapshot.

### 5. Context slicing and Orbital Studio (`slice` / `studio`)

Use `slice --git-diff` to find Lenses from worktree changes, or `--files src/export.mjs` for a known path. If the scan fails, supply paths explicitly. Nearby records get more space. A slice can show two source excerpts, favoring query overlap and recent dated filenames. It marks clipping and omissions. A filename date helps retrieval and confers no authority. Read the original passage and speaker before deciding. Review omitted IDs and distant `reopen_when` premises when a change crosses boundaries.

Run `studio` to open the local `127.0.0.1` interactive constellation (or `--export-html` for a standalone offline snapshot): click any concept to inspect verbatim sources and code anchors, fire hypothetical strike previews visually, and scrub git history across commits.

## Architecture: the generator above the shadows

```mermaid
flowchart TD
  Sources["Verbatim Owner Words (.conceptor/sources)"] --> Graph["3D Concept Manifold (Relations, Invariants, reopen_when, bans)"]
  Graph --> Strike["Counterfactual Strike & Frustum Slice Engine (~2.5k tokens)"]
  Graph --> Firewalls["Zero-Token Import & Test-Provenance Firewalls"]
  Strike --> Agents["Claude Code / Codex / Antigravity"]
  Agents --> Code["Code (ABC Realization)"]
  Agents --> Tests["Promise-Bound Test Witnesses"]
  Agents --> Docs["Docs & Interfaces"]
  Code --> Diff["Multi-View Consistency & 3-Line Meaning Diff"]
  Tests --> Diff
  Firewalls --> Diff
  Diff --> Human["6-Second Human Verdict"]
```

## Quickstart (60 seconds, zero lock-in)

Requires Node.js 22+. Zero external runtime dependencies, zero cloud daemon, zero vector DB.

### 1. Install for your coding agents

Clone this repository into a permanent folder, then install for your host:

```powershell
# Claude Code
claude plugin marketplace add .
claude plugin install conceptor@conceptor

# Codex
codex plugin marketplace add .
codex plugin add conceptor@conceptor

# Antigravity
agy plugin install ./plugins/conceptor
```

To enable Conceptor's lightweight orientation and integrity hooks in Codex, ensure `[features].hooks = true` is enabled and approve the plugin hooks when prompted (or via `/hooks`). Skills also invoke `conceptor.mjs` directly if hooks are disabled.

### 2. Scan or migrate an existing repository

To assimilate a brownfield repo or existing SDD setup (OpenSpec, Spec Kit, Google EGM, GSD, Superpowers, Gemini Conductor, ADRs, `CLAUDE.md`, plus opt-in local chat logs) with 1-command Git rollback, run `/conceptor:migrate-to-conceptor` in Claude Code or `$conceptor:migrate-to-conceptor` in Codex / Antigravity, or run `node plugins/conceptor/bin/conceptor.mjs xray --root .` from the CLI.

To start on a brand-new idea, talk through your design normally and run `$conceptor:reconcile-and-learn`. You never write YAML by hand. To eject anytime, run `$conceptor:migrate-from-conceptor`, which exports cleanly to plain Markdown or any SDD format via `.conceptor-temp` deactivation and 1-command undo.

## CLI commands

Run directly with Node.js 22+ (zero dependencies):

```powershell
node plugins/conceptor/bin/conceptor.mjs xray --root .
node plugins/conceptor/bin/conceptor.mjs strike --preview "Replace batch export with live public search" --root .
node plugins/conceptor/bin/conceptor.mjs slice --root . --git-diff --prompt "your task"     # alias: frustum
node plugins/conceptor/bin/conceptor.mjs check --graph --run-lenses --root .
node plugins/conceptor/bin/conceptor.mjs diff main..HEAD --root .
node plugins/conceptor/bin/conceptor.mjs diff main..feat-a main..feat-b --root .
node plugins/conceptor/bin/conceptor.mjs horizon --root .
node plugins/conceptor/bin/conceptor.mjs studio --root . --port 4242
```

Run Conceptor's deterministic v2.0 test suite with:

```powershell
node --test tests/*.test.mjs
```

## Skills

| Skill | What it does |
| --- | --- |
| `$conceptor:recover-meaning` | Project the active slice, run strike previews, trace indirect consequences, and verify verbatim sources. |
| `$conceptor:judge-change` | Classify each effect as `rewording`, `realization`, `evolution`, or `break`. Check affected comments even outside the diff and use a concrete case to clarify ambiguous requests. Report each evolution or break in a 1-line-per-relation Meaning Diff. |
| `$conceptor:plan-change` | Plan clean-first from `.conceptor/` meaning and the XYZ horizon before touching code. |
| `$conceptor:apply-change` | Implement across consumers, enforcing the 2-strike circuit breaker and post-diff judgment. |
| `$conceptor:reconcile-and-learn` | Capture verbatim sources, `[[concept-id]]` links, `reopen_when` tripwires, Lenses, Patterns, and teaching counterexamples. |
| `$conceptor:migrate-to-conceptor` | Assimilate a brownfield repo, opt-in chat history, or SDD setup into `.conceptor/` with 1-command undo. |
| `$conceptor:migrate-from-conceptor` | Export out of `.conceptor/` to plain Markdown or any SDD tool with 1-command undo. |

In Claude Code, invoke skills as `/conceptor:name`.

## How `.conceptor/` stays clean forever

Task queues, sprint checklists, and agent work logs belong in GitHub Issues, Linear, Jira, or Git -- never inside `.conceptor/`. The store holds only durable product truth:

```yaml
---
id: contextual-learning
kind: concept
title: Musical ability is inferred from play context, blind to game round scores
status: accepted
terms:
  ban:
    - term: drill
      reason: Pulls design toward graded pass/fail exercises instead of open play.
      scope: ["src/**", "docs/**"]
      severity: block
conditions:
  - id: challenge-blind
    text: Ability estimation never reads challenge win/loss outcomes or private rewards.
    evidence: static
reopen_when:
  - id: cloud-inference-budget
    text: Real-time continuation exceeds local GPU latency or requires paid per-turn API calls.
relations:
  - { type: requires, target: provenance-separation, status: accepted }
  - { type: forbids, target: challenge-scoring, status: accepted, stops_at: "Private round UI badges." }
---
Why this boundary exists, edge-case teaching counterexamples, and direct links
to [[provenance-separation]] and verbatim quotes in `.conceptor/sources/`.
```

Four anti-fossilization laws govern every agent turn:

1. **Copies of one guess carry zero authority.** Code, tests, and docs repeating an unanchored guess lose to `.conceptor/sources/`.
2. **Tests protect promises, not old code shapes.** Every test answers to a `concept#condition`. When its sole concept retires, the test dies with the code.
3. **Two-strike circuit breaker.** Two failed repair attempts on the same boundary halt patching and trigger clean-first reconstruction from the concept graph.
4. **Candidate ideas are never requirements.** Brainstorms and unverified imports stay `status: candidate` until you accept them.

See [the meaning store reference](plugins/conceptor/references/meaning.md) for the complete schema and CLI reference. `examples/clip/` shows a multi-language meaning store with executable Lens checks.

## Empirical receipts (runnable without an API key)

In the [beets radio station build and two-futures pivot](experiments/sdd-stress2/two-futures.md) (51,439 lines of Python across 15 sessions), Conceptor passed 67/67 checks, recovered 13/13 owner reasons in fresh sessions, stored 12,073 words on disk vs. Spec Kit's 40,722 (while projecting <= 3,000 tokens per turn), and cost $23.54 vs. Spec Kit's $44.54 (an agent-maintained `DECISIONS.md` also tied at 67/67 after a scoring correction). When fresh Codex sessions inherited Claude's store and were asked to *"replace the export with live search"* or *"scrap the website"* (neither prompt mentioning holds), Codex deleted the dead export while transplanting hold-privacy onto search in future A, and asked unprompted whether staff should get held tracks back in the internal export in future B.

In the [12-session unmarked reversal replay](experiments/sdd-stress/README.md), Conceptor caught a contradiction 12 sessions after a rule was set 5/5 times in replay, where OpenSpec (holding the rule inside its merged spec), Superpowers, and plain Claude overwrote it 0/5 times.

[Run the deterministic grader on all seven finished builds](experiments/sdd-stress2/replay/README.md) · [Inspect all 105 session transcripts, failed predictions, and scoring corrections](experiments/sdd-stress2/comparison.md) · [Replay a past failure on your own repo](TRY_IT.md)
