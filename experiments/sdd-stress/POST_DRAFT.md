# Draft: Reddit post (not posted)

Post to r/ClaudeCode only, after reading its self-promotion rules. One image, at the top: `experiments/sdd-stress/post/contrast.png`. The long evidence goes in a first comment, posted right after.

**Title: open.** Both earlier titles were rejected ("I think I solved it": seen a million times; "tells me first": that's plan mode). Candidates in the subreddit's own register, waiting on your pick:

1. my agent now does the "by the way, that means the thing over here isn't needed anymore" part itself and removes the thing (free plugin)
2. I made a plugin where telling the agent to rip a feature out also takes its flags, config options and docs section with it (open source)
3. I built a plugin that lets you ask your repo how any feature is supposed to work and get the reason back in your own words (open source)
4. when i reverse an old decision my plugin's agent knows which code was built on it and which decisions leaned on it, and fixes those too
5. i built what i call an orbital surgical laser for a codebase, it maps everything a change has to do with and zaps what should be removed
6. start a fresh session months later and the agent still has every decision i made, in my words, pinned to the code, and i wrote none of it

**Title:** (your pick)

---

The request was one line: "rip incremental import out. completely... i want it gone, so nobody can switch it back on." It came back with the code gone, plus the flags, the config options and the docs section, and one question: should a neighbouring feature go too? Plain Claude Code, given the same request, left the old flags in place as stubs.

That cleanup used to be my job. Past a certain project size I'm the one typing "by the way, that means the thing over here is no longer needed", because I'm the only one who knows how the project fits together. My music app got rewritten four times that way.

What's different is a file like this. The agent wrote it from what the project's owner said in chat. Nobody wrote or edited it by hand:

```
title: A held track is off the air and out of public view, but fully visible to the librarian
conditions:
  - never-on-air: `random` and `play`, and anything else that picks music for air or shows
    the library to the outside world (including future additions), never hand out a held track.
relations:
  - constrains: docs-stay-true
  - requires: unattended-station-use
Why: tracks sometimes have to come off the air without leaving the library. A label asks
for a track to be pulled until the release date, a rip skips, or the file holds the wrong song.
Source: session 3
Realization: `beets/library/holds.py` is the single gate. Any new command or plugin that
plays, lists for DJs, serves or shares music must go through that gate.
```

Every decision gets one: what was decided, why, in whose words and when, which other decisions it touches, and where it lives in the code. Plan mode has none of that, and a CLAUDE.md is a flat list with no idea which code a rule lives in.

That record is why a small request to change an export format came back with a question about a rule from seven sessions earlier. The export was about to feed a public website, and held tracks stay out of anything the public sees. Two spec tools in the same test shipped the leak.

On my own app I replayed a chain of 16 real commits from its history. With nothing extra, 12 of 32 steps broke it. With my words saved as plain docs, 3. With this, 0. That's one project, graded blind against my own words.

Fellow cynical devs: yes, this is definitely the tool that solves all your problems, for sure this time. It's called Conceptor, it's free and MIT, and it works in Claude Code and Codex. I also ran it against Spec Kit, OpenSpec and Superpowers (image). Where it didn't win, and the one CLAUDE.md line that gets you the cheap 80%, are in my comment below.

From a clone of https://github.com/OnePersonLabs/conceptor-plugin:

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
