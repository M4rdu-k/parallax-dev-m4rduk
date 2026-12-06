#!/usr/bin/env python3
"""Validate this skill package. Runs in CI, no dependencies, no network."""
import json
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

# Claude's skill upload accepts only these top-level frontmatter keys.
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
top_keys = set(re.findall(r"^([A-Za-z0-9_-]+):", front, re.M))
for key in sorted(top_keys - ALLOWED_KEYS):
    problems.append(f"SKILL.md frontmatter key not accepted by Claude uploads: {key} (move it under metadata)")
name_m = re.search(r"^name:\s*(\S+)\s*$", front, re.M)
desc_m = re.search(r"^description:\s*(.+)$", front, re.M)
if name_m and not re.fullmatch(r"[a-z0-9-]{1,64}", name_m.group(1)):
    problems.append("SKILL.md name must be lowercase letters, digits and hyphens, at most 64 chars")
if desc_m and len(desc_m.group(1)) > 1024:
    problems.append("SKILL.md description must be at most 1024 characters")

# Claude Code plugin + marketplace manifests.
def load_json(rel):
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        problems.append(f"{rel}: {err}")
        return {}

plugin = load_json(".claude-plugin/plugin.json")
market = load_json(".claude-plugin/marketplace.json")
if plugin and plugin.get("name") != (name_m.group(1) if name_m else None):
    problems.append("plugin.json name must match the SKILL.md name")
if market:
    for key in ("name", "owner", "plugins"):
        if key not in market:
            problems.append(f"marketplace.json missing {key}")
    entries = {e.get("name"): e for e in market.get("plugins", [])}
    entry = entries.get(plugin.get("name"))
    if not entry:
        problems.append("marketplace.json does not list the plugin from plugin.json")
    elif not str(entry.get("source", "")).startswith("./"):
        problems.append("marketplace.json plugin source must be a ./ relative path")
    versions = {plugin.get("version"), (entry or {}).get("version"), re.search(r"version:\s*(\S+)", front).group(1) if "version:" in front else None}
    if len(versions - {None}) > 1:
        problems.append(f"versions disagree across plugin.json, marketplace.json, SKILL.md: {sorted(v for v in versions if v)}")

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
