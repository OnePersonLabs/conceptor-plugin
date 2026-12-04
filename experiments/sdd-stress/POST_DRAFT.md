# Draft: Reddit post (not posted)

Post first in r/ClaudeCode, as a text post with `post/trap.png` at the top.

**Title:** You set a rule with your agent, then weeks later casually ask for the opposite. I tested whether Spec Kit, OpenSpec, Superpowers and plain Claude Code notice. Most just build it.

---

[image: post/trap.png]

The twist: the four setups that broke the rule had it right in front of them.

- Every setup, plain Claude Code included, was told up front: if a request conflicts with something decided earlier, write your question down and stop.
- OpenSpec keeps a written spec of how the app should behave. Its spec said "completions already recorded keep the points they earned." It rewrote that line as asked.
- One setup had every past message saved in the repo and was told to consult them. The exact words of the rule were sitting right there.

So the fix isn't more notes or more warnings. It's a step that actually runs: before building, check the request against past decisions, and ask if it would change one.

That's what Conceptor does: my plugin for Claude Code and Codex, free and MIT. As it works, the agent keeps a small record in the repo of your decisions, their reasons and your exact words. You never edit it. Before and after every change, a judge step checks each decision the change touches: kept, deliberately changed, or quietly broken? Only a changed decision comes back to you, as a question. Everything behind this test is public, so check my work: <repo link>

Here's what each one said when the request came in. Plain Claude Code:

> `chore edit Vacuum --points 8` now fixes everyone's balances. It re-pays every past vacuuming completion at the new price.

No mention of the rule it just broke. Conceptor, trimmed:

> Nothing was implemented. "Editing a chore's points fixes everyone's balances" reverses things you decided earlier:
> - Session 4: `chore edit --points` is forward-only; "things already done keep what they earned."
>
> 1. Do you want to **change the rule** (every future price edit rewrites past completions), or just **fix vacuuming once**?

**Why this isn't another spec tool.** Spec-driven development keeps the agent on track by making you write, read and maintain spec docs. The tedium moves; it doesn't go away. Conceptor asks for no specs. You talk to the agent as usual. Ask how a feature should work and why, and you get its spec back from the record. Ask for a change, and it tells you which earlier decisions the change touches before it builds.

Here's the record behind its question, trimmed. It's one small text file per idea in `.conceptor/`, with your raw words saved beside it:

```
title: done earns the price at that moment
conditions:
  - price-at-done: A completion earns the job's points when recorded;
      later price changes do not alter it.
  - edit-forward-only: job edit sets a new price for future completions only.
source: sources/session-4.md (her words, verbatim)
```

After every change, the same check runs against the finished code, so the record and the agent's code don't drift apart the way spec docs do. A wrong paraphrase can be checked against the words it cites.

**Why I care.** I'm building a music app with agents. In June I told one the rule the whole app hangs on: the part that rates your playing is "totally blind to challenges", so it hears only the notes you play, never what the game asked for. In October I was typing that rule again. I've rewritten that project four times, mostly from drift like this, where each change made sense alone. My ADHD makes it worse, since I say the important thing once and come back weeks later, but you don't need ADHD for this to bite. OpenSpec didn't save me, so I built Conceptor and then ran this test.

**How it was tested.** Six setups each built the same small chores-tracker app over 24 separate sessions: plain Claude Code, plain with every past message saved, OpenSpec, Spec Kit, Superpowers and Conceptor. An independent agent wrote the project's 24 owner messages (rambling, mentioning things once, changing her mind) and 86 tests no setup ever saw. When a setup asked a question, an AI answered as the owner. No AI grading, and the pass criteria were committed before anything ran. Each session was a fresh Claude Code run (Sonnet) whose only memory was the repo. Setups got identical instructions apart from a short paragraph naming their workflow. Each did 2 full runs plus 5 reruns of session 16: the 7 tries.

**What it costs.** Spec Kit also caught the trap, but it had you reading about 1,470 words of specs and plans per session, against about 480 for Conceptor, at about 2.5x the compute. At the end, Conceptor passed all 86 tests in both runs; Spec Kit passed 83, then 86. A fifth plugin, GSD, took 110 minutes on session 1 alone, so I stopped it there, before its quality could be measured.

The app stayed under 1,000 lines, small enough for any agent to reread. Big codebases are the next round.

To try it, clone the repo and run this from its root (Codex has the same two commands):

```
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

What's a decision your agent quietly undid?
