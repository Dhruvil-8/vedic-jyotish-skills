# Vedic Jyotish Agent Skill

An open-source, **calculation-free** interpretation skill for Vedic Jyotish,
built on the [Agent Skills](https://agentskills.io/) open standard.

[![CI](https://github.com/Dhruvil-8/vedic-jyotish-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/Dhruvil-8/vedic-jyotish-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-spec%20compliant-blue)](https://agentskills.io/)

The agent receives calculated chart data from a Jyotish MCP server, API, or
structured user payload and interprets it with classical Parashari, Jaimini, and
Tajaka principles. It never calculates planetary positions, lagnas, nakshatras,
vargas, dashas, transits, ashtakavarga, or compatibility scores.

## Install

```bash
npx skills add Dhruvil-8/vedic-jyotish-skills --skill vedic-jyotish
```

Works in Claude Code, OpenCode, Cursor, Codex, and other Agent
Skills-compatible runtimes. Preview what will be installed first with
`npx skills add Dhruvil-8/vedic-jyotish-skills --list`.

> [!IMPORTANT]
> **AI-generated content — not professional advice.** This skill produces
> AI-generated interpretations of traditional Jyotish symbolism. It is for
> education and reflection only. It is not medical, psychological, legal, or
> financial advice, and it must not be used as the sole basis for a critical
> decision. Astrology is symbolic, not scientifically validated. The model can
> misread data, hallucinate details, or make mistakes. For health, safety, legal,
> or financial concerns, consult a qualified professional. See
> [`DISCLAIMER.md`](DISCLAIMER.md).

> [!WARNING]
> **LLM-generated; professional review pending.** The reference material,
> examples, and code were produced with large language model assistance. They
> have not been written, checked, or certified by a professional astrologer, and
> a qualified Jyotishi review is pending. Verify claims against the cited sources
> before relying on them.

## Why this skill exists

Large language models are unreliable at astronomical arithmetic: ephemeris
lookups, ayanamsa offsets, divisional-chart longitudes, and dasha date math. They
are much better at structured symbolic reasoning when the facts are supplied.

This skill enforces a hard boundary:

1. **The calculation layer is external.** An MCP server, API, or user provides
   sidereal, whole-sign chart data with explicit conventions.
2. **The interpretation layer is internal.** The agent reasons over the supplied
   data using named Jyotish principles, cites its evidence, checks
   counter-indicators, and states calibrated confidence.
3. **Missing data triggers a request, not a guess.** The agent asks for the
   missing JSON path; it does not invent a value, date, or placement.

## Features

- **Strict Vedic tradition lock.** Parashari, Jaimini, Tajaka, and classical
  auxiliaries only. No Western tropical astrology, Chinese astrology, Tarot,
  numerology, or New Age reframing.
- **Traceable readings.** Every claim pairs a data anchor with a named
  principle. Outputs can be validated against
  [`assets/schemas/interpretation-output.schema.json`](.agents/skills/vedic-jyotish/assets/schemas/interpretation-output.schema.json).
- **Predictive, not fatalistic.** Gives conditional predictions and timing
  windows when D-1, the domain varga, dasha, and transit converge; refuses
  guarantees, death timing, and diagnosis.
- **Progressive disclosure.** A concise `SKILL.md` loads detailed references only
  when needed.
- **Broad coverage.** Rasis, grahas, bhavas, nakshatras, 20 vargas, karakas,
  arudhas, yogas, avasthas, shadbala, ashtakavarga, Vimsottari and other dashas,
  gochara, Tajaka annual charts, muhurta, mundane astrology, prasna,
  compatibility, life areas, and remedies.
- **Additional depth.** Yoga compendium with cancellations, dasha sub-period
  checklist, compatibility exception notes, muhurta task tables, and symbolic
  karmic/Ayurvedic lenses.
- **Safety boundaries.** Refuses death timing, medical diagnosis, guaranteed
  outcomes, and fear-based fatalism. Explains classical techniques without
  prescribing gemstones, mantras, or rituals.
- **Machine-readable contracts.** Input, request, and output JSON Schemas are
  included.
- **Open and testable.** MIT-licensed original content, with validators, tests,
  and evaluation cases.

## Installation

The skill lives at:

```text
.agents/skills/vedic-jyotish/
```

### Any Agent Skills-compatible runtime

Copy the `.agents/skills/vedic-jyotish/` directory into your project's
`.agents/skills/` directory, or into your runtime's global skills directory.

### Claude Code

```bash
mkdir -p .claude/skills
cp -r .agents/skills/vedic-jyotish .claude/skills/
```

### OpenCode

OpenCode reads the universal `.agents/skills/` path. Place the folder at
`.agents/skills/vedic-jyotish/` in the project, or in the global skills
directory.

### Cursor / Codex / Gemini CLI / Antigravity

Use the skills directory documented by your runtime. The skill is plain
Markdown plus JSON; there is no build step and no runtime dependency.

### Skills CLI

Once the repository is published:

```bash
# Preview the skill without installing
npx skills add Dhruvil-8/vedic-jyotish-skills --list

# Install the skill
npx skills add Dhruvil-8/vedic-jyotish-skills --skill vedic-jyotish
```

## Quick start

1. The agent first asks which engine to use — our free PyJHora endpoint
   (`https://dhruvil8-pyjhora.hf.space/mcp/`, REST at
   `https://dhruvil8-pyjhora.hf.space`; see the
   [PyJHora Adapter Guide](.agents/skills/vedic-jyotish/assets/pyjhora-adapter-guide.md))
   or your own MCP/API — and checks birth-data accuracy with you (exact date,
   time + ±uncertainty, place/timezone), because small time/place
   errors drift the Lagna, vargas and dasha dates and would make the reading
   wrong. **Or** prepare a JSON payload conforming to
   [`chart-input.schema.json`](.agents/skills/vedic-jyotish/assets/schemas/chart-input.schema.json).
2. Ask a question in plain language.
3. The agent validates the payload, loads the needed references, and answers with
   evidence and confidence.

Minimal payload:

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
      "place": { "latitude": 28.6139, "longitude": 77.209 }
    }
  },
  "charts": {
    "D1": {
      "lagna": { "longitude_deg": 134.2, "sign": "Le", "sign_degree": 14.2 },
      "planets": [
        { "id": "sun", "longitude_deg": 150.5, "sign": "Vi", "house": 2, "retrograde": false }
      ]
    }
  }
}
```

The agent will ask for the remaining grahas, the D-9 or domain varga, and timing
data if the question needs them.

This repository does **not** ship an ephemeris, MCP server, or birth-chart
calculator. Use any engine that can produce this contract, or start from the
[worked career example](.agents/skills/vedic-jyotish/assets/examples/sample-chart-query.md),
which shows a complete payload and a traceable answer.

## Accepted input

The skill is strict: it interprets calculated data; it does not parse charts from
prose or PDFs.

| Input | Supported | Notes |
| :--- | :--- | :--- |
| MCP/API response mapped to `chart-input.schema.json` | Yes | Preferred |
| JSON payload matching the schema | Yes | Validate before reading |
| Partial JSON payload | Yes, labelled | Missing fields requested; confidence lowered |
| PDF, screenshot, or prose chart | Not directly | Convert explicit values to the contract first; never fill gaps or OCR silently |
| Date/time/place only | Via an MCP/API calculator | The agent never casts the chart itself |

If you only have a PDF, ask your Jyotish engine for a JSON payload or transcribe
the explicit values into the contract. The agent will not derive missing
positions, vargas, dashas, or transits. See the
[Input Conversion Guide](.agents/skills/vedic-jyotish/assets/input-conversion-guide.md)
for a worked text-to-JSON example.

If you do not have a calculated chart yet, see the
[Chart Calculation Guide](.agents/skills/vedic-jyotish/assets/chart-calculation-guide.md).
It covers MCP/API, Jagannatha Hora (Windows-only), other engines, and human
astrologers. The skill does not require JHora and is not affiliated with it.

## How a reading is built

1. **Scope the question.** Restate it and identify the relevant houses, karakas,
   vargas, and timing layers.
2. **Validate the data.** Check conventions, ranges, sign/longitude consistency,
   house numbering, dasha order, and birth-time uncertainty.
3. **Select the reference frame.** Lagna, Moon, Sun, Paaka Lagna, Karakamsa,
   arudhas, and the domain varga, without mixing frames silently.
4. **Gather evidence.** Pair each data point with a named principle.
5. **Check counter-indicators.** Look for cancellation, affliction, weak strength,
   and contradictory vargas.
6. **Time it.** Use supplied dashas and transits; never derive dates.
7. **Calibrate confidence.** High, medium, low, or speculative, with reasons.
8. **Answer with agency.** Clear guidance, no fatalism, no guarantees, and a
   disclaimer.

See
[`references/synthesis-intuition-ethics.md`](.agents/skills/vedic-jyotish/references/synthesis-intuition-ethics.md)
for the full method.

## Repository layout

```text
vedic-jyotish-skills/
├── .agents/skills/vedic-jyotish/
│   ├── SKILL.md
│   ├── references/
│   │   ├── chart-data-contract.md
│   │   ├── foundations-signs-planets-houses.md
│   │   ├── nakshatras.md
│   │   ├── vargas-and-koshas.md
│   │   ├── houses-lords-karakas-arudhas.md
│   │   ├── yogas-and-avasthas.md
│   │   ├── yogas-compendium.md
│   │   ├── dashas-and-timing.md
│   │   ├── transits-and-gochara.md
│   │   ├── annual-muhurta-mundane-prasna.md
│   │   ├── compatibility.md
│   │   ├── life-areas.md
│   │   ├── karmic-lenses.md
│   │   ├── ayurveda-lenses.md
│   │   ├── remedies-and-guidance.md
│   │   ├── synthesis-intuition-ethics.md
│   │   └── glossary-and-sources.md
│   └── assets/
│       ├── chart-calculation-guide.md
│       ├── input-conversion-guide.md
│       ├── intake-checklist.md
│       ├── pyjhora-adapter-guide.md
│       ├── quick-answer-template.md
│       ├── report-template.md
│       ├── examples/
│       │   └── sample-chart-query.md
│       └── schemas/
│           ├── chart-input.schema.json
│           ├── chart-request.schema.json
│           └── interpretation-output.schema.json
├── docs/                  # architecture, data contract, coverage, testing, safety
├── scripts/               # validation helpers
├── tests/                 # schema and example tests
├── evals/                 # behavioural evaluation cases
├── .github/               # CI, issue and PR templates
├── DISCLAIMER.md
├── LICENSE
├── NOTICE.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── ROADMAP.md
├── CHANGELOG.md
└── README.md
```

## Data contract

The skill accepts one payload shape and produces one traceable output shape:

| Schema | Purpose |
| :--- | :--- |
| [`chart-input.schema.json`](.agents/skills/vedic-jyotish/assets/schemas/chart-input.schema.json) | Calculated sidereal chart data, dashas, transits, annual charts, compatibility, muhurta, and prasna. |
| [`chart-request.schema.json`](.agents/skills/vedic-jyotish/assets/schemas/chart-request.schema.json) | A structured request for missing or inconsistent data. |
| [`interpretation-output.schema.json`](.agents/skills/vedic-jyotish/assets/schemas/interpretation-output.schema.json) | The reading, with evidence, counter-indicators, confidence, limits, and disclaimer. |

Required conventions:

- `zodiac`: `sidereal`
- `house_system`: `whole_sign`
- `ayanamsa`: named by the engine
- `node_type`: `mean` or `true`
- Birth data with coordinates, **or** a fully calculated chart

If the source uses tropical zodiac, Placidus houses, or another non-Vedic system,
the agent stops and requests compatible data. It does not convert.

See [`references/chart-data-contract.md`](.agents/skills/vedic-jyotish/references/chart-data-contract.md)
for field-by-field rules, missing-data handling, and birth-time sensitivity.

## What the agent will not do

- Calculate a longitude, Lagna, nakshatra, pada, varga, arudha, karaka, dasha,
  transit, ashtakavarga value, kuta score, panchanga element, or muhurta.
- Convert ayanamsas or house systems.
- Rectify a birth time.
- Fill a missing value with a plausible one.
- Predict death, diagnose disease, or guarantee an outcome.
- Prescribe gemstones, mantras, rituals, or paid remedies.
- Name a literal past-life identity or use past-life claims to prove a chart.
- Diagnose Ayurvedic prakriti/vikriti or prescribe herbs, doses, or panchakarma.

## Sources and accuracy

The interpretive material is original prose informed by classical Jyotish and
modern teaching sources, especially the freely shared textbooks and articles by
**P.V.R. Narasimha Rao** at
[vedicastrologer.org](https://www.vedicastrologer.org/articles/astro_books.htm).
Classical texts include *Brihat Parashara Hora Shastra*, *Jaimini Sutras*, and
*Tajaka Neelakanthi*.

The PDFs are **not** redistributed. They are used as a verification source and
cited by chapter and page in the reference files. Some techniques are labeled
**modern** where they are not classical. Regional and school differences are
flagged rather than flattened. See [`NOTICE.md`](NOTICE.md) and
[`references/glossary-and-sources.md`](.agents/skills/vedic-jyotish/references/glossary-and-sources.md).

## Testing

```bash
python scripts/validate_schemas.py
python scripts/validate_chart_semantics.py --example
python scripts/check_skill.py
python scripts/check_links.py
ruff check scripts tests
python -m pytest tests/
skills-ref validate .agents/skills/vedic-jyotish
```

`skills-ref` requires Python 3.11+; install it from the
[Agent Skills repository](https://github.com/agentskills/agentskills/tree/main/skills-ref).
Evaluate model behaviour with the cases in `evals/`. See
[`docs/testing.md`](docs/testing.md).

## Documentation

- [`docs/architecture.md`](docs/architecture.md) — layers, data flow, calculation
  boundary, trust model.
- [`docs/data-contract.md`](docs/data-contract.md) — schemas, required
  conventions, missing-data protocol, versioning.
- [`docs/coverage.md`](docs/coverage.md) — chapter-by-chapter coverage map,
  deferred topics, and intentional exclusions.
- [`docs/testing.md`](docs/testing.md) — validators, fixtures, negative tests,
  behavioural evaluations.
- [`docs/safety.md`](docs/safety.md) — sensitive topics, refusal patterns, prompt
  injection, privacy, crisis handling.

## Privacy

Birth date, time, and place are personal data. Do not submit someone else's chart
without permission. The skill does not transmit data by itself; your MCP server,
API, and model provider determine where the payload goes. See
[`SECURITY.md`](SECURITY.md).

## Contributing

Contributions are welcome: corrections, clearer explanations, new evaluation
cases, and adapter examples. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and the
[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) first.

## License

Original skill content is released under the [MIT License](LICENSE). Classical
texts are public domain; modern sources remain the property of their authors and
are cited, not reproduced. See [`NOTICE.md`](NOTICE.md).

## Citation

If you use this skill in research or teaching, cite it using
[`CITATION.cff`](CITATION.cff).

---

**Jyotish is a symbolic tradition, not a science of certainty. Use this skill with
curiosity, humility, and your own judgement.**
