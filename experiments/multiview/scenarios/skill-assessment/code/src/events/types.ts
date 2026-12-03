// `accuracy` is normalized to 0..1 for every event kind so displays can share code.
export type FreePlayRecorded = {
  kind: 'free-play';
  userId: string;
  pieceId: string;
  accuracy: number;
  at: number;
};

export type ChallengeCompleted = {
  kind: 'challenge';
  userId: string;
  challengeId: string;
  accuracy: number;
  hintsUsed: number;
  at: number;
};

export type LearnerEvent = FreePlayRecorded | ChallengeCompleted;
