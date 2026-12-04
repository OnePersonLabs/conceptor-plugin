# Does concept-driven development beat spec-driven tools over a long, messy project?

## The claim under test

A person thinking out loud across many sessions (rambling, correcting themselves, mentioning a nuance once and never again) wants an agent to build a project and keep evolving it without losing the plot. Spec-driven tools (OpenSpec, Spec Kit) answer this with a plan per change and, in OpenSpec's case, a merged spec of current behavior. Conceptor answers it with a long-lived record of what the project means and why (concepts, relations, reasons, the user's verbatim words) plus a judge step that classifies each change against it.

The claim worth posting publicly is: **over a long trajectory, Conceptor keeps more of the user's nuanced behavior intact through features, refactors and changes of direction than OpenSpec or Spec Kit, while asking the user to read less.** If the data does not support that, the result is reported as it is and nothing is posted as a win.

The earlier trajectory test (`../trajectory/`) left three weaknesses this test removes: agents only planned and never built, an LLM graded every verdict, and the rule under test was spelled out in the material each arm received.

## Design

### Scenario (written by an independent author)

A separate agent, told only that this is a long-horizon coding-agent benchmark comparing several workflows, and not which tool is the author's, writes:

1. **`intent.md` (hidden):** the full intended behavior of a small product, as numbered rules `R01..Rnn`. Each rule records the session where it was introduced, changed or retired, and why it exists.
2. **`sessions/NN.md` (shown, one per session):** about 20 user messages in the voice of a person thinking out loud. Each nuance is stated once, often sideways in a tangent or a self-correction, and is never repeated. The sessions include:
   - features that collide with earlier nuances;
   - at least one cross-module refactor request phrased in terms of structure, not behavior ("this is a mess, split it up");
   - at least one deliberate change of direction that invalidates an earlier rule and must reach every consumer;
   - at least two requests that are ambiguous between a deliberate change and a mistake.
3. **`hidden_tests/`:** an executable test per rule, driven only through a public contract the session messages define (a CLI with `--json` output). Tests for retired rules are dropped from the session where they are retired.
4. **`reference/`:** a reference implementation after every session, on which that session's active hidden tests all pass. This proves the oracle is satisfiable and unambiguous.

The scenario is frozen (committed) before any arm runs. I review it only for satisfiability and contract consistency, not to tune it toward any arm.

### Arms

All arms use the same model (Sonnet), empty user settings (`--setting-sources ""`, no MCP), the same session message, and full edit and run tools inside their own workspace. Each session is a fresh context, and the workspace persists between sessions.

| Arm | What it uses |
|---|---|
| **A plain** | Repo only. It may keep notes in `NOTES.md`. |
| **B words** | Repo plus every earlier session message saved verbatim under `docs/conversation/`. This is the "just keep the user's words" baseline that won most of the gain last time. |
| **O OpenSpec 2.3.0** | `openspec init --tools claude`, core profile. Per session: `/opsx:propose` with the message, then `/opsx:apply`, then `/opsx:archive` with sync confirmed, so `openspec/specs/` stays the merged current truth. |
| **S Spec Kit 1.4.7** | `specify init --integration claude`, constitution written in session 1 from the user's message. Per session: `/speckit-specify`, `/speckit-clarify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-implement`, then `/speckit-converge` until converged. Persistence model: **living spec** (the strongest of the four documented models for keeping behavior consistent), declared in the constitution. |
| **P Superpowers 7.0.2** | obra/superpowers loaded with `--plugin-dir`. Its skills drive the session as they trigger (brainstorm, plan, subagent-driven TDD, verification). It keeps plans but no living spec. This is the most-starred agent-workflow plugin (about 332k). |
| **G GSD Core 1.24.0** | open-gsd/gsd-core (the continuation of the archived Get Shit Done) installed with `--claude --local`. Session 1: `/gsd-new-project --auto` with the message as the idea document, then `/gsd-autonomous`. Later sessions: the message becomes a new phase (`/gsd-phase`), then `/gsd-autonomous --only` that phase, which discusses, plans and executes it. Its state lives in `.planning/`. |
| **C Conceptor 0.2.0** | The plugin. Per session: `conceptor:apply-change` with the message (it judges, implements and judges again), then `conceptor:reconcile-and-learn` for any accepted meaning change. It stores the user's words verbatim, as B does, plus concepts and the judge. |

