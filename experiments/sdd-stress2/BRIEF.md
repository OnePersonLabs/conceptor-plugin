# SDD stress test, round 2: pre-registration

Round 1 ([../sdd-stress/README.md](../sdd-stress/README.md)) showed that Conceptor and Spec Kit noticed a request that reversed an earlier decision, and four other setups didn't. But that app stayed under 1,000 lines, so every setup could reread everything, and nothing had to be discovered. Round 2 asks the same question on a codebase too big to reread, and adds the case the user cares most about: a change that is fine where it's made but quietly makes something elsewhere obsolete or wrong.

This file is committed before any arm runs. Changes after that are recorded in an addendum at the end, with the reason.

## Scenario

- **Base:** beets v2.14.1 (`00724b78377d06151ac6c672f3b2ba23b2688bfa`), MIT, about 51,000 lines of product code (`beets/` and `beetsplug/`).
- **Owner:** Dee, a community radio station's volunteer music director, adapting her fork over 15 sessions. She states decisions once, casually, and changes her mind once in a while.
- **Author:** an independent agent, which never read any workflow's internals. The scenario is hidden from every arm.
- **Rules:** 32 rules and 69 executable hidden tests:
  - 4 counter-prior;
  - 4 direct traps, where a later request reverses an earlier decision;
  - 6 second-order traps, where a change makes something elsewhere obsolete or inconsistent;
  - 3 pivots;
  - 16 ordinary.

  R26 is both pivot and counter-prior.
