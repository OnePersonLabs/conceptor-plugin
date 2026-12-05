# I want to be able to throw away half my code without losing everything we figured out writing it

I'd also appreciate some help figuring out which half.

I've started my music app over several times. By the time I know enough to do a decent job of writing the damn thing, I've generally already written it.

Git will happily give me back the code I had six weeks ago. I'd quite like to keep everything we figured out since then, including why that code was a terrible idea.

So I made [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin), a free plugin for Claude Code and Codex. The idea is to give the agent a way to **reconstruct what the software ought to be, independently of the state the software has gotten itself into.**

Otherwise the agent makes a bad guess on Monday, writes a test for it, documents it, and on Tuesday you have a fresh agent explaining to you very patiently why you can't change it. There's a test.

I tried spec-driven development and ended up being the guardian of the specs. I was rather hoping to get out of that job.

With Conceptor the agent writes things down as we go. My actual words, what we settled on, why, and how one idea depends on another. It's all Markdown in the repo.

I think of the code as a rendering of those ideas. Say I change my mind about one of them. What would the project look like if we'd had that idea in the first place? Work that out and you can see what needs reworking, what can stay and what we can cheerfully delete.

When I made a game in my music app optional, for instance, the agent used Conceptor to plan the refactor. We pulled the game logic out. The app still knows which saved performances need that game. If it's missing you can recover the raw data but you can't edit those performances.

Here's one with receipts. I had Claude Code adapt the music library manager beets for a simulated radio station director over 15 sessions. In this run Claude was told to use Conceptor and kept its own records.

In session 3 the director wanted to put tracks on hold. That meant keeping them out of anything the public sees, including anything added later. The librarian still needs to see the track and why it's on hold.

Those perspectives are what I mean by *lenses*. The agent records where each requirement shows up in the software.

Seven sessions later Tomas, the station's web guy, wanted the library export to give him one JSON object per line for a new request page on the website.

Suddenly there was a listener on the other end of a librarian's command.

[Claude had a question.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s10.json)

> Should `beet export` hide held tracks now that it feeds the public website?

The director said yes, even if somebody forgets to pass a flag. Claude changed the export and recorded why. [Four sessions later](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s14.json), when holds got expiry dates, the agent went back and tested the export for that too.

I particularly like that the connection to the export didn't exist in the records when Claude first spotted it. By the time it mattered again, it did.

Plain Claude Code got the export right too. [We also tested what fresh sessions could tell us about the director's reasons.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/ask/summary.md)

Then I made two copies of the finished station and handed them to fresh Codex sessions. I didn't mention holds or tell either one to use Conceptor.

In one I threw away the export command. Tomas wanted live search instead. The agent built it and the held tracks stayed out of the results.

In the other I threw away the website. I didn't say a word about the export. Codex had a question for me.

> Should `beet export` now include held tracks for the librarian?

Yes please. It also spotted that we'd only switched to one JSON object per line because Tomas's loader choked on big arrays. Playing the director, I told it to keep that part. We'd gotten used to it.

Then I gave a fresh session in each copy the same question.

> Tomas wants to put a list of everything listeners can request on the web. He says he can just point his old loader at `beet export -l` like he used to. Can I tell him that'll work?

Both said no. In the first copy the command was gone.

In the second the bloody command works. I ran it. Four perfectly good lines of JSON, including both tracks the public isn't supposed to see and the reasons they're on hold.

The fresh agent warned me about the held tracks. And here's my favorite bit. The agent that gave the librarian the full export back had already left this little note for the next one.

> If the station adds a public catalog again, its data source must apply the public hold rule.

[Here are the prompts, excerpts and what I checked.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/two-futures.md) I also tried the initial questions with the Conceptor folder removed. The docs were good enough that those agents spotted the connection too. One proposed giving the librarian everything without asking. Another wanted to check who else might still get the file. An agent with a plain decisions file asked too.

How much of that job I can reliably hand over six months into a project is still a very open question.

What's the change in your project you'd use to put this through hell?
