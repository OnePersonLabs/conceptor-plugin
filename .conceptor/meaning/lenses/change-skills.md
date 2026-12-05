---
id: change-skills
kind: lens
title: How Conceptor guides a change with or without a separate plan
status: accepted
conditions:
  - reconstruction#independent-basis
  - reconstruction#changed-premise
  - surgical-change#reach
  - surgical-change#rebuild
selectors:
  - id: discovery
    patterns: [plugins/conceptor/skills/recover-meaning/SKILL.md, plugins/conceptor/skills/judge-change/SKILL.md]
    role: trace-effects
  - id: design
    patterns: [plugins/conceptor/skills/plan-change/SKILL.md, plugins/conceptor/skills/apply-change/SKILL.md]
    role: choose-and-realize-the-change
  - id: continuity
    patterns: [plugins/conceptor/skills/reconcile-and-learn/SKILL.md, plugins/conceptor/references/meaning.md]
    role: maintain-the-map
---

When changing how agents do [surgical work](../surgical-change.md), follow a request through **both entry points**. Someone can ask for a plan or go straight to implementation. An improvement confined to planning can leave the second agent patching the design it inherited.

Recovery and judgment help both agents find what a changed premise reaches. Check whether each path lets the agent derive a replacement from [the intended behavior](../reconstruction.md) when the design itself is wrong. Application also has to check the result through the consumers. Learning carries changed reasons and locations into the next session.

For a concrete check, use the two endings of the station example. Can the agent carry an obligation to a new implementation in one case and reconsider it on the surviving implementation in the other? Can a fresh session tell why? Merely locating the export in both cases leaves those questions unanswered.
