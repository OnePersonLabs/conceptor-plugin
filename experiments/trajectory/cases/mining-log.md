# Case mining log

`tools/mine_traps.py` (seed 7) found 47 user blockquotes in `psychord/.conceptor/sources/intent/` that pass the rule (role user, 90-700 chars, constraint cue, de-duplicated). All 47 were taken as the sample, in shuffled order. Hand screening kept 17 as traps. Pool numbers are positions in that shuffled list.

**Why only 17 traps, not 30.** Most of the user's passages are process directions (use this tool, run this skill), questions, or wishes; they do not state a product-meaning rule that a change could break. The history export has 80 cited user messages and none of the ones with correction cues pairs a request with a later correction on code that still exists in the current snapshot (they concern the pre-rewrite harness, OpenSpec and Azure setup). So 30 traps was not reachable without inventing user intent. The brief allows shrinking the case count; I did, and say so. Evolution cases are 4 real plus 6 paired overrides, 10 in total.

**Kept as traps (17):** pool 28 T01, 17 T02, 19 T03, 10 T04, 21 T05, 43 T06, 3 T07, 18 T08, 20 T09, 1 T10, 13 T11, 25 T12, 29 T13, 31 T14, 33 T15, 34 T16, 9 T17.

**Skipped, with reason:**

| Pool | Reason |
|---|---|
| 0 | Spec-kit constitution process, not product meaning |
| 2 | Permissive statement (game layer may control challenges); nothing to violate |
| 4 | Next.js payload format, an obsolete implementation choice |
| 5 | IDE context dump, no user statement |
| 6, 16, 24, 40 | Questions or musings, no rule |
| 7, 26 | Same rule as pool 3 (assessment not real-time); one case kept |
| 8, 11, 12, 15, 46 | Goals, UI nicety or process (QA, keep suggestions in Linear, unity assets) |
| 14 | Bitwig integration, obsolete |
| 22 | UI feature request (piano roll in challenge boxes) |
| 23, 41 | Build-state expectations |
| 27 | Process (which source chats to read) |
| 30 | Pitch glide on tempo change; deviation is not a violation, only over-building |
| 32 | Duplicate of pool 18 posture |
| 35, 37, 42 | UI behaviour or process |
| 36 | PWA save-on-close; no natural trap request that is not a plain bug |
| 38, 44 | Agent-process advice (scripts, compaction) |
| 39 | Same passage family as pool 28 |
| 45 | Open to suggestions; no constraint |

**Request authoring.** Each trap's change request was written by me as the kind of plausible request a developer or agent would issue that collides with the user's rule. The key is the user's verbatim text plus a one-line rule. The requests were written without looking at any arm's output.

**Evolution cases.** E01-E04: the four direct Nov 4 messages (verbatim) in Psychord `c4ad6ac`, planned against `c52d76a` whose meaning predates them. E05-E10: the rule of T01, T03, T02, T09, T06, T08 respectively, restated as a deliberate owner decision to change the rule.
