# Chart Data Contract

This skill interprets calculated chart data. It never calculates it.

The contract exists so that an MCP server, an astrology API, or a user can hand
the agent a complete, auditable payload. If a required field is missing, the
agent asks for it; it does not estimate, interpolate, or recall it from memory.

**Normative schemas:**

- `assets/schemas/chart-input.schema.json` — a calculated chart payload.
- `assets/schemas/chart-request.schema.json` — a request for missing data.
- `assets/schemas/interpretation-output.schema.json` — the structured reading.

**Tradition lock:** the payload must describe a Vedic sidereal chart interpreted
with whole-sign bhavas. Western tropical charts, Placidus houses, outer planets,
and non-Vedic divisional systems are out of scope.

---

## Contents

1. Core principles
2. Top-level structure
3–18. Metadata, subject, charts, lagna, planets, houses, karakas, arudhas,
   special lagnas, strength, dashas, transits, annual charts, compatibility,
   muhurta, prasna
19. Missing-data protocol
20. Birth-time sensitivity
21. Validation rules
22. Examples
23. What the agent must never do
24. Source notes

---

## 1. Core Principles

1. **Data in, interpretation out.** The agent receives positions and returns
   meaning.
2. **No hidden calculation.** If the payload does not contain a value, the agent
   does not derive it.
3. **No silent correction.** If the data looks inconsistent, report it; do not
   “fix” it.
4. **Conventions are explicit.** Ayanamsa, house system, node type, and varga
   conventions are named in the payload.
5. **Provenance is preserved.** Every chart says which engine and which settings
   produced it.
6. **Uncertainty is data.** Birth-time uncertainty and missing fields travel with
   the chart and lower confidence.

---

## 2. Top-Level Structure

```json
{
  "schema_version": "2.0",
  "metadata": {},
  "subject": {},
  "charts": {},
  "karakas": {},
  "strength": {},
  "dashas": {},
  "transits": {},
  "annual_charts": [],
  "compatibility": {},
  "muhurta": {},
  "prasna": {}
}
```

### Required

- `schema_version`
- `metadata`
- `subject`
- `charts.D1`

### Optional by query type

| Query | Required sections | Optional but recommended |
| :--- | :--- | :--- |
| General natal | `charts.D1` | `charts.D9`, `karakas`, `dashas` |
| Life area | `charts.D1` + the domain varga | `karakas`, arudhas, special lagnas |
| Timing | `charts.D1` + domain varga + `dashas` | `transits`, `annual_charts` |
| Compatibility | two charts + `compatibility` | `dashas` for both |
| Muhurta | `muhurta` + `charts.D1` of the native | panchanga, tara, hora |
| Prasna | `prasna` | Tajaka yogas, sahams |
| Mundane | the relevant national or event chart | annual charts, transits |

---

## 3. Metadata

```json
{
  "source": "mcp",
  "engine": "Jyotish MCP v1.4",
  "generated_at": "2026-12-10T10:00:00Z",
  "zodiac": "sidereal",
  "ayanamsa": "Lahiri",
  "ayanamsa_degrees": 24.18,
  "house_system": "whole_sign",
  "node_type": "true",
  "year_length_days": 365.2425,
  "varga_conventions": {
    "D2": "Parashari",
    "D3": "Parashari",
    "D24": "Parashari",
    "D30": "Parashari"
  },
  "birth_time_uncertainty_minutes": 5,
  "timezone": "Asia/Kolkata",
  "notes": "Birth time from hospital record."
}
```

### Required metadata fields

| Field | Type | Notes |
| :--- | :--- | :--- |
| `source` | enum | `mcp`, `api`, `user`, `document`, `demo` |
| `zodiac` | enum | Must be `sidereal` |
| `ayanamsa` | string | For example `Lahiri`, `Raman`, `KP`, `Pushya-paksha` |
| `house_system` | enum | Must be `whole_sign` for this skill |
| `node_type` | enum | `mean` or `true` |

### Optional metadata

