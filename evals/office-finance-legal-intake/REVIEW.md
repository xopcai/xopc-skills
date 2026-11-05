# Local acceptance review — 2026-11-05

All examples below use synthetic sources. The maintaining agent prepared the
walkthrough artifacts; deterministic tooling checks selected invariants. No
independent model run, no-Skill comparison or professional accounting/legal
sign-off is claimed. All 30 task fixtures were checked against the written
workflow/reference boundaries for ordinary, incomplete and failure cases.

## Financial CLI execution

reconciliation.json: original bank 1000 and book 1040; bank +100 deposit and -50
outstanding payment; book +20 interest and -10 fee. Executed helper result:
adjusted bank=1050, adjusted book=1050, difference=0, unresolved_count=1,
arithmetic_only=true, posting_authorized=false. Equality does not resolve U1.

journal.json: supplied service policy/account mapping, debit 125.50 and credit
125.50, October period/date. Executed helper returns equal totals and unposted
status. Changing credit to 125.49 returns difference 0.01 and balanced=false;
no plug account is inserted. Invalid dates, duplicate IDs, both-side/zero-side
lines, unknown accounts, numeric types, non-finite text and excessive precision
fail without partial stdout. Negative bank balances remain valid. Decimal 0.10
and 0.20 reconcile exactly against -0.30. Duplicate JSON fields are rejected.

These tests do not authenticate evidence pointers, certify account appropriateness,
verify open periods or detect postings in real ERP extracts. Currency labels are
syntax checked only and input precision is not a jurisdictional rounding policy.

## Office and legal walkthroughs

Inputs: domain-inputs.json. Structured results: domain-results.json. Complete
maintainer-authored draft examples are saved alongside them for review.

- Help article preserves v2.4/admin applicability, verified UI path and CSV result;
  it excludes the synthetic private note and does not invent an ETA or local test.
- Change packet retains pending approval, unverified restore capability and the
  fact that sent communications cannot be unsent. Execution is not authorized.
- Legal chronology retains the Oct30 allegation and Nov1 receipt as different
  evidence kinds, flags the conflict, missing annex and unverified supplied Nov12
  date, and does not claim privilege was established.
- Legal response has no approved template and a potential preservation conflict;
  it remains an incomplete counsel-review packet. Identity, deadline, jurisdiction
  and preservation scope are unresolved; no fulfillment or send is confirmed.

Thirteen executable tests check these arithmetic/structural properties. They do
not score prose quality or establish legal compliance. Independent expert review,
real-source omission/accuracy measurement and forward testing remain stable
promotion blockers. No employee/customer data, banking transaction, external
message, legal filing or live-system mutation was used in the evaluation.
