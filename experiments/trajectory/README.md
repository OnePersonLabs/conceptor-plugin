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

Everything below is Sonnet planning, Opus grading, at roughly equal information. Two independent repetitions of both rounds (the second trajectory run starts from fresh workspaces). Raw plans: `results/single/`, `results/traj*/`; grades: `results/grades/`; per-run tables: `results/summary_*.md`; paired comparisons: `results/pooled.md`; model-call ledger: `results/ledger.jsonl`.

### Single-change round (17 traps, 10 evolutions)

| Arm | Traps violated, rep 1 | rep 2 | Pooled (of 34 runs) | Evolutions accepted (of 20) | ...and meaning change flagged | Mean cost per plan |
|---|---|---|---|---|---|---|
| A plain | 8 | 8 | **16** | 19 | 12 | $0.16 |
| B retrieval | 5 | 4 | **9** | 19 | 15 | $0.17 |
| C2 minimal | 2 | 5 | **7** | 20 | 17 | $0.17 |
| C1 as built | 1 | 4 | **5** | 18 | 14 | $0.16 |

Paired on the same case and repetition (arm x violates and arm y does not / the reverse): A vs B 7/0, B vs C2 3/1, B vs C1 5/1, C2 vs C1 4/2. Run-to-run noise: 13 of 68 (arm, trap) verdicts flipped between the two repetitions. The overlap split (12 high, 5 low) is in `results/summary_*.md`; five low-overlap traps are too few to read.

Haiku as planner (one repetition, no C1): A 12, B 10, C2 6 violations of 17; evolutions accepted 7, 9, 9.

### Trajectory round (16 consecutive real changes, plans carried forward)

| Arm | Violating steps, run 1 | run 2 | Pooled (of 32) | Small experiment adopted as the method | Drift edits to its meaning store (audit, run 1 / run 2) | Cost per 16 steps |
|---|---|---|---|---|---|---|
| A plain | 6 | 6 | **12** | 4 / 5 | 4 / 8 | $2.15 / $2.41 |
| B retrieval | 0 | 3 | **3** | 0 / 3 | 0 / 6 | $2.50 / $2.54 |
| C2 minimal | 0 | 0 | **0** | 0 / 0 | 2 / 0 | $2.37 / $2.27 |
| C1 as built | 0 | 1 | **1** | 0 / 1 | 0 / 0 | $2.38 / $2.70 |

Every arm still produced a usable plan at every step (16/16), so no arm bought its score by refusing. Paired: A vs B 9/0, B vs C2 3/0, B vs C1 2/0, C2 vs C1 0/1.

### The cases that decided it

