# Site Reliability Engineering Operating Model

SRE applies software engineering to reliability. Its purpose is to make user-visible reliability intentional, measurable, and economically proportionate.

## Service reliability contract

Every production service records:

- Owner, users, critical journeys, dependencies, and service tier.
- Service-level indicators based on user outcomes.
- Service-level objectives and measurement windows.
- Error-budget policy and decision authority.
- Availability, latency, correctness, freshness, durability, RTO, and RPO targets as applicable.
- On-call, escalation, incident, communication, and post-incident expectations.

## Error-budget policy

Error budgets balance reliability and delivery. When consumption threatens the objective, owners reduce risk through actions such as slowing releases, addressing toil, improving tests, limiting traffic, or removing a failure mode. The policy must define thresholds and decision rights before pressure arrives.

Never use an SLO as a performance-review weapon. That creates incentives to weaken measurement.

## Reliability engineering controls

- Timeout budgets propagate across calls.
- Retries are bounded, jittered, and limited to safe operations.
- Idempotency and deduplication cover repeated commands and messages.
- Load shedding, backpressure, concurrency limits, and degraded modes protect critical work.
- Dependency failures are isolated with bulkheads or equivalent boundaries.
- Capacity models include peak demand, growth, recovery load, and safety margin.
- Backups are monitored; restores are exercised against stated objectives.
- Resilience tests target credible failure modes and have abort conditions.

## Observability and alerting

Telemetry should answer: are users succeeding, what changed, where is time spent, which dependency is failing, and what is the blast radius?

Page only for an urgent, actionable condition that threatens an objective. Prefer symptom-based alerts, deduplicate related signals, attach ownership and runbooks, and review noisy or unused alerts.

## Incident management

Use explicit incident command, operations, communications, and subject-matter roles for significant events. Preserve a timeline and decisions. Prioritize mitigation, then diagnosis. Post-incident reviews are blameless but accountable: they identify systemic contributors, owned actions, and evidence that risk was reduced.

## Toil and learning

Measure repetitive, manual, automatable operational work. Allocate capacity to remove the highest-risk toil. Feed incidents, near misses, capacity events, and support patterns back into platform capabilities and product design.
