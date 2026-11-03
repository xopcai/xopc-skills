# Vercel skills intake — 2026-11-03

## Demand and discovery

The user requested useful open-source skills to supplement and publish in XOPC.
This is provisional intake authorization, not proof of repeated measured demand.
Existing catalog gaps were compared against native performance, frontend-design,
module-design and general debugging before choosing three narrow outcomes.

Discovery started at skills.sh and the pinned VoltAgent index
`90566136ede9a20351f452c5f99e9e593e961a84`. The latter's Vercel section links
next-best-practices, next-cache-components and next-upgrade. Tracing the original
next-skills repository revealed its migration notice at
`c522619e45aa3492fd2bfc916b308b275eff7798`: reference knowledge now lives in
Next.js bundled docs; current workflows live in vercel/next.js. It is not safe to
mirror the obsolete entries as maintained skills. The existing pinned index and
shortlist are unchanged; the discovery chain and exclusions are recorded here.

The live skills.sh leaderboard also exposed React performance and composition
from Vercel's agent-skills repository. GitHub API observed 33,422 repository stars
at review time. Popularity was only a discovery signal; inclusion depended on
specific catalog gaps, first-party examples, per-skill licensing and bounded
integration. View transitions was found by reviewing that same original source.

## Pinned source and selection

Repository: https://github.com/vercel-labs/agent-skills

Commit: `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62`.

| Source directory | Distributed skill | Reason |
|---|---|---|
| skills/react-best-practices | react-performance-review | Existing React/Next.js traces, bundles and render evidence need a dedicated diagnostic workflow |
| skills/composition-patterns | react-composition-design | React-specific variants, context and public consumer contracts differ from general module design |
| skills/react-view-transitions | react-view-transitions | Browser transition identity, activation, reduced motion and fallback require a distinct implementation workflow |

Each selected SKILL.md explicitly declares `license: MIT` and author `vercel`.
The repository has no repository-wide license. The decision is restricted to
these three directories. No separate copyright statement was supplied, so each
package attributes Vercel Engineering without inventing a copyright year and
includes the MIT permission text. SOURCE.json and the adaptation record pin the
license evidence and changes. The repository's MIT license does not override
other separately licensed third-party content.

Excluded: web-design-guidelines has no explicit per-skill license; deploy/CLI
skills add deployment/token coupling outside the requested catalog gaps; the
React Native offering overlaps the existing Callstack specialist. Old Next.js
best-practices/upgrade entries are not current distributable workflows.
Trail of Bits was also examined (CC-BY-SA-4.0 at repository level); specialized
security audit workflows and that redistribution model were not selected for
this bounded intake.

## Adaptation and review

Entrypoints and references are distilled derivatives; no upstream compiled
AGENTS.md, ZIPs, hooks, installers, telemetry or service credentials are bundled.
The review preserved independent-request and component-composition decisions,
while correcting overbroad guidance:

- useContext is still supported on React 19; use(Context) is optional.
- Functional state updates do not remove other closure dependencies.
- A lazy initializer is not SSR-safe access to browser storage.
- A window guard does not prove a module is excluded from a bundle.
- ViewTransition support is checked against installed APIs/framework docs;
  the skill does not silently upgrade to canary or implement every animation.
- Browser fallback cannot repair a missing React export at module load time.
- Baseline and after measurements must use comparable workload/cache conditions;
  illustrative upstream speedups are not measured application improvements.

All three are documentation-only Experimental packages. They preserve existing
user scope, auth/tenant boundaries, component state and accessibility. Their
trigger suites include 10 positive and 10 negative prompts each, and each has
5 task fixtures for ordinary, near-miss, unsupported or failed cases.

## Validation and limits

Local validation includes repository checks, existing script tests, fixed
VoltAgent shortlist verification, skill frontmatter validation, deterministic
Store packaging and reference/source integrity. A separate authored-case review
is recorded in evals/vercel-intake-review-2026-11.md. No independent model run,
no-Skill baseline, real application latency measurement, or cross-browser visual
validation is claimed. Those remain stable-promotion blockers.

Primary sources: [upstream](https://github.com/vercel-labs/agent-skills/tree/1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62),
[migration notice](https://github.com/vercel-labs/next-skills/tree/c522619e45aa3492fd2bfc916b308b275eff7798),
[React useContext](https://react.dev/reference/react/useContext),
[React ViewTransition](https://react.dev/reference/react/ViewTransition).
