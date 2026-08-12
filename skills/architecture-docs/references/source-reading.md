# Source Reading Checklist

Before writing docs, inspect:

- existing `README`, `docs/`, `AGENTS.md`, and design notes
- repository root files, Makefiles, Dockerfiles, compose files, CI workflows
- entrypoints such as `cmd/*`, `main.go`, app bootstraps, workers, CLIs
- config structs, config files, and environment loading
- API routers, handlers, protobuf, OpenAPI, Bruno/Postman collections
- background workers, schedulers, queues, and consumers
- storage models, migrations, repositories, and state transitions
- integrations, SDK clients, HTTP clients, message brokers, object storage
- tests, golden files, integration tests, and E2E tools
- logging, metrics, tracing, health checks, and debugging scripts

For each major flow, trace:

```text
input → parser/handler → service/consumer → storage/external call → output/state update
```
