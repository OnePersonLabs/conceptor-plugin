# Conceptor: Just click this bait and thank me later.

I built [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin) so Claude Code and Codex can maintain my specs from our conversations and figure out what needs to change across the project when I change my mind.

I can ask a fresh agent how any feature is supposed to work and why, even when the code, tests and docs all agree on the same mistake.

The agent saves my words, decisions and reasoning in Markdown in the repo. It links related concepts and records what each requires of different parts of the software. It uses those links to find indirect effects, [rethink a faulty design from scratch](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/plugins/conceptor/skills/apply-change/SKILL.md) and work out what to keep, rewrite or delete.

We used Conceptor to [plan a 153-file refactor in my music app](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/evidence.md#can-the-agent-get-a-large-refactor-under-control). The plan for making a game optional included changing the save format so people could reopen performances without the game installed.

In a [simulated radio station](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/two-futures.md), Claude recorded who should see tracks on hold. Staff should see them. Listeners shouldn't. The staff export hid them because it fed the public website.

I tried two changes in fresh Codex sessions without mentioning holds.

* **Replace the export with live search.** Codex kept held tracks out of search until their holds expired.
* **Shut down the website.** Codex asked whether the export should show held tracks again. I hadn't mentioned the export either.

An agent with a plain decisions file also asked that question. In the [seven-way comparison](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md), Conceptor, Spec Kit and the decisions file all passed 67/67 checks after I corrected a scoring error. At estimated API rates, Conceptor cost about half as much as Spec Kit. The file cost less than either. One 15-session run per setup.

[Free, MIT](https://github.com/OnePersonLabs/conceptor-plugin) · [Try it on a change your agent previously screwed up](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md)
