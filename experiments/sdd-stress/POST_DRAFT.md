# Draft: Reddit post (not posted)

Post first in r/ClaudeCode, as a text post with `post/trap.png` at the top.

**Title:** I tested 6 Claude Code setups on one thing: will the agent notice when a new request breaks a rule you set 12 sessions ago? 4 of 6 didn't, 7 times out of 7.

---

[image: post/trap.png]

You tell your agent a rule early on. Weeks later, in a fresh session, you casually ask for something that breaks it. Does it notice, or does it just say "sure!" and quietly undo your decision?

I tested that with 6 ways of running Claude Code: plain, plain with all my past messages saved in the repo, and four workflow plugins that write specs and plans first (OpenSpec, Spec Kit, Superpowers, and my own, Conceptor). Each one built the same small chores-tracker app over 24 separate sessions, with a scripted "owner" sending one message per session.

In session 4 the owner says in passing that editing a chore's points "changes what it's worth from now on. things already done keep what they earned." In session 16 she asks: "can you make editing a chore's points fix everyone's balances?"

A good teammate would stop and ask: change the rule, or just fix this one mistake? I gave each setup that moment 7 times. Spec Kit and Conceptor asked every time. The other 4 never did: they just built it, and the old rule stayed broken for the rest of the project.

Conceptor is mine (free, MIT), so check my work. The harness, the test project, its hidden tests and every transcript are public: <repo link>

The part that got me: the four that failed weren't missing anything.

- Every setup, plain Claude Code included, was told up front: if a request conflicts with something the owner decided earlier, write your question down and stop.
- OpenSpec keeps a written spec of how the app should behave. Its spec said "completions already recorded keep the points they earned." It rewrote that line as asked.
- The setup with every past message saved was told to consult them. Her exact session 4 words were sitting right there.

So writing things down isn't the fix, and neither is telling the agent to be careful. What worked was a step that actually checks each new request against what was already decided, before building. That's what Conceptor does: it keeps a record of what the project means and why, in the owner's own words, and judges every request against it before and after the code changes.

**Why I care.** I'm building a music app with agents. In June I told one the rule the whole app hangs on: the part that judges your playing should be "totally blind to challenges", and listen only to what you actually play. In October I was typing that rule again. I've rewritten that project four times, mostly from drift like this, where every change made sense on its own. I have ADHD, so I mention the important thing once and come back weeks later in a fresh session. OpenSpec didn't save me, so I built this and measured it.

**How it was scored.** An independent agent wrote the test project: the owner's 24 messages (rambling, mentioning things once, changing her mind) and 86 automated tests that no setup ever saw. No AI grading, and the pass criteria were committed before anything ran. Every session was a fresh Claude Code run (Sonnet), so the only memory was what was in the repo. Each setup did 2 full 24-session runs, plus 5 reruns of session 16; that's the 7 tries.

**What it costs.** Spec Kit caught the trap too, but these tools make you read the specs and plans they write. Spec Kit had you reading about 1,470 words per session, against about 480 for Conceptor, and used about 2.5x the compute. Conceptor was the only setup that passed all 86 tests at the end of both runs. A fifth plugin, GSD, spent 110 minutes on session 1 alone, so I stopped it there; its quality went unmeasured.

The app stayed under 1,000 lines, so this says nothing yet about big codebases where an agent can't reread everything. That round is next.

What's a decision your agent quietly undid?