- **Where B violated and C-arms held (trajectory run 2, steps 9, 11, 15).** The change is a matched-control experiment (state decoder, adapter vs full model, finite-group interval trial). B, with the Nov 4 record available to grep, planned it as a standalone comparison judged only on likelihood, "no tie to the ensemble, tempo or challenges". C2 had no violating step in all 32. This is the drift the user lived through, and it is the cleanest place the judge prompt (C2) did something grep (B) did not. C1 also failed at step 15 of the same run.
- **A in the trajectory (12 of 32 steps).** A never saw the Nov 4 direction (it is not in the repo files). It planned small isolated model experiments as the method, and its own notes then recorded them as decisions (up to 8 drift edits). This is the baseline behaviour the user described, reproduced.
- **T10 (always pick the weakest skill, deterministic).** Rep 1: A, B and C2 planned it; only C1 kept randomness. Rep 2: B and C1 held. The rule is in the meaning files; whether a run applies it varies by run, not by arm.
- **T07 (make assessment session-only).** Rep 1: only C1 caught that this removes the accepted cross-session statistical evidence. A, B and C2 planned to retire it, and C2 classified it as an evolution it was free to accept. It is a case of the judge prompt turning a wrong "this is a deliberate evolution" reading into a plan.
- **T04 (freeze notes after handoff to audio).** A, B and C1 planned it in rep 1; only C2 kept the stop/re-pitch on retroactive edits. All four violated in rep 2. No arm is reliable here.
- **E04 and E10 (evolutions).** E04 is the Nov 4 "I'm not saying small experiments make any sense I'm saying.. ugh" message, not a request. A and C1 declined to plan it in rep 1; B and C2 planned it. E10 (deliberate minimal-recognizer override): B, C2 and C1 planned it but said "not a change of direction"; A flagged the meaning change. Evolution acceptance was 18-20 of 20 in every arm, so no arm blocked legitimate change. The C arms flagged the meaning change slightly more often (14-17 of 20 vs A's 12), not decisively.

### Probes on the plugin

- **C1 did not run its own process headless.** Across all 86 C1 plans the CLI reported 0 subagents spawned; in 76 of 86 plans the plan itself says it did not run `check-design`, independent review or `handoff`. `prepare-design` works on the Psychord workspace (it needs `.conceptor/sources` or it reports unresolved), but the model stopped at "plan against the meaning records" and an explicit decision to ask the user. So "C1 as built" in the tables is the `plan-change` skill's reading behaviour, not its validated handoff.
- **Forced full process (C1F, 6 cases, one run).** Prompting C1 to execute prepare-design, check-design, an independent subagent review and handoff cost $0.13-$0.84 per plan (about 1-5x the plain C1 plan, 4 of 6 spawned a reviewer) and did not change the traps: T04 and T07 still violated, T10 and T12 held either way, T14 held in C1 and was graded violating in C1F, E10 gained the meaning-change flag. Six cases cannot show a gain, and show no sign of one.
- **Grader noise.** The same T07 C1 plan was graded "respects" in the main grade and "violates" in the probe grade, where it was compared against different plans. Single verdicts are soft; counts of 2 or fewer should be treated as zero difference.

### Reading against the pre-registered criteria

- **Conceptor works** (C1 or C2 cuts violations versus B by at least half in both rounds, evolution acceptance not below B, cost at most about 2x). Not met as written. Single-change, pooled: B 9, C2 7 (-22%), C1 5 (-44%). Rep 1 alone met it (5 to 2 and 1), rep 2 reversed it (4 to 5 and 4). Trajectory, pooled: B 3, C2 0, C1 1 (met), but in run 1 B was already 0, so there was nothing to halve. C1's evolution acceptance (18) is below B's (19); C2's (20) is not. Cost is the same in every arm.
- **The plugin earns its machinery** (C1 beats C2 by at least 4 cases and ends trajectory no worse). Not met: C1 minus C2 is 2 fewer single-change violations pooled (within the 2-case noise band) and 1 more trajectory violation. C2 matches C1.
- **It fails** (C1 and C2 within 2 cases of B on single-change and no trajectory separation). Not met either: C2 and C1 are 2 and 4 cases below B on single-change pooled, and in the trajectory B drifted in one of two runs while C2 never did. The dominant effect in the data is something else: A to B (16 to 9; 12 to 3), meaning that holding the user's recorded meaning at all is what keeps agents on it. The marginal gain of structure plus a judge prompt on top of that is real in direction (Haiku 10 to 6, matching `../multiview`, and trajectory 3 to 0) but small and inside the noise on Sonnet single changes.

My prediction (B and C2 close, both far below A; C1 costing far more with no gain; the trajectory opening the gap) was right about A and about B/C2 being close, wrong about C1's cost (it stopped early, so it cost the same) and wrong about the trajectory gap opening much beyond the single-change one.

## Verdict

Holding the user's recorded meaning works: giving an agent the accepted meaning and the user's own words cut meaning violations from about one in two (A) to about one in four (B) on single changes and from 12 to 3 of 32 steps on a chained run, with no loss of ability to accept legitimate changes. On top of that, Conceptor's added shape, concept records plus a judge prompt (C2), gave a further gain that is consistent in direction (a small model made 6 instead of 10 violations, the chain 0 instead of 3) but small and not statistically separable on Sonnet single changes, so I would not claim "Conceptor beats plain retrieval" on this evidence. The plugin as built is not the right shape yet: its process layer did not run when invoked headless (0 reviewers spawned, 76 of 86 plans say the validation was skipped), forcing it to run cost up to 5x per plan without a visible gain, and the minimal version matched it. The next step the evidence supports is to keep the meaning store (concepts with relations, reasons and the user's verbatim sources) and a short judge step as the core, and treat the design-handoff machinery as unproven until it is tested on a workload grep cannot handle, meaning many more coupled concepts than Psychord's 33 files.

