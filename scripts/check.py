#!/usr/bin/env python3
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError as exc:
    raise SystemExit("PyYAML is required for validation") from exc

root = Path(__file__).resolve().parents[1]
required = [
    "README.md",
    "README.zh-CN.md",
    "AGENTS.md",
    "skills/cutline/SKILL.md",
    "commands/cutline-review.toml",
    "LICENSE",
]
missing = [p for p in required if not (root / p).exists()]
if missing:
    raise SystemExit(f"missing files: {missing}")

content = (root / "skills/cutline/SKILL.md").read_text()
assert content.startswith("---"), "skill frontmatter must start at byte 0"
m = re.search(r"\n---\s*\n", content[3:])
assert m, "skill frontmatter must close"
fm = yaml.safe_load(content[3 : m.start() + 3])
assert fm["name"] == "cutline"
assert "description" in fm and len(fm["description"]) <= 1024
assert len(content) <= 100_000

bad = []
for p in root.rglob("*"):
    if p.is_file() and ".git" not in p.parts:
        text = p.read_text(errors="ignore")
        if re.search(r"ghp_[A-Za-z0-9_]+|BEGIN (RSA|OPENSSH|EC) PRIVATE KEY|sk-[A-Za-z0-9]", text):
            bad.append(str(p.relative_to(root)))
if bad:
    raise SystemExit(f"possible secrets: {bad}")

print("ok")