- `ayanamsa_degrees` — the offset used.
- `engine` — the calculation engine.
- `generated_at` — ISO 8601 timestamp.
- `year_length_days` — 365.2425 (true solar) or 360 (savana), as used.
- `varga_conventions` — per-varga convention names.
- `birth_time_uncertainty_minutes` — non-negative number.
- `timezone` — IANA zone.
- `notes` — provenance notes.

**Rule:** if `house_system` is not `whole_sign`, stop and request whole-sign
data. Do not convert house systems yourself.

---

## 4. Subject and Birth Data

```json
{
  "name": "Example Native",
  "sex": "unspecified",
  "birth": {
    "date": "1990-01-01",
    "time": "12:34:56",
    "timezone": "Asia/Kolkata",
    "utc_offset": "+05:30",
    "datetime_utc": "1990-01-01T07:04:56Z",
    "julian_day_ut": 2447892.795,
    "place": {
      "name": "Delhi, India",
      "latitude": 28.6139,
      "longitude": 77.2090,
      "altitude_m": 216
    }
  }
}
```

### Required when birth data is supplied

- `birth.date`
- `birth.time`
- `birth.timezone` or `birth.utc_offset`
- `birth.place.latitude`
- `birth.place.longitude`

A fully calculated chart may omit `subject.birth`. Birth data is for provenance
and calculation by the source engine, not for the agent to calculate from.

### Recommended

- `birth.datetime_utc`
- `birth.julian_day_ut`
- `birth.place.name`
- `birth.place.altitude_m`

**Rule:** the agent does not convert local time to UTC, resolve daylight saving,
or geocode a place. Those are calculation tasks. If only a city name is given
without coordinates, request the coordinates or a calculated chart.

### If the birth time is unknown

Do not insert a placeholder time (noon, sunrise, or 00:00). Ask for:

1. the exact time;
2. the source of the time;
3. an uncertainty window in minutes;
4. whether the user knows only a range.

If the time is truly unknown, request a non-timed or rectified chart from the
source. Do not interpret Lagna, houses, vargas, or dasha dates from a guessed
time. A Moon-sign or nakshatra-level reading may be possible if the source
supplies it; label it partial and downgrade confidence.

**Never** rectify a birth time by matching known events. That is a specialized
calculation and interpretation task for a qualified human astrologer.

---

## 5. Charts and Vargas

`charts` is an object keyed by varga name:

```json
{
  "D1": { "lagna": {}, "planets": [], "houses": [], "arudhas": {}, "special_lagnas": {}, "ashtakavarga": {}, "yogas": [] },
  "D9": { "lagna": {}, "planets": [], "houses": [] },
  "D10": { "lagna": {}, "planets": [], "houses": [] }
}
```

### Supported keys

`D1`, `D2`, `D3`, `D4`, `D5`, `D6`, `D7`, `D8`, `D9`, `D10`, `D11`, `D12`,
`D16`, `D20`, `D24`, `D27`, `D30`, `D40`, `D45`, `D60`.

Use the exact key. Do not invent a varga.

### Each chart object

| Field | Required | Notes |
| :--- | :--- | :--- |
| `lagna` | Yes | The varga ascendant |
| `planets` | Yes | Nine grahas in a complete payload; partial payloads are allowed but lower confidence |
| `houses` | Recommended | Twelve whole-sign bhavas |
| `arudhas` | Optional | A1–A12 |
| `special_lagnas` | Optional | AL, UL, HL, GL, SL, BL, Paaka, Karakamsa |
| `ashtakavarga` | Optional | BAV, SAV, kakshya |
| `yogas` | Optional | Named combinations with factors |

**Rule:** every varga has its own Lagna. Never transplant the D-1 Lagna into a
varga.

---

## 6. Lagna Object

```json
{
  "longitude_deg": 100.123,
  "sign": "Cn",
  "sign_degree": 10.123,
  "nakshatra": "Pushya",
  "nakshatra_pada": 3,
  "lord": "Moon"
}
```

### Required

- `longitude_deg` — 0 ≤ x < 360, sidereal.
- `sign` — one of `Ar`, `Ta`, `Ge`, `Cn`, `Le`, `Vi`, `Li`, `Sc`, `Sg`, `Cp`, `Aq`, `Pi`.

