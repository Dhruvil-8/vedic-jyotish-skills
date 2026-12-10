#!/usr/bin/env python3
"""Semantic consistency checks for calculated Jyotish payloads.

The interpreting agent must not calculate chart values. This developer tool only
checks whether supplied values agree with each other (sign vs longitude, house vs
Lagna, dasha order, karaka order, and so on).

Usage:
    python scripts/validate_chart_semantics.py tests/fixtures/minimal-chart.json
    python scripts/validate_chart_semantics.py --example
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = (
    ROOT
    / ".agents"
    / "skills"
    / "vedic-jyotish"
    / "assets"
    / "examples"
    / "sample-chart-query.md"
)
JSON_BLOCK = re.compile(r"```json\s*\n(.*?)\n```", re.DOTALL)

SIGNS = ["Ar", "Ta", "Ge", "Cn", "Le", "Vi", "Li", "Sc", "Sg", "Cp", "Aq", "Pi"]
NAKSHATRAS = [
    "Ashwini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashira",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "Purva Phalguni",
    "Uttara Phalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshtha",
    "Mula",
    "Purva Ashadha",
    "Uttara Ashadha",
    "Shravana",
    "Dhanishta",
    "Shatabhisha",
    "Purva Bhadrapada",
    "Uttara Bhadrapada",
    "Revati",
]
SIGN_LORDS = {
    "Ar": "Mars",
    "Ta": "Venus",
    "Ge": "Mercury",
    "Cn": "Moon",
    "Le": "Sun",
    "Vi": "Mercury",
    "Li": "Venus",
    "Sc": "Mars",
    "Sg": "Jupiter",
    "Cp": "Saturn",
    "Aq": "Saturn",
    "Pi": "Jupiter",
}
PLANET_IDS = [
    "sun",
    "moon",
    "mars",
    "mercury",
    "jupiter",
    "venus",
    "saturn",
    "rahu",
    "ketu",
]
ID_TO_NAME = {name: name.title() for name in PLANET_IDS}
KARAKA_ORDER = ["AK", "AmK", "BK", "MK", "PiK", "PK", "GK", "DK"]
KUTA_MAX = {
    "Varna": 1,
    "Vashya": 2,
    "Tara": 3,
    "Yoni": 4,
    "Graha_Maitri": 5,
    "Gana": 6,
    "Bhakoot": 7,
    "Nadi": 8,
}


def parse_datetime(value):
    if not isinstance(value, str):
        return None
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def sign_for_longitude(longitude):
    return SIGNS[int(longitude // 30) % 12]


def expected_degree(longitude):
    return longitude % 30


def nakshatra_for_longitude(longitude):
    return NAKSHATRAS[int((longitude % 360) // (360 / 27))]


def pada_for_longitude(longitude):
    return int((longitude % (360 / 27)) // (360 / 108)) + 1


def check_nakshatra(obj, base, add):
    longitude = obj.get("longitude_deg")
    if not isinstance(longitude, (int, float)):
        return
    expected = nakshatra_for_longitude(longitude)
    if obj.get("nakshatra") is not None and obj["nakshatra"] != expected:
        add(f"{base}.nakshatra", f"expected {expected} for {longitude}")
    expected_pada = pada_for_longitude(longitude)
    for key in ("nakshatra_pada", "pada"):
        if obj.get(key) is not None and obj[key] != expected_pada:
            add(f"{base}.{key}", f"expected pada {expected_pada} for {longitude}")


def check_positions(obj, base, add):
    longitude = obj.get("longitude_deg")
    if not isinstance(longitude, (int, float)):
        return
    sign = obj.get("sign")
    if sign is not None and sign in SIGNS:
        expected = sign_for_longitude(longitude)
        if sign != expected:
            add(f"{base}.sign", f"{sign} does not match longitude {longitude}")
    if "sign_degree" in obj and isinstance(obj["sign_degree"], (int, float)):
        if abs(expected_degree(longitude) - obj["sign_degree"]) > 0.05:
            add(
                f"{base}.sign_degree",
                f"{obj['sign_degree']} does not match longitude {longitude}",
            )
    check_nakshatra(obj, base, add)


def check_chart(chart, base, add):
    lagna = chart.get("lagna") or {}
    check_positions(lagna, f"{base}.lagna", add)
    lagna_sign = lagna.get("sign")
    for index, planet in enumerate(chart.get("planets") or []):
        pbase = f"{base}.planets[{index}]"
        check_positions(planet, pbase, add)
        if (
            lagna_sign in SIGNS
            and planet.get("sign") in SIGNS
            and "house" in planet
        ):
            expected = (
                (SIGNS.index(planet["sign"]) - SIGNS.index(lagna_sign)) % 12
            ) + 1
            if planet["house"] != expected:
                add(
                    f"{pbase}.house",
                    f"expected {expected} for {planet['sign']} from "
                    f"Lagna {lagna_sign}",
                )


def validate_payload(payload) -> list[str]:
    errors: list[str] = []

    def add(path: str, message: str):
        errors.append(f"{path}: {message}")

    if not isinstance(payload, dict):
        return ["<root>: payload must be a JSON object"]

    metadata = payload.get("metadata") or {}
    if metadata.get("zodiac") != "sidereal":
        add("metadata.zodiac", "must be 'sidereal'")
    if metadata.get("house_system") != "whole_sign":
        add("metadata.house_system", "must be 'whole_sign'")
    if not metadata.get("ayanamsa"):
        add("metadata.ayanamsa", "must name the ayanamsa")

    charts = payload.get("charts") or {}
    if "D1" not in charts:
        add("charts", "D1 is required")
    for key, chart in charts.items():
        if not re.fullmatch(r"D(1|2|3|4|5|6|7|8|9|10|11|12|16|20|24|27|30|40|45|60)", key):
            add(f"charts.{key}", "unsupported varga key")

        lagna = chart.get("lagna") or {}
        lagna_sign = lagna.get("sign")
        if lagna_sign not in SIGNS:
            add(f"charts.{key}.lagna.sign", "must be a sign code")
            continue
        if "longitude_deg" in lagna:
            longitude = lagna["longitude_deg"]
            if sign_for_longitude(longitude) != lagna_sign:
                add(
                    f"charts.{key}.lagna.sign",
                    f"{lagna_sign} does not match longitude {longitude}",
                )
            if "sign_degree" in lagna and abs(
                expected_degree(longitude) - lagna["sign_degree"]
            ) > 0.05:
                add(
                    f"charts.{key}.lagna.sign_degree",
                    f"{lagna['sign_degree']} does not match longitude {longitude}",
                )
            check_nakshatra(lagna, f"charts.{key}.lagna", add)

        planets = chart.get("planets") or []
        seen_ids = set()
        computed_occupants = {}
        for index, planet in enumerate(planets):
            base = f"charts.{key}.planets[{index}]"
            planet_id = planet.get("id")
            if planet_id not in PLANET_IDS:
                add(f"{base}.id", "must be a planet id")
                continue
            if planet_id in seen_ids:
                add(f"{base}.id", f"duplicate planet {planet_id}")
            seen_ids.add(planet_id)

            name = ID_TO_NAME[planet_id]
            if planet.get("name") and planet["name"] != name:
                add(f"{base}.name", f"expected {name!r} for id {planet_id!r}")

            sign = planet.get("sign")
            if sign not in SIGNS:
                add(f"{base}.sign", "must be a sign code")
                continue
            if "longitude_deg" in planet:
                longitude = planet["longitude_deg"]
                if sign_for_longitude(longitude) != sign:
                    add(
                        f"{base}.sign",
                        f"{sign} does not match longitude {longitude}",
                    )
                if "sign_degree" in planet and abs(
                    expected_degree(longitude) - planet["sign_degree"]
                ) > 0.05:
                    add(
                        f"{base}.sign_degree",
                        f"{planet['sign_degree']} does not match longitude {longitude}",
                    )
                check_nakshatra(planet, base, add)
            if "house" in planet:
                expected_house = (
                    (SIGNS.index(sign) - SIGNS.index(lagna_sign)) % 12
                ) + 1
                if planet["house"] != expected_house:
                    add(
                        f"{base}.house",
                        f"{planet['house']} does not match {sign} from Lagna "
                        f"{lagna_sign} (expected {expected_house})",
                    )
            computed_occupants.setdefault(sign, []).append(name)

        houses = chart.get("houses") or []
        if houses:
            if len(houses) != 12:
                add(f"charts.{key}.houses", "must contain twelve houses")
            seen_house_numbers = set()
            for index, house in enumerate(houses):
                base = f"charts.{key}.houses[{index}]"
                number = house.get("number")
                if not isinstance(number, int) or not 1 <= number <= 12:
                    add(f"{base}.number", "must be 1-12")
                    continue
                if number in seen_house_numbers:
                    add(f"{base}.number", f"duplicate house {number}")
                seen_house_numbers.add(number)
                house_sign = SIGNS[
                    (SIGNS.index(lagna_sign) + number - 1) % 12
                ]
                if house.get("sign") != house_sign:
                    add(
                        f"{base}.sign",
                        f"expected {house_sign} for house {number} from "
                        f"Lagna {lagna_sign}",
                    )
                if house.get("lord") != SIGN_LORDS.get(house_sign):
                    add(
                        f"{base}.lord",
                        f"expected {SIGN_LORDS.get(house_sign)} for "
                        f"{house_sign}",
                    )
                if "occupants" in house:
                    expected = sorted(computed_occupants.get(house_sign, []))
                    actual = sorted(house["occupants"])
                    if actual != expected:
                        add(
                            f"{base}.occupants",
                            f"expected {expected} for {house_sign}, got {actual}",
                        )

        arudhas = chart.get("arudhas") or {}
        for arudha_key, arudha in arudhas.items():
            if not re.fullmatch(r"A([1-9]|1[0-2])", arudha_key):
                add(f"charts.{key}.arudhas.{arudha_key}", "invalid arudha key")
                continue
            sign = arudha.get("sign")
            if sign not in SIGNS:
                add(f"charts.{key}.arudhas.{arudha_key}.sign", "invalid sign")
                continue
            if arudha.get("lord") != SIGN_LORDS.get(sign):
                add(
                    f"charts.{key}.arudhas.{arudha_key}.lord",
                    f"expected {SIGN_LORDS.get(sign)} for {sign}",
                )
            if "house_from_lagna" in arudha:
                expected_house = (
                    (SIGNS.index(sign) - SIGNS.index(lagna_sign)) % 12
                ) + 1
                if arudha["house_from_lagna"] != expected_house:
                    add(
                        f"charts.{key}.arudhas.{arudha_key}.house_from_lagna",
                        f"expected {expected_house} for {sign} from {lagna_sign}",
                    )

        special = chart.get("special_lagnas") or {}
        for point_name, point in special.items():
            if not isinstance(point, dict):
                continue
            sign = point.get("sign")
            if sign not in SIGNS:
                add(
                    f"charts.{key}.special_lagnas.{point_name}.sign",
                    "invalid sign",
                )
                continue
            if "house" in point:
                expected_house = (
                    (SIGNS.index(sign) - SIGNS.index(lagna_sign)) % 12
                ) + 1
                if point["house"] != expected_house:
                    add(
                        f"charts.{key}.special_lagnas.{point_name}.house",
                        f"expected {expected_house} for {sign} from {lagna_sign}",
                    )

        upagrahas = chart.get("upagrahas") or []
        for index, upagraha in enumerate(upagrahas):
            sign = upagraha.get("sign")
            if sign not in SIGNS:
                continue
            if "house" in upagraha:
                expected_house = (
                    (SIGNS.index(sign) - SIGNS.index(lagna_sign)) % 12
                ) + 1
                if upagraha["house"] != expected_house:
                    add(
                        f"charts.{key}.upagrahas[{index}].house",
                        f"expected {expected_house} for {sign} from {lagna_sign}",
                    )

        ashtakavarga = chart.get("ashtakavarga") or {}
        bav = ashtakavarga.get("bav") or {}
        bav_totals = {
            "Sun": 48,
            "Moon": 49,
            "Mars": 39,
            "Mercury": 54,
            "Jupiter": 56,
            "Venus": 52,
            "Saturn": 39,
        }
        for planet, values in bav.items():
            if isinstance(values, dict) and all(sign in values for sign in SIGNS):
                total = sum(values.values())
                expected = bav_totals.get(planet)
                if expected is not None and total != expected:
                    add(
                        f"charts.{key}.ashtakavarga.bav.{planet}",
                        f"BAV total should be {expected}, got {total}",
                    )
        sav = ashtakavarga.get("sav")
        if isinstance(sav, dict) and all(sign in sav for sign in SIGNS):
            total = sum(sav.values())
            if total != 337:
                add(
                    f"charts.{key}.ashtakavarga.sav",
                    f"SAV total should be 337, got {total}",
                )

    karakas = payload.get("karakas") or {}
    chara = karakas.get("chara") or []
    seen_ranks = set()
    seen_planets = set()
    for index, item in enumerate(chara):
        base = f"karakas.chara[{index}]"
        rank = item.get("rank")
        karaka = item.get("karaka")
        planet = item.get("planet")
        if rank in seen_ranks:
            add(f"{base}.rank", f"duplicate rank {rank}")
        seen_ranks.add(rank)
        if planet in seen_planets:
            add(f"{base}.planet", f"duplicate planet {planet}")
        seen_planets.add(planet)
        if isinstance(rank, int) and 1 <= rank <= len(KARAKA_ORDER):
            if karaka != KARAKA_ORDER[rank - 1]:
                add(
                    f"{base}.karaka",
                    f"rank {rank} should be {KARAKA_ORDER[rank - 1]}",
                )
        if planet == "Ketu":
            add(f"{base}.planet", "Ketu is excluded from chara karakas")

    dashas = payload.get("dashas") or {}
    vimsottari = dashas.get("vimsottari") or {}
    periods = vimsottari.get("mahadashas") or []
    parsed = []
    for index, period in enumerate(periods):
        base = f"dashas.vimsottari.mahadashas[{index}]"
        start = parse_datetime(period.get("start"))
        end = parse_datetime(period.get("end"))
        if start is None or end is None:
            add(base, "start and end must be ISO dates or datetimes")
            continue
        if end <= start:
            add(base, "end must be after start")
        parsed.append((start, end, period, base))

    for index in range(1, len(parsed)):
        previous = parsed[index - 1]
        current = parsed[index]
        if current[0] < previous[1]:
            add(current[3], f"overlaps previous period ending {previous[1].date()}")

    def check_current(periods_list, current, as_of, prefix):
        if not current or not as_of or not periods_list:
            return
        matches = [
            period
            for start, end, period, _ in periods_list
            if start <= as_of < end
        ]
        if not matches:
            add(prefix, f"as_of {as_of.date()} falls outside the supplied periods")
            return
        period = matches[0]
        if current.get("lord") and current["lord"] != period.get("lord"):
            add(
                prefix,
                f"current lord {current['lord']!r} does not match period "
                f"{period.get('lord')!r}",
            )

    current = vimsottari.get("current") or {}
    as_of = parse_datetime(current.get("as_of"))
    check_current(
        parsed,
        {"lord": current.get("mahadasha")},
        as_of,
        "dashas.vimsottari.current",
    )

    if as_of and current.get("antardasha"):
        current_md = next(
            (
                period
                for start, end, period, _ in parsed
                if start <= as_of < end
                and period.get("lord") == current.get("mahadasha")
            ),
            None,
        )
        if current_md:
            antars = current_md.get("antardashas") or []
            parsed_antars = []
            for index, period in enumerate(antars):
                start = parse_datetime(period.get("start"))
                end = parse_datetime(period.get("end"))
                if start and end:
                    parsed_antars.append(
                        (
                            start,
                            end,
                            period,
                            f"dashas.vimsottari.current antardasha[{index}]",
                        )
                    )
            check_current(
                parsed_antars,
                {"lord": current["antardasha"]},
                as_of,
                "dashas.vimsottari.current.antardasha",
            )

    transits = payload.get("transits") or {}
    reference = transits.get("reference") or {}
    moon_sign = reference.get("natal_moon_sign")
    lagna_sign = reference.get("natal_lagna_sign")
    for index, planet in enumerate(transits.get("planets") or []):
        base = f"transits.planets[{index}]"
        sign = planet.get("sign")
        if sign not in SIGNS:
            add(f"{base}.sign", "invalid sign")
            continue
        check_nakshatra(planet, base, add)
        if moon_sign in SIGNS and "house_from_moon" in planet:
            expected_house = (
                (SIGNS.index(sign) - SIGNS.index(moon_sign)) % 12
            ) + 1
            if planet["house_from_moon"] != expected_house:
                add(
                    f"{base}.house_from_moon",
                    f"expected {expected_house} for {sign} from Moon {moon_sign}",
                )
        if lagna_sign in SIGNS and "house_from_lagna" in planet:
            expected_house = (
                (SIGNS.index(sign) - SIGNS.index(lagna_sign)) % 12
            ) + 1
            if planet["house_from_lagna"] != expected_house:
                add(
                    f"{base}.house_from_lagna",
                    f"expected {expected_house} for {sign} from Lagna {lagna_sign}",
                )

    for index, event in enumerate(transits.get("stationary_events") or []):
        base = f"transits.stationary_events[{index}]"
        if parse_datetime(event.get("datetime_utc")) is None:
            add(f"{base}.datetime_utc", "must be an ISO datetime")
        sign = event.get("sign")
        if moon_sign in SIGNS and sign in SIGNS and "house_from_moon" in event:
            expected_house = (
                (SIGNS.index(sign) - SIGNS.index(moon_sign)) % 12
            ) + 1
            if event["house_from_moon"] != expected_house:
                add(
                    f"{base}.house_from_moon",
                    f"expected {expected_house} for {sign} from Moon {moon_sign}",
                )
        if lagna_sign in SIGNS and sign in SIGNS and "house_from_lagna" in event:
            expected_house = (
                (SIGNS.index(sign) - SIGNS.index(lagna_sign)) % 12
            ) + 1
            if event["house_from_lagna"] != expected_house:
                add(
                    f"{base}.house_from_lagna",
                    f"expected {expected_house} for {sign} from Lagna {lagna_sign}",
                )

    for index, annual in enumerate(payload.get("annual_charts") or []):
        base = f"annual_charts[{index}]"
        start = parse_datetime(annual.get("start"))
        end = parse_datetime(annual.get("end"))
        if start and end and end <= start:
            add(base, "end must be after start")
        muntha = annual.get("muntha") or {}
        chart = annual.get("chart") or {}
        annual_lagna = (chart.get("lagna") or {}).get("sign")
        if (
            annual_lagna in SIGNS
            and muntha.get("sign") in SIGNS
            and "house_from_annual_lagna" in muntha
        ):
            expected_house = (
                (SIGNS.index(muntha["sign"]) - SIGNS.index(annual_lagna)) % 12
            ) + 1
            if muntha["house_from_annual_lagna"] != expected_house:
                add(
                    f"{base}.muntha.house_from_annual_lagna",
                    f"expected {expected_house}",
                )
        check_chart(chart, f"{base}.chart", add)

    prasna = payload.get("prasna") or {}
    prasna_chart = prasna.get("chart") or {}
    check_chart(prasna_chart, "prasna.chart", add)

    compatibility = payload.get("compatibility") or {}
    ashtakoota = compatibility.get("ashtakoota") or {}
    if ashtakoota:
        total_score = 0.0
        total_max = 0.0
        for kuta, max_value in KUTA_MAX.items():
            item = ashtakoota.get(kuta) or {}
            score = item.get("score")
            declared_max = item.get("max")
            if isinstance(score, (int, float)):
                total_score += score
            if isinstance(declared_max, (int, float)):
                if declared_max != max_value:
                    add(
                        f"compatibility.ashtakoota.{kuta}.max",
                        f"standard maximum is {max_value}, got {declared_max}",
                    )
                total_max += declared_max
            if (
                isinstance(score, (int, float))
                and isinstance(declared_max, (int, float))
                and score > declared_max + 1e-9
            ):
                add(
                    f"compatibility.ashtakoota.{kuta}.score",
                    f"score {score} exceeds maximum {declared_max}",
                )
        total = ashtakoota.get("total") or {}
        if isinstance(total.get("score"), (int, float)) and abs(
            total["score"] - total_score
        ) > 0.01:
            add(
                "compatibility.ashtakoota.total.score",
                f"expected sum {total_score}, got {total['score']}",
            )
        if isinstance(total.get("max"), (int, float)) and abs(
            total["max"] - total_max
        ) > 0.01:
            add(
                "compatibility.ashtakoota.total.max",
                f"expected sum {total_max}, got {total['max']}",
            )

    return errors


def load_example_payload():
    text = EXAMPLE.read_text(encoding="utf-8")
    match = JSON_BLOCK.search(text)
    if not match:
        raise ValueError("no JSON block found in the example")
    return json.loads(match.group(1))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="JSON payload files")
    parser.add_argument(
        "--example",
        action="store_true",
        help="validate the JSON payload inside the sample walkthrough",
    )
    args = parser.parse_args()

    payloads = []
    if args.example or not args.paths:
        payloads.append(("example", load_example_payload()))
    for raw in args.paths:
        path = Path(raw)
        payloads.append((str(path), json.loads(path.read_text(encoding="utf-8"))))

    failed = False
    for label, payload in payloads:
        errors = validate_payload(payload)
        if errors:
            failed = True
            print(f"FAILED: {label}", file=sys.stderr)
            for error in errors:
                print(f"- {error}", file=sys.stderr)
        else:
            print(f"semantics OK: {label}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
