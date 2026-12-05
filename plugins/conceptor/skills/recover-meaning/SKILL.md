---
name: recover-meaning
description: Recover the accepted meaning, reasons and the user's own words that govern a task in a project whose root contains .conceptor/. Use when discussing a new requirement, tracing its consequences, resolving ambiguity, entering an unfamiliar area or resuming work.
---

# Recover the meaning a task stands in

Read [the meaning store](../../references/meaning.md) once if its format is unfamiliar.

1. Work out what must become true, what must stay true and which assumptions may no longer hold. Do this even during discussion, before code or a link exists. Search the bodies of relevant records in `.conceptor/meaning/` and read the governing records in full.
2. Trace each changed promise in both directions. What supplies it? Who relies on it, including records that point here? What would lose its purpose? Follow each affected relation until the next one cannot change the outcome.
3. Look for new dependencies by translating the request into requirements on other parts of the project. For example, exchanging two items as one indivisible move requires a way to commit both changes together or neither. Look up who owns writes, what guarantees they provide and why that mechanism was chosen. Search using that area's vocabulary, including reasons, exceptions and source passages. A missing link or an empty search settles nothing. Check that each proposed connection actually applies here. A constraint on one device, audience or workflow may be irrelevant to another. Trace supported connections the same way. When applicability is unknown, give the conditional consequences and identify what would settle it.
4. For each affected perspective, derive the required behavior. Use Lens records to locate implementations and checks. Look for missing consumers and stale mappings. Current code is evidence of what exists. Verify deciding claims against the user's words in `.conceptor/sources/`. Later accepted clarifications supersede earlier ones. Candidate records stay proposals.
5. If an important dependency remains uncertain, broaden the search around that question. Inspect a wider inventory when it can resolve the uncertainty. State what remains unknown and how it affects the decision. Reuse this work until the request, evidence or implementation changes.

Return a compact view from the task's angle: the governing concepts and why they matter here, the user's words that decide it, the relations the task could move, where the code lives, and the open questions with the decision each one affects. Do not ask the user to repeat what the sources already say.
