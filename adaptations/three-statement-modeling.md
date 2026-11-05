# Adaptation Record: Three-Statement Modeling

## Identity and license

Repository https://github.com/anthropics/financial-services; path `plugins/vertical-plugins/financial-analysis/skills/3-statement-model` at `60565064557ca77b12f62aa7877f365d111c129d`; accessed 2026-11-05. Apache-2.0 root license retained byte-for-byte. No applicable upstream NOTICE found; author attribution and XOPC modification notice included. No missing copyright year invented.

## Decision and changes

Adapt for `build-linked-three-statement-model`. Compared with spreadsheet-workbench, financial-statement-analysis, business-budget-variance, journal-entry-drafting; this skill owns model construction/integration rather than generic workbook handling or historical analysis. Entrypoint and references are rewritten maintained derivatives. Upstream scripts, requirements.txt, spreadsheet-tool internals, commercial connectors and automatic checkpoint questions are omitted. Existing user scope supplies authorization for routine reversible modeling.

Keep input/formula separation, source/assumption records and full sensitivity recalculation. Correct the upstream net-debt-as-financing-weight approach: use supported market-value debt/equity weights and treat cash separately in the value bridge. Do not mechanically add SBC to retained earnings, deduct NOL utilization from accounting pretax income, apply US-specific loss limits or recognize every tax-loss asset automatically. Explicit policy and review are required. Timing conventions and terminal placement must be coherent; no universal valuation percentages are imported.

## Runtime and maintenance

New helpers are XOPC-authored Python standard-library code. They read explicit local JSON, emit JSON and neither fetch market data nor write workbooks. Numeric checks do not imply a recalculated workbook, professional approval or verified source. No hooks, installers, credentials, telemetry or mandatory paid runtime. Review upstream/license diffs before updates; keep independent expert/model-baseline evaluation as stable blockers.
