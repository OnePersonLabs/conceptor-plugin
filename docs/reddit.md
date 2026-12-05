# Conceptor: Just click this bait and thank me later.

I built a [free, MIT-licensed plugin for Claude Code and Codex](https://github.com/OnePersonLabs/conceptor-plugin) that gives your coding agent an orbital view of what your project is supposed to be.

And an ion cannon for what it's become.

You know how the agent makes a bad guess on Monday, writes a test for it, documents it, and on Tuesday you have a fresh agent explaining to you very patiently why you can't change it? There's a test.

I'll be watching it fix that test for the umpteenth time, thinking, if you understood what we're building here you'd delete that whole section of the app. Including the test.

Hence the orbital ion cannon from Command & Conquer. I've made one small modification. It makes a second noise.

BRRRRRRTT, surgically remove the parts of the project that no longer make sense.

BRROROOOWWWOOOOOP, paint in what we'd have built if we'd known what we know now.

The somewhat nontrivial problem is where to aim the damn thing.

**The idea behind Conceptor is to give the agent a way to reconstruct what the software ought to be, independently of the state the software has gotten itself into.**

I think of a project as a bunch of interrelated concepts and the code as one rendering of them. As we talk, the agent keeps track of what we settle on, my actual words, why we decided it and what depends on it. It maintains that in Markdown in the repo. I can open a fresh chat and ask how a feature is supposed to work and why.

If the design itself looks wrong, [Conceptor tells the agent to rethink it from scratch](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/plugins/conceptor/skills/apply-change/SKILL.md). What would we have built if we'd decided this on day one? How much of that do we already have? What else has to change? What can finally go?

I have ADHD. I would very much like to be the least organized person on a fairly large software project.

I'm the only person on the project.

With spec-driven development I still ended up being the guardian of the specs. By the time I had to start my music app over yet again, the best spec I had was several months of fucking chat logs.

I want to be able to think out loud and change my mind for six months and have the *agent* be the one going “Oh shit, that also means…”

For instance, I wanted to make a game in my music app an optional install. That went all the way down to the save format. Somebody can now open a saved performance on a machine that's missing the very thing they played it in. We used Conceptor to [plan that 153-file refactor](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/evidence.md#can-the-agent-get-a-large-refactor-under-control).

For the comparison in the image I had Claude Code adapt the music library manager beets for a simulated radio station director. One of her requests was a way to put tracks on hold.

What does “on hold” mean to the player? Skip it. To listeners browsing the catalog? It doesn't exist. To the librarian? Show me the track and why it's on hold.

Those perspectives are what I mean by *lenses*. The agent records where each requirement shows up in the software.

Seven sessions later the web guy wanted a different JSON format from the librarian's export command. He was going to use it for the public request page.

Suddenly there was a listener on the other end of a librarian's command.

[Claude asked if the export should hide held tracks.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s10.json) Yes. It changed the export and recorded why. When holds got expiry dates [four sessions later](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s14.json), a fresh agent followed that connection and tested the export too.

I made two copies and switched to Codex. I didn't mention holds or tell either agent to use Conceptor.

* **Keep the website.** I asked Codex to replace the export with live search. The command disappeared. The rule showed up in the new search endpoint. Held tracks stayed hidden until their holds expired.
* **Scrap the website.** I didn't say a word about the export. Codex asked “Should `beet export` now include held tracks for the librarian?”

Yes please. It also spotted that the website was the whole reason we'd changed the JSON format. I told it to keep that part. We'd gotten used to it.

Then I opened a fresh chat in that second copy. Could the web guy put the catalog back online using his old command?

The bloody command works. I ran it. Four perfectly good lines of JSON, including both tracks the public isn't supposed to see and the reasons they're on hold.

The fresh agent warned me. Its predecessor had even left this little note for it.

> If the station adds a public catalog again, its data source must apply the public hold rule.

[Here are the prompts and what I checked.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/two-futures.md) Agents without the Conceptor folder also spotted the connection when I repeated the planning part. An agent with a plain decisions file asked the librarian question too.

That file did remarkably well in the [original comparison](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md). One 15-session build per setup. Conceptor, Spec Kit and the file all passed 67/67 final checks after I corrected a bad one. Conceptor came in at about half Spec Kit's estimated API cost. The file was cheaper still.

I'm putting this out there because of how much better the big refactors have been going on my music app. How often it'll spare anyone else days of watching an agent lovingly maintain a mistake is [still an open question](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/evidence.md).

If you know exactly which change sent your project to hell, [here's a prompt to try that one again on a disposable copy](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md). Where does your agent aim this time?
