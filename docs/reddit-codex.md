# I built Conceptor so Codex and Claude Code can reconstruct what your software ought to be, even when the code, tests and docs all agree on the same mistake

*Look, I spent 30+ hours getting the evidence together and working on this post because, much to my own astonishment, this thing actually solved some of the biggest problems I was having building large projects with coding agents.*

*Since it works with Claude Code too, I posted it in r/ClaudeCode. It went straight to zero without a word of criticism. I really don't mind if it gets buried, but would you do me a kindness and at least read through it before sending it to the void?*

*I'm not here to write elegant Reddit posts. I'm trying to get this thing in front of the people who'll go “oh shit, does that really work?” and then “omfg it does, my life just got tangibly better, yay.”*

*So I did my best to explain it below. Honestly it would've taken a fraction of the time if I'd just written the damn post by hand, but whatever.*

**[Conceptor](https://github.com/OnePersonLabs/conceptor-plugin) gives a fresh coding agent a way to reconstruct what your software ought to be, independently of what it's become.**

It can [rethink the design from scratch](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/plugins/conceptor/skills/apply-change/SKILL.md) with months of hindsight, then rebuild just the parts of your existing project that need it.

Say your agent misunderstands you once, writes the code, tests it and documents it. Tomorrow's agent has three sources confirming the mistake. Good luck getting it to delete the entire subsystem whose tests it's been fixing for three days.

With Conceptor, **the ideas you develop in conversation are the project. The code is one implementation of those ideas.**

As you work, Codex or Claude Code records how the ideas fit together, why you made each call and where the software depends on it. A fresh agent can follow those connections to consequences you never mentioned. The record lives in your repo in plain Markdown and includes your original words.

One thing I learned building this with Claude Code was that an agent could find the right record and still skip reading what I'd actually said. I [changed the review skill](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/plugins/conceptor/skills/judge-change/SKILL.md) to check the original wording when a decision hinges on it.

**[I brought receipts.](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress2/replay)** You can run the tests on all seven implementations in the graph without a model or API key.

I had Claude adapt beets, a 51,000-line music library manager, for a simulated radio station. Songs on hold are visible to staff. The librarian's export hides them because [it feeds the public website](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s10.json).

I gave two fresh Codex sessions different requests. Neither mentioned holds.

* **Replace the export with live search.** Codex deleted the export and carried the restriction into search, including when holds expire.
* **Scrap the website.** Codex asked whether the librarian could have those songs back in the export. I hadn't even mentioned the export. I said yes. She got them back.

[Run both versions on the same four tracks](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/README.md#run-the-radio-station-follow-up) · [Read the requests, replies and controls](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/two-futures.md)

**Would a decisions file do the job?** An agent with one also asked that second question. In the comparison, a plain file Claude maintained tied Conceptor and Spec Kit on the corrected final scores and cost less. Whether Conceptor saves work over that on longer projects is still open.

I ran each setup once through the same 15 requests. [Prompts, code, 105 session transcripts, costs and the scoring correction](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md).

Compare the importer refactor with [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/session-11-conceptor.diff) and [the decisions file](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/session-11-decisions-file.diff). Both stopped skipping previously imported folders and still resumed interrupted imports in my tests.

[Free, MIT](https://github.com/OnePersonLabs/conceptor-plugin) · [Try a change your agent previously screwed up](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md)
