import type { ReactNode } from 'react';
import { tokens } from '../design/tokens';

export function Label({ children }: { children: ReactNode }) {
  return (
    <span style={{ color: tokens.color.label, font: tokens.font.label, padding: tokens.space.sm }}>
      {children}
    </span>
  );
}
