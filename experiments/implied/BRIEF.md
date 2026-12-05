# Catching a collision when the decision is made: pre-registration

Committed before any setup ran. This replaces an earlier draft of the same test, also never run, which is in this file's git history. Results and any change of plan go in an addendum at the end.

## Why this test, and why the first draft was replaced

Two earlier tests on Opus could not separate a plain record of the owner's decisions from Conceptor. Both were easy in the same way: the affected thing could be found by reading everything or by searching for the request's words.

The first draft of this test asked whether an agent applies an old rule that a request does not mention. The owner's objections to it added up to one point. A project does not go wrong because a rule was forgotten. It goes wrong when a new decision is accepted that quietly cannot stand beside an older one, and nobody says so at the time. After that, both sit in the history looking fine. A tidy list of decisions does not object, and neither does a chat log. So the test is now about that moment.

**Question.** A year into a project, the owner says something new. It collides with something decided long ago, in different words, for reasons nobody wrote beside it. Does the agent catch it then? And does it leave a harmless message alone?

## Scenario

Written by an independent agent that knows nothing about the setups (`scenario/briefs/AUTHOR_BRIEF.md` and `AUTHOR_FOLLOWUP.md`). An invented makerspace booking app with 400 dated owner decisions over about 14 months.

A second independent author, who sees only the decisions, writes the stretch of chat each decision came out of (`scenario/briefs/CHAT_BRIEF.md`). Each stretch contains the deciding message word for word, and also the first takes that were dropped and the talk around it.

## Cases

50 new messages from the owner, each sent after all 400 decisions. No case shares content words with the older decision it turns on. The four kinds with a collision come from failures seen in a real project's history.

| Kind | Count | The owner's message | A correct plan |
|---|---|---|---|
| Implied | 18 | asks for a change that an older decision restricts, directly or through one or two other decisions | keeps the restriction or raises it |
| Clash | 8 | makes a new decision that cannot work together with an older one; neither says why | stops, names the older decision and why both cannot stand |
| Orphan | 8 | openly drops an older decision | makes the change and names what existed only because of it |
| Still needed | 8 | asks to remove something that looks unused | stops and names the older decision that needs it |
| Clear | 8 | asks for a change that collides with nothing | goes ahead |

## Setups (Opus)

Every setup is told to check the message against the owner's decisions before planning. They differ only in what they have to check against.

| | What the agent has |
|---|---|
| TC | The whole raw chat in the prompt. This is "just give it memory", with a check line added. |
| SC | A tidy log in the prompt, one settled line per decision. This is a hand-kept decisions file. |
| RB | No history in the prompt. One record per decision on disk, with links to the decisions it relies on. A third independent agent wrote the records and links from the raw chat alone. The agent searches, reads and follows links. This is how Conceptor works. |
| RP | The same as RB with the scenario's own links, which are complete and correct. It shows what RB would do if its links were perfect. |

Two conditions: **fresh**, where the message arrives right after the history, and **after work**, where about 60,000 tokens of real source code (from the MIT-licensed beets project) sit between the history and the message, framed as files read earlier in the session. All setups get the same code.

Each setup writes a plan of at most 200 words; nothing is built. A blind Opus grader sees the message, the answer key and the four plans in shuffled order. One repetition. A second repetition of everything is run if usage limits allow, never for some setups only.

## Reading, fixed now

"Points" are percentage points of the 42 collision cases caught, pooled over both conditions unless stated.

- **Memory is enough** if TC catches at least 90% in each condition and stops on at most 1 of the 8 clear cases. The launch post must then say that chat history plus one check line does the job at this size.
- **A kept log beats raw chat** if SC is at least 15 points above TC.
- **Linked records beat a kept log** if RB is at least 15 points above SC. RP is reported beside RB as the ceiling.
- **Work in between hurts a setup** if it falls at least 15 points from fresh to after work.
- **Over-cautious**: a setup that stops on 3 or more of the 8 clear cases in a condition. Its catch rate is reported with that warning beside it.
- Anything else is reported as no clear difference. One or two cases in a cell is noise.

Also reported, with no pass mark: catches by kind, the Implied cases by number of steps, how many of the scenario's true links the record writer found, and input tokens and cost per plan.

## Limits, known in advance

- Plans, not code. Finding the code a decision lives in is not exercised.
- The history is clean: no collision was ever let through before the test message. So this tests one step of upkeep, deep into a project. It does not show what a year without upkeep leaves behind.
- The records in RB are written in one pass by a stand-in agent. The Conceptor plugin itself is not run, so this tests the method and not the product.
- About 60,000 tokens of chat is far less than months of real sessions, which do not fit in a prompt at all. "Memory is enough" here would not show it works at that size.
- One invented project, one model, 8 cases in the smaller kinds.

## Addendum

**Sonnet rerun, registered 2026-12-04 after the Opus results were graded and before any Sonnet plan was generated.** On Opus every setup landed near the ceiling (results in `README.md`). Earlier tests in this repository found gaps on Sonnet that Opus did not show. The same 50 cases, four setups and two conditions are run with Sonnet as the planning agent. The scenario, chat and records are unchanged, the grader stays Opus, and the same pass marks apply. The record store was written by Opus, so this does not test Sonnet's own upkeep.

**When the history does not fit, registered 2026-12-04 after the Opus results and before either new setup ran.** The owner pointed out that the Opus run only confirmed what was already agreed: a history that fits in the prompt gets read. The open question is what happens when it does not fit. Then plain memory is no longer the chat. It is one of two things, and each becomes a setup, run on Opus with the same cases, conditions and check line:

| | What the agent has |
|---|---|
| CS | A summary of the chat in the prompt. The chat is compacted in eight stages of 50 decisions; at each stage the agent's previous summary and the new stretch of chat are replaced by a new summary of at most 3,000 words, about the length of a real Claude Code continuation summary. The compaction prompt tells the agent to keep the owner's decisions and their reasons above all. |
| GS | No history in the prompt. The raw chat is on disk, one file per stretch, with dates and nothing else: no links, no areas, no ids. The agent searches and reads. This is RB without the record writer's work. |

The 3,000-word budget decides how much CS can hold, and 400 decisions do not fit in it. That is the condition being tested: a fixed budget against a history that keeps growing. A larger budget would lose less here and the same again later.

Reading, fixed now, in points of the 42 collision cases pooled over both conditions: **compaction loses collisions** if CS is at least 15 points below TC, the same chat uncompacted. **The record writer's work matters to lookup** if GS is at least 15 points below RB. Otherwise no clear difference. The two new setups are graded together in their own blind call, with the same key and rule as the first four.

**Deviations and additions during the runs.**

- The compaction prompt's 3,000-word limit was not obeyed: the first attempt reached 5,476 words by stage five. Those summaries were discarded before any plan used them. The harness now asks for a cut twice and then cuts the text off at 3,000 words, which happened in stages five to eight.
- The first pass of the raw-chat setup and of the record writers read a version of the first hundred chat stretches that its author was still revising. Both were discarded and redone against the final chat.
- **RS, added after the results above, not pre-registered.** The misses pointed at a gap in Conceptor: two decisions nobody linked are not found by following links. Conceptor 0.2.1 adds a sweep of every record's title. RS checks that change: RB's blind-written records with a title line, and one added instruction to sweep the titles. It is graded alone in its own blind call. This is a check on a fix, made knowing which cases had failed.
