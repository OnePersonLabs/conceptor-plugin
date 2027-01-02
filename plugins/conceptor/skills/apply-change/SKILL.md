---
name: apply-change
description: Implement an authorized change keeping code and .conceptor/ meaning in agreement (works with or without a prior plan, checks dirty tree/data safety, enforces 2-strike reassessment, and runs post-diff meaning judgment).
---

# Apply a change from `.conceptor/` meaning

1. **Recover and verify workspace safety.** Run [$conceptor:recover-meaning](../recover-meaning/SKILL.md) (or reuse a current plan's frustum). Inspect `git status` to preserve unrelated dirty user edits, and check persisted user-data compatibility before any destructive or surgical removal.
2. **Judge each effect before editing.** Run [$conceptor:judge-change](../judge-change/SKILL.md):
   - `rewording` or `realization`: proceed.
   - `evolution` explicitly requested by the user: record it via [$conceptor:reconcile-and-learn](../reconcile-and-learn/SKILL.md), then implement across all affected consumers.
   - Proposed `break`, unclear evolution, or tripped `reopen_when` premise: hold the affected part, investigate discoverable facts, and ask one self-contained question naming the meaning at stake. Continue independent work.
3. **Reconstruct clean-first (even without a prior plan).** When the design itself is at issue, derive what satisfies the governing **XYZ** behavior from scratch before fitting to **ABC**. Keep what serves that behavior and cleanly retire obsolete subsystems, flags, docs, and dead tests together in the same change.
   - **Two-strike repair circuit breaker:** After two failed repair cycles on the same observable failure (or failures migrating across tests), stop patching and re-run `recover-meaning` from scratch to challenge the underlying implementation premise.
4. **Implement and verify through real consumers.** Run project tests, `node "<skill-dir>/../../bin/conceptor.mjs" diff HEAD --root <repo-root>`, and:
   `node "<skill-dir>/../../bin/conceptor.mjs" check --graph --run-lenses --root <repo-root>`
   Before adapting any failing test, identify the `concept#condition` promise it protected. Preserve coverage of every still-required invariant.
5. **Run independent post-diff judgment.** Run [$conceptor:judge-change](../judge-change/SKILL.md) on the actual `git diff`. On multi-consumer refactors where subagent delegation is available, run this post-diff judgment in a **fresh subagent** given only the user request, `git diff`, and `.conceptor/` (omitting your builder rationale, and treating recent `git log` commit messages or non-source docs as unverified builder claims rather than owner authority) to catch self-rationalized breaks. Update stale Lenses, `Pattern` candidates, or teaching examples via [$conceptor:reconcile-and-learn](../reconcile-and-learn/SKILL.md) within write authority.
6. **Report cleanly.** State what changed, the 1-line Meaning Diff (if any), verification evidence, and what remains unverified or deferred. Caller owns branches, commits, and tracker updates (if an active ticket tool is open and meaning evolved, offer in one line to post the Meaning Diff).
