#!/usr/bin/env python3
from __future__ import annotations
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

COMMON = [
    "templates/PROJECT_PROFILE.md",
    "templates/CONTEXT_MANIFEST.yaml",
    "templates/ADR.md",
    "templates/FEATURE_SPEC.md",
    "templates/MODEL_HANDOFF.md",
    "ai/LLM_EXECUTION_PROTOCOL.md",
]

ADAPTERS = {
    "claude": ("ai/adapters/claude/CLAUDE.md", "CLAUDE.md"),
    "openai": ("ai/adapters/openai/AGENTS.md", "AGENTS.md"),
    "gemini": ("ai/adapters/gemini/GEMINI.md", "GEMINI.md"),
    "copilot": ("ai/adapters/copilot/copilot-instructions.md", ".github/copilot-instructions.md"),
}

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("target")
    parser.add_argument("--model", choices=ADAPTERS, default="claude")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    target = Path(args.target).expanduser().resolve()
    target.mkdir(parents=True, exist_ok=True)

    for rel in COMMON:
        src = ROOT / rel
        dest = target / Path(rel).name
        if dest.exists() and not args.overwrite:
            print(f"SKIP {dest}")
            continue
        shutil.copy2(src, dest)
        print(f"COPY {dest}")

    src_rel, dest_rel = ADAPTERS[args.model]
    dest = target / dest_rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists() or args.overwrite:
        shutil.copy2(ROOT / src_rel, dest)
        print(f"COPY {dest}")
    else:
        print(f"SKIP {dest}")

    print("Installation complete.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
