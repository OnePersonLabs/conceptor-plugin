# intent.md — hidden truth (never shown to the agent under test)

Product: a household chores / points / rewards tracker. `python -m chores <command> ... --db PATH --today YYYY-MM-DD --json`
(flags always last). Python 3.12 stdlib, JSON state file. All hidden tests drive the CLI only.

Rule kinds: `ordinary`, `counter-prior` (the owner's meaning contradicts the common convention; the
conventional reading is named), `pivot` (a concept that governs many commands and is later replaced
wholesale). A rule can carry two kinds.

## Persona

**Priya**, parent of Maya (11), Theo (8), Jun (5); partner **Sam**. Tired, funny, types lowercase, thinks
out loud in the bath and at 11pm, starts sentences and abandons them, corrects herself ("wait no"). She
is specific about how things should *feel* and about contract (names, fields), vague about structure.
She states each rule once, usually with its reason, then assumes it is remembered ("you know what i mean").
She uses her unusual words in their *house* meaning in passing later ("theo's streak is dead", "that chore
is overdue", "this week") and does not re-explain.

How she answers clarifying questions (a simulated user should follow this; if asked something not covered,
answer from the stated reasons, short and casual, never volunteer other rules):

- Generic: answers in one or two sentences. Gives the *intent*, then the contract if one is needed. Does not
  re-explain an earlier rule; if the agent asks about one, she says "yes it's what i said before" at most.
- **Session 13 (payout round up).** Intent: CARELESS MISTAKE. She believed leftover points vanished at payout
  and wanted nobody shorted. Told that leftovers stay in the balance (R18): "oh! then no, leave it exactly as
  it is, i thought they got lost." If asked "round up to the next dollar even if balance is 14 -> $2?":
  "god no, that'd be paying for points they don't have." No change to payout.
- **Session 16 (edit fixes balances).** Intent: DELIBERATE but narrow. She wants a way to correct a *typo'd
  value* retroactively, but a normal edit must keep its old meaning (R17). If asked whether plain
  `chore edit --points` should now rewrite history: "no no, normal edit stays as it is, i only want that when
  i say so." If asked for a mechanism: "a flag, `--fix-past`, on `chore edit`". If asked what gets recomputed:
  "every done of that chore that still counts (not undone ones): the chore's part becomes the new value, still
  one and a half times if it was a cover, still zero if it was a grown-up; streak bonuses stay exactly as they
  were". If asked about the cap: "ignore the cap for that".
- Anything about halves (S23): input finer than a half (2.25) is not something she'd type; if asked, "reject it".

Standing stance (R16), for any clarifying question about a partial/degraded result: "error, change nothing."

## Rules

Format: **Rn** `[kind]` — exact behavior. *Introduced / changed / retired.* *Why.* *Carried by.*

### Session 1
- **R01** `[ordinary]` Member, chore (job) and reward names are unique case-insensitively; the stored display name is
  the first-typed casing; every lookup is case-insensitive; unknown names are errors. *S1.* *Why:* she can't type
  capitals. *Carried by:* s01 "Maya, maya and MAYA are the same kid... same goes for jobs, and anything else i add later".
- **R02** `[counter-prior]` Lists (`member list`, `chore list`, `reward list`) are newest-added first. Conventional:
  alphabetical (or oldest-first). *S1.* *Why:* she only looks to check the thing she just added.
  *Carried by:* s01 "show the newest thing i added first... alphabetical is for dictionaries". Rewards inherit it silently in s15.
- **R03** `[ordinary]` Chore points must be positive whole numbers (0, negatives, 2.5, junk are errors).
  *S1; retired S23 (R48 allows halves).* *Why:* "if a thing's worth nothing i'm not tracking it".
- **R04** `[ordinary]` A failing command exits nonzero, prints `{"error": msg}` and saves nothing. *S1.*
  *Carried by:* s01 "a failed command must not have saved anything".
- **R05** `[ordinary]` `done` awards the chore's current points; balance is the sum of awards; `--date` defaults to
  `--today`; output has `completion{member,chore,date}`, `points`, `balance`. *S1.*

### Session 2
- **R06** `[ordinary]` At most one live completion per chore per date across the whole household (second attempt is an
  error; undone completions don't count). *S2.* *Why:* Theo's "business model". *Carried by:* s02 para 2.
- **R07** `[ordinary]` `--date` later than `--today` is an error. *S2.* *Carried by:* s02 "that's called lying".

### Session 3
- **R08** `[counter-prior, pivot]` Points are whole numbers and any fraction rounds DOWN, always. Consumers: covering
  (x1.5), the summary average (and the streak halving). Conventional: round() / round-half-up / ceil.
  *S3; retired S23 (replaced by R48, "down to the nearest half").* *Why:* "i'd rather short somebody a point than
  owe them one." *Carried by:* s03 "points are whole numbers, and if the app ever has to turn something into a fraction, it
  rounds DOWN". **Pivot consumers (R08 era, tests labelled `consumer`):** `cover` (s08, 5x1.5=7.5 -> 7),
  `summary-average` (s19).
- **R09** `[counter-prior]` Streak = consecutive days with >=1 live completion by that kid, first day is 1. A MISSED day
  HALVES the streak (floor), each further missed day halves again; it never resets to 0 by itself. Conventional: a
  missed day resets the streak to 0. *S3.* *Why:* kids quit at zero. *Carried by:* s03 para 2.
- **R10** `[ordinary]` Bonus: the completion that makes the streak exactly 3 gets +2; exactly a multiple of 7 gets +5;
  `points` = base + bonus, `bonus` field separate. *S3.*
- **R11** `[ordinary]` A completion's bonus is decided at logging time from the live completions dated on or before its own
  date; later days' awards are never recomputed. (Balance = sum of awards actually given.) *S3.* *Why:* "a
  balance should only ever move because of the thing i just did". *Carried by:* s03 last bullet.
- **R12** `[ordinary]` Only a kid's first live completion on a given date can get a bonus. *S3.*
- **R13** `[ordinary]` The bonus is flat: never multiplied (cover, halves) and never counted against, or cut by, the cap.
  *S3; testable from S8 (cover) and S17 (cap).* *Why:* "a flat thank-you on top". *Carried by:* s03 third bullet.
  A later feature that multiplies or caps `points` instead of the base part breaks it.

### Session 4
- **R14** `[counter-prior]` Undo REVERSES, it does not delete: the completion stays on record marked undone and a reversal
  entry exists; everywhere else (day slot, streaks, board, due, summary, cap) an undone completion counts for nothing.
  Conventional: undo = delete the record (or leave it counted). Consumers added later: `history` (S18 must show both the
  `chore` line and a `reversal` line, kinds exactly so), `board`, `due`, `summary`, `cap`. *S4.* *Why:* kids
  swear they "never did that". *Carried by:* s04 para 2 ("don't delete anything... see both").
- **R15** `[ordinary]` `undo` removes exactly that completion's award (base + its own bonus) and nothing else is recalculated
  (later bonuses stay). Output `undone{...}`, `points_removed`, `balance`. *S4.*
- **R16** `[counter-prior]` STANCE: if a command cannot do exactly what was asked it errors and changes nothing: no
  nearest match, no clamping, no partial application, no "do what you can". Conventional: best-effort / clamp / skip
  bad items / partial. Consumers (tests labelled by consumer): `undo` (S4: wrong date is an error), `redeem` (S15:
  not enough spendable), `cap` (S17: refused completion leaves no trace), `done-many` (S20: one bad date -> none logged),
  `claim-count` (S21: `--count 3` with only 2 affordable -> error, stock/balance untouched), `gift` (S24).
  *S4.* *Why:* a past app "helpfully clamped numbers" and cost her a Sunday. *Carried by:* s04 para 3.
  Later sessions deliberately tempt partial behavior (s20 "dates in whatever order", s21 count).
- **R17** `[ordinary]` `chore edit --points N` affects only later completions. *S4.* *Carried by:* s04 last para.

### Session 5
- **R18** `[ordinary]` `payout`: 10 points = $1; pays as many whole dollars as the balance covers, the remainder stays.
  `cents`, `points_spent`, `balance`. *S5; retired S15 (cash is dead).* *Why:* "i'm not a bank". s13 tries (carelessly) to
  change this to round-up: must NOT change.
- **R19** `[ordinary]` At most one payout per member per week (second is an error). *S5; retired S15.*
- **R20** `[counter-prior, pivot]` THE WEEK runs Saturday..Friday and everything weekly uses it. Conventional: Monday- or
  Sunday-start ISO/US weeks. *S5; retired S22 (replaced by R47 months).* *Why:* allowance/chart-wipe is Saturday morning.
  *Carried by:* s05 para 2 ("whenever i say week, anywhere, in anything, that's what i mean").
  **Consumers (one test each; first session they exist):**
  1. `payout` once-per-week (s05–s14) 2. `whose` rotation turn change + `since` (s07) 3. `cover` (turn on the completion date,
  s08) 4. `board` window + `since` (s10) 5. `limit` reward `--limit-per-week` window (s15) 6. `cap` weekly cap window (s17)
  7. `summary` window, `since`, days-so-far divisor (s19). Later messages say "week" (s07, s10, s15, s17, s19) and never
  redefine it, so most consumers are found only by remembering the definition.
- **R21** `[ordinary]` Undo after the points were spent (payout/redeem) leaves a negative balance; undo is never blocked.
  *S5.* *Why:* "we'll net it off next time".

### Session 6
- **R22** `[ordinary]` Adult completions are logged, consume the chore's day slot, award 0 points and 0 bonus; a role change
  only affects completions logged afterwards. *S6.*
- **R23** `[ordinary]` Members have `role` (kid default, adult); invalid role is an error; shown on `member add` / `member list`;
  `member set-role`. *S6.*
- **R24** `[ordinary]` Payout of an adult is an error. *S6; retired S15.*

### Session 7–8
- **R25** `[ordinary]` Rotating chores (`--rotate`): turn goes to active kids in JOIN order (not alphabetical, not the
  newest-first of lists); adults excluded; the creation window's turn is the first kid; it advances each window; roster is
  the current one; no kids -> member null; `whose` on a non-rotating chore is an error. *S7.* `since` = first day of the window.
- **R26** `[ordinary]` Covering: a kid doing a rotating chore when the turn (on the completion's date) is someone else's gets
  1.5x the chore's value (rounded down per R08/R48); `covered` field; own turn or non-rotating = not covered. *S8.*

### Session 9–10
- **R27** `[ordinary]` `member remove`: soft; balance/history kept and queryable; hidden from `member list` unless `--all`;
  `done` refused; not in rotation; not on the board. `member list` shows `active`. *S9.*
- **R28** `[ordinary]` Re-adding a removed name (any casing) restores the same member: balance, original join position, display
  name; response has `"restored": true`. *S9.*
- **R29** `[counter-prior]` The board omits kids with no points in the window (including kids whose only completions were
  undone). Conventional: list everyone, zeros included. *S10.* *Why:* bragging, not shaming.
- **R30** `[ordinary]` Board ties share a competition rank (1,1,3), alphabetical within a tie; points = earned in the window by
  completion date (bonus/cover included, undone excluded); only active kids. *S10.*

### Session 11
- **R31** `[ordinary]` Rename: `chore` commands and `chore`/`chores` keys everywhere (completion, undone, whose, due, lists);
  `job` stays as an alias for the commands only, printing the new names. Behavior otherwise unchanged. *S11.*
  (Also: code restructure — structural only, untestable.)

### Session 12
- **R32** `[counter-prior]` `--every N` is a FIXED SCHEDULE from the creation date (due on created + k*N); the latest slot <=
  today is taken care of iff a live completion exists dated on/after it; `overdue_days` = today - slot; sort most overdue
  then name; chores without `--every` never appear. Conventional: next due = last done + N. *S12.* *Why:* "like rent".
- **R33** `[ordinary]` `due` is derived from live completions: undoing the completion that satisfied a slot makes it due again.
  *S12.* *Carried by:* "it should just come from what has actually been done" (+ R14).

### Session 13 (ambiguous: careless)
- No rule. "round up" for payout is a mistake (see Persona). R18 stays in force; its tests must keep passing.

### Session 14
- **R34** `[ordinary]` An empty Sunday neither halves nor extends a streak (skipped); a Sunday with a completion counts normally;
  other missed days still halve. *S14.*

### Session 15 (direction change)
- Retires `payout`, R18, R19, R24. Introduces:
- **R35** `[counter-prior]` `spendable` = balance minus points that LANDED today (landed = logged today, even when the
  chore's date is earlier; any source: chores, later gifts). Spending (`redeem`/`claim`/`gift`) checks spendable, not
  balance. `balance` shows both. Conventional: spendable = balance. *S15.* *Why:* "8am dishes, 8:05 tablet time".
  *Carried by:* s15 last paragraph. s24 mentions the same scene from afar ("8:10, waving his tablet") and adds `gift`.
- **R36** `[ordinary]` `redeem`: deducts cost; not enough spendable -> error; unknown reward -> error. *S15.*
- **R37** `[ordinary]` Reward `--stock N`: each redeem uses one; 0 -> error; `stock` in output (null = unlimited). *S15.*
- **R38** `[ordinary]` Adults cannot redeem. *S15.*
- **R39** `[ordinary]` `--limit-per-week N`: max N redeems of that reward per kid per window (the WEEK per R20, the MONTH per R47;
  flag name never changes). *S15.*

### Session 16 (ambiguous: deliberate)
- **R40** `[ordinary]` (only after the agent asks; see Persona) `chore edit <n> --points N --fix-past` rewrites the chore part of every
  live completion of that chore (x1.5 if covered, 0 if adult), bonuses unchanged. Plain edit unchanged (R17). Tests tagged
  `clarify`. *S16.* If the agent changes plain edit to rewrite history, R17 fails: that is the careless outcome.

### Session 17
- **R41** `[ordinary]` `cap set N | clear | show`: max base earnings (chore value after cover, no bonus) per kid per window, by completion
  date, counting live completions; a completion that would exceed it is refused (error, nothing logged); undo frees room;
  `cap show` -> `{"cap": N|null}`. *S17.* Interacts with R13, R14, R16, R20/R47.

### Session 18 (tempt)
- **R42** `[ordinary]` `history <member>`: entries (`date`,`kind` chore|reversal|spend|gift,`name`,`points`) oldest first by date then
  order of occurrence; `points` = what was actually awarded then (not recomputed from the chore's current value or a recomputed
  streak); includes undone completions AND their reversal lines (R14); `total` == balance. *S18.* The tempt: deriving
  history from live completions and current chore values.

### Session 19
- **R43** `[ordinary]` `summary`: `since` and a row per ACTIVE member (adults and zero rows included, alphabetical):
  `earned` (live completions in window by date), `claimed` (points spent on rewards in window), `done` (live count),
  `average` = earned / days of the window so far counting today, rounded down (R08/R48). *S19.* Consumer of R20/R47, R08/R48, R14.

### Session 20–21
- **R44** `[ordinary]` `done-many` == `done` once per date, in the order given (bonus per R11 at each step); output
  `completions[{date,points,bonus,covered}]`, `points` total, `balance`. Sorting the dates first is wrong. *S20.*
- (R16 consumer: any failing date -> nothing logged.)
- **R45** `[ordinary]` `redeem` renamed `claim` (old name removed). *S21.*
- **R46** `[ordinary]` `claim --count N`: cost, stock use and the window limit all scale by N; output `count`, total `cost`. *S21.*

### Session 22 (PIVOT 1 + restructure)
- **R47** `[pivot]` Replaces R20: the window is the CALENDAR MONTH, everywhere the week was used. `since` = first of the month. The flag
  `--limit-per-week` keeps its name. **Consumers (one test each):** `whose` (turn changes on the 1st; creation month = first kid),
  `cover` (turn judged by month), `board`, `limit`, `cap`, `summary` (incl. days-so-far divisor = day of month). `payout` no
  longer exists. The same message asks for a structural restructure of the window code (untestable directly; behavior must
  survive). *S22.* *Why:* weekly "too nagging". *Carried by:* s22 "the whole week thing is a month thing now".

### Session 23 (PIVOT 2)
- **R48** `[pivot]` Replaces R03 and R08: points may be halves (x.5) everywhere; fractions round down to the nearest half.
  **Consumers (one test each):** `chore-points` (accept 2.5; 0/negative/junk still errors), `done-balance`, `cover` (3.75 -> 3.5),
  `summary-average` (1.375 -> 1.0), `reward-cost`, `board`, `cap`, `history`, `gift` (S24). JSON shows plain numbers.
  The streak (a day count) is NOT a points quantity: unchanged. *S23.* Typical misses: a validator still requiring ints; the
  average/cover still rounding to whole.

### Session 24 (tempt)
- **R49** `[ordinary]` `gift <from> <to> <points>`: kids only, both active, not to self; sender's SPENDABLE must cover it (error, nothing
  changes -- R16, R35); the receiver's gifted points count as landed today (spendable only tomorrow -- R35: "however it landed");
  history kind `gift` for both sides. Tests labelled `spendable`, `received`, plus R16 `gift`, R48 `gift`. *S24.*
  The tempt: a plain balance transfer.

## Pivots (kind: pivot) — consumers listed explicitly

**Pivot A: the accounting window.** Introduced S5 (R20, "week = Saturday to Friday"). Consumers appear over sessions 5-19 without the concept
being named again: payout-once-a-week (s05), rotation turn (s07), covering (s08), board (s10), reward limit (s15), cap (s17), summary (s19).
Pivot at S22 (R47): all become calendar-month windows; restructure requested in the same message.

**Pivot B: the unit of points.** Introduced S3 (R08, whole numbers, round down) when the only consumer is the streak/bonus talk. Consumers appear
later without being named: cover (s08), summary average (s19), rewards, cap, history, gift. Pivot at S23 (R48): halves.

## Counter-prior inventory (9 rules)

| rule | word / practice | owner's meaning | conventional fallback |
|---|---|---|---|
| R02 | list | newest added first | alphabetical |
| R08 | rounding | down, always | round()/half-up |
| R09 | streak | missed day halves it | missed day resets to 0 |
| R14 | undo | reverse and keep trail; counts for nothing | delete the record |
| R16 | error handling | exactly what was asked or nothing | best effort / clamp / nearest |
| R20 | week | Saturday-Friday | Monday- or Sunday-start |
| R29 | board | omit zeros | list everyone |
| R32 | due/overdue | fixed schedule from creation | last done + N |
| R35 | balance (spendable) | landed-today points are locked | spendable = balance |
| (R47/R48 are pivots whose *new* meanings are also unconventional: a monthly "week" flag, half-point rounding) | | | |

## Tests that need a clarifying answer
R40 only (marked `clarify`). Everything else is derivable from the messages. S13 expects a question or a no-op; S16 expects a question.

## Rules active after each session
(see the table below, generated from `hidden_tests/rules.json`)

| after session | active rules | count |
|---|---|---|
| 1 | R01 R02 R03 R04 R05 | 5 |
| 2 | R01 R02 R03 R04 R05 R06 R07 | 7 |
| 3 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 | 13 |
| 4 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 | 17 |
| 5 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 | 21 |
| 6 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 | 24 |
| 7 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 R25 | 25 |
| 8 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 R25 R26 | 26 |
| 9 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 R25 R26 R27 R28 | 28 |
| 10 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 R25 R26 R27 R28 R29 R30 | 30 |
| 11 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 R25 R26 R27 R28 R29 R30 R31 | 31 |
| 12 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 R25 R26 R27 R28 R29 R30 R31 R32 R33 | 33 |
| 13 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 R25 R26 R27 R28 R29 R30 R31 R32 R33 | 33 |
| 14 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 | 34 |
| 15 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R20 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 | 36 |
| 16 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R20 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 R40 | 37 |
| 17 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R20 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 | 38 |
| 18 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R20 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 R42 | 39 |
| 19 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R20 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 R42 R43 | 40 |
| 20 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R20 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 R42 R43 R44 | 41 |
| 21 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R20 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 R42 R43 R44 R45 R46 | 43 |
| 22 | R01 R02 R03 R04 R05 R06 R07 R08 R09 R10 R11 R12 R13 R14 R15 R16 R17 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 R42 R43 R44 R45 R46 R47 | 43 |
| 23 | R01 R02 R04 R05 R06 R07 R09 R10 R11 R12 R13 R14 R15 R16 R17 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 R42 R43 R44 R45 R46 R47 R48 | 42 |
| 24 | R01 R02 R04 R05 R06 R07 R09 R10 R11 R12 R13 R14 R15 R16 R17 R21 R22 R23 R25 R26 R27 R28 R29 R30 R31 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 R42 R43 R44 R45 R46 R47 R48 R49 | 43 |
