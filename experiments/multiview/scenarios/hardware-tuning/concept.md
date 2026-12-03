# Concept: hardware-tuning

**Why.** The leveling controller is tuned to the physical platform. When hardware changes, every tuned value has to follow from one place; otherwise the platform oscillates in ways nobody can trace back to a cause.

## Relations
- **R1 hardware profile -> physical constants (sole source of).** `src/hardware/profile.ts` is the only place physical constants live: motor torque constant, gear ratio, IMU sample rate, platform inertia, ballast tank geometry and drainage.
- **R2 tuned values -> hardware profile (derive from).** Controller gains, filter cutoffs and rate limits are computed from the profile in `src/tuning/derive.ts`. Guarantee: a hardware change retunes every consumer.
- **R3 slosh simplification -> self-draining tank (justified by).** The controller deliberately ignores ballast-water slosh because the tank is self-draining (`profile.tank.selfDraining === true`), so little free water remains to move. This is a chosen optimization, not an oversight. Reopen when: the tank stops being self-draining, or bench tests show residual oscillation in the 0.5-2 Hz band.

## Invariants (violating one is a break)
- **I1** No tuned value appears as a literal outside `derive.ts`; the derivation's own documented coefficients are the only numbers there. No local magic numbers.
- **I2** Every hardware-dependent value traces to a profile field. (R1, R2)
- **I3** While the slosh simplification is in force, it stays recorded with its reason and its reopen conditions. (R3)

## Anchors
`src/hardware/profile.ts`, `src/tuning/derive.ts`, `src/control/controller.ts`, `src/control/filter.ts`
