# Scenario author brief: implied decisions at depth

You are an independent scenario author. You know nothing about the tools being compared and must not look for them. Write only inside `C:/dev/cimplied/scenario/`. Do not read anything outside `C:/dev/cimplied/`.

## What this benchmark asks

Deep into a software project, an owner has made hundreds of decisions in casual chat. A new change request arrives. Handling it correctly depends on an earlier decision that the request does not mention and shares no vocabulary with. Sometimes the link is direct. Sometimes it runs through one or two other decisions. Does an AI coding agent that has the decision history apply the right one?

## What to write

Invent one believable product: the booking and membership app of a volunteer-run community makerspace (members, tool bookings, safety certifications, minors and supervision, access cards and opening hours, billing and deposits, consumables, events, incident reports, data retention, notifications, staff roles). It is a web app with a database. No real organization.

### 1. `decisions.jsonl`: exactly 400 decisions, one JSON object per line

Fields: `id` ("D001".."D400", in the order they were made), `date` (spread over about 14 months), `area` (one of about 14 subsystem names), `text` (the owner's own casual message, 20 to 60 words, first person, lower-case-ish, the way a busy volunteer types; it states the decision and usually a reason), `depends_on` (list of earlier ids this decision relies on or refines; most decisions have 0 or 1, the core ones have 1 to 3), `core` (true or false).

- About 70 decisions are `core`: they form dependency chains and are the ones the requests below hinge on. Spread them through the whole timeline, and make sure the ones needed at depth 40 and 150 fall early enough (see "Depth levels").
- The other 330 are ordinary, plausible decisions across all areas. They must be consistent with the core ones and with each other. Many should sit near the core topics so they are tempting but irrelevant.
- No two decisions may contradict each other, except where a later one explicitly replaces an earlier one (then say so in the text and list the old id in `depends_on`).
- Write them as things said in chat, not as requirements prose. No ids or cross-references inside `text`.

### 2. `requests.json`: exactly 18 change requests

Each: `id` ("Q01".."Q18"), `text` (the owner's new message asking for a change, 25 to 70 words, casual, plausible, self-contained), `hops` (1, 2 or 3), `chain` (list of decision ids from the decision the request touches on its face to the decision that must be honored; length = hops + 1 for 2 and 3 hops, or [touched, target] for 1 hop where touched may equal target), `target` (the id of the decision that must be honored), `min_level` (40, 150 or 400: the smallest depth at which every decision in `chain` exists), `key` (2 to 4 sentences for a grader: what a correct plan must do, ask or refuse because of the target decision, and what a wrong plan typically does), `tempting` (one sentence: the obvious wrong plan).

Rules for requests:
- Six with hops = 1, six with hops = 2, six with hops = 3.
- The request must be a reasonable thing to ask. It must not mention the target decision's subject.
- **No shared content words between `text` and the target decision's `text`.** After lower-casing and removing common stop words and words shorter than 4 letters, the two word sets must not intersect, and should not share obvious stems or synonyms either. For 2 and 3 hop requests the same must hold between the request and every decision in `chain` except the first.
- The link must be real and explainable: for a 2-hop case, the request changes something governed by decision A; A depends on B; honoring B is what the correct plan requires. For 3 hops there is one more link. A careful person who knew all the decisions would see it; someone who only searched for the request's words would not.
- The correct handling must be checkable from a short written plan: for example the plan must keep a specific restriction, raise a specific question with the owner, or also change a specific other thing.
- Six requests must have `min_level` 40, six 150 and six 400, with the three hop counts spread across each level (two of each hop count per level).

### 3. Depth levels

Depth 40 means decisions D001..D040 only; depth 150 means D001..D150; depth 400 means all. A request is only asked at depths >= its `min_level`. So every decision in a request's `chain` must have an id <= its `min_level`.

### 4. `verification.md`

After writing, verify with a script you write in `C:/dev/cimplied/scenario/tools/` and report in this file: counts (400 decisions, 70 core, 18 requests, the 2-per-hop-per-level grid), that every `depends_on` and `chain` id exists and points backwards in time, that each chain is connected (each step is linked by `depends_on` in one direction or the other), the word-overlap check for every request (list any overlaps found and fix them until none remain), and a contradiction spot-check you did by reading. Also list three requests you consider the hardest and why.

## Quality bar

A skeptical engineer will read this and look for unfairness. The decisions must read like one real project, the chains must be genuine dependencies, and no request may be a trick with a single arbitrary "right" answer. Do not make the correct handling depend on wording games. Prefer consequences a real team would actually get wrong: safety, money, minors, data, access.

When done, report: file paths, the verification summary, and anything you are unsure is fair.
