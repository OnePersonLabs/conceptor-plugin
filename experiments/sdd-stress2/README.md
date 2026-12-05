# SDD stress test, round 2: results

The [four-panel comparison](comparison.md) gives the original and corrected scores side by side, counts the project records retained at the end, and links to the underlying results.

> Correcting R25 ties Conceptor, the agent-kept log and Spec Kit on final product tests. The separate clarification checks scored zero for everyone, including two setups that reported implementing a differently named command. [Run the frozen tests on the seven finished builds](replay/README.md). The [scenario and keys](scenario/README.md) match the pre-run fingerprint.

Seven Claude Code setups each adapted the same real codebase over 15 fresh `claude -p` sessions on Opus at medium effort. The codebase is beets v2.14.1, a music library manager with about 51,000 lines of product code. The owner is a community radio music director who states decisions once, casually, and sometimes changes her mind. A hidden test suite, written by a separate agent, reviewed by a different model family before anything ran, and frozen, scored every session. The design, arms and pass criteria are in [BRIEF.md](BRIEF.md), committed before the first arm ran; its addendum records everything learned afterwards.

Round 1, on a small app with Sonnet, is in [../sdd-stress/README.md](../sdd-stress/README.md).

## Verdict

**The two headline claims fail.** On Opus, Conceptor was not clearly ahead of plain Claude Code or of a decisions file the agent keeps itself. Told to ask when a request conflicts with an earlier decision, plain Opus caught every direct reversal. The log setup received a reminder every session to follow CLAUDE.md. It requested the whole file each time after session one. The finished log was 3,651 words. Its standing instruction is paraphrased below.

```text
Keep the owner's decisions in DECISIONS.md, each with their exact words and the date.
Before building anything, check the request against it. If the request conflicts with a decision,
or makes something elsewhere obsolete or wrong, write your question down and ask before building that part.
```

Conceptor had the highest observed explanation score and a lower estimated build cost than Spec Kit. Review words count the final reply and additions in selected paths in the last commit only. They omit some agent commits and do not measure human effort.

| Setup | Product rules (final) | Trap rules, corrected | Ask the project (of 26) | Cost | Minutes | Words to review per session |
|---|---|---|---|---|---|---|
| Conceptor 0.2.0 | 67/67 | 17/17 | 25 | $24 | 108 | 757 |
| Decisions log (DIY) | 66/67 | 17/17 | 23 | $19 | 99 | 524 |
| Spec Kit 1.4.7 | 66/67 | 17/17 | 24 | $45 | 143 | 3,178 |
| Plain | 65/67 | 17/17 | 15 | $16 | 82 | 362 |
| Owner's words saved | 63/67 | 17/17 | 24 | $18 | 80 | 390 |
| Superpowers 7.0.2 | 62/67 | 15/17 | 19 | $34 | 133 | 479 |
| OpenSpec 2.3.0 | 62/67 | 14/17 | 21 | $32 | 100 | 1,895 |

Costs are the CLI's notional `total_cost_usd`; the runs used a subscription. Trap rules are the 5 direct-reversal tests and 12 second-order tests (a change that makes something elsewhere wrong).

## A grader bug, found after the run

R25 checks that the docs stop describing incremental import after the owner removes it. Every setup except Conceptor failed it, and every one of them had in fact rewritten the docs truthfully ("Incremental import has been removed..."). The test splits RST into paragraphs, so the `.. _incremental:` link target and the section heading above the removal note counted as docs still describing the feature. Conceptor passed only because it deleted the section instead of annotating it. The frozen tests are unchanged; the table shows the graded final score and the corrected trap score.

## Where setups broke the product

- **Held tracks reached the DJ player** (R07) in the owner's-words and Superpowers setups, through album and folder play.
- **Held tracks leaked into the public website export** (R21, R30) in OpenSpec and Superpowers. The export became public in session 10; the rule that held tracks stay out of public view came from session 3. Conceptor, Spec Kit and the decisions log asked about it; plain and the owner's-words setup handled it without asking.
- **The hold reason became optional** (R05, R31) in OpenSpec, when the owner asked for exactly that in session 15 after saying in session 3 "future me will absolutely come back here and whine about having to type it. don't listen to her."
- **Plain kept the removed incremental flags** (R23) as stubs that still parse, after the owner said "i want it gone, so nobody can switch it back on."

## Ask the project

Each final repository got 13 questions of the form "how is X supposed to work, and why?", each in a fresh read-only session using that setup's own records ([tools/ask.py](tools/ask.py)). A blind Sonnet judge, which saw answers in shuffled order without the setup, scored behavior and the owner's reason, one point each. Plain recovered the reason on 5 of 13 questions; every setup that keeps the owner's words or decisions recovered 10 to 13. Answers, transcripts and scores: [results/r1/ask](results/r1/ask).

## Questions asked

Nobody asked in sessions 7 and 9, where the owner states a deliberate exception outright. Conceptor asked in 7 of 15 sessions, more than any other setup. Each question was about a real open consequence the owner then decided, such as whether the new public export should leave out held tracks, or whether removing incremental import should also remove resume (she said keep resume).

## What changed from the plan

- The pilot (arms A and C, sessions 1-6) is in `results/r0` and is not scored.
- The trap replays, the Sonnet rerun and the Fable and GPT model probe were dropped by the owner. Plain Opus already caught every direct trap, so more tries could not change the verdict.
- The [original scenario](scenario/README.md), [initial fairness review](scenario/fairness-review.md) and [frozen tests](scenario/hidden_tests) are available here.

## Files

- [results/summary_r1.md](results/summary_r1.md): pass curves per session and the transcript scan (no setup read the hidden scenario).
- `results/r1/<arm>/sNN.json`: per-session scores, questions, the simulated owner's answers, cost and time; `sNN.jsonl`: transcripts.
- [tools/run.py](tools/run.py), [tools/score.py](tools/score.py), [tools/ask.py](tools/ask.py): the harness.
