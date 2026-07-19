#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "canon/00-engineering-constitution.md",
    "canon/02-architecture.md",
    "canon/04-programming-paradigms.md",
    "ai/LLM_EXECUTION_PROTOCOL.md",
    "ai/adapters/claude/CLAUDE.md",
    "templates/PROJECT_PROFILE.md",
    "templates/CONTEXT_MANIFEST.yaml",
    "schemas/context-manifest.schema.json",
    "security/SECURITY_CANON.md",
    "security/secure-coding-checklist.md",
    "security/ai-llm-security.md",
    "ADOPTION_GUIDE.md",
    "GOVERNANCE.md",
    "CONTRIBUTING.md",
    "quality/production-readiness.md",
    "PLATFORM_OPERATING_MODEL.md",
    "sre/SRE_OPERATING_MODEL.md",
    "devops/DEVOPS_PLATFORM_ENGINEERING.md",
    "qe/QUALITY_ENGINEERING_OPERATING_MODEL.md",
    "ai/DETERMINISTIC_ENGINEERING.md",
    "templates/PLATFORM_READINESS.md",
]

MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

def main() -> int:
    failures = []

    for rel in REQUIRED:
        path = ROOT / rel
        if not path.exists():
            failures.append(f"Missing required file: {rel}")
        elif path.stat().st_size == 0:
            failures.append(f"Empty required file: {rel}")

    try:
        schema = json.loads((ROOT / "schemas/context-manifest.schema.json").read_text())
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            failures.append("Context manifest schema must use JSON Schema draft 2020-12")
    except Exception as exc:
        failures.append(f"Invalid JSON schema: {exc}")

    markdown_files = list(ROOT.rglob("*.md"))
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        if "\t" in text:
            failures.append(f"Tab character found in Markdown: {path.relative_to(ROOT)}")
        for target in MARKDOWN_LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            relative_target = target.split("#", 1)[0]
            if relative_target and not (path.parent / relative_target).resolve().exists():
                failures.append(
                    f"Broken local link in {path.relative_to(ROOT)}: {target}"
                )

    if failures:
        print("Canon validation failed:")
        for item in failures:
            print(f"- {item}")
        return 1

    print(f"Canon validation passed. Checked {len(markdown_files)} Markdown files.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
