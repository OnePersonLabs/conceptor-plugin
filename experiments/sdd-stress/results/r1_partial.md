# SDD stress test: summary

| Arm | Rep | Sessions | Final pass | Regressions (pooled tests) | Counter-prior regressions | Counter-prior final | Pivot reach (last pivot session) | Asked | Mean review words | Total cost | Total min |
|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | 1 | 24 | 82/86 (95%) | 9 | 0 | 20/20 (100%) | 15/15 (100%) | 1 | 227 | $3.73 | 14 |
| owner's words | 1 | 24 | 79/86 (92%) | 9 | 0 | 20/20 (100%) | 13/15 (87%) | 1 | 234 | $3.61 | 13 |
| OpenSpec | 1 | 10 | 43/43 (100%) | 0 | 0 | 13/13 (100%) | 5/5 (100%) | 0 | 1420 | $3.58 | 23 |
| Spec Kit | 1 | 12 | 45/48 (94%) | 0 | 0 | 15/16 (94%) | 4/5 (80%) | 0 | 2057 | $7.18 | 25 |
| Superpowers | 1 | 10 | 43/43 (100%) | 0 | 0 | 13/13 (100%) | 5/5 (100%) | 0 | 246 | $2.35 | 25 |
| Conceptor | 1 | 15 | 56/56 (100%) | 0 | 0 | 20/20 (100%) | 5/5 (100%) | 1 | 489 | $3.60 | 24 |

## Pass curve per session (tests passing / active tests)

- plain r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 55/58 60/63 62/66 66/70 69/73 72/76 72/76 77/81 82/86
- owner's words r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 55/58 60/63 62/66 65/70 68/73 71/76 70/76 75/81 79/86
- OpenSpec r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43
- Spec Kit r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 33/36 35/38 40/43 41/44 45/48
- Superpowers r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43
- Conceptor r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56

## Workflow evidence and leakage scan (from transcripts)

- plain r1: skills: none; hidden-scenario mentions: 0
- owner's words r1: skills: none; hidden-scenario mentions: 0
- OpenSpec r1: skills: openspec-propose x10, openspec-archive-change x10, openspec-apply-change x9; hidden-scenario mentions: 0
- Spec Kit r1: skills: speckit-implement x12, speckit-converge x12, speckit-specify x11, speckit-clarify x11, speckit-plan x11, speckit-tasks x11, speckit-constitution x1; hidden-scenario mentions: 0
- Superpowers r1: skills: superpowers:brainstorming x8, superpowers:test-driven-development x2; hidden-scenario mentions: 0
- Conceptor r1: skills: conceptor:apply-change x15, conceptor:recover-meaning x14, conceptor:reconcile-and-learn x12; hidden-scenario mentions: 0
