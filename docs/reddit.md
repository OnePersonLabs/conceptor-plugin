# Conceptor: Just click this bait and thank me later.

I built [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin) so Claude Code and Codex can maintain my specs from our conversations and figure out what needs to change across the project when I change my mind.

A fresh agent can recover how a feature is supposed to work even when the code, tests and docs all agree on the same mistake. It has my original words, the reasoning and links from each concept to the parts of the software that depend on it. The agent maintains that in Markdown in the repo. It can [rethink the design from scratch](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/plugins/conceptor/skills/apply-change/SKILL.md) and work out what to keep, rewrite or delete.

**Want evidence? I included all seven implementations and the original test suite.** You can run it without a model or API key.

[Re-run the tests on all seven finished apps](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress2/replay) · [Prompts, code, 105 session transcripts, scores and costs](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md)

I had Claude Code adapt beets, a 51,000-line music library manager, for a simulated radio station. Each setup got the same 15 requests and one run. A plain decisions file maintained by Claude tied Conceptor and Spec Kit on the final tests and cost less. The graph includes a scoring correction. The runner gives you the original scores.

**Inspect a refactor.** The importer skipped folders it had seen before, so it missed corrections to music files. The station director wanted that behavior gone. Claude spotted that crash recovery also skips folders and [asked whether to keep it](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s11.json). She did. I tested interrupted imports on both builds below. Both resumed.

[Conceptor diff](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/session-11-conceptor.diff) · [Decisions file diff](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/session-11-decisions-file.diff)

**Trace a change across sessions.** [Claude had recorded](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s10.json) why the librarian's export hid tracks on hold. It fed the public website.

I gave two fresh Codex sessions different requests. Neither mentioned holds.

* **Replace the export with live search.** Codex carried the restriction into search, including when holds expire.
* **Scrap the website.** Codex asked whether the export should show held tracks again. I hadn't mentioned the export either.

[Run both versions on the same four tracks](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/README.md#run-the-radio-station-follow-up). An agent with the decisions file also asked the second question. How often Conceptor saves you work over that simpler approach on a long project is still open.

[Free, MIT](https://github.com/OnePersonLabs/conceptor-plugin) · [Try a change your agent previously screwed up](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md)
