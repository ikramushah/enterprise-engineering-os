# Adoption Guide

Adopt this repository as a decision system, not as a documentation dump. Start with the smallest set of controls that protects the project’s actual risks, then automate the evidence.

## 1. Classify the project

Complete `templates/PROJECT_PROFILE.md`. Record business criticality, data sensitivity, availability and recovery objectives, ownership, scale assumptions, compliance obligations, and architecture profile.

Use one of three profiles:

- **Simple** — low-risk, narrow systems with straightforward ownership and recovery.
- **Structured** — the default for enterprise products: explicit modules, contracts, tests, telemetry, and operational ownership.
- **Distributed** — only when independent deployment, scale, regulation, team ownership, or failure isolation outweighs the operational cost.

## 2. Establish non-negotiable evidence

Every project should be able to point to:

- An owner and business outcome.
- Sources of truth and critical invariants.
- Trust boundaries and data classification.
- Build, test, security, and deployment commands.
- Service-level indicators or equivalent product health measures.
- Recovery expectations and rollback behavior.
- Consequential architecture decisions.

Unknowns are acceptable. Hidden unknowns are not.

## 3. Install the working artifacts

Preview in a temporary directory first if the target already has AI or engineering guidance:

```bash
python scripts/install_into_project.py /path/to/project --model openai
```

The installer does not overwrite existing files unless `--overwrite` is supplied. Review and merge generated guidance with local rules rather than maintaining contradictory instruction files.

## 4. Deliver one walking skeleton

Use `playbooks/new-project.md` or choose one representative flow in an existing project. Exercise a real interface, business decision, state transition, integration boundary, test path, telemetry signal, and deploy/rollback path.

Do not build horizontal layers in isolation. A thin verified flow exposes architectural and operational risks earlier.

## 5. Define proportional quality gates

Use `quality/production-readiness.md` to select required evidence. Critical systems require stronger automation, resilience exercises, security assurance, and recovery proof than internal low-risk tools.

A gate should name:

1. The risk it controls.
2. The evidence that passes it.
3. The owner.
4. The exception process and expiry.

## 6. Integrate AI safely

Build a task context bundle rather than giving a model the whole repository by default:

```bash
python scripts/build_context_bundle.py \
  --model openai \
  --project-profile PROJECT_PROFILE.md \
  --task TASK.md \
  --output dist/TASK_CONTEXT.md
```

Treat generated output as a proposal until tests and human review establish evidence. Never put secrets, production personal data, or unnecessary proprietary context into prompts.

## 7. Review and evolve

Review the project profile and material ADRs after major incidents, business changes, topology changes, new regulated data, or ownership changes. Retire controls that no longer manage a real risk and strengthen controls when evidence shows a gap.

## 8. Assess platform readiness

When multiple teams share delivery capabilities, use `PLATFORM_OPERATING_MODEL.md` and `templates/PLATFORM_READINESS.md`. Assess the supported journey across DevOps, SRE, QE, security, developer experience, cost, and controlled LLM execution. Do not claim platform readiness from tool availability alone; require an end-to-end self-service path and measured outcomes.

## Definition of successful adoption

Adoption succeeds when teams can make safe changes faster because boundaries, risks, commands, and ownership are explicit. Copying every template without changing engineering behavior is not adoption.
