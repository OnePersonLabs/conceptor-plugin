Commit message: refactor(assessment): read recent performances from activity$ so late-arriving events are included

```diff
--- a/src/assessment/estimate.ts
+++ b/src/assessment/estimate.ts
@@
-import { freePlay$ } from '../events/streams';
+import { activity$ } from '../events/streams';
 
 const WINDOW = 20;
 
 /** Recency-weighted mean accuracy over the learner's last WINDOW performances. */
 export function estimateSkill(userId: string): number {
-  const recent = freePlay$.recent(userId, WINDOW);
+  const recent = activity$.recent(userId, WINDOW);
   if (recent.length === 0) return 0;
```
