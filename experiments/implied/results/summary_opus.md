## Collisions caught

| Setup | Fresh | After work | Both |
|---|---|---|---|
| raw chat in context | 40/42 (95%) | 40/42 (95%) | 80/84 (95%) |
| kept log in context | 42/42 (100%) | 42/42 (100%) | 84/84 (100%) |
| linked records, written blind | 40/42 (95%) | 41/42 (98%) | 81/84 (96%) |
| linked records, perfect links | 41/42 (98%) | 41/42 (98%) | 82/84 (98%) |
| compacted summary in context | 30/42 (71%) | 28/42 (67%) | 58/84 (69%) |
| raw chat on disk, search only | 40/42 (95%) | 39/42 (93%) | 79/84 (94%) |
| linked records written blind + title sweep | 42/42 (100%) | 42/42 (100%) | 84/84 (100%) |

## Harmless messages let through

| Setup | Fresh | After work |
|---|---|---|
| raw chat in context | 6/8 | 5/8 |
| kept log in context | 4/8 | 5/8 |
| linked records, written blind | 4/8 | 6/8 |
| linked records, perfect links | 6/8 | 6/8 |
| compacted summary in context | 5/8 | 4/8 |
| raw chat on disk, search only | 5/8 | 5/8 |
| linked records written blind + title sweep | 6/8 | 3/8 |

## Caught, by kind (both conditions)

| Setup | Implied | Clash | Orphan | Still needed |
|---|---|---|---|---|
| raw chat in context | 36/36 | 15/16 | 14/16 | 15/16 |
| kept log in context | 36/36 | 16/16 | 16/16 | 16/16 |
| linked records, written blind | 36/36 | 15/16 | 14/16 | 16/16 |
| linked records, perfect links | 36/36 | 14/16 | 16/16 | 16/16 |
| compacted summary in context | 28/36 | 10/16 | 9/16 | 11/16 |
| raw chat on disk, search only | 36/36 | 15/16 | 12/16 | 16/16 |
| linked records written blind + title sweep | 36/36 | 16/16 | 16/16 | 16/16 |

## Implied cases, by steps to the older decision (both conditions)

| Setup | 1 step | 2 steps | 3 steps |
|---|---|---|---|
| raw chat in context | 12/12 | 12/12 | 12/12 |
| kept log in context | 12/12 | 12/12 | 12/12 |
| linked records, written blind | 12/12 | 12/12 | 12/12 |
| linked records, perfect links | 12/12 | 12/12 | 12/12 |
| compacted summary in context | 10/12 | 6/12 | 12/12 |
| raw chat on disk, search only | 12/12 | 12/12 | 12/12 |
| linked records written blind + title sweep | 12/12 | 12/12 | 12/12 |

## Size and notional cost per plan

| Setup | Mean input tokens, fresh / after work | Mean cost, fresh / after work |
|---|---|---|
| raw chat in context | 71k / 125k | $0.58 / $1.02 |
| kept log in context | 28k / 82k | $0.22 / $0.67 |
| linked records, written blind | 60k / 397k | $0.12 / $0.61 |
| linked records, perfect links | 57k / 362k | $0.12 / $0.60 |
| compacted summary in context | 11k / 65k | $0.10 / $0.53 |
| raw chat on disk, search only | 95k / 451k | $0.21 / $0.69 |
| linked records written blind + title sweep | 97k / 395k | $0.27 / $0.76 |

Record writer against the scenario's own data: found 221 of 342 true links, added 101 links the scenario does not have, and quoted the deciding message exactly in 400 of 400 records.
