# Deliverable Quality

Use this reference for reports, internal tools, UI, observability, or any feature whose value depends on a human inspecting results.

## Follow the real user path

Verify the complete path that matters:

```text
locate a run or entity
→ understand the summary
→ inspect steps or state changes
→ inspect raw artifacts
→ play, download, or query when applicable
→ compare the displayed result with source data
```

A static table or a green status alone is not completion.

## Make failures diagnosable

Deliver enough evidence to distinguish:

- data was never produced
- transport failed
- consumer failed
- persistence failed
- query or API failed
- presentation or report logic failed

Include useful identifiers, timestamps, counts, states, and artifact locations without exposing secrets.

## Validate the target medium

Render or inspect the result in its actual medium. GitHub Markdown, chat clients, HTML, terminal output, and CI summaries do not behave identically.

Check:

- labels match the actual scenario
- links and artifact paths work
- empty, partial, and failure states are understandable
- units, time zones, sampling windows, and counts are explicit
- summary claims agree with raw evidence

## Separate ownership boundaries

For external systems, state what code owns, what platform or operations owns, what can be verified locally, and what requires CI, cluster, production, credentials, or another team.
