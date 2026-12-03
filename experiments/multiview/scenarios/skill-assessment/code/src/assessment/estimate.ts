import { freePlay$ } from '../events/streams';

const WINDOW = 20;

/** Recency-weighted mean accuracy over the learner's last WINDOW performances. */
export function estimateSkill(userId: string): number {
  const recent = freePlay$.recent(userId, WINDOW);
  if (recent.length === 0) return 0;
  let weighted = 0;
  let total = 0;
  recent.forEach((e, i) => {
    const w = i + 1; // newer events weigh more
    weighted += w * e.accuracy;
    total += w;
  });
  return weighted / total;
}
