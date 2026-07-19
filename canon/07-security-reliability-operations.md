# Security, Reliability, and Operations

Security is a design property.

Reliability is an implementation property.

Operations is part of product design.

Require:

- Trust-boundary validation
- Least privilege
- Resource-level authorization
- Tenant isolation
- Secret management
- Sensitive-data minimization
- Auditability
- Timeouts
- Safe retries
- Backpressure
- Idempotency
- Optimistic concurrency
- Structured logs
- Metrics
- Tracing
- Health/readiness behavior
- Recovery plans
- Runbooks
- Progressive delivery
- Safe migrations

Assume dependencies fail and messages duplicate.

Do not hide eventual consistency.

Expose honest workflow states.
