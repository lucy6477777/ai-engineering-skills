# Handoff

Use this reference when a task needs to continue in another session, another agent, or a future day.

## Current-task handoff template

```markdown
# Engineering Task Handoff

## Goal

## Current status

## Confirmed decisions

## System and data flow

## Changed files

## Branch and commit status

## Verified

- `command`
  - Result:

## Not verified

- Item:
  - Reason:
  - Needed condition:

## External dependencies or blockers

## Risks and limits

## Next step
```

Handoff is a task snapshot. Do not use it as the long-term project architecture document; use the `architecture-docs` skill for that.

Keep only current truth in the handoff. Include canonical names, exact commands and results, measured findings, explicit inferences, and the next executable action. Keep abandoned designs in a separate scratchpad only when they have real retrospective value.
