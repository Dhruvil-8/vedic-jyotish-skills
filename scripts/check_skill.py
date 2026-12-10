#!/usr/bin/env python3
"""Check the SKILL.md contract: frontmatter, size, sections, and links."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / ".agents" / "skills" / "vedic-jyotish"
SKILL_MD = SKILL_DIR / "SKILL.md"
MAX_DESCRIPTION = 1024
MAX_NAME = 64
MAX_COMPATIBILITY = 500
MAX_LINES = 500
ALLOWED_FIELDS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED_SECTIONS = [
    "## Non-Negotiable Guardrails",
    "## Data Acquisition Protocol",
    "## Interpretation Workflow",
    "## Disclaimer and Scope",
    "## Reference Map",
]
DISCLAIMER_TERMS = ["AI-generated", "not", "professional", "critical decision"]


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter is not closed")
    raw = text[4:end]
    data = yaml.safe_load(raw)
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a mapping")
    return data, text[end + 4 :]


def main() -> int:
    errors: list[str] = []
    text = SKILL_MD.read_text(encoding="utf-8")

    try:
        frontmatter, body = parse_frontmatter(text)
    except ValueError as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        return 1

    name = frontmatter.get("name")
    description = frontmatter.get("description")
    metadata = frontmatter.get("metadata")

    unknown = set(frontmatter) - ALLOWED_FIELDS
    if unknown:
        errors.append(f"unknown frontmatter field(s): {sorted(unknown)}")

    if not isinstance(name, str) or not NAME_PATTERN.fullmatch(name):
        errors.append(
            f"name {name!r} must be lowercase letters, digits, and single hyphens"
        )
    elif len(name) > MAX_NAME:
        errors.append(f"name is {len(name)} chars (max {MAX_NAME})")
    elif name != SKILL_DIR.name:
        errors.append(f"frontmatter name {name!r} != folder {SKILL_DIR.name!r}")

    if not isinstance(description, str) or not description.strip():
        errors.append("description is missing")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(
            f"description is {len(description)} chars (max {MAX_DESCRIPTION})"
        )

    license_value = frontmatter.get("license")
    if not isinstance(license_value, str) or not license_value.strip():
        errors.append("license is missing or empty")

    compatibility = frontmatter.get("compatibility")
    if compatibility is not None:
        if not isinstance(compatibility, str) or not compatibility.strip():
            errors.append("compatibility must be a non-empty string")
        elif len(compatibility) > MAX_COMPATIBILITY:
            errors.append(
                f"compatibility is {len(compatibility)} chars "
                f"(max {MAX_COMPATIBILITY})"
            )

    if not isinstance(metadata, dict):
        errors.append("metadata must be a mapping of string keys to string values")
    else:
        if "compatibility" in metadata:
            errors.append("compatibility must be top-level, not inside metadata")
        for key, value in metadata.items():
            if not isinstance(key, str) or not isinstance(value, str):
                errors.append(
                    f"metadata.{key!r} must be a string-to-string entry"
                )
        if not metadata.get("version"):
            errors.append("metadata.version is missing")

    allowed_tools = frontmatter.get("allowed-tools")
    if allowed_tools is not None and not isinstance(allowed_tools, str):
        errors.append("allowed-tools must be a space-separated string")

    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        errors.append(f"SKILL.md has {lines} lines (max {MAX_LINES})")

    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"missing required section: {section}")

    disclaimer = body.split("## Disclaimer and Scope", 1)[-1]
    for term in DISCLAIMER_TERMS:
        if term.lower() not in disclaimer.lower():
            errors.append(f"disclaimer is missing term: {term!r}")

    for match in re.finditer(r"\]\(([^)]+)\)", body):
        target = match.group(1)
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        path = target.split("#", 1)[0]
        if not path:
            continue
        destination = (SKILL_DIR / path).resolve()
        if not destination.exists():
            errors.append(f"broken relative link in SKILL.md: {target}")

    old_names = [
        "rasis-and-planets.md",
        "divisional-charts-koshas.md",
        "houses-lords-karakas.md",
        "dasha-and-timing.md",
        "annual-muhurta-mundane.md",
        "synthesis-and-ethics.md",
    ]
    for old in old_names:
        if old in body:
            errors.append(f"SKILL.md still references superseded file: {old}")

    if errors:
        print("FAILED", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    version = metadata.get("version") if isinstance(metadata, dict) else "?"
    description_len = len(description) if isinstance(description, str) else 0
    print(
        f"SKILL.md OK: name={name}, version={version}, "
        f"lines={lines}, description={description_len} chars"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
