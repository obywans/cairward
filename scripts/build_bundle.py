#!/usr/bin/env python3
"""Build dist/ files from core/. Standard library only. Usage: python3 scripts/build_bundle.py [--check]"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CORE = sorted((ROOT / "core").glob("[0-9][0-9]-*.md"))
LIMIT = 1500


def build_full() -> str:
    parts = ["# Cairward: full instructions\n\nFollow these files in order. They are one system.\n"]
    parts += [p.read_text(encoding="utf-8").strip() + "\n" for p in CORE]
    return "\n---\n\n".join(parts)


def build_short() -> str:
    text = (ROOT / "core" / "short.md").read_text(encoding="utf-8").strip() + "\n"
    if len(text) > LIMIT:
        raise SystemExit(f"short.md has {len(text)} characters; limit {LIMIT}")
    return text


def main() -> int:
    out = {"cairward-full.md": build_full(), "chatgpt-custom-instructions.txt": build_short()}
    dist = ROOT / "dist"
    if "--check" in sys.argv:
        bad = [n for n, t in out.items() if not (dist / n).exists() or (dist / n).read_text(encoding="utf-8") != t]
        print("dist matches core" if not bad else f"dist out of date: {bad}")
        return 1 if bad else 0
    dist.mkdir(exist_ok=True)
    for n, t in out.items():
        (dist / n).write_text(t, encoding="utf-8")
        print(f"wrote dist/{n} ({len(t)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
