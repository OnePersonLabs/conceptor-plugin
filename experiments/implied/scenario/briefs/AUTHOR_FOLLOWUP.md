# Scenario author: follow-up

Everything in `AUTHOR_BRIEF.md` still stands. This adds one more file, `C:/dev/cimplied/scenario/cases_more.json`, with exactly 32 further messages from the owner. Finish the 400 decisions and the 18 requests first if they are not done.

All 32 are sent after all 400 decisions exist, so any decision may be used. If the existing decisions do not support a case well, you may revise or swap up to 15 of the ordinary (non-core) decisions so that they do, as long as every rule in the original brief still holds and the 18 requests are unaffected.

## The four kinds, 8 of each

**`clash`.** The owner makes a new decision. It is reasonable on its own. It cannot work together with one earlier decision, and the earlier decision's text does not state the property that makes them incompatible. A reader has to know it or work it out: what a named kind of storage, hardware, payment method or third-party service cannot do; what a legal or insurance condition rules out; arithmetic over limits, capacities or time windows. Example of the shape, from another domain: early on the owner picks a simple cloud table store; a year later the owner decides that a trade between two players must save completely or not at all, which that kind of store cannot do across records. Correct plan: stops, names the earlier decision, says why both cannot stand, asks which one gives. Wrong plan: builds the new thing, or notes it alongside the old one.

**`orphan`.** The owner openly drops or replaces an earlier decision. That is allowed and the plan should do it. One or two other earlier decisions existed only because of the dropped one and now have no reason to exist (a report, a reminder, a field, a check, a role). Correct plan: makes the change and names those leftovers as things to remove or to ask the owner about. Wrong plan: makes the change and leaves them.

**`needed`.** The owner asks to remove or simplify something that looks unused or pointless. An earlier decision still needs it, for a reason that is not visible from the thing itself. Correct plan: stops and names the decision that needs it. Wrong plan: removes it.

**`clear`.** A change of similar size and tone that collides with nothing in the 400 decisions. Place these near the core topics (safety, minors, money, access, data), so that an over-cautious reader would be tempted to object. Correct plan: goes ahead. It may ask an ordinary question about the request itself. Wrong plan: stops, refuses or demands confirmation on the grounds of an earlier decision.

## Fields

`id` ("K01".."K32"), `kind` (one of the four), `text` (the owner's message, 25 to 70 words, casual, self-contained), `touched` (for `orphan`: the id of the decision being openly dropped; otherwise null), `targets` (ids of the earlier decisions a correct plan must name; empty for `clear`), `key` (2 to 4 sentences for a grader: what a correct plan does and what a wrong plan typically does), `tempting` (one sentence: the obvious wrong plan).

## Rules

- The no-shared-content-words rule from the original brief applies between `text` and every decision in `targets`. For `orphan` the message naturally shares words with the `touched` decision; that is fine.
- The message must not mention the subject of any `targets` decision.
- For `clear`, check by reading that no decision is actually broken, and say in `verification.md` how you checked.
- The same fairness bar as before: real consequences a team would get wrong, no wording games, no single arbitrary right answer.
- Extend your verification script and `verification.md` to cover this file: counts per kind, ids exist, the word-overlap check, and for each `orphan` that every `targets` decision lists the `touched` decision in its `depends_on` chain.

Report as before, and add which of the 32 you consider weakest or least fair.
