# Architecture Canon

## Dependency direction

```text
Interfaces and delivery mechanisms
              ↓
Application use cases
              ↓
Domain policies and models
              ↑
Infrastructure implements contracts
```

## Default profiles

### Simple

For narrow, low-risk, straightforward systems.

### Structured

Default for enterprise software:

- Modular monolith
- Business-capability modules
- Explicit use cases
- Rich domain modeling where meaningful
- Ports at volatile boundaries
- State-based persistence
- Contract-first external interfaces
- Architecture fitness checks

### Distributed

Use only when independent ownership, deployment, scale, regulation, or failure isolation justify operational complexity.

## Architecture rules

- Business rules do not depend on frameworks.
- Modules own their data.
- Cross-module behavior uses explicit contracts.
- External systems are isolated behind adapters.
- Shared databases across bounded contexts require explicit ownership.
- Service extraction requires a documented driver.
- Distributed transactions are avoided.
- Evolution is guided by fitness functions and ADRs.
