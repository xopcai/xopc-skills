# Cross-domain open-source skill intake — 2026-11-03

## Demand and selection

The user explicitly asked for useful open-source skills beyond React and for
validated repository/Store publication. This authorizes a broader provisional
intake; it does not prove repeated demand or measured effectiveness for every
new scenario. All four additions remain Experimental.

Start at the existing fixed VoltAgent official sections and skills.sh. The
pinned index explicitly lists phuryn/outcome-roadmap, now tracked in intake and
regenerated shortlist. Its original source was read in phuryn/pm-skills. Anthropic
Knowledge Work Plugins is an already registered official domain-workflow source;
its selected data, HR and operations paths were reviewed directly as supplemental
primary-source discovery. They are not falsely claimed to appear in the pinned
VoltAgent index. The index commit itself was not upgraded.

GitHub API observed 34,565 stars for anthropics/knowledge-work-plugins and 27,652
for phuryn/pm-skills at review time. These are reputation signals, not safety or
quality certification. CLI capacity-planning search additionally reported about 2.9K installs for
Anthropic capacity-plan. This only corroborates discovery; source review,
license, overlap and validation determine intake.

## Fixed sources and capability boundaries

| New skill | Domain / source path | Adjacent existing owner | Distinct deliverable |
|---|---|---|---|
| analysis-quality-review | Data; data/skills/validate-data | data-visualization-report, user-research-synthesis | Explicit pre-delivery challenge of an existing quantitative analysis |
| structured-interview-planning | HR; human-resources/skills/interview-prep | recruiting-pipeline-review | Reusable interview instrument, not applicant decisions or funnel analysis |
| team-capacity-planning | Operations; operations/skills/capacity-plan | weekly-planning-review, business-budget-variance | Role/period delivery-hours feasibility and alternatives |
| outcome-roadmap-planning | Product management; pm-execution/skills/outcome-roadmap | product-requirements-authoring, spec-to-work-items, project-status-synthesis | Output-to-outcome hypothesis/metric mapping, not detailed specs or status |

Anthropic commit: `2574e29377c7173d0cecffef29a6ecbd7f8ccb5d`.
PM Skills commit: `2a12295a7717569baa7be181b4cfebe3ca38a6bb`.
Each package SOURCE.json and adaptation record pins its own path, commit and license.
Older packages retain their existing pins even though upstream observedCommit advanced.

## License and dependency review

Anthropic source is Apache-2.0; data has an additional matching plugin LICENSE,
while HR and operations use the root LICENSE. Applicable license text is retained
exactly in each package. No applicable upstream NOTICE file was found; XOPC adds
attribution and change notices without inventing an upstream copyright year.
The root license's non-instructional trailing text is retained rather than edited.
PM Skills is MIT with Copyright (c) 2026 Pawel Huryn; license retained verbatim.
Each adapted Markdown file identifies XOPC modifications.

No copied paid service integration, Connector placeholders, hooks, installers,
network requests or credentials are distributed. The XOPC-authored capacity
helper uses Python's standard library, reads only the explicit local JSON file
and writes results to stdout. It neither connects to calendars nor changes staff
assignments. Private employee/candidate/customer data is unnecessary for the
reusable kit and local acceptance examples.

## Corrections and exclusions

- Analysis QA: growth need not be bounded by 100%; refunds may create negative
  net revenue. A joined SUM(DISTINCT amount) is not a universal fanout fix.
  Business-day timezone and actual reporting grain are authoritative.
- Interviews: observable role criteria, insufficient evidence and equivalent
  approved accommodations replace generic impressions or rigid identical conditions.
  Applicant ranking and hire/reject decisions are outside the instrument workflow.
- Capacity: no universal 80% target. Use non-overlapping hour deductions, keep
  skill/period deficits visible, and distinguish scenarios from approved staffing.
- Roadmaps: no invented improvement percentages, private strategy reconstructed
  from public search, erased hard deadlines or inferred stakeholder approval.

Existing finance variance/forecast, onboarding, recruiting-pipeline, support
triage, research synthesis and report-generation candidates were excluded because
they duplicate catalog owners. Regulatory audit, clinical/bioinformatics pipelines
and vendor-specific automations were not added without domain/runtime validation.
Anthropic roadmap-update was compared but PM Skills' narrower output-to-outcome
transformation fits this bounded missing artifact more precisely.

## Evaluation and release limits

Every new package has 10 positive and 10 near-miss trigger fixtures plus five task
fixtures. tooling/test-cross-domain-skills.py executes nine local checks using
raw CSV/JSON evidence: capacity arithmetic/errors and input preservation, SQL
fanout and incorrect distinct-sum repair, weighted means, interview time/coverage,
and roadmap initiative/deadline/unknown-target preservation. It runs in the normal
npm run test:scripts CI gate. See evals/cross-domain-intake/REVIEW.md for artifacts.

These checks validate arithmetic and authored acceptance artifacts. They are not
an independently sampled model evaluation or a measured no-Skill comparison.
Representative real-source use, domain-expert review, omission/error rates and
independent forward tests remain stable-promotion blockers. The optional helper
is not a scheduling optimizer and cannot prove within-period deadlines feasible.

Publication uses the already established Store manifest v5 and shared branding.
Required gates include repository/script checks, fixed VoltAgent shortlist,
new-skill format checks, deterministic Store ZIPs and package/branding integrity,
then pushed-main quality CI and a successful production Store import response.
