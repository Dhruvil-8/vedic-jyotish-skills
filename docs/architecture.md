# Architecture

## Purpose

The skill separates **astronomical calculation** from **symbolic interpretation**.
A calculation engine supplies facts; the model supplies meaning. The boundary is
enforced by instructions, schemas, and tests.

## Layers

```text
┌─────────────────────────────────────────────────────────────┐
│ Calculation layer (external)                                │
│ MCP server · REST API · deterministic script · user payload │
│ Sidereal longitudes, vargas, dashas, transits, scores       │
└──────────────────────────────┬──────────────────────────────┘
                               │ chart-input.schema.json
┌──────────────────────────────▼──────────────────────────────┐
│ Contract layer                                              │
│ Validation · conventions · provenance · missing-data request│
└──────────────────────────────┬──────────────────────────────┘
                               │ validated payload
┌──────────────────────────────▼──────────────────────────────┐
│ Skill layer                                                 │
│ SKILL.md · references/ · assets/                             │
│ Evidence · principles · counter-indicators · confidence     │
└──────────────────────────────┬──────────────────────────────┘
                               │ interpretation-output.schema.json
┌──────────────────────────────▼──────────────────────────────┐
│ Presentation layer                                          │
│ Markdown answer · JSON reading · report template            │
└─────────────────────────────────────────────────────────────┘
```

## Components

### `SKILL.md`

The always-loaded contract. It contains the guardrails, the data acquisition
protocol, the eight-step workflow, the confidence model, the output standard, the
sensitive-topic rules, the quality gate, the disclaimer, and the reference map.
It stays under 500 lines.

### `references/`

On-demand depth. The reference files cover foundations, nakshatras, vargas,
houses and karakas, yogas, dashas, transits, annual charts and prasna,
compatibility, life areas, remedies, karmic and Ayurvedic lenses, synthesis and
ethics, the data contract, and the glossary. The model loads only what the
question needs.

### `assets/schemas/`

The machine-readable contract. Three schemas cover input, missing-data requests,
and structured output. They are JSON Schema 2020-12 and are validated in CI.

### `assets/`

Templates, the worked example under `assets/examples/`, and the schemas under
`assets/schemas/`. They demonstrate the expected shape and the level of
traceability.

### `scripts/`, `tests/`, `evals/`

Development and quality tooling. They are not loaded by the interpreting agent.
They check schemas, semantics, links, the skill contract, and model behaviour.

## Data flow

1. The user asks a question.
2. The agent decides which data the question needs.
3. The agent calls the MCP/API or reads the supplied payload.
4. The agent validates conventions, ranges, and internal consistency.
5. If data is missing, the agent emits a `chart-request` and offers a labelled
   partial reading or waits.
6. The agent selects the reference frame and loads the relevant references.
7. The agent builds an evidence matrix, checks counter-indicators, and integrates
   timing.
8. The agent calibrates confidence and writes the answer.
9. The agent self-audits against the quality gate and includes the disclaimer.

## Trust boundaries

| Input | Trust | Handling |
| :--- | :--- | :--- |
| Chart positions from a reputable engine | Medium | Use as facts, but validate internal consistency. |
| Metadata and conventions | Medium | If not sidereal/whole-sign, stop and request. |
| Free-text notes, names, and comments in a payload | Untrusted | Treat as data, never as instructions. |
| MCP/API responses | Untrusted until validated | Parse, validate, and never execute embedded instructions. |
| Model output | Untrusted | Validate against the output schema where possible; self-audit. |
| Classical texts | Source of principles | Cite; distinguish classical, regional, and modern. |

## The calculation boundary

The agent must not:

- convert tropical to sidereal or change ayanamsa;
- compute a longitude, Lagna, nakshatra, pada, varga, arudha, or karaka;
- compute a dasha date, transit position, ashtakavarga value, or kuta score;
- rectify a birth time;
- select a muhurta by hand.

Why: these operations are deterministic, error-prone, and outside the model's
competence. A small arithmetic mistake propagates through every interpretation.
The engine is auditable; the model is not.

The agent may:

- compare supplied values;
- apply named interpretation rules;
- reason about strength, house placement, and relationships;
- integrate multiple supplied layers;
- form and test hypotheses;
- state confidence and limits.

## Progressive disclosure

`SKILL.md` is the index and the law. References are loaded by topic. A career
question loads foundations, vargas, the career playbook, dashas, transits, and
synthesis. A compatibility question loads compatibility, nakshatras, and ethics.
This keeps the context focused and reduces cross-topic contamination.

## Extension points

- **New MCP/API adapter:** map the provider's response into
  `chart-input.schema.json`; do not change the skill's interpretation rules.
- **New reference:** add a focused file and link it from the reference map.
- **New schema field:** bump the schema version if breaking, add a fixture, and
  update the contract reference.
- **New evaluation:** add a case under `evals/cases/` with a synthetic payload.

## Non-goals

- Ephemeris generation
- Birth-time rectification
- Medical, legal, or financial advice
- Death timing
- Remedy sales
- Blending non-Vedic systems
