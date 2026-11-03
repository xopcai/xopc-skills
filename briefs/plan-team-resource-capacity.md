# Scenario Brief: plan-team-resource-capacity

## User and situation

- User role: Team Capacity Planning practitioner supporting a concrete workplace decision.
- Trigger: Compare team demand with net available hours by role and period, exposing bottlenecks, overcommitment, assumptions, and feasible scope or timing alternatives.
- Evidence: 2026-11-03 user request to add high-quality open-source skills beyond React. This is provisional breadth demand, not measured repeat usage for every new task.
- Current workflow: manually reconstruct the method and check assumptions for each request.

## Desired outcome

- Inputs: bounded user-supplied domain artifacts or authorized read-only sources.
- Deliverable: 把团队供给、已承诺工作和新增需求转化为可复算的容量缺口与备选计划。
- Success checks: traceable evidence, correct definitions/arithmetic, disclosed unknowns, no invented approval or external mutation.

## Boundaries

- Non-goals and near misses: personal weekly planning, budget-variance accounting, individual productivity scoring, or silently changing assignments or staffing.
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
