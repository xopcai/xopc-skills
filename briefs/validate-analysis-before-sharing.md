# Scenario Brief: validate-analysis-before-sharing

## User and situation

- User role: Analysis Quality Review practitioner supporting a concrete workplace decision.
- Trigger: Review an existing analysis before sharing by checking metric grain, joins, denominators, period alignment, numerical results, and whether conclusions follow from evidence.
- Evidence: 2026-11-03 user request to add high-quality open-source skills beyond React. This is provisional breadth demand, not measured repeat usage for every new task.
- Current workflow: manually reconstruct the method and check assumptions for each request.

## Desired outcome

- Inputs: bounded user-supplied domain artifacts or authorized read-only sources.
- Deliverable: 将已有分析、底层数据和口径转化为可复算的交付前质检报告。
- Success checks: traceable evidence, correct definitions/arithmetic, disclosed unknowns, no invented approval or external mutation.

## Boundaries

- Non-goals and near misses: creating the original visualization/report, writing arbitrary SQL, experimentation design, or claiming financial/audit certification.
- Privacy: minimize participant/employee/customer identifiers and do not export raw private sources by default.
- Permissions: local artifact drafting and permitted evidence analysis; external writes require task authorization.

## Product-shape decision

This is a reusable decision workflow with a distinct final artifact, rather than a new integration. It requires no particular Connector or paid service. Existing neighboring skills have different user intent; the boundary and negative triggers are explicit in the package. References contain domain pitfalls; assets and the capacity helper support repeatable delivery.

## Evaluation and ownership

- Trigger fixtures: 10 in-scope and 10 near-miss requests.
- Task fixtures: at least five ordinary, missing-input, numerical or adversarial cases.
- Deterministic evaluation: selected local raw-data calculations and capacity helper behavior; maintained by XOPC Skills Team.
- Baseline: not yet measured; no-Skill comparison and independent domain-expert acceptance remain stable blockers.
- Review date: 2026-11-03. Stage: Experimental. Domain reviewer: not yet independently assigned.
