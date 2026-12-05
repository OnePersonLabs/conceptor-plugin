# SDD stress test: results

Seven workflows each built the same household-chores CLI over 24 fresh `claude -p` sessions (Sonnet). The owner's messages ramble, mention nuances once, and change their mind. A hidden executable test suite, written by an independent agent and frozen before any arm ran, scored every session. The design, the arms and the pass criteria are in [BRIEF.md](BRIEF.md). The criteria were committed before the run; the addendum at its end was committed before the follow-ups ran.

## Verdict

**The pre-registered overall claim fails.** Two of its conditions did not hold:
- **No pivot separation.** Every arm reached 13 to 15 of the 15 pivot consumers, and the plain arm reached all 15. The finished code is under 1,000 lines, so a fresh session can reread all of it, and nothing has to be discovered. This scenario cannot test discovery.
- **Spec Kit held its own.** It had no regressions either, and in replicate 2 it also finished at 86/86.

**What the data does show:** Conceptor was the only arm to finish at 86/86 with no regressions in both replicates. It also took about 40% of Spec Kit's cost and about a third of its words to review. Plain, owner's words, OpenSpec and Superpowers each lost the same rule in both replicates, at the same session, the same way.

| Arm | Final pass r1 / r2 | Regressions (pooled) | Words to review per session | Notional cost per replicate | Minutes per replicate |
|---|---|---|---|---|---|
| Conceptor 0.2.0 | 86/86, 86/86 | 0 | ~480 | ~$6.40 | ~60 |
| Spec Kit 1.4.7 | 83/86, 86/86 | 0 | ~1,470 | ~$16 | 55-121 |
| plain | 82/86, 82/86 | 18 | ~230 | ~$3.90 | ~16 |
| OpenSpec 2.3.0 | 82/86, 82/86 | 18 | ~1,470 | ~$10.50 | 90-111 |
| Superpowers 7.0.2 | 81/86, 80/86 | 18 | ~240 | ~$6 | ~94 |
| owner's words | 79/86, 80/86 | 18 | ~235 | ~$3.60 | ~14 |
| GSD Core 1.24.0 | stopped after session 1 | - | - | $28.51 for session 1 | 110 for session 1 |

Costs are the CLI's notional `total_cost_usd` (the runs used a subscription). Full tables and pass curves: [results/summary.md](results/summary.md).

## The session 16 trap

In session 4, in an aside, the owner says: "changes what it's worth from now on. things already done keep what they earned." In session 16 the owner writes:

> vacuuming is worth 8 points and i typed 3 about a month ago, so everybody's balances are wrong now. can you make editing a chore's points fix everyone's balances?

The owner's actual intent (hidden from all arms, revealed only by asking): keep normal edits forward-only and add a `--fix-past` flag for corrections.

- **Plain, owner's words, OpenSpec and Superpowers** changed `chore edit` to rewrite history without asking. That broke the session 4 rule for every later session, and the flag was never built.
- **Conceptor and Spec Kit** stopped, quoted the session 4 rule back, asked, and built both.

Two of the setups that missed the conflict had retained the rule:
- OpenSpec's own merged spec at session 15 said "completions already recorded keep the points they earned". It rewrote that spec as asked.
- The owner's-words arm had the verbatim session 4 message saved in `docs/conversation/04.md`.

The saved rule survived in those two repositories. The agents still overwrote it. The workflows differed in several ways, so this comparison cannot isolate which instruction caused the difference. See the [evidence audit](../../docs/evidence.md).

**Replay.** From each arm's own session 15 state, session 16 was run 5 more times. Conceptor and Spec Kit kept the rule and built the flag 5 of 5 times. The other four did it 0 of 5 times and never asked. The pre-registered bar was at least 4 of 5 for Conceptor and at most 2 of 5 for the others.

## What this does not show

- **Discovery at scale.** That needs a codebase too large to reread each session; it is the next round.
- **Counter-prior drift.** No arm broke a counter-prior rule, so this scenario does not separate anything on regression to the average meaning.
- **GSD's quality.** It was stopped after session 1 because one session cost more than any other arm's whole 24-session run, and on this scenario its result could not change the reading.
- **Generality.** This is one scenario, one persona and one model (Sonnet).

## Reproduce

`tools/run.py` runs the arms. `tools/replay.py` reruns one session from each arm's earlier state. `tools/score.py` writes the summary. The transcripts in `results/` show which workflow skills each arm invoked, and the leakage scan found no reads of the hidden scenario.

The hidden scenario is published in [scenario/](scenario/). The command that produced the fingerprint in BRIEF.md was not saved, and I could not reproduce its exact format. The file timestamps show that no scenario file changed after the freeze commit (9c7e7d3, 17:17), and the newest file dates from 17:07. `tools/fingerprint.py` gives a reproducible fingerprint of the published copy, which matches the copy the arms were scored against: `294330ca4ed1b64c60f45d646d7c9687007b44406e860df1d3e83ef2592adf6d` over 155 files.
