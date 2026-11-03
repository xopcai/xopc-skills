---
name: team-capacity-planning
description: Compare team demand with net available hours by role and period, exposing bottlenecks, overcommitment, assumptions, and feasible scope or timing alternatives.
license: Apache-2.0
metadata:
  author: XOPC Skills Team
  version: "0.20.0"
---

# Team Capacity Planning

XOPC adaptation of Anthropic's capacity-plan; modified 2026-11-03.

Expose where a team's commitments exceed feasible capacity; compare options
without assuming every hour or every role is interchangeable.

1. Define the team, planning periods, role/skill pools, work-hour basis, demand
   units and already authorized input sources. Use aggregate roles where possible;
   minimize personal calendars and employee identifiers.
2. Separate gross hours, absence, recurring overhead, explicit contingency,
   committed delivery work and proposed work. Assign each hour to one bucket to
   avoid subtracting meetings, BAU or reserves twice. Use the assumptions and
   formulas in [capacity accounting](references/capacity-accounting.md).
3. Build a table per role and period. Missing estimates are unknown rather than
   zero. Keep hiring/ramp-up, specialist availability, dependency timing and
   uncertain demand explicit. A surplus in one role or month cannot erase a
   shortage in another without a feasible transfer plan.
4. For normalized local inputs, run
   `python3 scripts/calculate_capacity.py capacity.json` using the contract in
   the reference. It prints calculations only; it neither reads calendars nor
   allocates staff. Use it only when each role pool is interchangeable within
   that period. Otherwise model smaller pools or explain the limitation.
5. Compare the current commitment with bounded alternatives: reduce scope,
   resequence, obtain verified capacity, or defer work. Distinguish a scenario
   from an approved plan. Avoid universal utilization targets; calibrate reserves
   to this team's interruption history and delivery risk.

## Deliverable

Return input provenance and unknowns, net capacity and demand by role/period,
utilization denominator, deficits that cannot be pooled away, dependency/ramp-up
limits, alternatives and owners of unresolved decisions. Report assumptions
behind every forecast. Do not score employee productivity or infer sensitive
traits. Assignment changes, hiring, calendar/tracker writes and external messages
require task-specific authorization.

Personal weekly-planning-review and business-budget-variance have distinct
artifacts. This skill owns team-level demand versus available delivery hours;
it does not claim a scheduling optimum or guaranteed completion date.
