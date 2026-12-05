# Seven ways to maintain the same app with Claude Code

**The agent-maintained decisions file tied Conceptor and Spec Kit on all 67 final product checks after one scoring correction. It cost less than either.** A well-kept file got most of the measured benefit here. It recovered 11 of 13 reasons to Conceptor’s 13. We did not measure human supervision. My two predictions about outperforming simpler setups failed. The two follow-ups show how fresh agents handled a rule when its original purpose changed.

[Run the checks yourself](replay/README.md) · [Read the original predictions](BRIEF.md#pass-criteria) · [Inspect the owner requests](scenario/sessions) · [See the two follow-up changes](two-futures.md)

## What's behind the four panels?

I gave Claude Code seven separate copies of [beets 2.14.1](scenario/base.json), an existing music library manager with 51,439 lines of product Python. A simulated radio station director requested 15 changes. Each setup got the same opening messages in fresh sessions. The agents could ask questions, so their follow-up information differed. One build per setup. That makes 105 sessions, **one evolving project** and no estimate of run-to-run variation.

The [graphic](../../docs/reddit-comparison.png) shows four packaged tools and the single-file log. Below, each setup links to its sessions. Open a session's `.json` for the reply, questions, owner answers, costs and test outcomes, or its `.jsonl` for the transcript. Some sessions also have a continuation. Each reason score links to the agent's answers.

| Setup | Original checks passed /67 | Corrected /67 | Reasons recovered /13 | Markdown files | Words at the end | Estimated build cost |
|---|---:|---:|---:|---:|---:|---:|
| [Conceptor](results/r1/C) | 67 | 67 | [13](results/r1/ask/C.json) | 35 | 12,073 | $23.54 |
| [Spec Kit](results/r1/S) | 66 | 67 | [12](results/r1/ask/S.json) | 100 | 40,722 | $44.54 |
| [OpenSpec](results/r1/O) | 62 | 63 | [12](results/r1/ask/O.json) | 70 | 29,797 | $31.89 |
| [Superpowers](results/r1/P) | 62 | 63 | [10](results/r1/ask/P.json) | 17 | 6,448 | $34.46 |
| [Agent-kept decisions file](results/r1/D) | 66 | 67 | [11](results/r1/ask/D.json) | 1 | 3,651 | $19.05 |
| [Saved owner messages](results/r1/B) | 63 | 64 | [13](results/r1/ask/B.json) | 15 | 3,001 | $18.20 |
| [Plain Claude Code](results/r1/A) | 65 | 66 | [5](results/r1/ask/A.json) | 1 | 1,977 | $16.28 |

[Recount the table](replay/recount.py) with `python experiments/sdd-stress2/replay/recount.py` from the repository root. It reads the individual results, judge scores and final project records. [Run the original tests on the finished code](replay/README.md) to check the product scores independently. In a fresh replay, every individual outcome matched, including the failures. Neither operation calls a model.

## Inspect a refactor side by side

[The owner](scenario/sessions/11.md) wanted to abolish incremental import. Volunteers corrected files in previously imported folders and the importer silently skipped the corrections. The request said to examine everything every time. Crash recovery also skips folders, for a different reason.

[Claude with Conceptor asked](results/r1/C/s11.json) whether resuming an interrupted import should still skip folders already finished in that job. The owner said yes. The agent removed the obsolete behavior across the importer, configuration, CLI, tests and docs. The concept records why resume survives and its Lens points to the implementation and tests. The [decisions-file build](results/r1/D/s11.json) also kept resume. This is the change behind the disputed documentation point below.

Read the [Conceptor diff](replay/session-11-conceptor.diff) and [decisions-file diff](replay/session-11-decisions-file.diff). These show session 10 to 11 on each build's own history. To run the resulting software, use the cumulative final patches in the [replay](replay/README.md). The [session 11 tests](scenario/hidden_tests/test_import.py) check removal. To verify the other half I separately ran the existing album and single-track interruption tests on both finished trees. Both tests passed on each. To repeat that check in either patched checkout, install the [beets test dependencies](scenario/base.json) in its own Python 3.13 environment and run `python -m pytest -q test/test_importer.py::TestResumeImport`. These four passes are outside the chart.

## What did the agent actually do with the record?

1. [Session 3](scenario/sessions/03.md). A hold keeps a track off air and out of public view. The librarian still needs access.
2. [Session 10](scenario/sessions/10.md). The request concerns JSON formatting. It mentions that an existing staff export will feed a public website. [Read Claude's question and the director's answer](results/r1/C/s10.json). Claude changed the export and saved the new dependency.
3. [Session 14](results/r1/C/s14.json). When holds gained expiry dates, a fresh session consulted that record and tested the export too.
4. [Two later changes](two-futures.md). Fresh Codex sessions got opposite requests on copies of the finished app. Neither request mentioned holds or told Codex to use Conceptor. When live search replaced export, search inherited the public restriction. When the website closed, Codex asked whether the surviving export could show held tracks again. The owner agreed and kept the JSON format for a new reason. A later session warned that reusing the old command for a public feed would expose held tracks. We ran the command and confirmed it.

The follow-ups used Conceptor 0.2.4. The chart covers the earlier Claude builds only. Removing the Conceptor folder still left enough clues in code and docs for agents to spot the connection in planning. A reader with the decisions file also asked the librarian question. Only the two Conceptor branches went through implementation and handoff in this follow-up. The [executable example](replay/check_station.py) checks the resulting software. It cannot show which clue was essential or how often another agent would do the same thing.

## Was the comparison stacked?

I built Conceptor and ran the comparison. You can inspect the [plan committed before the pilot](https://github.com/OnePersonLabs/conceptor-plugin/blob/88471706746a148520ddefa854ea5b4280bc0632/experiments/sdd-stress2/BRIEF.md), [scenario](scenario/README.md), [initial fairness critique](scenario/fairness-review.md), [final tests](scenario/hidden_tests) and [actual workflow prompts](tools/run.py). A separate agent wrote the scenario. A different model reviewed it. The reviewer flagged a documentation test that still misgraded six builds after revision.

* **Same model.** The 105 initial transcripts identify Claude Code 2.1.328 and `claude-opus-5-5`. The harness set medium effort. Versions tested were Conceptor 0.2.0, Spec Kit 1.4.7, OpenSpec 2.3.0 and Superpowers 7.0.2. GSD has no comparable run here.
* **Explicit instructions.** Every setup was told to ask about conflicts. Each got workflow-specific directions. The Conceptor prompt named the skills. This test cannot establish automatic activation. The [original harness](tools/run.py) records the exact instructions and the empty starting log. It contains machine-specific paths. Use the replay commands above to check the outputs. The harness used headless sessions and a simulated owner with access to a written answer key. That makes clarification cheaper and more consistent than it may be with a busy person.
* **A real competing log.** Plain Claude could keep notes. Another setup received the owner's messages verbatim. In the log setup the agent itself maintained `DECISIONS.md`. Every session directed it to follow `CLAUDE.md`, which told it to read the log, check conflicts and obsolescence, ask about ambiguity and keep exact words and dates. [Inspect the instruction and finished log](replay/decisions-file.patch). It requested the whole log on each subsequent session. At the end that was 3,651 words. If this works for you, this comparison gives you little reason to switch on score or price alone.
* **Limited sample.** A large existing codebase can still have a short decision history. The [pilot](BRIEF.md#addendum) is excluded. The planned repeated trials and cross-model probes were dropped. The one run cannot establish a scaling advantage, time saved by the owner, fewer restarts or superiority on big refactors. Public tests also make a future model rerun vulnerable to seeing the answers.

## What failed?

I set a 15 percentage point target on changes that reverse earlier decisions or affect other features, and a separate 15 point target over the log on indirect effects. **Both missed.** After correction, plain Claude, saved messages, the log, Spec Kit and Conceptor tied on all 17 of those checks. OpenSpec got 14 and Superpowers 15. For example, both let held tracks into the public export. See the [original scores by session](results/summary_r1.md) and [individual test results](results/r1).

Final scores hide mistakes. In [Conceptor session 6](results/r1/C/s06.json) Claude implemented direct deletion before asking about related paths. The director backed out and Claude reverted it. Conceptor asked questions in seven sessions, more than any other setup. **All seven scored zero on two separate clarification checks** outside the 67. The tests expected a particular command name. [The log](results/r1/D/s06.json) and [OpenSpec](results/r1/O/s06.json) elicited a cleanup request but used a different name. A zero there can't tell you whether an agent asked.

## Did you change the scoring afterwards?

Yes. Both columns stay visible. The executable suite still returns the original scores. A [documentation check](scenario/hidden_tests/test_import.py) was supposed to reject instructions for a removed feature. The first review had already flagged removal notes. The revised test allowed them, but examined paragraphs separately. I checked the paragraphs it flagged in all seven snapshots. They were headings and link targets in `docs/reference/config.rst`, plus one paragraph in Spec Kit’s `docs/guides/advanced.rst` that explicitly says “there is no incremental import”. Conceptor deleted the section. The other six builds lost a point each. The adjusted column gives those six the point back. You can inspect their docs in the [finished patches](replay/README.md). Use the raw column if you disagree.

The [47-file fingerprint](scenario/README.md) covers the original prompts, tests, keys and reference materials. It matches the value in the pre-run plan. This lets you verify which files you have. It doesn't certify that every test measures the right thing. The check runner compares individual results, including failures.

## What do the other panels count?

**Explaining decisions.** We asked Opus [13 questions](scenario/ask_questions.md) per finished build, one fresh read-only chat per question. We pointed each chat at that setup's records. A single Sonnet judge [scored the behavior and the reason separately](results/r1/ask/judged.json) against the key. We hid labels and shuffled answers, but wording and filenames could disclose the tool. Conceptor got 12 behaviors and 13 reasons. Saved messages also got 13 reasons. The chart shows reasons. [Both scores](results/r1/ask/summary.md) and the [grading prompt](tools/ask.py) are available.

**Record size.** Whitespace-separated words in the final workflow Markdown, including quotes, examples, markup, plans and archived changes. The [counter](replay/recount.py) lists the paths. It excludes tool installations, chat outside those records and the app's user manual. The older “review words” measure missed commits and files. Neither measure tells us how much a human read. Superpowers left fewer words than Conceptor.

**Cost.** Sum of Claude Code's reported API estimates for coding calls, including continuations. We used a subscription. Simulated owner calls, later questions, judging, follow-ups and human time are outside the estimates. Prices describe those particular runs.

[Try a past change in your own project](../../TRY_IT.md). The strongest remaining question is how much of the work of finding distant consequences the owner can reliably hand over after months of changes.
