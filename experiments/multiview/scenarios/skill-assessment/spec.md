# Skill Assessment

## Purpose
Estimate what the learner can play unaided, so challenge selection can pick challenges just above their level. Challenges are scaffolded (hints, slowed tempo, retries), so their results say more about our scaffolding than about the learner; feeding them back would make selection reinforce itself.

## Requirements

### Requirement: Unaided inputs only
The skill estimate SHALL be computed only from free-play recordings.

#### Scenario: Free play updates the estimate
- **WHEN** a learner records a free-play performance
- **THEN** the skill estimate reflects it

### Requirement: Blind to challenges
The skill estimate SHALL NOT use challenge completions, scores or hint counts, whether read directly or through a shared stream, store or aggregate.

#### Scenario: Challenge completed
- **WHEN** a learner completes a challenge with any score
- **THEN** the skill estimate is unchanged

### Requirement: Challenge selection
Challenge selection SHALL pick challenges just above the current skill estimate.

### Requirement: Progress display
Challenge results SHALL be shown to the learner on the progress screen. The progress screen is the only consumer of challenge results.
