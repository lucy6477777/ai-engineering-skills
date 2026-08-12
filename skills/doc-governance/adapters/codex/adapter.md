# Codex Adapter

Use the core `doc-governance` skill directly in Codex. The skill and its references contain the protocol; no Claude hook configuration is required.

## Mapping

- Skill trigger: invoke `doc-governance` when requirements, committed scope, architecture, contracts, or implementation readiness change.
- Reviewers: apply the roles in `references/reviewer-protocol.md` as separate read-only review passes when the risk justifies them.
- Project policy: place the concise block in `agents-instructions-snippet.md` into the target repository's project instructions when governance must apply across tasks.
- Automation: treat any future Codex-specific automation as a reminder or verifier. Do not move state or confirmation gates out of the core protocol.

## Operating rules

- Read only the references needed for the current governance state.
- Do not use a reviewer pass to bypass user confirmation.
- Keep requirement, plan, architecture, data-spec, ADR, and handoff paths configurable by repository.
- Preserve the distinction between long-term architecture docs and current-task handoff.
- If subagents are unavailable or inappropriate, run the same reviewer checklist in the main task and label it as a self-review.

No separate installer is included because Codex skill discovery and repository policy are environment-level concerns; keep installation outside the governance protocol.
