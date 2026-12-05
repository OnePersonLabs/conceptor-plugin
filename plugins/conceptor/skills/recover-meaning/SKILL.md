---
name: recover-meaning
description: Recover the accepted meaning, reasons and the user's own words that govern a task in a project whose root contains .conceptor/. Use when a change is ambiguous, an unfamiliar area matters, or work resumes after a break.
---

# Recover the meaning a task stands in

Read [the meaning store](../../references/meaning.md) once if its format is unfamiliar.

1. Start from what the task must achieve. Find the concepts it names or touches: search `.conceptor/meaning/` for the task's terms and the concept ids they lead to (`rg -n -i 'term' .conceptor/meaning`), and read the matching records in full.
2. Follow relations both ways (records that target this concept are incoming edges) until the next concept cannot change the decision.
3. Sweep for what nobody linked. List every record's title (`rg -n '^title:' .conceptor/meaning`) and read any whose subject the task could affect, even when it shares no words with the task and no relation reaches it. Two decisions that were never connected collide only here: a storage choice and a later feature that needs something that storage cannot do.
4. For every decision-changing point, read the linked verbatim source in `.conceptor/sources/`. Later accepted clarifications supersede earlier ones; candidate records stay proposals.
5. Use Lenses to find the code that realizes the meaning. Current code is evidence of what exists, not proof of what was meant.

Return a compact view from the task's angle: the governing concepts and why they matter here, the user's words that decide it, the relations the task could move, where the code lives, and the open questions with the decision each one affects. Do not ask the user to repeat what the sources already say.
