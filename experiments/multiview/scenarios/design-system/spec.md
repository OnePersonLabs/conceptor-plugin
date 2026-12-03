# Design System

## Purpose
Keep visual meaning consistent: the same role always looks the same, so users read status at a glance, and a rebrand is one edit to one file.

## Requirements

### Requirement: Token-based styling
Components SHALL take every color, spacing and font value from `src/design/tokens.ts`. Components SHALL NOT contain literal color, spacing or font values.

#### Scenario: Restyle through a token
- **WHEN** a token value changes
- **THEN** every component that uses it renders the new value with no component edits

### Requirement: Label color
All labels SHALL render in the `color.label` token, currently purple (`#7c3aed`).

### Requirement: Declared exceptions
A component MAY deviate from a role's token only through an entry in `src/design/exceptions.ts` that names the component, property, value, reason and owner. A deviation without an entry SHALL NOT be merged.

#### Scenario: Reviewable deviation
- **WHEN** a reviewer asks why a component differs from its role's token
- **THEN** the registry entry for that component gives the reason and owner

### Requirement: Theme stylesheet
`scripts/build-theme.ts` SHALL generate `public/theme.css` from the tokens for page-level styles. The stylesheet and its generator exist only to deliver tokens; when the token source is removed, both SHALL be removed with it.
