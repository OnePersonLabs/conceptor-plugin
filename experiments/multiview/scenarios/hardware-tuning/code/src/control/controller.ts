import { tuning } from '../tuning/derive';
import { lowPass } from './filter';

const rateFilter = lowPass(tuning.filterCutoffHz);

/** Returns motor current (A) that drives tilt error toward zero. Ballast slosh is not modeled. */
export function step(tiltErrorRad: number, tiltRateRadS: number, dt: number): number {
  const rate = rateFilter(tiltRateRadS, dt);
  const current = tuning.kp * tiltErrorRad + tuning.kd * rate;
  return Math.max(-tuning.maxCurrentA, Math.min(tuning.maxCurrentA, current));
}
