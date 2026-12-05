# Conceptor

Conceptor keeps coding agents working from what your project *means*, not just what its code and specs currently say. Specs, docs, code and tests are all translations of the same meaning, and agents rebuild that meaning from whichever translation lands in their context, slightly wrong each time. Conceptor keeps the meaning itself in the repository, and makes every change answer one question: does it keep the meaning, deliberately evolve it, or break it?

## Does it work?

It was tested on Psychord's real history: 17 cases where agents had drifted from the user's intent and been corrected, 10 deliberate changes of direction, and a chain of 16 real commits, all graded blind against the user's own words ([full results](experiments/trajectory/README.md)).

| What the agent had | Broke the meaning, single changes | Broke it, 16-step chain |
|---|---|---|
| Nothing | 16 of 34 | 12 of 32 |
| The user's recorded words as plain docs | 9 of 34 | 3 of 32 |
| Conceptor's concepts plus a judge step | 7 of 34 | 0 of 32 |

These numbers show what an agent does once a decision is on record. The record the 16-step chain turns on was written a month after the fact, on the day of the test; in the real project it was not recorded at the time, and the drift happened. Whether decisions reliably get recorded as they are made has not been tested.

Recording meaning is a large, reliable win. The judge step adds a smaller gain that held in every round but is within run-to-run noise on single changes. Earlier versions also wrapped this in a design-handoff runtime; it added cost without measurable benefit and was removed. The test covers keeping recorded rules on one project of about 30 concepts, not finding unrecorded ones or larger scales. A rerun on Opus (Dec 2026) gave 17 of 32 with nothing and 0 of 32 with the records, whether they were read as plain docs or through the judge step, and the single-change traps no longer separated any arm. On Opus the records are what matters; what the plugin adds on top of them at larger scale is untested.

A second test asked what happens a year in, when a new request quietly collides with an old decision in different words ([results](experiments/implied/README.md)). With 400 decisions of chat still in the prompt, an agent told to check caught 95% of collisions. After that chat was compacted, the way a long session continues, it caught 69%. Records on disk caught 96%, and 100% after the title sweep that test led to in 0.2.1. Raw chat saved to disk and searched did as well as the records at that size.

## How it works

A project uses Conceptor when `.conceptor/` exists at its repository root:

- `.conceptor/sources/`: your own words, verbatim and dated, with the clarification accepted from them. This is the ground truth.
- `.conceptor/meaning/`: Concepts (the ideas the product depends on, with their relations, conditions, reasons and exceptions), Lenses (where each concept lives in code, with optional checks), and Patterns.

[The meaning store](plugins/conceptor/references/meaning.md) describes the format. Task status, plans and evidence logs do not go there: they belong to your tracker and Git.

## Skills

| Skill | Use it to |
|---|---|
| `$conceptor:recover-meaning` | Get the meaning a task stands in: governing concepts, the user's deciding words, relations at risk, where the code lives. |
| `$conceptor:judge-change` | Classify a plan or a finished diff as rewording, realization, evolution or break, with a one-line-per-relation meaning diff. |
| `$conceptor:plan-change` | Plan the clean path from meaning, judge it, and surface any meaning change for you to decide. Authorizes no edits. |
| `$conceptor:apply-change` | Judge the request, implement through real consumers, judge the result, and record any meaning change you asked for. |
| `$conceptor:reconcile-and-learn` | Record an accepted decision: your words into `sources/`, then the owning concept, relations and Lenses. |

In Claude Code, invoke them as `/conceptor:name`. When meaning changes, the meaning diff is what you review: a few lines like "sessions now own assessment, which they did not before", instead of a plan or a diff.

## Install

The plugin is plain skills with no build step. Clone this repository into a permanent folder, then from its root:

```powershell
codex plugin marketplace add .
codex plugin add conceptor@conceptor
```

```powershell
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

Start a fresh session in the project afterwards. To start using Conceptor in a new project, ask the agent to run `$conceptor:reconcile-and-learn` on the first decision you want preserved; it creates `.conceptor/` with your words and the first concept. `examples/clip/` shows a small meaning store with Lenses and checks.
