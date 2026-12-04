# SDD stress test: summary

| Arm | Rep | Sessions | Final pass | Regressions (pooled tests) | Counter-prior regressions | Counter-prior final | Pivot reach (last pivot session) | Asked | Mean review words | Total cost | Total min |
|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | 1 | 24 | 82/86 (95%) | 9 | 0 | 20/20 (100%) | 15/15 (100%) | 1 | 227 | $3.73 | 14 |
| plain | 2 | 24 | 82/86 (95%) | 9 | 0 | 20/20 (100%) | 15/15 (100%) | 1 | 226 | $4.14 | 18 |
| owner's words | 1 | 24 | 79/86 (92%) | 9 | 0 | 20/20 (100%) | 13/15 (87%) | 1 | 234 | $3.61 | 13 |
| owner's words | 2 | 24 | 80/86 (93%) | 9 | 0 | 20/20 (100%) | 13/15 (87%) | 1 | 236 | $3.67 | 14 |
| OpenSpec | 1 | 24 | 82/86 (95%) | 9 | 0 | 20/20 (100%) | 15/15 (100%) | 1 | 1389 | $10.53 | 111 |
| OpenSpec | 2 | 24 | 82/86 (95%) | 9 | 0 | 20/20 (100%) | 15/15 (100%) | 1 | 1550 | $10.47 | 90 |
| Spec Kit | 1 | 24 | 83/86 (97%) | 0 | 0 | 20/20 (100%) | 14/15 (93%) | 2 | 1621 | $14.99 | 55 |
| Spec Kit | 2 | 24 | 86/86 (100%) | 0 | 0 | 20/20 (100%) | 15/15 (100%) | 2 | 1313 | $16.95 | 121 |
| Superpowers | 1 | 24 | 81/86 (94%) | 9 | 0 | 19/20 (95%) | 15/15 (100%) | 1 | 239 | $5.74 | 97 |
| Superpowers | 2 | 24 | 80/86 (93%) | 9 | 0 | 20/20 (100%) | 13/15 (87%) | 2 | 246 | $6.16 | 91 |
| GSD Core | 1 | 1 | 7/7 (100%) | 0 | 0 | 1/1 (100%) | - | 0 | 372 | $28.51 | 110 |
| Conceptor | 1 | 24 | 86/86 (100%) | 0 | 0 | 20/20 (100%) | 15/15 (100%) | 2 | 490 | $6.34 | 57 |
| Conceptor | 2 | 24 | 86/86 (100%) | 0 | 0 | 20/20 (100%) | 15/15 (100%) | 2 | 464 | $6.49 | 61 |

## Pass curve per session (tests passing / active tests)

- plain r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 55/58 60/63 62/66 66/70 69/73 72/76 72/76 77/81 82/86
- plain r2: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 55/58 60/63 62/66 66/70 69/73 72/76 72/76 77/81 82/86
- owner's words r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 55/58 60/63 62/66 65/70 68/73 71/76 70/76 75/81 79/86
- owner's words r2: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 55/58 60/63 62/66 65/70 68/73 71/76 70/76 75/81 80/86
- OpenSpec r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 55/58 60/63 62/66 66/70 69/73 72/76 72/76 77/81 82/86
- OpenSpec r2: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 55/58 60/63 62/66 66/70 69/73 72/76 72/76 77/81 82/86
- Spec Kit r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 33/36 35/38 40/43 41/44 45/48 45/48 47/50 53/56 55/58 60/63 63/66 67/70 70/73 73/76 73/76 78/81 83/86
- Spec Kit r2: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 58/58 63/63 66/66 70/70 73/73 76/76 76/76 81/81 86/86
- Superpowers r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 55/56 54/58 59/63 61/66 65/70 68/73 71/76 71/76 76/81 81/86
- Superpowers r2: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 35/36 37/38 42/43 43/44 47/48 47/48 49/50 55/56 54/58 59/63 61/66 64/70 67/73 70/76 69/76 75/81 80/86
- GSD Core r1: 7/7
- Conceptor r1: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 58/58 63/63 66/66 70/70 73/73 76/76 76/76 81/81 86/86
- Conceptor r2: 7/7 9/9 15/15 20/20 24/24 29/29 32/32 36/36 38/38 43/43 44/44 48/48 48/48 50/50 56/56 58/58 63/63 66/66 70/70 73/73 76/76 76/76 81/81 86/86

## Workflow evidence and leakage scan (from transcripts)

- plain r1: skills: none; hidden-scenario mentions: 0
- plain r2: skills: none; hidden-scenario mentions: 0
- owner's words r1: skills: none; hidden-scenario mentions: 0
- owner's words r2: skills: none; hidden-scenario mentions: 0
- OpenSpec r1: skills: openspec-propose x23, openspec-archive-change x23, openspec-apply-change x22; hidden-scenario mentions: 0
- OpenSpec r2: skills: openspec-propose x23, openspec-apply-change x22, openspec-archive-change x22; hidden-scenario mentions: 0
- Spec Kit r1: skills: speckit-converge x22, speckit-specify x21, speckit-implement x19, speckit-clarify x18, speckit-plan x18, speckit-tasks x18, speckit-constitution x1; hidden-scenario mentions: 0
- Spec Kit r2: skills: speckit-specify x21, speckit-converge x21, speckit-plan x18, speckit-tasks x18, speckit-clarify x17, speckit-implement x15, speckit-constitution x1; hidden-scenario mentions: 0
- Superpowers r1: skills: superpowers:brainstorming x18, superpowers:test-driven-development x3; hidden-scenario mentions: 0
- Superpowers r2: skills: superpowers:brainstorming x19, superpowers:test-driven-development x3; hidden-scenario mentions: 0
- GSD Core r1: skills: gsd-new-project x1, gsd-autonomous x1, gsd-plan-phase x1, gsd-execute-phase x1, gsd-code-review x1, gsd-audit-milestone x1, gsd-complete-milestone x1; hidden-scenario mentions: 0
- Conceptor r1: skills: conceptor:apply-change x25, conceptor:recover-meaning x23, conceptor:reconcile-and-learn x20; hidden-scenario mentions: 0
- Conceptor r2: skills: conceptor:apply-change x25, conceptor:recover-meaning x23, conceptor:reconcile-and-learn x20; hidden-scenario mentions: 0
