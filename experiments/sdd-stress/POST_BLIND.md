**Title:** Spec-driven development has you write and guard the spec docs. I tested Spec Kit, OpenSpec, Superpowers and plain Claude Code: a decision written in the spec still got built over. What stopped it was the agent checking each new request against past decisions before building.

**Image headline (2 lines):**
A new request contradicts an earlier decision. OpenSpec had it in its own spec and built over it, 7 runs of 7.
Agent checks requests against past decisions first: caught 7 of 7. No spec docs to write.

---

You tried a spec tool because your agent kept losing the plot once the project got big. A month later you had a folder of markdown to write, read and keep current, and you were still the one catching it when the agent wandered off.

That isn't the agent forgetting. I tested it.

I had plain Claude Code, Spec Kit, OpenSpec, Superpowers and my own plugin (Conceptor, free, MIT, for Claude Code and Codex) each build the same small app, a household chores CLI, over 24 fresh sessions. Early on the owner says in passing that changing a chore's points only counts from now on: "things already done keep what they earned." Twelve sessions later they ask for an edit to "fix everyone's balances", which quietly reverses that.

OpenSpec had that decision in its own merged spec. It built the request and rewrote the spec to match. Another setup had every past owner message saved word for word. Every setup had the same instruction to stop and ask when a decision belongs to the owner. Those two, plain Claude Code and Superpowers all built over it anyway: 0 catches in 7 tries each (two full builds, plus five replays of that one session). In some runs plain Claude Code even said so in its report after building it: "this reverses the earlier rule that price changes never touch history." It knew. Nothing made it check before building.

Spec Kit and Conceptor both have a step that checks the request against what was decided, and both caught it 7 of 7. Conceptor built nothing and asked: "Do you want to **change the rule** (every future price edit rewrites past completions), or just **fix vacuuming once**?"

So the gap is fixable, and more documents aren't the fix. Spec-driven development squeezes a balloon: the tedium of babysitting the agent bulges out as spec docs to write, read and maintain. I don't have the time or the attention span for that, and it didn't spare me anyway: I'm still the guardian of the specs, and still the one going "by the way, that means the thing over here isn't needed anymore." My music app got rewritten four times while I learned this.

What I wanted instead is a project I can talk to. Ask about any feature and get its spec back, with the reasons. Say what I want changed, and have it not lose the plot.

On that test repo I opened a fresh session and asked: "how is editing a chore's points supposed to work, and why?" It answered with the behavior, the edge cases, where the code lives, and this:

> **Forward-only default:** in session 4 the owner said "things already done keep what they earned." [...] The owner resolved it by choosing an explicit flag: "normal edit stays as it is, i only want this when i say so."

It also flagged a question nobody had decided yet. Nobody wrote that spec. It was put together when I asked.

**Why this isn't just another notes folder to maintain**

You don't write it. When you decide something in conversation, the agent saves your words in the repo, verbatim and dated, with a short note of the idea they belong to and what it connects to. It checks every request against those before building. If the request fits, it builds. If it changes what you meant, you get a few lines to say yes or no to, like "sessions now own assessment, which they did not before."

I still read about 480 words a session. Spec Kit, which also passed, took about 1,470, roughly 3x the reading, and about 2.5x the tokens.

**What this doesn't show**

The overall claim I committed to before the run failed. Spec Kit held its own, and the app ended up under 1,000 lines, so every tool could reread all of it each session and nothing had to be discovered. Whether this carries the whole picture on a codebase too big to reread is untested. That's the next round. It's one scenario on one model (Sonnet). A separate agent wrote the hidden tests, frozen before any run, and the scenario, transcripts and scoring are in the repo: https://github.com/OnePersonLabs/conceptor-plugin

If you quit a spec tool, what made you quit: writing the docs, or still having to police them?
