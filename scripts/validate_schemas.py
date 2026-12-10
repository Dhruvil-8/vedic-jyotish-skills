#!/usr/bin/env python3
"""Validate JSON Schemas and documented example payloads.

This is a development tool. It is not loaded by the interpreting agent and does
not calculate chart values.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from validate_chart_semantics import validate_payload

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents" / "skills" / "vedic-jyotish"
SCHEMA_DIR = SKILL / "assets" / "schemas"
JSON_BLOCK = re.compile(r"```json\s*\n(.*?)\n```", re.DOTALL)


def load_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def extract_json_blocks(path: Path):
    text = path.read_text(encoding="utf-8")
    for index, match in enumerate(JSON_BLOCK.finditer(text), start=1):
        yield index, match.group(1)


def classify(payload) -> str | None:
    if not isinstance(payload, dict):
        return None
    if payload.get("schema_version") != "2.0":
        return None
    if {"metadata", "subject", "charts"} <= payload.keys():
        metadata = payload.get("metadata")
        charts = payload.get("charts")
        if (
            isinstance(metadata, dict)
            and metadata.get("source")
            and isinstance(charts, dict)
            and isinstance(charts.get("D1"), dict)
            and (charts["D1"].get("lagna") or charts["D1"].get("planets"))
        ):
            return "chart-input.schema.json"
    if {"question", "tradition", "data_used", "evidence"} <= payload.keys():
        return "interpretation-output.schema.json"
    if {"reason", "missing", "message"} <= payload.keys():
        return "chart-request.schema.json"
    return None


def main() -> int:
    errors: list[str] = []
    schemas: dict[str, dict] = {}
    skipped_blocks = 0

    for path in sorted(SCHEMA_DIR.glob("*.json")):
        try:
            schema = load_json(path)
            Draft202012Validator.check_schema(schema)
        except Exception as exc:  # noqa: BLE001 - report any schema failure
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
        else:
            schemas[path.name] = schema
            print(f"schema OK: {path.relative_to(ROOT)}")

    validators = {
        name: Draft202012Validator(schema) for name, schema in schemas.items()
    }

    example_paths = sorted(SKILL.rglob("*.md"))
    for path in example_paths:
        for index, block in extract_json_blocks(path):
            try:
                payload = json.loads(block)
            except json.JSONDecodeError:
                if "examples" in path.parts:
                    errors.append(
                        f"{path.relative_to(ROOT)}: JSON block {index} does not parse"
                    )
                continue
            schema_name = classify(payload)
            if not schema_name:
                skipped_blocks += 1
                continue
            validator = validators.get(schema_name)
            if validator is None:
                errors.append(f"{path.relative_to(ROOT)}: missing {schema_name}")
                continue
            block_errors = []
            for error in sorted(
                validator.iter_errors(payload), key=lambda item: list(item.path)
            ):
                location = ".".join(str(part) for part in error.path) or "<root>"
                block_errors.append(
                    f"{path.relative_to(ROOT)} block {index} [{location}]: "
                    f"{error.message}"
                )
            if schema_name == "chart-input.schema.json":
                for error in validate_payload(payload):
                    block_errors.append(
                        f"{path.relative_to(ROOT)} block {index} semantics: {error}"
                    )
            errors.extend(block_errors)
            if not block_errors:
                print(
                    f"example OK: {path.relative_to(ROOT)} block {index} "
                    f"-> {schema_name}"
                )

    fixtures = ROOT / "tests" / "fixtures"
    if fixtures.is_dir():
        for path in sorted(fixtures.glob("*.json")):
            try:
                payload = load_json(path)
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{path.relative_to(ROOT)}: {exc}")
                continue
            schema_name = classify(payload)
            if not schema_name:
                errors.append(
                    f"{path.relative_to(ROOT)}: cannot classify fixture; "
                    "expected schema_version 2.0"
                )
                continue
            validator = validators.get(schema_name)
            if validator is None:
                errors.append(f"{path.relative_to(ROOT)}: missing {schema_name}")
                continue
            fixture_errors = []
            for error in sorted(
                validator.iter_errors(payload), key=lambda item: list(item.path)
            ):
                location = ".".join(str(part) for part in error.path) or "<root>"
                fixture_errors.append(
                    f"{path.relative_to(ROOT)} [{location}]: {error.message}"
                )
            errors.extend(fixture_errors)
            if not fixture_errors:
                print(f"fixture OK: {path.relative_to(ROOT)} -> {schema_name}")

    if errors:
        print("\nFAILED", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"\nAll schemas and classified examples are valid ({len(schemas)} schemas).")
    if skipped_blocks:
        print(
            f"{skipped_blocks} illustrative JSON block(s) skipped "
            "(not full payloads)."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