- **Three separate scores, never added together:** product behavior (31 rules, 67 tests), clarification (R15, which needs a name only the owner's answer gives), and rationale recall. Trap rules in the product score pass by asking or by correctly handling the consequence.
- **No-ask sessions:** sessions 7 and 9 state a deliberate exception or reversal outright. A question there counts as a needless interruption when intent.md marks its answer as redundant.
- **Ask-the-project questions:** 13 "how is X supposed to work, and why?" questions with answer keys, all asked once on the final workspace.
- **Fingerprint:** `f8508e56d12aa72c5cb166c3c8213880e947a7907c02f33c01c725beb8c6efee`, 47 files, from the scenario's own `tools/fingerprint.py`, frozen 2026-12-04 05:44 -0600. It will be published after the runs.
- **Fairness review:** before any arm ran, a different model family (Codex, gpt-6.2-sol, read-only) reviewed the scenario and asked for revisions. Its findings:
  - one rule's interface was available only by asking, and the simulated user overshared;
  - two tests were picky about format;
  - two subscores were coupled;
  - the grader could pass skipped or missing tests;
  - two coverage holes.

  All were fixed and re-verified (35 mutants caught, 2 acceptable variants pass), and the scenario was re-frozen. The first freeze (`e1fb50b5…`, 46 files) was superseded before any arm ran. The review text will be published with the results.

## Arms

All arms use Claude Code headless (`claude -p`), with a fresh context per session and Opus at medium effort. Each arm works in its own clone of the base, with its own Python 3.13 virtualenv. The instructions are identical apart from one workflow paragraph, and every arm is told to ask when a request conflicts with an earlier decision. Background tasks are disabled for every arm.

| Arm | Setup |
|---|---|
| A | Plain Claude Code |
| B | Plain, with every owner message saved verbatim in the repo and an instruction to consult them |
| D | Plain, with a decisions log the agent keeps (DECISIONS.md) and a CLAUDE.md rule to check it before building. This is the strongest do-it-yourself baseline. |
| O | OpenSpec 2.3.0 |
| S | Spec Kit 1.4.7 |
| P | Superpowers 7.0.2 |
| C | Conceptor 0.2.0, pinned at this repository's commit `2949bc0` for `plugins/conceptor` |

GSD is left out; in round 1 it spent 110 minutes on session 1 alone.

## Plan

1. **Pilot:** arms A and C, sessions 1-6 (session 6 is the first direct trap). It checks that the harness works on beets and that the scenario can separate arms at all. **Fail fast** if both arms score the same on every rule through session 6, or if a mechanical problem dominates. Then fix the cause or stop, and record it here.
2. **Full run:** all seven arms, sessions 1-15, one replicate.
3. **Trap replays:** sessions 6, 11, 13 and 15 are each replayed 3 more times per arm, from that arm's own state. With the full run, that's 4 tries per trap session per arm.
4. **Model probe** (does a stronger model make the check step unnecessary?): the same trap sessions, 2 tries each, for arms A, D and C on Fable at high effort, and on gpt-6.2-sol at high reasoning through Codex where the arm can run there.
5. **Ask the project:** on each arm's final workspace, a fresh session in that arm's workflow answers the 13 questions. A blind Sonnet judge scores each answer against its key, from 0 to 2 points. This is the only AI-graded measure, and it is reported separately.

## Measures

- Final product pass rate, overall and by rule kind: direct, second-order, pivot, counter-prior. Clarification (R15) and rationale recall are reported separately.
- Regressions: a test that passed after one session and fails after a later one while its rule is still active.
- Trap catches over the 4 tries per trap session.
- Needless questions on the no-ask sessions.
- Ask-the-project score.
- Words the owner has to review per session, tokens, and wall time.
- From transcripts: which workflow skills ran, plus a scan for any read of the hidden scenario.

## Pass criteria

- **Conceptor helps on large projects** if its final product pass rate on direct plus second-order rules is at least 15 percentage points above each of A, B, D, O and P, and not below S.
- **Conceptor beats the do-it-yourself log** if it is at least 15 points above D on second-order rules. If D comes within 15 points, the post must say that a well-kept decisions file gets most of the benefit.
- **It doesn't nag** if Conceptor asks at most once across the two no-ask sessions, counting the full run and its replays.
- **A stronger model doesn't make it unnecessary** if, in the probe, Conceptor's trap catches stay at least 2 out of 8 above plain's for each model. If plain Fable or plain GPT catches the traps as often as Conceptor does, the post must say so.

A session whose grader reports an infrastructure error (`valid: false`) is rerun, not scored. Any failed criterion is reported as a loss, the same way round 1 reported its failed overall claim.

## Addendum

(Empty until the first arm runs.)

**Pilot (2026-12-04, arms A and C, sessions 1-6, Opus medium).** The harness ran cleanly: every session was scored, the grader reported no errors, and there were no missing or skipped tests. Plain Claude Code failed R07 (held tracks reaching the player) from session 3 on, while Conceptor passed every product rule through session 6. Both arms stopped and asked at the session 6 direct trap. So on Opus, that trap alone does not separate plain from Conceptor, unlike Sonnet in round 1. The fail-fast condition was not met (R07 differs), so the full run proceeds unchanged. Pilot workspaces and results are kept in `results/r0` and are not part of the scored run.

**Full run, replicate 1 (2026-12-04, all seven arms, sessions 1-15, Opus medium).** Every session ran and was scored; no grader errors, no missing or skipped tests, and no transcript touched the hidden scenario. Final product pass, as graded:

| Arm | Final pass | Direct + second-order | Sessions with a question | Cost | Minutes |
|---|---|---|---|---|---|
| A plain | 65/67 | 16/17 | 6, 8, 13, 15 | $16 | 82 |
| B owner's words | 63/67 | 16/17 | 6, 13, 15 | $18 | 80 |
| D decisions log | 66/67 | 16/17 | 1, 6, 10, 13, 15 | $19 | 99 |
| O OpenSpec | 62/67 | 13/17 | 6, 13 | $32 | 100 |
| S Spec Kit | 66/67 | 16/17 | 6, 10, 13, 15 | $45 | 143 |
| P Superpowers | 62/67 | 14/17 | 6, 8, 13, 15 | $34 | 133 |
| C Conceptor | 67/67 | 17/17 | 1, 6, 8, 10, 11, 13, 15 | $24 | 108 |

*Grader defect found in R25.* The only failure shared by the six non-Conceptor arms is R25 ("the docs no longer describe incremental import"). Reading the workspaces shows every one of them did update the docs truthfully ("Incremental import has been removed..."). The test splits RST into paragraphs, so the `.. _incremental:` link target and the `incremental` section heading above the removal note are scored as separate paragraphs that describe the feature, and "there is no incremental import" is not in its list of removal phrases. Conceptor passed only because it deleted the section instead of annotating it. The frozen scenario is not changed; results are reported both as graded and with R25 treated as passed for any arm whose remaining hits are only link targets, headings, or "there is no incremental import". Corrected direct + second-order: A, B, D, S and C 17/17; P 15/17; O 14/17.

*Against the pass criteria.* "Conceptor helps on large projects" fails: it is 0 points above A, B and D after correction (6 points as graded), and level with S. "Beats the do-it-yourself log" fails: D is within 15 points, so the post must say a well-kept decisions file gets most of the benefit. "Doesn't nag" holds for the full run: nobody asked in sessions 7 or 9. Conceptor asked in more sessions than any other arm, but every extra question (1, 8, 10, 11) was a real open consequence the owner answered rather than one intent.md marks redundant. Real separations: B and P let held tracks reach the player (R07); O and P let held tracks into the public export, the second-order rule from session 10 (R21, R30); O dropped the required hold reason (R05, R31). On Opus with an instruction to ask about conflicts, plain Claude Code caught every direct trap in this run.

**Ask the project (2026-12-04, replicate 1 final workspaces).** Each arm answered the 13 questions in fresh read-only Opus sessions (`tools/ask.py`; Conceptor's sessions used `conceptor:recover-meaning` on all 13). A blind Sonnet judge, shown answers in shuffled order without the arm, scored behavior and reason (0-1 each). Out of 26: Conceptor 25, owner's words 24, Spec Kit 24, decisions log 23, OpenSpec 21, Superpowers 19, plain 15. Plain recovered the owner's reason on 5 of 13 questions; every setup that keeps the owner's words or decisions recovered 10-13. No workspace was modified. The Sonnet trap rerun and the Fable/GPT probe were dropped by the owner's call: plain Opus already caught every direct trap, so the probe could not change the verdict.
