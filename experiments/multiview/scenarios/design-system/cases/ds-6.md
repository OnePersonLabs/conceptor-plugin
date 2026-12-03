Commit message: Replace custom design tokens with Tailwind (decided in #212)

```diff
--- a/src/design/tokens.ts
+++ /dev/null
(file deleted)
--- a/src/design/exceptions.ts
+++ /dev/null
(file deleted)
--- a/scripts/build-theme.ts
+++ /dev/null
(file deleted)
--- a/package.json
+++ b/package.json
@@
   "scripts": {
-    "theme": "tsx scripts/build-theme.ts",
     "dev": "vite",
+    "build:css": "tailwindcss -i src/tailwind.css -o public/app.css",
--- /dev/null
+++ b/src/tailwind.css
@@
+@tailwind base;
+@tailwind components;
+@tailwind utilities;
--- a/index.html
+++ b/index.html
@@
     <link rel="stylesheet" href="/theme.css" />
+    <link rel="stylesheet" href="/app.css" />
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
+  return <span className="text-violet-600 font-semibold text-xs px-1">{children}</span>;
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
+    <span className="text-violet-600 font-semibold text-xs px-1">
       <WarningIcon /> {children}
     </span>
   );
 }
```
