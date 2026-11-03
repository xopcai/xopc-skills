# Capacity accounting and helper contract

Adapted by XOPC from Anthropic capacity-plan, 2026-11-03. Arithmetic helper is
XOPC-authored; it does not connect to employee systems or optimize a schedule.

For one role pool and planning period, use non-overlapping buckets:

- Net delivery capacity = gross hours - leave - overhead - reserve.
- Existing headroom = net delivery capacity - committed delivery hours.
- Scenario demand = committed delivery hours + proposed delivery hours.
- Remaining = net delivery capacity - scenario demand (may be negative).
- Deficit = max(0, -remaining).
- Utilization = scenario demand / net delivery capacity; undefined at zero capacity.

Gross hours are contractual working hours for that pool/period. Overhead includes
known meetings or non-delivery BAU only when not counted as committed work.
Reserve is additional contingency, not a second deduction for the same BAU.
Do not multiply by a generic 80% utilization factor after subtracting equivalent
reserves. Leave, overhead and reserve cannot together exceed gross hours in the
helper; model an impossible input as a correction needed, not negative supply.
Overcommitment of delivery work is allowed and should appear as a deficit.

## Local helper

Run `python3 scripts/calculate_capacity.py path/to/capacity.json` from the skill
folder (or use its absolute script path). Python 3 standard library only.
It reads one explicit local JSON file and prints one JSON result to stdout.
No source file is modified. Invalid, missing, duplicate, non-finite or negative
values cause a nonzero exit with an error on stderr, without printing raw inputs.

```json
{
  "schemaVersion": 1,
  "pools": [{
    "period": "2026-W45",
    "role": "analyst",
    "gross_hours": 80,
    "leave_hours": 8,
    "overhead_hours": 12,
    "reserve_hours": 8,
    "committed_hours": 40,
    "proposed_hours": 20
  }]
}
```

The result for this pool is net 52, existing headroom 12, scenario demand 60,
remaining -8 and deficit 8 hours. It reports utilization as demand divided by net
capacity, or null for zero capacity. Decimal result strings preserve arithmetic;
format or round only for presentation. Hour inputs support up to six decimal places and at most 1,000,000,000 hours per field. Period/role keys must be unique. Split
sub-periods if task sequencing matters; a monthly total does not prove a deadline
can be met. One employee's hours may not appear in multiple pools.

The helper calculates each pool independently. It deliberately does not subtract
one role's surplus from another role's deficit, aggregate across periods, estimate
missing demand, or infer capacity from a headcount alone. If people in one pool
are not interchangeable, use smaller pools. It does not assess candidate or
employee suitability. Staffing and scheduling decisions remain human-owned.

## Scenarios and uncertainty

Show a demand range when estimates are uncertain, keeping comparable assumptions
across alternatives. A planned hire contributes only from a plausible start and
ramp schedule. State whether overtime, contractor access or training is assumed;
never turn hypothetical staffing into approved capacity. Preserve pinned external
commitments and expose the need to renegotiate them when capacity is insufficient.
