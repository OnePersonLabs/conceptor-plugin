# Draft: Reddit post (not posted)

Post to r/ClaudeCode only, after reading its self-promotion rules. One image, at the top: `experiments/sdd-stress/post/contrast.png`. Fallback title if the joke lands badly: "A Claude Code plugin for when your project gets too big for the agent to keep straight and you end up as the guardian of the specs".

**Title:** Fellow cynical devs, this Claude Code plugin definitely solves all your problems, for sure this time. Specifically the one where your project gets too big for the agent to keep straight and you end up as the guardian of the specs.

---

It won't, obviously. But it's the first thing that got me out of that job, so here it is: Conceptor, my own plugin, free and MIT, for Claude Code and Codex. And if you'd rather not burn tokens on some nobody's plugin, the cheap 80% is one CLAUDE.md line, and it's further down.

**The problem**

Past a certain project size, I'm the only one who remembers what was decided. The agent builds today's request over what I told it three weeks ago, and I'm the one who has to say "by the way, that means the thing over here is no longer needed." Left alone, it's stuck in an endless maze of its own tests, half-refactoring things and adding slop forever. My music app got rewritten four times this way.

I tried Spec Kit, OpenSpec and GSD. I don't have the fucking time or attention span to maintain spec docs built for an enterprise team, and it didn't even work. I still ended up being the guardian of the specs.

**What it does**

While you work, the agent writes down what you decided, in your words, in small files in the repo you never touch. It keeps the concepts your project is about, how they relate (what depends on what, what replaced what), and lenses: where each concept lives in the code. Before building a request, it checks whether the request undoes a decision or makes something elsewhere obsolete, and asks if so. In my head it's the ion cannon from Command & Conquer: map what the change touches, zap what it made obsolete, paint in the rest.

And you can ask the project "how is this supposed to work, and why?" and get the spec back, with your own words as the reason.

**How it did against the spec tools**

I'm trying my best to make a real, new contribution here, but don't take my word for it. I ran each setup through a whole project, one fresh Claude Code session per change, with hidden tests written by a separate agent: a small app on Sonnet, then 15 rounds of changes to beets (a real 51,000-line repo) on Opus. The image has the short version:

- **It catches what the spec tools miss.** Early on the owner said point changes only count from now on. Twelve sessions later they asked to "fix everyone's balances". Conceptor and Spec Kit stopped and asked, 7 times out of 7. OpenSpec built right over it every time, with the rule sitting in its own spec.
- **A quarter of the reading.** Spec Kit is the only one that matched that catch, and on the big repo it made you read about 3,200 words of specs and plans per session. Conceptor: about 750, and you write none of it.
- **Half the cost.** $24 for the big repo against Spec Kit's $45. GSD burned more on its first session than Conceptor did on a whole 24-session project.
- **The project actually answers.** Asked 13 "how does this work, and why?" questions, the finished repo got 25 of 26 right. Plain Claude Code got 15, and mostly couldn't say why.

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

I wrote this with Claude's help; the numbers come from the transcripts. How do you keep an agent from building over something you decided a month ago?
