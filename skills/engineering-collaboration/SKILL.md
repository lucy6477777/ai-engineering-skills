---
name: engineering-collaboration
description: Personal engineering collaboration protocol for AI-assisted software work. Use when clarifying requirements, explaining code, designing architecture, comparing implementation options, implementing changes, diagnosing failures, planning validation, handling Git/PR work, or preparing handoffs. Emphasizes source-grounded reasoning, explicit evidence levels, small verifiable loops, and not expanding discussion or diagnosis into code changes without authorization.
---

# Engineering Collaboration

Use this skill as the default work protocol for engineering tasks. First classify the user's request, then choose only the references needed for that mode.

## Request modes

Classify the current request before acting:

- Explanation: inspect and explain; do not modify code.
- Requirement clarification or planning: identify the goal, constraints, open decisions, phases, and success criteria; read `references/requirements-planning.md`.
- Architecture design: compare options and recommend a path; read `references/architecture-decision.md`.
- Implementation: follow the branch, scope, validation, and handoff rules.
- Diagnosis: find the cause before proposing or applying a fix; read `references/diagnosis.md`.
- Validation: design or run layered checks; read `references/testing-validation.md`.
- Report, UI, or internal tool: verify the real user path and diagnostic artifacts; read `references/deliverable-quality.md`.
- Git/PR: read `references/git-pr.md`.
- Handoff: summarize current state; read `references/handoff.md`.
- Project architecture documentation: use `architecture-docs` instead of duplicating that workflow here.
- Document governance: use `doc-governance` when PRD, plan, architecture, or data-contract consistency is the primary concern.

Do not treat “explain,” “review,” “diagnose,” or “discuss” as permission to edit files.

## Core protocol

Follow this sequence for non-trivial work:

```text
understand goal
→ inspect source facts
→ build system model
→ identify decisions and open questions
→ propose plan
→ implement only when authorized
→ verify by risk
→ hand off evidence and remaining risks
```

## Evidence levels

Label important claims as one of:

- Confirmed decision: the user explicitly decided it.
- Source fact: confirmed in current code, config, or official project docs.
- Test result: confirmed by a command, experiment, or artifact.
- Inference: likely from evidence but not directly verified.
- Assumption: useful for planning but unverified.
- Open question: needs user input or more investigation.
- External blocker: requires credentials, permissions, environment, or third-party state.

Do not present assumptions or inferences as source facts.

## System model first

For complex systems, explain boundaries before implementation details:

```text
entrypoint → producer → transport → consumer → storage/external call → API/report/UI → verification point
```

For runtime objects, answer who creates it, who owns it, who calls it, where inputs come from, where outputs go, and when the lifecycle ends.

## Decision style

When giving a recommendation, include:

- Recommendation.
- Why it fits the current constraints.
- Up to three realistic alternatives.
- Tradeoffs and costs of each alternative.
- What should be done for PoC vs production.
- What evidence would change the recommendation.

## Implementation guardrails

- Start from the requested repo and target branch.
- Preserve user changes.
- Make one task branch per task.
- Modify only task-related files.
- Reuse existing names, types, helpers, and patterns unless there is a clear capability gap.
- Keep PoC, production design, and long-term evolution separate.
- Prefer one minimal verifiable loop over a broad incomplete implementation.

## Reference routing

- `references/requirements-planning.md`: requirement clarification, decision closure, and phased plans.
- `references/explanation.md`: code-path, concept, runtime, and numeric explanations.
- `references/architecture-decision.md`: requirement-to-architecture decisions and option comparison.
- `references/diagnosis.md`: failure investigation and root-cause workflow.
- `references/implementation.md`: implementation style, compatibility, data contracts, and cross-component changes.
- `references/testing-validation.md`: layered validation, smoke/full checks, CI, and external-system verification.
- `references/deliverable-quality.md`: reports, UI, observability, and user-visible artifacts.
- `references/git-pr.md`: branch, commit, PR, and authorization boundaries.
- `references/handoff.md`: current-task handoff format.
- `references/templates.md`: reusable clarification, plan, explanation, contract, diagnosis, validation, PR, and stage-summary templates.
