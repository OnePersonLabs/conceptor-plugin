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

Seven sessions later the station's web guy wanted the library export to give him one JSON object per line for a new request page on the website.

Suddenly there was a listener on the other end of a librarian's command.

[Claude had a question.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s10.json)

> Should `beet export` hide held tracks now that it feeds the public website?

The director said yes, even if somebody forgets to pass a flag. Claude changed the export and recorded why. [Four sessions later](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/C/s14.json), when holds got expiry dates, the agent went back and tested the export for that too.

I particularly like that the connection to the export didn't exist in the records when Claude first spotted it. By the time it mattered again, it did.

Plain Claude Code got the export right too. Afterwards I asked fresh sessions [13 questions about how the app worked and why](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/results/r1/ask/summary.md). An AI judge scored the answers without knowing which setup produced them. Claude with Conceptor got credit for all 13 of the director's reasons. Plain Claude Code got 5. Saving the director's messages and telling Claude to consult them also got 13.

Here's what I'd like to test next.

Suppose I throw away the export command tomorrow and build a search API for the website. I still want the agent to know which tracks to leave out.

Suppose instead I throw away the website. I'd quite like the agent to ask me if the librarian can have the full export back.

How much of that job I can reliably hand over six months into a project is still a very open question.

What's the change in your project you'd use to put this through hell?
