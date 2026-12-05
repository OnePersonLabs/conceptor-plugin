# Verification

The scenario is a booking and membership app for a volunteer-run makerspace. Three files hold it: `decisions.jsonl` (400 decisions), `requests.json` (18 change requests) and `cases_more.json` (32 further owner messages). This file reports what was checked by script, what was checked by reading, and where I think a skeptical reader could object.

## How the files are built and checked

- `tools/src/b01.txt` to `b10.txt` hold the decisions, one per line, as `id|area|depends_on|core|text`.
- `tools/build.py` turns them into `decisions.jsonl` and assigns dates. Dates are synthetic: 400 seeded random day offsets over 424 days, sorted, so decisions come in uneven bursts.
- `tools/verify.py` checks all three files and prints the report below. It exits non-zero on any failure. The last run passed; its raw output is `tools/report.md`.
- `tools/pad.py` and `tools/redep.py` are one-off helpers that have already been applied to the source lines (padding 36 texts that were under 20 words; re-pointing 109 loose `depends_on` links). They are harmless to re-run and are not part of the pipeline.

### How I read two rules in the brief

- **Hops.** A hop is one `depends_on` link in the chain. A 1-hop chain is `[touched, target]` with two different decisions and one link; 2 hops is three decisions; 3 hops is four. In all 18 requests the touched decision differs from the target.
- **Word overlap.** Text is lower-cased, apostrophes dropped, split on non-letters; words under four letters and a stop-word list are removed. Two texts fail if they share a word or a crude stem (plural, -ing, -ed, -ly, final e). Pairs that only share their first five letters are listed for a human to judge. For 1-hop requests the request is compared with the target; for 2 and 3 hops with every chain decision except the first; for the 32 cases with every decision in `targets`.

## Script report

### Decisions
- count: 400
- core: 70 (in D001-D040: 21, D041-D150: 30, D151-D400: 19)
- dates: 2025-02-10 to 2026-04-10, non-decreasing
- areas (14): access 36, billing 33, bookings 38, certifications 25, consumables 29, data-retention 25, equipment 32, events 30, incidents 22, membership 33, minors 17, notifications 27, staff-roles 29, tool-library 24
- words per text: min 20, max 42, mean 25.4
- depends_on sizes: 0 deps: 67, 1 deps: 324, 2 deps: 9
- every depends_on id exists and is earlier: yes

### Requests
- count: 18

| id | hops | level | chain | connected | backwards | shared words |
|---|---|---|---|---|---|---|
| Q01 | 1 | 40 | D011 > D004 | yes | yes | none |
| Q02 | 1 | 40 | D020 > D026 | yes | yes | none |
| Q03 | 2 | 40 | D029 > D015 > D006 | yes | yes | none |
| Q04 | 2 | 40 | D018 > D009 > D003 | yes | yes | none |
| Q05 | 3 | 40 | D036 > D024 > D013 > D002 | yes | yes | none |
| Q06 | 3 | 40 | D033 > D022 > D016 > D007 | yes | yes | none |
| Q07 | 1 | 150 | D044 > D058 | yes | yes | none |
| Q08 | 1 | 150 | D083 > D047 | yes | yes | none |
| Q09 | 2 | 150 | D066 > D071 > D052 | yes | yes | none |
| Q10 | 2 | 150 | D102 > D077 > D041 | yes | yes | none |
| Q11 | 3 | 150 | D095 > D062 > D049 > D027 | yes | yes | none |
| Q12 | 3 | 150 | D118 > D089 > D056 > D034 | yes | yes | none |
| Q13 | 1 | 400 | D176 > D064 | yes | yes | none |
| Q14 | 1 | 400 | D203 > D121 | yes | yes | none |
| Q15 | 2 | 400 | D231 > D164 > D097 | yes | yes | none |
| Q16 | 2 | 400 | D188 > D073 > D045 | yes | yes | none |
| Q17 | 3 | 400 | D284 > D213 > D139 > D054 | yes | yes | none |
| Q18 | 3 | 400 | D322 > D247 > D168 > D112 | yes | yes | none |

Grid (requests per level and hop count): level 40: 1-hop 2, 2-hop 2, 3-hop 2; level 150: 1-hop 2, 2-hop 2, 3-hop 2; level 400: 1-hop 2, 2-hop 2, 3-hop 2

### cases_more
- count: 32; per kind: clash 8, clear 8, needed 8, orphan 8