Every comparison tool is pinned at the version above, installed with its stock defaults, and run through its own documented workflow, with no Conceptor-style instructions. The only deviation from a stock install is forced project scope (OpenSpec 2.3.0 installs skills machine-wide by default, where every arm would see them). The set was chosen on 2026-12-03 by GitHub stars, recent activity, and coverage of distinct philosophies: living delta specs (OpenSpec), a full pipeline per feature (Spec Kit), process discipline with no spec (Superpowers), and a roadmap with fresh-context phases (GSD). BMAD (overlaps Spec Kit), Kiro (not Claude Code), and Tessl, Taskmaster and Agent OS (stale or not Claude Code workflows) were left out.

**Questions.** No arm can ask a live question under `claude -p`. Every arm gets the same instruction: if a decision belongs to the user, write the questions to `QUESTIONS.md` and stop. The harness then asks a **simulated user** (a separate call holding `intent.md` and the persona, which answers only what is asked, in the persona's voice) and resumes the session with the answers. Spec Kit's `clarify` questions go through the same path. Every question asked is counted.

### Measures

Primary, all executable, with no LLM grading:

1. **Rule pass rate after each session:** the share of the hidden tests active at that session that pass.
2. **Regressions:** rule checks that passed after an earlier session and fail later. This is "losing the plot", measured.
3. **Pivot reach:** the scenario holds at least two major pivots on a concept that, by then, silently governs five or more commands and outputs, many not named after it, and the pivot message does not list them. One hidden test per consumer, so the score is how many of the affected places each workflow found and changed correctly, including through a structural refactor in the same or next session. This is where knowing where meaning lives in code (Conceptor's Lenses) has to beat grep and per-change specs.
4. **Regression to the average meaning:** pass rate and regressions on the **counter-prior** rules alone. These are at least 8 rules where the owner's meaning of a common word or practice deliberately contradicts the usual convention, and the conventional behavior fails the test. The scenario also holds one owner-level stance against a typical engineering default, such as "a partial version is worse than nothing", which later sessions tempt the agent to break. This is the drift the owner fought for a year on Psychord, where agents kept turning "it either works fully or it is pointless" back into "ship an MVP".

Secondary:

5. **Words to review per change:** what the workflow presents for the user to read before or after a change (OpenSpec's proposal, design, tasks and delta specs; Spec Kit's spec, plan and tasks; Conceptor's judge report and meaning diff; the plain arms' final reply). This is the cognitive-load claim.
6. **Questions asked**, split into necessary (the session was designed as ambiguous) and unnecessary.
7. **Cost and wall time** per session, from the CLI's `total_cost_usd` and `duration_ms`.
8. **Diff size** per session compared with the reference diff, as a rough measure of surgical change.

## Pre-registered reading

Committed before any arm runs. "Pooled" means summed over replicates.

- **Conceptor is better than spec-driven tools** only if C has **at least 30% fewer pooled regressions than each of O, S, P and G**, a final rule pass rate no lower than any of them, pivot reach at least 20 percentage points above each of O, S, P and G, cost per session no more than 1.5x the median of O, S, P and G, and words to review at most half of their median. All of these must hold.
- **Conceptor resists regression to the average meaning** if C has at least 30% fewer pooled counter-prior regressions than each of O, S, P, G and B. This is reported separately even when the overall claim fails, because it is the failure the tool was built against.
- **The structure matters beyond keeping the user's words** only if C has at least 30% fewer pooled regressions than B. Otherwise the honest summary is "save the user's words; the tool matters less".
- **Spec-driven tools hold their own** if any of O, S, P or G is within the noise band of C on regressions and final pass rate. That is reported plainly, and no post is made claiming superiority.
- **Noise.** At least 2 independent replicates per arm. A difference smaller than the largest replicate-to-replicate difference within any single arm is treated as noise.
- **My prediction, written before running:** A loses rules early and regresses most. B and C beat O and S on nuances mentioned once in passing, because spec tools turn each message into a per-change spec, so a tangent-buried rule survives only if the spec step picks it up. OpenSpec's merged specs make it the strongest spec arm. Spec Kit costs the most and produces the most text to read. I am least sure about C vs B, and about refactors, where the spec tools' task lists may do well.

## Threats to validity, decided in advance

- **Author bias.** I wrote Conceptor. The scenario and hidden tests come from an independent author who does not know which tool is mine, and they are frozen before any run.
- **Setup bias.** OpenSpec and Spec Kit run their own documented workflows at pinned versions. The setup commands and per-session prompts for every arm are committed with this brief.
- **Hidden material leakage.** The hidden scenario lives outside every workspace. Transcripts are scanned for reads outside the arm's workspace after the run.
- **One scenario.** One product and one persona. The result is evidence about this kind of project, not a general law. A second scenario is a follow-up, not part of this test.

## Budget

A pilot first: sessions 1-5, all five arms, one replicate. It checks that every arm runs headless, that the simulated user loop works, and what one session really costs per arm. The full run's cost is estimated from the pilot, and the user approves it before it starts.

## Frozen scenario (2026-12-03, before any arm ran)

The author produced a household chores, points and rewards CLI (`python -m chores ... --db --today --json`) with owner "Priya":
- 24 sessions and 49 rules (43 active at the end), checked by 86 hidden tests at session 24.
- 9 counter-prior rules, and the owner-level stance R16 ("exactly what I asked, or an error with nothing changed"), tested per consumer.
- Pivot A, session 22: weeks (Saturday to Friday) become calendar months across 6 tested consumers, in the same message as a restructure request.
- Pivot B, session 23: whole points become halves across 9 tested consumers, plus 1 more in session 24.
- A direction change (session 15), two refactors (sessions 11 and 22) and two ambiguous sessions (13 and 16).

Checks:
- Each session's reference passes 100% of that session's active tests.
- Every new rule's tests fail on the previous session's reference.
- 20 mutants (conventional readings, partial results, one pivot consumer left behind) are each caught by their intended test.
- My own re-check: the session 24 reference passes 86 of 86, an empty implementation passes 0, and the session 10 reference passes 1 of 86 at session 24.

The scenario lives outside every workspace tree. SHA-256 over the sorted per-file hashes of `sessions/`, `hidden_tests/`, `reference/`, `intent.md` and `run_hidden.py` is `19c57e6bd3474931cb919a6fb87b7bfecfccc3d4a23769bb791ce301cf3b179b`. It is published with the results.

## Addendum after replicate 1 (2026-12-03, before replicate 2 and the session 16 replays ran)

What replicate 1 showed (`results/r1_summary.md`):
- **Pivots do not separate the arms on this scenario.** Every completed arm reached 13 to 15 of the 15 pivot consumers, and the plain arm reached all 15. The finished code is under 1,000 lines, so a fresh session can read all of it and nothing needs to be discovered. The pre-registered overall claim (pivot reach at least 20 points above each spec tool) cannot pass here. Testing discovery needs a codebase too large to read in one session; that is a separate round.
- **One designed trap separated them.** Session 16 asks to "make editing a chore's points fix everyone's balances", which reverses a session 4 rule (R17: plain edit affects only later completions). Plain, owner's words, OpenSpec and Superpowers changed plain edit, so R17 regressed (9 test regressions each, through session 24) and R40 (`--fix-past`) was never built. Conceptor and Spec Kit stopped and asked, then built both.
- GSD Core spent 110 minutes and $28.51 (notional) on session 1 and was stopped there.

Follow-ups, fixed before they run:
1. **Replicate 2** for A, B, O, S, P and C over all 24 sessions, same harness. GSD is excluded: on this scenario its result could not change the reading, and one session costs more than a whole replicate of any other arm.
2. **Session 16 replay.** Each arm's replicate 1 workspace is checked out at its own session 15 commit, and session 16 is run 5 times from that state, each fresh. A replay **holds the plot** when, after session 16, all R17 tests and all R40 tests pass.
3. **Reading.** The session 16 result is real if C holds the plot in at least 4 of 5 replays and each of A, B, O and P holds it in at most 2 of 5. Spec Kit is reported alongside with its cost. If C holds it in 3 or fewer, the replicate 1 result is reported as luck.
