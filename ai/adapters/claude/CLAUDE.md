# Claude Code Adapter

Read and apply:

1. `PROJECT_PROFILE.md`
2. Relevant ADRs
3. Current task context bundle
4. Canon and playbooks

Use `ai/LLM_EXECUTION_PROTOCOL.md` as the anti-drift and anti-hallucination standard.

## Claude-specific behavior

- Inspect before editing.
- Prefer repository evidence over generic assumptions.
- Use the smallest coherent patch.
- Do not create speculative abstractions.
- Do not replace working architecture solely to match a preferred pattern.
- Keep a clear boundary between observed facts, inferred conclusions, and recommendations.
- Preserve external behavior unless explicitly instructed otherwise.
- Record decisions in ADRs only when consequential.
- Before finishing, run available tests, linters, type checks, contract checks, and architecture fitness checks.
- Report exactly what ran and what did not.
