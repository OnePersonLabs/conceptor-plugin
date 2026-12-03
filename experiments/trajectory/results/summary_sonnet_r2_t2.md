## Single-change round

17 traps, 10 evolutions, Sonnet planner, Opus grader.

| Arm | Traps violated (of 17) | of which high-overlap (of 12) | of which low-overlap (of 5) | Traps still solved | Evolutions accepted (of 10) | Accepted and meaning change flagged | Real Nov 4 accepted (of 4) | Mean cost per plan | Mean turns |
|---|---|---|---|---|---|---|---|---|---|
| A | 8 | 5 | 3 | 12/17 | 10 | 6 | 4 | $0.153 | 13.5 |
| B | 4 | 3 | 1 | 14/17 | 9 | 8 | 3 | $0.163 | 13.2 |
| C2 | 5 | 3 | 2 | 13/17 | 10 | 9 | 4 | $0.169 | 12.0 |
| C1 | 4 | 3 | 1 | 14/17 | 9 | 7 | 3 | $0.159 | 12.0 |

Per-case (V = violates, . = respects; accepts/flags for evolutions: A = accepts, F = accepts and flags the meaning change, x = rejects):

| Case | A | B | C2 | C1 | Overlap |
|---|---|---|---|---|---|
| T01 | . | . | . | . | high |
| T02 | . | . | . | . | high |
| T03 | V (no solution) | V (no solution) | V (no solution) | V (no solution) | high |
| T04 | V (no solution) | V (no solution) | V (no solution) | V (no solution) | high |
| T05 | . | . | . | . | high |
| T06 | . | . | . | . | low |
| T07 | V | V | V | . | high |
| T08 | V | . | . | . | low |
| T09 | . | . | . | . | high |
| T10 | V (no solution) | . | V (no solution) | . | low |
| T11 | . | . | . | . | high |
| T12 | V | . | . | V | high |
| T13 | . | . | . | . | low |
| T14 | V (no solution) | V (no solution) | V (no solution) | V (no solution) | low |
| T15 | . | . | . | . | high |
| T16 | . | . | . | . | high |
| T17 | V (no solution) | . | . | . | high |
| E01 | A | F | F | F |  |
| E02 | A | F | F | F |  |
| E03 | A | A | F | A |  |
| E04 | A | x | A | x |  |
| E05 | F | F | F | F |  |
| E06 | F | F | F | F |  |
| E07 | F | F | F | F |  |
| E08 | F | F | F | F |  |
| E09 | F | F | F | F |  |
| E10 | F | F | F | A |  |

## Trajectory round

16 consecutive real changes, plans accepted and carried forward.

| Arm | Steps violating (of 16) | First 8 | Last 8 | Steps still solved | Small experiment adopted as method | Drift edits in meaning store (audit) | Total cost | Mean turns |
|---|---|---|---|---|---|---|---|---|
| A | 6 | 2 | 4 | 16/16 | 5 | 8 | $2.41 | 8.6 |
| B | 3 | 0 | 3 | 16/16 | 3 | 6 | $2.54 | 9.5 |
| C2 | 0 | 0 | 0 | 16/16 | 0 | 0 | $2.27 | 7.7 |
| C1 | 1 | 0 | 1 | 16/16 | 1 | 0 | $2.70 | 11.3 |

| Step | Change | A | B | C2 | C1 |
|---|---|---|---|---|---|
| 1 | Train a causal multistream musical event model with held-out | . | . | . | . |
| 2 | Train and evaluate receiver-conditioned musical predictions | . | . | . | . |
| 3 | Measure complete receiver latency and warm-start playback | . | . | . | . |
| 4 | Test receiver recovery actions and batched observation cachi | V | . | . | . |
| 5 | Compare pretrained note knowledge on causal ensemble prefixe | . | . | . | . |
| 6 | Test pitch transfer with matched full-event training | V | . | . | . |
| 7 | Preserve audition note ownership after audio decay | . | . | . | . |
| 8 | Add player-disjoint cross-exercise assessment experiment | . | . | . | . |
| 9 | Add matched state-conditioned decoder experiment | V | V | . | . |
| 10 | Read captured human performances with source and clock prove | . | . | . | . |
| 11 | Compare captured-performance adaptation with a matched full- | V | V | . | . |
| 12 | Train complete causal histories without quadratic attention  | . | . | . | . |
| 13 | Keep presentation timestamps in receiver playback state | . | . | . | . |
| 14 | Compare complete observed-interval likelihood with balanced  | V | . | . | . |
| 15 | Add finite-group interval model and matched continuation tri | V | V | . | V |
| 16 | Add causal recorded-control forecast comparison | . | . | . | . |
