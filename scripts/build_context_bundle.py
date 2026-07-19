#!/usr/bin/env python3
from __future__ import annotations
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MODEL_ADAPTERS = {
    "claude": ROOT / "ai/adapters/claude/CLAUDE.md",
    "openai": ROOT / "ai/adapters/openai/AGENTS.md",
    "gemini": ROOT / "ai/adapters/gemini/GEMINI.md",
    "copilot": ROOT / "ai/adapters/copilot/copilot-instructions.md",
}

CANON_FILES = [
    ROOT / "canon/00-engineering-constitution.md",
    ROOT / "canon/02-architecture.md",
    ROOT / "canon/03-domain-and-data.md",
    ROOT / "canon/04-programming-paradigms.md",
    ROOT / "canon/05-clean-code-and-solid.md",
    ROOT / "canon/06-testing-and-quality.md",
    ROOT / "canon/07-security-reliability-operations.md",
    ROOT / "security/SECURITY_CANON.md",
    ROOT / "security/ai-llm-security.md",
    ROOT / "ai/LLM_EXECUTION_PROTOCOL.md",
]

def section(title: str, content: str) -> str:
    return f"\n\n# {title}\n\n{content.strip()}\n"

def read(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(path)
    return path.read_text(encoding="utf-8")

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=MODEL_ADAPTERS, required=True)
    parser.add_argument("--project-profile", required=True)
    parser.add_argument("--task", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    parts = [
        "# Generated Enterprise Engineering Task Context",
        "\nThis bundle is generated. Do not edit it as the canonical source.",
        section("Model Adapter", read(MODEL_ADAPTERS[args.model])),
        section("Project Profile", read(Path(args.project_profile))),
        section("Task", read(Path(args.task))),
    ]

    for path in CANON_FILES:
        parts.append(section(path.stem.replace("-", " ").title(), read(path)))

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(parts), encoding="utf-8")
    print(f"Wrote context bundle: {output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
