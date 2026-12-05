# Conceptor

Conceptor helps a coding agent work out what a change means across your project before it starts patching code. The idea is to treat code, tests and docs as different expressions of the same underlying concepts. The goal is for the agent to work out which parts to keep, replace or remove when a concept changes, even when the existing implementation has gone badly off course.

For example, a radio station kept some tracks out of public view. Seven sessions later the owner asked for a different JSON format and mentioned that the export would feed the station website. The agent using Conceptor asked whether the export should now hide those tracks. It implemented the answer and recorded the connection. Four sessions later it checked the export again when holds gained expiry dates.

Think of a Lens as a way of looking at a concept. What does a hold mean for the player? Skip the track. For the librarian? Keep showing it. The agent records where those promises show up and how to check them. When the meaning changes, it can use those records to revisit the affected parts. The agent also works backwards from new requirements to find decisions that nobody previously connected. For instance, making an export public gives it an audience constraint even before anyone updates the map. Finding every consequence still depends on the agent's judgment.

## What has been tested?

That example comes from a [15-session build](experiments/sdd-stress2/README.md) with a simulated owner on a real music manager. The harness explicitly asked Claude Code to use Conceptor 0.2.0. The agent built its own records. In fresh sessions it later explained 12 of 13 behaviors and all 13 owner reasons. Saving the owner's messages also preserved all 13 reasons. An agent-maintained decisions file and Spec Kit matched Conceptor on final product checks after correcting a scoring error.

In a [second build](experiments/sdd-stress/README.md), Conceptor and Spec Kit both caught an ambiguous reversal that four other workflows missed. How often the agent will catch distant consequences without your help, and when maintaining explicit links beats a simpler log, remain open.

The [evidence audit](docs/evidence.md) traces both builds and three narrower experiments. It explains why the Psychord replay cannot establish historical prevention and which tests would settle the remaining questions.

## How it works

A project uses Conceptor when `.conceptor/` exists at its repository root:

- `.conceptor/sources/`: your own words, verbatim and dated, with the clarification accepted from them. This is the ground truth.
- `.conceptor/meaning/`: Concepts (the ideas the product depends on, with their relations, conditions, reasons and exceptions), Lens records (which implementations express those requirements, with optional checks), and Patterns.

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
