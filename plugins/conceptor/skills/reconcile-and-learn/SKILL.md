---
name: reconcile-and-learn
description: Preserve decisions, sources and discoveries in a project with .conceptor/. Use during discussion, clarification or correction when you grasp something a future agent might miss. Write a telling example yourself if useful, even without a new decision or code change.
---

# Record meaning

Follow the [meaning store](../../references/meaning.md). Update only what the discovery warrants.

1. **Preserve authority.** For a new decision, save the user's words verbatim with date and origin under `.conceptor/sources/`. Keep accepted clarifications separate. Reuse existing sources. An implementation discovery alone needs no new user statement. Preserve conflicting evidence. If accepted decisions still conflict after checking scope and later clarifications, resolve the choice with the user before superseding either.
2. **Check the consequences.** Use or extend the view from [$conceptor:recover-meaning](../recover-meaning/SKILL.md), even during discussion. On first use start with the available words. Return new consequences and open choices to the caller. When a concept retires, propose removing what it alone justified.
3. **Keep reusable reasoning at its owner.** Update the existing condition or relation and link its evidence. Name the counterpart by ID. Include what depends on what, where the effect stops, why and when to reconsider. Revise stale reasons and check references that relied on them. Skip incidental nonmatches. Distinguish accepted decisions, observed implementation facts and tentative ideas as described in the store. Create a concept only for a distinct idea with no existing owner.
4. **Explain the hard part while you understand it.** What might the next agent get wrong from the record alone? If it matters, use or invent a compact [example](../../references/meaning.md#which-examples-are-worth-keeping). Put the setup, deciding detail and consequence beside the idea. Check it against the sources. Label your own illustration and preserve open questions. An illustration alone changes no decision. If a consequential new distinction still seems easy to misread, consider a [short check with a fresh reader](../../references/meaning.md#when-would-a-fresh-reader-help).
5. **Fix the map.** When code that realizes a concept moved, appeared or retired, update the affected Lens selectors and checks so they still find it. Do not narrow a selector to hide a failure.
6. **Distinguish a reusable method.** A Pattern needs examples, counterexamples and alternatives, and stays `candidate` until accepted.

Without write permission (for example in Plan Mode), return the exact unsaved change and its destination instead of claiming it was saved. No task status, evidence logs or review records go into `.conceptor/`.
