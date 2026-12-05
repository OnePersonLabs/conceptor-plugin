---
name: plan-change
description: Plan a change in a project whose root contains .conceptor/ from its accepted meaning, judge the plan, and surface any meaning change for the user. Planning does not authorize edits.
---

# Plan a change from meaning

1. **Recover** the meaning the task stands in with [$conceptor:recover-meaning](../recover-meaning/SKILL.md).
2. **Plan from the intended behavior.** Use the reconstruction to decide what a good design would look like from scratch. Compare that with the existing design. Identify what to preserve, replace and retire together, including assumptions embedded in tests. Cover the whole affected capability. If a smaller first step helps, say what it defers and how it preserves the goal.
3. **Judge the plan** with [$conceptor:judge-change](../judge-change/SKILL.md). Repair any break before presenting.
4. **Present** the plan with its verification, and put the meaning diff at the top when the plan evolves meaning. Ask the user only for decisions the sources cannot settle.

Planning authorizes neither code nor meaning edits. If the user accepts a meaning change, record it with [$conceptor:reconcile-and-learn](../reconcile-and-learn/SKILL.md). Honor the host's Plan Mode and write restrictions. Task tracking stays with the caller (for example a GitHub issue).
