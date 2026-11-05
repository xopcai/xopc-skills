---
name: support-knowledge-article
description: Draft or revise a focused FAQ, how-to, troubleshooting or known-issue article from verified resolutions, preserving applicability, sources and publication review.
license: Apache-2.0
metadata:
  author: XOPC Skills Team
  version: "0.21.0"
---

# Support Knowledge Article

XOPC adaptation of Anthropic Knowledge Work Plugins; modified 2026-11-05.

Turn verified support evidence into one focused self-service article.

1. Establish audience, product/version, permissions, exact symptom/question and
   available resolution evidence. Check supplied existing articles before choosing
   update versus new. A proposed workaround is not a verified solution.
2. Choose FAQ for a short answer, how-to for a sequence, troubleshooting for a
   symptom and diagnosis, or known issue for an unresolved limitation. Follow
   [article evidence and verification](references/workflow.md).
3. Draft with [the article template](assets/deliverable.md): searchable customer
   language, applicability, prerequisites, supported steps, expected results and
   escalation. Preserve useful exact error text while removing private identifiers.
4. Trace every substantive step, workaround and fix-status claim to a supplied
   source/version. Test steps only within task-authorized scope; otherwise state
   which steps are source-verified and which remain untested. Never invent UI
   paths, root causes, resolution dates or promised fix timelines.
5. Deliver the article separately from internal source/reviewer notes. Clearly
   distinguish temporary workaround from durable fix and note known constraints.

Return the draft, applicability and verification coverage, source map, overlap
with existing articles and review owner/date or owner-needed status. Do not copy
internal incident details, credentials, customer names or privileged text into a
public draft. Publishing or editing a live knowledge base requires authorization.
This skill owns a single support article; knowledge-base-curation owns corpus
lifecycle, workspace-knowledge-synthesis owns answering cross-source questions,
and customer-support-ticket-triage owns classifying/routing an incoming ticket.
