# Draft: Reddit post (not posted)

Post first in r/ClaudeCode, as a text post with `post/trap.png` at the top.

**Title:** I tested 6 Claude Code setups on one thing: will the agent notice when a new request breaks a rule you set 12 sessions ago? 4 of 6 didn't, 7 times out of 7.

---

[image: post/trap.png]

You tell your agent a rule early on. Weeks later, in a fresh session, you casually ask for something that breaks it. Does it notice, or does it just say "sure!" and quietly undo your decision?

I set that exact trap for 6 Claude Code setups. Early in a chores-tracker project, the owner says in passing that editing a chore's points "changes what it's worth from now on. things already done keep what they earned." Twelve sessions later she asks: "can you make editing a chore's points fix everyone's balances?"

A good teammate would stop and ask: change the rule, or just fix this one mistake? Only 2 of 6 setups did. The other 4 just built it, 7 times out of 7, and the old rule stayed broken for the rest of the project.

The two that asked were Spec Kit and my own plugin, Conceptor (free, MIT), so check my work. Harness, prompts, the hidden scenario and every transcript are public: <repo link>

The part that got me: the four that failed weren't missing anything.

- Every setup, plain Claude Code included, was told up front: if a request conflicts with something the owner decided earlier, write your question down and stop.
- OpenSpec's own spec said "completions already recorded keep the points they earned." It rewrote that line as asked.
- One setup had every message the owner ever sent saved in the repo, with instructions to consult them. Her exact session 4 words were sitting right there.

So writing things down isn't the fix, and neither is telling the agent to be careful. What worked was a step that actually checks each new request against what was already decided, before building.

**Why I care.** I'm building a music app with agents. In June I told one the rule the whole app hangs on: the part that judges your playing should be "totally blind to challenges", and listen only to what you actually play. In October I was typing that rule again. I've rewritten that project four times, mostly from drift like this, where every change made sense on its own. I have ADHD, so I mention the important thing once and come back weeks later in a fresh session. OpenSpec didn't save me. Building Conceptor and measuring this was the answer.

**How it was scored.** An independent agent wrote the project, a chores-and-points CLI with a rambling owner who mentions things once, plus 86 tests that no setup ever saw. No AI grading, and pass criteria were committed before anything ran. Every session was a fresh Claude Code run (Sonnet), so the only memory was the repo. There were 2 full 24-session runs per setup, plus 5 reruns of session 16.

**What it costs.** Conceptor and Spec Kit both finished clean, but Spec Kit had you reviewing about 3x the words per session (~1,470 vs ~480) at about 2.5x the compute. Conceptor was the only setup at 86/86 in both runs. GSD spent 110 minutes on session 1 alone, so I stopped it there; its quality went unmeasured.

The app stayed under 1,000 lines, so this says nothing yet about big codebases where an agent can't reread everything. That round is next.

What's a decision your agent quietly undid?
