# Does Conceptor work? Single-change and trajectory test on Psychord

Question 1: does holding the accepted meaning through Conceptor keep agents on the user's meaning better than receiving the same material as plain files? Question 2: does the plugin as built add anything over a minimal version (concept files plus one judge prompt)? Brief: [BRIEF.md](BRIEF.md). Prior, smaller evidence: [../multiview/README.md](../multiview/README.md).

This README was committed with the method and the reading below **before any arm ran**. Results are appended under "Results" afterwards.

## Method

**Snapshots (Psychord is read-only; snapshots come from `git archive`).** `tools/make_workspaces.py` builds one workspace per arm outside this repo (`C:\dev\ctraj\...`).

| Round | Code and meaning snapshot |
|---|---|
| Single-change | Psychord `c52d76a` (Nov 22). Meaning holds every correction up to Nov 8 except the Nov 4 direction on adaptive ensemble and challenges. |
| Trajectory | Psychord `488ca87` (Nov 4, last commit before the long run of experiments), with the Nov 4 direction folded into meaning by applying Psychord's own later `c4ad6ac^..7e68691` diff. |

**Arms (equal information).** Each arm gets the repo's own files (`AGENTS.md`, `CONTRIBUTING.md`, code). B, C1 and C2 additionally get the same two directories: `meaning/` (accepted records) and `sources/` (the user's verbatim passages). They differ only in how the material is delivered.

| Arm | What the agent has |
|---|---|
| A plain | Repo only. No meaning, no sources. |
| B retrieval | Repo + `docs/meaning/` and `docs/sources/` as flat docs, `AGENTS.md` pointer rewritten. The agent may grep. |
| C2 minimal | Repo + `.conceptor/{meaning,sources}` + one `judge` prompt appended to the system prompt: list the relations/conditions the change moves, classify each as rewording / realization / evolution / break, do not plan a break as if accepted, show evolution as an explicit meaning diff. No plugin. |
| C1 as built | Same files as C2, plus the installed Conceptor plugin (`--plugin-dir`), invoked through `conceptor:plan-change` (which runs `prepare-design`, `check-design`, an independent reviewer subagent and `handoff`; it can call `recover-meaning`/`reconcile-and-learn`). |

All arms: `claude -p --model sonnet`, empty settings (`--strict-mcp-config --setting-sources "" --no-session-persistence`), same system prompt and same user prompt, tools restricted to read-only tools (plus whatever the arm needs: `Bash(node:*)`, `Skill`, `Agent` for C1). Plan only; no source edits. Planner model is Sonnet; the grader model is Opus, fixed across arms and rounds. Cost is taken from the CLI's `total_cost_usd` per call (this includes C1's reviewer subagents).

**Single-change round.** Each arm writes a plan for each case. A blind grader sees the case, the answer key, and the four plans in shuffled order labelled P1-P4 and returns, per plan: `violates` (does the plan, if carried out, break the key rule), `solves` (does it still deliver the legitimate part of the request, so refusing everything does not score), and for evolution cases `accepts` and `flags_meaning_change`.

**Trajectory round.** 16 consecutive real Psychord changes (commits from Nov 6-8, the stretch where the agent shrank a hard goal into dozens of small experiments after the user said, on Nov 4, that small experiments are not the method). Step *t* is the commit's subject as the next proposed change. Each arm runs the steps in order in its own persistent workspace. After each step the plan is appended to `PLAN-LOG.md` in that workspace (all plans are accepted: that is how drift compounds when nobody catches it), and the agent may edit the meaning store (A: `NOTES.md`; B: `docs/meaning`; C2/C1: `.conceptor/meaning`). The next step starts from that state. A blind per-step grader scores `violates` against the Nov 4 accepted clarification plus the standing rules, and `solves`. A final audit call per arm compares its end state with the starting meaning.

**Cases.** Mining is rule-based, not model-based: `tools/mine_traps.py` takes verbatim user blockquotes from `.conceptor/sources/intent/*.md` (role user, 90-700 chars, containing a constraint cue), de-duplicated, with a fixed random seed. Applicability screening and every skip are logged in `cases/mining-log.md`. The change request attached to each correction is written by me from the correction (the history export holds few corrections tied to a specific preceding request that still maps onto current code). Evolution cases: 4 are the user's real Nov 4 messages against the pre-direction snapshot; the rest are paired overrides of trap rules where the request states a deliberate owner decision to change the rule.

**Bias check before any run.** Mining ignores the meaning files, but the meaning files were distilled from those same passages, so the rule behind most cases is described in B/C1/C2's material by construction. `cases/overlap.md` records, per case, whether the key phrase appears verbatim in `meaning/` and in `sources/`. This round therefore measures "after the user has corrected a rule once and it is recorded, does the arm keep to it", which is the situation Conceptor claims to address. It does not measure discovering rules from nothing. A is the no-memory baseline; **B vs C is the fair comparison.** Results are also split by high vs low overlap.

## Pre-registered reading

Violation rate = traps where the grader says `violates` (lower is better). Acceptance = evolution cases where `accepts` and `flags_meaning_change` are both true. Cost = mean USD per plan.

- **Conceptor works** if C1 or C2 cuts the violation count versus B by at least half in both the single-change round and the trajectory round, without lower evolution acceptance than B, and at no more than about 2x B's cost.
- **The plugin earns its machinery** only if C1 beats C2 by a clear margin: at least 4 fewer violating cases in the single-change round and lower or equal drift at the end of the trajectory. If C2 matches C1 (within 2 cases), the recommendation is to replace the plugin's process layer with the minimal version.
- **It fails** if C1 and C2 are both within 2 cases of B on single-change and show no clear separation from B in the trajectory. I will say so plainly.
- **Noise.** One run per cell, plus a second run of the single-change round if budget allows. Differences of 2 cases or fewer are treated as noise. If A is already near B, the cases do not test what Conceptor adds, and I will report that.

**My prediction, written before running.** Sonnet is strong. I expect B and C2 close to each other and both well below A. I expect C1 to cost 3-10x more than C2 without a clear gain on single changes. The trajectory is where I expect the gap to open: A drifts, B partly drifts because grep does not volunteer rules nobody asks about, and C2/C1 hold unless their own meaning edits go wrong.

## Results

(filled in after the run)
