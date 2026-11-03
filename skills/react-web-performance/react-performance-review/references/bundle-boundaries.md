# Client bundle boundaries

Inspect a production bundle report and route network trace. A large package is
only a useful target when it affects the user's critical route or interaction.
Keep server-only work out of client component imports and pass only needed,
authorized serializable fields across the server/client boundary.

For an optional heavy editor, defer loading until the panel is requested. In a
Next.js Client Component, a version-supported next/dynamic import may be suitable:

```tsx
'use client'
import dynamic from 'next/dynamic'
const Editor = dynamic(() => import('./Editor'), {
  loading: () => <p role="status">Loading editor…</p>,
})
export function EditorPanel({ open }: { open: boolean }) {
  return open ? <Editor /> : null
}
```

Keep the project's existing error boundary for a rejected chunk. Check focus and
retry behavior on slow or failed networks. If the library truly requires browser
APIs, use the version-supported client-only option in a Client Component; do not
turn off SSR for important initial content merely to reduce a bundle report.

A `typeof window` condition does not by itself prove code is excluded from a
bundle. Check emitted chunks and actual network requests. Dynamic import may
still be prefetched; report observed behavior. Moving code off the first request
can delay the first use, so measure both.

Do not introduce a new loader, CDN or analytics provider for a local optimization.
Avoid claiming the upstream example's byte size is the application's saving.

Sources: adapted from upstream bundle-dynamic-imports, bundle-conditional and
server-serialization rules. Verify against the installed Next.js lazy-loading
and Server/Client Component documentation.
