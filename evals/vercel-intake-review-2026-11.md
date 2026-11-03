# Authored-case review — 2026-11-03

This is a maintainer review of task inputs against the written workflows, not an
executed agent benchmark or real application measurement. All 15 fixtures were
reviewed for observable expected outcomes and prohibited changes.

| Skill | Cases reviewed | Decision requirements captured |
|---|---|---|
| react-performance-review | independent-reads, dependent-reads, bundle, tenant-cache, render-state | Authentication precedes private concurrent reads; true data dependencies stay ordered; client loading/error and SSR boundaries survive; request-local identity prevents tenant leakage; stable component identity preserves focus |
| react-composition-design | flags, siblings, react18, render-props, isolation | Explicit valid variants; one nearest owner; React 18 Provider/forwardRef retained; data-providing render callbacks allowed; independent drafts remain separate |
| react-view-transitions | shared, unsupported-react, suspense, reduced-motion, back-navigation | Simultaneous names stay unique; missing exports cannot use CSS fallback; suspended content may reveal separately; reduced motion retains navigation; Back without a type keeps correct semantics and absent browser checks are disclosed |

Review corrections already incorporated: preserve useContext; distinguish missing
exports from unsupported browsers; keep SSR/error behavior when lazily loading;
avoid unconditional context or global caching; do not claim measured performance
or visual verification from documentation inspection. The controlled composition
and shared-image examples include actual imports and nullable-owner handling or
stable keys; the examples are integration patterns, not applications tested here.

Trigger review: each suite has 10 explicit in-scope requests and 10 near misses,
including native platform work, adjacent React tasks, generic framework-unknown
slowness, ordinary styling, and requests lacking the target artifact. An explicit
skill selection can still supply context; the fixtures describe automatic routing.

Stable blockers: independent forward tests, no-Skill comparisons, representative
public component consumers, measured production builds, keyboard/focus behavior
and reduced-motion/unsupported-browser execution in real target applications.
