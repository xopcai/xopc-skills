---
name: journal-entry-drafting
description: Draft supported journal entries under supplied accounting policies with account mappings, debit-credit checks, period, calculation support and review requirements.
license: Apache-2.0
metadata:
  author: XOPC Skills Team
  version: "0.21.0"
---

# Journal Entry Drafting

XOPC adaptation of Anthropic Knowledge Work Plugins; modified 2026-11-05.

Prepare an explicitly unposted journal-entry draft with supporting evidence.

1. Establish legal entity, accounting period/date, currency, supplied accounting
   policy, chart of accounts and transaction evidence. If recognition, tax or
   account treatment is undecided, surface the question for the finance owner;
   do not turn a generic example into local policy.
2. Derive amounts from service/delivery dates, schedules, receipts and the
   approved calculation convention. Link calculation and each draft line to
   evidence. Check for duplicate source transactions and existing postings.
3. Use [entry controls and the local checker](references/workflow.md) and
   [the draft template](assets/deliverable.md). Record memo, accounts, debit/credit,
   dimensions, period, support, reversal decision and review status. Reversal is
   policy- and transaction-dependent; do not automatically reverse every accrual.
4. Run `python3 scripts/check_journal.py journal.json` on normalized draft lines.
   The helper checks exact totals and structure against supplied account codes;
   it does not verify that an account is appropriate or that evidence is genuine.
5. Recheck cutoff, account mappings, currency/basis, calculations and open-period
   status from available evidence. Unknown period status remains a review blocker.
   A balanced journal can still be wrong or duplicate a valid entry.

Return the unposted draft, calculations, source map, checker output and unresolved
accounting/review decisions. Never invent approval, universal approval limits,
tax treatment or permission to reopen a closed period. Posting, ERP imports,
reversals and ledger changes require specific authorization and finance review.
Account reconciliation has a separate workpaper; this skill owns only the
supported entry proposal, not a final accounting conclusion.
