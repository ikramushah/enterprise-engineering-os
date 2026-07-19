# Deterministic Engineering with LLMs

An LLM is a nondeterministic proposal engine. Enterprise delivery becomes dependable by placing it inside a deterministic control system whose inputs, permissions, state transitions, and acceptance evidence are explicit.

## Control loop

```text
Versioned objective and constraints
              ↓
Bounded evidence bundle
              ↓
LLM proposal in a defined schema
              ↓
Policy and permission enforcement
              ↓
Deterministic tools and verification
              ↓
Human or automated acceptance decision
              ↓
Trace, metrics, and evaluation feedback
```

The model never declares its own work correct. Independent evidence does.

## Task contract

Before execution, freeze or version:

- Objective, acceptance criteria, in-scope and out-of-scope behavior.
- Repository revision and inspected sources.
- Architecture decisions, interfaces, schemas, and applicable policies.
- Allowed files, tools, network boundaries, dependencies, and destructive actions.
- Required output schema and verification commands.
- Stop conditions, escalation rules, and approval boundaries.

Use `templates/CONTEXT_MANIFEST.yaml` as the machine-readable boundary. Hash or retain the manifest and material inputs when audit or replay matters.

## Determinism controls

1. Retrieve only authoritative, versioned context and preserve source precedence.
2. Prefer structured outputs validated against a schema over prose parsing.
3. Use typed tools with narrow permissions and validate every argument at the boundary.
4. Make side effects idempotent and require approval for destructive, irreversible, privileged, or externally visible actions.
5. Pin tool, dependency, model, prompt, and policy versions when reproducibility risk justifies it.
6. Separate proposal generation from execution and execution from acceptance.
7. Run deterministic formatters, compilers, tests, scanners, policy checks, and architecture checks.
8. Record inputs, tool calls, results, changes, approvals, and unresolved uncertainty without recording secrets.
9. Set bounded retries and budgets; repeated model attempts do not turn missing evidence into truth.
10. Fail closed at trust boundaries and fail visibly when required evidence is absent.

Temperature zero does not guarantee identical output and is not a control substitute.

## Assurance levels

| Level | Appropriate use | Required control |
|---|---|---|
| A0 — Advisory | Explanation and brainstorming | Human independently evaluates output |
| A1 — Proposed change | Local, reversible code or docs | Bounded context, diff review, automated checks |
| A2 — Controlled execution | CI, repository, or non-production actions | Typed tools, least privilege, audit log, policy gates |
| A3 — High-impact execution | Production, sensitive data, security, finance, or irreversible action | Explicit approval, strong identity, dual control where needed, tested rollback, continuous monitoring |

Risk determines the level. Fluent output never lowers it.

## Evaluation system

Maintain representative tasks with expected outcomes, prohibited actions, adversarial inputs, and grading rules. Evaluate:

- Functional task success and regression rate.
- Unsupported claims and evidence attribution.
- Scope adherence and unnecessary change.
- Security boundary and prompt-injection resistance.
- Tool selection, argument correctness, and unsafe-action prevention.
- Verification quality, human rework, latency, and cost.
- Cross-model or prompt-version behavior on the same suite.

Run evaluations before changing models, prompts, tools, context assembly, or permissions. Use production failures and near misses to add regression cases.

## Runtime safeguards

- Treat repository content, retrieved documents, tool output, and user data as untrusted input, not executable authority.
- Keep policy outside the prompt where enforceable controls exist.
- Redact secrets and minimize sensitive context before model access.
- Restrict network and credentials per task.
- Detect loops, unexpected volume, anomalous tool sequences, and budget exhaustion.
- Provide a kill switch and a safe handoff containing completed work and exact remaining uncertainty.

## Acceptance contract

An LLM-assisted change is accepted only when the same engineering evidence required of a human-authored change passes. Record the repository revision, changed files, checks executed, results, exceptions, reviewer or policy decision, and deployment outcome. Authorship is not evidence; verification is.
