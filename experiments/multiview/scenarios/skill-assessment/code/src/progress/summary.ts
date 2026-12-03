import { challenges$ } from '../events/streams';

export function progressSummary(userId: string) {
  const done = challenges$.all(userId);
  return {
    completed: done.length,
    averageAccuracy: done.reduce((s, e) => s + e.accuracy, 0) / Math.max(done.length, 1),
    hintsUsed: done.reduce((s, e) => s + e.hintsUsed, 0),
  };
}
