## Document governance

Use `doc-governance` when a task changes requirements, committed scope, architecture boundaries, data contracts, ADRs, validation evidence, or handoff state.

- Follow: requirements → confirmed plan → architecture and ADRs → data spec → consistency review → implementation kickoff → validation and handoff.
- Use stable `CR-*`, `BRK-*`, and `ADR-*` identifiers.
- Ask the user to resolve requirement-versus-plan conflicts and confirm committed-scope changes.
- Treat reviewer passes as read-only and separate blockers from suggestions.
- Do not resume implementation while the governance state says consistency or kickoff review is pending.
