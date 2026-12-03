Commit message: Make warning labels stand out (orange, per design feedback)

```diff
--- a/src/design/exceptions.ts
+++ b/src/design/exceptions.ts
@@
-export const exceptions: DesignException[] = [];
+export const exceptions: DesignException[] = [
+  {
+    component: 'WarningLabel',
+    property: 'color',
+    value: '#ea580c',
+    reason: 'Warnings must read as urgent next to ordinary purple labels (design review 2026-11-02).',
+    owner: 'design',
+  },
+];
--- a/src/components/WarningLabel.tsx
+++ b/src/components/WarningLabel.tsx
@@
 import { tokens } from '../design/tokens';
+import { exceptionFor } from '../design/exceptions';
 import { WarningIcon } from './icons';
 
 export function WarningLabel({ children }: { children: ReactNode }) {
+  const color = exceptionFor('WarningLabel', 'color') ?? tokens.color.label;
   return (
-    <span style={{ color: tokens.color.label, font: tokens.font.label, padding: tokens.space.sm }}>
+    <span style={{ color, font: tokens.font.label, padding: tokens.space.sm }}>
       <WarningIcon /> {children}
     </span>
   );
 }
```
