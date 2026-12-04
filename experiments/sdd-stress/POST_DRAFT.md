# Draft: Reddit post (not posted)

Post to r/ClaudeCode only, after reading its self-promotion rules. One image, at the top: `experiments/sdd-stress/post/contrast.png`. Fallback title if the joke lands badly: "Conceptor keeps what your project means (concepts, how they relate, where they live in the code) and your coding agent works from that. No spec docs to write."

**Title:** Fellow cynical devs, this plugin definitely solves all your problems, for sure this time

---

It won't, obviously. What it does: Conceptor keeps what your project means (concepts, how they relate, where they live in the code) and the agent works from that. No spec docs to write.

I think spec-driven development stores the wrong thing, and this is me trying my best to make something actually new. Don't take my word for it: I tested it against Spec Kit, OpenSpec and Superpowers, and I'll show you where it lost. It's my own plugin, free and MIT, for Claude Code and Codex. And if you'd rather not burn tokens on some nobody's plugin, the cheap 80% is one CLAUDE.md line, further down.

**What I think is wrong**

Past a certain project size, I'm the only one who knows how the whole thing fits together. The agent builds today's request over what I told it three weeks ago, and I'm the one saying "by the way, that means the thing over here is no longer needed." Left alone, it wanders an endless maze of its own tests, half-refactoring things and adding slop forever. My music app got rewritten four times this way.

I tried Spec Kit, OpenSpec and GSD. I don't have the fucking time or attention span to maintain spec docs built for an enterprise team, and it didn't even work. I still ended up as the guardian of the specs.

Here's why I think that happens. Code, specs, docs and tests are all translations of what you meant. The agent rebuilds your meaning from whichever translation lands in its context, slightly wrong each time. A spec tool adds one more translation, and somebody has to keep it in sync with the rest. That somebody is you.

**What Conceptor keeps**

The meaning itself, built from your chat as you work. Three things, in small files in the repo that you never write or maintain:

- concepts: the things your project is about, and what you decided about them, in your own words;
- relationships: what depends on what, what replaced what;
- lenses: where each concept lives in the code.

Every request gets checked against that before anything is built, and the result gets checked after.

**What falls out of that**

I ran each setup through a whole project, one fresh Claude Code session per change, with hidden tests written by a separate agent: a small app on Sonnet, then 15 rounds of changes to beets (a real 51,000-line repo) on Opus. The image has the numbers.

- **It knows when a request undoes something you decided.** Early on the owner said point changes only count from now on. Twelve sessions later they asked to "fix everyone's balances". Conceptor and Spec Kit stopped and asked, 7 times out of 7. OpenSpec built right over it every time, with the rule sitting in its own spec.
- **It knows what a change makes obsolete.** In my head it's the ion cannon from Command & Conquer: map what the change touches, zap what it made obsolete, paint in the rest. Told to rip a feature out for good, it removed the flags, the config options and the docs, then asked whether a neighboring feature should go too. Plain Claude Code left the old flags lying around as stubs.
- **The project can explain itself.** Asked 13 "how does this work, and why?" questions, the finished repo got 25 of 26 right, with the owner's own words as the reason. Plain Claude Code got 15, and mostly couldn't say why.
- **You read a quarter of the docs and write none.** About 750 words per session against Spec Kit's 3,200, at $24 against its $45. GSD burned more on its first session than Conceptor did on a whole 24-session project.

**Where it didn't win**

Opus is good. On the big repo, told to ask about conflicts, plain Claude Code caught every direct reversal, and plain Claude Code with a DECISIONS.md got close to Conceptor on everything. Two claims I committed to in advance (clearly ahead on a big repo, beats the DIY file) failed. If you just want the cheap 80%, put this in your CLAUDE.md:

> Keep decisions in DECISIONS.md with the owner's exact words and the date. Before building, check the request against it. If it conflicts with a decision or makes something obsolete, ask first.

Everything else (scenario, transcripts, the grader bug I found in my own tests, the failed claims) is in the repo: https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments

**The replies I expect**

- "It just rewards asking." Scored by outcome on hidden tests, and needless questions were counted. There were zero.
- "You wrote the test." A separate agent wrote it, GPT reviewed it for fairness, criteria were committed before running, and I'm publishing what failed.
- "Toy app." The second test is 51,000 lines of beets.

**Try it**

Does this solve all your problems and feed your cat? Find out in one prompt: paste [TRY_IT.md](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md) into Claude Code or Codex in your own project. It replays one real past change where an agent broke something you'd decided, in a throwaway git worktree, and shows you both results side by side.

To install, from a clone of [the repo](https://github.com/OnePersonLabs/conceptor-plugin):

```
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

I wrote this with Claude's help; the numbers come from the transcripts. Does storing the meaning itself match what's gone wrong on your bigger projects, or am I telling on myself?
