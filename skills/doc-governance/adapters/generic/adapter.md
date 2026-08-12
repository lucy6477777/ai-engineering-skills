# Generic Adapter

Use this adapter in chat tools, IDE assistants, or manual workflows that cannot install skills, hooks, or reviewer agents.

## Minimum context

Provide:

1. `SKILL.md`
2. the one reference matching the current state
3. paths or contents for the affected project documents
4. the current change ID and confirmed decisions

Avoid pasting every reference into every conversation.

## Manual sequence

```text
identify the change
→ classify it and assign a stable ID
→ map downstream impact
→ draft and confirm plan scope
→ sync architecture, ADRs, and contracts
→ run a consistency checklist
→ reconcile code and run kickoff checklist
→ implement and hand off evidence
```

Use the reviewer definitions in `references/reviewer-protocol.md` as prompt contracts. Require read-only output, explicit missing inputs, blockers separated from suggestions, and links back to document sections or IDs.

## Limitation

Without automation, stale state is easier to miss. Put the current governance state and pending gate visibly in the plan or handoff, and verify it at the start of each new conversation.
