import { estimateSkill } from '../assessment/estimate';
import { catalog } from './catalog';

const STRETCH = 0.05;

export function nextChallenge(userId: string) {
  const target = estimateSkill(userId) + STRETCH;
  return catalog.closestTo(target);
}
