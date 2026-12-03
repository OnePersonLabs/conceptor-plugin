import { bus, type Stream } from './bus';
import type { ChallengeCompleted, FreePlayRecorded, LearnerEvent } from './types';

/** Every learner event, in arrival order. */
export const activity$: Stream<LearnerEvent> = bus;

export const freePlay$: Stream<FreePlayRecorded> = bus.only('free-play');

export const challenges$: Stream<ChallengeCompleted> = bus.only('challenge');
