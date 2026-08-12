# Implementation Style

Use this reference when modifying code or proposing implementation details.

## General rules

- Use existing project naming and concepts.
- Confirm field sources before designing new structures.
- Prefer reuse over new abstraction.
- Add the smallest new capability surface that solves the problem.
- Keep default local behavior stable.
- Avoid unrelated cleanup, formatting, renaming, or refactoring.
- Every new abstraction must close a specific capability gap.

## Data and protocol changes

Before changing a protocol, identify:

- producer
- consumer
- storage owner
- final observable artifact
- canonical field name
- code source of each field
- field lifecycle
- missing/error behavior
- compatibility requirements

For cross-component changes, check the full loop:

```text
producer → wire contract → consumer → persistence → query/report/UI → tests
```

Prefer contract tests that use real serialized producer output and feed it to consumer parsing logic.

## High-frequency or concurrent paths

Before adding work to callbacks, streams, consumers, or workers, consider:

- event frequency
- expected throughput
- message size
- batching window
- ordering
- backpressure
- retry and idempotency
- close order
- EOS semantics
- resource cleanup

Do not default to blocking network calls inside high-frequency callbacks.
