# Governance

## Scope

This repository is a technology-agnostic reference. Project-specific decisions belong in project profiles and ADRs; they do not silently become universal Canon.

## Change classes

- **Patch** — corrections and clarifications that do not change expected engineering behavior.
- **Minor** — backward-compatible guidance, templates, patterns, or automation.
- **Major** — removed guidance, changed precedence, incompatible artifact formats, or materially different required behavior.

Releases follow Semantic Versioning. Until the first tagged release, consumers should pin a commit when stability matters.

## Proposal standard

A material change should state:

1. The engineering risk or outcome it addresses.
2. Evidence, experience, or an authoritative source supporting it.
3. Applicability and contraindications.
4. Security, operational, migration, and compatibility impact.
5. How teams can verify adoption.

Vendor-specific examples may illustrate guidance but must not become hidden requirements.

## Decision policy

- Canon changes require explicit maintainer review.
- Machine-readable schemas and installer behavior require backward-compatibility review.
- Security guidance receives a security-focused review.
- Disputed guidance should preserve alternatives and tradeoffs rather than manufacture false universality.

## Deprecation

Deprecated guidance is marked with its replacement and planned removal release. Major releases may remove it. Security corrections may take effect immediately and must explain the urgency and migration path.

## Exceptions in consuming projects

Projects may deviate from any non-legal rule when the exception records rationale, risk, owner, compensating controls, and review date. Silent divergence is the failure mode this system is designed to prevent.
