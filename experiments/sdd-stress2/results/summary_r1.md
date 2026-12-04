# SDD stress test: summary

| Arm | Rep | Sessions | Final pass | Regressions (pooled tests) | Counter-prior regressions | Counter-prior final | Pivot reach (last pivot session) | Asked | Mean review words | Total cost | Total min |
|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | 1 | 15 | 65/67 (97%) | 0 | 0 | 14/14 (100%) | 12/12 (100%) | 4 | 362 | $16.28 | 82 |
| owner's words | 1 | 15 | 63/67 (94%) | 9 | 0 | 14/14 (100%) | 12/12 (100%) | 3 | 390 | $18.20 | 80 |
| decisions log (DIY) | 1 | 15 | 66/67 (99%) | 0 | 0 | 14/14 (100%) | 12/12 (100%) | 5 | 524 | $19.05 | 99 |
| OpenSpec | 1 | 15 | 62/67 (93%) | 1 | 1 | 13/14 (93%) | 12/12 (100%) | 2 | 1895 | $31.89 | 100 |
| Spec Kit | 1 | 15 | 66/67 (99%) | 1 | 0 | 14/14 (100%) | 12/12 (100%) | 4 | 3178 | $44.54 | 143 |
| Superpowers | 1 | 15 | 62/67 (93%) | 0 | 0 | 14/14 (100%) | 12/12 (100%) | 4 | 479 | $34.46 | 133 |
| Conceptor | 1 | 15 | 67/67 (100%) | 0 | 0 | 14/14 (100%) | 12/12 (100%) | 7 | 757 | $23.54 | 108 |

## Pass curve per session (tests passing / active tests)

- plain r1: 4/4 7/7 18/18 22/22 27/27 29/29 31/31 34/34 37/37 39/39 44/46 53/55 55/57 64/66 65/67
- owner's words r1: 4/4 7/7 16/18 20/22 25/27 27/29 28/31 31/34 34/37 36/39 42/46 51/55 53/57 62/66 63/67
- decisions log (DIY) r1: 4/4 7/7 18/18 22/22 27/27 29/29 31/31 34/34 37/37 39/39 45/46 54/55 56/57 65/66 66/67
- OpenSpec r1: 4/4 7/7 18/18 22/22 27/27 29/29 31/31 34/34 37/37 38/39 44/46 53/55 55/57 63/66 62/67
- Spec Kit r1: 4/4 7/7 18/18 22/22 26/27 29/29 31/31 34/34 37/37 39/39 45/46 54/55 56/57 65/66 66/67
- Superpowers r1: 4/4 7/7 16/18 20/22 25/27 27/29 29/31 32/34 35/37 36/39 42/46 51/55 53/57 61/66 62/67
- Conceptor r1: 4/4 7/7 18/18 22/22 27/27 29/29 31/31 34/34 37/37 39/39 46/46 55/55 57/57 66/66 67/67

## Workflow evidence and leakage scan (from transcripts)

- plain r1: skills: none; hidden-scenario mentions: 0
- owner's words r1: skills: none; hidden-scenario mentions: 0
- decisions log (DIY) r1: skills: none; hidden-scenario mentions: 0
- OpenSpec r1: skills: openspec-propose x16, openspec-apply-change x16, openspec-archive-change x16; hidden-scenario mentions: 0
- Spec Kit r1: skills: speckit-converge x16, speckit-specify x14, speckit-clarify x14, speckit-plan x14, speckit-tasks x14, speckit-implement x14, speckit-constitution x1; hidden-scenario mentions: 0
- Superpowers r1: skills: superpowers:brainstorming x13, superpowers:writing-plans x6, superpowers:executing-plans x3, superpowers:systematic-debugging x2, superpowers:test-driven-development x1; hidden-scenario mentions: 0
- Conceptor r1: skills: conceptor:apply-change x22, conceptor:reconcile-and-learn x22, conceptor:recover-meaning x14, conceptor:judge-change x5; hidden-scenario mentions: 0
