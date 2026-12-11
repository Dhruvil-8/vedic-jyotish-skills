# PyJHora Engine Adapter Guide

Preferred calculation engine for this skill: the **PyJHora API + MCP** service
(headless PyJHora / Jagannatha Hora logic on Swiss Ephemeris).

- MCP (streamable HTTP): `https://dhruvil8-pyjhora.hf.space/mcp/` — trailing slash is canonical
- REST base: `https://dhruvil8-pyjhora.hf.space`
- Public calculation endpoints, no API key required. Free-tier fair use:
  personal/educational use, tiered per-IP rate limits apply — reuse cached
  results instead of recomputing. Commercial/bulk use is not permitted by
  the service terms; self-host the open-source code for production use.

The engine calculates; this skill interprets. Mapping its responses into the
contract below is deterministic representation conversion (sign codes, date
formats, nesting) — it is not chart calculation by the agent. Never invent a
value the engine did not return; emit a `chart-request` instead.

## Intake sequence (ask before calling)

1. **Engine choice first.** Ask whether to use this hosted endpoint
   (`dhruvil8-pyjhora.hf.space`) or the user's own engine/payload. Birth
   details are sent only after an explicit yes (privacy: they leave the
   user's machine to this public free-tier service over HTTPS).
2. **Accuracy check.** Ask for exact date, time, place and
   timezone, plus an explicit uncertainty statement — *"which detail are you
   not sure about, and by how much (±minutes)?"* Explain the drift impact
   table in `assets/intake-checklist.md` before calculating. Collect values in
   that guide's strict fill-in format (YYYY-MM-DD, HH:MM:SS 24-hour,
   ±minutes, City/State/Country, UTC offset) and **read the parsed values back
   for confirmation** — never silently reinterpret an ambiguous date/time or
   assume a timezone before calling the engine. If the time is
   unknown/very uncertain, apply the skill's gate: no Lagna/house/varga/
   dasha-date claims — partial Moon/nakshatra-level reading labelled
   low/speculative, or stop and ask for the exact time. Never default noon.
3. **Place resolution.** If only a place name was given, call `search_city`
   and use its returned coordinates + `timezone_offset_hours` verbatim.

## Call sequence for a natal reading

1. **Resolve place** (only if the user gave a place name, not coordinates):
   MCP `search_city` tool or `GET /search_city?q=<place>&limit=5` → use the
   returned `latitude`, `longitude`, `timezone_offset_hours` verbatim.
2. **Full chart**: MCP `calculate_full_chart(birth_data, profile)` or
   `POST /api/v1/chart/full`. Recommended profile (matches this skill's
   primary textbook): `{"ayanamsa": "Lahiri", "node_type": "Mean",
   "house_system": "WholeSign", "dasha_year": "Sidereal365.256363004"}`.
   Record whatever profile was actually used in `metadata` — never convert.
3. **Additional layers as the question needs** (only these — progressive
   disclosure): `get_dasha_periods` / `POST /api/v1/chart/dasha`,
   `calculate_transits` / `POST /calculate_transits`,
   `get_tajaka_annual_chart` / `POST /api/v1/chart/tajaka`,
   `get_panchanga` / `POST /api/v1/chart/panchanga`,
   `get_strengths`, `get_sphutas`, `get_doshas`, `get_argala`, `get_yogas`,
   `get_next_eclipse`, `list_eclipses`, `get_bhava_chalit_chart`,
   `match_compatibility` (confirm boy/girl mapping with
   the user **before** calling; never infer it from names or order).
4. **Validate** the assembled payload against
   `assets/schemas/chart-input.schema.json` and the semantic rules in
   `references/chart-data-contract.md` (sign/longitude, house/Lagna,
   nakshatra/pada, dasha order). On failure: emit a `chart-request`
   (`assets/schemas/chart-request.schema.json`), do not silently fix values.

## Response mapping (engine → contract)