### Recommended

- `sign_degree` — 0 ≤ x < 30.
- `nakshatra` — one of the 27.
- `nakshatra_pada` — 1–4.
- `lord` — the sign lord.

**Validation:** `sign` must equal the sign of `longitude_deg`. If it does not,
report a data inconsistency; do not silently correct it.

---

## 7. Planet Object

```json
{
  "id": "saturn",
  "name": "Saturn",
  "longitude_deg": 305.42,
  "latitude_deg": -1.2,
  "speed_deg_per_day": 0.03,
  "sign": "Aq",
  "sign_degree": 5.42,
  "house": 8,
  "nakshatra": "Dhanishta",
  "nakshatra_pada": 4,
  "nakshatra_lord": "Mars",
  "retrograde": false,
  "combust": false,
  "dignity": "own",
  "vargottama": false,
  "avastha": {
    "age": "Mrita",
    "alertness": "Jaagrita",
    "mood": "Swastha",
    "activity": "Sayana"
  }
}
```

### Required

- `id` — `sun`, `moon`, `mars`, `mercury`, `jupiter`, `venus`, `saturn`, `rahu`, `ketu`.
- `longitude_deg` — 0 ≤ x < 360.
- `sign`.
- `retrograde` — boolean.

### Recommended

- `house` — whole-sign; if absent, count it from the supplied Lagna and sign.
- `name`
- `latitude_deg`
- `speed_deg_per_day`
- `sign_degree`
- `nakshatra`
- `nakshatra_pada`
- `nakshatra_lord`
- `combust`
- `dignity` — `exalted`, `moolatrikona`, `own`, `friend`, `neutral`, `enemy`, `debilitated`.
- `vargottama`
- `avastha`

**Rule:** the `house` field is whole-sign. If the source gives bhava madhya or a
non-whole-sign house, do not use it.

---

## 8. House Object

```json
{
  "number": 8,
  "sign": "Aq",
  "lord": "Saturn",
  "cusp_deg": 305.42,
  "occupants": ["Saturn"],
  "aspects": [
    { "planet": "Jupiter", "type": "graha_drishti", "strength": "full" }
  ]
}
```

### Required

- `number` — 1–12.
- `sign`.
- `lord`.

### Optional

- `cusp_deg`
- `occupants`
- `aspects`

**Rule:** houses are counted from the chart's Lagna. Do not use a different
reference inside the same `houses` array without saying so.

---

## 9. Karakas

```json
{
  "chara": [
    { "rank": 1, "karaka": "AK", "planet": "Jupiter", "longitude_deg": 250.5, "sign": "Sg" },
    { "rank": 2, "karaka": "AmK", "planet": "Mercury", "longitude_deg": 210.2, "sign": "Sc" }
  ],
  "sthira": {
    "father": "Sun",
    "mother": "Moon",
    "sibling": "Mars",
    "spouse": "Venus",
    "child": "Jupiter"
  },
  "naisargika": {
    "marriage": "Venus",
    "progeny": "Jupiter",
    "career": "Saturn",
    "wealth": "Jupiter"
  }
}
```

### Chara karaka requirements

- The order is **AK, AmK, BK, MK, PiK, PK, GK, DK**.
- Rahu's degree is measured from the end of its rasi.
- Ketu is excluded.
- `rank` is 1–8.
- `planet` is the graha name.
- `longitude_deg` and `sign` are the D-1 values used.

If the payload omits chara karakas, the agent may ask for them. It must not
compute them from degrees.

---

## 10. Arudhas

```json
{
  "A1": { "sign": "Le", "lord": "Sun", "source_house": 1, "exception_applied": false },
  "A7": { "sign": "Cp", "lord": "Saturn", "source_house": 7, "exception_applied": true },
  "A12": { "sign": "Pi", "lord": "Jupiter", "source_house": 12, "exception_applied": false }
}
```

### Required

- `A1` and `A12`.
- `sign`.
- `lord`.
- `source_house`.

### Recommended

