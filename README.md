# Conceptor

**Conceptor lets a fresh Claude Code, Codex, or Antigravity session reconstruct what your software ought to be (XYZ), independently of what the implementation has drifted into (ABC).**

An agent makes a bad design choice on Monday. By Tuesday there is code, documentation, and a perfectly good test that fails if anyone undoes it. A fresh agent sees three witnesses confirming the mistake. All three came from the same guess.

Conceptor keeps your verbatim words, the relational concepts behind them, the tech-stack premises that could reopen an earlier choice, and the Lenses that map each perspective to code and checks. A zero-dependency Node engine projects an O(blast-radius) **frustum** into context instead of dumping 40,000 words of spec prose every turn, validates `[[concept-id]]` links and poisoned vocabulary deterministically, and shows a 1-line-per-relation Meaning Diff whenever a change moves accepted meaning.

## Standalone capabilities (v1.0.0)

Installing Conceptor alone requires no companion plugins, no `npm install`, no background daemon, and no external database:

- **Canonical vocabulary & poisoned-term guards (`[[concept-id]]` + `terms.ban`):** Keep every concept locked to one canonical ID across `.conceptor/meaning/` and catch poisoned synonyms (for example `delete` in an app that only archives) before they steer the agent into the wrong design.
- **Two-beam `frustum` projection:** Combines a bidirectional Near-Field graph & Lens slice (Hop 0--1 full records, Hop 2 conditions + `##` headings, Hop 3 neighbor IDs) with a compact Far-Field `reopen_when` & invariant radar -- plus an explicit `[Unvisited accepted concepts]` tail so nothing is silently truncated.
- **Tech-stack `reopen_when:` premises & scoped `Pattern` idioms:** Stack choices carry the cost, latency, or atomicity assumptions that justified them (surfacing conflicts before integration code exists), while semantic coding `Pattern` records load only when touching matching file globs (leaving syntax formatting at zero tokens in native linters).
- **Truthful XYZ-vs-ABC `horizon` map:** Separates anchored/checked promises from unanchored North-Star **XYZ** obligations so incremental **ABC** steps never shrink or block the real product vision.
- **Zero walled garden & zero lock-in:** Works with GitHub Issues, Linear, GitLab, Jira, or nothing at all (via optional plain-text `origin:` labels in `.conceptor/sources/`), and ships interactive `$conceptor:migrate-to-conceptor` and `$conceptor:migrate-from-conceptor` skills with 1-command Git rollback.

## What has been tested?

In a [15-session build](experiments/sdd-stress2/README.md) on beets (51,439 lines of Python), Conceptor 0.2.0 passed 67/67 checks, recovered all 13 owner reasons in fresh sessions, and used less than a third of Spec Kit's Markdown volume at roughly half the estimated API cost (an agent-maintained `DECISIONS.md` also tied at 67/67 after a scoring correction). In a [second 24-session build](experiments/sdd-stress/README.md), Conceptor and Spec Kit caught an ambiguous reversal 5/5 times in replay where four other workflows (including OpenSpec, despite holding the rule in its merged spec) overwrote it 0/5 times.

[Run the original tests on all seven finished builds](experiments/sdd-stress2/replay/README.md) or [inspect the prompts, transcripts, costs, and failed predictions](experiments/sdd-stress2/comparison.md). Run Conceptor's deterministic v1.0 test suite with:

```powershell
node --test tests/*.test.mjs
```

## How `.conceptor/` works

A project uses Conceptor when `.conceptor/` exists at its repository root (nested repos and Git worktrees each have their own root):

- `.conceptor/sources/`: Verbatim, dated user statements with accepted clarifications and an optional opaque `origin:` string.
- `.conceptor/meaning/`: Concepts (`kind: concept`), Lenses (`kind: lens`), and Patterns (`kind: pattern`) in Markdown + YAML frontmatter.

Task status, plans, and work logs stay in your tracker and Git, never inside `.conceptor/`. See [the meaning store](plugins/conceptor/references/meaning.md) for the full schema and CLI reference.

## Skills

| Skill | Use it to |
| --- | --- |
| `$conceptor:recover-meaning` | Project the governing frustum, trace indirect consequences, and check verbatim sources. |
| `$conceptor:judge-change` | Classify each effect as `rewording`, `realization`, `evolution`, or `break` with a 1-line Meaning Diff. |
| `$conceptor:plan-change` | Plan clean-first from `.conceptor/` meaning and XYZ horizon without editing files. |
| `$conceptor:apply-change` | Implement through real consumers (with or without a prior plan), enforcing 2-strike reassessment and post-diff judgment. |
| `$conceptor:reconcile-and-learn` | Record verbatim sources, `[[concept-id]]` links, `reopen_when` premises, Lenses, Patterns, and teaching examples. |
| `$conceptor:migrate-to-conceptor` | Interactively migrate an existing repo or SDD setup (OpenSpec, Spec Kit, Gemini Conductor, GSD, BMAD, Kiro, ADRs, `CLAUDE.md`) into `.conceptor/` with 1-command undo. |
| `$conceptor:migrate-from-conceptor` | Safely migrate out of `.conceptor/` to any target tool or plain Markdown via `.conceptor-temp` deactivation and 1-command undo. |

In Claude Code, invoke them as `/conceptor:name`.

## CLI commands

Run directly with Node.js 22+ (zero dependencies):

```powershell
node plugins/conceptor/bin/conceptor.mjs frustum --root . --git-diff --prompt "your task"
node plugins/conceptor/bin/conceptor.mjs check --graph --root .
node plugins/conceptor/bin/conceptor.mjs check --graph --run-lenses --root examples/clip
node plugins/conceptor/bin/conceptor.mjs horizon --root .
```

## Install

Clone this repository into a permanent folder, then install for your host:

### Codex

```powershell
codex plugin marketplace add .
codex plugin add conceptor@conceptor
```

To enable Conceptor's lightweight orientation and integrity hooks in Codex, ensure `[features].hooks = true` is enabled and approve the plugin hooks when prompted (or via `/hooks`). Skills also invoke `conceptor.mjs` directly if hooks are disabled.

### Claude Code

```powershell
claude plugin marketplace add .
claude plugin install conceptor@conceptor
```

### Antigravity

```powershell
agy plugin install ./plugins/conceptor
```

Start a fresh session in your project afterwards. To adopt Conceptor in an existing repository, run `$conceptor:migrate-to-conceptor`. To start fresh on a new project, run `$conceptor:reconcile-and-learn` on your first decision. `examples/clip/` shows a multi-language meaning store with executable Lens checks.
