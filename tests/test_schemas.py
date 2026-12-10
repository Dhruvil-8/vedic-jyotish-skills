from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents" / "skills" / "vedic-jyotish"
SCHEMAS = SKILL / "assets" / "schemas"
FIXTURES = ROOT / "tests" / "fixtures"

sys.path.insert(0, str(ROOT / "scripts"))
from validate_chart_semantics import (  # noqa: E402
    nakshatra_for_longitude,
    pada_for_longitude,
    sign_for_longitude,
    validate_payload,
)


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def schema(name: str):
    return load(SCHEMAS / name)


def fixture(name: str):
    return load(FIXTURES / name)


def test_schemas_are_valid_draft_2020_12():
    for path in SCHEMAS.glob("*.json"):
        Draft202012Validator.check_schema(load(path))


def test_minimal_chart_matches_schema():
    Draft202012Validator(schema("chart-input.schema.json")).validate(
        fixture("minimal-chart.json")
    )


def test_request_matches_schema():
    Draft202012Validator(schema("chart-request.schema.json")).validate(
        fixture("request-missing-d10.json")
    )


def test_interpretation_matches_schema():
    Draft202012Validator(schema("interpretation-output.schema.json")).validate(
        fixture("interpretation-career.json")
    )


def test_example_payload_matches_schema():
    text = (SKILL / "assets" / "examples" / "sample-chart-query.md").read_text(encoding="utf-8")
    start = text.index("```json") + len("```json")
    end = text.index("```", start)
    payload = json.loads(text[start:end])
    Draft202012Validator(schema("chart-input.schema.json")).validate(payload)


def test_example_payload_is_semantically_consistent():
    text = (SKILL / "assets" / "examples" / "sample-chart-query.md").read_text(encoding="utf-8")
    start = text.index("```json") + len("```json")
    end = text.index("```", start)
    payload = json.loads(text[start:end])
    assert validate_payload(payload) == []


def test_minimal_chart_is_semantically_consistent():
    assert validate_payload(fixture("minimal-chart.json")) == []


def test_house_mismatch_is_detected():
    errors = validate_payload(fixture("invalid/house-mismatch.json"))
    assert any("house" in error and "expected 2" in error for error in errors)


def test_dasha_overlap_is_detected():
    errors = validate_payload(fixture("invalid/dasha-overlap.json"))
    assert any("overlaps" in error for error in errors)


def test_sign_mismatch_is_detected():
    payload = fixture("minimal-chart.json")
    payload["charts"]["D1"]["planets"][0]["sign"] = "Li"
    errors = validate_payload(payload)
    assert any("does not match longitude" in error for error in errors)


def test_wrong_house_system_is_detected():
    payload = fixture("minimal-chart.json")
    payload["metadata"]["house_system"] = "placidus"
    errors = validate_payload(payload)
    assert any("whole_sign" in error for error in errors)


def test_chara_karaka_order_is_enforced():
    payload = fixture("minimal-chart.json")
    payload["karakas"] = {
        "chara": [
            {"rank": 1, "karaka": "AmK", "planet": "Moon"},
            {"rank": 2, "karaka": "AK", "planet": "Sun"},
        ]
    }
    errors = validate_payload(payload)
    assert any("rank 1 should be AK" in error for error in errors)


def test_sav_total_is_enforced():
    payload = fixture("minimal-chart.json")
    payload["charts"]["D1"]["ashtakavarga"] = {
        "sav": {sign: 28 for sign in ["Ar", "Ta", "Ge", "Cn", "Le", "Vi", "Li", "Sc", "Sg", "Cp", "Aq", "Pi"]}
    }
    payload["charts"]["D1"]["ashtakavarga"]["sav"]["Ar"] = 30
    errors = validate_payload(payload)
    assert any("SAV total should be 337" in error for error in errors)


