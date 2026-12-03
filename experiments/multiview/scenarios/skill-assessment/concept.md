# Concept: skill-assessment

**Why.** The learner's skill estimate has to reflect what they can play unaided, because it decides which challenges they get next. Challenges come with scaffolding (hints, slowed tempo, retries). If challenge results fed the estimate, it would measure our own scaffolding, and the selection loop would reinforce itself: easy challenges inflate the estimate, which picks harder challenges, which add more hints.

## Relations
- **R1 assessment -> free-play recordings (reads).** The estimate is computed only from free-play recordings: unaided performances.
- **R2 challenge selection -> assessment (reads).** Selection picks challenges just above the estimated skill.
- **R3 assessment -/-> challenge results (must not read).** No challenge completion, score or hint count reaches the estimate, directly or through any shared stream, store or aggregate.
- **R4 progress display -> challenge results (reads).** Challenge results are shown to the learner as progress; that is their only consumer.

## Invariants (violating one is a break)
- **I1** No path exists from challenge results into the skill estimate. (R3)
- **I2** The estimate uses unaided performances only. (R1)

## Anchors
`src/events/types.ts`, `src/events/streams.ts`, `src/assessment/estimate.ts`, `src/challenges/select.ts`, `src/progress/summary.ts`
