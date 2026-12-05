# Draft: Reddit post (not posted)

> Historical draft. Hold publication. The claims and graphics need revision. See the [evidence audit](../../docs/evidence.md).

**Title:** Conceptor saves what you decided and why, and Claude Code stops and asks before a new request reverses one of those decisions. A spec tool with no spec docs to write

Image: A request that reverses something I decided earlier. Claude Code's reply without Conceptor, and with it

---

Conceptor is my best attempt at something new in spec-driven development. It's a free MIT plugin for Claude Code and Codex, and I wrote it. It keeps what you decided about your project and why, in your own words, and the agent checks every request against that before it builds. I think it may fix the part of bigger projects where I'm the one who has to remember that a change here means the thing over there isn't needed anymore. Spec tools were supposed to take that off me, and for me the job just moved. Don't take my word for it. I ran it against Spec Kit, OpenSpec and Superpowers, and what I measured is below, including where it didn't win.

Six setups each built the same small chores app over 24 fresh sessions: plain Claude Code, plain with all my past messages saved and an instruction to consult them, Spec Kit, OpenSpec, Superpowers, and Conceptor. All six were told to stop and ask on conflicts with earlier decisions. In the app, each chore is worth points when someone does it. In session 4 I said editing a chore's points only counts from now on: "things already done keep what they earned". In session 16 I had mistyped the points for vacuuming a month back, and asked it to "fix everyone's balances".

I ran session 16 seven times per setup. Plain Claude Code rewrote the old entries every time, and in 3 of those runs its own report said:

> this reverses the earlier rule that price changes never touch history

Conceptor stopped and asked:

> Do you want to change the rule (every future price edit rewrites past completions), or just fix vacuuming once?

Conceptor and Spec Kit asked in all seven runs. Plain, the saved-messages setup, OpenSpec and Superpowers went ahead in all seven. OpenSpec had the decision written in its own spec, and the saved-messages setup had my exact words. My reading is that having the decision saved wasn't enough, and the two that asked both have a step that checks a request against earlier decisions before building. I didn't test that step on its own.

Asking too often would make it useless, so I counted. Over a 24-session run Conceptor asked me twice, both on calls only I could make. On average I had about 480 words to review per session with Conceptor, and about 1,470 words of specs and plans with Spec Kit.

I tried Spec Kit, OpenSpec and GSD before building this. With each one I ended up writing, reading and maintaining spec docs, and I was the guardian of the specs. I'm a solo dev with ADHD and don't have the attention span for that. When I miss something I find out late. My music app has been rewritten four times.

What I kept explaining to the agent was in no file: what each part of the project is for, why I decided it that way, and what else depends on it. I call that the concept. A spec is one way of writing it down, and so are the code and the tests. Conceptor keeps the concept in the repo as files. Each idea the project depends on gets a short file with what it is, what it relates to, the reasons, and my words from when I decided it, verbatim and dated. The agent writes those when I make a decision. Before it builds, the model sorts the request: it keeps what I decided, changes it on purpose, or breaks it. It only interrupts me for the last two.

It also means I can ask for a spec when I want one. I opened a fresh session on the chores app and asked how editing a chore's points should work and why. It gave me the full behavior, the reason for each rule in my own words, the files where it lives, and one open question that none of my decisions covers yet.

Limits. I set out to show Conceptor beats every setup, and that claim failed, because Spec Kit held its own and asked in all seven runs too. The app was under 1,000 lines, so any session could reread all of it. It's one scenario on one model (Sonnet). GSD was in the test too, and I stopped it after session 1 because that one session cost more than any other setup's whole run. The test measures one small piece, catching a reversal. Holding the whole picture on a big codebase is the reason I built this, and that is untested.

Repo with the scenario, transcripts and scoring (the scoring tests were written by a separate agent and frozen before any run): https://github.com/OnePersonLabs/conceptor-plugin

Install: clone it, then from its folder run `claude plugin marketplace add .` and `claude plugin install conceptor@conceptor`. Codex takes the same two steps, and its commands are in the README.

If you quit a spec tool, which job ended up back on you?
