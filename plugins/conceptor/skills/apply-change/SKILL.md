---
name: apply-change
description: Implement an authorized change in a project whose root contains .conceptor/, keeping code and accepted meaning in agreement. A prior plan is optional.
---

# Apply a change

1. **Recover** the governing meaning with [$conceptor:recover-meaning](../recover-meaning/SKILL.md), or reuse a plan's view when its sources still apply. On resumption, also read the actual Git state and the caller's task context.
2. **Judge the request** with [$conceptor:judge-change](../judge-change/SKILL.md) before editing. Size and file type never establish that meaning is unchanged: `Save` → `Save changes` can be a rewording; `Save` → `Save automatically` changes when data is saved.
   - Rewording or realization: implement.
   - Evolution the user asked for: record it with [$conceptor:reconcile-and-learn](../reconcile-and-learn/SKILL.md), then implement it across the affected consumers. If recording reveals another consequence or open choice, update the judgment and meaning diff before editing the affected part.
   - Break, unclear evolution or unresolved dependency: hold the affected part. Investigate facts you can settle. Ask the user only for a remaining decision, naming the meaning at stake. Continue independent work.
3. **Implement** through the real consumers, using the project's normal tools and checks. Lens `checks` are ordinary commands; run the ones that cover what changed.
4. **Judge the result**: run the judge again on the actual diff. A passing test does not show that meaning held. Fix any break at its source. Leave unresolved outcomes explicitly unverified.
5. **Report** what changed, the meaning diff if any, what the evidence shows, and what stays unverified or deferred.

The caller owns task tracking, branches, commits and publication.
