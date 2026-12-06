#!/usr/bin/env python3
"""Build dist/parallax-dev.zip, the file to upload in Claude (Settings > Capabilities > Skills).

Stdlib only, no network. Output is reproducible: fixed timestamps, sorted entries.
Usage: python3 tools/build-skill-zip.py [output.zip]
"""
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = "parallax-dev"
# Everything SKILL.md links to must ship with it.
INCLUDE = ["SKILL.md", "LICENSE", "references", "tools", "examples"]
EXCLUDE_SUFFIXES = {".pyc"}
# Repo-maintenance tools, not useful to someone using the skill.
EXCLUDE_FILES = {"tools/check-skill.py", "tools/build-skill-zip.py"}
FIXED_TIME = (1980, 1, 1, 0, 0, 0)


def files():
    for rel in INCLUDE:
        path = ROOT / rel
        if path.is_file():
            yield path
        elif path.is_dir():
            for p in sorted(path.rglob("*")):
                if (p.is_file() and p.suffix not in EXCLUDE_SUFFIXES and "__pycache__" not in p.parts
                        and p.relative_to(ROOT).as_posix() not in EXCLUDE_FILES):
                    yield p
        else:
            sys.exit(f"missing: {rel}")


def build(out: pathlib.Path) -> list[str]:
    out.parent.mkdir(parents=True, exist_ok=True)
    names = []
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(set(files())):
            name = f"{SKILL}/{p.relative_to(ROOT).as_posix()}"
            info = zipfile.ZipInfo(name, FIXED_TIME)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(info, p.read_bytes())
            names.append(name)
    return names


if __name__ == "__main__":
    target = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / f"{SKILL}.zip"
    built = build(target)
    print(f"wrote {target} ({len(built)} files, {target.stat().st_size} bytes)")
