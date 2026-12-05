# Conceptor

**Conceptor gives the agent a way to reconstruct what the software ought to be, independently of the state the software has gotten itself into.**

An agent makes a bad design choice on Monday. By Tuesday there's code, documentation and a perfectly good test that fails if anyone undoes it. A fresh agent sees three reasons to preserve the mistake. All three came from the same guess.

Conceptor keeps your words, the ideas behind them and the relationships that make those ideas work. The agent can use that record to work out what the software should do, then compare it with what exists. Sometimes the right fix is to replace a whole piece of the design and retire the tests that only made sense under the old assumption.

That same reasoning helps when you deliberately change the product. In one test, a radio station kept some tracks out of public view. Seven sessions later the owner asked for a different JSON format and mentioned that the export would feed the station website. The agent using Conceptor asked whether the export should now hide those tracks. It implemented the answer and recorded the connection. Four sessions later it checked the export again when holds gained expiry dates.

Think of a Lens as a way of looking at a concept. What does a hold mean for the player? Skip the track. For the librarian? Keep showing it. The agent records where those promises show up and how to check them. When the meaning changes, it can use those records to revisit the affected parts. The agent also works backwards from new requirements to find decisions that nobody previously connected. For instance, making an export public gives it an audience constraint even before anyone updates the map. Finding every consequence still depends on the agent's judgment.

## What has been tested?

That example comes from a [15-session build](experiments/sdd-stress2/README.md) with a simulated owner on a real music manager. The harness explicitly asked Claude Code to use Conceptor 0.2.0. The agent built its own records. In fresh sessions it later explained 12 of 13 behaviors and all 13 owner reasons. Saving the owner's messages also preserved all 13 reasons. An agent-maintained decisions file and Spec Kit matched Conceptor on final product checks after correcting a scoring error.

In a [second build](experiments/sdd-stress/README.md), Conceptor and Spec Kit both caught an ambiguous reversal that four other workflows missed. How often the agent will catch distant consequences without your help, and when maintaining explicit links beats a simpler log, remain open.

The [evidence audit](docs/evidence.md) traces the builds, a real Psychord refactor and the limits of each comparison. Two smaller checks explored [how agents find a relevant decision](experiments/navigation/README.md) and [whether a fresh agent catches a new violation of an old rule](experiments/navigation/independence.md).

## How it works

A project uses Conceptor when `.conceptor/` exists at its repository root:

- `.conceptor/sources/` keeps your own words, verbatim and dated, with accepted clarifications. An idea you explored can differ from what you eventually decided.
- `.conceptor/meaning/`: Concepts (the ideas the product depends on, with their relations, conditions, reasons and exceptions), Lens records (which implementations express those requirements, with optional checks), and Patterns.

A decision can live in the text of a concept. Suppose changing how a race time looks on a scoreboard must leave the winners alone. Record why. The timer decides ties to the millisecond, even when the screen rounds to tenths. A future agent can check that every podium still uses the timer, leave the scoring rule alone and catch a new podium that accidentally reads the screen.

Sometimes the agent only understands an idea after a long conversation. While it still has that context, Conceptor asks it to leave the next reader a short example of what they might otherwise get wrong. The agent can invent the example and label it as an illustration. See [Conceptor's own storage example](.conceptor/meaning/reconstruction.md#a-game-mechanic-can-reopen-a-storage-decision-before-any-code-exists). A new feature can make an old choice worth revisiting even when everything still works.

[The meaning store](plugins/conceptor/references/meaning.md) describes the format. Keep task status, plans and evidence logs in your tracker and Git.

## Skills

| Skill | Use it to |
|---|---|
| `$conceptor:recover-meaning` | Get the meaning a task stands in: governing concepts, the user's deciding words, relations at risk, where the code lives. |
| `$conceptor:judge-change` | Classify a plan or a finished diff as rewording, realization, evolution or break, with a one-line-per-relation meaning diff. |
| `$conceptor:plan-change` | Plan the clean path from meaning, judge it, and surface any meaning change for you to decide. Authorizes no edits. |
| `$conceptor:apply-change` | Judge the request, implement through real consumers, judge the result, and record any meaning change you asked for. |
| `$conceptor:reconcile-and-learn` | Preserve decisions, sources, relationships and examples that make the reasoning clear to a fresh reader. |

In Claude Code, invoke them as `/conceptor:name`. When meaning changes, the agent summarizes the changed promises and who depends on them. You can review those decisions before digging into the implementation.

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
