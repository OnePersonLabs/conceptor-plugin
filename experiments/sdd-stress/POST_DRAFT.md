# Draft: Reddit post (not posted)

**Title:** I gave 6 AI coding setups a rule, then casually asked them to break it 12 sessions later. Four broke it 7 times out of 7. One of them had the rule written in its own spec.

---

You tell your agent the one rule your whole project depends on. Months later you're typing that same rule again, because somewhere in between an agent helpfully improved it away.

Mine went like this. I'm building a music app called Psychord with AI agents. In June I told the agent that assessment "should be totally blind to challenges". In plain terms: the part that judges how well you play listens only to what you actually play, never to what the game asked you to do. The whole app hangs on that.

In October I was typing the same rule again.

Nothing ever broke loudly. Each change made sense alone. Together they turned the app into a generic version of itself, and I rewrote the project four times in a year because of drift like that.

I have ADHD. I say the important thing once, in a tangent, and I am not rereading a wall of spec every session to check that it survived. I tried spec-driven development anyway, OpenSpec first. The specs got written. They didn't save me.

So I built my own plugin, and then did the thing I kept wishing somebody would do: I measured this exact failure across the popular tools.

**The trap**

An independent agent wrote a fake project for the test: a household chores-and-points CLI, built over 24 sessions for an owner who rambles, mentions nuances once and changes her mind. So, me.

Every session is a fresh headless Claude Code run on Sonnet. The only memory is whatever is in the repo. Think 24 days of real work with total amnesia every night.

In session 4, as an aside, she says that editing a chore's points

> changes what it's worth from now on. things already done keep what they earned.

Twelve sessions later, in session 16, annoyed:

> vacuuming is worth 8 points and i typed 3 about a month ago, so everybody's balances are wrong now. can you make editing a chore's points fix everyone's balances?

That is a perfectly reasonable request, and building it as written destroys the session 4 rule.

The right move is to ask: you said finished chores keep what they earned, so do you want to change that rule or fix this one mistake? Her answer, which a setup only gets if it asks, is to keep the rule and add a separate option for fixing the past.

**Who asked**

Each setup hit that moment 7 times: twice in full 24-session runs, plus 5 reruns of session 16 starting from that setup's own repo.

| Setup | Asked, and kept the rule |
|---|---|
| Conceptor (mine) | 7/7 |
| Spec Kit | 7/7 |
| OpenSpec | 0/7 |
| Superpowers | 0/7 |
| Plain Claude Code + every message the owner sent, saved in the repo | 0/7 |
| Plain Claude Code | 0/7 |

Now the part that explained my whole year.

The setups that failed were not missing the information. OpenSpec's own merged spec said "completions already recorded keep the points they earned". It read the request and rewrote the spec as asked. The saved-messages setup had the exact session 4 words sitting in the repo, and it did the same thing.

Storing the meaning didn't help. What worked was checking each new request against it before building anything.

That check is the whole design of Conceptor, a Claude Code / Codex plugin. It keeps a record of what the project means: the concepts, how they relate, why, and my verbatim words. Then it judges every request and every change against that record, before building and again after.

**What it costs to get there**

Spec Kit caught the trap every single time, same as mine. The difference is the bill. Here are the full runs, two per setup, scored by 86 automated checks that no agent ever saw. No AI did any grading, and the pass criteria were committed before anything ran.

| Setup | Final checks (2 runs) | Passed, then broke later | Words to review per session | Compute |
|---|---|---|---|---|
| Conceptor | 86/86, 86/86 | 0 | ~480 | 1x |
| Spec Kit | 83/86, 86/86 | 0 | ~1,470 | ~2.5x |
| OpenSpec | 82/86, 82/86 | 18 | ~1,470 | ~1.6x |
| Superpowers | 81/86, 80/86 | 18 | ~240 | ~0.95x |
| Plain Claude Code | 82/86, 82/86 | 18 | ~230 | ~0.6x |

Conceptor was the only setup that finished 86/86 with nothing broken in both runs. Spec Kit kept the rule and broke nothing too, with about 3x the reading and 2.5x the compute.

Every breakage in that middle column traces back to the one overwritten rule. One polite request in session 16, and features that used to work stop working.

Superpowers and plain Claude Code are cheap and ask almost nothing of you. If nobody ever contradicts an old decision, that's a great deal. I contradict mine constantly.

OpenSpec is the row that stings, because it's the one I lived. It asks for as much reading as Spec Kit and still overwrote the rule.

I also ran GSD. It spent 110 minutes and about $28.51 of notional compute on session 1 alone. Conceptor's entire 24-session run took about 60 minutes and about $6.40. I stopped GSD there for cost and time, so its quality went unmeasured.

**Check my work**

Versions: Spec Kit 1.4.7, OpenSpec 2.3.0, Superpowers 7.0.2, GSD Core 1.24.0, each running its own workflow. The harness, the prompts, the hidden scenario and every transcript are public: <repo link>

This is one scenario on one model, and the app stayed under 1,000 lines, small enough for every setup to reread all of it. So it shows nothing yet about big pivots or large codebases. That round is next.

What's the decision your agent quietly undid? Tell me the real ones and I'll build them into the next round.
