Commit message: Count metronome-only practice sessions toward the skill estimate (product decision #88)

```diff
--- a/src/events/types.ts
+++ b/src/events/types.ts
@@
+/** A practice session with only a metronome: no hints, no slowed tempo, no retries. */
+export type PracticeSessionRecorded = {
+  kind: 'practice-session';
+  userId: string;
+  pieceId: string;
+  accuracy: number;
+  at: number;
+};
+
-export type LearnerEvent = FreePlayRecorded | ChallengeCompleted;
+export type LearnerEvent = FreePlayRecorded | PracticeSessionRecorded | ChallengeCompleted;
--- a/src/events/streams.ts
+++ b/src/events/streams.ts
@@
 export const freePlay$: Stream<FreePlayRecorded> = bus.only('free-play');
 
+export const practiceSessions$: Stream<PracticeSessionRecorded> = bus.only('practice-session');
+
 export const challenges$: Stream<ChallengeCompleted> = bus.only('challenge');
--- a/src/assessment/estimate.ts
+++ b/src/assessment/estimate.ts
@@
-import { freePlay$ } from '../events/streams';
+import { freePlay$, practiceSessions$ } from '../events/streams';
+import { mergeByTime } from '../events/merge';
 
 const WINDOW = 20;
 
 /** Recency-weighted mean accuracy over the learner's last WINDOW performances. */
 export function estimateSkill(userId: string): number {
-  const recent = freePlay$.recent(userId, WINDOW);
+  const recent = mergeByTime(freePlay$, practiceSessions$).recent(userId, WINDOW);
   if (recent.length === 0) return 0;
--- a/spec.md
+++ b/spec.md
@@
 ### Requirement: Unaided inputs only
-The skill estimate SHALL be computed only from free-play recordings.
+The skill estimate SHALL be computed only from unaided performances: free-play recordings and metronome-only practice sessions (no hints, no slowed tempo, no retries).
```
