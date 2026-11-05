# Account Reconciliation: controls and methods

XOPC adaptation of Anthropic Knowledge Work Plugins; modified 2026-11-05.

Scope one entity/account/currency/cutoff at a time. For bank reconciliation,
express adjustments as signed amounts relative to each source balance:

adjusted bank = bank balance + sum(bank-side adjustments)
adjusted book = book balance + sum(book-side adjustments)
difference = adjusted bank - adjusted book

Deposits in transit normally add to bank, outstanding payments subtract from
bank; bank fees absent from the ledger normally subtract from book. State the
sign convention and verify source treatment. Errors can require either sign.
No generic rule makes an unexplained difference a valid journal or timing item.

GL/subledger and intercompany work needs its own account and currency convention;
the local helper is bank/book arithmetic only, not a general matching engine.
For GL/subledger reconciliation, compare the control account with the same-cutoff
subledger population, then trace manual control-account entries, interface timing,
classification and omissions. Reconcile opening balance plus movements to closing
on each side before accepting the bridge. For intercompany balances, compare
identified counterparty pairs under an explicit reciprocal sign convention;
retain entity-level differences and separate FX/revaluation from transaction
differences using a supplied rate/date policy. Do not net unrelated counterparties.
Keep item identity and source locators; do not collapse two same-amount payments.
Aging thresholds come from organization policy. Original evidence, unknowns and
unresolved items survive even when totals agree.

## Local input contract

`python3 scripts/check_reconciliation.py input.json` reads only a local JSON file
and writes JSON to stdout. Required keys: schemaVersion=1, entity, account,
currency (uppercase three-letter label), cutoff (ISO date), bank_balance,
book_balance and adjustments (list). Balances and signed adjustments are decimal
strings, up to six fractional places and absolute value at most 1e15. The currency
label is not checked against an official currency register.

Each adjustment has unique id, side (bank/book), category (timing/correction),
amount and evidence (nonempty source locator). Optional unresolved_items is a
list of nonempty IDs; these are never resolved by arithmetic. All IDs must be
unique across adjustments and unresolved items. An evidence string is a pointer,
not proof. The helper does not infer which side/category/sign an item should use.
It returns adjusted_bank, adjusted_book, difference, arithmetic_equal and
unresolved_count; it never returns approval or complete-reconciliation status.
Negative balances are valid, not automatically errors. Invalid/duplicate/missing
inputs fail without partial stdout or changes to the source file.

Only documented object fields are accepted. Split other currencies/entities into separate inputs; the helper does not infer currency conversion or normalize an unsupported payload.
