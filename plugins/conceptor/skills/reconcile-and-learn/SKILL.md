---
name: reconcile-and-learn
description: Record an accepted meaning decision, the user's verbatim words behind it, or a lesson about where meaning lives, in a project whose root contains .conceptor/.
---

# Record meaning

Use when the user accepts a meaning change or clarification, when implementation reveals that a record is wrong or incomplete, or when a discovery changes where future work should look. Format: [the meaning store](../../references/meaning.md).

1. **Preserve authority.** For a new decision, save the user's words verbatim with date and origin under `.conceptor/sources/`. Keep accepted clarifications separate. Reuse existing sources. An implementation discovery alone needs no new user statement. Preserve conflicting evidence. If accepted decisions still conflict after checking scope and later clarifications, resolve the choice with the user before superseding either.
2. **Check the consequences.** Use or extend the view from [$conceptor:recover-meaning](../recover-meaning/SKILL.md), even during discussion. On first use start with the available words. Return new consequences and open choices to the caller. When a concept retires, propose removing what it alone justified.
3. **Keep reusable reasoning at its owner.** Update the existing condition or relation and link its evidence. Name the counterpart by ID. Include what depends on what, where the effect stops, why and when to reconsider. Revise stale reasons and check references that relied on them. Skip incidental nonmatches. Distinguish accepted decisions, observed implementation facts and tentative ideas as described in the store. Create a concept only for a distinct idea with no existing owner.
4. **Fix the map.** When code that realizes a concept moved, appeared or retired, update the affected Lens selectors and checks so they still find it. Do not narrow a selector to hide a failure.
5. **Retain only reusable lessons.** A Pattern needs examples, counterexamples and alternatives, and stays `candidate` until accepted.

Without write permission (for example in Plan Mode), return the exact unsaved change and its destination instead of claiming it was saved. No task status, evidence logs or review records go into `.conceptor/`.
