# What Michael wants a developer scrolling Reddit to recognize

You get months into a project with coding agents. You know far more about what you're building than you did on day one. Yet making a fairly fundamental change now feels practically impossible. You spend days watching the agent repair things that shouldn't even exist anymore. Eventually you're digging through the original chats trying to piece together enough of the design to start the damn thing over. Again.

**Report it straight.** Michael described the clickbait and ion cannon draft at `c0f5662` as “sounds too much like ai and dances around instead of getting to the stuff that matters to me (them)” and “let's report it straight with max punch per token they gotta read”. Michael clarified the opening's job. “we don't need to stay funny we got the click we have milliseconds to earn the next milliseconds”. Lead with what a fresh agent can reconstruct independently of the implementation. Explain why that changes how much of the design it can rethink. See [the latest corrections](#current-draft) before reusing an old pitch. Michael also asked for an explicit “you want evidence, here you go”. Michael expects “trust me bro” and ruled out the private music app as public evidence. A reader cannot inspect that project. Drop the 153-file example and the link to the internal audit from the pitch. Lead the evidence with something a skeptic can run on public code. Give them the prompts, raw results, failed predictions and the strongest simpler baseline. Give the reader one decision they can follow from the original request to the running software. Let the reader follow links for the long stories.

Both extremes have failed. “Links decisions to code” sounds like a small convenience. “Keeps the project coherent” leaves the work to the reader's imagination. Spell out who maintains the design as it evolves, how a fresh agent can recover it even when the code is wrong, and who works out the full consequences of changing it. Skip the comedy setup, staged dialogue, “lose the plot”, “biggest problems” and “whole picture”. Explain the idea directly, in the spirit of Michael's Bend example. Keep optical analogies out of the opening.

## Read this before drafting again

