---
name: apply-change
description: Implement an authorized change in a project whose root contains .conceptor/, keeping code and accepted meaning in agreement. A prior plan is optional.
---

# Apply a change

1. **Recover** the governing meaning with [$conceptor:recover-meaning](../recover-meaning/SKILL.md), or reuse a plan's view when its sources still apply. On resumption, also read the actual Git state and the caller's task context.
2. **Judge each effect** with [$conceptor:judge-change](../judge-change/SKILL.md) before editing. A single request can introduce a decision, leave other promises intact and expose an existing violation.
   - Rewording or realization: implement.
   - Evolution the user asked for: record it with [$conceptor:reconcile-and-learn](../reconcile-and-learn/SKILL.md), then implement it across the affected consumers. If recording reveals another consequence or open choice, update the judgment and meaning diff before editing the affected part.
   - Proposed break, unclear evolution or unresolved dependency: hold the affected part. Investigate facts you can settle. Ask the user only for a remaining decision, naming the meaning at stake. Repair existing violations within scope and flag others. Continue independent work.
3. **Choose the repair from the goal**, even without a separate plan. When the design is at issue, work out what would satisfy the governing behavior from scratch. Compare it with what exists. Keep what serves that behavior and replace the mistaken assumption across its consumers. If fixes keep moving the failure around, revisit that assumption before patching again.
4. **Implement and check** through the real consumers. Use the project's checks and relevant Lens commands. Before changing a failing test, identify the promise it protected. Preserve coverage of every still-required behavior. Check both what should change and what must remain independent.
5. **Judge the actual diff** again. Repair breaks at their source. When the work reveals a reusable dependency, a limit on its scope, a stale Lens or a distinction worth illustrating for the next agent, use [$conceptor:reconcile-and-learn](../reconcile-and-learn/SKILL.md) within write authority even if product meaning stayed fixed. Follow any further consequences. Check and judge the resulting changes before reporting.
6. **Report** what changed, the meaning diff if any, what the evidence shows, and what stays unverified, unsaved or deferred.

The caller owns task tracking, branches, commits and publication.
