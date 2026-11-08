---
name: apply-change
description: Apply an authorized direct change or proposal in a project whose root contains .conceptor/.
---

# Apply a change

Use this skill when the user asks to change a Conceptor project. A prior proposal, issue, or separate planning step is optional.

## Recover the request and meaning

Resolve the selected repository root. Conceptor is active when that root contains `.conceptor/`. Nested repositories and worktrees have separate roots. If the selected root is not active, follow the caller's ordinary workflow without creating Conceptor files.

Read the caller's current request and acceptance criteria, applicable repository instructions, `.conceptor/meaning/`, and the affected source. On resumption, inspect current files, staged and unstaged changes, relevant commits, and applicable evidence. The caller owns task identity, revision, progress, cancellation, and resumption state. Do not create or expect a repository task ledger. Use the direct request's native identity and current request hash for validation; no local identity record is needed. If its scope or prior acceptance is unclear and that changes the action, ask the caller or user.

Keep accepted meaning separate from proposals, observations, and implementation state. A later accepted decision supersedes earlier conflicting intent. Do not let an old request silently restore superseded meaning. When a request establishes or changes accepted meaning, preserve its governing source and reasons in that meaning owner's record.

## Compare intent before editing

Before editing, compare the requested outcome with the relevant governing artifacts and current behavior. Determine whether it changes a promise, requirement, constraint, or interaction. Do not infer equivalence from the edit's size or file type. If meaning changes, reconcile the affected artifacts and complete the required design review before dependent implementation. If meaning is unchanged, reuse applicable design clearance and verification, and update artifacts that describe the edited detail. Complete the change only when the affected artifacts and implementation agree with the accepted intent.

Inspect the affected action, data, persistence, timing, permissions, failure and recovery behavior, and accessibility meaning. Resolve discrepancies from governing sources and accepted decisions; current code does not automatically become the specification. Ask only for an unresolved material decision. See [the comparison and examples](../../references/applying-conceptor.md#compare-intent-before-editing).

When a design commitment is needed, perform [$conceptor:plan-change](../plan-change/SKILL.md) inline under the existing implementation authorization, then execute `handoff` with the reviewed input. Do not require another user planning ceremony. Follow [the handoff protocol](../../references/design-handoff.md) for bindings and recovery. Read the ready result's actual design, selected increment and fresh governing context. Missing capability metadata must be recovered from existing sources within the caller's authority; unresolved product choices remain unresolved.

Reuse a reviewed design only while its request, scope, design, increment and review bindings remain applicable. A narrative claim of prior review is insufficient. A stale scope, request, design or increment requires updated preparation and bound review. Recover a missing saved review from the exact native result or report the gap; do not silently repeat a model evaluation. Reuse verification only for the behavior and inputs it actually covers.

When a handoff is required, only `status: ready` with `format: conceptor-design-handoff/1` supplies implementation context. Missing, stale or blocked required handoffs block dependent edits while independent safe work can continue. Never bypass a configured mandatory Conductor `designHandoff` adapter, including for equivalent wording changes. Native editing tools are not intercepted, so this skill cannot enforce the prerequisite outside this workflow.

## Implement and verify

Before choosing an implementation unit, use [source coverage](../../references/applying-conceptor.md#check-source-coverage) and [the capability comparison](../../references/applying-conceptor.md#compare-the-capability-before-choosing-an-increment). Reuse a supplied comparison while its sources, decisions and boundaries still apply. Account for substantive omissions, compatible scenarios, dependencies and consumers beyond this increment. A direct request can start this reasoning without a separate planning ceremony. Resolve engineering choices from evidence; if a consequential human dependency remains, return that exact decision and pause only dependent work.

Planning discussion alone does not authorize implementation or meaning edits. An explicit meaning correction can authorize reconciliation without authorizing code. Respect host permissions and native Plan Mode. Begin implementation edits only when implementation is authorized. Preserve useful completed work and unrelated changes. The caller owns task tracking and branch, commit, issue, and publication policy.

Use focus, revisit, observation, and reconciliation helpers only when they answer a current question. Revalidate supplied prior observations and receipts against current project and meaning bindings. Conceptor does not retain an evidence cache. Missing history or a missing baseline stays unknown; it does not support a claim or authorize a check.

When evidence invalidates an assumption, the accepted target changes, or repeated failures challenge the design, reassess at the responsible layer. Revalidate a required handoff on resumption and before publication. Ordinary implementation edits do not invalidate design clearance merely by changing code; normal checks and independent code review still qualify the delivered commit. Keep completed execution history in Git and durable product reasons in their meaning owners. Recover from the caller's retained review input, actual files, Git history, and applicable evidence. Conceptor itself persists no task state.

Compare the integrated behavior with the source-grounded capability account, including relevant prose beyond helper conditions. Report what this increment establishes, what it leaves deferred or unresolved, and the evidence for each. Do not report completion of the larger capability from a passing subset.
