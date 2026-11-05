---
name: dcf-valuation-sensitivity
description: Build an assumption-driven FCFF enterprise DCF with a consistent discount convention, terminal value, equity bridge and fully recalculated sensitivity tables; separate modeled value from investment decisions.
license: Apache-2.0
metadata:
  author: XOPC Skills Team
  version: "0.22.0"
---

# DCF Valuation and Sensitivity

XOPC adaptation of Anthropic financial-services; modified 2026-11-05.

Build a sourced FCFF enterprise DCF and an auditable range of modeled outcomes.

1. Establish valuation date, entity/consolidation, currency/scale, actual/forecast
   boundary, capital-structure definition and requested workbook/template. Separate
   source facts, market inputs as of a date, analyst assumptions and unknowns.
   Use authorized supplied data first; independently verify current external data
   when needed. Do not require a paid terminal or access-restricted research.
2. Build driver-linked operating forecasts and unlevered cash flows using
   [cash flow and valuation method](references/valuation-method.md). Keep accounting
   tax, unlevered operating cash tax and financing treatment distinct. Missing
   forecasts or rates must become scenario assumptions/questions, not invented facts.
3. Set a consistent discount/stub/terminal convention. Use supported market-value
   financing weights when deriving WACC; do not use net cash as a negative debt
   weight. Document terminal normalization/reinvestment and EV-to-equity bridge.
4. Populate all requested sensitivity cells by fully recomputing the affected
   forecast, discounting, terminal value and bridge. Follow
   [sensitivity and workbook acceptance](references/sensitivity-workbook.md).
   Invalid rate combinations are visibly invalid, not huge invented valuations.
5. Cross-check supported annual end-year cases with
   `python3 scripts/value_dcf.py dcf.json`; read [the helper contract](references/helper-contract.md).
   This local numerical reference does not generate/recalculate an XLSX or validate
   market data. Use a separately supported calculation for other timing/terminal methods.
6. Recalculate the workbook in an available compatible engine, inspect formulas,
   verify the base-case grid cell and perturb scenario drivers. If tools cannot
   recalculate, disclose unverified formula outputs rather than claiming acceptance.

Return an editable formula-driven valuation model, source/assumption record,
explicit PV and terminal contribution, debt/cash/other claims bridge, fully populated
sensitivity outputs, scenario interpretation and limitations. Use
[the valuation handoff](assets/valuation-handoff.md). Negative modeled equity value
is retained; it is not a trade instruction or definitive market price. No investment
recommendation, transaction, guarantee or professional valuation certification is
implied. three-statement-modeling owns integrated operating/financing statements;
this skill owns the dated enterprise valuation and sensitivity artifact.
