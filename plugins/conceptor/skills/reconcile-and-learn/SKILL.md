---
name: reconcile-and-learn
description: Record an accepted meaning decision, the user's verbatim words behind it, or a lesson about where meaning lives, in a project whose root contains .conceptor/.
---

# Record meaning

Use when the user accepts a meaning change or clarification, when implementation reveals that a record is wrong or incomplete, or when a discovery changes where future work should look. Format: [the meaning store](../../references/meaning.md).

1. **Save the user's words first.** Add the verbatim statements to the matching file in `.conceptor/sources/` with the date and origin, then the accepted clarification in plain language. Keep what the user said separate from the mechanism an agent proposes.
2. **Update the owning record.** Change the concept that owns the decision: conditions, relations, reasons, exceptions, and what would reopen it. Link the source. Create a new concept only when no existing one owns the idea. Keep `candidate` for anything the user has not accepted.
3. **Keep relations honest.** A relation seen in code is `observed`; it becomes `accepted` only by the user's decision. When a concept retires, check what its translations (code, docs, generated files) still need it for, and propose removing what it alone justified.
4. **Fix the map.** When code that realizes a concept moved, appeared or retired, update the affected Lens selectors and checks so they still find it. Do not narrow a selector to hide a failure.
5. **Retain only reusable lessons.** A Pattern needs examples, counterexamples and alternatives, and stays `candidate` until accepted.

Without write permission (for example in Plan Mode), return the exact unsaved change and its destination instead of claiming it was saved. No task status, evidence logs or review records go into `.conceptor/`.