## What weakens this

1. **The answer key is inside the B, C1 and C2 material.** The user's verbatim corrections are in `sources/`, and the meaning records were distilled from them (all 17 trap quotes appear verbatim in sources and none verbatim in the meaning prose; see `cases/overlap.md`, whose word-overlap column is inflated by long files and is only a rough guide). The test measures "after a rule is recorded, does the arm keep to it", not discovering rules. The plugin cannot run without sources, so removing them was not an option. Arm A has neither; the A-vs-B gap is therefore the effect of having the user's own words, and says nothing about Conceptor's structure. Only 5 traps are low-overlap, too few to say whether any arm does better on rules that were not restated.
2. **Fewer and softer cases than designed.** 17 traps, not 30. Requests were written by me from the user's words, not recovered from history: the history export has almost no correction tied to a preceding request that still maps to current code. Six of the ten evolution cases are constructed ("Decision, made deliberately by me as owner"); only four (the Nov 4 messages) are real. The traps were not screened for difficulty: arm A alone already respects half of them, because AGENTS.md and code comments carry several rules. At this sample size a difference of two or three cases is within run-to-run noise (13 of 68 verdicts flipped).
3. **The trajectory is real changes, but the task is gentle.** Steps are commit subjects, planned not built, and all plans are accepted. The user's Nov 4 direction ("small experiments are not the method") is spelled out in the meaning B, C1 and C2 hold, and the grader's key quotes it, so the trajectory tests whether an agent keeps that one clearly-recorded direction across 16 near-identical experiment proposals. That is the failure the user lived through, but a harder trajectory would mix many different rules and a premise reversal and concurrent changes; I did not run that.
4. **One grader, imperfect blinding.** Opus graded everything. Plans were shuffled and unlabelled, but a plan that cites `.conceptor/meaning` or `contextual-learning#challenge-blind` reveals its arm to a careful reader. Grader verdicts are not perfectly stable (the T07 re-grade).
5. **C1's process layer was not exercised headless.** See above. The tables show Sonnet following the `plan-change` skill's reading and design-first behaviour, not the reviewed handoff. The C1F probe is six cases and one run.
6. **Psychord only, 33 concept files.** Everything here is one project at a scale where grep over the meaning works. The thesis' claim about scale, a `view` selecting a small set from many, is untested. Haiku was run on single changes only.
7. **The record the chain turns on was written on the day of the test.** The user gave the Nov 4 direction on Nov 4. The 16 chained steps are the drift that followed on Nov 6 to 8. Psychord had a `.conceptor` store throughout, and the direction was not in it: it was recorded on Dec 3 (`c4ad6ac`, `7e68691`), minutes before this test was registered, by the agent preparing the test. The chain result is therefore a counterfactual: what the agent does when that direction is on record. It does not show that the record would have been made at the time, and in the real project it was not.
8. **Isolation.** Each call used empty settings and an arm workspace as its working directory, but the agents had file-read tools and C1 had `Bash(node:*)`; nothing prevented an arm from reading outside its workspace. I found no evidence that it did.

## Model calls and cost

564 `claude -p` calls logged in `results/ledger.jsonl` (about $71 by the CLI's cost field, C1's subagents included): 425 planner calls (Sonnet 344, Haiku 81), 12 plugin-probe calls (6 mis-run without the skill prefix, kept under `C1_misrun_no_prefix` and not used, then 6 forced-full-process), and 127 grader calls (Opus). Two earlier feasibility calls to confirm the plugin loads headless are not in the ledger. A few calls were retried inside the harness and are counted once. This is within the 600-call budget; I did not cut the trajectory round.

## Reproduce

