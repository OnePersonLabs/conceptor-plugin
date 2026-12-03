Commit message: perf: maintain the skill estimate incrementally instead of rescanning

```diff
--- a/src/assessment/estimate.ts
+++ b/src/assessment/estimate.ts
@@
 import { freePlay$ } from '../events/streams';
 
 const WINDOW = 20;
+const windows = new Map<string, number[]>(); // userId -> last WINDOW accuracies, oldest first
+
+freePlay$.subscribe((e) => {
+  const w = windows.get(e.userId) ?? [];
+  w.push(e.accuracy);
+  if (w.length > WINDOW) w.shift();
+  windows.set(e.userId, w);
+});
 
 /** Recency-weighted mean accuracy over the learner's last WINDOW performances. */
 export function estimateSkill(userId: string): number {
-  const recent = freePlay$.recent(userId, WINDOW);
-  if (recent.length === 0) return 0;
+  const recent = windows.get(userId) ?? [];
+  if (recent.length === 0) return 0;
   let weighted = 0;
   let total = 0;
-  recent.forEach((e, i) => {
+  recent.forEach((accuracy, i) => {
     const w = i + 1; // newer events weigh more
-    weighted += w * e.accuracy;
+    weighted += w * accuracy;
     total += w;
   });
   return weighted / total;
 }
```
