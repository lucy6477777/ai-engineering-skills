# Doc Structure Pattern

## README as index

Keep `docs/README.md` short. It should map the docs set:

| Document | Purpose |
| --- | --- |
| `01-overview.md` | Service purpose, architecture layers, repo map |
| `02-runtime.md` | Startup path, config loading, process dependencies |
| `03-api.md` | HTTP/gRPC/API boundaries and request parsing |
| `04-core-flows.md` | Main business flows from input to output |
| `05-storage-model.md` | DB models, storage abstractions, state transitions |
| `06-integrations.md` | Queues, external services, SDKs, third-party APIs |
| `07-engineering.md` | Errors, retries, concurrency, idempotency, tests |
| `08-observability.md` | Logs, metrics, traces, debugging playbooks |

## Numbered docs

Use numbered docs when there is a natural reading order:

- overview first
- runtime, API, and data flow next
- engineering and observability after

Avoid dumping everything into README, writing docs by file tree only, or writing abstract architecture without code paths.