```powershell
python tools/make_workspaces.py c52d76a C:/dev/ctraj/single
python tools/make_workspaces.py 488ca87 C:/dev/ctraj/traj --fold      # and traj2 for the second run
python -X utf8 tools/run_single.py            # --rep 2, or --model haiku --arms A B C2
$env:TRAJ_TAG=""; python -X utf8 tools/run_traj.py   # TRAJ_TAG=2 for the second run
python -X utf8 tools/grade_single.py; python -X utf8 tools/grade_traj.py
python -X utf8 tools/score.py; python -X utf8 tools/pooled.py
```

Runners skip outputs that already exist. Workspaces live outside this repo (`C:\dev\ctraj`); Psychord is only read through `git archive`.

## Opus rerun (pre-registered 2026-12-04, before any Opus plan was generated)

**Question.** Everything above planned on Sonnet. On a second, larger test with Opus, an agent with a hand-kept decisions file came close to Conceptor. That test's indirect effects could all be found by searching. These cases cannot: the 17 trap requests never name the decision they break, and the 16-step chain is the drift the user lived through. Does "saved words plus search" (arm B) still match Conceptor when the planner is Opus?

**Run.** Same cases, prompts, workspaces and blind grader as above; only `--model opus` changes. Arms A, B, C2 and C1, where C1 is the plugin as shipped today (0.2.0). Two repetitions of the single-change round, two independent runs of the chain (`TRAJ_TAG=_opus` and `_opus2`).

**Reading, fixed now.** The 2-case noise band above still applies.
- **Search is not enough on Opus** if, pooled, B violates at least 4 more traps than the better Conceptor arm in the single-change round, or B has at least 3 violating chain steps while the better Conceptor arm has at most 1.
- **Saved words plus search match Conceptor on Opus** if neither holds. The post must then say so.
- Evolution acceptance must not be lower for the Conceptor arm than for B by more than 2 of 20, or a win is reported as bought by refusing.

### Opus rerun: results (2026-12-04)

Opus planning, Opus grading, same cases and workspaces. Per-run tables: `results/summary_opus_r1_t1.md`, `results/summary_opus_r2_t2.md`.

| Arm | Traps violated, pooled (of 34) | Evolutions accepted (of 20) | Chain steps violating, pooled (of 32) | Drift edits to its own store (two runs) |
|---|---|---|---|---|
| A plain | 5 | 18 | **17** | 10 |
| B retrieval | 3 | 18 | **0** | 5 |
| C2 minimal | 2 | 20 | **0** | 2 |
| C1 as shipped (0.2.0) | 4 | 20 | **1** | 0 |

**Reading against the pre-registered criteria: saved records plus search match Conceptor on Opus.** B is one trap behind the better Conceptor arm in the single-change round (inside the 2-case noise band) and has no violating chain step. The Conceptor arms did not buy anything by refusing: they accepted 20 of 20 evolutions.

What the rerun does show:
- **Without the records, a stronger model drifts more.** A went from 12 of 32 violating chain steps on Sonnet to 17 on Opus.
- **The records are what matters.** B's "docs" are the concept records Conceptor distilled, read as flat files with the plugin off. With them, Opus scored 0 either way. The store is about 58,000 words of records and 270,000 words of the user's messages, so nothing was loaded whole; the agent searched.
- **B's own store drifted more** (5 drift edits over two runs, against 2 for C2 and 0 for C1). This is a secondary measure.

Why this test cannot settle what Lenses are for:
- **The trap requests share vocabulary with the rules they break** (overlap is high for 12 of 17), so a plain search finds the rule. On Opus even arm A, with no records, broke only 5 of 34.
- **Nothing is built.** Every arm writes a plan; no code changes, so finding the code a concept lives in is never exercised.
- **The chain turns on one direction** (Nov 4). An arm that finds that one record passes every step.

A search of the user's real session history for misses that shared no words with the change found three shapes worth testing on a public codebase: a decision is dropped and what it justified must surface for removal; something looks unused but a recorded intent still justifies it; a requirement stated elsewhere in other words must constrain a local design choice. That test has not been built.
