# Governance Model

Doc governance keeps project documents consistent across requirement changes and implementation work.

## Roles

- PRD owns user-facing requirements and constraints.
- Plan owns execution phases, task status, and acceptance criteria.
- Architecture owns boundaries, responsibilities, runtime flows, and decisions.
- Data spec owns machine-readable contracts: APIs, events, storage, report fields, and compatibility.
- ADR owns high-impact architecture decisions and rejected alternatives.
- Handoff owns current task state, not long-term architecture truth.

## State model

```text
clean
→ requirement changed
→ downstream impact pending
→ plan pending confirmation
→ architecture pending sync
→ data-spec pending sync
→ consistency review pending
→ kickoff review pending
→ implementation allowed
```

Any new requirement, breaking contract, or scope change may move the project back to an earlier state.

## Conflict handling

Each document is authoritative for its own role, not globally authoritative over every other document:

- A requirement and confirmed plan conflict is a product or scope decision; present it to the user instead of silently choosing one.
- Architecture and data contracts must implement confirmed requirements and scope. If they disagree, update or explicitly reopen the upstream decision.
- A ratified data contract constrains implementation until the contract is deliberately changed through the cascade.
- Code that exposes document drift is evidence to reconcile; it does not automatically rewrite the intended requirement.

Do not use a fixed rank to hide a real product decision.

## Tool independence

The model must work without Claude Code. Tool adapters may automate reminders, reviewers, or file installation, but the governance states and gates are the source of truth.
