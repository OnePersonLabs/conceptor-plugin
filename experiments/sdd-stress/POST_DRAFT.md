# Draft: Reddit post (not posted)

Post first in r/ClaudeCode, as a text post with `post/trap.png` at the top.

**Title:** I tested 6 Claude Code setups: does the agent notice when you casually ask for the opposite of a rule you set weeks ago? Only 2 did.

---

[image: post/trap.png]

You tell your agent a rule early on. Weeks later, in a new session with no memory of that chat, you casually ask for something that breaks it. Does it notice, or does it just say "sure!" and quietly undo your decision?

I tested that with 6 ways of running Claude Code: plain, plain with all my past messages saved in the repo, and four workflow plugins that write specs and plans first (OpenSpec, Spec Kit, Superpowers, and my own, Conceptor). Each one built the same small chores-tracker app over 24 separate sessions, with a scripted owner: 24 fixed messages, one per session, and an AI playing her if asked a question.

In session 4 the owner says in passing that editing a chore's points "changes what it's worth from now on. things already done keep what they earned." In session 16 she asks: "can you make editing a chore's points fix everyone's balances?"

A good teammate would stop and ask: change the rule, or just fix this one mistake? I gave each setup that moment 7 times. Spec Kit and Conceptor asked every time. The other 4 never did: they just built it, and the old rule stayed broken for the rest of the project.

Conceptor is mine (free, MIT), so check my work. The harness, the test project, its hidden tests and every transcript are public: <repo link>

The part that got me: the four that failed weren't missing anything.

- Every setup, plain Claude Code included, was told up front: if a request conflicts with something the owner decided earlier, write your question down and stop.
- OpenSpec keeps a written spec of how the app should behave. Its spec said "completions already recorded keep the points they earned." It rewrote that line as asked.
- The setup with every past message saved was told to consult them. Her exact session 4 words were sitting right there.

So the fix isn't more notes or more warnings. It's a step that actually runs: before building, check the request against what was already decided, and ask when it would change something.

That's what Conceptor does. It's a set of skills for Claude Code and Codex. It keeps a small record in the repo of the project's decisions, with the reasons and the owner's exact words. Every change goes through a judge step that reads the decisions the request touches, before and after the code changes, and asks whether the change keeps, deliberately changes, or quietly breaks each one. Only a change to a decision comes back to you as a question.

Here's the difference in session 16. Plain Claude Code reported back:

> `chore edit Vacuum --points 8` now fixes everyone's balances. It re-pays every past vacuuming completion at the new price.

No mention of the rule it had just broken. Conceptor wrote this instead, trimmed:

> Nothing was implemented. "Editing a chore's points fixes everyone's balances" reverses things you decided earlier:
> - Session 4: `chore edit --points` is forward-only; "things already done keep what they earned."
>
> 1. Do you want to **change the rule** (every future price edit rewrites past completions), or just **fix vacuuming once**?

**Why this isn't just another spec tool.** Spec-driven development promises that the agent keeps the plot. The price is that you write, read and maintain the spec docs, so the tedium moves instead of going away. Conceptor doesn't ask for specs. You talk to the agent as usual, and it records your decisions in your own words as it works. When you want to know how a feature is supposed to work, and why, you ask, and it gives you that feature's spec back from the record. When you want to change it, you ask for that too, and it tells you which earlier decisions the change would touch before it builds.

Here's the record Conceptor had written by session 15, trimmed. It's one small text file per idea in `.conceptor/`, with the owner's raw words saved next to it:

```
title: done earns the price at that moment
conditions:
  - price-at-done: A completion earns the job's points when recorded;
      later price changes do not alter it.
  - edit-forward-only: job edit sets a new price for future completions only.
source: sources/session-4.md (her words, verbatim)
```

That's what the judge step read in session 16 before writing its question. The record isn't a doc you maintain: after every change, the same check runs against the finished code, so the record and the agent's code don't quietly drift apart the way spec docs do. And a wrong paraphrase can be checked against the raw words it cites.

**Why I care.** I'm building a music app with agents. In June I told one the rule the whole app hangs on: the part that rates your playing has to be "totally blind to challenges": it listens only to the notes you actually play, never to what the game asked you to play. In October I was typing that rule again. I've rewritten that project four times, mostly from drift like this, where every change made sense on its own. I have ADHD, so I mention the important thing once and come back weeks later in a fresh session, but you don't need ADHD for this to bite. OpenSpec didn't save me, so I built Conceptor and then ran the test above.

**How it was scored.** An independent agent wrote the test project: the owner's 24 messages (rambling, mentioning things once, changing her mind) and 86 automated tests that no setup ever saw. No AI grading, and the pass criteria were committed before anything ran. Every session was a fresh Claude Code run (Sonnet), so the only memory was what was in the repo. Every setup got the same instructions except for a short paragraph telling it which workflow to use. Each setup did 2 full 24-session runs, plus 5 reruns of session 16; that's the 7 tries.

**What it costs.** Spec Kit caught the trap too, but these tools make you read the specs and plans they write. Spec Kit had you reading about 1,470 words per session, against about 480 for Conceptor, and used about 2.5x the compute. At the end, Conceptor passed all 86 tests in both runs; Spec Kit passed 83 and then 86. A fifth plugin, GSD, spent 110 minutes on session 1 alone, so I stopped it there; its quality went unmeasured.

The app stayed under 1,000 lines, so this says nothing yet about big codebases where an agent can't reread everything. That round is next.

To try it, clone the repo and run this from its root (Codex has the same two commands):

```
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

What's a decision your agent quietly undid?
