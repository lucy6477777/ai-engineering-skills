# Writing Style

Good architecture docs include:

- code location
- responsibility
- runtime relationship
- important constraints
- current status
- known unsupported behavior

Prefer statements like:

- `cmd/service/main.go` wires config, storage, API server, and consumers.
- `internal/consumer` owns async job consumption and updates task state through storage abstractions.
- The API layer should not perform long-running work inline.

Avoid statements like:

- This package contains functions.
- The service is modular and scalable.
- The system processes requests efficiently.

Use explicit status labels:

- Current implementation
- Planned
- Deprecated
- Compatibility boundary
- Known risk
- Needs verification
