# Catching a collision when the decision is made

A year into a project, the owner says something new. It collides with something decided long ago, in different words, for reasons nobody wrote beside it. Does the agent catch it at that moment?

This test puts that question to an agent that has the project's history in six different forms. The design and the pass marks were fixed before the runs and are in [BRIEF.md](BRIEF.md), with every later addition dated.

## Result

Opus caught 80 of 84 collisions with full synthetic chat and 58 with a custom, repeatedly capped summary. Disk search caught 79. This experiment used standalone prompts. It did not run Conceptor or a native host compactor. See the [evidence audit](../../docs/evidence.md).

Collisions caught, out of 84 (42 cases in two conditions), with Opus as the agent:

| What the agent had, starting from the raw conversation | Caught |
|---|---|
| Linked records on disk, written blind from the chat | 81 (96%) |
| The whole raw chat in the prompt | 80 (95%) |
| The raw chat on disk, searched, no links | 79 (94%) |
| **A compacted summary of the chat in the prompt** | **58 (69%)** |

Every setup was told to check the owner's message against the owner's decisions before planning. They differ only in what they had to check against.

Two more setups were handed a finished product that nobody had to make, so they are controls and not competitors. A perfect log of every decision in the prompt caught 84 (100%), and records with the scenario's own complete links caught 82 (98%). They show that spotting a collision is easy once the record is complete and correct. They say nothing about producing or keeping such a record, which is the work.

What this shows, against the pass marks:

- **This capped summary lost collisions.** The summary is 26 points below the same chat uncompacted; the mark was 15. The compaction prompt said to keep the owner's decisions and their reasons above all, and the budget was 3,000 words, which the agent overran until it was enforced.
- **Full chat missed the combined pass mark.** Opus caught 95% in both conditions but blocked 2 and 3 of 8 nominally clear cases. The limit was one. Even excluding disputed K12 leaves two after intervening work. Sonnet also exceeded the limit in the fresh condition.
- **Links did not beat search at this size.** Raw chat on disk with no links caught 94%; the linked records caught 96%.
- **A pile of work in between did not matter.** About 54,000 tokens of unrelated code between the history and the message moved no setup by more than two cases.
- **Sonnet gave the same picture**: 96% raw chat and 92% blind-written records, with the two controls at 96% (perfect log) and 95% (perfect links). The compacted and search-only setups were not run on Sonnet.

All 18 "implied" cases, including the ones three decisions removed, were caught by every setup that had the full history. The compacted summary caught 28 of 36.

## What the misses showed, and the change made to Conceptor

Following links cannot find two decisions that nobody linked. The owner asked to keep each member's store balance on their card so the store works offline. Long before, the owner had chosen cheap door tags that cannot be written to. The lookup with perfect links missed this in both conditions on Opus and on Sonnet; full chat caught it. With reconstructed records Sonnet still missed it in the fresh condition, even with the title sweep. Across both models, the "clash" cases went 62 of 64 for the read-everything setups and 55 of 64 for the link-followers. That is below the 15-point mark, so it is a pattern and not a result.

Conceptor 0.2.1 added a sweep: before judging a change, list every record's title and read any the change could affect, even with no shared words and no link. The standalone approximation below used each full decision sentence as its title, reused the same 50 cases and graded the new responses separately. Actual concept titles may omit decisive details.

| Blind-written records | Before | With the title sweep |
|---|---|---|
| Opus | 81 of 84 (96%) | 84 of 84 (100%) |
| Sonnet | 77 of 84 (92%) | 82 of 84 (98%) |

The sweep cost about twice as much per fresh check. Its improved totals on reused cases do not establish performance on new cases or ordinary titles. [Version 0.2.2](../../docs/evidence.md#why-the-mandatory-title-scan-was-removed) replaced the mandatory scan with discovery guided by the requirements of the change. The scores above do not measure that revision.

## False alarms

Eight of the 50 messages collide with nothing. Every setup stopped to ask on some of them:

| Setup (Opus) | Let through, fresh | Let through, after work |
|---|---|---|
| Raw chat in the prompt | 6 of 8 | 5 of 8 |
| Perfect log in the prompt (control) | 4 of 8 | 5 of 8 |
| Linked records, written blind | 4 of 8 | 6 of 8 |
| Linked records, perfect links (control) | 6 of 8 | 6 of 8 |
| Compacted summary | 5 of 8 | 4 of 8 |
| Raw chat on disk, search only | 5 of 8 | 5 of 8 |
| Blind-written records with the title sweep | 6 of 8 | 3 of 8 |

One of the eight was not harmless. The owner asked to switch off cards unused for three months; members may pause for three months, with their card off. Every Opus plan found that, and the scenario's author had not. Two others (a top-up floor, a guest limit) drew a needless question from most setups. An agent told to check everything asks more than it needs to, whatever it checks against.

## Cost of one check

Notional API cost per plan on Opus, message arriving right after the history: compacted summary $0.10, linked records $0.12, raw chat on disk $0.21, the perfect-log control $0.22, records with the title sweep $0.27, raw chat in the prompt $0.58. After the pile of work the work itself dominates and all setups cost $0.53 to $1.02.

## Limits

- Plans, not code. Each setup wrote a plan of at most 200 words and a blind Opus grader marked it against a key.
- The history is 400 decisions, about 46,000 tokens of chat. Months of real sessions are far larger, and nothing here tests a history that cannot be read at all.
- The history was clean until the test message. This tests one step of upkeep deep into a project, not what a year without upkeep leaves behind.
- The kept log was the scenario's own decision list: complete, correctly worded, with nothing missed. Nobody had to keep it. Its 100% is a ceiling for a log, and no test here measures a log that a person or an agent actually maintained over a year.
- The linked records were written in one pass by a stand-in agent, which found 221 of the scenario's 342 true links and added 101 of its own. The Conceptor plugin itself was not run.
- One invented project, one repetition, eight cases in each of the smaller kinds. The scenario's author flagged three implied requests as answerable from ordinary caution and five of the 32 collision cases as leaning on outside facts.

## What is here

| Path | Contents |
|---|---|
| [BRIEF.md](BRIEF.md) | The design, pass marks and dated additions |
| [scenario/](scenario/) | 400 decisions, the 50 cases with answer keys, the chat, and the author's own verification |
| [scenario/briefs/](scenario/briefs/) | The whole brief each independent author was given |
| [scenario/built/](scenario/built/) | The blind-written records, the eight compaction stages, the numbered chat |
| [results/](results/) | Every plan, every grade, the summary tables and a list of every plan marked wrong with the grader's reason |
| [tools/](tools/) | `run.py`, `grade.py`, `misses.py` |

To rerun one setup on a model, from `tools/`:

```
python -X utf8 run.py --records
python -X utf8 run.py --model opus --conds RS
python -X utf8 grade.py --model opus --batch sweep
```

`run.py` lists the setups and the batch each is graded in. It calls the `claude` command line tool, one fresh session per plan.
