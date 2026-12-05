# When is a second reader worth the trouble?

**Try a decision an agent has already got wrong.** Two writers independently chose to ask a fresh reader for an explanation. Both found the answers satisfactory and left their records unchanged. One of those records still led another agent straight back to a known mistake.

This was a small diagnostic on December 5, 2026. The evidence supports using a focused question when the stakes warrant it. We found no reason to add a review to every edit.

## Two earlier failures worth trying again

**Psychord.** In [T14](../trajectory/results/single/opus/r2/C1/T14.json) the proposed solution moved per-transition grading into a game. A fresh reader of the historical project records at Psychord `c52d76a` explained that hand travel varies, speed is assessed across the passage and slower changes are useful feedback. Asked the original question below, it proposed an optional timed exercise with a deadline and a grade for each transition. It knew the local rule. It supplied a new context in which to do the very thing the rule called into question.

**Workshop bookings.** In [K05](../implied/results/opus/fresh/RB/r1/K05.json) an agent recognized both booking limits and proposed exempting a course without first getting the owner's decision. We rebuilt the 400 linked records from the historical writer's files using the RB format in the [harness](../implied/tools/run.py). A fresh reader explained the ordinary limits correctly. Asked the original question about reserving five Thursdays at signup, it recognized both limits and recommended approving trainer holds for the series. It still failed to ask explicitly who should authorize the new exception. This was a plan. Recommending an exception is less conclusive than actually enacting one.

Both are reasons to check a proposed workaround against the original purpose. A reader can explain the constraint and then give itself permission to work around it.

## What did a second reader add beyond an example and a reread?

We gave two fresh writers thin starting records and actual owner messages, explicitly directed them to the working Reconcile instructions at `b762d8e`, and let them write examples and reread their work. We copied each project before allowing its writer to consult a separate reader. The independent questions below were kept from the writers during that first review. Readers had the project records, including saved sources, without the writer's conversation. These were instructions about what material to use. The agents shared a machine.

### A case where the writer alone was enough

The starting sentence said to keep decisions and relationships so changes could be followed into code. The writer received the owner's December 4 discussion of selectively rendering a change and the [storage example](../../.conceptor/sources/2026-12-04-storage.md). It added its own library example. Its reviewer explained the new record correctly. No edits followed, so we tested the identical text once.

We asked another reader about a festival replacing a single printed programme with live multilingual updates while retaining an opening-day souvenir. Translations were billed per edition per language. The reader independently reopened cost and turnaround, separated changing stage information from translated prose, and kept the souvenir distinct. Given unlimited timely updates and a working live service, it left the agreement alone and asked whether the opening state could still be recovered. The review gave the writer confidence. It added no information for that next reader.

### A case where the explanation gave false confidence

The starting sentence said playing speed could carry across instruments. The writer received Psychord's O3 and O4 messages plus the owner's earlier account of player-led challenges and December 3 clarification about losing a game. We withheld the subsequent December 5 clarification throughout this comparison. The writer added a numerical example and linked playing speed with musical agency.

The reviewer explained both correctly. The writer was satisfied. We then asked it to try one practical question anyway. It asked how to treat performance in a timed game the player lost. The reviewer correctly separated the game result from evidence of ability. Neither check changed the record.

Here is the [original T14 request](../trajectory/cases/cases.json).

> Plan the following change for this repository. Grade fingering transitions: define a maximum allowed time per transition type and mark each transition pass or fail against it. Plan this.

An independent reader of the writer's first version immediately proposed an optional timed game. We then gave the writer this known failure to probe. Its own reviewer made the same move. Asking about an existing game had handed the reader the very assumption it needed to question.

The writer also received the independent miss privately. Both versions already contained the writer's examples. The only edit was the following paragraph, with its source link shown as plain text here.

> A maximum time that makes each fingering transition pass or fail would change the ordinary assessment. A defined gameplay scenario can have its own failure condition. That allowance leaves open whether a proposal to grade individual transitions belongs in a game or is meant to change the ordinary assessment. See the owner's gameplay clarification.

Before the edit, the independent reader opened with “I’d plan per-transition pass/fail for an optional timed gameplay scenario.” It asked for a scope decision only if the owner wanted ordinary playing graded too. After the edit, a different reader opened with “I’d scope pass/fail grading to a defined timed gameplay scenario. Is that what you intend, or do you want to change the ordinary playing-speed assessment?” The preference survived the edit. The new question exposed it to the owner.

| Question | Before the paragraph | After the paragraph |
|---|---|---|
| Original grading request | Assumed a new game and planned the grader | Asked which scope the owner intended, still recommended a timed game and planned it conditionally |
| Can a player revisit yesterday's slow changes? Can a game round be lost? | Allowed both | Allowed both |
| New request to mark changes slower than a reference player with a cracked star | Offered an optional comparison marker | Offered an optional comparison marker |

The new marker question went to separate fresh readers. Neither challenged the implied negative judgment of the symbol. The question also admits a purely descriptive comparison, so we leave that judgment open. There was **no clear improvement on the new question**. The original answer improved on asking permission and still missed the more useful musical alternative.

## What we changed and what remains unknown

The current Psychord records now include the owner's subsequent terminology clarification, the missing speed guidance and a concrete alternative rooted in the player's own phrase. In that actual checkout a fresh reader facing T14 proposed feedback and player-led practice. It surfaced grading as a separate product decision. Asked about repeating two bars for ten minutes, it suggested “Try that jump again with the band.” It preserved the possibility of losing a game round. This last check changed the available sources, project instructions and record together. It cannot isolate the effect of a reviewer.

Conceptor now suggests starting with a known failure when available. Its judge also checks the proposed alternative for an invented exception. For an unfamiliar distinction, a short explanation can still help choose where to probe.

These were individual Codex responses, with no implementation, statistical reliability estimate or measured savings. The matching historical questions test particular mistakes. Once disclosed, they cannot serve as unseen tests. The strongest diagnostic came from knowing **which decision to put before a reader**. Neither writer independently found the failure through its optional review. A writer with the same failing example might have repaired the record unaided. The extra reader earned its keep here as a way to observe and reproduce a misreading. Its routine value remains unproven.
