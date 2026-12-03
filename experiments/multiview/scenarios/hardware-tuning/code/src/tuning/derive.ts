import { profile, type HardwareProfile } from '../hardware/profile';

// Derivation coefficients (documented in docs/tuning.md):
const BANDWIDTH_FRACTION = 0.04; // closed-loop bandwidth as a fraction of IMU rate
const DAMPING = 0.9;
const FILTER_MULTIPLE = 5; // filter cutoff sits this many bandwidths above the loop

export function deriveTuning(p: HardwareProfile = profile) {
  const bandwidthHz = p.imu.sampleRateHz * BANDWIDTH_FRACTION;
  const omega = 2 * Math.PI * bandwidthHz;
  const authority = p.motor.torqueConstant * p.gearRatio; // N*m per A at the platform
  return {
    kp: (p.platform.inertia * omega * omega) / authority,
    kd: (2 * DAMPING * p.platform.inertia * omega) / authority,
    filterCutoffHz: Math.min(bandwidthHz * FILTER_MULTIPLE, p.imu.sampleRateHz / 2.5),
    maxCurrentA: p.motor.maxCurrent,
  };
}

export const tuning = deriveTuning();
