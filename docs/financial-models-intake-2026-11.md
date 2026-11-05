# Financial model intake — 2026-11-05

## Demand and fixed source

The owner explicitly requested three-statement modeling and DCF valuation with
sensitivity analysis, adaptation, verification, push and publication. This is
direct scenario selection, not a measured effectiveness baseline. Both remain
Experimental. The previous 170 skill packages retain their versions/content.

Primary repository: https://github.com/anthropics/financial-services at
`60565064557ca77b12f62aa7877f365d111c129d`. GitHub observed 41,041 stars at
review time; this is a discovery signal only. The original vertical source paths
were selected, rather than duplicated agent-plugin copies or partner-built content:

| XOPC skill | Original path below plugins/vertical-plugins/financial-analysis/skills/ | Artifact boundary |
|---|---|---|
| three-statement-modeling | 3-statement-model | Formula-linked integrated IS/BS/CF model, rather than historical ratio analysis or generic spreadsheet editing |
| dcf-valuation-sensitivity | dcf-model | Dated enterprise DCF, equity bridge and full sensitivity recomputation, rather than three-statement construction or a trade decision |

Discovery continues the owner's selected financial candidates and direct review
of this official source. The existing fixed VoltAgent index and its 17 selections
were not upgraded; these paths are supplemental primary-source intake and are not
falsely claimed to be listed at that index commit.

## License and runtime review

The root Apache-2.0 license applies to the selected vertical paths and is copied
byte-for-byte into both packages. No applicable upstream NOTICE was found; author
attribution and XOPC modifications are identified without inventing a missing
year. SOURCE.json and per-skill adaptation records pin the license/path/commit.
Every rewritten Markdown identifies XOPC modification.

The upstream DCF entrypoint is 1,263 lines, with Python openpyxl/requests
requirements and workbook-validator internals. The adaptation does not copy that
installer, client-specific tool wiring, exact row numbers or paid-data assumptions.
Both local helpers are original XOPC Python standard-library code; they read an
explicit local JSON file, output JSON and do not fetch data, edit workbooks,
post journals, execute trades or confer professional approval. Workbook creation
and recalculation require available authorized spreadsheet tools and are not
silently supplied by these numerical helpers.

## Method corrections and preserved value

Preserved: source/actual/assumption separation, formula-driven forecasts,
independent cross-statement checks, scenario probes and full DCF-grid recomputation.

Corrections:

- Use supported market-value financing debt/equity for WACC weights, not net debt
  after cash. Net cash does not imply a negative financing weight. Cash/other
  assets/claims are handled consistently in the EV-to-equity bridge.
- Keep retained earnings distinct from contributed capital; do not directly add
  SBC back to retained earnings when the expense already affects accounting NI.
- Accounting profit, taxable income, current cash taxes and deferred tax are
  different constructs. Do not mechanically reduce accounting pretax profit by
  NOL utilization, impose a universal US utilization cap/zero opening loss, or
  recognize every tax-loss asset. Require applicable policy and expert review.
- Total D&A can include intangibles; the PP&E roll-forward uses explicit PP&E
  depreciation, not an unexamined total-D&A amount.
- Discount periods and terminal dates must agree. The DCF helper supports full
  annual end-year timing/perpetuity growth only; stub/mid-year and exit-multiple
  cases require a separately supported calculation rather than a silent fallback.
- Do not import default market rates, ERP ranges, fixed terminal percentages,
  automatic financing plugs, scenario dimensions or repeated approval questions.

Primary method references checked during review:
[NYU valuation inputs](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/dcfinput.html),
[NYU cost-of-capital notes](https://people.stern.nyu.edu/adamodar/pdfiles/ovhds/capstr.pdf),
and [IFRS IAS 12 overview](https://www.ifrs.org/issued-standards/list-of-standards/ias-12-income-taxes/).
These support methodological review; the packages are not an accounting-policy
ruling or a substitute for current basis/jurisdiction-specific expert review.

## Validation and limits

Each skill has 10 positive and 10 adjacent negative triggers plus five task
fixtures: 40 triggers and 10 tasks. Seventeen executable tests run in the normal
script/CI gate. They cover a two-period integrated golden model, independent
cross-links when BS still balances, SBC capital versus retained earnings,
negative cash without funding plugs, input/period/tolerance failures, a known
perpetuity DCF value, every grid cell using independent Fraction arithmetic,
positive-FCFF rate monotonicity, invalid rate pairs, the complete bridge,
zero-EV/negative-equity cases, driver recomputation and unit-scaling invariance.
Every CLI test also verifies unchanged inputs and absence of output-file writes.

Examples are synthetic, not actual company/market data. Numerical checks are
separate from workbook formula recalculation, source completeness, economic
forecast support and finance-expert sign-off. No workbook is claimed generated
or recalculated by the helpers. Independent real-workbook no-Skill comparisons,
cross-engine formula tests and expert acceptance remain stable blockers. An
independent local skill forward test is recorded separately in the evaluation
review; it likewise is not a real-market or workbook acceptance benchmark.

Publication gates include repository/skill structure, fixed shortlist, all script
tests, deterministic Store manifest v5 branding/packages, source/license and all
172 package hashes, extracted-helper execution, previous-package regression
comparison, pushed-main quality CI and a successful production Store import.
