# Draft: Reddit post (not posted)

Post to r/ClaudeCode only, after reading its self-promotion rules. One image, at the top: `experiments/sdd-stress/post/contrast.png`. The long evidence goes in a first comment, posted right after.

The title is the author's own sentence, used as he said it.

**Title:** I solved some of your biggest problems, with proof. You're welcome.

---

This is gonna sound a little wild but bear with me (I brought receipts). To understand what this is, imagine your project exists primarily as interrelated concepts, and your code as a rendered image of that conceptual model.

A concept is one thing your project is about: what you decided, why, in your own words, and what it requires of the other concepts. A lens is how a concept gets projected into the code: the list of every file where it shows up, and a test the agent can run to check it. You never write either one. The agent builds them from what you say in chat.

An example from my tests. The owner of a radio-station music tool says tracks "on hold" stay off the air and out of public view. That one concept turns out to live in more than a dozen files: the player, the random picker, the web plugin, the export, the docs. Later she gives holds an end date. The agent changes the concept, follows its lens, and the end date lands everywhere the concept does. Two of the other tools in the same test shipped an export that still published held tracks.

That's the thing agents get wrong on a big project: changes that are locally valid and globally wrong. Here every request is judged against the concepts first. It fits, or it changes what you meant (and you get asked, in one line), or it breaks something (and it stops). So the model stays one coherent thing, the code keeps getting re-rendered from it, and nobody has to hold the whole project in their head. That used to be my job, and my music app got rewritten four times anyway.

Here's a real concept file the agent wrote. Nobody edited it by hand:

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
```

The receipts. On my own app I replayed a chain of 16 real commits from its history. With nothing extra, the agent's plan went against what I'd told it in 12 of 32 steps. With my words saved as plain docs, 3. With this, 0. That's one project, graded blind against my own words. I also ran it against Spec Kit, OpenSpec and Superpowers (image). Where it didn't win, and the one CLAUDE.md line that gets you the cheap 80%, are in my comment below.

It's called Conceptor, it's free and MIT, and it works in Claude Code and Codex. From a clone of https://github.com/OnePersonLabs/conceptor-plugin:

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
