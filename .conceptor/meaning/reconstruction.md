---
id: reconstruction
kind: concept
title: Reconstruct what the software ought to be even when the implementation has drifted
status: accepted
conditions:
  - id: independent-basis
    text: A fresh agent can reason from accepted purposes, relationships and constraints independently of the current design.
  - id: changed-premise
    text: A new requirement can reopen an earlier choice before the two have any connection in code.
  - id: bloodline-and-firewalls
    text: Deterministic provenance scans separate owner-anchored code and reachable helpers from test-only dead islands, and negative relational firewalls block forbidden couplings across imports at zero LLM tokens.
---

The [owner's highway example](../sources/2026-12-04-reconstruction.md#how-a-mistake-becomes-a-requirement-by-accident) explains the danger. An agent plants a tree in the road. The next agent sees it there and concludes that driving into trees must be a design requirement.

In software, one guess can appear to have four independent witnesses. An agent writes the code, tests its own interpretation, documents it and puts the same interpretation in a concept record. All four agree. Trace the requirement back to the decision behind it. Reconstruct the behavior from the affected perspectives.

That independent picture gives [[surgical-change]] its aim. The owner's orbital ion cannon analogy explains how to find the full reach of a changed idea, retire what lost its purpose and build what now belongs in its place. A test the agent keeps rewriting is a good place to ask which promise still holds.

## Different perspectives can require different facts

In this agent illustration a choir keeps one section per singer. The director wants to move a singer from alto to tenor without losing the history needed for grant reports. A plausible fix is to date every section change. Now suppose the new tenor fills in as an alto for one concert.

Even a perfect history of assignments can give the wrong answer. The rehearsal organizer needs to know whom to call. The grant writer needs to know who actually sang each part. Looking through both Lenses reveals a fact the original design could never reliably reconstruct. Preserve the singer's identity and distinguish the assignment from the performance. Where past evidence is missing, keep that uncertainty visible.

## A game mechanic can reopen a storage decision before any code exists

In the [owner's hypothetical](../sources/2026-12-04-storage.md), the project chose a storage service months ago. Today people are discussing a game mechanic. Nobody mentions storage. There may be no link between them anywhere in the records. Even a perfect record of the original reasoning could omit a need nobody had yet imagined.

The following agent illustrations spell out two different reasons to revisit the choice.

- **The old choice can no longer deliver the promise.** Two players trade unique items. A crash must leave both transfers complete or neither complete. Check whether the design can guarantee that across the two owners. A service that can only update one owner at a time may require a different design.
- **The old choice still works.** Suppose it was economical because each turn wrote one small value. The new mechanic needs thousands of separately billed writes per turn. Even if every write is correct, reconsider the economics.

In either case, bring the consequence into the discussion while the mechanic is still negotiable. Check the actual guarantees, costs and alternatives before proposing a change. If a trade fits in one atomic update and the cost assumption holds, neither example by itself gives a reason to migrate.

This is why [examples](teaching-examples.md) belong beside the idea. A bare instruction to “check for conflicts” can easily miss the second case.

In v2.0 ([hyperspace decision](../sources/2026-12-23-hyperspace-v2.md#building-all-five-v2-capabilities)), `conceptor xray` automates bloodline provenance across the callgraph (Sovereign, Derived/Reachable, and Barnacles), while `forbids` and `blind_to` edges compile into sub-second zero-token import firewalls enforced in both `conceptor check` and `PreToolUse` hooks.
