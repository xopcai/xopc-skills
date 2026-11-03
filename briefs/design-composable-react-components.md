# Scenario Brief: design-composable-react-components

## Status and evidence

Experimental; requested in the 2026-11-03 open-source skill intake. This is a provisional user-demand signal, not a measured user baseline.

## User and outcome

把膨胀的 React 组件 API 转化为可组合、行为兼容且可测试的组件契约。面向维护现有 React Web 产品的工程师，以可核验的项目输入和修改结果交付。

## Boundaries

Scope: Refactor a reusable React component API with conflicting boolean modes, duplicated variants, or state coupling into explicit compositions and an owned state contract.

Exclude: general module architecture, visual styling, performance-only tuning, and framework upgrades. Local source review and already-authorized builds are allowed; deployments, dependency upgrades, private-data access and unrelated changes need task-specific authorization.

## Decision and evaluation

Adapt Vercel's explicitly MIT-licensed per-skill source at `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62`. Compare with existing frontend-design, module-design, systematic-debugging and react-native-best-practices: none owns this exact trigger and artifact. Fixtures cover ordinary, near-miss, unsupported-version, missing-evidence and failure cases. Stable promotion requires real project evaluation and no-Skill comparison.
