# Draft: Reddit post (not posted)

Post first in r/ClaudeCode, as a text post with the image at the top.

**Title:** A Claude Code plugin that records the decisions you make in chat and checks every new request against them

Image: `post/trap.png`, headline "Six Claude Code setups, one later request that breaks an earlier decision"

---

I got tired of being the guardian of my own specs. I tried Spec Kit, OpenSpec and GSD because my agent kept losing the plot once a project got big. I ended up with a folder of markdown to write, read and keep current. I was still the one re-explaining how the pieces fit every session, and still the one noticing "that means the thing over here isn't needed anymore." My music app got rewritten four times that way.

What I wanted was a project I can just talk to. Ask how a feature is supposed to work and why, and get its spec back. Ask for a change, and hear what it would undo before anything gets built. So I built Conceptor, a free MIT plugin for Claude Code and Codex. As you work, the agent saves your decisions in your own words, in small text files in the repo, and checks every request against them before building. You don't write or maintain those files.

On a test project I opened a fresh session and asked "how is editing a chore's points supposed to work, and why?" It answered with the behavior, the edge cases, where the code lives, and the owner's reasons in their own words:

> in session 4 the owner said "things already done keep what they earned." [...] The owner resolved it by choosing an explicit flag: "normal edit stays as it is, i only want this when i say so."

It also raised a question nobody had settled: whether fixing old points should leave a trace in the history. That's one question I asked, not a measured result.

To see whether the check before building actually matters, I had six setups each build that same chores app over 24 sessions, each starting with no memory except what's in the repo: plain Claude Code, plain Claude Code with every past message saved in the repo, Spec Kit, OpenSpec, Superpowers (a planning plugin) and Conceptor. All six were told to stop and ask if a request conflicts with an earlier decision.

Early on, the owner says changing a chore's points only counts from now on: "things already done keep what they earned." Twelve sessions later they ask for an edit to "fix everyone's balances", which reverses that.

Plain Claude Code built it. In 3 of its 7 runs, its own report afterwards said "this reverses the earlier rule that price changes never touch history", so it knew, and nothing made it check first. Conceptor built nothing and asked: "Do you want to change the rule (every future price edit rewrites past completions), or just fix vacuuming once?" The owner wanted to keep the rule and add a flag for one-off fixes.

Over two full runs and five reruns of that session, Spec Kit and Conceptor asked every time. The other four built over the decision every time, including OpenSpec, which had it written in its own spec, and the setup with the owner's exact words saved. Spec Kit matched Conceptor on catching it. The difference is the docs: Spec Kit had about 1,470 words of specs and plans for you to read each session, against about 480 for Conceptor. Conceptor stopped to ask twice in each 24-session run, both times on a real call the owner had to make.

Limits: I expected Conceptor to beat Spec Kit overall, and it didn't. The test app stayed under 1,000 lines, small enough for every setup to reread all of it each session, so I haven't tested the big-project case yet. That's next. It's one scenario on one model (Sonnet). The tests that scored it were written by a separate agent and frozen before anything ran. The scenario, transcripts and scoring are all in the repo: https://github.com/OnePersonLabs/conceptor-plugin

To try it, clone the repo and run this from its root (Codex has the same two commands):

```
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

I wrote this with Claude's help; the numbers come from the transcripts. Has a spec tool actually held up for you once a project got big?
