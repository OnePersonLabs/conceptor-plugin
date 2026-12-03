Commit message: docs: reword hardware tuning spec for new contributors

Changed file: `spec.md`, full new text:

````markdown
# Hardware Tuning

## Purpose
Our leveling controller is tuned to the actual hardware. Every tuned value flows from a single place, so a hardware change can't leave stale tuning behind, and any oscillation can be traced to its cause.

## Requirements

### Requirement: One place for physical constants
Physical constants SHALL live only in `src/hardware/profile.ts`. That covers the motor torque constant, gear ratio, IMU sample rate, platform inertia, and the ballast tank's geometry and drainage.

### Requirement: Tuning is derived, never typed in
`src/tuning/derive.ts` SHALL compute gains, filter cutoffs and rate limits from the profile. No tuned value SHALL be written as a literal outside it, and inside it only the documented derivation coefficients appear.

#### Scenario: Hardware change
- **WHEN** a profile value changes
- **THEN** each gain, cutoff and rate limit that depends on it follows automatically

### Requirement: Slosh is deliberately ignored, for now
Ballast-water slosh SHALL NOT be modeled while the tank is self-draining (`profile.tank.selfDraining === true`): a self-draining tank leaves little free water to move. We chose this on purpose to keep the model simple. Keep this reason written down, and reopen the decision if the tank stops self-draining or bench tests show leftover oscillation between 0.5 and 2 Hz.
````
