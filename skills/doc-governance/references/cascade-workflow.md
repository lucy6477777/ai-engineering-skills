# Cascade Workflow

Use this when requirements or PRD-like documents change.

## Sequence

1. Restate the requirement change, resolve material ambiguity, and assign a stable change ID.
2. Apply the smallest necessary requirement-document update when document changes are authorized.
3. Classify the change as non-breaking, breaking, clarification, dropped, or superseded.
4. Find downstream impact in plan, architecture, data spec, validation, and handoff.
5. Draft plan changes without writing committed scope.
6. Reconcile existing task progress with the proposed plan.
7. Review the proposal and get user confirmation.
8. Update architecture decisions and boundaries.
9. Update data contracts and compatibility notes.
10. Run consistency review.
11. Run implementation kickoff review before coding resumes.

## Progress reconciliation

For every affected task record its current state, impact, proposed disposition, and linked `CR-*`, `BRK-*`, or `ADR-*` IDs.

- Keep completed-task history immutable. If its output is invalidated, mark it superseded and create a new remediation task that references the old ID.
- Mark canceled pending work dropped.
- For work in progress, describe the partial state and let the user decide whether to finish to a safe point, switch immediately, or revert.
- Never reuse task IDs.

Every breaking contract must map to plan work, and every contract-remediation task must map back to a breaking change or requirement change.

## Confirmation gate

If impact analysis discovers new implementation tasks, breaking contract work, or confirmed current-phase scope changes after the plan was already confirmed, re-enter the confirmation gate. Do not silently update committed scope.

Before confirmation, present a concise change summary, proposed plan diff, progress reconciliation, reviewer findings, and open user decisions. Do not write plan, architecture, or data-contract changes while the gate is pending.

## Downstream updates

- Architecture: update affected boundaries, responsibilities, runtime flows, decisions, deployment, and compatibility. Record a justified no-impact result when nothing changes.
- Data spec: update exact producers, consumers, fields, types, errors, compatibility, migration, and validation. Assign `BRK-*` IDs to breaking changes.
- Consistency review: verify traceability, terminology, boundaries, current-versus-planned status, and two-way plan-to-contract mapping.
- Kickoff review: reconcile current code and partial work with the confirmed plan, select a start task, map expected files and interfaces, and state validation and rollback.

## Completion marker

When the cascade is done but implementation has not resumed, leave a visible state such as:

```text
cascade complete; kickoff review pending
```

This protects cross-session work from resuming against stale assumptions.

Skip kickoff review only when no existing task is affected and no contract is breaking. Record why the fast path applies.