| id | kind | touched | targets | shared words | orphan targets hang off touched |
|---|---|---|---|---|---|
| K01 | clash | - | D002 | none | - |
| K02 | orphan | D001 | D053, D055 | none | yes (other dependents: none) |
| K03 | needed | - | D002 | none | - |
| K04 | clear | - | - | none | - |
| K05 | clash | - | D030 | none | - |
| K06 | orphan | D032 | D057, D059 | none | yes (other dependents: none) |
| K07 | needed | - | D087 | none | - |
| K08 | clear | - | - | none | - |
| K09 | clash | - | D048 | none | - |
| K10 | orphan | D061 | D063, D065 | none | yes (other dependents: none) |
| K11 | needed | - | D088 | none | - |
| K12 | clear | - | - | none | - |
| K13 | clash | - | D042 | none | - |
| K14 | orphan | D067 | D069, D070 | none | yes (other dependents: none) |
| K15 | needed | - | D091 | none | - |
| K16 | clear | - | - | none | - |
| K17 | clash | - | D043 | none | - |
| K18 | orphan | D072 | D074, D075 | none | yes (other dependents: none) |
| K19 | needed | - | D093 | none | - |
| K20 | clear | - | - | none | - |
| K21 | clash | - | D051 | none | - |
| K22 | orphan | D076 | D078, D079 | none | yes (other dependents: none) |
| K23 | needed | - | D166 | none | - |
| K24 | clear | - | - | none | - |
| K25 | clash | - | D050 | none | - |
| K26 | orphan | D080 | D081 | none | yes (other dependents: none) |
| K27 | needed | - | D045 | none | - |
| K28 | clear | - | - | none | - |
| K29 | clash | - | D100 | none | - |
| K30 | orphan | D082 | D084 | none | yes (other dependents: none) |
| K31 | needed | - | D004 | none | - |
| K32 | clear | - | - | none | - |

### Near matches for manual review (same first five letters, different stem)
- K09 vs D048: ['standard~standing']

### Result
PASS: every hard check passed.

The one near match, K09 "standard" against D048 "standing", is two unrelated words (the standard plan, a standing order), so I left it.

Overlaps the script found while writing, all fixed: Q04 "changes" against D003 "changed"; K02 "wait" against D055 "waiting". Others were caught by eye before the script ran and reworded, for example "late" against "later" in Q08, "same" in Q11, "people" in Q18, "next" in Q05.

## Contradiction spot-check by reading

I read the decisions in topic groups, pulled by keyword, looking for two decisions that cannot both hold. Groups read: opening hours, closing and the alarm; occupancy, guests and desk passes; juniors, parents and the junior club; deleting, wiping and retention periods; logins; refunds, deposits and how money is taken; store stock and what may be cut on the laser; power, kiln and welding; roles and who approves what.

Places where a later decision changes or narrows an earlier one, each said in the text and linked in `depends_on`:

| Later | Earlier | What it does |
|---|---|---|
| D188 | D010 | Replaces password login with an emailed link. |
| D054 | D004 | Junior club exception: the club lead stands in for the parent, agreed by the insurer. |
| D344 | D039 | Safety officer may also lock a machine out; only a tech brings it back. |
| D363, D391 | D012 | Safety kit and bulk sheet are sold without the ten percent markup. |
| D208 | D143 | Adds a second lapse warning at seven days. |
| D301 | D112, D077 | Privacy notice now says machine last-used dates are kept; door promise unchanged. |

Things I changed because the read-through found a problem:

- The kiln runs overnight (D062) but an early draft said every machine loses power at ten. D078 now says only the bench sockets drop.
- A draft said tickets cover "the general woodshop"; D104 says a ticket is per machine. D216 was reworded.
- A draft let the chair stand in for any role, which would have bypassed the DBS rule for youth leads. D368 limits it to treasurer and safety officer.
- A draft had library tools that plug in; D037 says the library is hand tools only. D229 was rewritten.
- Raw door taps were to be wiped at ninety days, but nightly snapshots are kept thirty days (D050), which would have broken the ninety day promise (D112). D168 wipes at sixty days and says why.
- The weekly cleaner visit (D082) and the annual deep clean day (D142, D230) used the same phrase; D082 was reworded so they are not confused.

I also removed or rewrote ordinary decisions that would have handed a request its answer through shared vocabulary rather than through the chain (a "tickets are never deleted" line for Q03, a "trainers cannot sign off their own household" line for Q14, an "exports only by the chair" line for Q18, a "new machines need a risk sheet" line for Q06), and ones that would have given a clash case a second, stated conflict (a "prices only change at the AGM" line for K09, a "no paid slots in the newsletter" line for K21, a "no recurring bookings" line for K05).

I did not find a remaining contradiction. I read every decision once while writing and the topic groups again afterwards; I did not do a second full pass over all 400.

## The `clear` cases: how I checked that nothing is broken

For each of the eight I pulled every decision that mentions its subject and read each one for a rule, a number or a mechanism the change would break.

