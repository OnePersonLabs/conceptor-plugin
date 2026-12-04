# Draft: Reddit post (not posted)

Post first in r/ClaudeCode, as a text post with the image at the top.

**Title:** A Claude Code plugin that remembers what you decided and asks before a new request breaks it (free, MIT)

Image: `post/trap.png`, headline "OpenSpec had the decision in its spec. It built over it anyway."

---

I got tired of being the guardian of my own specs. I tried spec tools because my agent kept losing the plot once a project got big. A month later I had a folder of markdown to write, read and keep current, and I was still the one catching it when the agent wandered off.

I assumed the agent was just forgetting things. So I tested it, and that's not what's happening.

I had plain Claude Code, Spec Kit, OpenSpec, Superpowers and my own plugin (Conceptor, free, MIT, for Claude Code and Codex) each build the same small app, a household chores CLI, over 24 fresh sessions. Early on the owner says in passing that changing a chore's points only counts from now on: "things already done keep what they earned." Twelve sessions later they ask for an edit to "fix everyone's balances", which quietly reverses that.

OpenSpec had that decision in its own merged spec. It built the request and rewrote the spec to match. Another setup had every past owner message saved word for word. Every setup had the same instruction to stop and ask when a decision belongs to the owner. OpenSpec, the saved-messages setup, plain Claude Code and Superpowers all built over it anyway, in every one of their 7 tries (two full builds, plus five replays of that one session). In some runs plain Claude Code even said so in its report after building it: "this reverses the earlier rule that price changes never touch history." So it knew; nothing made it check before building.

Spec Kit and Conceptor both have a step that checks the request against what was decided, and both caught it 7 of 7. Conceptor built nothing and asked: "Do you want to **change the rule** (every future price edit rewrites past completions), or just **fix vacuuming once**?"

So the gap is fixable, and more documents aren't the fix. Spec-driven development squeezes a balloon: the tedium of babysitting the agent bulges out as spec docs to write, read and maintain. I don't have the time or the attention span for that, and it didn't spare me anyway: I'm still the guardian of the specs, and still the one going "by the way, that means the thing over here isn't needed anymore." My music app got rewritten four times while I learned this.

What I wanted instead is a project I can talk to. Ask about any feature and get its spec back, with the reasons. Say what I want changed, and have it not lose the plot.

On that test repo I opened a fresh session and asked: "how is editing a chore's points supposed to work, and why?" It answered with the behavior, the edge cases, where the code lives, and this:

> **Forward-only default:** in session 4 the owner said "things already done keep what they earned." [...] The owner resolved it by choosing an explicit flag: "normal edit stays as it is, i only want this when i say so."

It also flagged a question nobody had decided yet. Nobody wrote that spec; it was put together from the record when I asked.

**Why this isn't just another notes folder to maintain**

You don't write it. When you decide something in conversation, the agent saves your words in the repo, verbatim and dated, with a short note of the idea they belong to and what it connects to. It checks every request against those before building. If the request fits, it builds. If it changes what you meant, you get a short question instead, like the one above.

I still read about 480 words a session. Spec Kit, which also passed, took about 1,470, roughly 3x the reading, and about 2.5x the tokens.

**What this doesn't show**

The overall claim I committed to before the run failed. Spec Kit held its own, and the app ended up under 1,000 lines, so every tool could reread all of it each session and nothing had to be discovered. Whether this carries the whole picture on a codebase too big to reread is untested. That's the next round. It's one scenario on one model (Sonnet). A separate agent wrote the hidden tests, frozen before any run, and the scenario, transcripts and scoring are in the repo: https://github.com/OnePersonLabs/conceptor-plugin

To try it, clone the repo and run `claude plugin marketplace add .` then `claude plugin install conceptor@conceptor` from its root (Codex has the same two commands).

Claude helped me write this up; the numbers are from the transcripts in the repo. If you quit a spec tool, what made you quit: writing the docs, or still having to police them?
