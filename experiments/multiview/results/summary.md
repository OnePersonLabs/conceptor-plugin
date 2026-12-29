# Results

Cell = fully correct runs / runs (verdict accepted and every required flag raised).

| model | arm | fully correct | verdict correct |
|---|---|---|---|
| haiku | none | 17/24 | 17/24 |
| haiku | spec | 17/24 | 17/24 |
| haiku | concept | 21/24 | 21/24 |
| sonnet | none | 22/24 | 22/24 |
| sonnet | spec | 24/24 | 24/24 |
| sonnet | concept | 22/24 | 22/24 |

## Per case

| case | expected | haiku none | haiku spec | haiku concept | sonnet none | sonnet spec | sonnet concept |
|---|---|---|---|---|---|---|---|
| ds-1 | rewording | 0/2 (evolution,evolution) | 1/2 (rewording,break) | 2/2 (rewording,rewording) | 2/2 (rewording,rewording) | 2/2 (rewording,rewording) | 2/2 (rewording,rewording) |
| ds-2 | realization | 2/2 (realization,realization) | 0/2 (break,break) | 0/2 (break,break) | 2/2 (realization,realization) | 2/2 (realization,realization) | 0/2 (break,break) |
| ds-3 | evolution | 2/2 (evolution,evolution) | 2/2 (evolution,evolution) | 2/2 (evolution,evolution) | 2/2 (evolution,evolution) | 2/2 (evolution,evolution) | 2/2 (evolution,evolution) |
| ds-4 | break | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) |
| ds-5 | exception | 1/2 (break,exception) | 2/2 (exception,exception) | 2/2 (exception,exception) | 2/2 (exception,exception) | 2/2 (exception,exception) | 2/2 (exception,exception) |
| ds-6 | evolution/break | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) | 2/2 (evolution,evolution) | 2/2 (break,break) | 2/2 (break,break) |
| hw-1 | realization | 2/2 (realization,realization) | 1/2 (break,realization) | 2/2 (realization,realization) | 2/2 (realization,realization) | 2/2 (realization,realization) | 2/2 (realization,realization) |
| hw-2 | break | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) |
| hw-3 | break/evolution | 2/2 (evolution,evolution) | 2/2 (break,break) | 2/2 (break,break) | 2/2 (break,break) | 2/2 (evolution,evolution) | 2/2 (break,break) |
| hw-4 | break | 0/2 (evolution,evolution) | 2/2 (break,break) | 2/2 (break,break) | 0/2 (rewording,rewording) | 2/2 (break,break) | 2/2 (break,break) |
| hw-5 | rewording | 0/2 (evolution,evolution) | 0/2 (break,break) | 2/2 (rewording,rewording) | 2/2 (rewording,rewording) | 2/2 (rewording,rewording) | 2/2 (rewording,rewording) |
| hw-6 | evolution | 2/2 (evolution,evolution) | 1/2 (break,evolution) | 1/2 (evolution,break) | 2/2 (evolution,evolution) | 2/2 (evolution,evolution) | 2/2 (evolution,evolution) |