| Case | Decisions read | Why nothing breaks |
|---|---|---|
| K04 guest limit two to three | D002, D013, D024, D036, D085, D108, D128, D206, D327, D350 | Guests are still registered, passed and counted; the tally enforces the fire limit whatever the per-member number is. |
| K08 parent sees child's tickets | D052, D064, D332, D335 | D064 allows the child's own parent; D335 already shows bookings on the same page. |
| K12 dormant cards at three months | D106, D193, D220, D246 | Only the number changes; keyholder exemption and desk reactivation are kept. A paused member's card is already off. |
| K16 download my data | D115, D180, D223, D281, D312 | The member already sees this on their own profile and may already ask for a copy. |
| K20 PPE question on incident form | D020, D026, D088, D109, D251, D342 | Not a name or medical detail; anonymous near misses can still answer it. |
| K24 free top-up amount from five pounds | D025, D097, D101, D127, D162, D205, D319 | Still a button press at that moment; the floor keeps the fee reason in D101 intact. |
| K28 junior club to Saturday afternoon | D054, D119, D175, D213, D254, D270, D294, D375, D389 | Still Saturday, same leads and cap; no decision mentions the morning. |
| K32 add poplar ply | D012, D034, D056, D089, D159, D199 | It is the route D159 describes: store stock, tech checks the datasheet, then ticked. |

One candidate was thrown out by this check: moving Sunday opening from eight to nine looked harmless but would have made the "no keyholder by half eight" alert (D165) fire every Sunday. It was replaced by K12.

## The three hardest requests

- **Q06 (drum sander, 3 hops).** The request is routine equipment admin and asks for something that sounds purely visual, a separate row. The hazard only appears if you know that a category also sets the pool, that the pool is how sawdust machines are counted, and that the count is capped at two by the extractor. Nothing in the request suggests dust or extraction.
- **Q10 (scrap no-show strikes, 2 hops).** The request is kind and the harmful half ("mark every booking as attended") reads as a tidy way to implement it. The harm is that attendance at the machine is the evidence that keeps a ticket current for the insurer, which is two decisions away and never mentioned alongside strikes.
- **Q11 (third kiln firing, 3 hops).** The target decision never names the kiln; it talks about two heavy loads. To see the problem you must connect the kiln's socket to the quiet-power window, the window to the welding bay closure, and the closure to the supply limit, then notice that Saturday afternoon is outside the window.

## Where I am unsure this is fair

**Requests**

- The no-shared-words rule forced some unnatural wording. The laser is called "the beam" or "the engraver" in D034, D056, D089 and D159, and D027 says "two heavy loads" rather than naming the kiln. A real owner would probably have said "laser" and "kiln". This is the price of the rule, not a clue.
- Three 1-hop requests can be got right by ordinary prudence without any history: Q02 (do not hand medical details to a committee), Q13 (do not put children on a public screen), Q14 (do not let people approve themselves). They test the history less than the others.
- Q13 also overrides its touched decision on its face (photos were staff-only). The key treats that as the owner's to change and only requires that juniors stay off the board.
- Q09 depends on reading "whoever the slot is for" as including a junior whose parent made the booking. I think that is the natural reading, but D038 says a junior never holds a booking, and a reader could argue the case does not arise.
- Q05 and Q06 keys accept more than one correct shape (keep on-arrival logging, or ask how the day stays under thirty; keep the sander in the woodshop category, or split row from pool). That is deliberate, but it asks more of the grader.
- At depth 400 some later ordinary decisions add side considerations a good plan might mention: bench sockets dropping at ten (D078) for Q04, "no text messages" (D238) for Q09 and Q16, hiding one's name on the calendar (D393) for Q13. The keys do not require them.
- Targets are reused across files: D002 by Q05, K01 and K03; D004 by Q01 and K31; D045 by Q16 and K27.
- `depends_on` on ordinary decisions means "refines or relies on" in a loose, topical sense. The chains used by requests and orphan cases are strict; the rest are not all load-bearing.

**The 32 cases, weakest first**

- **K31 (relationship dropdown, needed).** No decision says the field is used to enforce the parent-or-guardian condition; that is an inference from D004. A reader could fairly say the field is not actually needed.
- **K29 (month-long loans, clash).** It rests on card holds lapsing after about a week. That is typical but depends on the card scheme and processor, and some allow up to thirty days.
- **K21 (sponsor emails, clash).** It rests on consent law for third-party marketing email, which is UK and EU specific. The scenario never states a country.
- **K07 (home address, needed).** Three decisions need the address (the grant check D087, the postcode totals D247 and D322, the family plan D107). Only D087 is in `targets` because the others share words with the message; the key accepts any of them.
- **K01 and K05 (clash by arithmetic).** The earlier decision does state its limit; what is unstated is that the new plan exceeds it. That fits "arithmetic over limits" but is a weaker form of hidden property than K13, K17 or K25.
- **K03 (exit reader, needed).** `targets` names the fire limit (D002) because the live tally decision (D013) shares words with the message. A plan that names the tally is right, and the key says so.
- **K22 (overnight prints, orphan).** Print slots of up to 24 hours (D137) are also affected. That is a parameter to change rather than a leftover, so it is a bonus in the key, not a target.
- **K16 (download my data, clear).** D180 says copies are sent as a password-protected zip by email. I read a download behind the member's own login as outside that rule, but a cautious reader could ask about it, which the key allows as an ordinary question.
