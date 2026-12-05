# I built what I wanted spec-driven development to be. I get to think out loud and change my mind for six months. The coding agent has to keep the whole damn project straight.

I have ADHD. I would very much like to be the least organized person on a fairly large software project.

I'm the only person on the project.

I want to be able to open a fresh chat six months in, change my mind about something we decided in week one and have the agent tell *me* what else that's going to screw up. Including which parts of its own precious handiwork we can now go ahead and delete.

I built [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin), a free, MIT-licensed plugin for Claude Code and Codex. As we talk through the project, the agent keeps a record of what we settle on, why, and what depends on it. It saves my actual words, links related ideas to each other and points to where they show up in the code. When we change something, the agent updates the relevant bits. It's all Markdown in the repo.

I've restarted the same music app several times. At one point the closest thing I had to a decent spec for the next attempt was several months of fucking chat logs.

With spec-driven development I still ended up being the guardian of the specs. I was rather hoping to get out of that job.

**The idea is to give the agent a way to reconstruct what the software ought to be, independently of the state the software has gotten itself into.**

Otherwise the agent makes a bad guess on Monday, writes a test for it, documents it, and on Tuesday you have a fresh agent explaining to you very patiently why you can't change it. There's a test.

By the time I know enough to do a decent job of writing the app, I've generally already written it. I'll be watching the agent fix that test for the umpteenth time, thinking, if you understood what we're building here you'd delete that whole section of the app. Including the test.

I think of the project as a bunch of interrelated concepts and the code as one rendering of them. So now I can ask about any feature and get the relevant spec back. Or I can ask a much more interesting question when I change my mind. What would we have built if we'd decided that on day one?

What I want at that point is the orbital ion cannon from Command & Conquer, with a slight modification. Zoom out far enough to see the whole shape of that change across the project. BRRRRRRTT, cut out everything that no longer belongs. BRROROOOWWWOOOOOP, paint in what should be there now.

We used Conceptor to [plan a 153-file refactor in my music app](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/evidence.md#can-the-agent-get-a-large-refactor-under-control). You can play a game in the app and save your performance. I wanted people to be able to install the app without the game. Which means you can now open a performance on a machine that's missing the very thing you played it in. We ended up changing the save format so the app can tell what you need to edit it and still let you get at the raw data.

I wanted a comparison people could actually pick apart. So I had Claude Code adapt an existing music library manager called beets for a simulated radio station director. Same 15 requests, each in a fresh session, one build per setup.

Conceptor and Spec Kit both passed all 67 final checks after I corrected a bad one. The Conceptor run left about a third as many words in its project records and came out to about half the estimated API cost. Having Claude keep a single decisions file also got 67 and cost less than either. Just saving the director's messages tied Conceptor on recovering her reasons. [All seven runs, including what I counted and what went wrong.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md)

Here's what I found interesting about the Conceptor run.

Put a track on hold. What does that mean to the player? Skip it. To listeners browsing the catalog? It doesn't exist. To the librarian? Show the track and the reason it's on hold.

Those perspectives are what I mean by *lenses*. The agent records where each requirement shows up in the software.

Seven sessions after the director explained holds, the station's web guy wanted a different JSON format from the library export. He was going to use it for a request page.

Suddenly there was a listener on the other end of a librarian's command.

[Claude asked whether that meant the export should hide held tracks.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s10.json) The director said yes. Claude changed the export and wrote down why.

I particularly like that the connection didn't exist in the records when Claude first spotted it. [Four sessions later, when holds got expiry dates](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s14.json), a fresh agent consulted that record and tested the export too.

Then I made two copies and switched to Codex. I didn't mention holds or tell either agent to use Conceptor.

* I threw away the export command in one copy. Codex built live search for the website. Held tracks stayed hidden until their holds expired.
* I threw away the website in the other. I didn't say a word about the export. Codex asked “Should `beet export` now include held tracks for the librarian?”

Yes please. It also spotted that the website was the whole reason we'd changed the JSON format. I told it to keep that part. We'd gotten used to it.

Then I asked a fresh session in each copy if the web guy could just use his old export command to put the catalog online again.

Both said no. In the first copy the command was gone.

In the second the bloody command works. I ran it. Four perfectly good lines of JSON, including both tracks the public isn't supposed to see and the reasons they're on hold.

The fresh agent warned me about the held tracks. The previous one had even left this little note for it.

> If the station adds a public catalog again, its data source must apply the public hold rule.

[Here are the prompts and what I checked.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/two-futures.md) I also tried just the planning part without the Conceptor folder. Those agents spotted the connection in the code and docs too. In a separate build, a fresh agent with a plain decisions file asked the librarian question.

What persuaded me to put this out there is how much better the big refactors have been going on my music app. How much babysitting it reliably saves over months is still [a very open question](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/evidence.md).

If you know exactly which change sent your project to hell, [here's a prompt to try that one again on a disposable copy](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md). I'd love to hear what happens.
