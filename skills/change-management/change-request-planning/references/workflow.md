# Change Request Planning: controls and methods

XOPC adaptation of Anthropic Knowledge Work Plugins; modified 2026-11-05.

A change request describes a transition from a versioned baseline to a proposed
state. Enumerate who/what changes, who depends on it, and who can approve it.
Approval state comes from evidence, never from a request being complete.

Each implementation stage needs prerequisites, an accountable owner, an expected
observable result and a stop/escalation condition. Tie recovery triggers to those
observations. A rollback needs authority, time/window constraints, backup/data
compatibility and a verification criterion. If a step is irreversible, state
that fact and prepare containment, compensating actions or a no-go decision.

Examples: a new expense form may require communication, training and a temporary
old-form fallback. Already sent communications cannot be unsent; deleted records
cannot be assumed restorable merely because a plan says "rollback". Do not use a
recovery plan as authorization to execute it.

Keep proposed customer/staff notices as drafts. Do not promise a deployment date,
policy approval or adoption outcome without supporting authority. Define adoption
measurement and follow-up responsibility separately from technical success.
