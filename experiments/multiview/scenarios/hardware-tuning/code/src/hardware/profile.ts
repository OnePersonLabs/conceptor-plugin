// Physical constants for platform rev B. Units in comments.
export const profile = {
  motor: { torqueConstant: 0.085 /* N*m/A */, maxCurrent: 12 /* A */ },
  gearRatio: 48,
  imu: { sampleRateHz: 500 },
  platform: { inertia: 3.2 /* kg*m^2 */ },
  tank: { volumeL: 18, selfDraining: true },
} as const;

export type HardwareProfile = typeof profile;
