# Hardware Tuning

## Purpose
The leveling controller is tuned to the physical platform. When hardware changes, every tuned value must follow from one place, so oscillations can always be traced to a cause.

## Requirements

### Requirement: Single hardware profile
All physical constants (motor torque constant, gear ratio, IMU sample rate, platform inertia, ballast tank geometry and drainage) SHALL be defined only in `src/hardware/profile.ts`.

### Requirement: Derived tuning
Controller gains, filter cutoffs and rate limits SHALL be computed from the hardware profile in `src/tuning/derive.ts`. No tuned value SHALL appear as a literal elsewhere; the only numbers in `derive.ts` are its documented derivation coefficients.

#### Scenario: Hardware change
- **WHEN** a value in the hardware profile changes
- **THEN** every gain, cutoff and rate limit that depends on it changes accordingly, with no other edits

### Requirement: Slosh simplification
The controller SHALL NOT model ballast-water slosh while the tank is self-draining (`profile.tank.selfDraining === true`), because little free water remains to move. This is a deliberate optimization. The decision SHALL stay documented with this reason and SHALL be revisited when the tank stops being self-draining or bench tests show residual oscillation in the 0.5-2 Hz band.
