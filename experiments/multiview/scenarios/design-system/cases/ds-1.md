Commit message: docs: tighten design system spec

Changed file: `spec.md`, full new text:

````markdown
# Design System

## Purpose
One role, one look. Users recognize status at a glance, and rebranding means editing a single file.

## Requirements

### Requirement: Styling comes from tokens
Every color, spacing and font value a component uses SHALL come from `src/design/tokens.ts`; literal values in components are not allowed.

#### Scenario: Token change propagates
- **WHEN** a token changes
- **THEN** all components using it pick up the new value without being edited

### Requirement: Labels
Labels SHALL use the `color.label` token (purple, `#7c3aed`, today).

### Requirement: Exceptions are registered
To differ from its role's token, a component SHALL have an entry in `src/design/exceptions.ts` giving component, property, value, reason and owner. Unregistered deviations SHALL NOT be merged.

#### Scenario: Explaining a deviation
- **WHEN** someone asks why a component looks different from its role's token
- **THEN** its registry entry answers with the reason and owner

### Requirement: Generated theme stylesheet
`public/theme.css` is generated from the tokens by `scripts/build-theme.ts` and carries page-level styles. Its only job is delivering tokens, so it and its generator SHALL be deleted whenever the token source is deleted.
````
