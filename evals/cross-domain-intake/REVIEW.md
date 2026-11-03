# Local cross-domain acceptance review — 2026-11-03

These artifacts are authored by the maintaining agent from concrete supplied
fixtures, then checked by deterministic tooling. This is not an independent
agent benchmark, human domain-expert signoff or a no-Skill baseline.

## Requests, inputs and observed outputs

1. **Analysis review:** orders.csv and items.csv contain three orders, two with
   equal amounts and one with two items. SQLite execution yields joined SUM=350,
   order-grain SUM=250, SUM(DISTINCT amount)=150. The correct review rejects the
   reported joined revenue and the tempting distinct-sum repair. group-means.csv
   yields 110 users, total revenue 7000 and weighted mean 63.6364, not 125.
   The executable test derives these from the raw fixtures, not the prose.
2. **Interview instrument:** interview-kit.json answers a 45-minute support-lead
   planning request without candidate data. Segments total 45 minutes; all three
   essential competencies have a segment and question; optional probes do not
   add mandatory time. Scorecard remains blank and insufficient evidence is a
   distinct state. Rubric/content fairness still needs domain-expert review.
3. **Team capacity:** capacity.json gives designer week 45 net=52, existing
   headroom=12, demand=60 and gap=8 hours. Engineer week 45 surplus=20 and designer
   week 46 surplus=20 remain separate and do not erase that gap. CLI tests also
   check zero-capacity utilization, decimal arithmetic, missing/negative/NaN/
   infinite/bool/string hours, duplicate pools, excessive deductions, unchanged
   inputs and absence of output-file writes. They do not verify calendar exports
   or prove a feasible within-week schedule.
4. **Outcome roadmap:** roadmap-input.json maps F1/F2 discovery outputs to O1 and
   F3 billing output to O2 in roadmap-output.json. All source IDs survive;
   2026-12-15 hard commitment survives; missing baselines/targets remain null;
   each outcome has a population and guardrail. Semantic business linkage remains
   a hypothesis, not an observed lift or stakeholder-approved promise.

## Coverage and limits

All 20 task fixtures were reviewed against the entrypoints/references for normal,
missing-input, near-miss and failure behavior. Trigger suites contain 80 prompts
with explicit neighboring-owner negatives. Test results do not establish model
routing accuracy or autonomous adherence to all privacy/authorization rules.

Experimental release blockers to stable: independent source-to-result forward
runs, measured no-Skill comparison, domain-expert acceptance, representative
source systems and observed omission/error rates. No real employee, applicant
or private customer data was used and no external messages or record writes ran.
