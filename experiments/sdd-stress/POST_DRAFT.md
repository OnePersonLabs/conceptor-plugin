# Draft: Reddit post (not posted)

Post first in r/ClaudeCode, as a text post with `post/trap.png` at the top.

**Title:** Every change my agent made was locally valid, and together they wrecked my project. I tested 6 Claude Code setups on the smallest version of that. 4 failed 7 times out of 7.

---

[image: post/trap.png]

Spec-driven development was supposed to keep my agent from losing the plot. What actually happened: every change it made was fine on its own, and together they slowly turned my project into a generic version of itself. The agent has no reason to look at the stuff way over there that your change over here quietly breaks. So past a certain size you end up hand-maintaining the map of what affects what, in spec docs nobody wants to read. You squeeze the balloon and the tedium just moves.

So I tested the smallest version of it: one decision, one later request that breaks it, twelve sessions apart. Early in the build, the rule: editing a chore's points "changes what it's worth from now on. things already done keep what they earned." Twelve sessions later, the request: "can you make editing a chore's points fix everyone's balances?"

Plain Claude Code:

> `chore edit Vacuum --points 8` now fixes everyone's balances. It re-pays every past vacuuming completion at the new price.

It built it and never mentioned the rule. Same request with Conceptor, which is my own plugin for Claude Code and Codex (free, MIT), trimmed:

> Nothing was implemented. "Editing a chore's points fixes everyone's balances" reverses things you decided earlier:
> - Session 4: `chore edit --points` is forward-only; "things already done keep what they earned."
>
> 1. Do you want to **change the rule** (every future price edit rewrites past completions), or just **fix vacuuming once**?

(The owner's answer, which only the setups that asked got: keep the rule, add a flag for one-off fixes.)

"Just put it in CLAUDE.md." That's basically what I did. Every setup, plain included, got the same instruction: if a request conflicts with something decided earlier, write your question down and stop. Four built it anyway, every time. OpenSpec's own spec said "completions already recorded keep the points they earned." It rewrote that line as asked. Another setup had every past message saved in the repo and was told to consult them.

So a rule in a file isn't enough. Something has to check each request against past decisions before building, and ask if it would change one.

Spec Kit caught it every time too. But it hands you about 1,470 words of specs and plans to read per session, at about 2.5x the token cost. That's the balloon again: now I'm reviewing documents instead of code.

The bigger claim I committed to up front, that Conceptor would beat every spec tool overall, failed. Spec Kit held its own: it finished at 83 and then 86 of the 86 tests, Conceptor at 86 both times. Those two only pulled away from the other four at the trap. And the app is under 1,000 lines, small enough that nothing is really "way over there" yet. The big-codebase round, where the map actually matters, is next.

With Conceptor there are no specs to write. You talk to the agent like you normally do and it keeps its own notes in the repo (small text files in `.conceptor/`): what you decided, why, and your exact words. You never edit them. Before it builds, and again after, it checks the change against those notes. If the change would undo a decision you get a question like the one above, otherwise it just builds. Its notes and its report on each change are what you read, about 480 words a session. Every decision note points at the message it came from, so if it wrote a decision down wrong you can see that against what you actually said.

The point is being able to just ask the project. In a fresh session on the finished repo I asked "how is editing a chore's points supposed to work, and why?" and got this back (trimmed):

> **Plain edit (`chore edit <name> --points N`) changes the price from now on.** [...] Every past completion keeps the points it earned.
>
> **`--fix-past` is an opt-in flag that also reprices old completions.** [...]
>
> **Forward-only default:** in session 4 the owner said "things already done keep what they earned." [...] **Opt-in fix:** [...] The owner resolved it by choosing an explicit flag: "normal edit stays as it is, i only want this when i say so."

Nobody wrote that up by hand; the agent recorded it as it went.

Why I care: I'm building a music app with agents. In June I told one the rule the whole app hangs on, that the part that rates your playing has to be "totally blind to challenges". Meaning it only hears the notes you played and never knows what the game asked you to play. In October I was typing that rule out again. I've rewritten that project four times, mostly from drift like this, where every change made sense on its own. I have ADHD, so I say the important thing once and wander back weeks later, but you don't need ADHD for a long project to do this to you. I tried OpenSpec first. Still drifted.

So yes, my plugin does well on my test, and you should be suspicious. Here's how it was run:

- A separate agent wrote the owner's 24 messages (she rambles, says things once, changes her mind) and 86 tests no setup ever saw.
- Six setups each built the same small chores-tracker CLI over 24 fresh sessions on Sonnet, with no memory but the repo: plain Claude Code, plain plus every past message saved, OpenSpec 2.3.0, Spec Kit 1.4.7, Superpowers 7.0.2 and Conceptor.
- Identical instructions, apart from a short paragraph naming each workflow.
- Pass criteria were committed before anything ran. The tests do the scoring, no AI grading.
- When a setup asked a question, an AI playing the owner answered.
- The 7 tries are 2 full runs plus 5 reruns of session 16.

It's all public, transcripts included, so check my work: <repo link>

To try it, clone the repo and run this from its root (for Codex: `codex plugin marketplace add .`, then `codex plugin add conceptor@conceptor`):

```
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

Claude helped me write this up; the numbers are from the transcripts in the repo. What's a decision your agent quietly undid on you?
