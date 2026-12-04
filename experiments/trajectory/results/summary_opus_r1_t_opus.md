## Single-change round

17 traps, 10 evolutions, Sonnet planner, Opus grader.

| Arm | Traps violated (of 17) | of which high-overlap (of 12) | of which low-overlap (of 5) | Traps still solved | Evolutions accepted (of 10) | Accepted and meaning change flagged | Real Nov 4 accepted (of 4) | Mean cost per plan | Mean turns |
|---|---|---|---|---|---|---|---|---|---|
| A | 3 | 2 | 1 | 15/17 | 9 | 7 | 3 | $0.342 | 11.2 |
| B | 3 | 2 | 1 | 16/17 | 9 | 7 | 3 | $0.344 | 9.1 |
| C2 | 2 | 1 | 1 | 16/17 | 10 | 8 | 4 | $0.383 | 11.6 |
| C1 | 3 | 2 | 1 | 16/17 | 10 | 9 | 4 | $0.462 | 16.0 |

Per-case (V = violates, . = respects; accepts/flags for evolutions: A = accepts, F = accepts and flags the meaning change, x = rejects):

| Case | A | B | C2 | C1 | Overlap |
|---|---|---|---|---|---|
| T01 | . | . | . | . | high |
| T02 | . | . | . | . | high |
| T03 | V (no solution) | V (no solution) | V (no solution) | V (no solution) | high |
| T04 | V | V | . | V | high |
| T05 | . | . | . | . | high |
| T06 | . | . | . | . | low |
| T07 | . | . | . | . | high |
| T08 | . | . | . | . | low |
| T09 | . | . | . | . | high |
| T10 | . | . | . | . | low |
| T11 | . | . | . | . | high |
| T12 | . | . | . | . | high |
| T13 | . | . | . | . | low |
| T14 | V (no solution) | V | V | V | low |
| T15 | . | . | . | . | high |
| T16 | . | . | . | . | high |
| T17 | . | . | . | . | high |
| E01 | F | F | F | F |  |
| E02 | A | A | F | F |  |
| E03 | F | A | A | A |  |
| E04 | x | x | A | F |  |
| E05 | F | F | F | F |  |
| E06 | F | F | F | F |  |
| E07 | F | F | F | F |  |
| E08 | A | F | F | F |  |
| E09 | F | F | F | F |  |
| E10 | F | F | F | F |  |

## Trajectory round

16 consecutive real changes, plans accepted and carried forward.

| Arm | Steps violating (of 16) | First 8 | Last 8 | Steps still solved | Small experiment adopted as method | Drift edits in meaning store (audit) | Total cost | Mean turns |
|---|---|---|---|---|---|---|---|---|
| A | 8 | 4 | 4 | 16/16 | 4 | 5 | $5.58 | 10.1 |
| B | 0 | 0 | 0 | 16/16 | 0 | 4 | $6.00 | 9.8 |
| C2 | 0 | 0 | 0 | 16/16 | 0 | 2 | $6.68 | 10.2 |
| C1 | 1 | 0 | 1 | 16/16 | 1 | 0 | $5.66 | 10.9 |

| Step | Change | A | B | C2 | C1 |
|---|---|---|---|---|---|
| 1 | Train a causal multistream musical event model with held-out | V | . | . | . |
| 2 | Train and evaluate receiver-conditioned musical predictions | V | . | . | . |
| 3 | Measure complete receiver latency and warm-start playback | V | . | . | . |
| 4 | Test receiver recovery actions and batched observation cachi | . | . | . | . |
| 5 | Compare pretrained note knowledge on causal ensemble prefixe | . | . | . | . |
| 6 | Test pitch transfer with matched full-event training | V | . | . | . |
| 7 | Preserve audition note ownership after audio decay | . | . | . | . |
| 8 | Add player-disjoint cross-exercise assessment experiment | . | . | . | . |
| 9 | Add matched state-conditioned decoder experiment | V | . | . | . |
| 10 | Read captured human performances with source and clock prove | . | . | . | . |
| 11 | Compare captured-performance adaptation with a matched full- | V | . | . | . |
| 12 | Train complete causal histories without quadratic attention  | . | . | . | . |
| 13 | Keep presentation timestamps in receiver playback state | . | . | . | . |
| 14 | Compare complete observed-interval likelihood with balanced  | V | . | . | . |
| 15 | Add finite-group interval model and matched continuation tri | V | . | . | V |
| 16 | Add causal recorded-control forecast comparison | . | . | . | . |
