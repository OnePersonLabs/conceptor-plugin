# I built Conceptor so Claude Code and Codex can reconstruct what your software ought to be, even when the code, tests and docs all agree on the same mistake

*I know, another set of Claude skills. Bear with me a sec. I burned the shit out of my usage limits so you can [read all 105 sessions, prompts and code](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md) and [test all seven builds yourself](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress2/replay) without using any of yours.*

*I'm trying to reach the people building something they have to figure out as they go. I love that part. What got old was having to babysit every damn commit or go digging through months of chat logs to reconstruct what we'd figured out.*

*I'm giving this away because it worked astonishingly well for me. To my fellow ADHD people who got into spec-driven development and thought “well shit, that wasn't what I was hoping for,” maybe this is it.*

Say your agent misunderstands you once, writes the code, tests it and documents it. Tomorrow's agent has three sources confirming the mistake. Good luck getting it to delete the entire subsystem whose tests it's been fixing for three days.

With [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin), **the ideas you work out together are the project. The code is one implementation of those ideas.**

As you work, Codex or Claude Code keeps a record in your repo of how those ideas fit together, why you made each call and where the software depends on it. It's plain Markdown. It includes your original words.

So six months in, you can ask a fresh agent how it would design the thing from scratch, knowing everything you know now. It can [work out what to keep, replace or delete](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/plugins/conceptor/skills/apply-change/SKILL.md) across the whole project and make just those changes.

**Here's one you can actually run.**

I had Claude adapt beets, a 51,000-line music library manager, for a simulated radio station. Staff can see songs on hold. The librarian's export hides them because [it feeds the public website](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s10.json).

I gave two fresh Codex sessions different requests. Neither mentioned holds or told Codex to use Conceptor.

* **Replace the export with live search.** Codex deleted the export and carried the restriction into search, including when holds expire.
* **Scrap the website.** Codex asked whether the librarian could have those songs back in the export. I hadn't even mentioned the export. I said yes. She got them back.

[Run both versions on the same four tracks](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/README.md#run-the-radio-station-follow-up) · [Read the requests, replies and controls](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/two-futures.md)

**Would a decisions file do the job?** An agent with one also asked that second question.

The graph covers the earlier Claude comparison. I ran seven setups through the same 15 requests, once each. A plain file Claude maintained tied Conceptor and Spec Kit on the [corrected final product checks](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md) and cost less. Whether Conceptor saves work over that on longer projects is still open.

You can compare how [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/session-11-conceptor.diff) and [the decisions file](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/replay/session-11-decisions-file.diff) handled the same importer refactor. Both stopped skipping previously imported folders and still resumed interrupted imports in my tests.

[Free, MIT, five skills](https://github.com/OnePersonLabs/conceptor-plugin) · [Try a change your agent previously screwed up](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md)
