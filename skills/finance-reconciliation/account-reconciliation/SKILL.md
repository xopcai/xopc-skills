---
name: account-reconciliation
description: Prepare a traceable bank-to-ledger or GL-to-subledger reconciliation with aligned scope, supported reconciling items, exact balance checks and unresolved differences.
license: Apache-2.0
metadata:
  author: XOPC Skills Team
  version: "0.21.0"
---

# Account Reconciliation

XOPC adaptation of Anthropic Knowledge Work Plugins; modified 2026-11-05.

Reconcile a specified account and period with a traceable, reviewable workpaper.

1. Align entity, account, currency, cutoff date, sign convention, accounting basis
   and source versions. Preserve original extracts. Do not mix currencies,
   entities or dates and treat the mismatch as a single unexplained balance.
2. Reconcile bank versus ledger, GL versus subledger, or intercompany counterparts
   at the intended account/transaction grain. Separate timing, supported correction
   proposals and unidentified differences. Use [reconciliation controls and the
   arithmetic contract](references/workflow.md).
3. For each reconciling item retain source locator, amount/sign, originating date,
   rationale, owner and status. Match duplicates by evidence; equal amounts are
   not necessarily the same transaction. Do not invent a balancing adjustment.
4. For normalized bank-to-book arithmetic, run
   `python3 scripts/check_reconciliation.py reconciliation.json` from this skill
   or use the absolute script path. It checks a single explicitly scoped account;
   it does not read banking systems, authenticate evidence or sign off a balance.
5. Report adjusted balances, remaining difference and unresolved items separately.
   Recalculate key amounts and retain the trail to the source. Aging/escalation
   follows supplied organization policy, never an imported universal threshold.

Use [the workpaper template](assets/deliverable.md). Zero difference means only
arithmetic agreement; missing evidence, stale timing items, incomplete population
or unreviewed corrections still require resolution. A qualified finance reviewer
owns sign-off. Do not post journals, write off differences, initiate payments or
change ledger data. invoice-receipt-reconciliation owns document matching and
month-end-close-review owns cross-process close readiness.
