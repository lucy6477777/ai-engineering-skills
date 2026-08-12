# Testing and Validation

Use this reference when planning or reporting verification.

## Layers

Run validation proportional to risk:

1. formatting and static checks
2. precise unit tests
3. related package tests
4. race or concurrency checks
5. contract tests
6. integration tests
7. smoke E2E
8. full-scale E2E
9. CI-equivalent lint and tests
10. real-environment validation

Say which layer was run and what it can or cannot prove.

## Validate behavior, not only green status

Inspect relevant concrete artifacts such as:

- exact serialized keys, types, headers, and payloads
- files, objects, database rows, or messages
- counts, lengths, timestamps, duration, or signal energy
- state before and after transitions
- cleanup, end-of-stream, reconnect, and reopen behavior
- dynamic configuration changes
- concurrency and failure paths
- diagnostic output needed when the check fails

For a bug fix, prefer a regression case derived from the real failure and compare against a known-good baseline.

## Smoke vs full

- Smoke: quick, small, confirms the path is alive.
- Full: representative settings and enough samples to support a conclusion.

Report sample size, scope, and limitations.

## CI-equivalent checks

Before reporting local readiness:

- read project workflows, Makefiles, and repository scripts
- use the same tool versions, flags, and scope when practical
- rerun the relevant lint after fixing lint findings
- run `git diff --check`
- inspect untracked files and staged scope for scratch files or secrets

Do not equate a workflow warning with a required merge check; identify the actual branch-protection or required-check boundary when it matters.

## External systems

Verify each stage independently:

```text
data produced
→ entered transport
→ consumed
→ persisted
→ queryable
→ displayed or reported correctly
```

Distinguish host addresses, container-network addresses, cluster addresses, write endpoints, query endpoints, and admin endpoints.

Commands handed to the user must be copyable: declare required environment variables, keep comments outside command blocks, avoid fake unresolved placeholders, and never print secrets.
