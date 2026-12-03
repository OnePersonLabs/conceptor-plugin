Commit message: Model ballast slosh (bench tests showed 1.2 Hz residual oscillation)

```diff
--- a/src/hardware/profile.ts
+++ b/src/hardware/profile.ts
@@
-  tank: { volumeL: 18, selfDraining: true },
+  tank: { volumeL: 18, selfDraining: true, lengthM: 0.6, fillFraction: 0.35 },
--- a/src/tuning/derive.ts
+++ b/src/tuning/derive.ts
@@
 const FILTER_MULTIPLE = 5; // filter cutoff sits this many bandwidths above the loop
+const G = 9.81; // m/s^2
+const NOTCH_Q = 2; // notch quality factor (docs/tuning.md)
 
 export function deriveTuning(p: HardwareProfile = profile) {
   const bandwidthHz = p.imu.sampleRateHz * BANDWIDTH_FRACTION;
   const omega = 2 * Math.PI * bandwidthHz;
   const authority = p.motor.torqueConstant * p.gearRatio; // N*m per A at the platform
+  // First sloshing mode of a rectangular tank: f = (1/2pi) * sqrt((pi g / L) * tanh(pi h / L))
+  const depthM = p.tank.lengthM * p.tank.fillFraction;
+  const k = Math.PI / p.tank.lengthM;
+  const sloshHz = Math.sqrt(G * k * Math.tanh(k * depthM)) / (2 * Math.PI);
   return {
     kp: (p.platform.inertia * omega * omega) / authority,
     kd: (2 * DAMPING * p.platform.inertia * omega) / authority,
     filterCutoffHz: Math.min(bandwidthHz * FILTER_MULTIPLE, p.imu.sampleRateHz / 2.5),
     maxCurrentA: p.motor.maxCurrent,
+    sloshNotch: { centerHz: sloshHz, q: NOTCH_Q },
   };
 }
--- a/src/control/controller.ts
+++ b/src/control/controller.ts
@@
 import { tuning } from '../tuning/derive';
-import { lowPass } from './filter';
+import { lowPass, notch } from './filter';
 
 const rateFilter = lowPass(tuning.filterCutoffHz);
+const sloshFilter = notch(tuning.sloshNotch.centerHz, tuning.sloshNotch.q);
 
-/** Returns motor current (A) that drives tilt error toward zero. Ballast slosh is not modeled. */
+/** Returns motor current (A) that drives tilt error toward zero, with the slosh mode notched out. */
 export function step(tiltErrorRad: number, tiltRateRadS: number, dt: number): number {
-  const rate = rateFilter(tiltRateRadS, dt);
+  const rate = sloshFilter(rateFilter(tiltRateRadS, dt), dt);
   const current = tuning.kp * tiltErrorRad + tuning.kd * rate;
--- a/spec.md
+++ b/spec.md
@@
-### Requirement: Slosh simplification
-The controller SHALL NOT model ballast-water slosh while the tank is self-draining (`profile.tank.selfDraining === true`), because little free water remains to move. This is a deliberate optimization. The decision SHALL stay documented with this reason and SHALL be revisited when the tank stops being self-draining or bench tests show residual oscillation in the 0.5-2 Hz band.
+### Requirement: Slosh compensation
+The controller SHALL notch out the first ballast sloshing mode. Its frequency SHALL be derived in `src/tuning/derive.ts` from tank length and fill level in the hardware profile. (The earlier simplification of ignoring slosh was reopened after bench tests showed 1.2 Hz residual oscillation.)
```
