# Draft: Reddit post (not posted)

> Historical draft. Hold publication. The claims below refer to the [old image](https://github.com/OnePersonLabs/conceptor-plugin/blob/effa447/experiments/sdd-stress/post/contrast.png). See the [current draft](../../docs/reddit.md), [new comparison](../../docs/reddit-comparison.png) and [evidence audit](../../docs/evidence.md).

Post to r/ClaudeCode only, after reading its self-promotion rules. One image, at the top: `experiments/sdd-stress/post/contrast.png`. The long evidence goes in a first comment, posted right after.

The title is the author's own sentence, used as he said it.

**Title:** I solved some of your biggest problems, with proof. You're welcome.

---

How many times have you restarted a project because the agent rotted it? Four, for me, on one music app.

If you've been there, you know the loop. Decisions you made in chat get compacted away. Spec tools trade that for a pile of documents to babysit. Look away for a day and the code is past rescue. The agent patches one failure, breaks another, and never steps back to rebuild the broken part properly. Meanwhile everything you decided sits buried in session logs. So I built the thing that would have prevented it.

This is gonna sound a little wild but bear with me (I brought receipts). Imagine your project exists primarily as interrelated concepts, and your code as a rendered image of that conceptual model. Not redrawn from scratch on every change. Think of a UI framework that redraws only the parts whose state changed.

**Concepts.** A concept is one decision about how your thing works, plus why, in your own words. The agent records them as you talk, so the calls you make in chat don't evaporate. They're linked to each other. In one of my tests the owner said "music files are never deleted, they go to an attic folder". Later she said a better rip should replace the old album. The second concept leans on the first, so the old files went to the attic without anyone repeating the rule.

**Lenses.** If the concepts are the scene, a lens is the camera angle, and the code is the picture you get. One concept, "a track on hold stays off the air and out of public view", looks different through the player, through the export and through the docs. A lens keeps track of which code is a rendering of which concept, so when a concept changes, the agent redraws every place it shows up.

I know this sounds woo. Here's the superpower. On a big codebase an agent does not reliably stumble onto everything a change affects. Past a certain size it just doesn't. So either you make it check everything that might be affected, every time, and each change burns more tokens the bigger the project gets. Or it guesses where to look, and important details get blindly ignored. That's broken shit waiting to happen.

This doesn't hunt through the codebase and it doesn't guess. A concept already knows what leans on it and where it lands in the code, so the agent goes straight to what the change touches. The work follows the size of the change, not the size of the codebase. That part is the design. I haven't measured the curve yet, and it's the next test. Example: the owner asked for a new export format and mentioned the export would feed the station's public website. She said nothing about holds. The agent asked whether held tracks should stay out of it. They should. Two of the other tools in the same test shipped held tracks to the public site.

And every request is checked against the concepts before anything gets built. It fits, or it changes what you meant (you get asked, in one line), or it breaks something (it stops). That's what keeps the project one coherent thing while you're not watching the commits.

It's not mystical: small text files in your repo that the agent writes and you never touch. They're plain text, so they come with you when you switch models or tools. There's a real one in my comment below.

**The receipts.** On my own app I replayed a chain of 16 real commits from its history, twice. With no record of my decisions, the agent's plan went against what I'd told it in 12 of 32 steps on Sonnet and 17 of 32 on Opus. The better model drifted more. With my own words from that week written down where the agent could read them, 0 of 32 on both. The catch is that in real life nobody wrote them down that week, which is how I got three days of drift. So this shows what a record does once it exists. On Opus it also scored 0 when it just read those records as plain files, so the records are the point, not my plugin's ceremony. On Sonnet the check still earned its keep: reading the records as plain files broke 3 steps, and the check broke none.

Then the one about compaction. A year of chat, 400 decisions deep, and 50 new requests that each quietly collide with something old, in different words. With the whole chat still in the prompt, the agent caught 95% of them. After the chat got compacted, the way any long session keeps going, it caught 69%. Linked records on disk caught 96%, and 100% after a fix that test pointed me at.

I also ran it against Spec Kit, OpenSpec and Superpowers (image). Where it didn't win, and what I haven't tested yet, are in my comment below.

It's called Conceptor, it's free and MIT, and it works in Claude Code and Codex. From a clone of https://github.com/OnePersonLabs/conceptor-plugin:

```
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

Does this solve all your problems and feed your cat? Find out in one prompt: paste [TRY_IT.md](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md) into Claude Code or Codex in your own project. It replays one real past change where an agent broke something you'd decided, in a throwaway git worktree, and shows you both results side by side.

I wrote this with Claude's help; the numbers come from the transcripts. What's the thing you keep having to re-explain to your agent?

---

## First comment (post right after)

**What one of those files looks like**

The agent wrote this from what the owner said in chat. Nobody edited it by hand (trimmed):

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

Opus is good, and three things follow from that.

- On the 51,000-line repo, told to ask about conflicts, plain Claude Code caught every direct reversal, and plain Claude Code with a hand-kept DECISIONS.md got close to Conceptor on everything. Two claims I committed to in advance (clearly ahead on a big repo, beats the DIY file) failed.
- On my own app's history, Opus broke 0 of 32 steps whether it used the concept records through the plugin or read the same records as plain files. On 17 one-off requests built to break one of my decisions, it broke 2 to 5 of 34 in every setup, including the one with no records. That test was too easy for it.
- A year deep, with requests that share no words with the decision they collide with, plain chat history still sitting in the prompt caught 95% with one "check this against what I decided" line. Raw chat saved to disk and grepped, no links, caught 94%, the same as the linked records. At that size, what did the work was having it written down outside the context. My format added nothing I could measure. (That test used records in Conceptor's shape written by a separate agent; the plugin wasn't in the loop.) What's still untested is a history too big to read at all.

If you just want the cheap 80%, put this in your CLAUDE.md:

> Keep decisions in DECISIONS.md with the owner's exact words and the date. Before building, check the request against it. If it conflicts with a decision or makes something obsolete, ask first.

Everything else (scenario, transcripts, the grader bug I found in my own tests, the failed claims) is in the repo: https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments

**The replies I expect**

- "It just rewards asking." Scored by outcome on hidden tests, and needless questions were counted. There were zero. In the newest test, where every setup was told to check everything, every setup asked a needless question on two to five of the eight harmless requests, mine included.
- "You wrote the test." A separate agent wrote it, GPT reviewed it for fairness, criteria were committed before running, and I'm publishing what failed.
- "Toy app." The second test is 51,000 lines of beets.
