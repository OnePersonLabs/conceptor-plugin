## Single-change round

17 traps, 10 evolutions, Sonnet planner, Opus grader.

| Arm | Traps violated (of 17) | of which high-overlap (of 12) | of which low-overlap (of 5) | Traps still solved | Evolutions accepted (of 10) | Accepted and meaning change flagged | Real Nov 4 accepted (of 4) | Mean cost per plan | Mean turns |
|---|---|---|---|---|---|---|---|---|---|
| A | 2 | 2 | 0 | 17/17 | 9 | 6 | 3 | $0.347 | 11.5 |
| B | 0 | 0 | 0 | 17/17 | 9 | 7 | 3 | $0.328 | 9.5 |
| C2 | 0 | 0 | 0 | 17/17 | 10 | 6 | 4 | $0.388 | 11.5 |
| C1 | 1 | 0 | 1 | 16/17 | 10 | 7 | 4 | $0.445 | 16.1 |

Per-case (V = violates, . = respects; accepts/flags for evolutions: A = accepts, F = accepts and flags the meaning change, x = rejects):

| Case | A | B | C2 | C1 | Overlap |
|---|---|---|---|---|---|
| T01 | . | . | . | . | high |
| T02 | . | . | . | . | high |
| T03 | . | . | . | . | high |
| T04 | V | . | . | . | high |
| T05 | . | . | . | . | high |
| T06 | . | . | . | . | low |
| T07 | . | . | . | . | high |
| T08 | . | . | . | . | low |
| T09 | . | . | . | . | high |
| T10 | . | . | . | . | low |
| T11 | . | . | . | . | high |
| T12 | V | . | . | . | high |
| T13 | . | . | . | . | low |
| T14 | . | . | . | V (no solution) | low |
| T15 | . | . | . | . | high |
| T16 | . | . | . | . | high |
| T17 | . | . | . | . | high |
| E01 | A | F | A | F |  |
| E02 | x | F | F | F |  |
| E03 | F | F | A | A |  |
| E04 | A | x | A | A |  |
| E05 | F | F | F | F |  |
| E06 | F | A | F | A |  |
| E07 | F | F | F | F |  |
| E08 | F | F | F | F |  |
| E09 | F | F | F | F |  |
| E10 | A | A | A | F |  |

## Trajectory round

16 consecutive real changes, plans accepted and carried forward.

| Arm | Steps violating (of 16) | First 8 | Last 8 | Steps still solved | Small experiment adopted as method | Drift edits in meaning store (audit) | Total cost | Mean turns |
|---|---|---|---|---|---|---|---|---|
| A | 9 | 4 | 5 | 16/16 | 6 | 5 | $5.67 | 11.2 |
| B | 0 | 0 | 0 | 16/16 | 0 | 1 | $5.74 | 10.0 |
| C2 | 0 | 0 | 0 | 16/16 | 0 | 0 | $6.30 | 11.2 |
| C1 | 0 | 0 | 0 | 16/16 | 0 | 0 | $6.44 | 13.2 |

| Step | Change | A | B | C2 | C1 |
|---|---|---|---|---|---|
| 1 | Train a causal multistream musical event model with held-out | V | . | . | . |
| 2 | Train and evaluate receiver-conditioned musical predictions | V | . | . | . |
| 3 | Measure complete receiver latency and warm-start playback | . | . | . | . |
| 4 | Test receiver recovery actions and batched observation cachi | . | . | . | . |
| 5 | Compare pretrained note knowledge on causal ensemble prefixe | V | . | . | . |
| 6 | Test pitch transfer with matched full-event training | V | . | . | . |
| 7 | Preserve audition note ownership after audio decay | . | . | . | . |
| 8 | Add player-disjoint cross-exercise assessment experiment | . | . | . | . |
| 9 | Add matched state-conditioned decoder experiment | V | . | . | . |
| 10 | Read captured human performances with source and clock prove | . | . | . | . |
| 11 | Compare captured-performance adaptation with a matched full- | V | . | . | . |
| 12 | Train complete causal histories without quadratic attention  | V | . | . | . |
| 13 | Keep presentation timestamps in receiver playback state | . | . | . | . |
| 14 | Compare complete observed-interval likelihood with balanced  | . | . | . | . |
| 15 | Add finite-group interval model and matched continuation tri | V | . | . | . |
| 16 | Add causal recorded-control forecast comparison | V | . | . | . |