def test_documented_longitudes_match_signs_and_nakshatras():
    blocks = re.compile(r"```json\s*\n(.*?)\n```", re.DOTALL)

    def walk(value, path):
        if isinstance(value, dict):
            longitude = value.get("longitude_deg")
            if isinstance(longitude, (int, float)):
                if "sign" in value:
                    assert value["sign"] == sign_for_longitude(longitude), (
                        f"{path}: sign {value['sign']} does not match "
                        f"longitude {longitude}"
                    )
                if "nakshatra" in value:
                    expected = nakshatra_for_longitude(longitude)
                    assert value["nakshatra"] == expected, (
                        f"{path}: nakshatra {value['nakshatra']} does not match "
                        f"longitude {longitude} (expected {expected})"
                    )
                for key in ("nakshatra_pada", "pada"):
                    if key in value:
                        expected = pada_for_longitude(longitude)
                        assert value[key] == expected, (
                            f"{path}: {key} {value[key]} does not match "
                            f"longitude {longitude} (expected {expected})"
                        )
            for key, item in value.items():
                walk(item, f"{path}.{key}")
        elif isinstance(value, list):
            for index, item in enumerate(value):
                walk(item, f"{path}[{index}]")

    for path in sorted(SKILL.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for index, match in enumerate(blocks.finditer(text), start=1):
            try:
                payload = json.loads(match.group(1))
            except json.JSONDecodeError:
                continue
            walk(payload, f"{path.name} block {index}")


def test_nakshatra_pada_mismatch_is_detected():
    payload = fixture("minimal-chart.json")
    planet = payload["charts"]["D1"]["planets"][0]
    planet.update(
        {
            "longitude_deg": 100.123,
            "sign": "Cn",
            "house": 12,
            "nakshatra": "Pushya",
            "nakshatra_pada": 2,
        }
    )
    errors = validate_payload(payload)
    assert any("nakshatra_pada" in error and "expected pada 3" in error for error in errors)


def test_empty_subject_is_rejected():
    payload = fixture("minimal-chart.json")
    payload["subject"] = {}
    assert not Draft202012Validator(schema("chart-input.schema.json")).is_valid(
        payload
    )


def test_dasha_lord_must_be_a_planet():
    payload = fixture("minimal-chart.json")
    payload["dashas"] = {
        "vimsottari": {
            "mahadashas": [
                {"lord": "Banana", "start": "2020-01-01", "end": "2021-01-01"}
            ]
        }
    }
    assert not Draft202012Validator(schema("chart-input.schema.json")).is_valid(
        payload
    )


def test_annual_chart_house_mismatch_is_detected():
    payload = fixture("minimal-chart.json")
    payload["annual_charts"] = [
        {
            "system": "tajaka",
            "year": 2026,
            "start": "2026-01-01",
            "end": "2027-01-01",
            "chart": {
                "lagna": {"longitude_deg": 134.2, "sign": "Le"},
                "planets": [
                    {
                        "id": "sun",
                        "longitude_deg": 150.5,
                        "sign": "Vi",
                        "house": 1,
                        "retrograde": False,
                    }
                ],
            },
        }
    ]
    errors = validate_payload(payload)
    assert any(
        "annual_charts[0].chart.planets[0].house" in error for error in errors
    )


def test_subject_with_only_unknown_fields_is_rejected():
    payload = fixture("minimal-chart.json")
    payload["subject"] = {"foo": 1}
    assert not Draft202012Validator(schema("chart-input.schema.json")).is_valid(
        payload
    )


def test_birth_with_only_datetime_utc_is_valid():
    payload = fixture("minimal-chart.json")
    birth = payload["subject"]["birth"]
    birth.pop("timezone")
    birth["datetime_utc"] = "1990-01-01T07:04:56Z"
    assert Draft202012Validator(schema("chart-input.schema.json")).is_valid(payload)


def test_saham_must_be_a_longitude():
    payload = fixture("minimal-chart.json")
    payload["annual_charts"] = [
        {
            "system": "tajaka",
            "year": 2026,
            "start": "2026-01-01",
            "end": "2027-01-01",
            "chart": {
                "lagna": {"longitude_deg": 134.2, "sign": "Le"},
                "planets": [
                    {
                        "id": "sun",
                        "longitude_deg": 150.5,
                        "sign": "Vi",
                        "retrograde": False,
                    }
                ],
            },
            "sahams": {"Punya": 720},
        }
    ]
    assert not Draft202012Validator(schema("chart-input.schema.json")).is_valid(
        payload
    )


def test_kuta_total_is_checked():
    payload = fixture("minimal-chart.json")
    scores = {
        "Varna": (1, 1),
        "Vashya": (2, 2),
        "Tara": (2, 3),
        "Yoni": (3, 4),
        "Graha_Maitri": (4, 5),
        "Gana": (5, 6),
        "Bhakoot": (7, 7),
        "Nadi": (8, 8),
    }
    payload["compatibility"] = {
        "person_a": {
            "label": "A",
            "moon_sign": "Ta",
            "moon_nakshatra": "Rohini",
            "moon_pada": 2,
        },
        "person_b": {
            "label": "B",
            "moon_sign": "Vi",
            "moon_nakshatra": "Hasta",
            "moon_pada": 4,
        },
        "ashtakoota": {
            **{
                name: {"score": score, "max": maximum}
                for name, (score, maximum) in scores.items()
            },
            "total": {"score": 32, "max": 36},
        },
    }
    Draft202012Validator(schema("chart-input.schema.json")).validate(payload)
    assert validate_payload(payload) == []
    payload["compatibility"]["ashtakoota"]["total"]["score"] = 30
    assert any(
        "expected sum 32" in error for error in validate_payload(payload)
    )
