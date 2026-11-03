# Calculation and inference checks

Adapted and corrected by XOPC from Anthropic validate-data, 2026-11-03.

## Grain, joins and weighting

Write down what a row and the reported entity represent. In a one-to-many join,
more rows may be expected; the error is using a row-expanded measure as if it
were still at the parent grain. COUNT(DISTINCT parent_id) can repair an entity
count, but not SUM(parent.amount). Preaggregate the child or compute at the
intended grain; never use SUM(DISTINCT amount) as a universal fix because
unrelated parents may share the same amount.

A joined invoice example: order A=100 has 2 items, order B=50 has 1 item. The
joined sum of order amounts is 250; order-grain revenue is 150. Investigate whether
returns, currency, canceled orders and tax belong in this metric before using it.

For group means, aggregate totals/counts or weight means by their matching counts.
100 users averaging 50 and 10 users averaging 200 produce 7000/110, about 63.6364,
not 125. A simple average is valid only when equal-weight groups are the intended
estimand. Distinct-user totals may also overlap between groups.

## Periods, denominators and ranges

Align the business timezone before calendar grouping, including daylight-saving
boundaries when relevant. Comparing two UTC timestamps is different from defining
a local business day. Compare like windows and exposure; identify incomplete
periods explicitly instead of manufacturing a run-rate forecast.

Record numerator, denominator, eligibility, deduplication, missingness and window
for each rate. Zero denominator is undefined, not 0%. A percentage need not lie
between 0 and 100: growth, net returns and signed ratios differ from bounded
conversion probabilities. Negative net revenue can be legitimate with refunds.
Only mutually exclusive, exhaustive segment shares must sum to 100%.

## Claim strength and readiness

Inspect excluded/churned entities, outcome-defined segments, selection effects,
confounding, sample size and uncertainty. A correlation is not proof of a causal
intervention. Do not automatically remove outliers that contradict the narrative.
Reconcile differences between sources rather than silently choosing a convenient
number; definitions may differ legitimately.

For each material claim record source pointer, reproduction or query, actual
result, status (verified / contradicted / unverified), impact and correction.
A chart review without the underlying data cannot verify hidden aggregation.
Ready means ready for the stated decision and evidence coverage, never complete
assurance for an unknown use. Missing decisive evidence supports an insufficient-
evidence result even when the slide looks plausible.
