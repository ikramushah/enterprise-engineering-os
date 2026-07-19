# Enterprise Engineering OS

A technology-agnostic, multi-LLM reference architecture and implementation system for building, reviewing, and evolving world-class enterprise software.

The goal is not to copy the organizational scale of a large technology company. The goal is to make its most valuable engineering habits repeatable: explicit decisions, narrow interfaces, automated evidence, secure defaults, operational ownership, and fast feedback.

This repository is not a single prompt. It is a versioned engineering operating system with:

- A canonical source of truth
- Macro-to-micro engineering guidance
- Architecture and implementation playbooks
- Quality and security gates
- Model-specific adapters
- Context-boundary controls
- Anti-drift and anti-hallucination rules
- Project overlays
- Review and realignment workflows
- Executable validation scripts
- CI checks
- SRE, DevOps/platform, and quality-engineering operating models
- Deterministic LLM control and evaluation guidance

## Core idea

```text
Canonical Engineering Knowledge
            ↓
Project Profile and Decisions
            ↓
Task Context Bundle
            ↓
Model-Specific Adapter
            ↓
Implementation
            ↓
Automated and Human Review
            ↓
Progressive Delivery and Runtime Evidence
```

The Canon remains model-independent.

Claude, OpenAI, Gemini, GitHub Copilot, and future tools consume adapters generated from the same source.

## Default project architecture

Use a Structured modular monolith unless evidence supports a simpler or distributed model:

```text
Interface
    ↓
Application command/query
    ↓
Domain model or read model
    ↓
Repository or external port
    ↓
Infrastructure adapter
```

State-based persistence is the default. Add CQRS, domain events, outbox, event sourcing, sagas, or microservices only when the domain and operational evidence justify them.

## Repository layout

```text
canon/          Permanent engineering principles
playbooks/      Decision and implementation guidance
patterns/       Pattern catalog with applicability and failure modes
quality/        Testing, security, reliability, and review standards
sre/            Reliability objectives, error budgets, incidents, and capacity
devops/         Platform engineering, delivery, environments, and supply chain
qe/             Quality engineering strategy, test architecture, and release evidence
ai/             LLM execution rules and model adapters
templates/      Project and feature artifacts
schemas/        Machine-readable manifests
scripts/        Bundle generation and validation
.github/        CI enforcement
examples/       Example project overlays and task bundles
```

## Quick start

Choose the path that matches your situation:

| Situation | Start here | Primary outcome |
|---|---|---|
| New system | [`playbooks/new-project.md`](playbooks/new-project.md) | A walking skeleton with explicit boundaries and production controls |
| Existing system | [`playbooks/existing-project-realignment.md`](playbooks/existing-project-realignment.md) | A risk-ranked, incremental improvement plan |
| Feature delivery | [`playbooks/feature-delivery.md`](playbooks/feature-delivery.md) | A verified vertical slice |
| Production review | [`quality/production-readiness.md`](quality/production-readiness.md) | Evidence-based go/no-go decision |
| AI-assisted work | [`ai/LLM_EXECUTION_PROTOCOL.md`](ai/LLM_EXECUTION_PROTOCOL.md) | Bounded, auditable model execution |
| Platform readiness | [`PLATFORM_OPERATING_MODEL.md`](PLATFORM_OPERATING_MODEL.md) | A measurable SRE/DevOps/QE/LLM operating model |

For a complete adoption sequence, use the [`ADOPTION_GUIDE.md`](ADOPTION_GUIDE.md).

### 1. Validate the Canon

```bash
python scripts/validate_canon.py
```

### 2. Create a project overlay

Copy:

```text
templates/PROJECT_PROFILE.md
templates/CONTEXT_MANIFEST.yaml
```

into the target project.

### 3. Build a Claude context bundle

```bash
python scripts/build_context_bundle.py \
  --model claude \
  --project-profile examples/project-profile.example.md \
  --task examples/task.example.md \
  --output dist/CLAUDE_TASK_CONTEXT.md
```

### 4. Use with Claude Code

Place the generated adapter or root `ai/adapters/claude/CLAUDE.md` in the project root, then instruct Claude Code:

> Read CLAUDE.md and the generated task context bundle. Follow source precedence exactly. Do not invent requirements, APIs, files, or business rules. When evidence is missing, record an assumption or unresolved question rather than fabricating certainty.

## Source precedence

All models must resolve conflicting guidance in this order:

1. Current user instruction
2. Project-specific decision or ADR
3. Project profile
4. Task context bundle
5. Canonical engineering rules
6. Model adapter
7. Tool or framework defaults

A lower-precedence source must never silently override a higher-precedence source.

## Maturity goal

This repository aims for FAANG-level engineering discipline without forcing FAANG-scale complexity.

World-class software is not defined by microservices, Kubernetes, event sourcing, or large teams. It is defined by correctness, clarity, reliability, security, operability, measured performance, safe evolution, and disciplined decision-making.

## What this repository does not do

- Replace engineering judgment, threat modeling, or regulatory advice.
- Mandate a language, cloud, framework, topology, or delivery platform.
- Treat every control as equally important for every system.
- Make “FAANG-level” synonymous with distributed-system complexity.

Apply controls in proportion to business criticality and document exceptions with an owner and review date.

## Deterministic LLM engineering

LLM output is probabilistic; the engineering workflow around it does not need to be. This repository uses versioned inputs, bounded context, explicit allowed actions, schema-constrained artifacts, reproducible commands, independent verification, and traceable evidence to turn model proposals into deterministic delivery decisions. See [`ai/DETERMINISTIC_ENGINEERING.md`](ai/DETERMINISTIC_ENGINEERING.md).

## Governance and releases

The Canon is stable guidance; playbooks and templates are operational guidance. Material changes to either should explain their migration impact. See [`GOVERNANCE.md`](GOVERNANCE.md) for change policy, decision ownership, and versioning.

## Contributing

Contributions should improve a concrete engineering outcome, include evidence or rationale, and avoid vendor-specific mandates in the Canon. See [`CONTRIBUTING.md`](CONTRIBUTING.md).


## Security layer

The repository includes a dedicated security body of guidance under `security/`:

- Enterprise security principles
- Threat modeling
- Authentication and authorization
- Data protection and privacy
- Secrets and configuration
- Secure coding checklist
- Supply-chain security
- Security logging and incident response
- AI/LLM security
- Security review template
- Baseline secret scanning workflow

Run:

```bash
python scripts/security_baseline_check.py
```

This baseline scanner is intentionally simple and should supplement, not replace, professional secret scanning, dependency scanning, SAST, DAST, container scanning, and cloud security controls.
