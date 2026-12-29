---
name: judge-change
description: Judge whether a proposed plan or finished diff keeps, deliberately evolves, or breaks a Conceptor project's accepted meaning. Use before committing a plan and after implementing edits in any project whose root contains .conceptor/.
---

# Judge a change against accepted meaning

Use [the meaning store](../../references/meaning.md) and verbatim `.conceptor/sources/`. Trace disputed rules to the latest applicable human decision even when code, tests, and docs all agree on the same agent guess.

1. **Recover governing context.** Run [$conceptor:recover-meaning](../recover-meaning/SKILL.md) for the request or actual `git diff` (reusing a fresh slice if already gathered). On Git diffs or parallel worktree branches, run `node "<skill-dir>/../../bin/conceptor.mjs" diff [base..head] [--against base..other] --root <repo-root>` to surface relational deltas, silent Lens wipes, negative firewall breaches (`forbids` / `blind_to`), and cross-branch collisions. Resolve discrepancies against `.conceptor/sources/`. Check `conceptor horizon` when a smaller **ABC** step could accidentally paint unanchored North-Star **XYZ** obligations into a corner.
2. **Separate promises from incidental choices.** List every promise the change adds, alters, or removes. Identify anything that loses its sole justifying concept (code, flags, docs, and tests that only existed for a retired assumption) and flag it for removal.
   For each affected relation, inspect comments in its consumers, including unchanged files outside the diff. Compare claims about that relation with the governing human decision. Flag stale claims by path and line, cite the deciding words, and keep accurate comments.
3. **Classify each effect separately** (one request can have multiple verdicts):
   - **rewording**: prose rephrased, meaning unchanged.
   - **realization**: code changes how it delivers unchanged meaning (including stepping **ABC** closer to **XYZ** without weakening **XYZ**).
   - **evolution**: the user clearly and deliberately asked to add, revise, or retire accepted meaning.
   - **break**: the change violates, weakens, or silently loses accepted meaning (or triggers a `reopen_when` premise without addressing it), even if all tests pass.
4. **Hold proposed breaks.** Explain in plain English what accepted promise would be lost, quote the deciding `.conceptor/sources/` words, and propose a clean alternative that serves the user's goal.
5. **Emit a 1-line-per-relation Meaning Diff** whenever meaning evolves or breaks (for example: `"Sessions now own assessment; public exports inherit active holds."`), naming every affected consumer.
6. **Ask self-contained questions when ambiguous.** If a request is ambiguous between `evolution` and `break`, ask one plain question using a concrete case where the readings give different results. State the prior decision, the request, both outcomes, and your recommendation. Keep the accepted decision in force until the user clarifies.
   Example: “You decided that public exports exclude held records. You now want to export every record. I recommend keeping holds private. Should a record on hold today appear in the public export or stay hidden?”