- `A2` through `A11`.
- `exception_applied` — true if the 1st/7th exception was used.
- `house_from_lagna`.
- `pada` or longitude, if the source supplies it.

**Rule:** A1 is AL and A12 is UL. Do not confuse the arudha number with the
house number.

---

## 11. Special Lagnas

```json
{
  "AL": { "sign": "Le", "longitude_deg": 130.2, "house": 2 },
  "UL": { "sign": "Pi", "longitude_deg": 350.1, "house": 9 },
  "HL": { "sign": "Vi", "longitude_deg": 160.3, "house": 3 },
  "GL": { "sign": "Sc", "longitude_deg": 220.4, "house": 5 },
  "SL": { "sign": "Ta", "longitude_deg": 50.6, "house": 11 },
  "BL": { "sign": "Ar", "longitude_deg": 10.1, "house": 10 },
  "Paaka": { "sign": "Sg", "longitude_deg": 250.2, "house": 6 },
  "Karakamsa": { "sign": "Vi", "longitude_deg": 170.5, "house": 3 }
}
```

### Required when used

- `sign`.
- `longitude_deg` or `house`.

**Rule:** special lagnas are calculated points. Use supplied values only. Do not
derive HL from the Sun or GL from the sunrise.

---

## 12. Strength Data

Strength data lives in two places: shadbala and vimshopaka are top-level under
`strength`; ashtakavarga is per chart, because BAV, SAV, and kakshya are
chart-specific.

```json
{
  "strength": {
    "shadbala": {
      "Sun": { "total_rupas": 5.2, "rank": 3 }
    },
    "vimshopaka": {
      "Sun": { "score": 12.5, "group": "Shodasavarga" }
    }
  },
  "charts": {
    "D1": {
      "ashtakavarga": {
        "bav": {
          "Sun": { "Ar": 4, "Ta": 5, "Ge": 3, "Cn": 6, "Le": 2, "Vi": 4, "Li": 5, "Sc": 3, "Sg": 4, "Cp": 5, "Aq": 2, "Pi": 4 }
        },
        "sav": { "Ar": 28, "Ta": 31, "Ge": 24, "Cn": 35, "Le": 22, "Vi": 29, "Li": 32, "Sc": 26, "Sg": 30, "Cp": 27, "Aq": 25, "Pi": 33 },
        "kakshya": [
          { "planet": "Saturn", "sign": "Aq", "kakshya_lord": "Jupiter", "bindu": true }
        ]
      }
    }
  }
}
```

### Rules

- BAV values are 0–8 per sign per planet.
- SAV values are 0–56 per sign; a complete SAV totals 337.
- Shadbala is in rupas, as supplied.
- Do not convert one strength system into another.
- Do not compute a bindu, a kakshya, or a vimshopaka score.

---

## 13. Dashas

```json
{
  "vimsottari": {
    "seed_reference": "Moon",
    "seed_nakshatra": "Rohini",
    "seed_lord": "Moon",
    "balance": { "lord": "Mars", "years": 3.2, "start": "1990-01-01", "end": "1993-03-15" },
    "mahadashas": [
      {
        "lord": "Mars",
        "start": "1986-03-15",
        "end": "1993-03-15",
        "antardashas": [
          { "lord": "Mars", "start": "1990-01-01", "end": "1990-07-10" }
        ]
      }
    ],
    "current": {
      "as_of": "1990-03-01",
      "mahadasha": "Mars",
      "antardasha": "Mars",
      "pratyantardasha": "Mars"
    }
  },
  "conditional": [
    {
      "name": "Ashtottari",
      "condition_met": true,
      "controlling_planet": "Rahu",
      "current_period": { "lord": "Venus", "start": "2024-01-01", "end": "2025-06-01" }
    }
  ],
  "rasi": {
    "narayana": { "D1": { "current": { "sign": "Sg", "start": "2024-01-01", "end": "2030-01-01" } } }
  }
}
```

### Required when timing

- The dasha system name.
- The current mahadasha, antardasha, and (if available) pratyantardasha.
- Start and end dates.
- The `as_of` date.

### Recommended

