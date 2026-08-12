---
name: architecture-docs
description: Create or update AI-readable project architecture documentation after inspecting a codebase. Use when asked to build docs/ for a repository, explain long-term project architecture, document runtime flows, module boundaries, API/data/storage/integration responsibilities, observability, or create durable architecture memory so future agents do not need to reread the whole repository.
---

# Architecture Docs

Create project documentation that acts as long-term architecture memory for future AI agents and engineers. This is not a README generator.

## Goal

Help a future collaborator answer:

- What does this project do?
- How does it start and run?
- What are the main layers and entrypoints?
- How do requests, events, jobs, or data flow through the system?
- Which modules own which responsibilities?
- Which behavior is current, planned, deprecated, or risky?
- Where should common changes be made?
- Which compatibility or operational boundaries matter?

## Workflow

1. Inspect existing docs first.
2. Read repository structure and entrypoints.
3. Identify runtime layers.
4. Trace core flows through code.
5. Map modules to responsibilities.
6. Separate current behavior from plans.
7. Write a small indexed docs set.
8. Verify architectural claims against code paths.
9. Mark unclear areas as needing verification.

## Recommended docs shape

For service projects, prefer:

- `docs/README.md`
- `docs/01-overview.md`
- `docs/02-runtime.md`
- `docs/03-api.md`
- `docs/04-core-flows.md`
- `docs/05-storage-model.md`
- `docs/06-integrations.md`
- `docs/07-engineering.md`
- `docs/08-observability.md`

Adjust names to the project. Do not force every repository into this shape.

## Non-negotiables

- Do not write architecture docs from guesses.
- Do not start writing until real entrypoints and core flows are identified.
- Do not describe every file.
- Do not write abstract architecture claims without code paths.
- Do not mix future design with current behavior unless clearly labeled.
- Keep `docs/README.md` short; it is an index, not the main content.

## Reference routing

- `references/source-reading.md`: what to inspect before writing.
- `references/doc-structure.md`: recommended structure and document responsibilities.
- `references/writing-style.md`: code-grounded writing style and status labels.
