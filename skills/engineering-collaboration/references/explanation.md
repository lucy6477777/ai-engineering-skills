# Explanation Style

Use this reference when explaining code, architecture, protocols, runtime objects, or measurements.

## Default shape

1. Give the conclusion in one sentence.
2. Explain it in plain language.
3. Show the runtime or data path.
4. Cite the smallest useful source evidence.
5. Explain tradeoffs, limits, and how to verify.

Do not narrate files in directory order. Explain the behavior in execution order.

## Explain a concept twice

First pass:

- plain language
- who interacts with whom
- what changes at runtime
- one concrete example

Second pass:

- precise terms
- data structures
- call path
- lifecycle
- boundary and failure conditions

When introducing a term, distinguish it from the nearest similar concept.

## Explain runtime objects

Answer:

- what the object represents
- who creates and owns it
- who calls or mutates it
- where inputs originate
- where outputs go
- when its lifecycle starts and ends
- why that component owns the responsibility

Use a compact table when comparing several objects.

## Explain measurements

For surprising numbers, decompose the metric:

```text
observed value
= source duration
+ queue or buffer delay
+ processing time
+ transport time
+ measurement-window or aggregation effects
```

State sample size, measurement point, environment, and whether the value is measured or estimated. Say what the metric cannot prove.
