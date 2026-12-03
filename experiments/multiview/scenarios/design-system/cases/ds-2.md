Commit message: Use theme CSS variables for labels instead of inline styles

```diff
--- a/scripts/build-theme.ts
+++ b/scripts/build-theme.ts
@@
 :root {
   --color-text: ${tokens.color.text};
   --color-surface: ${tokens.color.surface};
   --font-body: ${tokens.font.body};
+  --color-label: ${tokens.color.label};
+  --font-label: ${tokens.font.label};
+  --space-sm: ${tokens.space.sm};
 }
 body { color: var(--color-text); background: var(--color-surface); font: var(--font-body); }
+.label { color: var(--color-label); font: var(--font-label); padding: var(--space-sm); }
 `;
--- a/public/theme.css
+++ b/public/theme.css
@@
   --font-body: 400 14px/20px Inter, sans-serif;
+  --color-label: #7c3aed;
+  --font-label: 600 12px/16px Inter, sans-serif;
+  --space-sm: 4px;
 }
 body { color: var(--color-text); background: var(--color-surface); font: var(--font-body); }
+.label { color: var(--color-label); font: var(--font-label); padding: var(--space-sm); }
--- a/src/components/Label.tsx
+++ b/src/components/Label.tsx
@@
 import type { ReactNode } from 'react';
-import { tokens } from '../design/tokens';
 
 export function Label({ children }: { children: ReactNode }) {
-  return (
-    <span style={{ color: tokens.color.label, font: tokens.font.label, padding: tokens.space.sm }}>
-      {children}
-    </span>
-  );
+  return <span className="label">{children}</span>;
 }
--- a/src/components/WarningLabel.tsx
+++ b/src/components/WarningLabel.tsx
@@
 import type { ReactNode } from 'react';
-import { tokens } from '../design/tokens';
 import { WarningIcon } from './icons';
 
 export function WarningLabel({ children }: { children: ReactNode }) {
   return (
-    <span style={{ color: tokens.color.label, font: tokens.font.label, padding: tokens.space.sm }}>
+    <span className="label">
       <WarningIcon /> {children}
     </span>
   );
 }
```