| Engine response field | Contract path |
|---|---|
| `profile.ayanamsa / node_type / house_system / dasha_year` (+ `panchanga.ayanamsha` degrees) | `metadata.ayanamsa / node_type (lowercased) / house_system (whole_sign) / year_length_days (parse the number from dasha_year, else omit)`; set `metadata.source="api"`, `metadata.engine="PyJHora API+MCP 0.1.0 (dhruvil8-pyjhora.hf.space)"` |
| birth `date` (DD/MM/YYYY), `time`, `lat/lon`, `timezone_offset_hours` | `subject.birth.date` (ISO), `time`, `utc_offset` (`±HH:MM` formatted from the numeric offset), `place.latitude/longitude` |
| `ascendant {sign, degree, sign_degree}` | `charts.D1.lagna {longitude_deg: degree, sign, sign_degree}` |
| `planetary_table[] {name, sign, sign_degree, full_degree, house, nakshatra, nakshatra_pada, dignity, retrograde, combust, speed}` | `charts.D1.planets[] {id: lower(name), longitude_deg: full_degree, sign, sign_degree, house, nakshatra, nakshatra_pada, retrograde, combust, dignity?, speed_deg_per_day: speed}` (omit `dignity` if absent) |
| `divisional_charts.D{n} {lagna{sign,sign_degree,longitude_deg}, planets[{name,sign,sign_degree,full_degree,house}]}` | `charts.D{n}` with planet `retrograde` copied from the same planet's D-1 entry (supplied value, same body) |
| `jaimini.chara_karakas[] {rank, karaka, planet, longitude_deg, sign}` | `karakas.chara` (direct; 8-karaka scheme incl. PiK) |
| `jaimini.arudhas.A{n} {sign, lord, source_house, house_from_lagna}` | `charts.D1.arudhas` (direct) |
| `jaimini.special_lagnas {HL,GL,SL,IL,AL,UL,Karakamsa}` | `charts.D1.special_lagnas` (direct; engine `house` values for HL/GL/SL/IL are **not** house-from-Lagna — drop that field and let house counting use signs; now also VL (Vighati), PP (Pranapada), BBL (Bhrigu Bindu), VaL (Varnada Lagna = V1) plus full `varnada_lagnas` V1–V12) |
| `ashtakavarga {bav{planet:{sign:bindus}}, sav{sign:bindus}}` | `charts.D1.ashtakavarga` (direct; engine Lagna contributor is excluded — BAV here is the 7-graha grid; optional `sodhana_pindas`/`sodhita_bav` are supplied Sodhana calculation results — record as extensions, never recompute; `upagrahas {Maandi,Gulika}` in chart/full are supplementary upagraha longitudes — record as extension, not as graha houses) |
| `vimshottari_timeline` nested `{lord,start,end,antardashas[]->{...,pratyantardashas[]}}` (ISO datetimes) | `dashas.vimsottari.mahadashas` (direct). Set `seed_reference="Moon"`, `seed_nakshatra`/`seed_lord` from the D-1 Moon entry. `current`: pick the MD/AD/PD containing `as_of` by comparing supplied start/end dates. |
| Other dasha systems (`/chart/dasha` periods) | Store under `dashas.rasi.<System>` / `dashas.conditional[]` extensions with engine provenance; interpret from there. Includes Panchasvara, Karana Chathuraseethi, Ashtakavarga dasha, Yoga Vimsottari, Nirayana, Navamsa, Karaka Kendradi, and Chakra. Depth/serializer support varies by system — check `/api/v1/capabilities`. |
| `chart/full` response `transits` block (live at call time; omit the `transits` module only for chart-only calls) or `POST /calculate_transits` (`transit_planets[]` with `house_from_lagna/moon`, `natal_*_sign`) | `transits {as_of (ISO — live block's `as_of_utc`, or transit_date/time/offset for a specific moment), reference {natal_moon_sign, natal_lagna_sign, natal_moon_nakshatra}, planets[] {id, longitude_deg: full_degree, sign, house_from_moon, house_from_lagna, retrograde}}` — a natal reading needs no separate transit call unless a specific moment is required |
| `/chart/tajaka` (`annual_lagna`, `planets[]`, `sahams{}`) | `annual_charts[] {system:"tajaka", year: target_year, start: varsha_pravesh date, chart:{lagna, planets (house ← house_from_annual_lagna)}, sahams: {name: longitude_deg}, muntha?, varshesha?}` — Muntha sign = lagna sign advanced one sign per completed year (symbolic counting from supplied Lagna); Varshesha planet from `lord_of_the_year_raw` only if it parses to a planet index, else omit. |
| `/chart/strength` (`shadbala{...}`, `bhava_bala`, `vimshopaka_*`, `panchavargeeya_bala`, `dwadasavargeeya_bala`, `harsha_bala`, `bhava_drishti_bala`, `aspect_relationship`) | `strength.shadbala` (direct totals/components); remaining blocks under `strength` extensions with engine provenance (supplied values — do not recompute or re-band them) |
| `/match/compatibility` North (`kootas{varna:{score,max},...}`, `total_score`) | `compatibility.ashtakoota {Varna:{score,max}, ..., total:{score:total_score, max:36}}`; `person_a/person_b` profiles from each chart's Moon (sign/nakshatra/pada). South method: store porutham flags under `compatibility.doshas[]` extensions. |
| `/chart/bhava-chalit` (`houses[]{house,begin/madhya/end,planets[]}`) | Extension only (reading `limits` note): bhava-madhya spans are supplied supplementary data. This skill's house system stays **whole-sign** — never reassign planet houses from bhava spans or switch the reading to bhava-chalit. |
| `/chart/eclipse`, `/chart/eclipses`, `/chart/panchanga` (incl. `durmuhurtam`, `shubha_hora` limbs), `/chart/muhurta` | No dedicated schema block: record as `transits` extension / reading `limits` and timing evidence (`eclipses` lists eclipses *visible at the place*; panchanga limbs include `choghadiya` (North Indian) and `gauri_choghadiya` (engine Gauri tables)). Never relay engine eclipse/dosha *texts* as verdicts. |

