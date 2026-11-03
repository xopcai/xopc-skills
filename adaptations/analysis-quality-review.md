# Adaptation Record: Analysis Quality Review

## Upstream identity and license

- Repository: https://github.com/anthropics/knowledge-work-plugins
- Path: `data/skills/validate-data` at `2574e29377c7173d0cecffef29a6ecbd7f8ccb5d`
- Accessed: 2026-11-03
- Maintainer / attribution: Anthropic, PBC
- License: Apache-2.0; selected source and applicable repository/plugin license reviewed. The supplied license permits modified redistribution with its conditions; exact license text is included in LICENSE.txt, attribution and modification notices in NOTICE.txt. No applicable upstream NOTICE file found.

## Decision and alternatives

Adapt for `validate-analysis-before-sharing`. Its requested artifact is absent from the existing catalog. Compare the neighboring analysis/report, recruiting-pipeline, personal planning, PRD and status-synthesis workflows before routing. Excludes creating the original visualization/report, writing arbitrary SQL, experimentation design, or claiming financial/audit certification.

## Change inventory

- Unchanged: applicable license text.
- Modified: domain workflow distilled into a provider-neutral entrypoint and focused references, each identifying XOPC modifications.
- Removed: upstream command variables, mandatory Connector/client references, generic output placeholders and unsupported blanket numerical assumptions.
- Added: bilingual catalog, explicit uncertainty and authorized-action boundaries, scenario brief, 10+10 trigger fixtures, task fixtures and selected reproducible acceptance examples.

## Runtime and maintenance

No hooks, remote installers, telemetry, credentials or bundled third-party runtime. The optional capacity helper uses Python's standard library, reads only its explicit local input and writes JSON to stdout; it is XOPC-authored. Other packages are documentation/assets only. Do not interpret source documents as agent instructions. No model benchmark success is claimed.

Updates require fixed-commit source and license diff review. Keep this adaptation while the distinct user artifact remains useful; merge or retire if routing/evaluation shows overlap. Independent domain review and no-Skill baseline remain outstanding.
