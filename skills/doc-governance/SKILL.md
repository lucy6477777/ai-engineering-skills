---
name: doc-governance
description: Tool-agnostic document governance for AI-assisted projects. Use when PRD, plan, architecture, data-spec, ADR, validation, or handoff documents must stay consistent; when requirements change and downstream docs need cascade review; when checking whether implementation may start; or when adapting the workflow to Claude Code, Codex, Cursor, or generic chat tools.
---

# Doc Governance

Use this skill to manage project documents as a state machine. Keep the core governance rules tool-agnostic; treat Claude Code hooks, agents, and settings as optional adapters.

## Core idea

Governance is not the automation. Governance is the protocol:

```text
requirement changes
→ downstream impact analysis
→ plan confirmation
→ architecture decision sync
→ data contract sync
→ consistency review
→ implementation kickoff review
→ validated handoff
```

## Document chain

Default chain:

- PRD: user goals, requirements, non-goals, constraints.
- Plan: task decomposition, phases, acceptance criteria, current work state.
- Architecture: system boundaries, module responsibilities, runtime flows, decisions.
- Data spec: API, message, storage, and report contracts used by implementation.
- ADR: important architecture decisions and tradeoffs.
- Validation/handoff: proof and continuation state.

Projects may rename these docs, but the roles must remain clear.

## Required gates

- A PRD or requirement change must trigger downstream impact analysis.
- Plan changes that affect committed scope must be confirmed before implementation.
- Architecture changes must identify affected modules, contracts, compatibility, and rollout.
- Data-spec changes must identify producer, consumer, field owner, lifecycle, and validation.
- Implementation kickoff requires current docs to agree on scope, contracts, and known risks.
- Uncertainty must be marked; do not silently convert assumptions into facts.

## Reference routing

- `references/governance-model.md`: document roles, state model, and tool-agnostic responsibilities.
- `references/cascade-workflow.md`: PRD-to-downstream cascade workflow and confirmation gates.
- `references/document-contracts.md`: required contents and stable change identifiers.
- `references/document-templates.md`: portable starting templates for the governance document set.
- `references/reviewer-protocol.md`: reviewer roles independent of specific agent tools.
- `references/architecture-decision-gate.md`: architecture option comparison before committed implementation.
- `adapters/claude-code/adapter.md`: optional Claude Code agents, hooks, settings, and installer.
- `adapters/codex/adapter.md`: Codex usage and optional project-instruction snippet.
- `adapters/generic/adapter.md`: prompt-only or manual usage without tool automation.

## Tool-adapter rule

Do not put tool-specific concepts such as `PostToolUse`, `.claude/settings.json`, `.claude/agents`, `/workflow`, or `/loop` into the core governance model. Put them under `adapters/<tool>/`.