## MCP client configuration (example)

```json
{
  "mcpServers": {
    "pyjhora": { "url": "https://dhruvil8-pyjhora.hf.space/mcp/" }
  }
}
```

## Conventions & limitations (state these in readings when relevant)

- **Whole-sign houses only** for interpretation on this engine path
  (`house_system: WholeSign`). Bhava-madhya spans are available via
  `/chart/bhava-chalit` as supplementary supplied data, but readings stay
  whole-sign — never reassign houses from bhava spans or convert systems.
- **Varga conventions:** the engine's wrapper implements PVR Ch.6 starting-sign
  rules per varga (incl. D2 Hora fixed Leo/Cancer, D10 odd-self/even-9th,
  D30 Trimsamsa parts). Verified parity with the Rust VedicJyotish backend on
  a test chart for Lagna/Sun/Moon in all 19 vargas; two flagged micro-diffs:
  D2 Rāhu body, and D27 (PVR worked example vs its own stated rule).
- **Ayanamsa/node/year-length** come from the profile the engine echoes —
  record them in `metadata` exactly; do not convert between them.
- **Engine texts are not evidence:** `yogas`/`doshas` endpoint identifications
  may be used as supplied flags and cross-checked against placements, but
  interpretation must follow this skill's references, not engine prose.
- **Rate limits:** chart endpoints are capped per IP (free tier). On `429`,
  wait for `Retry-After` and reuse cached results; on repeated blocks, tell
  the user and offer a partial reading from already-fetched data.
- **Longevity endpoint exists but is unused by this skill:** the engine exposes
  `/chart/longevity` (Alpayu/Madhyayu/Poornayu classification) for API
  completeness. This skill's scope excludes death timing and longevity
  prediction, so never call it for a reading or present its values as a
  lifespan prediction.
