# Contributing

Contributions are welcome when they make engineering decisions clearer, safer, or more verifiable.

## Before proposing a change

- Search for existing or conflicting guidance.
- Decide whether the change belongs in stable Canon, an operational playbook, a pattern, a template, or model-specific adapter.
- Keep the Canon technology-agnostic and proportional to risk.
- Include applicability, tradeoffs, and failure modes for patterns or architectural advice.
- Do not include secrets, proprietary production data, or copied material without a compatible license.

## Validate locally

```bash
python scripts/validate_canon.py
python scripts/security_baseline_check.py
```

For script changes, also exercise the affected command with representative input. State exactly what was run in the pull request.

## Pull requests

Describe the problem, the behavioral impact, compatibility or migration concerns, and validation evidence. Keep unrelated changes separate. Material policy changes should follow `GOVERNANCE.md`.
