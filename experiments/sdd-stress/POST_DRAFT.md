# Draft: Reddit post (not posted)

Post first in r/ClaudeCode, as a text post with `post/trap.png` at the top.

**Title:** In June I told my agent the one rule my app hangs on. In October I was typing it out again. So I tested 6 Claude Code setups on one decision: 4 undid it every time, including a spec tool with the rule in its own spec.

---

[image: post/trap.png]

In June I told my agent the rule my whole app hangs on. It's a music practice app, and the part that rates your playing only hears the notes you played. It never gets told what the game asked you to play, so it can't fake a good score by checking you against the answer. In October I was typing that rule out again. Nothing was broken and the change looked sensible. That's how I've ended up rewriting this app four times. Never one bad commit, just a hard idea quietly swapped for an easier one while I wasn't watching every step.

Spec-driven development was supposed to fix that. I don't have the time or the attention span to write formal spec docs, and when I wrote them anyway it didn't even work. I ended up as the guardian of the specs, checking they still said what I meant. And I was still the one carrying the whole picture. Drop the design system, and somebody has to notice that the CSS it justified isn't needed anymore. Change how one thing works, and somebody has to notice the other part that only made sense because of it. The agent doesn't connect those, so I have to. Squeeze the balloon in one place and it bulges in another: the babysitting didn't go away, it moved from code to documents.

Four rewrites don't fit in a post, so I tested the smallest version of it: one decision, then a later request that breaks it. Early in the build, the rule: editing a chore's points "changes what it's worth from now on. things already done keep what they earned." Twelve sessions later, the request: "can you make editing a chore's points fix everyone's balances?"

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

The bigger claim I committed to up front, that Conceptor would beat every spec tool overall, failed. Spec Kit held its own: it finished at 83 and then 86 of the 86 tests, Conceptor at 86 both times. Those two only pulled away from the other four at the trap. And the app is under 1,000 lines, small enough that a fresh session can reread all of it, so this only proves the small, direct case: noticing a request that undoes a decision. Whether it can carry the whole picture on a codebase too big to reread, the "that thing over there isn't needed anymore" part, is the next round.

With Conceptor there are no specs to write. You talk to the agent like you normally do and it keeps its own notes in the repo (small text files in `.conceptor/`): what you decided, why, and your exact words. You never edit them. Before it builds, and again after, it checks the change against those notes. If the change would undo a decision you get a question like the one above, otherwise it just builds. Its notes and its report on each change are what you read, about 480 words a session. Every decision note points at the message it came from, so if it wrote a decision down wrong you can see that against what you actually said.

The point is being able to just ask the project. In a fresh session on the finished repo I asked "how is editing a chore's points supposed to work, and why?" and got this back (trimmed):

> **Plain edit (`chore edit <name> --points N`) changes the price from now on.** [...] Every past completion keeps the points it earned.
>
> **`--fix-past` is an opt-in flag that also reprices old completions.** [...]
>
> **Forward-only default:** in session 4 the owner said "things already done keep what they earned." [...] **Opt-in fix:** [...] The owner resolved it by choosing an explicit flag: "normal edit stays as it is, i only want this when i say so."

Nobody wrote that up by hand; the agent recorded it as it went.

About that music app rule: my actual words in June were that the rating part has to be "totally blind to challenges". The four rewrites were mostly drift like that, where every change made sense on its own. I have ADHD, so I say the important thing once and wander back weeks later, but you don't need ADHD for a long project to do this to you. I tried OpenSpec first. Still drifted.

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
