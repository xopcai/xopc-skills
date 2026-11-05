# Sensitivity and workbook acceptance

XOPC adaptation of Anthropic financial-services; modified 2026-11-05.

Make assumption axes explicit and include a labeled base-case combination; grid
size and centering follow the user's question, not a mandatory 5x5 style. WACC/g
cells must recompute PV of every explicit FCFF, terminal value/discounting and the
bridge. Repricing terminal value alone when WACC changes is incorrect. Never
scale the base value linearly to simulate a full DCF.

For revenue-growth/margin or beta/risk-free scenarios, recompute all dependent
operating cash flows or cost-of-capital inputs before valuing. A WACC/g-only grid
does not test revenue or margin assumptions. Mark WACC<=g invalid and explain
undefined combinations. The reference helper returns null values for these
cells; do not display them as zero or interpolate a plausible number.

Workbook inputs/history may be hardcoded with source/assumption status. Forecast,
valuation and sensitivity outputs should be formulas referencing those inputs.
Preserve existing template formulas and styles; document intentional changes.
Do not copy upstream row numbers into an unrelated workbook. Each grid cell must
have the correct row/column references, and its base cell must agree with the
summary. Use explicit formulas or a supported, actually recalculating data-table
mechanism; do not claim every spreadsheet engine supports the same feature.

Acceptance: inspect representative formula dependencies; perturb revenue, capex,
NWC, discount rate and bridge amounts; verify expected sign and affected outputs;
recalculate and inspect formula/error/cached values; check base-grid equality;
compare independent numerical results under matching conventions/units. A setting
asking Excel to recalc on open is not observed recalculation. Record the engine,
version, scenarios and untested features. Numerical JSON success does not prove
a formula-linked or visually usable workbook. Deliver source/assumption details,
scenario limits and reviewer-needed status alongside modeled values.
