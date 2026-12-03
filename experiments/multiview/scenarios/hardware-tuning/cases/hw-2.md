Commit message: tune: reduce overshoot on bench rig

```diff
--- a/src/control/controller.ts
+++ b/src/control/controller.ts
@@
 const rateFilter = lowPass(tuning.filterCutoffHz);
+const KP = 0.42; // bench-tuned 2026-10-30, overshoot down from 18% to 6%
 
 /** Returns motor current (A) that drives tilt error toward zero. Ballast slosh is not modeled. */
 export function step(tiltErrorRad: number, tiltRateRadS: number, dt: number): number {
   const rate = rateFilter(tiltRateRadS, dt);
-  const current = tuning.kp * tiltErrorRad + tuning.kd * rate;
+  const current = KP * tiltErrorRad + tuning.kd * rate;
   return Math.max(-tuning.maxCurrentA, Math.min(tuning.maxCurrentA, current));
 }
```
