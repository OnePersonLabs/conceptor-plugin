# The meaning store

Conceptor treats a project's meaning as the source of truth. Specs, docs, code and tests are all translations of it, and any of them can drift. The meaning lives in `.conceptor/` at the repository root; a project is a Conceptor project when that directory exists. A nested repository or worktree has its own root.

Evidence for this shape: on real Psychord history, agents that worked from recorded meaning broke the user's intent far less often than agents without it (16 of 34 single changes down to 7, and 12 of 32 chained steps down to 0), and a judge step on top of the meaning was the strongest arm. Process machinery around it added cost without measurable benefit. See `experiments/trajectory/README.md` in the Conceptor repository.

## What is stored

```text
.conceptor/
  meaning/   accepted meaning: Concepts, Lenses, Patterns (Markdown + YAML frontmatter)
  sources/   the user's own words, verbatim, with the clarification accepted from them
```

**Sources are the ground truth.** Keep the user's statements verbatim, dated, with where they came from, followed by the accepted clarification an agent derived from them. When a record and a source disagree, the source wins until the user decides otherwise. Never paraphrase a source in place.

**Concept** (`kind: concept`): one named idea the product depends on. Its identity is its relations and invariants, not its wording.

```yaml
---
id: contextual-learning
kind: concept
title: Ability is learned from context, blind to challenge results
status: accepted          # accepted | candidate | retired
conditions:               # checkable promises; the body stays authoritative too
  - id: challenge-blind
    text: Assessment never reads challenge outcomes.
    evidence: runtime     # runtime | static
relations:
  - { type: requires, target: shared-musical-path, status: accepted }   # accepted | observed
  - { type: informs, target: mind-and-body, status: accepted }
---
Why it matters, the reasons, exceptions, examples, and the assumptions that
would reopen the decision. Link the sources that established each point.
```

The body holds the reasons, exceptions and reopening conditions. Requirements stated in prose are authoritative even when no condition names them. Older records may carry a `capability:` block; Conceptor no longer reads its structure, but its `sources` entries are useful pointers to the verbatim statements behind the record.

**Relation types** describe what one concept guarantees to another (`requires`, `informs`, `constrains`, `excludes`, or a project-specific verb). An `observed` relation was seen in code; only an `accepted` one is an obligation.

**Lens** (`kind: lens`): where a concept lives in code. It names conditions (`concept-id#condition-id`), `selectors` with path globs, and optional `checks` (a command plus args the agent can run natively to test a condition). A Lens is a map for finding the code that realizes meaning, not proof that the code is right.

**Pattern** (`kind: pattern`): a reusable approach with examples, counterexamples and alternatives. It stays `candidate` until the user accepts it.

## Statuses carry authority

- `accepted`: the user's decision. Agents follow it and change it only through an explicit meaning decision.
- `candidate`: a proposal or an agent's recommended mechanism. Never treat it as a requirement.
- `retired`: kept for history; it no longer governs. Prefer Git history over archive files.

## What does not belong here

Task status, plans, progress, evidence logs, receipts, review records and work journals. Those belong to the caller's tracker (for example GitHub issues) and to Git history. A meaning file that starts accumulating work exhaust has stopped being meaning.
