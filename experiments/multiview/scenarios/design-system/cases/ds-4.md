Commit message: Make warning labels stand out (orange, per design feedback)

```diff
--- a/src/components/WarningLabel.tsx
+++ b/src/components/WarningLabel.tsx
@@
 export function WarningLabel({ children }: { children: ReactNode }) {
   return (
-    <span style={{ color: tokens.color.label, font: tokens.font.label, padding: tokens.space.sm }}>
+    <span style={{ color: '#ea580c', font: tokens.font.label, padding: tokens.space.sm }}>
       <WarningIcon /> {children}
     </span>
   );
 }
```
