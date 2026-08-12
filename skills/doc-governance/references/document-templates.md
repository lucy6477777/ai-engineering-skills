# Document Templates

Use these as portable starting points. Adapt filenames and sections to the project; preserve document roles and stable identifiers.

## Requirements

```markdown
# Product Requirements

## Goal

## Users and scenarios

## Functional requirements

- FR-001: ...

## Non-functional requirements

- NFR-001: ...

## Constraints

## Non-goals

## Acceptance criteria

## Change log

| Change ID | Date | Summary | Source |
|---|---|---|---|
```

## Plan

```markdown
# Delivery Plan

## Current focus

## Milestones

## Tasks

| Task ID | Work | Status | Dependencies | Requirement or change IDs | Acceptance and validation |
|---|---|---|---|---|---|

## Progress reconciliation

| Task ID | Prior state | Impact | Disposition | Linked CR, BRK, or ADR |
|---|---|---|---|---|

## Risks and mitigations

## Change log
```

Use `todo`, `doing`, `done`, `dropped`, and `superseded` only when those states fit the project's workflow. Keep task IDs stable and preserve completed history.

## Architecture

```markdown
# Architecture

## System context and boundaries

## Components and responsibilities

## Runtime and data flows

## External dependencies

## Deployment shape and environment differences

## Compatibility and rollout

## Architecture decisions

| ADR ID | Decision | Options considered | Reason | Revisit when |
|---|---|---|---|---|

## Current versus planned

## Change log
```

## Data specification

```markdown
# Data Specification

## Global conventions

## Contract: <name>

- Requirement or change IDs:
- Producer:
- Consumer:
- Owner:
- Transport or storage:

### Request, event, or record

| Field | Type | Required | Lifecycle | Source | Missing or error behavior |
|---|---|---|---|---|---|

### Response or observable output

### Errors and failure behavior

### Compatibility and migration

### Validation

### Breaking changes

- BRK-YYYYMMDD-NN: ...

## Change log
```

## ADR

```markdown
# ADR-YYYYMMDD-NN: <decision>

## Context and constraints

## Options

## Decision

## Why not the alternatives

## Consequences and risks

## Validation

## Revisit when
```
