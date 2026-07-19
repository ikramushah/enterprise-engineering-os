# Enterprise Platform Operating Model

The platform exists to make the safest path the easiest path. It provides reusable capabilities and evidence while product teams retain ownership of customer outcomes and production behavior.

## Operating principles

- Offer paved roads, not a mandatory internal framework for every problem.
- Automate controls where consistency matters; preserve explicit exceptions where judgment matters.
- Treat the platform as a product with users, outcomes, telemetry, support, and a roadmap.
- Separate policy from implementation so teams can meet an outcome through an approved alternative.
- Prefer self-service workflows with fast feedback over ticket-driven gates.
- Measure adoption and outcomes, not the number of platform components deployed.

## Responsibility model

| Concern | Platform team | Product team | SRE/QE/Security enablement |
|---|---|---|---|
| Build and delivery | Reusable pipelines and provenance | Application-specific build and release ownership | Policy, assurance, and coaching |
| Runtime | Supported deployment patterns | Service operation and on-call ownership | Reliability standards and incident learning |
| Quality | Test infrastructure and evidence collection | Behavior, integration, and risk coverage | Test strategy and systemic quality analysis |
| Security | Secure defaults and automated controls | Threats, data, authorization, remediation | Security policy and specialist review |
| LLM use | Controlled execution substrate | Task definition and result ownership | Evaluation, audit, and risk thresholds |

Shared responsibility must never mean unclear responsibility.

## Minimum viable paved road

A supported service path provides:

1. A version-controlled project template and ownership metadata.
2. Reproducible builds with pinned dependencies and artifact provenance.
3. Automated unit, integration, contract, security, and policy checks.
4. Ephemeral or isolated test environments where justified.
5. Declarative infrastructure and reviewed configuration changes.
6. Progressive delivery, health verification, and rollback.
7. Standard logs, metrics, traces, dashboards, and service-level indicators.
8. Secret management, identity, least privilege, and audit trails.
9. Runbooks, incident integration, backup, and restore evidence.
10. Cost, capacity, lifecycle, and decommissioning visibility.

## Readiness levels

| Level | Meaning | Required evidence |
|---|---|---|
| 0 — Ad hoc | Hero-driven and manually reconstructed | Known owners and immediate risks recorded |
| 1 — Repeatable | Documented path with inconsistent automation | Build, test, deploy, rollback, and support procedures |
| 2 — Controlled | Versioned pipelines and required gates | Traceable artifact, policy results, runtime telemetry, access controls |
| 3 — Self-service | Product teams safely operate without routine tickets | Paved-road templates, progressive delivery, SLOs, recovery proof |
| 4 — Adaptive | The platform improves from measured outcomes | DORA/reliability/quality trends, user research, automated conformance, incident learning |

A platform is enterprise-ready at Level 3 for its declared service tier. Level 4 is an optimization target, not a launch prerequisite.

## Required scorecard dimensions

- Developer lead time and onboarding time.
- Deployment frequency, change lead time, change failure rate, and recovery time.
- SLO attainment, error-budget consumption, alert quality, and restore success.
- Escaped defects, flaky tests, test duration, and risk coverage.
- Vulnerability remediation, provenance coverage, and policy exceptions.
- Platform adoption, abandonment, support load, satisfaction, and unit cost.
- LLM task success, verification failure, unsafe-action prevention, and human rework.

Metrics must be interpreted together. Optimizing deployment frequency while reliability or developer load degrades is not success.

## Platform-ready decision

Use `templates/PLATFORM_READINESS.md`. Readiness requires evidence for the service tier, explicit owners, an exception process, and a feedback loop. A catalog of tools without a supported end-to-end path is not a platform.
