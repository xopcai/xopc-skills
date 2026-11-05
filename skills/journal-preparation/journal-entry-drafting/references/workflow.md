# Journal Entry Drafting: controls and methods

XOPC adaptation of Anthropic Knowledge Work Plugins; modified 2026-11-05.

A draft journal requires transaction evidence, recognition policy, account
mapping and period/currency context. Typical expense accruals, prepaid allocations
or depreciation schedules are patterns, not universal local accounting rules.
Do not transplant US-specific payroll or recognition rules into another entity.

Use formulas and supported schedules; distinguish receipt/service dates from
invoice date and posting date. Verify cutoff, applicable chart, dimensions and
closed-period status. A source record reused across two entries can indicate a
duplicate, but a legitimate allocation may split one record across lines.
Do not assume auto-reversal is always appropriate; record supplied policy and
a reversal decision separately from the draft's balanced amounts.

## Local checker contract

`python3 scripts/check_journal.py input.json` reads explicit local JSON only.
Required: schemaVersion=1, entity, period (YYYY-MM), posting_date (ISO date in that
period), currency (uppercase three-letter label), memo, allowed_accounts (unique
nonempty account-code strings) and lines (at least two). Each line has unique id,
account (from the supplied list), debit, credit and evidence (nonempty locator).
Amounts must be nonnegative decimal strings up to six fractional places, absolute
value at most 1e15; exactly one of debit/credit is positive per line. Rounding
policy/currency precision must be confirmed separately; no hidden tolerance is
applied. Split currencies/entities into separate independently supported drafts.

The helper prints exact debit_total, credit_total, difference and balanced plus
arithmetic_only=true and posting_authorized=false. An unbalanced but structurally
valid draft returns balanced=false, not a new plug entry. Wrong account codes,
duplicate IDs, invalid amounts or date mismatch fail without partial stdout.
Allowed-account membership only checks the supplied mapping; it does not prove
transaction treatment, account authenticity, current legal policy, period-open
status, approval, evidence quality or absence of prior postings.

Only documented object fields are accepted. Split other currencies/entities into separate inputs; the helper does not infer currency conversion or normalize an unsupported payload.
