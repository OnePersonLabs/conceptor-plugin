---
name: recover-meaning
description: Recover the accepted meaning, reasons, and verbatim user words governing a task in a project whose root contains .conceptor/. Use when discussing a new requirement, tracing consequences, resolving ambiguity, entering an unfamiliar area, or resuming work.
---

# Recover the meaning a task stands in

Read [the meaning store](../../references/meaning.md) once if its format is unfamiliar.

1. **Reconstruct the goal independently of current code.** Work out what should be true (**XYZ**) even during discussion before code exists. If the current implementation (**ABC**) is suspect, derive intended behavior from accepted decisions rather than copying existing code or tests.
   Accepted prose still governs when no structured condition names it.
   Trace apparently independent witnesses back to their origin. A test,
   implementation and spec copied from one guess carry one inference.
   Check the actual speaker, date, scope and subsequent corrections.
   A newer quote may be a suggestion or a rejection. Resolve it in context.
2. **Run deterministic slice projection (Step 2a).** Run:
   `node "<skill-dir>/../../bin/conceptor.mjs" slice --root <repo-root> --git-diff --prompt "<concise task summary>"`
   (`frustum` is an alias for `slice`; add `--files <paths>` or `--terms <ids>` when known.) For major pivots or retirements, also run `strike --preview "<pivot>" --root <repo-root>` to preview dead files, orphaned witness tests, transplants, reopened constraints, and `reopen_when` tripwires before touching code. Inspect the Near-Field slice (Hop 0--1 full records, Hop 2 conditions and `##` headings, matched Lenses and Patterns), any `ban:` warnings, the `reopen_when` / Far-Field radar, and the `[Unvisited accepted concepts]` tail.
3. **Perform semantic backward-translation (Step 2b -- mandatory).** A missing link, title match, or omitted unvisited concept cannot rule out a collision. Translate the request into requirements in other domains' vocabularies (for example, making an export public raises audience/visibility rules; adding offline balances raises physical storage/tag assumptions; adding multi-player trades raises atomicity/cost `reopen_when` premises). Search `.conceptor/meaning/` bodies and `.conceptor/sources/` directly when the frustum is thin, contested, or lists potentially relevant unvisited concept IDs.
   Follow omitted near-field IDs, clipped passages and unshown citations to
   their records. Compare earlier and later statements in their own scope.
   Filename dates help locate corrections. They cannot establish which
   decision applies or the order of undated statements.
4. **Trace where each effect stops.** Reuse a recorded `stops_at` or independence boundary only when its premises still hold for this change. Reopen a boundary if inputs, cues, or assumptions change.
5. **Inspect affected perspectives and checks.** Use matched Lens `selectors` and `checks` to locate implementations while looking for missing consumers or stale mappings.

When you grasp a consequential distinction missing from the record, pass a compact example to [$conceptor:reconcile-and-learn](../reconcile-and-learn/SKILL.md) within current write authority.

Return a compact view of governing `[[concepts]]`, deciding verbatim words, `reopen_when` premises at stake, relevant Lenses/Patterns, and open questions. Do not ask the user to repeat what `.conceptor/sources/` already states.
