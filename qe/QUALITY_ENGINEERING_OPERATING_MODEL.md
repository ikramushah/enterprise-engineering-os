# Quality Engineering Operating Model

Quality engineering builds confidence continuously across discovery, design, implementation, delivery, and operation. It is a shared system capability, not a test phase or a single team’s responsibility.

## Quality strategy

For each product or material change, identify:

- User outcomes and unacceptable failures.
- Critical business, security, data, accessibility, and reliability risks.
- Invariants, contracts, state transitions, and failure behavior.
- The cheapest evidence that can detect each important risk early.
- Production signals that confirm or disprove pre-production assumptions.

## Test architecture

- Acceptance tests protect consequential user outcomes.
- Domain and component tests provide fast deterministic feedback.
- Integration tests use real infrastructure for assumptions mocks cannot prove.
- Consumer/provider contract tests protect independently evolving interfaces.
- End-to-end tests cover a small number of critical journeys.
- Property, mutation, fuzz, security, performance, accessibility, and resilience testing are selected by risk.
- Production verification uses synthetic monitoring, canaries, telemetry, and controlled experiments.

Avoid duplicating identical assertions at every layer. Each test should have a clear risk, owner, diagnostic value, and maintenance cost.

## Test determinism

Control time, randomness, locale, concurrency, identity, and external dependencies. Seed generated tests and preserve failing seeds. Isolate test data and make setup explicit. Quarantine is temporary containment: every quarantined test needs an owner, reason, and expiry.

Track flaky-test rate, rerun dependence, false positives, duration, and failure diagnosis time. A green build obtained through retries without root-cause evidence is not reliable evidence.

## Quality gates

Gates should combine change risk with evidence. Low-risk documentation changes should not pay the same cost as authorization, payment, schema, or distributed-workflow changes. Critical findings cannot be waived without an accountable owner, compensating controls, expiry, and business risk acceptance.

## Quality intelligence

Connect escaped defects, incidents, support requests, code hotspots, test results, and change history. Use trends to improve prevention and detection. Do not reduce quality to coverage percentage or defect counts; both are easy to game and weak without context.

## QE enablement

Quality engineers help teams design testable systems, build reusable test infrastructure, model risk, improve observability, analyze systemic failures, and evolve release evidence. Product teams remain responsible for the quality of what they operate.
