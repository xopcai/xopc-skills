# Cash flow, discounting and value bridge

XOPC adaptation of Anthropic financial-services; modified 2026-11-05.

FCFF = EBIT - unlevered operating cash taxes + D&A - capital expenditure -
change in operating net working capital. State signs. Reconcile tax assumptions
and noncash items explicitly; FCFF is not FCFE, net income or cash after debt
service. Do not deduct interest in FCFF and then discount at WACC. Cash/debt are
normally outside operating NWC under this convention. Adapt to actual business
scope rather than assuming all firms fit an industrial-company template.

If deriving WACC under the standard debt/equity setup, use supported market values:
WACC = ke * E/(D+E) + kd * (1 - usable tax shield) * D/(D+E).
Additional financing classes need a consistent extension. D is financing debt,
not net debt after cash; net cash does not create a negative financing weight.
Book interest/debt can be historical evidence but is not automatically today's
marginal cost of debt. Risk-free currency/maturity, beta/ERP, debt cost, weights
and tax-shield availability need date/source and rationale, not universal rates.
See [NYU valuation inputs](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/dcfinput.html)
and [cost-of-capital notes](https://people.stern.nyu.edu/adamodar/pdfiles/ovhds/capstr.pdf).

Under full annual end-year timing, forecast periods t=1..N:
PV explicit = sum(FCFF_t / (1+WACC)^t).
TV_N = normalized FCFF_(N+1) / (WACC-g), with WACC > g.
If FCFF_N*(1+g) is used, state why the last forecast is a sustainable base. Margin,
reinvestment, taxes and returns on capital must be economically coherent. A
mathematically permitted perpetuity is not evidence for that terminal assumption.
PV terminal = TV_N / (1+WACC)^N. An exit-multiple method needs a supplied metric,
multiple source and consistent terminal date, never an automatic multiple.

Mid-year/stub-period conventions require separate timing treatment, including
terminal placement. Do not blindly discount a year-end terminal value at the last
mid-year cash-flow exponent. The included calculator deliberately supports only
full annual end-year timing and perpetuity growth; it rejects unsupported modes.

EV = PV explicit + PV terminal. Equity = EV + excess/non-operating cash + other
non-operating assets - debt - preferred claims - non-controlling interest, under
the stated valuation perimeter. Avoid double-counting cash, leases, convertibles,
pensions or other claims. Shares and value units must align (millions/millions
for price per share); use a supported diluted count and treatment of conversion.
Negative equity/FCFF is not silently clamped. Explain terminal reliance and
assumption fragility without treating an arbitrary terminal-value percentage as
a pass/fail rule. Modeled prices are conditional results, not buy/sell advice.
