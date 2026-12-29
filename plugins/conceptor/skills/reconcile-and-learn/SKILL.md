---
name: reconcile-and-learn
description: Preserve decisions, verbatim sources, canonical [[concept-id]] links, reopen_when premises, Lenses, Patterns, and teaching examples in a project with .conceptor/. Use during discussion, clarification, or after edits whenever a future agent could miss a hard distinction.
---

# Record meaning in `.conceptor/`

Follow [the meaning store](../../references/meaning.md). Update only what the discovery warrants.

1. **Preserve verbatim human authority.** For a new or clarified decision, save the user's words verbatim with date and optional opaque `origin:` (for example `chat 2026-12-22`, `Linear ENG-142`, `GitHub #42`) under `.conceptor/sources/`. Keep clarifications separate from earlier quotes. Never paraphrase a source in place or fabricate a quote.
   Check authorship and intent before recording acceptance. An issue body,
   relayed message, generated summary or example can quote another speaker.
   Keep uncertain interpretations as candidates. Preserve the actual
   decision and the reason it applies to this case.
2. **Trace consequences.** Extend the view from [$conceptor:recover-meaning](../recover-meaning/SKILL.md) even during discussion. When a concept retires, flag everything it alone justified for removal.
3. **Write sharp, canonical records.** Apply the **5-rule falsifiable condition guide** (Rule 0: no invented precision) from [meaning.md](../../references/meaning.md). Reference related concepts with `[[concept-id]]` or `[[concept-id#condition-id]]`. Record `reopen_when:` triggers for stack/cost/scaling premises, `stops_at:` boundaries for independent concerns, and `terms.ban` for poisoned vocabulary. Distinguish `accepted`, `candidate`, and `observed` status honestly.
4. **Capture the hard distinction while clear.** Add or refine a compact teaching example beside the concept whenever a fresh agent could otherwise misapply the rule. Label agent illustrations as illustrations. For an especially subtle new distinction where delegation is permitted, optionally run one fresh-reader check.
5. **Maintain Lenses and Patterns.** Update affected Lens `selectors` and `checks` when implementations appear, move, or retire (never narrowing a selector to hide a failure). Record reusable semantic idioms as `kind: pattern` (`status: candidate` until accepted) with `concepts`, `examples`, `counterexamples`, `alternatives`, and `lens` / `paths`.
6. **Validate deterministically.** Run:
   `node "<skill-dir>/../../bin/conceptor.mjs" check --graph --root <repo-root>`
   Fix any broken `[[concept-id]]`, relation target, or source citation before finishing.

Without write permission (such as in Plan Mode), return the exact unsaved entries and file paths instead of claiming they were saved. Never store task lists, progress logs, or review transcripts in `.conceptor/`.
