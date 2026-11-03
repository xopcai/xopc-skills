# Motion, accessibility and fallback

Select the smallest animation that communicates continuity. A list-to-detail path
can express depth; unrelated tabs need not slide forward and back. Do not add all
upstream animation patterns to an application because they are available.

A fade recipe for an explicitly requested reveal:

```css
@keyframes reveal { from { opacity: 0; } to { opacity: 1; } }
::view-transition-new(.content-enter) {
  animation: reveal 180ms ease-out both;
}
::view-transition-old(.content-exit) {
  animation: reveal 120ms ease-in reverse both;
}
@media (prefers-reduced-motion: reduce) {
  ::view-transition-old(*),
  ::view-transition-new(*),
  ::view-transition-group(*) {
    animation-duration: 0s !important;
    animation-delay: 0s !important;
  }
}
```

Use matching `enter="content-enter"` / `exit="content-exit"` props only on an
installed API that supports view transition classes. Keep existing contrast,
focus visibility and accessible labels. Animation snapshots must not become a
second interactive UI. Do not remove focus outlines or make live controls inert
merely to hide a transition glitch.

Unsupported browser engines should commit the same state/navigation immediately.
Distinguish browser fallback from a missing React export: an older React package
cannot load a component that statically imports an unavailable export. Choose the
compatible implementation at integration time rather than claiming CSS fixes it.

Check the requested interaction under normal motion and reduced motion, browser
Back/Forward, rapid repeated activation, slow or rejected loading, duplicate
entities and focus restoration. Confirm scroll and form state are still correct.
Transition overlays can affect hit testing; verify interactions rather than
applying pointer-events overrides to all overlays by default.

Record actual browser/version, build mode, reproduction and observed outcome.
If no browser run occurred, mark visual behavior unverified and keep it as a
release limitation. Screenshot appearance alone does not prove keyboard or
reduced-motion behavior.

Sources: adapted from upstream references/css-recipes.md and SKILL.md accessibility
and implementation guidance; verify behavior in target browsers.
