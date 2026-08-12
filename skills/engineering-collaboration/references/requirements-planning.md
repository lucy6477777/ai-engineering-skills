# Requirements and Planning

Use this reference when the goal is clear but the implementation shape, system boundary, or success evidence is not.

## Clarify the request

Establish:

- user or business goal
- input, output, and observable result
- current behavior and desired change
- hard constraints and non-goals
- affected repositories, services, data, and external systems
- compatibility and rollout expectations
- whether the target is a PoC, production capability, or long-term platform direction
- evidence that will count as success

Close one high-cost decision at a time. Ask no more than three questions together, and only when their answers materially change the plan. Record confirmed decisions as decisions, not recurring suggestions.

## Compare with the current system

Before designing a new mechanism, state:

```text
current capability
→ reusable parts
→ parts that do not fit
→ smallest capability gap
→ minimum change that closes the gap
```

Separate source facts, assumptions, and planned behavior.

## Build a phased plan

For each phase include:

- goal
- included work
- non-goals
- affected boundaries
- dependencies
- risks
- acceptance criteria
- validation method
- rollback or recovery path when relevant

Use these horizons when the task warrants them:

- PoC: prove the riskiest assumption with one end-to-end path.
- Production: add concurrency, retries, compatibility, observability, operations, and representative validation.
- Long-term: identify consolidation or platform work without pulling it into current scope.

Do not use “most code is complete” as a completion condition. Require an observable, independently verifiable loop.

## Planning output

Prefer this order:

```text
goal
→ current system and boundaries
→ confirmed decisions
→ open decision
→ non-goals
→ phased work
→ risks and mitigations
→ definition of done
```

Use the clarification or implementation-plan template in `templates.md` when a durable artifact is useful.
