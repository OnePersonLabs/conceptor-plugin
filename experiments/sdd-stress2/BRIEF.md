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
