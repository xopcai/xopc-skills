# Model construction and links

XOPC adaptation of Anthropic financial-services; modified 2026-11-05.

Map the actual template before modifying it. Preserve formulas by editing input
cells only unless a formula change is in scope; retain a change map for intended
formula replacements. Use financial values in consistent units and periods.
A balance sheet is a point-in-time stock; income/cash flow cover a period. Annual
flows sum monthly flows; annual closing stocks equal the last monthly closing
stock, not the sum of monthly balances.

Model order: sourced opening/historical balances -> assumptions -> operating and
financing schedules -> income -> indirect cash flow -> closing balance sheet ->
check sheet. Dependence can vary; use explicit schedules to avoid hidden loops.
Use references/named ranges, not hardcoded projected outputs, so scenarios propagate.
Retain the user's relevant formatting; arbitrary sheet row numbers in an example
are not a universal template.

Core relations under a clearly stated sign convention:

- Assets = liabilities + contributed capital + retained earnings + other equity.
- Net income on cash flow links to accounting net income, not taxable income.
- CFO adds noncash items and removes increases in operating assets; increases in
  operating liabilities add cash. Other changes must be explicitly reconciled.
- Cash close = cash open + CFO + CFI + CFF; BS cash equals the same close.
- Net PP&E close = open + capex - PP&E depreciation + disposals/FX/other movements.
  Total D&A can include intangible amortization; do not subtract it all from PP&E.
- Debt close = open + borrowing - repayments + noncash/FX/other movements.
- Retained earnings close = open + net income - dividends + supported adjustments.
  Contributed-capital movements are modeled separately.

Show actual/forecast and source/assumption status for every material driver. Do
not fabricate a multi-year history if only one balance sheet is supplied. Build a
conditional model and disclose the missing opening/flow support instead.
