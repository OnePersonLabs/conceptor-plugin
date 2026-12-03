// Run with `npm run theme`; commit the output.
import { writeFileSync } from 'node:fs';
import { tokens } from '../src/design/tokens';

const css = `/* Generated from src/design/tokens.ts by scripts/build-theme.ts. Do not edit. */
:root {
  --color-text: ${tokens.color.text};
  --color-surface: ${tokens.color.surface};
  --font-body: ${tokens.font.body};
}
body { color: var(--color-text); background: var(--color-surface); font: var(--font-body); }
`;
writeFileSync('public/theme.css', css);
