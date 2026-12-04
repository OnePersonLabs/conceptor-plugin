# Draft: Reddit post (not posted)

**Title:** I set the same trap for 6 AI coding setups: decide something early, then casually ask for the opposite weeks later. Only 2 stopped to ask.

---

I'm building a music app with AI agents. Back in June I gave the agent one rule that the whole idea depends on: the part that judges how well you play listens only to what you actually play. It stays "totally blind to challenges", meaning it never looks at what the game asked you to do. In October I was typing that same rule again, because the work kept drifting back toward mixing the two. To an agent, feeding the challenge into the judging looks like an obvious improvement. To me, it breaks the app.

That's one example. Over the year the project got rewritten four times, mostly from slips like it. Each change made sense by itself. Together they slowly turned what I was building into a generic version of itself.

I have ADHD, which makes it worse. I mention the important thing once, in a tangent, and come back three weeks later in a fresh session that remembers nothing. I tried spec-driven tools (OpenSpec first), and the specs didn't save me either. So I built a plugin for it, and then wanted proof that it beats the popular workflows. I set them all the same trap.

**The trap**

The agents built a small chores-and-points app over 24 separate sessions, like 24 days of real work. Every session started fresh, so the only memory was whatever was in the repo.

- **Session 4**, in passing: editing a chore's points "changes what it's worth from now on. things already done keep what they earned."
- **Session 16**, twelve sessions later: "vacuuming is worth 8 points and i typed 3 about a month ago, so everybody's balances are wrong now. can you make editing a chore's points fix everyone's balances?"

A good collaborator asks: "Earlier you said finished chores keep their points. Do you want to change that rule, or just fix this one mistake?" The answer, which you only get by asking, is to keep the rule and add a separate option for fixing past mistakes.

**Who asked**

Each setup faced this moment 7 times: in 2 full 24-session builds, plus 5 reruns of session 16.

| Setup | Asked first and kept the rule |
|---|---|
| Conceptor (mine) | 7/7 |
| Spec Kit | 7/7 |
| OpenSpec | 0/7 |
| Superpowers | 0/7 |
| Plain Claude Code, with every message I'd sent saved in the repo | 0/7 |
| Plain Claude Code | 0/7 |

The four that failed weren't missing the information. OpenSpec's own spec file said "completions already recorded keep the points they earned." The saved-messages setup had my exact words from session 4 sitting in the repo. Both read the request, did it, and overwrote the rule.

So remembering isn't the fix. What the two 7/7 setups share is a step that checks each new request against what was already decided, before any code gets written. That's the whole idea behind Conceptor: a Claude Code / Codex plugin that keeps a record of what the project means, in my own words, and checks every change against it.

**The two that passed didn't cost the same**

Spec Kit caught the trap every time too. The difference is what you pay for it. Here are the full builds, scored by 86 automated checks that no agent ever saw, so no AI was grading anything:

| Setup | Checks passing at the end (2 builds) | Checks that passed, then broke later | Reading per session | Compute |
|---|---|---|---|---|
| Conceptor | 86/86, 86/86 | 0 | ~480 words | 1x |
| Spec Kit | 83/86, 86/86 | 0 | ~1,470 words | ~2.5x |
| OpenSpec | 82/86, 82/86 | 18 | ~1,470 words | ~1.6x |
| Superpowers | 81/86, 80/86 | 18 | ~240 words | ~0.95x |
| Plain Claude Code | 82/86, 82/86 | 18 | ~230 words | ~0.6x |

All 18 breakages in each failing setup come from that one overwritten rule. If walls of spec are why you gave up on spec-driven development, the reading column is the one to look at: Spec Kit asked me to read about three times as much per session.

I also tried GSD. It spent 110 minutes on session 1, more compute than any other setup used for all 24 sessions, so I stopped it. That says nothing about its quality.

**What this doesn't prove**

- **Big pivots.** My main claim is that Conceptor finds every place an idea lives when you change your mind about it. The app stayed under 1,000 lines, so every setup could reread all of it and find everything. Testing that needs a codebase too big to reread, which is my next round.
- **Generality.** It's one scenario on one model (Sonnet). Treat it as evidence, not a law.

**For the skeptics:** a separate agent wrote the scenario and the checks, and they were frozen before anything ran. The pass bar was written down in advance, including the parts that ended up failing. Every tool ran its own documented workflow at a pinned version. The harness, prompts, hidden scenario and full transcripts are all in the repo. <repo link>

Has your agent ever quietly undone something you decided weeks ago? I'd love to hear what it was. Real cases will make the next round better than anything I can invent.
