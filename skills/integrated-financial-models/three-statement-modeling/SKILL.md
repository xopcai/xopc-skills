---
name: three-statement-modeling
description: Complete or build a formula-linked income statement, balance sheet and cash flow model from sourced historicals and explicit forecasts, preserving templates and checking cross-statement roll-forwards.
license: Apache-2.0
metadata:
  author: XOPC Skills Team
  version: "0.22.0"
---

# Three-Statement Modeling

XOPC adaptation of Anthropic financial-services; modified 2026-11-05.

Build or complete a sourced, formula-linked three-statement model. Preserve the
user's template, scope and accounting policies while making its dependencies visible.

1. Confirm entity/consolidation, currency, scale, fiscal periods, actual/forecast
   boundary, accounting basis, scenarios and intended use. Inventory template
   sheets, named ranges, formulas, hidden schedules, external links and macros.
   Record source version, filing period/restatement and locator for historicals;
   distinguish missing from zero. Do not assume a particular data vendor or SEC
   filing applies to every company.
2. Map source accounts and template cells; use
   [construction and linkages](references/construction.md). Keep historical inputs
   and forecast assumptions separate from derived formulas. Work on a copy unless
   replacement is requested. A formatting color is a clue, not proof of cell role.
3. Build revenue/cost, working capital, PP&E/D&A, debt/interest and equity schedules
   with the supplied conventions. Link schedules into IS, BS and cash flow rather
   than pasting repeated values. Resolve missing policy decisions explicitly.
4. Follow [policy and funding boundaries](references/policy-and-funding.md): no
   automatic cash/debt/equity plug, no silent iterative calculation, no generic
   tax-loss assumptions or SBC-to-retained-earnings shortcut. Preserve real funding
   constraints and disclose unsupported projections as assumptions.
5. Recalculate in a compatible workbook engine, inspect representative formulas
   and dependencies, perturb assumptions and test all requested scenarios. Read
   [numerical checks](references/checks.md) and run the optional local checker on
   a supported normalized extract. It does not read or recalculate an XLSX file.
   If workbook recalculation is unavailable, label formula results unverified;
   writing formulas or setting a recalc flag is not successful recalculation.

Return the editable formula-linked model, source/assumption map, integration and
scenario checks, funding/policy gaps and verification coverage. Use
[the model handoff](assets/model-handoff.md). Preserve unrelated styles, links and
macros or disclose any unsupported features. No statutory statement certification,
ledger posting, lender communication or investment decision is implied. Financial-
statement-analysis owns historical interpretation; spreadsheet-workbench owns
ordinary workbook mechanics. This skill owns integrated model construction.
