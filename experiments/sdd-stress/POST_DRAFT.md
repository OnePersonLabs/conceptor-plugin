# Draft: Reddit post (not posted)

Post to r/ClaudeCode only, after reading its self-promotion rules. One image, at the top: `experiments/sdd-stress/post/contrast.png`.

Shape taken from the closest posts that did well there (see `post/venue-titles.md`): a short post that says the annoyance, what the thing does, how to get it. The 331-point and 252-point plugin posts are about 120 words each. The long evidence goes in a first comment, posted right after.

Other title you liked, if you'd rather: "Coding agents lose the plot once your project gets big. I think I solved it." No top tool post in five weeks of the subreddit makes a claim like that, so it is untested there, not proven bad.

**Title:** I got tired of telling Claude Code "no, we decided against that already", so I built a plugin where it tells me first (open source)

---

Past a certain project size, I'm the one typing "no, we decided against that already" and "by the way, that means the thing over here is no longer needed", because I'm the only one who remembers how the project fits together. My music app got rewritten four times that way.

Conceptor makes the agent say those things to me before it builds. "You decided the opposite of this earlier, here's what you said, do you want to reverse it?" "If we do this, this flag and this README section are dead, should I remove them?" It can, because it writes down each decision as I make it, in my words, linked to the code that implements it and to the other decisions it affects. I never write or maintain any of that, and I can ask it how any feature is supposed to work, and why.

Fellow cynical devs: yes, this is definitely the tool that solves all your problems, for sure this time. So don't take my word for it. I ran it against Spec Kit, OpenSpec and Superpowers on a small app and on a real 51,000-line repo (image). It matched or beat them, with about a quarter of the reading and half the cost of Spec Kit. Where it didn't win: on Opus, plain Claude Code with a DECISIONS.md and one CLAUDE.md line got close. That line and the full results are in my comment below.

Free, MIT, works in Claude Code and Codex. From a clone of https://github.com/OnePersonLabs/conceptor-plugin:

```
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

Does this solve all your problems and feed your cat? Find out in one prompt: paste [TRY_IT.md](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md) into Claude Code or Codex in your own project. It replays one real past change where an agent broke something you'd decided, in a throwaway git worktree, and shows you both results side by side.

I wrote this with Claude's help; the numbers come from the transcripts. What's the thing you keep having to re-explain to your agent?

---

## First comment (post right after)

**Why spec tools didn't fix it for me**

I tried Spec Kit, OpenSpec and GSD. I don't have the fucking time or attention span to maintain spec docs built for an enterprise team, and it didn't even work. I still ended up as the guardian of the specs, and left alone the agent still wandered an endless maze of its own tests, half-refactoring things and adding slop forever.

A spec is one more document somebody has to keep in sync with the code, and that somebody is you. A memory file is a flat list the agent may or may not read. What I wanted was for each decision to know which code it lives in and which other decisions lean on it, so that changing one tells you what else just changed.

**The tests**

I ran each setup through a whole project, one fresh Claude Code session per change, with hidden tests written by a separate agent: a small app on Sonnet, then 15 rounds of changes to beets (a real 51,000-line repo) on Opus.

- **It asks before undoing something you decided.** Early on the owner said point changes only count from now on. Twelve sessions later they asked to "fix everyone's balances". Conceptor and Spec Kit stopped and asked, 7 times out of 7. OpenSpec built right over it every time, with the rule sitting in its own spec.
- **It cleans up what a change makes obsolete.** In my head it's the ion cannon from Command & Conquer: map what the change touches, zap what it made obsolete, paint in the rest. Told to rip a feature out for good, it removed the flags, the config options and the docs, then asked whether a neighboring feature should go too. Plain Claude Code left the old flags lying around as stubs.
- **You can ask the project how anything is supposed to work, and why.** Asked 13 of those questions, the finished repo got 25 of 26 right, with the owner's own words as the reason. Plain Claude Code got 15, and mostly couldn't say why.
- **You read a quarter of the docs and write none.** About 750 words per session against Spec Kit's 3,200, at $24 against its $45. GSD burned more on its first session than Conceptor did on a whole 24-session project.

**Where it didn't win**

Opus is good. On the big repo, told to ask about conflicts, plain Claude Code caught every direct reversal, and plain Claude Code with a DECISIONS.md got close to Conceptor on everything. Two claims I committed to in advance (clearly ahead on a big repo, beats the DIY file) failed. If you just want the cheap 80%, put this in your CLAUDE.md:

> Keep decisions in DECISIONS.md with the owner's exact words and the date. Before building, check the request against it. If it conflicts with a decision or makes something obsolete, ask first.

Everything else (scenario, transcripts, the grader bug I found in my own tests, the failed claims) is in the repo: https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments

**The replies I expect**

- "It just rewards asking." Scored by outcome on hidden tests, and needless questions were counted. There were zero.
- "You wrote the test." A separate agent wrote it, GPT reviewed it for fairness, criteria were committed before running, and I'm publishing what failed.
- "Toy app." The second test is 51,000 lines of beets.
