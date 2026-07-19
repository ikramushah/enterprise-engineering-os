# AI and LLM Security

Apply when software uses external or internal models.

## Treat model input and output as untrusted

- Validate structured outputs.
- Do not execute generated code or commands automatically without controls.
- Do not trust model-generated URLs, SQL, policies, or security decisions.
- Do not send secrets or unnecessary sensitive data to models.
- Separate system instructions from untrusted content.
- Defend against prompt injection.
- Restrict tools and data access.
- Apply least privilege to model agents.
- Require confirmation for destructive or high-impact actions.
- Log model actions safely.
- Preserve provenance for generated artifacts.
- Evaluate hallucination and drift risk.
- Use deterministic validators around probabilistic outputs.

## Retrieval and context

- Enforce document-level access control before retrieval.
- Prevent cross-tenant retrieval.
- Validate citations and source provenance.
- Limit context to relevant evidence.
- Mark untrusted retrieved instructions as data, not authority.
- Do not allow retrieved content to override system or project policy.

## Agentic workflows

- Use explicit allowlists.
- Limit tool scope.
- Limit iteration and cost.
- Add timeouts.
- Add approval gates.
- Make operations idempotent where possible.
- Maintain rollback or compensation.
- Record exact actions taken.
