<!-- BEGIN doc-governance managed block -->
## Document governance

Use the `doc-governance` skill when requirements, committed scope, architecture boundaries, data contracts, ADRs, validation evidence, or handoff state change.

- Governance chain: requirements → confirmed plan → architecture and ADRs → data spec → consistency review → implementation kickoff → validation and handoff.
- Use stable `CR-*`, `BRK-*`, and `ADR-*` identifiers; do not rely on dates alone.
- Present requirement-versus-plan conflicts and committed-scope changes to the user. Do not silently choose or expand scope.
- Treat a ratified data spec as an implementation constraint until its change is confirmed and cascaded.
- Run the read-only reviewer whose role matches the gate; keep blockers separate from suggestions.
- Hooks are reminders only. Check for changes made through the IDE, shell, merges, or other agents.
<!-- END doc-governance managed block -->
