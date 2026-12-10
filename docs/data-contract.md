# Data Contract

The authoritative field-by-field guide is
[`references/chart-data-contract.md`](../.agents/skills/vedic-jyotish/references/chart-data-contract.md).
This page explains the contract's role and lifecycle.

## Why a contract

Interpretation is only as good as its input. A contract makes the input:

- **explicit** about ayanamsa, zodiac, house system, and node type;
- **auditable**, with provenance and generation time;
- **portable** across MCP servers and APIs;
- **safe**, because missing or inconsistent data produces a request rather than a
  fabrication.

## Three schemas

| Schema | Role |
| :--- | :--- |
| `chart-input.schema.json` | Calculated chart data. |
| `chart-request.schema.json` | A structured request for missing or corrected data. |
| `interpretation-output.schema.json` | A traceable reading with evidence and confidence. |

## Accepted input formats

| Input | Accepted | Handling |
| :--- | :--- | :--- |
| MCP/API JSON | Yes | Map to the schema and validate. |
| User JSON matching the schema | Yes | Validate; set `metadata.source` to `user`. |
| Partial JSON | Yes, labelled | Request missing paths and lower confidence. |
| PDF, screenshot, or prose chart | Not directly | Transcribe only explicit values into the contract; never OCR silently, infer, or fill gaps. |
| Date, time, and place only | Only through an MCP/API calculator | The agent never casts the chart itself. |

A PDF or a paragraph is not a calculated payload. If it contains a clear chart
table, the explicit values may be transcribed and then validated; anything
missing is requested, not invented. See
[`../.agents/skills/vedic-jyotish/assets/input-conversion-guide.md`](../.agents/skills/vedic-jyotish/assets/input-conversion-guide.md).

If you do not have a calculated chart yet, see
[`../.agents/skills/vedic-jyotish/assets/chart-calculation-guide.md`](../.agents/skills/vedic-jyotish/assets/chart-calculation-guide.md).

## Required conventions

- `zodiac`: `sidereal`
- `house_system`: `whole_sign`
- `ayanamsa`: a non-empty name
- `node_type`: `mean` or `true`
- Birth data with coordinates, or a fully calculated chart

If the source uses tropical zodiac or Placidus houses, the agent stops and asks
for compatible data. It does not convert.

## Required data by question

| Question | Minimum | Recommended |
| :--- | :--- | :--- |
| General natal | D-1 | D-9, karakas, dashas |
| Life area | D-1 + domain varga | karakas, arudhas, special lagnas |
| Timing | D-1 + domain varga + dashas | transits, annual chart |
| Compatibility | two Moon profiles + Ashtakoota scores | D-1, D-9, UL, DK, dashas |
| Muhurta | proposed moment + panchanga + Lagna | hora, tara, first dasha |
| Prasna | question + moment + chart + matter house | Tajaka aspects, sahams |
| Mundane | relevant national/event chart | annual charts, transits |

## Missing-data protocol

1. Name the missing field by JSON path.
2. Explain which claim depends on it.
3. Offer a labelled partial reading if useful.
4. Request the data with `chart-request.schema.json`.
5. Do not fabricate.

## Inconsistent data

Report the exact path and the conflict. Do not “fix” a longitude, sign, house, or
dasha date. Ask the source to resolve it.

## Birth-time sensitivity

The payload carries `birth_time_uncertainty_minutes`. The agent uses it to grade
confidence and to decide which vargas and dashas are safe to interpret. It never
rectifies a birth time. See the contract reference for the sensitivity table.

## Versioning

- The current contract version is `2.0`.
- Additive, backward-compatible fields may ship in a minor release.
- Breaking changes bump the major version and require a migration note in
  `CHANGELOG.md`.
- Deprecated fields remain documented for at least one minor release.

## Validation

```bash
python scripts/validate_schemas.py
python scripts/validate_chart_semantics.py tests/fixtures/minimal-chart.json
```

Schema validation checks shape and types. Semantic validation checks agreement
between sign and longitude, house and Lagna, dasha order, karaka order, SAV totals,
and kuta totals. Neither tool calculates a chart.
