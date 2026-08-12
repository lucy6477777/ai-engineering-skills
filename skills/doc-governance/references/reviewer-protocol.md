# Reviewer Protocol

Reviewer roles are tool-independent. They can be implemented as Claude Code agents, Codex subagents, manual checklists, or ordinary AI prompts.

## plan-reviewer

Input:

- PRD or requirement diff
- plan
- relevant architecture notes

Output:

- missing requirement coverage
- unclear scope
- unconfirmed decisions
- risky sequencing
- acceptance criteria gaps
- progress-reconciliation gaps, including superseded and in-progress work
- recommendation: pass, pass with suggestions, or block

## doc-consistency-reviewer

Input:

- PRD
- plan
- architecture
- data spec
- ADRs

Output:

- contradictions
- stale references
- missing change IDs
- current/planned confusion
- contract drift
- missing two-way mappings between breaking contracts and plan tasks
- recommendation: consistent or issues found, with user-decision items separated

## implementation-kickoff-reviewer

Input:

- confirmed plan
- architecture
- data spec
- open risks
- target code area

Output:

- whether implementation can start
- files or modules likely affected
- contracts that must not be violated
- validation expected before handoff
- treatment of partial, dropped, or superseded code
- rollback or recovery gaps
- recommendation: pass, pass with suggestions, or block

## architecture-decision-reviewer

Input:

- requirement
- current architecture facts
- candidate options

Output:

- option comparison
- recommended decision
- rejected alternatives and costs
- PoC vs production boundary
- revisit signals

## Reviewer rules

- Read the named source documents before concluding.
- Remain read-only.
- Identify missing input instead of inventing it.
- Tie each blocker to a document, task, contract, module, or decision.
- Separate blockers from non-blocking suggestions.
- Do not use prestige language as evidence; explain the concrete engineering reason.
