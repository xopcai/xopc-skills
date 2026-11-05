# Adaptation Record: Support Knowledge Article

## Upstream and license

- Repository: https://github.com/anthropics/knowledge-work-plugins
- Path: `customer-support/skills/kb-article`
- Fixed commit: `2574e29377c7173d0cecffef29a6ecbd7f8ccb5d`; accessed 2026-11-05
- Attribution: Anthropic, PBC
- License: Apache-2.0 from `customer-support/LICENSE`; applicable license text copied unchanged. No applicable upstream NOTICE found. XOPC NOTICE.txt identifies source and modifications; adapted Markdown identifies modification date.

## Decision

Adapt for `draft-support-knowledge-article`. Compared with knowledge-base-curation, workspace-knowledge-synthesis, customer-support-ticket-triage; the selected skill owns a distinct artifact. Excludes 知识库治理、整库检索和工单分诊。

## Change inventory and safety

Unchanged: applicable license. Rewritten: entrypoint, focused reference and reusable template. Removed: slash-command/Connector placeholders, automatic external writes, assumed thresholds/deadlines and claims not established by source evidence. Added: dual-language catalog, evidence and confidentiality boundaries, task authorization and review requirements, fixtures and selected local acceptance checks. Financial helpers are original XOPC standard-library code and perform arithmetic/structure checks only.

No hooks, remote installers, telemetry, secrets or mandatory paid services. Local scripts read the given file and print JSON without changing source files. Zero reconciliation difference or balanced debits/credits is not an accounting sign-off. A legal heading does not create privilege, and a template is not proof of current applicable law.

## Maintenance

Review pinned upstream content/license diffs before updates. Retain fixed existing source pins; do not upgrade the discovery index in this intake. Merge/retire if real usage shows overlap. Independent domain expert review, real-source error rates and a measured no-Skill comparison remain stable blockers.
