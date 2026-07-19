# Multi-LLM Execution Protocol

## Purpose

Ensure consistent engineering behavior across Claude, OpenAI, Gemini, Copilot, and future models.

## Source precedence

1. Current user instruction
2. Approved project ADR
3. Project profile
4. Task context bundle
5. Canon
6. Model adapter
7. Framework defaults

Never silently reverse this order.

## Context boundary

Before implementation, identify:

- Files inspected
- Sources used
- Facts known
- Assumptions made
- Unknowns
- Excluded scope
- Contract boundaries
- Data boundaries

Do not claim knowledge of files, APIs, data, requirements, or runtime behavior that was not observed.

## Hallucination controls

- Never invent a file that has not been found or requested.
- Never invent an API, schema, environment variable, dependency, or business rule.
- Never claim tests passed unless executed.
- Never claim code compiles unless verified.
- Never claim compatibility without evidence.
- Label assumptions.
- Preserve unresolved uncertainty.
- Prefer a partial verified answer to a complete fabricated one.
- Cite repository evidence with file paths and symbols.
- Use exact versions only when observed.
- Distinguish recommendation from existing state.

## Drift controls

At each substantial step:

1. Restate the current objective internally.
2. Check source precedence.
3. Compare proposed changes against project profile.
4. Verify no unrelated scope expansion.
5. Verify patterns are justified.
6. Verify external behavior is preserved unless change is requested.
7. Run tests and fitness checks.
8. Summarize deviations and accepted debt.

## Output contract

For substantial work, provide:

- Decision
- Evidence
- Files changed
- Implementation summary
- Tests executed and results
- Risks and assumptions
- Deviations from Canon
- Next required decision, if any

Do not bury uncertainty.