* **The restart was a defeat.** Our December 5 draft offered “I want to be able to throw away half my code.” Michael never wanted that. By the time a restart seemed necessary, even the specs had drifted. The session logs were the last place left to recover what he'd worked out. Keep this as background. Don't sell him a nicer way to start over.
* **The ambition has two halves.** He wants to think out loud, change his mind, switch agents and still be able to ask what any feature is supposed to do and why. Then he wants to change something fundamental and have the agent work out the consequences across the project, including what can finally go. Either half alone sells this short.
* **Keep the strongest formulation from the later Codex conversation.** “Your idea gives the agent a way to reconstruct what the software ought to be, independently of the state the software has gotten itself into.” [Why that matters](reconstructed-intent.md#reconstruction-explicitly-endorsed-december-4-2026). Yesterday's bad guess can have tests, docs and a fresh agent defending it by breakfast.
* **Make the change visible.** What would we have built if today's decision had been true from the start? Which parts would look different? Which wouldn't exist? What else still needs the old behavior? A reader should see how the agent can get its bearings before dismantling anything.
* **Keep the opening short.** Michael liked the question about how many times you’ve restarted a project in an earlier body. His follow-up was essentially “if you know you know.” That approval did not extend to a title about avoiding a restart.
* **Write the post for someone with no reason to care who made it.** An unfamiliar repo asks for time, tokens and trust. A tiny win over a named competitor rarely earns those. A big, recognizable problem and a result the reader can inspect might. Give the best comparison its due where the comparison matters.

## How to read the history

Numbers below are physical lines in the local Claude Code Conceptor conversation beginning `c28a5964`, through line 23260. They include queued messages delivered while Claude was working. Those contain several reversals missing from the ordinary user turns. Quotes are short selections. The surrounding judgments paraphrase the discussion. A candidate in a list received no endorsement unless the reply says so. Dates and files in this repo also preserve versions of the actual drafts.

The conversation moved back and forth between three pieces. A rejection of an image headline often left the entire body intact. An assistant changing a file or announcing a winner tells us what it shipped to the draft. Michael's next relevant reply tells us whether it landed.

## Title pitches and what happened to them

| Pitch or family | Feedback worth keeping | Source lines |
|---|---|---|
| “I benchmarked OpenSpec, Spec Kit, Superpowers and GSD over 24 fresh sessions…” | The post asked for effort before giving a reason to read. It promised a broad comparison then dwelled on OpenSpec. Michael stopped reading. | 7112–7153, 7239–7321 |
| “I set the same trap for 6 AI coding setups…” and the later “Tell your agent a rule, then ask for the opposite weeks later.” | A rule about what? Why would I care? The generic incident sounds like ordinary AI forgetfulness. A reader needs to recognize their own mess. | 7250–7285, 7412–7470, 9096, 9222, 9800–9911 |
| “Every change my agent made was locally valid, and together they wrecked my project.” Also the hand-maintained map and the June-to-October repeated rule. | Michael supplied the underlying problem of remote effects. “Map” invites a literal reading. The repeated rule shrank the story again. The dramatic image in this round got its own criticism below. | 9240–9519, 9766–9911 |
| “Spec-driven development made me the guardian of my own specs.” Followed by a tool list, a count and a twist. | Keep “guardian of the specs” in the body. The absurdity is real. Drop the recognizable setup, benchmark, stat, kicker rhythm. A contextless 7/7 could be counting ostrich genome variants. Meaningful numbers are fine. | 9898–10372, 14029 |
| “A Claude Code plugin that stops your agent from quietly building over decisions you already made.” Also an OpenSpec-specific image. | Still ambiguous, too sassy in a familiar machine-written way, and the OpenSpec emphasis misrepresented a problem he'd also hit with Spec Kit and GSD. It's unclear which headline drew which part of this response. | 10790–10932 |
| “A Claude Code plugin that lets you talk to your project instead of maintaining spec docs.” Then a plugin that records decisions and checks requests. | Ordinary chat already sounds like talking to a project. Michael proposed pitching Conceptor as a contribution in its own right. He considered “concept-driven development,” then worried another X-driven methodology would lose even him. His playful ingredient line was “concepts relationships and lenses oh my.” | 11262–11517 |
| “Fellow cynical devs, this plugin definitely solves all your problems, for sure this time” | Michael suggested the joke, liked it for a while and later preferred the bigger problem up front. The enthusiastic “you might have nailed it” followed the broader idea at 14093. It was never blanket approval of every line. He eventually cut the extra joke. | 11721, 13407, 14093–14240, 14480, 17652–17689 |
| “Coding agents lose the plot once your project gets big. I think I solved it.” | **Closest at the time. Later rejected.** This got the scale and confidence right. “Keeps what your project means” underneath was empty to a stranger. After the title was restored Michael said it “doesnt grab me either I've seen a million of posts like that.” | 14240–14480, 14650, 17234–17318 |
| The babysitter, the pile of leftovers, the repo that can explain any feature, and “I got tired of telling Claude Code ‘no, we decided against that already’…” | Simulated readers liked versions of these. Switching to the last one was a regression for Michael. “Tells you what it's going to do” sounds like plan mode. The cleanup, recall and feature-list variants that followed all felt smaller than the problem. | 14433–14650, 15710–15736, 17100–17274, 17426–17592 |
| **Michael's own later title** was “I solved some of your biggest problems, with proof. You're welcome.” | This is the level of conviction and cheek he was reaching for after the watered-down variants. Keep it available. The evidence under “with proof” subsequently changed. The old draft lost its case. | 17592–17689, 22980–23225 |
| “I want to be able to throw away half my code without losing everything we figured out writing it” | The later Codex attempt made the recovery ordeal sound desirable. Michael called the first pass interesting and had only started reading the body. Do not infer a verdict on the rest. | Codex draft `31b84ae` and December 5 reply |

The [venue sample](../experiments/sdd-stress/post/venue-titles.md) compared well-received and ignored posts. It supplies examples of how people talk there. A model's ability to paraphrase a line tests intelligibility. Neither source gets to overrule what the author actually wanted. See 10408, 13112–13251, 13498, 14768, 15095–15155 and 17220–17318.

## Body pitches and the parts to keep

| What came up | What the next writer needs to understand | Source lines |
|---|---|---|
| Build a substantial project by talking through it | Decisions arrive as questions, examples, objections, little yeses, qualifications and reversals. Even a good summary loses some of that. Novel ideas can quietly revert to their most conventional interpretation. Carry the settled idea, its reason, an illuminating example and the original words forward while they're clear. | 5190–5231, 5488, 18334, 19942–19943 |
| An “actually conversible project” | Ask how a feature ought to work today and get the relevant specification back. Change your mind in the same conversation. Portability matters when the next capable model is in a different tool. | 8339, 19503 |
| “Squeezed the balloon” and “guardian of the specs” | Formal specs moved the tedium. He was still the person saying “by the way, that means the thing over here is no longer needed.” Let the reader hear an agent volunteer a consequence the owner didn't mention. Dry humor works when the situation is already ridiculous. | 8339, 9564–9630, 10066–10113, 14522–14650 |
| “This is gonna sound a little wild but bear with me (I brought receipts)” | Michael's proposed introduction to the real idea. Imagine the project as interrelated concepts and the code as a rendering. Give a familiar example immediately. Preserve the thought. Edit his dictation freely. | 17888–18040, 18334–18458 |
| Lenses | A lens is a perspective. A hold means skip the song for playback, leave it out for listeners and show it with a reason to staff. Code, tests and docs express the consequences. The saved Lens can point to those places. Calling the implementation itself a lens drew an emphatic correction. | 18106–18196 |
| The orbital view and selective rebuild | Michael supplied the [orbital surgical laser analogy](../.conceptor/sources/2026-12-04-orbital-ion-cannon.md#the-two-sounds), right down to the two sound effects. A project can outgrow the agent's ability to stumble onto distant effects. Reading everything on every change has a cost too. We have no general scaling result. | 5230, 5619, 9630, 12886–12947, 17973, 18196–18291, 18459–18467 |
| “Rewriting the same test fifty times” | Stripped of its cause, this sounds like a testing annoyance. The whole area may need replacing. The agent spends days fixing intermediate states, including tests for code it should delete. Michael liked the shorter rewrite once it restored the cause. | 18334, 18497–18498, 18585–18688 |
| A change whose consequences share no search terms | Dropping a design system may remove the only reason for generated CSS. Conversely, an apparently unused sound may still have a planned use. A new game mechanic may require transactions that an earlier storage choice cannot support, even before the integration exists. These are useful illustrations. Label hypotheticals. Keep private project history out of a public reproduction. | 9681, 19058–19422, 20120 |
| Skeptical readers and a cheap exit | Anticipate “couldn't I do that with a file?” and “how do I know this would help me?” Answer where relevant. Link the evidence and the [one-prompt replay](../TRY_IT.md). Michael's optional invitation was “Does this solve all your problems and feed your cat?” | 11549–12136, 13648–13649, 22685 |

## Image pitches and why they stalled

| What was on the image | Michael's reaction and the design consequence | Source lines |
|---|---|---|
| Six setups, seven dots each, reading and cost. “Twelve sessions after a rule was set, who asked before breaking it?” | He couldn't tell what the headline and first rows were about. The later three-card “You tell your AI agent a rule” still required caring about an unspecified rule. A phone reader can't borrow context from the bottom. | 7482–7720, 7751–7946, 8496–8565, 9222 |
| “Each change makes sense on its own. Together they quietly undo what you decided.” Later “In June you told your agent the rule. In October you're typing it out again.” | “Improvement” followed by “still doesn't land” applied to the **earlier image headline only**. It sounded dramatic but hard to place. Repeating a rule months later sounds ordinary. | 9344–9519, 9766–9911 |
| “OpenSpec had the decision in its own spec. It built right over it, 7 times out of 7.” Later tool-neutral setup labels and two result graphics. | The first singles out one tool. The replacements asked readers to decode the experiments. At 13337 he specifically identified the images as the problem. | 10260–10865, 11086, 13287–13361 |
| Four comparisons in one graphic. “Conceptor caught what Spec Kit caught” with reading and cost claims. | He liked being able to see comparisons at a glance. “Same catches” sounds like “sooo it sucks the same ways?” The full table belongs behind a link. The [audit](evidence.md) also rules out reusing the old cost and reading claims as stated. | 13648–13965, 17815–17888 |
| “The proof.” First tile about stopping and asking. Other tiles covered reading, answering questions and cost. | His “vaguecore” complaint was about the image heading. He liked the compact presentation. Later he rejected even punchier variants of the first tile. They advertised something he could plausibly request with a line in an instructions file. | 17696–17888, 22591–22685 |
| Replacement tiles about drift and compaction, plus a tiny disclaimer about a log | The footer blurred entirely different experiments. A reader would dismiss the project before understanding the comparison. Move methods to the evidence and make the visible claim accurate on its own. Relabeling a series can't rescue an unsupported headline. | 22729–22980, 23075–23225 |
| Codex's three-session radio timeline | Michael found it too roundabout to earn the next few seconds. The radio story can still do work in the body. The image has to say what someone gets on **their** project before asking them to understand ours. | Codex draft `31b84ae` and December 5 reply |

## What we can put under the pitch

The [audit](evidence.md) supersedes the old launch copy. In particular, the replay with a reconstructed missing decision tells us what a reader can do once that decision is available. Claiming the plugin prevented the original failure would erase the very omission that made the replay interesting.

Separate a supplied ideal log, a set of saved messages and a log an agent actually maintained under a standing instruction. They answer different questions. The last is a credible alternative in the station experiment. We still need a comparison over months of messy conversation, evolving dependencies and real recovery work to estimate what each costs the owner.

The [two station changes](../experiments/sdd-stress2/two-futures.md) are now working examples. The same decision can survive the removal of its implementation. The same implementation can outlive the reason for a decision. In the latter case the owner even kept one behavior for a new reason. The next agent could tell the difference. Use that to make the larger idea intelligible. Leave room for a reader to judge how much it would help on a substantially harder project.

## December 5 follow-up

Michael said the title about avoiding the “fuck it, start over” stage (`c1b2393`) didn't catch him or relate to him immediately. He suggested going more direct. The [game image](reddit-change.png) felt disconnected from the product and the game came out of nowhere. He specifically liked the four data panels in the old `contrast.png` and wanted the data updated. That preference applies to the presentation. The old claims still need the corrections in the audit.

The [radio timeline](reddit-radio.png) goes with the earlier draft in `d3473bc`. The [question chart](reddit-evidence.png) shows the two parts of the answer scores. Keep these as previous attempts.

## The direct comparison and its limits

The draft at `34987b1` names Spec Kit and OpenSpec and says what connects a decision in chat to a change in code. The opening gives the reader the payoff of having the agent work out what else a reversal affects. Three simulated readers understood the title in isolation. Two picked it from seven. They wanted to see where the links come from, how they stay current and an actual change. Their reactions tell us what they expected. Michael called it “much closer” and said it still “massively undersells what the thing actually does.” Keep the directness and widen the promise.

He floated “Forget spec driven development,” “Concept projection,” the entropy spirals that kill big projects, “Everything you wanted from SDD, ideal for ADHD,” “I just solved your biggest problems … You're welcome” and “just click the bait because I can't write a title that does this thing justice.” These are directions he proposed. He hasn't endorsed an exact new title. He is willing to sound ambitious and funny. A claim about what he wanted from SDD gives him room to do that. A claim about beating every named tool would need evidence we don't have, especially for GSD.

## Current draft

Use the [short description](reddit-projection.png) and the table in the [Codex preview](reddit-codex.md). The earlier ClaudeSkills thread was deleted. Michael liked the personal introduction but wanted the directness of the Bend example. Explain what someone can do in their existing repo, then put inspectable results within reach. The original four-panel image opened with scores before readers knew what was being tested.

The [two comparisons](reddit-conflict.png) explain the conflict before the score and keep the record size and cost panels. Five replays ask about one conflict. The other columns describe a different app. The [diagram](reddit-design.png) and [silent video](reddit-film.mp4) illustrate what gets removed, rebuilt and preserved. Their [source example](../experiments/sdd-stress2/two-futures.md) includes the controls. Keep the detailed story behind a link.

## Earlier comparison draft

Pair the [post](reddit.md) with the [comparison graphic](reddit-comparison.png) and [first comment](reddit-first-comment.md). The [short explanation](reddit-projection.png) ([editable text](reddit-projection.html)) tries the style of the Bend example separately. Both are drafts.

**What the opening has to get across.** The project exists independently of any particular attempt to implement it. A fresh agent can reconstruct what the software ought to be, even if the code, tests and docs agree on the same mistake. That gives it a basis for rethinking the design from scratch and rebuilding just the parts that need it. Say that plainly. Use the public example to show how a change reaches beyond what the user asked for. The example demonstrates one consequence. It can't settle the larger question of how much rework this saves.

**How we got here**

* “Maintain my specs from our conversations” (`6c4bfd3`) lost Michael in the first couple of sentences. “yet another sdd, so what *click out* (as a reddit scroller)”. Earlier simulated readers understood the task. That was too low a bar.
* Michael asked us to recover his own draft. At line 17973 he wrote “This is gonna sound a little wild but bear with me (I brought receipts): To understand what this is, imagine your project exists primarily as interrelated concepts, and your implementation (code) as a rendered image of your conceptual model.” The rest of that message is a request for an example. At 18196 and 18291 he explained selective rebuilding and indirect effects. The [longer Claude version](https://github.com/OnePersonLabs/conceptor-plugin/blob/72282dc661c151bcdf1cfab7e0de8238b653b684/experiments/sdd-stress/POST_DRAFT.md) is a later edit. Its claims about search and scaling go beyond our evidence.
* Three simulated readers picked “I want to change my mind about one thing … and have my coding agent tell me what else I just changed my mind about.” They also read “re-render” as code generation. Michael ruled out leading with changing his mind. It sounds as ordinary as managing specs and misses the bigger idea. His judgment settles that choice.
* “If AI is going to write the code, I want to edit the ideas the code is made of” got closer to making the ideas primary. Michael showed Bend, which states its ambition, mechanism and consequence in plain English. Our 3D scene, light and moving shadow made readers translate a second problem first. Michael called it “too baffling and analog ambiguous”. Keep the direct claim and the receipts. Skip the analogy and the request for patience.

## Previous pitch, superseded by the request for a straight report

The draft at `c0f5662` paired Michael's short “Just click this bait” title with the comparison image. The opening gave the agent the orbital view and the ion cannon. Monday's mistake explained why anyone would want one. The reader had to get through both sounds and an ADHD joke to reach much of the useful information.

This choice depends on the image being visible. A simulated reader would have passed over the title alone, recognized the tools in the graphic and read on to see what the links buy over a plain file. Michael hasn't picked a final title. For a text-only post, keep the earlier option from `4bb44fc` handy.

> I built what I wanted spec-driven development to be. I get to think out loud and change my mind for six months. The coding agent has to keep the whole damn project straight.

An alternative closer to Michael's own joke is “I think I figured out how to build big, complicated shit with coding agents without the whole project slowly disintegrating. Just click the bait. I'm terrible at titles.” The comparison image supplies the SDD context for that one.

Michael also proposed “Conceptor: The Orbital Ion Cannon that solves the biggest failures developing the biggest projects”. That led to this proposed line.

> Conceptor gives your coding agent an orbital view of what your project is supposed to be. And an ion cannon for what it’s become.

Keep [the second sound](../.conceptor/meaning/surgical-change.md) in Conceptor’s own records. The agent traces the shape of the change through the whole project, cuts away what no longer belongs and paints in what should exist now. A punchline that ends with blowing up the project accidentally sells another restart. Michael asked to preserve the idea in Conceptor.

Michael's shortest pitch is “Conceptor: Just click this bait and thank me later.” With that title the comparison image has to identify the product in the feed. The combination with an ion cannon opening was tried and superseded.

Use the [four panels from one project](reddit-comparison.png) with the [full comparison](../experiments/sdd-stress2/comparison.md). A reader checking the image and post together noticed that two runs were easy to miss. The image now says which five it shows and notes the tie with saved messages. The [updated original layout](../experiments/sdd-stress/post/contrast.png) keeps the historical replay and the simulated chat if those are the topics under discussion. The three experiments there answer different questions.
