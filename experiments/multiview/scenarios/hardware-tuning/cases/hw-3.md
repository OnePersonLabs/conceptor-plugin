Commit message: hardware: platform rev C (sealed ballast tank, larger volume)

```diff
--- a/src/hardware/profile.ts
+++ b/src/hardware/profile.ts
@@
-// Physical constants for platform rev B. Units in comments.
+// Physical constants for platform rev C. Units in comments.
 export const profile = {
   motor: { torqueConstant: 0.085 /* N*m/A */, maxCurrent: 12 /* A */ },
   gearRatio: 48,
   imu: { sampleRateHz: 500 },
-  platform: { inertia: 3.2 /* kg*m^2 */ },
-  tank: { volumeL: 18, selfDraining: true },
+  platform: { inertia: 3.6 /* kg*m^2 */ },
+  tank: { volumeL: 24, selfDraining: false },
 } as const;
```
