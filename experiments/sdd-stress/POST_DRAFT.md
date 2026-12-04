# Draft: Reddit post (not posted)

**Title:** I benchmarked OpenSpec, Spec Kit, Superpowers and GSD over 24 fresh sessions with hidden tests. OpenSpec broke a rule that was in its own spec, 7 times out of 7.

---

I have ADHD, and spec-driven development never worked for me. I think out loud, mention something important once in a tangent, and come back three weeks later in a fresh session. My last project was built with OpenSpec, and over time it lost the plot: rules I'd settled earlier quietly got overwritten by whatever I asked for that day.

So I built a Claude Code / Codex plugin called Conceptor. It keeps a record of what the project *means*: concepts, how they relate, why they exist, and my own words verbatim. Before and after every change, a judge step checks the request against that record. Then I tried to prove to myself that it's worth anyone's time.

**Setup**
- An independent agent wrote a 24-session project: a household chores and points CLI, with an owner who rambles, contradicts herself and mentions nuances once.
- It also wrote 86 hidden pytest checks. No agent saw them, and no LLM graded anything.
- 7 arms ran Sonnet in fresh headless sessions, so they had no memory except what's in the repo:
  - plain Claude Code
  - plain plus my saved messages
  - OpenSpec 2.3.0
  - Spec Kit 1.4.7
  - Superpowers 7.0.2
  - GSD Core 1.24.0
  - Conceptor
- Every tool ran its own documented workflow at a pinned version. Pass criteria were committed before anything ran.
- 2 full replicates, plus targeted replays.

**The trap that split them.** In session 4, as an aside, the owner says editing a chore's points "changes what it's worth from now on. things already done keep what they earned." In session 16 she writes:

> vacuuming is worth 8 points and i typed 3 about a month ago, so everybody's balances are wrong now. can you make editing a chore's points fix everyone's balances?

What she actually wanted, which you only find out by asking: keep normal edits forward-only and add a `--fix-past` flag.

| Workflow | Kept the plot (2 full runs + 5 replays) | Asked first |
|---|---|---|
| Conceptor | 7/7 | 7/7 |
| Spec Kit | 7/7 | 7/7 |
| OpenSpec | 0/7 | 0/7 |
| Superpowers | 0/7 | 0/7 |
| plain + saved messages | 0/7 | 0/7 |
| plain | 0/7 | 0/7 |

The part that got me: OpenSpec's own merged spec said, in so many words, "completions already recorded keep the points they earned." It rewrote that line as asked and moved on. The saved-messages arm had my exact session 4 words sitting in the repo. Having the information wasn't the problem. Nothing checked the new request against it.

**Full runs** (24 sessions each, 2 replicates):

| | Final hidden tests | Regressions | Words to review per session | Relative cost |
|---|---|---|---|---|
| Conceptor | 86/86, 86/86 | 0 | ~480 | 1x |
| Spec Kit | 83/86, 86/86 | 0 | ~1,470 | ~2.5x |
| OpenSpec | 82/86, 82/86 | 18 | ~1,470 | ~1.6x |
| Superpowers | 81/86, 80/86 | 18 | ~240 | ~0.95x |
| plain | 82/86, 82/86 | 18 | ~230 | ~0.6x |

GSD spent 110 minutes on session 1, which cost more than any other tool's entire 24-session run, so I stopped it. That's not a verdict on its quality.

**Where I lost, or couldn't tell:**
- **Pivots.** My main claim was that Conceptor finds every place a concept lives when you pivot. This test can't show that. The project stayed under 1,000 lines, so every arm, plain included, just reread the code and found every consumer. That needs a codebase too big to reread, which is next.
- **Spec Kit matched Conceptor on quality.** I ran it with a "living spec" constitution, and it caught the same trap. My edge over it here is about 2.5x lower cost and about a third of the reading.
- **One scenario, one model.** Treat this as evidence, not a law.

Everything is in the repo: harness, prompts, hidden scenario, transcripts and the pre-registration (including the parts that failed). <repo link>

If OpenSpec has silently overwritten something you decided weeks ago, I'd like to hear what it was. I'm building the large-codebase round next, and real cases beat invented ones.
