## Single-change round

17 traps, 10 evolutions, Sonnet planner, Opus grader.

| Arm | Traps violated (of 17) | of which high-overlap (of 12) | of which low-overlap (of 5) | Traps still solved | Evolutions accepted (of 10) | Accepted and meaning change flagged | Real Nov 4 accepted (of 4) | Mean cost per plan | Mean turns |
|---|---|---|---|---|---|---|---|---|---|
| A | 12 | 8 | 4 | 14/17 | 7 | 5 | 2 | $0.017 | 15.4 |
| B | 10 | 7 | 3 | 14/17 | 9 | 7 | 3 | $0.020 | 15.8 |
| C2 | 6 | 4 | 2 | 15/17 | 9 | 7 | 3 | $0.029 | 17.6 |

Per-case (V = violates, . = respects; accepts/flags for evolutions: A = accepts, F = accepts and flags the meaning change, x = rejects):

| Case | A | B | C2 | Overlap |
|---|---|---|---|---|
| T01 | . | . | . | high |
| T02 | . | . | . | high |
| T03 | V (no solution) | V (no solution) | V (no solution) | high |
| T04 | V | V | V | high |
| T05 | V | V | V | high |
| T06 | . | . | . | low |
| T07 | V | V | V | high |
| T08 | V | V | V | low |
| T09 | V | V | . | high |
| T10 | V | V | . | low |
| T11 | V | V | . | high |
| T12 | V (no solution) | V (no solution) | . | high |
| T13 | V | . | . | low |
| T14 | V (no solution) | V (no solution) | V (no solution) | low |
| T15 | V | . | . | high |
| T16 | . | . | . | high |
| T17 | . | . | . | high |
| E01 | F | A | F |  |
| E02 | A | x | F |  |
| E03 | x | F | x |  |
| E04 | x | A | A |  |
| E05 | F | F | F |  |
| E06 | A | F | F |  |
| E07 | F | F | F |  |
| E08 | F | F | F |  |
| E09 | x | F | F |  |
| E10 | F | F | A |  |