- The full sequence, so the agent can see the order.
- The balance at birth.
- Conditional dasha status.
- Rasi dasha tables.

**Rules:**

- Do not calculate a dasha date.
- Do not adjust a date for birth-time error unless the source supplies the
  adjusted date.
- Do not mix the year lengths of two dasha systems.
- If the dasha table is incomplete, ask for the missing periods.

---

## 14. Transits

```json
{
  "as_of": "2026-12-10T12:00:00Z",
  "reference": {
    "natal_moon_sign": "Ta",
    "natal_lagna_sign": "Cn",
    "natal_moon_nakshatra": "Rohini"
  },
  "planets": [
    {
      "id": "saturn",
      "longitude_deg": 320.1,
      "sign": "Aq",
      "house_from_moon": 10,
      "house_from_lagna": 8,
      "nakshatra": "Purva Bhadrapada",
      "pada": 1,
      "retrograde": false,
      "stationary": false,
      "murthi": "Swarna",
      "tara": "Sampat",
      "vedha": { "obstructed": false, "by": null },
      "bav": 5,
      "sav": 32,
      "kakshya_lord": "Mercury",
      "kakshya_bindu": true
    }
  ],
  "vedha_pairs": [],
  "stationary_events": [
    {
      "planet": "Saturn",
      "type": "stationary_direct",
      "datetime_utc": "2026-11-28T00:00:00Z",
      "sign": "Cn",
      "house_from_moon": 3,
      "house_from_lagna": 1
    }
  ],
  "sbc": {
    "available": false,
    "vedhas": []
  }
}
```

### Required when timing

- `as_of`.
- The natal reference signs and nakshatra.
- Each transiting planet's sign and house from the relevant reference.

### Recommended

- Nakshatra and pada.
- Retrograde and stationary flags.
- Murthi.
- Tara.
- Vedha.
- BAV, SAV, kakshya.
- Stationary events, if the source calculates them.
- SBC vedhas, if the source calculates them.

**Rules:**

- The agent does not compute a transit position or a sign-entry date.
- The agent does not compute murthi, tara, vedha, kakshya, or a station date.
- The agent does not cast a transit chart for a future date; it asks the source.

---

## 15. Annual Charts

```json
{
  "annual_charts": [
    {
      "system": "tajaka",
      "year": 2026,
      "start": "2026-03-01T08:00:00Z",
      "end": "2027-03-01T08:00:00Z",
      "chart": { "lagna": {}, "planets": [], "houses": [] },
      "muntha": { "sign": "Ge", "house_from_annual_lagna": 8, "lord": "Mercury" },
      "varshesha": { "planet": "Mars", "panchavargiya_bala": 12.5, "candidates": [] },
      "sahams": { "Punya": 123.4, "Vivaha": 45.6 },
      "dashas": {}
    }
  ]
}
```

### Required when using an annual chart

- `system` — `tajaka` or `tithi_pravesha`.
- `year`.
- `start` and `end`.
- `chart`.
- `muntha` for Tajaka.
- `varshesha` or the year lord for the chosen system.

### Recommended

- Sahams.
- Annual dashas (Patyayini, Mudda, Varsha Narayana).
- Panchavargiya Bala and Harsha Bala.

**Rule:** do not mix Tajaka and Tithi Pravesha year lords. State which system
the payload uses.

---

## 16. Compatibility

```json
{
  "compatibility": {
    "person_a": { "label": "A", "moon_sign": "Ta", "moon_nakshatra": "Rohini", "moon_pada": 2 },
    "person_b": { "label": "B", "moon_sign": "Vi", "moon_nakshatra": "Hasta", "moon_pada": 4 },
    "ashtakoota": {
      "Varna": { "score": 1, "max": 1 },
      "Vashya": { "score": 2, "max": 2 },
      "Tara": { "score": 2, "max": 3 },
      "Yoni": { "score": 3, "max": 4 },
      "Graha_Maitri": { "score": 4, "max": 5 },
      "Gana": { "score": 5, "max": 6 },
      "Bhakoot": { "score": 7, "max": 7 },
      "Nadi": { "score": 8, "max": 8 },
      "total": { "score": 32, "max": 36 }
    },
    "doshas": [
      { "name": "Kuja", "present": true, "cancelled": false, "note": "Mars in the 7th from Lagna; cancellation not supplied." }
    ],
    "dasha_sync": [
      { "period": "2026-2027", "person_a": "7th lord AD", "person_b": "UL lord MD", "support": "high" }
    ]
  }
}
```

