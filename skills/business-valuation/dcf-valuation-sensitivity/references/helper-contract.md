# Local DCF numerical reference

XOPC adaptation of Anthropic financial-services; modified 2026-11-05.

`python3 scripts/value_dcf.py input.json` reads one explicit local JSON file and
prints a numerical reference and complete WACC/g grid. It does not fetch data,
write a workbook, execute trades or approve a valuation. Exact input structure:
[example-dcf.json](../assets/example-dcf.json). Unknown/duplicate object fields,
missing values and malformed inputs fail without partial stdout/source changes.

schemaVersion=1; entity, currency (uppercase three-letter label), unit, evidence;
valuation_year integer; discount_convention exactly end_year; 1-30 forecast years
starting valuation_year+1 without gaps. This means a time-zero year-end valuation
and full annual periods, not an arbitrary date/stub. Forecast fields: year, ebit,
operating_cash_tax, da, capex, delta_nwc. FCFF is recomputed, not pasted.
DA/capex are nonnegative magnitudes; EBIT, operating cash tax and NWC change are
signed, with any tax benefit needing separate support. Terminal assumes final
FCFF*(1+g). Sustainable normalization is a user/model responsibility.

All monetary/rate/share values are plain decimal strings with at most 12 fractional
places and absolute value <=1e18. WACC must lie strictly between 0 and 1; terminal
growth strictly between -1 and 1 and below base WACC. Rates are decimal fractions,
not percentages. Bridge requires nonnegative cash, non_operating_assets, debt,
preferred, non_controlling_interest and positive diluted_shares; no defaults.
Bridge amounts/FCFF have the same unit and shares the matching scale. Currency
labels and evidence strings do not authenticate source or currency conventions.

sensitivity requires unique wacc and terminal_growth lists (1-31 values each),
including the base rates. Each valid combination recomputes the entire DCF. A
WACC<=g cell has status invalid_rate_pair and null EV/equity/price. Base invalidity
fails input. Output includes forecast FCFF/PV, terminal contribution and full
bridge; nonpositive terminal FCFF and negative equity are flagged for review,
not silently rejected/clamped. A zero EV has null terminal contribution ratio.
Decimals are computed at 50-digit precision and emitted as strings; round only
for presentation under an explicit policy. Arithmetic is not market/source,
workbook or financial-professional acceptance.
