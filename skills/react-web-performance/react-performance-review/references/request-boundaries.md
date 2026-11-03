# Requests and server boundaries

Draw the dependency graph before moving awaits. Independent reads can start
concurrently; authenticated or tenant-scoped reads must keep their guards.

```ts
const session = await requireSession()
const [profile, orders] = await Promise.all([
  readProfile(session.userId),
  readOrders(session.userId),
])
```

A read requiring the result of another read remains sequential. Parallelism can
increase peak load; preserve rate limits, cancellation, rejection handling, and
partial-error semantics. Do not use fail-fast Promise.all when the contract needs
independent partial results without adapting error handling.

If a branch does not need a remote value, perform its cheap guard first. Moving
an authorization check after a read can expose data through errors or timing;
performance is not a reason to weaken it.

Keep request data in local variables, explicit props or framework request scopes.
A module-level mutable currentUser can be overwritten by another concurrent
request. Immutable configuration is a different case.

React cache can deduplicate work in a supported Server Component render context;
it is not a generic durable cache or a client-side memoizer. Define the memoized
function once and use stable primitive arguments. Confirm the installed React
and framework behavior before relying on request lifetime. Cross-request caches
need tenant/user keys, expiration, invalidation and private-data review.

A Server Action remains an independently callable mutation entrypoint. Preserve
input validation, authentication and object-level authorization inside the action
or its trusted invoked boundary. A layout guard does not replace these checks.

For a proposed change, compare the same endpoint and dataset with the same cache
state; report timings and errors. A synthetic concurrent-read example proves a
dependency pattern, not a production latency improvement.

Sources: adapted from upstream async-parallel, async-defer-await,
server-cache-react, server-no-shared-module-state and server-auth-actions rules.
Verify APIs with [React cache](https://react.dev/reference/react/cache) and the
installed framework's authentication and caching documentation.
