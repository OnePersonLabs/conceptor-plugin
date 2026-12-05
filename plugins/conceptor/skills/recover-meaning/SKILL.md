---
name: recover-meaning
description: Recover the accepted meaning, reasons and the user's own words that govern a task in a project whose root contains .conceptor/. Use when discussing a new requirement, tracing its consequences, resolving ambiguity, entering an unfamiliar area or resuming work.
---

# Recover the meaning a task stands in

Read [the meaning store](../../references/meaning.md) once if its format is unfamiliar.

1. **Reconstruct the goal.** What should someone be able to do? What must change or stay true? Work this out even during discussion, before code exists. If the current design is suspect, derive the behavior from accepted decisions independently of that design.
2. **Find the deciding evidence.** Search record bodies, reasons, examples and exceptions in `.conceptor/meaning/`. Use titles or headings to get oriented when helpful. Read governing passages in context. For a relevant example, ask whether the detail that changed the answer applies here. Check deciding claims against the user's words in `.conceptor/sources/`, searching there directly when the map is thin or contradictory. A missing title match, link or record cannot rule anything out.
3. **Trace consequences.** For each changed promise ask what supplies it, who relies on it and what loses its purpose. Search for the concept ID to find incoming references too. Look beyond existing links by translating the request into requirements in the other area's vocabulary. For example, a new public export raises a question about who may see each item, even before anyone writes the exporter. Check whether earlier choices still work and whether their original reasons still hold.
4. **Find where each effect stops.** Reuse a recorded reason for independence if its premises still hold for this change. Check the actual inputs, behavior and current consumers that matter. A promise of isolation tells you what to verify. Close only that route for that effect. Trace other effects separately. Reopen a route if a premise changes, evidence conflicts, or the change could bypass the boundary. Never infer a connection solely because two things could interact.
5. **Check each affected perspective.** Derive what it should express, then use Lens records to find implementations and checks. Look for new consumers and missing or stale mappings. If the consequences are substantial or uncertain, cross-check from the other end, such as starting at a public output and tracing its inputs. Widen the search where the answer could change the decision. State any remaining uncertainty and what would settle it.

When you grasp a consequential distinction missing from the explanation, use or invent an example while the context is clear. Pass it to [$conceptor:reconcile-and-learn](../reconcile-and-learn/SKILL.md) with the work above, even during discussion. If already recording, continue that pass. Respect current write authority. In read-only work, return the proposed entry and destination.

Return a compact view of what governs this task and why, the user's deciding words, the relations at stake, relevant implementations and open questions. Do not ask the user to repeat what the sources already say.
