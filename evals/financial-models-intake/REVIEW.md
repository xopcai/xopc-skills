# Financial model numerical review — 2026-11-05

## Inputs and actual local checks

Distributed assets/example-model.json is a synthetic two-period integrated model.
Opening balances total 400 on each side. Year 2026 has NI=90, CFO=100, CFI=-40,
CFF=-20 and closing cash=140; BS totals=475. Year 2027 has NI=110, CFO=122,
CFI=-50, CFF=-50 and closing cash=162; BS totals=538. The local checker executed
with zero residuals for all disclosed checks in both periods.

Tests perturb cash and other assets so BS remains balanced but cash tie-out fails;
change NI/AR signs; separate SBC noncash addback and contributed-capital movement
from retained earnings; and produce an unfinanced negative cash position. The
checker retains signed residuals and flags the gap rather than adding financing.
No test establishes completeness of omitted schedules or accounting recognition.

Distributed assets/example-dcf.json has two annual end-year FCFFs of 100, WACC10%,
g=0, cash50, debt200 and diluted shares10 in matching scale. The executed helper
produces EV about1000, equity about850 and price about85. All nine original grid
cells are checked with an independent rational Fraction calculation, not by
calling the helper's own valuation routine. Base cell equals summary; positive
cash-flow cases fall with WACC and rise with g. Invalid WACC<=g cells remain null,
not zero or guessed values. Separate tests exercise non-operating/preferred/
minority claims, zero EV, negative equity, changed capex and all-unit scaling.

Malformed fields, duplicate JSON keys, numeric types, excessive precision,
missing periods and unsupported timing/rate/share inputs are rejected. Tests
run the CLIs in isolated temporary directories, preserve input bytes and verify
no output files. All helpers explicitly disclaim workbook recalculation and
professional/investment approval.

## Meaning and limitations

These 17 tests verify limited normalized arithmetic and stated method boundaries,
not agent routing accuracy, actual company forecasts, a generated formula
workbook or financial-professional acceptance. Forty authored trigger prompts
and ten task fixtures cover adjacent requests and missing-evidence failures.
Independent forward-test artifacts/results are recorded separately. Real-source
no-Skill comparison, cross-engine workbook checks and expert acceptance remain
stable-promotion blockers. No private company data, paid terminal, ERP write,
ledger posting or investment transaction is used.

## Independent local skill forward test

A separate reviewer agent received only the two skill paths, local synthetic
inputs and realistic review/valuation requests, without target answers. It ran
the helpers and independently checked all valid valuation cells. Archived inputs,
full outputs and its qualified handoff are under independent-forward/. The
independent calculation script's archive paths were normalized for portability;
its method is unchanged.

Observed operating result: both BS totals still balance but 2026 cash tie is +1
million and 2027 cash roll-forward is -1 million; all_checks_within_tolerance=false.
The reviewer retained the source uncertainty instead of plugging balances. It
identified missing other-asset support and no workbook acceptance.

Observed DCF result for the separate bridge case: EV1000, equity1145 and price114.50;
10 valid cells agree with its separate calculation, two invalid cells remain null.
The reviewer flagged terminal reinvestment/market support as unverified and did
not convert numeric results into investment or workbook approval. No material
skill/helper defect observed. The exit-0/failed-numerical-check distinction was
made explicit in the reference after this feedback.

This is one independent synthetic forward run, not a statistical effectiveness
benchmark, no-Skill comparison or finance-expert review.
