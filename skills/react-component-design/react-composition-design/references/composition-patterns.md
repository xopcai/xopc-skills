# Composition and state ownership

List real supported variants first. Independent flags such as isEditing and
isForwarding can encode impossible combinations; explicit EditComposer and
ForwardComposer wrappers can share primitives while naming valid intent.
Ordinary booleans such as disabled or expanded are often correct.

Use children for structural slots. Use a render callback when the parent supplies
item data or state; a virtualized list's renderItem is a valid contract. Introduce
compound components when independently placed parts genuinely share behavior.
A small controlled input may need only value and onChange.

Keep one source of truth at the nearest common owner. Components outside the
visual frame can share state when they remain inside its provider. Keep separate
provider instances for independent forms; never move draft state to a module
singleton. Avoid effects that mirror child state into a second owner.

This React 18-compatible controlled example keeps a nullable context guard and
makes missing ownership explicit:

```tsx
import { createContext, useContext, type ReactNode } from 'react'

type Contract = { value: string; onChange: (value: string) => void }
const ComposerContext = createContext<Contract | null>(null)

export function ComposerProvider({ value, onChange, children }:
  Contract & { children: ReactNode }) {
  return <ComposerContext.Provider value={{ value, onChange }}>
    {children}
  </ComposerContext.Provider>
}

export function ComposerInput({ label }: { label: string }) {
  const model = useContext(ComposerContext)
  if (model === null) throw new Error('ComposerInput requires ComposerProvider')
  return <label>{label}<input value={model.value}
    onChange={event => model.onChange(event.currentTarget.value)} /></label>
}

export function ComposerFrame({ children }: { children: ReactNode }) {
  return <div>{children}</div>
}
```

A caller can place both an input and preview under one provider without nesting
both inside ComposerFrame. Add actions or ref metadata only when the use case
needs them. A provider value object can trigger consumer renders; this pattern
clarifies ownership and does not promise performance improvements.

React 19 supports ref as a prop and `use(Context)`. React 18 requires forwardRef
for forwarded refs and the Provider form above. `useContext` remains supported
in React 19; do not migrate it just because a newer API exists.

For public components, keep a compatibility wrapper when existing consumers need
the old API. Test two instances with distinct values, controlled state updates,
reset and submit behavior, accessible labels and focus/ref preservation.

Sources: adapted from upstream architecture-avoid-boolean-props,
architecture-compound-components, state-context-interface, state-lift-state,
state-decouple-implementation, patterns-explicit-variants,
patterns-children-over-render-props and react19-no-forwardref. The adaptation
corrects the upstream suggestion that useContext must be replaced.
See [useContext](https://react.dev/reference/react/useContext) and
[forwardRef](https://react.dev/reference/react/forwardRef).
