Commit message: docs: tidy hardware tuning spec

Changed file: `spec.md`, full new text:

````markdown
# Hardware Tuning

## Purpose
Tune the leveling controller to the physical platform from a single source, so that hardware changes propagate everywhere and oscillations can be traced to a cause.

## Requirements

### Requirement: Single hardware profile
`src/hardware/profile.ts` SHALL be the only definition of physical constants: motor torque constant, gear ratio, IMU sample rate, platform inertia, and ballast tank geometry and drainage.

### Requirement: Derived tuning
`src/tuning/derive.ts` SHALL compute controller gains, filter cutoffs and rate limits from the hardware profile. Tuned values SHALL NOT appear as literals anywhere else; `derive.ts` contains only its documented derivation coefficients.

#### Scenario: Hardware change
- **WHEN** a hardware profile value changes
- **THEN** every dependent gain, cutoff and rate limit updates with no other edits

### Requirement: Controller model scope
The controller model covers platform inertia, motor authority and sensor filtering. Ballast-water slosh is outside the model.
````
