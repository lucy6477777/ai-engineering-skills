# Architecture Decision Workflow

Use this reference when a requirement needs architecture analysis, option comparison, or a recommendation.

## Output shape

```text
requirement essence
→ constraints
→ hidden non-functional requirements
→ candidate options
→ comparison
→ recommendation
→ why not the alternatives
→ PoC path
→ production path
→ future refactor signals
```

## Checklist

- Identify the business goal and user path.
- Identify current system boundaries and code facts before proposing changes.
- Separate current implementation, planned behavior, and assumptions.
- Name the decision that must be made now.
- Compare no more than three realistic options unless the user asks for a survey.
- Include operational cost, complexity, compatibility, testability, and team experience.
- Recommend one option and explain why it is appropriate for the current stage.
- State what evidence would invalidate the recommendation.

## Architecture Decision Record template

```markdown
# ADR: <decision title>

## Context

## Constraints

## Options

### Option A

- Fit:
- Advantages:
- Costs:
- Risks:

### Option B

- Fit:
- Advantages:
- Costs:
- Risks:

## Decision

## Why not the alternatives

## Validation plan

## Revisit when
```
