# Office, finance and legal intake — 2026-11-05

## Demand, discovery and scope

The repository owner selected the first six candidates from the researched list
and explicitly requested adaptation, verification, pushing and publication. This
is direct intake demand, not proof of repeated use or measured model improvement.
All six remain Experimental. The fixed source is the already registered official
Anthropic Knowledge Work Plugins repository at
`2574e29377c7173d0cecffef29a6ecbd7f8ccb5d`; no upstream/discovery-index commit
is silently upgraded. This source supplements the existing pinned VoltAgent
index. The paths are not falsely claimed to be present in that index; its 17
selected official entries remain unchanged.

| Skill | Reviewed original path | Boundary relative to existing catalog |
|---|---|---|
| support-knowledge-article | customer-support/skills/kb-article | One verified support article, rather than corpus governance or incoming-ticket routing |
| change-request-planning | operations/skills/change-request | Proposed transition/approval packet, rather than standing SOP or incident execution |
| account-reconciliation | finance/skills/reconciliation | Bank/ledger or control-account workpaper, rather than invoice/receipt matching or close coordination |
| journal-entry-drafting | finance/skills/journal-entry-prep | Supported unposted entry proposal, rather than recognition policy, ledger mutation or statement analysis |
| legal-matter-briefing | legal/skills/brief | Source-linked internal matter chronology and counsel questions, rather than contract annotation or generic daily digest |
| legal-response-drafting | legal/skills/legal-response | Template applicability, legal escalation and review packet, rather than ordinary mail drafting or legal action |

DCF, three-statement modeling and broader new candidates are outside this
user-selected batch. Existing NDA/contract, spreadsheet and policy-question
workflows are not duplicated under new names.

## Source, license and runtime review

Selected customer-support, finance and legal plugin licenses are Apache-2.0;
operations uses the root Apache-2.0 license. Each package copies its applicable
license unchanged, includes SOURCE.json, NOTICE.txt and an adaptation record,
and marks the rewritten Markdown as modified by XOPC. No applicable upstream
NOTICE file was found. Original author attribution is Anthropic, PBC; no missing
copyright year is invented. Any trailing root license text is retained as data.

Entrypoints/references/templates are distilled derivatives, not renamed mirrors.
No hooks, remote installers, Connector placeholders, credential capture, telemetry
or mandatory hosted service is distributed. Two XOPC-authored standard-library
Python helpers read explicitly supplied local JSON and write JSON only to stdout.
They neither access banking/ERP systems nor post entries or modify evidence.

## Material adaptations

- Article: retain configuration/version and resolution evidence, distinguish
  workaround/fix/unknown ETA, separate private source notes from public copy.
- Change: a request does not imply approval/execution. Explicitly identify
  irreversible effects and compensating actions rather than promising rollback.
- Reconciliation: maintain sign/scope, exact amounts, evidence pointers and open
  items. Do not insert plugs or treat zero difference as signed-off completeness.
- Journal: require supplied policy/account mapping; avoid universal US tax/payroll,
  recognition, auto-reversal or approval-threshold assumptions. Balance is only
  arithmetic; period-open status, evidence and proper treatment need finance review.
- Legal brief: distinguish allegations/records/inferences and conflicting dates;
  omit default breach clocks and automatic privilege labels. Missing sources and
  unverified legal deadlines remain visible for qualified counsel.
- Legal response: verify template scope and approval evidence; preserve unresolved
  variables and escalate legal-process/preservation conflicts. Never confirm
  deletion/disclosure/preservation or send a response merely because it is drafted.

## Validation coverage

Each skill has 10 positive and 10 neighboring negative trigger prompts and five
task fixtures (120 + 30 total). tooling/test-office-finance-legal.py runs 13 tests:
exact bank/book adjustments and unresolved evidence, remaining discrepancies,
negative balances and decimals, duplicate/scope errors, journal totals and cent
differences, invalid dates/lines/accounts/amounts/JSON, and four authored office/
legal artifact checks. Every CLI execution also checks unchanged input and no
output-file side effects. Tests run in npm run test:scripts alongside prior checks.

The local acceptance walkthroughs and inputs are in
evals/office-finance-legal-intake/REVIEW.md. These are maintaining-agent-authored
examples and deterministic checks, not independently sampled model outputs,
a measured no-Skill comparison or accounting/legal expert sign-off. They do not
prove real source completeness, recognition correctness, legal applicability,
privilege or autonomous adherence to all review boundaries. Those remain stable
promotion blockers; actual law-dependent tasks must verify current authoritative
jurisdiction-specific sources rather than relying on these general references.

Repository/skill structure, fixed shortlist, existing/new scripts, deterministic
Store v5 branding/packages and source/license integrity are checked before the
pushed-main CI and production release. Previous 164 package hashes are compared
to v0.20.0 to detect unrelated distributed-content changes.
