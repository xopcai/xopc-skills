# Cross-statement numerical checker

XOPC adaptation of Anthropic financial-services; modified 2026-11-05.

Run `python3 scripts/check_three_statements.py model.json` from this skill folder
or with the absolute script path. It reads explicit local JSON and emits residuals
without changing sources or approving the model. It does not parse formulas,
recalculate a workbook, test external links or verify forecast evidence.

Use [the complete normalized example](../assets/example-model.json) as the exact
input schema. Required context: schemaVersion=1, entity, currency (uppercase
three-letter label), unit, opening_year (integer), evidence, tolerance (decimal
string), opening balances and 1-30 consecutive annual periods starting the next
year. Every documented amount must be an ordinary signed decimal string (up to
12 fractional places and absolute 1e18). No missing amount defaults to zero;
unknown/extra fields, duplicate JSON fields or repeated years are rejected.
Tolerance must be nonnegative and no more than 1 monetary unit; choose it from
the stated scale/rounding policy and report it. Labels do not verify currencies.

Opening/closing balance fields: cash, ar, inventory, ppe, other_assets, ap,
other_liabilities, debt, contributed_capital, retained_earnings. The helper's
limited normalized balance sheet has no separate OCI/other-equity field; models
requiring one must explicitly remap scope or use extended independent checks.

Income fields: revenue, cost_of_sales, operating_expenses (excluding D&A), da,
interest, tax (signed expense/benefit), net_income.
Cash-flow fields: net_income, da, delta_ar, delta_inventory, delta_ap,
other_operating (signed), capex (positive outflow), other_investing (signed),
borrowings, repayments, equity_issued, dividends (positive magnitudes),
other_financing (signed), cfo, cfi, cff, ending_cash.
Roll-forward fields: ppe_depreciation (positive magnitude), ppe_other,
debt_other, capital_other, retained_earnings_other (signed).

Residuals check opening/closing BS, income subtotal, NI and D&A links, CFO/CFI/CFF,
cash roll-forward and tie-out, AR/inventory/AP changes, PP&E, debt, contributed
capital and retained earnings. Supplied CF subtotals are checked against their
components; closing stocks roll from the preceding supplied BS. Other operating,
noncash or net-asset adjustments need independent source reconciliation. Zero
residuals do not prove complete policy/schedules. Negative cash is flagged rather
than automatically financed. Structurally valid errors return residuals with a
false checks flag; malformed input returns nonzero and no partial stdout.

Process exit 0 means structurally accepted input, even when numerical checks fail. Callers must inspect all_checks_within_tolerance and the per-check residuals; never use the process exit code as model acceptance.
