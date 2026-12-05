#!/usr/bin/env python3
"""Validate this skill package. Runs in CI, no dependencies, no network."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md", "SKILL.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md",
    "CONVENTIONS.md", "CONTRIBUTING.md", "LICENSE",
    "references/vanilla-parallax-engine.md", "references/repo-catalogue.md",
    "references/delivery-gates.md", "references/harness-loop.md",
    "references/sources.md", "tools/audit.py",
    "examples/hero-layers.html",
    ".github/copilot-instructions.md",
    ".cursor/rules/parallax-dev.mdc",
    ".clinerules/parallax-dev.md",
    ".windsurf/rules/parallax-dev.md",
    ".continue/rules/parallax-dev.md",
]
problems = []

for rel in REQUIRED:
    if not (ROOT / rel).is_file():
        problems.append(f"missing file: {rel}")

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
if not skill.startswith("---"):
    problems.append("SKILL.md must start with YAML frontmatter")
front = skill.split("---", 2)[1] if skill.startswith("---") else ""
for key in ("name:", "description:"):
    if key not in front:
        problems.append(f"SKILL.md frontmatter missing {key}")

for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    text = md.read_text(encoding="utf-8")
    for m in re.finditer(r"\]\((?!http|#|mailto:)([^)\s]+)", text):
        target = (md.parent / m.group(1).split("#")[0]).resolve()
        if not target.exists():
            problems.append(f"dead relative link in {md.relative_to(ROOT)}: {m.group(1)}")

if problems:
    print("\n".join(problems))
    sys.exit(1)
print("skill package OK")
