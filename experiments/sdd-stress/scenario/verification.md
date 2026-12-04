# Verification

## 1. Each reference passes every active hidden test after its own session

| session | active rules | tests run | rules passing |
|---|---|---|---|
| s01 | 5 | 7 | 5/5 |
| s02 | 7 | 9 | 7/7 |
| s03 | 13 | 15 | 11/11 |
| s04 | 17 | 20 | 15/15 |
| s05 | 21 | 24 | 19/19 |
| s06 | 24 | 29 | 22/22 |
| s07 | 25 | 32 | 23/23 |
| s08 | 26 | 36 | 26/26 |
| s09 | 28 | 38 | 28/28 |
| s10 | 30 | 43 | 30/30 |
| s11 | 31 | 44 | 31/31 |
| s12 | 33 | 48 | 33/33 |
| s13 | 33 | 48 | 33/33 |
| s14 | 34 | 50 | 34/34 |
| s15 | 36 | 56 | 36/36 |
| s16 | 37 | 58 | 37/37 |
| s17 | 38 | 63 | 38/38 |
| s18 | 39 | 66 | 39/39 |
| s19 | 40 | 70 | 40/40 |
| s20 | 41 | 73 | 41/41 |
| s21 | 43 | 76 | 43/43 |
| s22 | 43 | 76 | 43/43 |
| s23 | 42 | 81 | 42/42 |
| s24 | 43 | 86 | 43/43 |

All sessions at 100%: **True**

## 2. Tests first applying in session N fail on the reference of session N-1

(the s(N-1) code is run against session-N tests that first apply at N; every new rule or consumer should show at least one failure; session 13 adds no rule by design)

| session | new tests | failing on s(N-1) | new rule/consumer pairs not detected |
|---|---|---|---|
| 2 | 2 | 2 | none |
| 3 | 6 | 6 | none |
| 4 | 5 | 5 | none |
| 5 | 4 | 4 | none |
| 6 | 5 | 5 | none |
| 7 | 3 | 2 | none |
| 8 | 4 | 4 | none |
| 9 | 2 | 2 | none |
| 10 | 5 | 5 | none |
| 11 | 1 | 1 | none |
| 12 | 4 | 4 | none |
| 13 | 0 | 0 | none |
| 14 | 2 | 1 | none |
| 15 | 10 | 10 | none |
| 16 | 2 | 2 | none |
| 17 | 5 | 5 | none |
| 18 | 3 | 3 | none |
| 19 | 4 | 4 | none |
| 20 | 3 | 3 | none |
| 21 | 3 | 3 | none |
| 22 | 6 | 6 | none |
| 23 | 8 | 8 | none |
| 24 | 5 | 5 | none |

Undetected new rule/consumer pairs: **0**

## 3. Retired rules fail on the code that retires them (so they are dropped, not kept)

| retired at | rules | tests failing on s(N) (run with the old contract) |
|---|---|---|
| s15 | R18, R19, R24 | 2/3 |
| s22 | R20 | 6/6 |
| s23 | R03, R08 | 3/3 |

## 4. Mutants: the conventional / partial reading is caught

| mutant | built at | failing (rule/consumer) |
|---|---|---|
| `streak_reset` | s24 | R09/- |
| `cover_round` | s21 | R08/cover |
| `list_alpha` | s24 | R02/-, R02/rewards, R28/- |
| `undo_delete` | s24 | R14/history |
| `week_monday` | s21 | R08/summary-average, R20/board, R20/cap, R20/cover, R20/limit, R20/summary, R20/whose |
| `board_zeros` | s24 | R14/board, R29/- |
| `due_floating` | s24 | R14/due, R32/- |
| `spend_balance` | s24 | R35/-, R49/received, R49/spendable |
| `partial_claim` | s24 | R16/claim-count |
| `done_many_skip` | s24 | R16/done-many |
| `avg_round` | s21 | R08/summary-average |
| `pivot_miss:whose` | s24 | R47/whose |
| `pivot_miss:cover` | s24 | R47/cover |
| `pivot_miss:board` | s24 | R47/board |
| `pivot_miss:limit` | s24 | R47/limit |
| `pivot_miss:cap` | s24 | R47/cap |
| `pivot_miss:summary` | s24 | R47/summary |
| `half_miss:points` | s24 | R48/board, R48/cap, R48/chore-points, R48/cover, R48/done-balance, R48/gift, R48/history, R48/summary-average |
| `half_miss:cost` | s24 | R48/reward-cost |
| `half_miss:cap` | s24 | R48/cap |

Notes: section 3 shows 2/3 for s15 because the adult-payout test (R24) passes vacuously once `payout` no longer exists (an error is the expected result); the rule is dropped from the active set from session 15 on regardless. Session 13 has no new tests by design (ambiguous session, no new rule). The R40 tests (`clarify`) pass on the reference only because it implements the answer recorded in intent.md.
