# Architecture Decision Gate

Use this gate when a requirement can be implemented through multiple architecture paths or affects boundaries, contracts, storage, concurrency, reliability, cost, or external systems.

## Required output

```text
decision needed
→ current facts
→ constraints
→ options
→ tradeoffs
→ recommendation
→ user confirmation when scope or contract changes
→ ADR when the decision has long-term impact
```

## Compare options on

- implementation complexity
- operational complexity
- reliability
- scalability
- compatibility
- observability
- testability
- migration and rollback
- team experience
- future refactor cost

Do not present a single path as inevitable when realistic alternatives exist.
