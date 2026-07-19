#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

EXCLUDED = {
    ".git",
    "dist",
    "node_modules",
    "vendor",
    ".venv",
    "venv",
    "__pycache__",
}

PATTERNS = {
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "generic secret assignment": re.compile(
        r"(?i)\b(password|passwd|secret|api[_-]?key|access[_-]?token)\b\s*[:=]\s*['\"][^'\"]{8,}['\"]"
    ),
}

TEXT_EXTENSIONS = {
    ".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".ini", ".env",
    ".py", ".js", ".ts", ".java", ".cs", ".go", ".rs", ".rb", ".php",
    ".xml", ".properties", ".sh", ".ps1"
}

def should_skip(path: Path) -> bool:
    return any(part in EXCLUDED for part in path.parts)

def main() -> int:
    findings = []

    for path in ROOT.rglob("*"):
        if not path.is_file() or should_skip(path):
            continue
        if path.suffix.lower() not in TEXT_EXTENSIONS and path.name != ".env":
            continue

        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        for name, pattern in PATTERNS.items():
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                findings.append(
                    f"{path.relative_to(ROOT)}:{line}: possible {name}"
                )

    if findings:
        print("Security baseline check found possible secrets:")
        for finding in findings:
            print(f"- {finding}")
        print("Review findings manually. False positives may be documented or excluded.")
        return 1

    print("Security baseline check passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
