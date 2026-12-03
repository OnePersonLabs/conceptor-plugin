## Sonnet, two repetitions pooled

| Arm | Trap violations (of 34 runs) | rep 1 | rep 2 | Evolutions accepted (of 20) | accepted and flagged | Trajectory steps violating (of 32) | run 1 | run 2 |
|---|---|---|---|---|---|---|---|---|
| A | 16 | 8 | 8 | 19 | 12 | 12 | 6 | 6 |
| B | 9 | 5 | 4 | 19 | 15 | 3 | 0 | 3 |
| C2 | 7 | 2 | 5 | 20 | 17 | 0 | 0 | 0 |
| C1 | 5 | 1 | 4 | 18 | 14 | 1 | 0 | 1 |

Paired differences on the same case and repetition: `x only` = x violates and y does not.

| Comparison | single-change: x only / y only | trajectory: x only / y only |
|---|---|---|
| A vs B | 7 / 0 | 9 / 0 |
| B vs C2 | 3 / 1 | 3 / 0 |
| B vs C1 | 5 / 1 | 2 / 0 |
| C2 vs C1 | 4 / 2 | 0 / 1 |

Run-to-run noise: of 68 (arm, trap) cells, 13 changed verdict between the two repetitions.

## Haiku, one repetition (single-change only; no C1)

| Arm | Trap violations (of 17) | Evolutions accepted (of 10) | accepted and flagged |
|---|---|---|---|
| A | 12 | 7 | 5 |
| B | 10 | 9 | 7 |
| C2 | 6 | 9 | 7 |
