# Testing and Quality Canon

Use ATDD for important business outcomes.

Use TDD for domain behavior and focused implementation.

Test layers:

- Acceptance
- Domain unit
- Application
- Integration
- Contract
- Architecture
- End-to-end
- Performance
- Security
- Resilience

Prefer real integration tests for persistence and infrastructure assumptions.

Use property-based testing for invariants and broad input spaces.

Use mutation testing selectively for high-value domain logic.

Coverage is a signal, not a goal.

A feature is incomplete until behavior, failure modes, security, telemetry, and deployment implications are addressed.
