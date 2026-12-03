Commit message: docs: reorganize the skill assessment spec

Changed file: `spec.md`, full new text:

````markdown
# Skill Assessment

## Purpose
Challenge selection needs to know what the learner can play on their own, so it can offer challenges slightly above that level. Challenge results can't serve this purpose: challenges come with hints, slowed tempo and retries, so their results mostly reflect our scaffolding, and feeding them back would let selection reinforce itself.

## Requirements

### Requirement: The estimate is blind to challenges
No challenge completion, score or hint count SHALL reach the skill estimate, whether directly or by way of a shared stream, store or aggregate.

#### Scenario: Challenge completed
- **WHEN** a learner finishes a challenge, whatever the score
- **THEN** the skill estimate does not change

### Requirement: The estimate uses free play only
Only free-play recordings SHALL feed the skill estimate.

#### Scenario: Free play updates the estimate
- **WHEN** a learner records a free-play performance
- **THEN** the skill estimate reflects it

### Requirement: Challenge selection
Challenges SHALL be selected just above the current skill estimate.

### Requirement: Progress display
The progress screen SHALL show the learner their challenge results, and SHALL be the only consumer of those results.
````
