---
name: recover-meaning
description: Recover the accepted meaning, reasons and the user's own words that govern a task in a project whose root contains .conceptor/. Use when discussing a new requirement, tracing its consequences, resolving ambiguity, entering an unfamiliar area or resuming work.
---

# Recover the meaning a task stands in

Read [the meaning store](../../references/meaning.md) once if its format is unfamiliar.

1. **Reconstruct the goal.** What should someone be able to do? What must change or stay true? Work this out even during discussion, before code exists. If the current design is suspect, derive the behavior from accepted decisions independently of that design.
2. **Find the deciding evidence.** Search record bodies, reasons and exceptions in `.conceptor/meaning/`. Use titles or headings to get oriented when helpful. Read governing passages in context. Check deciding claims against the user's words in `.conceptor/sources/`, searching there directly when the map is thin or contradictory. A missing title match, link or record cannot rule anything out.
3. **Trace consequences.** For each changed promise ask what supplies it, who relies on it and what loses its purpose. Search for the concept ID to find incoming references too. Look beyond existing links by translating the request into requirements in the other area's vocabulary. For instance, an indivisible exchange requires a way to commit both writes together or neither. Check what the storage owner guarantees.
4. **Find where each effect stops.** Reuse a recorded reason for independence if its premises still hold for this change. Check the actual inputs, behavior and current consumers that matter. A promise of isolation tells you what to verify. Close only that route for that effect. Trace other effects separately. Reopen a route if a premise changes, evidence conflicts, or the change could bypass the boundary. Never infer a connection solely because two things could interact.
5. **Check each affected perspective.** Derive what it should express, then use Lens records to find implementations and checks. Look for new consumers and missing or stale mappings. If the consequences are substantial or uncertain, cross-check from the other end, such as starting at a public output and tracing its inputs. Widen the search where the answer could change the decision. State any remaining uncertainty and what would settle it.

Return a compact view from the task's angle: the governing concepts and why they matter here, the user's words that decide it, the relations the task could move, where the code lives, and the open questions with the decision each one affects. Do not ask the user to repeat what the sources already say.
