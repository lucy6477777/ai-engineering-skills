# Diagnosis Workflow

Use this reference for debugging, production-like failures, CI failures, inconsistent reports, or unexplained behavior.

## Sequence

```text
confirm symptom
→ identify environment and path
→ locate data vs display boundary
→ inspect recent changes
→ compare with known-good baseline
→ form falsifiable hypotheses
→ run the smallest decisive experiment
→ inspect real artifacts
→ state root cause
→ add or propose regression coverage
```

## Rules

- Treat abnormal results as potential defects before rationalizing them.
- Prefer one decisive experiment over many guesses.
- Do not stack unverified root-cause theories.
- If a prior conclusion was wrong, retract it plainly and update the evidence.
- Explain fixes as: symptom, root cause, evidence, changed files, new behavior, verification.
