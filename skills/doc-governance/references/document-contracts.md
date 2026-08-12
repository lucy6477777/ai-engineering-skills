# Document Contracts

Use stable identifiers so downstream docs can refer to the same change.

## Change identifiers

- Requirement change: `CR-YYYYMMDD-NN`
- Breaking change: `BRK-YYYYMMDD-NN`
- Architecture decision: `ADR-YYYYMMDD-NN`

Do not rely only on dates and summaries to detect lag.

## PRD

Should include:

- goals
- non-goals
- constraints
- user paths
- acceptance criteria
- change log with `CR-*` IDs

## Plan

Should include:

- phases
- current task status
- acceptance criteria
- dependencies
- risk and validation method
- references to `CR-*`, `BRK-*`, and `ADR-*`

## Architecture

Should include:

- system boundaries
- module responsibilities
- runtime flows
- compatibility boundaries
- current vs planned behavior
- ADR references

## Data spec

Should include:

- producer
- consumer
- canonical field names
- field lifecycle
- serialization format
- missing/error behavior
- compatibility and rollout notes
- exact validation method
