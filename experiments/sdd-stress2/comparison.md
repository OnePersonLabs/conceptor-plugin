# What the four panels measure

Claude Code used Opus to adapt the same version of beets, a music library manager with about 51,000 lines of product code. Each setup got one build, the same 15 opening requests from a simulated radio station director, and a fresh session for each request. Follow-up questions and answers could differ. We explicitly instructed each agent to use its assigned workflow. This is the original Conceptor 0.2.0 experiment.

The [graphic](../../docs/reddit-comparison.png) shows the four packaged tools and the agent-maintained decisions file. The full table adds saved messages and plain Claude Code.

| Setup | Original checks passed /67 | Corrected /67 | Reasons recovered /13 | Markdown files | Words at the end | Estimated build cost |
|---|---:|---:|---:|---:|---:|---:|
| Conceptor | 67 | 67 | 13 | 35 | 12,073 | $23.54 |
| Spec Kit | 66 | 67 | 12 | 100 | 40,722 | $44.54 |
| OpenSpec | 62 | 63 | 12 | 70 | 29,797 | $31.89 |
| Superpowers | 62 | 63 | 10 | 17 | 6,448 | $34.46 |
| Agent-kept decisions file | 66 | 67 | 11 | 1 | 3,651 | $19.05 |
| Saved owner messages | 63 | 64 | 13 | 15 | 3,001 | $18.20 |
| Plain Claude Code | 65 | 66 | 5 | 1 | 1,977 | $16.28 |

**Product checks.** The [original scores](results/summary_r1.md) count passing checks on the finished project. The [R25 correction](README.md#a-grader-bug-found-after-the-run) gives credit for accurately documenting a removed feature. The automated check mistook a surviving section heading for instructions to use the feature. Six builds regain one point each. This changes the tie at the top. The separate clarification checks and mistakes repaired along the way are outside the 67. The [audit](../../docs/evidence.md#building-and-changing-working-software) covers those limits.

**Reasons.** After the builds, we asked 13 questions about each version, starting a fresh chat per question and pointing it to that project's records. A Sonnet judge scored the behavior and the owner's reason separately. The chart shows credit for the reason. We hid setup labels, although filenames and wording could give them away. See the [questions, answers and scores](results/r1/ask) and [grading prompt](tools/ask.py).

**Project records.** For this graphic we went back to the session 15 Git snapshots. We counted whitespace-separated words in the final Markdown files in each workflow's record locations, including headings, markup, examples, archived changes and copied source material. The totals include everything in those files, whoever wrote it. We excluded tool installations, chat transcripts outside those locations, replies, code and the application's own user manual. The totals measure the amount left on disk. We did not measure how much a person needed to read, how useful each word was or how much text the agents rewrote.

The original “words to review” column used selected changes in the last commit of each session plus the last reply. That missed files and earlier commits. The new count answers a different question and includes Conceptor's source records. To reproduce it with the local benchmark repositories, run `python tools/record_size.py PATH_TO_RUN_1` from this directory. The [counter](tools/record_size.py) lists the exact snapshots and paths. Those seven Git repositories are separate from the published session results.

**Cost.** We summed Claude Code's estimated API prices for the coding calls in each build. We used a subscription. The estimates exclude simulated director calls, later questions and grading. They describe those particular runs at the prices reported then. See the [session records](results/r1) and [original scorer](tools/score.py).

The agent-maintained log tied the best corrected product score and cost less than any packaged tool in this run. It had a standing instruction to read the log, update it and ask about unresolved conflicts. The saved-message run also recovered every reason. A larger difference in upkeep or reliability over months of changing requirements remains an open question.

The [two follow-up changes](two-futures.md) used fresh Codex sessions on the finished project. Their results and costs are separate.
