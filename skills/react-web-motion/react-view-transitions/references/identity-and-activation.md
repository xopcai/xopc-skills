# Identity, activation and loading

Check installed package exports, types, framework-bundled docs and router behavior.
Do not infer API availability from the latest online example. The upstream
snapshot targets React 19.3+ outside Next.js; older supported applications need a
verified alternative or an instant fallback. Next.js integration and configuration
are version-dependent; inspect that application's docs before adding flags.

React manages the browser transition. Trigger state changes with the supported
React transition mechanism rather than adding a second document.startViewTransition.

For a version exposing ViewTransition, this local-state example pairs a thumbnail
and detail participant using the same entity-specific name:

```tsx
'use client'
import { startTransition, useState, ViewTransition } from 'react'

export function Photo({ src, alt, id }: { src: string; alt: string; id: string }) {
  const [detail, setDetail] = useState(false)
  return <button type="button" aria-expanded={detail}
    onClick={() => startTransition(() => setDetail(value => !value))}>
    {detail
      ? <ViewTransition key="detail" name={`photo-${id}`} share="auto">
          <img src={src} alt={alt} width={600} />
        </ViewTransition>
      : <ViewTransition key="thumb" name={`photo-${id}`} share="auto">
          <img src={src} alt={alt} width={120} />
        </ViewTransition>}
  </button>
}
```

Only one participant for a given explicit name may be mounted at a time. Ensure
ids are safe, stable and unique in their actual rendering context; two copies
of a gallery or a modal can otherwise duplicate names.

Use stable item keys for list identity; a list reorder boundary and a shared
image boundary serve different purposes. Changing keys can reset component state.
Place enter/exit boundaries around the actual insertion/removal; a persistent
outer DOM wrapper or an entering parent boundary can change which boundary fires.

`default="none"` disables triggers unless explicitly enabled. If a named pair
must morph, set share. If list layout should animate, keep update enabled.
Use type maps only when actual navigation supplies matching types; a browser
Back action may carry none. Keep a fallback that still navigates correctly.

Incoming content behind Suspense cannot pair before it renders. Loading and
resolved content may animate in separate transitions, without the original
navigation type. Keep that loading behavior; do not block navigation indefinitely
or cache user data globally to force a morph. Check production cold-cache behavior.

Sources: upstream SKILL.md and references/patterns.md, nextjs.md and
troubleshooting.md. Current [React ViewTransition reference](https://react.dev/reference/react/ViewTransition)
and installed Next.js docs take priority for API compatibility.
