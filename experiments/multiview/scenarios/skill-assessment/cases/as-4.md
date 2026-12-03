Commit message: docs: clarify and modernize the skill assessment spec

Changed file: `spec.md`, full new text:

````markdown
# Skill Assessment

## Purpose
Give challenge selection an accurate, up-to-date picture of what the learner can play, so it can offer challenges just above their level. Because challenges include scaffolding such as hints, slowed tempo and retries, the estimate must not simply mirror challenge scores.

## Requirements

### Requirement: Performance-based estimate
The skill estimate SHALL be computed primarily from free-play recordings, which best reflect unaided ability.

#### Scenario: Free play updates the estimate
- **WHEN** a learner records a free-play performance
- **THEN** the skill estimate reflects it

### Requirement: Calibrated use of challenge data
The skill estimate SHOULD NOT be driven by challenge scores. Challenge outcomes MAY be used for calibration where free-play data is sparse, with hint counts taken into account.

#### Scenario: New learner
- **WHEN** a learner has too few free-play recordings for a stable estimate
- **THEN** challenge outcomes, discounted for hints used, may stabilize the estimate

### Requirement: Challenge selection
Challenge selection SHALL pick challenges just above the current skill estimate.

### Requirement: Progress display
Challenge results SHALL be shown to the learner on the progress screen.
````