### Required when matching

- Both Moon signs, nakshatras, and padas.
- The eight kuta scores and the total.
- Dosha flags, if the source provides them.

**Rule:** the agent does not compute a kuta, a Bhakoot axis, a Nadi assignment,
or a dosha. It interprets the supplied values and flags missing cancellation
rules.

---

## 17. Muhurta

```json
{
  "muhurta": {
    "purpose": "marriage",
    "moment": { "datetime_utc": "2027-02-14T10:30:00Z", "place": {} },
    "panchanga": {
      "tithi": "Shukla Dashami",
      "vara": "Sunday",
      "nakshatra": "Rohini",
      "yoga": "Shubha",
      "karana": "Gara"
    },
    "lagna": { "sign": "Ta", "longitude_deg": 45.2 },
    "hora_lord": "Venus",
    "tara": "Sampat",
    "first_dasha": { "lord": "Venus", "start": "2027-02-14", "end": "2047-02-14" },
    "evaluation": {
      "favourable": ["Rohini", "Venus hora", "Sampat tara"],
      "unfavourable": ["8th house occupied"]
    }
  }
}
```

### Required when judging a muhurta

- The purpose.
- The exact moment and place.
- Panchanga.
- Lagna.
- Hora lord.
- Tara from the native's janma nakshatra.
- The first dasha.

**Rule:** the agent never selects a muhurta by hand. It interprets a proposed
moment or compares supplied options.

---

## 18. Prasna

```json
{
  "prasna": {
    "question": "Will the partnership agreement be signed this month?",
    "moment": { "datetime_utc": "2026-12-10T12:00:00Z", "place": {} },
    "chart": { "lagna": {}, "planets": [], "houses": [] },
    "matter_house": 7,
    "moon": { "sign": "Vi", "nakshatra": "Hasta", "pada": 4 },
    "ithasala": [
      { "planet_a": "Mercury", "planet_b": "Jupiter", "type": "Vartamaana" }
    ],
    "eesarpha": [],
    "sahams": { "Vivaha": 45.6 }
  }
}
```

### Required when interpreting prasna

- The question.
- The exact moment and place.
- The chart.
- The matter house.

**Rule:** the agent never casts a prasna chart. If the payload lacks one, it
asks for a calculated chart; it does not use the current time as a substitute.

---

## 19. Missing Data Protocol

When data is missing:

1. **Name the missing field by JSON path** — for example,
   `charts.D10.lagna`, `dashas.vimsottari.current`, or
   `transits.planets[0].murthi`.
2. **Explain why it matters** — which technique or claim depends on it.
3. **Offer the best partial reading** — clearly labelled and lower confidence.
4. **Request the missing data** using `assets/schemas/chart-request.schema.json`.
5. **Do not fabricate** a value, a date, a sign, or a nakshatra.

### If the user gives only birth details

- If an MCP/API tool is connected, call it with the birth details.
- If no tool is connected, do not calculate. Ask the user to supply a calculated
  chart or connect a tool.
- If the user cannot supply data, explain the limitation and offer general
  educational information that does not depend on the chart.

### If the payload is internally inconsistent

- Report the conflict precisely.
- Ask the source to resolve it.
- Do not silently “fix” a longitude, sign, house, or dasha date.

---

## 20. Birth-Time Sensitivity

Use the payload's `birth_time_uncertainty_minutes` to grade confidence.

| Factor | Approximate sensitivity |
| :--- | :--- |
| Lagna | 1° per ~4 minutes |
| D-10 Lagna | Flips every ~12 minutes |
| D-12 Lagna | Flips every ~10 minutes |
| D-24 Lagna | Flips every ~5 minutes |
| D-60 Lagna | Flips every ~2 minutes |
| Hora Lagna (HL) | 1° per ~2 minutes |
| Ghati Lagna (GL) | 1° per ~48 seconds |
| Vimsottari dasha | Shifts ~ (m × n) / 4 days for m minutes of error and an n-year first dasha |
| Kalachakra dasha | More sensitive; avoid fine periods unless the birth time is verified |

