# Render and state diagnosis

Use React Profiler and the affected interaction to distinguish expensive renders
from remounts, repeated effects and main-thread work outside React. React Compiler
may already optimize memoization; compare before adding manual memo/useCallback.

If fullName is always a function of firstName and lastName, derive it during
render instead of storing a second state value and synchronizing it in an effect.
Keep effects for external synchronization. Expensive pure derivations may justify
memoization when profiling supports it; cheap string concatenation does not.

When updating from previous state, use a functional update:

```tsx
setItems(current => [...current, incoming])
```

This fixes that state dependency; other reactive values still need correct
closure dependencies. Never erase an effect dependency merely to reduce work.

A component function declared inside another component creates a new type each
parent render. Move it to module scope and pass props when focus/state is being
lost. Preserve stable keys and state identity while doing so; `key={Math.random()}`
or changing keys can recreate the same bug.

For expensive initial state, a pure lazy initializer avoids evaluating it for
every render. Development Strict Mode may invoke it more than once. An index
built from initial props will not track future prop changes automatically.
Browser storage needs SSR, hydration and malformed-value handling; lazy useState
is not permission to read localStorage during server rendering.

Verify input typing, retained local state, effect cleanup and the actual measured
render cost. A reduced render count alone does not prove a faster user interaction.

Sources: adapted from upstream rerender-derived-state-no-effect,
rerender-functional-setstate, rerender-lazy-state-init and
rerender-no-inline-components. See [React state structure](https://react.dev/learn/choosing-the-state-structure)
and [preserving state](https://react.dev/learn/preserving-and-resetting-state).
