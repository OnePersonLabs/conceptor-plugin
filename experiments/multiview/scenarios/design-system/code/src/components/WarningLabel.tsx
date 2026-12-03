import type { ReactNode } from 'react';
import { tokens } from '../design/tokens';
import { WarningIcon } from './icons';

export function WarningLabel({ children }: { children: ReactNode }) {
  return (
    <span style={{ color: tokens.color.label, font: tokens.font.label, padding: tokens.space.sm }}>
      <WarningIcon /> {children}
    </span>
  );
}