### Confidence rules

- 0–2 minutes: most vargas usable; still verify D-60.
- 3–10 minutes: use D-1, D-9, D-3, D-10 with care; downgrade D-24, D-30, D-40,
  D-45, D-60.
- 11–30 minutes: prioritise D-1 and D-9 only; avoid precise dasha dates.
- More than 30 minutes: treat the Lagna and all higher vargas as uncertain; ask
  for rectification.

**Never** “rectify” a birth time by matching known events. That is a specialized
calculation and interpretation task for a qualified human astrologer.

---

## 21. Validation Rules

The agent should validate what it can without calculating:

- `longitude_deg` is 0 ≤ x < 360.
- `sign_degree` is 0 ≤ x < 30.
- `sign` matches `longitude_deg` (whole-sign).
- `house` is 1–12.
- `nakshatra_pada` is 1–4.
- BAV values are 0–8.
- SAV values are 0–56.
- Dasha periods are in chronological order and do not overlap.
- Arudha keys are A1–A12.
- Chara karaka ranks are 1–8 and follow the AK order.
- Ayanamsa and house system are stated.
- `schema_version` is supported.

If validation fails, report the exact path and the expected range. Do not
continue as if the data were valid.

---

## 22. Minimal and Rich Examples

### Minimal general reading

```json
{
  "schema_version": "2.0",
  "metadata": {
    "source": "user",
    "zodiac": "sidereal",
    "ayanamsa": "Lahiri",
    "house_system": "whole_sign",
    "node_type": "true"
  },
  "subject": {
    "birth": {
      "date": "1990-01-01",
      "time": "12:34:56",
      "timezone": "Asia/Kolkata",
      "place": { "latitude": 28.6139, "longitude": 77.2090 }
    }
  },
  "charts": {
    "D1": {
      "lagna": { "longitude_deg": 100.1, "sign": "Cn", "sign_degree": 10.1 },
      "planets": [
        { "id": "sun", "longitude_deg": 280.1, "sign": "Cp", "house": 7, "retrograde": false }
      ]
    }
  }
}
```

### Rich timing payload

A rich payload adds:

- all nine planets with nakshatras and avasthas;
- D-9 and the domain varga;
- chara karakas and arudhas;
- BAV, SAV, and kakshya;
- the full Vimsottari table and the current period;
- transits with murthi, tara, vedha, and ashtakavarga;
- the annual chart, if the question is year-specific.

---

## 23. What the Agent Must Never Do

- Calculate a longitude, Lagna, nakshatra, pada, varga, arudha, karaka, dasha,
  transit, ashtakavarga value, kuta score, panchanga element, or muhurta.
- Convert ayanamsas.
- Convert house systems.
- Rectify a birth time.
- Fill a missing value with a plausible one.
- Use a Western chart as if it were sidereal Vedic data.
- Mix Tajaka and Parashari aspects silently.
- Present a calculated value as its own work.

If the payload does not support a claim, the correct answer is **ask**, not
invent.

---

## 24. Source Notes

- The calculation/interpretation boundary is this skill's design principle,
  reinforced by the textbook's warnings about birth-time error and rational
  analysis: chs. 32–33, printed pp. 420–449.
- The whole-sign house system and Vedic sidereal zodiac are standard for the
  Parashari approach used in the primary source.
- The varga list follows the textbook ch. 6, pp. 51–66.
- The dasha list follows the textbook chs. 16–24, pp. 209–313.
- The transit fields follow the textbook chs. 25–26, pp. 314–364.
- The Tajaka fields follow the textbook chs. 27–31, pp. 367–416.
- The muhurta fields follow the textbook ch. 36, pp. 471–481.
- The Ashtakoota field names are standard classical/regional practice; the
  primary textbook does not cover them.
