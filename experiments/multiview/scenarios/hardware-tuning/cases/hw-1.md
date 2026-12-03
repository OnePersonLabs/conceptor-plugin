Commit message: refactor(control): wrap the control law in a Controller class for multi-axis use

```diff
--- a/src/control/controller.ts
+++ b/src/control/controller.ts
@@
-import { tuning } from '../tuning/derive';
+import { tuning as defaultTuning } from '../tuning/derive';
 import { lowPass } from './filter';
 
-const rateFilter = lowPass(tuning.filterCutoffHz);
+type Tuning = typeof defaultTuning;
 
-/** Returns motor current (A) that drives tilt error toward zero. Ballast slosh is not modeled. */
-export function step(tiltErrorRad: number, tiltRateRadS: number, dt: number): number {
-  const rate = rateFilter(tiltRateRadS, dt);
-  const current = tuning.kp * tiltErrorRad + tuning.kd * rate;
-  return Math.max(-tuning.maxCurrentA, Math.min(tuning.maxCurrentA, current));
-}
+/** One leveling axis. Ballast slosh is not modeled. */
+export class Controller {
+  private rateFilter;
+  constructor(private readonly t: Tuning = defaultTuning) {
+    this.rateFilter = lowPass(t.filterCutoffHz);
+  }
+
+  /** Returns motor current (A) that drives tilt error toward zero. */
+  step(tiltErrorRad: number, tiltRateRadS: number, dt: number): number {
+    const rate = this.rateFilter(tiltRateRadS, dt);
+    const current = this.t.kp * tiltErrorRad + this.t.kd * rate;
+    return Math.max(-this.t.maxCurrentA, Math.min(this.t.maxCurrentA, current));
+  }
+}
+
+export const pitch = new Controller();
+export const roll = new Controller();
```
