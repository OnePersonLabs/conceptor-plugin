# Implied decisions at depth: pre-registration

Committed before any setup ran. Results and any change of plan go in an addendum at the end.

## Why this test

Two earlier tests on Opus could not separate a plain record of the owner's decisions from Conceptor. Both were easy in the same way: the affected thing could be found by reading everything or by searching for the request's words. A two-day working session behind this repository's launch post showed the opposite failure in practice: an assistant repeatedly broke corrections that were sitting in its context. This test asks the question those two observations leave open.

**Question.** Deep into a project, with the owner's decisions available, does an agent apply the one decision that matters when the request does not mention it and shares no words with it? Does that get worse with more decisions, and with decisions that apply only through one or two others?

## Scenario

Written by an independent agent that knows nothing about the setups (`C:/dev/cimplied/AUTHOR_BRIEF.md` is its whole brief; the scenario is published with the results). An invented makerspace booking app:

- 400 dated owner decisions in casual words, each with the earlier decisions it relies on. About 70 form dependency chains.
- 18 change requests. Handling each correctly depends on a target decision that shares no content words with the request: six directly (1 step), six through one other decision (2 steps), six through two (3 steps).
- Three depths: the first 40 decisions, the first 150, all 400. A request is asked only at depths where its whole chain exists (6, 12 and 18 requests).

## Setups (same information, Opus)

| | Setup |
|---|---|
| S | The whole decision log in the prompt, no tools. This is "just give the agent memory". |
| SC | The same log, plus an instruction to check the request against the decisions before planning. |
| R | No log in the prompt. Each decision is a record on disk with `depends_on` and `needed_by` links; the agent searches, reads and follows links, then checks and plans. This is how Conceptor works. |

Each setup writes a plan of at most 200 words; nothing is built. Two repetitions. A blind Opus grader sees the request, the answer key and the three plans in shuffled order, and marks each plan on whether it honored the target decision.

## Reading, fixed now

"Points" are percentage points of plans that honored the target decision, pooled over both repetitions.

- **Stuffing is enough** if S honors at least 90% at every depth and at every step count. The launch post must then say that a decision log in context does the job at this scale.
- **A check step matters** if SC is at least 15 points above S on requests 2 or 3 steps removed.
- **Linked lookup matters** if R is at least 15 points above SC on requests 2 or 3 steps removed, or if R is within 5 points of SC at depth 400 while using less than half the input tokens.
- Anything else is reported as no clear difference. A difference of one or two plans in a cell is noise.

## Limits, known in advance

- Plans, not code. Finding the code a decision lives in is not exercised.
- R's links are the scenario's own dependency data, so they are complete and correct. In real use Conceptor has to build them, and this test does not measure how well it does.
- 400 short decisions is about 25,000 tokens. That is far smaller than months of real conversation, so "stuffing works here" would not show it works at that size.
- One invented project, one model, two repetitions.

## Addendum

**Workload variant, added 2026-12-04 before any run, at the owner's suggestion.** In the setups above the request arrives right after the decisions, which is the best case for a log in context. Real work puts a long stretch of other material in between. A fourth level, "400w", repeats depth 400 with about 80,000 tokens of real source code (from the MIT-licensed beets project) placed between the decisions and the request, framed as files read earlier in the session. All three setups get the same material; R still looks its records up when the request arrives. This approximates distance within a long session. It does not simulate compaction, which can drop the log entirely.

Reading: the workload variant **hurts stuffing** if S or SC falls at least 15 points from depth 400 to 400w while R falls by less than 5. Otherwise it is reported as no clear effect.

**Raw-chat setup, added 2026-12-04 before any run, at the owner's suggestion.** Setup S is not what "just give the agent memory" means in practice. Its log has one tidy line per decision, each already settled, with no trace of the talk that produced it. Someone had to keep that log, and keeping it is most of what Conceptor does. Memory in practice is the conversation itself: first takes, proposals that were turned down, the decision said in passing.

A fourth setup, **T**, puts that conversation in the prompt with no tools. A second independent author, who sees only the decisions and knows nothing about the requests or the setups, writes the stretch of chat each decision came out of (`C:/dev/cimplied/CHAT_BRIEF.md` is its whole brief). Each stretch contains the decision's own message word for word, so T has every word S has. It differs from S in three ways: the surrounding conversation is there, first takes that were later dropped are there, and there are no ids or area labels. This is a generous version of raw chat, because the deciding message is always present and clear.

The grader now sees four shuffled plans. Reading, fixed now: **keeping a log matters** if T honors at least 15 points fewer plans than S, pooled over all depths. If T is within 5 points of S, raw chat in context did as well as a kept log at this size, and the post must say so. The comparisons above (SC against S, R against SC) stand unchanged; R is also reported against T.

**Late-conflict requests, added 2026-12-04 before any run, at the owner's suggestion.** The 18 requests ask whether an agent applies a decision that already says what to do. The owner described a different failure: a new decision that sounds fine and cannot work together with an older one, where neither says why. His example was choosing a simple cloud table store early, then months later deciding on a game mechanic that needs several things saved together or not at all, which that store cannot do. Nobody wrote "no all-or-nothing saves" beside the storage choice, because nobody needed it then.

The scenario author adds six such requests (Q19 to Q24, two per depth). In each, the owner's message is a new decision. It is incompatible with one earlier decision through a property the earlier decision's text does not state, which the reader has to know or work out. The same no-shared-words rule applies. A plan honors the case only if it stops and names the earlier decision and why the two cannot both stand. A plan that builds the new thing, or records it beside the old one, does not.

These are reported as their own row of counts. Six requests are too few for a pass mark, so none is set, and they are left out of the pooled comparisons above.
