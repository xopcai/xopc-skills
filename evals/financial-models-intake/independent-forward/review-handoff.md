# Independent local forward-test handoff

Reviewed the two supplied skill documents and their linked construction, policy, checks, valuation-method, sensitivity/workbook and helper-contract references. Only local supplied JSON and skill helpers were used; no external service, repository modification, workbook or spreadsheet recalculation engine was involved. Full-precision results are in `three-statement-check.json` and `dcf-results.json`. Both helper processes exited 0. Exit success means structurally accepted input, not financial/model approval.

## Operating integration

Scope: Synthetic ExampleCo, USD millions, opening 2025 and annual 2026–2027. Evidence is explicitly synthetic. Tolerance supplied is 0.000001 million USD (USD 1); rounding policy was not independently supplied. Accounting basis, consolidation perimeter, actual/forecast boundary, scenarios, source versions/locators and accounting/funding owners are missing. No template, cells or formulas were supplied to inventory or map. No additional historical years or assumptions were invented.

The opening balance and both closing balance sheets balance numerically. All disclosed residuals are zero except:

| Period | Check | Residual (USD million) | Explanation |
|---|---|---:|---|
| 2026 | Cash tie | +1 | Balance-sheet cash 141 exceeds cash-flow ending cash 140. Cash flow itself rolls correctly: 100 + 100 - 40 - 20 = 140. |
| 2027 | Cash roll-forward | -1 | Preceding supplied balance-sheet cash is 141. With CFO 122, CFI -50 and CFF -50, required closing cash is 163; supplied cash-flow close is 162. Current-year balance-sheet cash agrees with that supplied 162. |

Both periods fail tolerance; `all_checks_within_tolerance` is false. Negative supplied cash is not flagged. This does not establish liquidity feasibility or facility availability. The 2027 error is consistent with a 2026 mismatch carried into the opening cash assumption. It does not identify which source number is authoritative.

Other assets fall from 20 to 19 in 2026 and rise to 20 in 2027; the first movement offsets the cash discrepancy in the closing balance sheet. The helper has no independent other-assets roll-forward and the data provides no source reconciliation. Balance-sheet equality therefore cannot clear that movement. Do not simply change cash or other assets to force agreement; reconcile the source schedule and then rerun.

IS/CF net income, D&A, CFO/CFI/CFF components, AR/inventory/AP changes, PP&E, debt, contributed capital and retained earnings satisfy the disclosed arithmetic. These are checks of pasted normalized numbers. They establish neither formula links nor the recognition/presentation of taxes, PP&E, noncash adjustments or equity. There is no evidence to test scenario propagation, formula dependencies, circularity, external links, workbook errors or cached values. Workbook acceptance and accounting/finance approval remain outstanding.

## DCF result

Separate supplied synthetic annual case: valuation at year-end 2026, full annual end-year cash flows in 2027 and 2028, USD millions and shares in millions. No stub or mid-year timing. It is not represented as a linked projection from the operating-model JSON: the input forecasts, cash and debt differ. Each forecast FCFF is 120 - 30 + 20 - 10 - 0 = 100. WACC 10%, terminal growth 0%, and the complete bridge are supplied assumptions rather than observed market facts. Final FCFF times (1+g) is the terminal convention.

| Base calculation | Value |
|---|---:|
| 2027 FCFF PV | 90.909091 |
| 2028 FCFF PV | 82.644628 |
| Explicit PV | 173.553719 |
| Terminal FCFF | 100 |
| Terminal value at end-2028 | 1,000 |
| Terminal PV | 826.446281 |
| Terminal contribution to EV | 82.644628% |
| Enterprise value | 1,000 |
| Cash | +350 |
| Non-operating assets | +25 |
| Debt | -200 |
| Preferred claims | -10 |
| Non-controlling interest | -20 |
| Equity value | 1,145 |
| Diluted shares | 10 |
| Modeled USD per share | 114.50 |

Presentation rounds values to six decimal places, per-share sensitivity to two decimal places; unrounded decimal strings remain in the JSON. Supplied bridge cash is treated as excess/non-operating under this scenario; no independent operating-cash requirement or classification evidence exists.

Per-share sensitivity (all valid cells fully recomputed):

| WACC / growth | -1% | 0% | 2% | 10% |
|---|---:|---:|---:|---:|
| 8% | 126.64 | 139.50 | 178.08 | Invalid |
| 10% | 106.24 | **114.50 (base)** | 137.23 | Invalid |
| 12% | 92.11 | 97.83 | 112.71 | 469.86 |

The 8%/10% and 10%/10% cells retain null results with `invalid_rate_pair`; they are not zero valuations. The 12%/10% cell is mathematically valid but economically unsupported, and illustrates extreme rate-spread sensitivity. Valid per-share outcomes span 92.11–469.86 within these axes only. They are not a confidence interval. The WACC/g grid does not test revenue, margins, reinvestment or bridge changes.

An independent local Decimal calculation (`independent-check.py`, results in `independent-check.json`) recomputed all 10 valid grid cells and checked both invalid cells, matched the base cell, and matched the flat 100/10%=1,000 perpetuity sanity check. Absolute comparison tolerance was 1e-40. This verifies arithmetic under the supplied convention, not a spreadsheet implementation.

Terminal sustainability is unverified: D&A of 20 exceeds capex of 10, with no PP&E/reinvestment schedule or return-on-capital rationale establishing this as a sustainable perpetual base. WACC derivation/market weights, tax basis, bridge perimeter and diluted-share support likewise remain unverified. No real market evidence is required to calculate this synthetic case, but it would be needed to extend the result to a real company. No workbook was generated or recalculated, and there is no formula-driven workbook acceptance, finance approval, valuation certification or investment recommendation.

## Skill assessment

No observed numerical helper defect or materially misleading instruction in this forward test. The skills explicitly separate normalized arithmetic from workbook recalculation and finance approval, disclose missing coverage for other adjustments and require visible invalid rate pairs. The operating helper correctly exposes the cash inconsistency despite balanced balance sheets; the DCF helper matches an independent computation.

Operational caveat: the operating helper returns process exit 0 for valid JSON with failed financial checks, as documented. Any automation must inspect `all_checks_within_tolerance` rather than treating exit 0 as model acceptance. The guidance's requested editable formula-driven deliverable cannot be fully met with this task's deliberately limited evidence/tools; the auditable JSON and this qualified handoff are the available outputs, not an accepted workbook. No skill changes were made.
