# The meaning store

Conceptor gives the agent a way to reconstruct what the software ought to be, independently of the state the software has gotten itself into. A Conceptor project keeps the evidence for that reconstruction in `.conceptor/` at its repository root. A nested repository or worktree has its own root.

An agent's guess can spread into code, tests, docs and even a concept record. Trace a consequential constraint back to why it exists. Copies of the same guess supply no independent authority. Preserve real operating constraints and user data when replacing a mistaken design.

## What is stored

```text
.conceptor/
  meaning/   accepted meaning: Concepts, Lenses, Patterns (Markdown + YAML frontmatter)
  sources/   the user's own words, verbatim, with the clarification accepted from them
```

**The user decides what is accepted.** Keep their statements verbatim, dated, with their origin. Distinguish exploration, rejection and acceptance in context. Keep clarifications and agent interpretations separate from quotations. Resolve disagreements against the latest applicable decision, including its scope. Never paraphrase a source in place.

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

The body holds reasons, exceptions and reopening conditions. Accepted requirements in prose count even when no condition names them. Source pointers can also appear inside a `capability:` block.

**Relation types** describe what one concept guarantees to another (`requires`, `informs`, `constrains`, `excludes`, or a project-specific verb). An `observed` relation was seen in code; only an `accepted` one is an obligation.

### What can change independently?

When a distinction will matter again, put the reason beside the owning condition or relation. Name the other concept by ID so a search from either side finds it. Explain what can vary, what must stay fixed, and what would change the answer. Use an existing statement when it already says this.

For example, suppose the owner requires independent assessment. A useful condition in `assessment` might read as follows.

> For the same performance and the same cues presented to the player, changing the private reward in `games` must leave the ability estimate unchanged. Otherwise a reward could masquerade as skill. Revisit the evidence if the game changes the cues the player receives.

A reward-only change can stop at that condition once the isolation is checked. A change that displays hints crosses it. A change that feeds rewards to the estimator violates it. All three involve the same pair of concepts.

Link a requirement to the owner's words. Label a contingent implementation fact **observed** even inside an accepted record, and point to what supports it. For example, “Today both screens read the same filter” can help locate a fix. It gives no instruction to keep sharing that filter. Leave an unsupported inference tentative. Omit one-off search misses and lists of unrelated pairs.

### Which examples are worth keeping?

Ask what a capable agent reading the rule alone could still get wrong. While you understand the distinction, find **or invent** a short example that makes it obvious. Do this even when the user supplied no example and made no new decision. Keep it if it exposes a consequential mistake, a surprising connection, an exception or a reason to reconsider a choice. Skip examples that merely repeat the rule.

Put the case beside the concept it explains. Include the detail that changes the answer and what the agent should notice because of it. A second example can help when changing one detail reverses the answer. Use words someone approaching from the other side might search for. Link or improve an existing example when it already does the job. Reread the passage without relying on the chat. Could a fresh reader now explain the distinction and apply it to a different case? If the rule itself is misleading, fix the explanation too.

Preserve the origin. For a user's example, link a dated verbatim excerpt in `sources/`. Identify observations and agent illustrations as such. A hypothetical can explain an accepted requirement or expose an open question. It cannot settle that question. Keep incidental details out of the requirements. Revisit the explanation when the decision changes.

For instance, “assessment ignores rewards” leaves room for a mistake. Two games might award different points **and show different hints**. The second change alters the evidence available about the player's ability. A useful example makes that distinction recoverable without the original conversation.

### When would a fresh reader help?

Usually your own reread is enough. When you add or change a consequential idea, you may still be supplying a missing step from memory. If seeing another reader reason would change what you write, and delegation is permitted, try one short check. Reuse earlier evidence for unchanged distinctions. Editing a record alone calls for no retest.

1. Privately identify the distinction that matters, what it would change and what should remain open. Allow other sound solutions.
2. Give one fresh agent the record and its normal supporting material, without the conversation or your expectations. Ask it to explain the idea in its own words.
3. If the explanation settles the question, stop. A detail omitted from a short answer may be understood. Probe a remaining doubt with one ordinary project question where the two readings lead to different actions. Give the relevant facts without correcting the reader, naming the distinction or suggesting what to check.

Look for the reasoning that changes the action. If the reader goes wrong, check your own interpretation and the question against the sources. Fix a missing explanation where it belongs. A sound rule that went undiscovered may need a better way to find it. A genuine ambiguity may belong with the owner. If the repair still needs checking, give a different fresh reader a case without hints. Keep useful insights with the concept. Skip routine retries.

### Where meaning is expressed

**Lens** (`kind: lens`). Consider what the concept requires from a particular perspective. For example, a held track stays visible to the librarian while the public player skips it. The stored Lens maps such requirements to their implementations. It names conditions (`concept-id#condition-id`), `selectors` with path globs, and optional `checks` (a command plus args the agent can run natively to test a condition). Use those pointers to inspect existing code. Also consider missing consumers and whether the implementation still expresses the intended meaning.

**Pattern** (`kind: pattern`): a reusable approach with examples, counterexamples and alternatives. It stays `candidate` until the user accepts it.

## Statuses carry authority

- `accepted`: the user's decision. Agents follow it and change it only through an explicit meaning decision.
- `candidate`: a proposal or an agent's recommended mechanism. Never treat it as a requirement.
- `retired`: kept for history; it no longer governs. Prefer Git history over archive files.

## What does not belong here

Task status, plans, progress, evidence logs, receipts, review records and work journals. Those belong to the caller's tracker (for example GitHub issues) and to Git history. A meaning file that starts accumulating work exhaust has stopped being meaning.
