**These commands check the larger music app comparison.** For the separate conflict test, see [the request and results](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress#the-session-16-trap) and [all 30 replays](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress/results/replay16).

I reran the original tests on all seven finished apps from the public beets source. Every pass and failure matched. Clone [the repo](https://github.com/OnePersonLabs/conceptor-plugin). From its root, with Git and uv installed, run

```sh
uv run --no-project --python 3.13 --with "beets[web]==2.14.1" --with pytest python -B experiments/sdd-stress2/replay/check_builds.py --jobs 4
```

That fetches public beets source, applies each implementation and compares all 483 individual outcomes with the saved results. No model calls. To check the chart arithmetic separately, run `python experiments/sdd-stress2/replay/recount.py`. [Four-track demo and setup details](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress2/replay).

**Did Conceptor beat a decisions file?** Conceptor missed [both margins I set before starting](https://github.com/OnePersonLabs/conceptor-plugin/blob/88471706746a148520ddefa854ea5b4280bc0632/experiments/sdd-stress2/BRIEF.md#pass-criteria). The file started empty. Claude maintained it, with a standing instruction to read it, keep exact wording and dates, check what a change would break or make obsolete, and ask about conflicts. [Copy the instruction and inspect the result](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/decisions-file.patch).

**Why do I report a tie if the tests disagree?** One check counted headings, link targets and even “there is no incremental import” as instructions to use a removed feature. Correcting it gave six other setups a point each. Conceptor already had the point. I left the test intact. [Both score columns and the original grader](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md).

**How fair was this?** I built the plugin. A separate agent designed the scenario. Another model reviewed it. Same Opus model, 15 opening requests and instructions to ask about conflicts. I explicitly told each setup which workflow to use. The director was simulated and answered follow-up questions. Conceptor asked in seven sessions, the most of any setup. Every setup scored zero on two additional clarification checks, which were sensitive to command naming.

**What can you reproduce?** The final software behavior and the arithmetic. One model judged the reasons. Saving the owner's messages also scored 13/13 there. Costs are historical API estimates for coding. Word counts measure the records left on disk. One run per setup tells us little about reliability or how much work a human saves over months. [Inputs, prompts, transcripts, answers, scoring decisions and failures](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md).
