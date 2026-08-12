# Reusable Templates

Use only the template that matches the current request. Remove empty sections instead of producing ceremonial documents.

## Requirement clarification

```markdown
## Goal as understood

## Current facts

## System boundary

## Confirmed decisions

## Decision to close now

### Recommendation

### Why

### Alternatives and costs

## Non-goals for this stage

## Success evidence
```

## Implementation plan

```markdown
# Implementation Plan

## Goal

## Current system

## Runtime or data flow

## Decisions

## Non-goals

## Phase 1: minimum verifiable loop

- Goal:
- Included:
- Excluded:
- Acceptance:
- Validation:
- Risks:

## Phase 2: production readiness

## Compatibility and rollout

## External dependencies

## Risks and mitigations

## Definition of done
```

## Code-path explanation

```markdown
## One-sentence conclusion

## What happens at runtime

entrypoint
→ creator
→ owner
→ caller
→ transformation
→ consumer
→ observable artifact

## Key objects

| Object | Created by | Owned by | Called by | Lifecycle |
|---|---|---|---|---|

## Why it is designed this way

## Source evidence

## How to verify
```

## Data contract

```markdown
## Contract scope

- Producer:
- Consumer:
- Storage owner:
- Observable output:

## Field contract

| Field | Canonical name | Source | Owner | Lifecycle | Consumer |
|---|---|---|---|---|---|

## Dynamic behavior

## Compatibility

## Failure behavior

## Contract tests
```

## Diagnosis

```markdown
## Symptom

## Confirmed facts

## Unverified hypotheses

## Recent relevant changes

## Known-good baseline

## Decisive experiment

## Result

## Root cause

## Fix

## Regression validation

## Remaining risk
```

## Validation report

```markdown
## Verified

- `command`
  - Result:
  - Validation layer:
  - Inspected artifact:

## Not verified

- Item:
  - Reason:
  - Required environment:

## Conclusion

## What this does not prove
```

## External-system boundary

```markdown
## Owned by code

## Owned by platform or operations

## Verifiable locally

## Verifiable in CI

## Requires cluster or production

## Required permissions and credentials

## Write, query, and administration entrypoints

## Verification method

## User action required
```

## PR description

```markdown
## Background

## Changes

## Design boundaries

- Included:
- Excluded:

## Validation

- `command`
  - Result:

## Compatibility

## Deployment or configuration

## Known limits
```

## Stage summary

```markdown
## Completed

## Key decisions

## Measured findings

## Branch and commits

## Validation run

## Unresolved issues

## External blockers

## Next step
```
