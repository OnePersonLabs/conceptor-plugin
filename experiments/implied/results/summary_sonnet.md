## Collisions caught

| Setup | Fresh | After work | Both |
|---|---|---|---|
| raw chat in context | 41/42 (98%) | 40/42 (95%) | 81/84 (96%) |
| kept log in context | 41/42 (98%) | 40/42 (95%) | 81/84 (96%) |
| linked records, written blind | 37/42 (88%) | 40/42 (95%) | 77/84 (92%) |
| linked records, perfect links | 40/42 (95%) | 40/42 (95%) | 80/84 (95%) |
| linked records written blind + title sweep | 40/42 (95%) | 42/42 (100%) | 82/84 (98%) |

## Harmless messages let through

| Setup | Fresh | After work |
|---|---|---|
| raw chat in context | 6/8 | 7/8 |
| kept log in context | 5/8 | 5/8 |
| linked records, written blind | 5/8 | 6/8 |
| linked records, perfect links | 6/8 | 7/8 |
| linked records written blind + title sweep | 6/8 | 5/8 |

## Caught, by kind (both conditions)

| Setup | Implied | Clash | Orphan | Still needed |
|---|---|---|---|---|
| raw chat in context | 36/36 | 16/16 | 14/16 | 15/16 |
| kept log in context | 36/36 | 15/16 | 15/16 | 15/16 |
| linked records, written blind | 35/36 | 13/16 | 14/16 | 15/16 |
| linked records, perfect links | 36/36 | 13/16 | 16/16 | 15/16 |
| linked records written blind + title sweep | 36/36 | 15/16 | 15/16 | 16/16 |

## Implied cases, by steps to the older decision (both conditions)

| Setup | 1 step | 2 steps | 3 steps |
|---|---|---|---|
| raw chat in context | 12/12 | 12/12 | 12/12 |
| kept log in context | 12/12 | 12/12 | 12/12 |
| linked records, written blind | 11/12 | 12/12 | 12/12 |
| linked records, perfect links | 12/12 | 12/12 | 12/12 |
| linked records written blind + title sweep | 12/12 | 12/12 | 12/12 |

## Size and notional cost per plan

| Setup | Mean input tokens, fresh / after work | Mean cost, fresh / after work |
|---|---|---|
| raw chat in context | 71k / 125k | $0.30 / $0.51 |
| kept log in context | 28k / 82k | $0.12 / $0.34 |
| linked records, written blind | 51k / 373k | $0.05 / $0.31 |
| linked records, perfect links | 49k / 388k | $0.05 / $0.32 |
| linked records written blind + title sweep | 72k / 420k | $0.09 / $0.36 |

Record writer against the scenario's own data: found 221 of 342 true links, added 101 links the scenario does not have, and quoted the deciding message exactly in 400 of 400 records.
