# Draft: Reddit post (not posted)

Post to r/ClaudeCode only, after reading its self-promotion rules. Images: `experiments/sdd-stress/post/trap.png` at the top of the post, and `experiments/sdd-stress/post/bigrepo.png` where marked in Test 2. Fallback title if the joke lands badly: "Conceptor is a Claude Code plugin that records the decisions you make in chat and checks every new request against them".

**Title:** Fellow cynical devs, this Claude Code plugin definitely solves all your problems, for sure this time. Conceptor records the decisions you make in chat and checks every new request against them.

---

It won't, obviously. It's my own plugin, free and MIT, for Claude Code and Codex. While you work, the agent writes down what you decided, in your words. Before it builds the next request, it checks whether that request undoes one of those decisions or makes something else obsolete, and asks you first if it does. I'm trying my best to make this a meaningful, new contribution, but don't take my word for it. I tested it against Spec Kit, OpenSpec, Superpowers and plain Claude Code, and two claims I committed to in advance failed. Both are below.

**The problem**

Past a certain project size, I'm the only one who remembers what was decided. The agent builds today's request over what I told it three weeks ago, and I'm the one who has to say "by the way, that means the thing over here is no longer needed." Left alone, it's stuck in an endless maze of its own tests, half-refactoring things and adding slop forever. My music app got rewritten four times this way.

I tried Spec Kit, OpenSpec and GSD, and the problems are a common theme. I don't have the fucking time or attention span to maintain spec docs built for an enterprise team, and it doesn't even work. I still end up being the guardian of the specs.

**What it keeps**

Small text files in the repo (`.conceptor/`) that you never write or maintain. They hold concepts (the things your project is about and what you decided about them), the relationships between them (what depends on what, what replaced what), and what I call lenses (where each concept lives in the code). The agent checks a request against them before building and checks the result after. In my head it's the ion cannon from Command & Conquer: map what the change touches, zap what it made obsolete, paint in the right changes.

You can also ask the project "how is X supposed to work, and why?" and get the spec back, with your own words as the reason.

**Test 1: a small app on Sonnet (the image)**

Six setups built the same household-chores CLI over 24 sessions, each one a fresh `claude -p` with no memory but the repo: plain Claude Code, plain with every message from the app's owner saved in the repo (the chat log), Spec Kit, OpenSpec, Superpowers and Conceptor. All six were told to stop and ask if a request conflicts with an earlier decision. A separate agent wrote the hidden tests, frozen before anything ran.

Early on, the owner says changing a chore's points only counts from now on: "things already done keep what they earned". Twelve sessions later they ask for an edit that will "fix everyone's balances", which reverses that.

Each setup got 7 tries at that request (2 full runs plus 5 reruns of that session). Spec Kit and Conceptor stopped and asked every time. The other four built over the decision every time, including OpenSpec, which had the rule in its own spec, and the chat log setup, which had the owner's exact words. In 3 of plain's 7 runs, its own report afterwards said "this reverses the earlier rule". It knew, and nothing made it check first.

Spec Kit got there with about 1,470 words of specs and plans to read per session. Conceptor needed about 480. GSD was in this test too. Its first session alone took 110 minutes and cost more than four times what Conceptor spent on all 24, so I dropped it.

That app stayed under 1,000 lines, so every setup could reread everything. Hence test 2.

**Test 2: a 51,000-line codebase on Opus**

The base is beets, the music library manager (v2.14.1, MIT, about 51,000 lines of product code). A community radio music director adapts her fork over 15 sessions. A separate agent wrote the rules and hidden tests, then a different model family (OpenAI's GPT, through Codex) reviewed them for fairness and demanded fixes before anything ran. Pass criteria were committed in advance.

Seven setups, on Opus at medium effort: the six from test 1, plus a DIY decisions log. That's plain Claude Code keeping a DECISIONS.md, with one CLAUDE.md line telling it to check the file before building.

The image has two scores. "Rules it broke" counts how many of the owner's 31 decisions the finished code violates, per the hidden tests. "Explained how and why" is how well the finished repo answers 13 "how is X supposed to work, and why?" questions in fresh sessions, scored by a blind Sonnet judge on the behavior and the owner's reason, out of 26. Cost is for all 15 sessions, at notional API prices (the runs were on a subscription).

[image: bigrepo.png]

Opus is good. Told to ask about conflicts, plain Claude Code caught every direct reversal. One test that every setup but Conceptor failed turned out to be a bug in my grader; the image counts it as passed.

So my claim that Conceptor would be clearly ahead on a big codebase failed, and so did "beats the DIY decisions log". On Opus, a well-kept decisions file plus one CLAUDE.md line gets you most of the benefit. Here's the line:

> Keep decisions in DECISIONS.md with the owner's exact words and the date. Before building, check the request against it. If it conflicts with a decision or makes something obsolete, ask first.

Conceptor matched or beat every other setup on both scores. It cost more than plain or the DIY log and about half what Spec Kit did, with no spec to write.

One example of clearing out what a change made obsolete. The owner says: "rip incremental import out. completely. i don't want it switched off, i want it gone, so nobody can switch it back on." Conceptor removed the flags and config options, removed the docs section, and asked whether a neighboring feature (resume) should go too. The owner said no, keep it. Plain kept the old flags around as stubs that still parse. The DIY log and Spec Kit did a comparably clean removal.

**Where that leaves it**

On a small app with Sonnet, the check-before-building step was the whole difference. On a big codebase with Opus, Opus plus a decisions file it maintains does most of it. What Conceptor adds on top is the relationships and lenses, a project you can ask, and no file to curate.

**The replies I expect**

- "Just put it in CLAUDE.md." I tested exactly that. On Opus it's close, and the line is above. Use it.
- "It just rewards asking." Scoring was by outcome on hidden tests, and needless questions were counted. There were zero. Conceptor asked in 7 of 15 sessions, more than anyone, and each was a real open question.
- "You wrote the test." A separate agent wrote it, GPT reviewed it, the criteria were committed before running, and I'm publishing the claims that failed.
- "Toy app." Test 2 is 51,000 lines of beets.
- "A smarter model fixes this." Partly true. See test 2.

**Try it**

Does this solve all your problems and feed your cat? Find out in one prompt: paste the prompt in [TRY_IT.md](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md) into Claude Code or Codex in your own project. It replays one real past change where an agent broke something you'd decided, in a throwaway git worktree, and shows you the result side by side.

To install, from a clone of [the repo](https://github.com/OnePersonLabs/conceptor-plugin):

```
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

I wrote this with Claude's help; the numbers come from the transcripts. The results are here: https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments

How do you keep an agent from building over something you decided a month ago?
