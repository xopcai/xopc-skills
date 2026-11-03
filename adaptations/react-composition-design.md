# Adaptation Record: React Component Composition

- Repository: https://github.com/vercel-labs/agent-skills
- Fixed commit: `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62`
- Path: `skills/composition-patterns`
- Accessed: 2026-11-03
- License: MIT, explicitly declared in this directory's SKILL.md. Repository-wide license is absent; this decision applies only to the selected skill. Upstream author: Vercel Engineering; no separate copyright notice or year supplied. LICENSE.txt includes attribution and the MIT permission text.
- Decision: Adapt for `design-composable-react-components`; Experimental.

The adaptation keeps the domain-specific decision patterns and rewrites examples and workflow for the bounded outcome. It omits compiled AGENTS.md, upstream archives, dependency installers, marketplace wiring and unrelated rule catalogs. References are maintained derivatives, not verbatim upstream mirrors.

XOPC changes add installed-version checks, evidence/permission boundaries and adjacent-skill routing. Performance claims require measurement; useContext remains valid on React 19; view transitions do not imply installing canary or animating every pattern. Verify against installed official docs rather than adopting a moving main branch as authority.

Safety review: documentation only; no hooks, scripts, bundled dependencies, outbound telemetry, credentials or service coupling. Application code changes retain auth/tenant, focus and state behavior. Fixture coverage is authored evaluation material, not measured model success. Review upstream diffs before updates.
