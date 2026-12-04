# Draft: Reddit post (not posted)

Post to r/ClaudeCode only, after reading its self-promotion rules. One image, at the top: `experiments/sdd-stress/post/contrast.png`. The long evidence goes in a first comment, posted right after.

The title is the author's own sentence, used as he said it.

**Title:** I solved some of your biggest problems, with proof. You're welcome.

---

This is gonna sound a little wild but bear with me (I brought receipts). To understand what this is, imagine your project exists primarily as interrelated concepts, and your code as a rendered image of that conceptual model. Not redrawn from scratch on every change. Think of a UI framework that redraws only the parts whose state changed: change a concept, and only the code that depends on it gets redrawn, so the code always reflects the model.

**Concepts.** A concept is one decision about how your thing works, plus why, in your own words. Two real ones from a radio-station music tool in my tests: "music files are never deleted, they go to an attic folder", and "a track on hold stays off the air and out of public view."

**Interrelated.** Concepts lean on each other, and that gets recorded too. When the owner later said a better rip should replace the old album, that new concept was linked to the attic one, so the old files went to the attic without anyone repeating the rule.

**Lenses.** If the concepts are the scene, a lens is the camera angle, and the code is the picture you get. Look at the hold concept through the player and you get code that skips held tracks. Through the export, code that leaves them out of the public feed. Through the docs, the paragraph that explains it. Same concept, different renderings. A lens keeps track of which code is a rendering of which concept. So when the owner gave holds an end date, the agent changed the concept once and redrew every place it shows up.

I know this sounds woo. Please continue to bear with me, because here's the superpower. On a big codebase, an agent does not reliably stumble onto everything a change affects. Past a certain size it just doesn't. That leaves two bad options. Make it check everything that could plausibly be affected, every time, and each change burns more tokens the bigger the project gets. Or let it guess where to look, and important details get blindly ignored. That's broken shit waiting to happen.

This doesn't search and it doesn't guess. A concept already knows which other concepts lean on it and where each one lands in the code, so the agent goes straight to what the change touches. The work follows the size of the change, not the size of the codebase.

Example: the owner asked for a new default export format and mentioned the export would feed the station's public website. She said nothing about holds. But the export had just become public, and "held tracks stay out of public view" was a concept, so the agent asked whether the export should leave them out. It should. Two of the other tools in the same test shipped it with held tracks going out to the public site. This is completely different from how spec-driven tools work, and I think it hits the target spec-driven development almost hit.

**Checked before it's built.** What agents get wrong on a big project is changes that are locally valid and globally wrong. Here a request is checked against the concepts before anything is built. It fits, or it changes what you meant (you get asked, in one line), or it breaks something (it stops). So the whole thing stays one coherent model as it grows, and nobody has to hold it all in their head. That used to be my job, and my music app got rewritten four times anyway.

None of this is mystical. It's small text files in your repo that the agent writes from what you say in chat. You never write or edit them. Here's a real one, trimmed:

```
title: `beet export` emits JSON lines by default and feeds the public library page
conditions:
  - no-held-in-export: `beet export` never includes a held track, in any format or with any flags.
relations:
  - requires: held-off-air
  - constrains: docs-stay-true
Why: "that page is the public, and held means out of public view, so held tracks don't go
in the export. i'd rather not have it hang on somebody remembering a flag."  Source: session 10
Realization: `public_library_data` / `public_tag_data` in `beetsplug/export.py`
```

**The receipts.** On my own app I replayed a chain of 16 real commits from its history. With nothing extra, the agent's plan went against what I'd told it in 12 of 32 steps. With my words saved as plain docs, 3. With this, 0. That's one project, graded blind against my own words. I also ran it against Spec Kit, OpenSpec and Superpowers (image). Where it didn't win, and the one CLAUDE.md line that gets you the cheap 80%, are in my comment below.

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
