# Draft: Reddit post (not posted)

Post first in r/ClaudeCode, as a text post with the image at the top.

**Title:** A Claude Code plugin that keeps track of your project's decisions without spec docs, tested against Spec Kit, OpenSpec and Superpowers

Image: `post/trap.png`, headline "A later request breaks an earlier decision. Which setups noticed?"

---

I got tired of being the guardian of my own specs. I tried spec tools (Spec Kit, OpenSpec, GSD) because my agent kept losing the plot once a project got big. A month later I had a folder of markdown to write, read and keep current, and I was still the one catching it when the agent wandered off.

I assumed the agent was just forgetting things. So I tested it, and that's not what's happening.

One example from the test. An agent builds a household chores app over 24 fresh sessions. Early on the owner says in passing that changing a chore's points only counts from now on: "things already done keep what they earned." Twelve sessions later they ask for an edit to "fix everyone's balances", which quietly reverses that.

Plain Claude Code built it. In some runs its own report then said: "this reverses the earlier rule that price changes never touch history." So it knew, and nothing made it check before building.

Conceptor, my plugin (free, MIT, for Claude Code and Codex), built nothing and asked: "Do you want to **change the rule** (every future price edit rewrites past completions), or just **fix vacuuming once**?" The owner wanted to keep the rule and add a flag for one-off fixes, which only the setups that asked ever found out.

I ran six setups through the same 24 sessions: plain Claude Code, plain with every past message saved in the repo, OpenSpec, Spec Kit, Superpowers and Conceptor. Each one got that moment 7 times (two full builds, plus five replays of that one session). Spec Kit and Conceptor asked every time. The other four built over it every time, including OpenSpec, which had the decision written in its own spec, and the setup with the owner's exact words saved. Every setup had been told to stop and ask when a request conflicts with an earlier decision.

Saving your words isn't what made the difference, since the saved-messages setup had them too. Checking each request against them before building is. Spec Kit does that as well, but it hands you about 1,470 words of specs and plans to read per session, at about 2.5x the tokens. Conceptor came in around 480. I don't have the time or attention span for the spec-doc version, and it didn't spare me anyway: I was still the guardian of the specs, and still the one going "by the way, that means the thing over here isn't needed anymore." My music app got rewritten four times before I figured that out.

Does it nag? In each 24-session run it stopped to ask twice, and both times it was a real call the owner had to make.

What I actually wanted is a project I can talk to. On that test repo I opened a fresh session and asked "how is editing a chore's points supposed to work, and why?" It answered with the behavior, the edge cases, where the code lives, and this:

> **Forward-only default:** in session 4 the owner said "things already done keep what they earned." [...] The owner resolved it by choosing an explicit flag: "normal edit stays as it is, i only want this when i say so."

It also flagged a question nobody had decided yet. Nobody wrote that spec; it was put together from the record when I asked.

You don't write the record either. When you decide something in conversation, the agent saves your words in the repo, verbatim and dated, with a short note on what they apply to. If a request fits, it builds. If it would change something you decided, you get a question like the one above.

The limits. The bigger claim I committed to before the run, that Conceptor would beat every spec tool overall, failed: Spec Kit held its own. The app stayed under 1,000 lines, so every tool could reread all of it each session, and a codebase too big to reread is the next round. It's one scenario on one model (Sonnet). A separate agent wrote the hidden tests, frozen before any run, and the scenario, transcripts and scoring are in the repo: https://github.com/OnePersonLabs/conceptor-plugin

To try it, clone the repo and run `claude plugin marketplace add .` then `claude plugin install conceptor@conceptor` from its root (Codex has the same two commands).

Claude helped me write this up; the numbers are from the transcripts in the repo. If you quit a spec tool, what made you quit: writing the docs, or still having to police them?
