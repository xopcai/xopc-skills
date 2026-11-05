---
name: change-request-planning
description: Prepare an approval-ready process or system change request with impact, dependencies, implementation, communication, failure triggers and recovery evidence.
license: Apache-2.0
metadata:
  author: XOPC Skills Team
  version: "0.21.0"
---

# Change Request Planning

XOPC adaptation of Anthropic Knowledge Work Plugins; modified 2026-11-05.

Prepare a reviewable change request for a defined process or system change.

1. Read the baseline, proposed difference, business reason, scope, affected roles,
   systems/data and current approval process. Separate the proposed state from
   what evidence shows is already approved or implemented.
2. Assess impacts, dependencies, workload, accessibility/training needs and risk.
   Record assumptions and owners. Use [change and recovery design](references/workflow.md)
   and [the request template](assets/deliverable.md).
3. Specify implementation stages, prerequisites, accountable owners, intended
   window, observable acceptance criteria and stop conditions. Keep hard business
   constraints visible; a completed request is not approval to execute.
4. Define recovery triggers, decision authority, steps and verification. A process
   communication or destructive data conversion may not be fully reversible;
   explain compensating actions and residual harm rather than promising rollback.
5. Draft audience-specific communication, training/support and adoption checks.
   Record actual approvals only with evidence; otherwise mark pending/unknown.

Return the request, impact/risk and dependency table, implementation/recovery
plan, communication drafts and approval gaps. Preparation does not authorize
posting tickets, notifying people, deploying, training users or changing policy.
Existing authorization for a specific write still applies. sop-authoring owns a
standing procedure; this skill owns the proposed transition and approval package.
An active incident belongs to incident-response-coordination.
