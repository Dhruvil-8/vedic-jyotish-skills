#!/usr/bin/env python3
"""Check relative links and heading anchors in Markdown files."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "pdf", "node_modules"}
LINK = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$", re.MULTILINE)
FENCE = re.compile(r"```.*?```", re.DOTALL)


def markdown_files():
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def slugify(text: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.lower().strip()
    text = re.sub(r"[^\w\s\-]", "", text, flags=re.UNICODE)
    text = re.sub(r"\s+", "-", text)
    return text.strip("-")


def anchors(path: Path) -> set[str]:
    text = FENCE.sub("", path.read_text(encoding="utf-8"))
    counts: dict[str, int] = {}
    found: set[str] = set()
    for match in HEADING.finditer(text):
        slug = slugify(match.group(2))
        if not slug:
            continue
        count = counts.get(slug, 0)
        found.add(slug if count == 0 else f"{slug}-{count}")
        counts[slug] = count + 1
    return found


def main() -> int:
    errors: list[str] = []
    checked = 0
    cache: dict[Path, set[str]] = {}

    for path in sorted(markdown_files()):
        text = path.read_text(encoding="utf-8")
        for match in LINK.finditer(text):
            target = match.group(2)
            if target.startswith(("#", "http://", "https://", "mailto:", "tel:")):
                if target.startswith("#") and len(target) > 1:
                    anchor = unquote(target[1:])
                    if path not in cache:
                        cache[path] = anchors(path)
                    if anchor not in cache[path]:
                        errors.append(
                            f"{path.relative_to(ROOT)}: missing anchor #{anchor}"
                        )
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            parts = urlsplit(target)
            target_path = unquote(parts.path)
            if not target_path:
                continue
            destination = (path.parent / target_path).resolve()
            checked += 1
            if not destination.exists():
                errors.append(
                    f"{path.relative_to(ROOT)}: broken link -> {target}"
                )
                continue
            if parts.fragment and destination.suffix.lower() == ".md":
                if destination not in cache:
                    cache[destination] = anchors(destination)
                fragment = unquote(parts.fragment)
                if fragment not in cache[destination]:
                    errors.append(
                        f"{path.relative_to(ROOT)}: missing anchor "
                        f"{target} (#{fragment})"
                    )

    if errors:
        print("FAILED", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"All relative links and anchors resolve ({checked} links checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
