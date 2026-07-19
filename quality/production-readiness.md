# Production Readiness Review

Use this review before first production launch and after material changes to data, dependencies, traffic, security boundaries, or recovery behavior. Evidence is required; a checked box without a link, command result, dashboard, test, or owner is not evidence.

## Decision record

- System/change:
- Review date:
- Engineering owner:
- Business owner:
- Risk tier:
- Decision: Go / Conditional go / No-go
- Conditions and expiry:

## Outcome and ownership

- The customer or business outcome and success measure are explicit.
- Runtime, security, data, and incident ownership are named.
- Dependencies and escalation paths are documented.
- Support and decommissioning expectations are known.

## Correctness and data

- Critical invariants have automated tests and database enforcement where appropriate.
- Transaction, concurrency, idempotency, ordering, and duplicate-delivery behavior are explicit.
- Schema changes are backward compatible across the deployment window.
- Migration, verification, rollback, retention, and deletion behavior are rehearsed or proven.

## Security and privacy

- Data is classified and minimized.
- Trust boundaries and abuse cases are threat modeled.
- Authentication and resource-level authorization are tested.
- Tenant isolation, secrets, dependency provenance, logging, retention, and incident controls are reviewed.
- Findings have severity, owner, due date, and documented residual risk.

## Reliability and capacity

- Availability, latency, throughput, RTO, and RPO targets reflect business needs.
- Timeouts, retry budgets, backpressure, load shedding, and degraded modes are intentional.
- Capacity estimates include peak behavior and a measured safety margin.
- Critical dependency and regional or zonal failure behavior is understood.
- Restore and disaster-recovery evidence meets the stated objectives.

## Observability and operations

- Service-level indicators measure user-visible outcomes.
- Logs, metrics, traces, and audit records have bounded cardinality and exclude sensitive data.
- Alerts are actionable, owned, severity-aligned, and linked to runbooks.
- Health and readiness checks reflect the ability to serve, not merely process liveness.
- On-call responders can diagnose, mitigate, roll back, and communicate.

## Delivery and change safety

- Builds are reproducible and artifacts are immutable and traceable to source.
- Required tests, static analysis, dependency checks, and policy checks are automated.
- Deployment supports progressive exposure, fast rollback, and safe configuration changes.
- Feature flags have ownership, safe defaults, telemetry, and removal dates.
- Roll-forward and rollback account for schema and event compatibility.

## LLM-assisted change controls

- The task contract, source revision, context boundary, permissions, and required checks are recorded.
- Model output is treated as a proposal and accepted through independent evidence.
- Sensitive context, prompt injection, tool permissions, and externally visible actions have explicit controls.
- Model, prompt, tool, or policy changes are evaluated against representative regression and adversarial cases.

## Cost and sustainability

- Material infrastructure and vendor costs have budgets and alerts.
- Scaling assumptions and expensive failure modes are tested.
- Operational toil, accessibility, and environmental or organizational constraints are considered.

## Evidence table

| Area | Evidence | Status | Owner | Follow-up date |
|---|---|---|---|---|
| Outcome |  |  |  |  |
| Correctness/data |  |  |  |  |
| Security/privacy |  |  |  |  |
| Reliability/capacity |  |  |  |  |
| Observability/operations |  |  |  |  |
| Delivery/change safety |  |  |  |  |
| LLM-assisted change |  |  |  |  |
| Cost/sustainability |  |  |  |  |

## Decision rule

Do not launch with an unowned critical risk, an untested irreversible migration, unknown authorization behavior, or recovery objectives that cannot be met. Conditional launch decisions require a named risk owner, compensating control, due date, and explicit business acceptance.
