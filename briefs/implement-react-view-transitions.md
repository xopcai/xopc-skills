# Scenario Brief: implement-react-view-transitions

## Status and evidence

Experimental; requested in the 2026-11-03 open-source skill intake. This is a provisional user-demand signal, not a measured user baseline.

## User and outcome

把明确的 React 转场需求变为有版本证据、无障碍和降级验证的交互动效。面向维护现有 React Web 产品的工程师，以可核验的项目输入和修改结果交付。

## Boundaries

Scope: Implement or debug React ViewTransition shared elements, list reorders, or enter/exit and route animations, with installed-version checks, reduced motion, and browser fallback.

Exclude: video production, native mobile animations, static interface design, and unrelated motion expansion. Local source review and already-authorized builds are allowed; deployments, dependency upgrades, private-data access and unrelated changes need task-specific authorization.

## Decision and evaluation

Adapt Vercel's explicitly MIT-licensed per-skill source at `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62`. Compare with existing frontend-design, module-design, systematic-debugging and react-native-best-practices: none owns this exact trigger and artifact. Fixtures cover ordinary, near-miss, unsupported-version, missing-evidence and failure cases. Stable promotion requires real project evaluation and no-Skill comparison.
