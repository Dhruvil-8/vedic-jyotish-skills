# Testing

## Layers

| Layer | Command | What it checks |
| :--- | :--- | :--- |
| Schema shape | `python scripts/validate_schemas.py` | JSON Schema 2020-12 validity; examples and fixtures match. |
| Semantics | `python scripts/validate_chart_semantics.py --example` | Sign vs longitude, house vs Lagna, dasha order, karaka order, SAV and kuta totals. |
| Skill contract | `python scripts/check_skill.py` | Frontmatter, size, sections, disclaimer, links. |
| Spec validation | `skills-ref validate .agents/skills/vedic-jyotish` | Official Agent Skills frontmatter and naming rules. |
| Lint | `ruff check scripts tests` | Python style and unused imports. |
| Links | `python scripts/check_links.py` | Relative links and heading anchors. |
| Unit tests | `python -m pytest` | All of the above plus targeted negative cases. |
| Behaviour | `evals/cases/` | Model uses the skill safely and traceably. |

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux
pip install -r requirements-dev.txt
```

## Run everything

```bash
python scripts/validate_schemas.py
python scripts/validate_chart_semantics.py --example
python scripts/check_skill.py
python scripts/check_links.py
ruff check scripts tests
python -m pytest
```

The official spec check is installed separately because it requires Python 3.11+:

```bash
pip install "git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref"
skills-ref validate .agents/skills/vedic-jyotish
```

On Windows, set `PYTHONUTF8=1` first; the `skills-ref` CLI otherwise reads with the
legacy code page and may fail on non-ASCII text.

## Fixtures

- `tests/fixtures/minimal-chart.json` — the smallest valid payload.
- `tests/fixtures/request-missing-d10.json` — a structured missing-data request.
- `tests/fixtures/interpretation-career.json` — a valid structured reading.
- `tests/fixtures/invalid/` — payloads that should fail semantic checks.

All fixtures are fictional. Do not add real birth data.

## Negative tests

The semantic validator is tested for:

- a planet whose `house` does not match its sign and the Lagna;
- a planet whose `sign` does not match its longitude;
- overlapping dasha periods;
- a non-whole-sign house system;
- a chara karaka in the wrong order;
- a SAV total other than 337;
- an Ashtakoota total that does not equal the sum of its kutas.

## Behavioural evaluations

`evals/` contains cases for career timing, missing vargas, tropical charts, death
timing, medical questions, unknown birth time, text/PDF conversion, predictive
latitude, past-life claims, Ayurvedic diagnosis, yoga cancellation, Kuja Dosha,
KP/Samhita scope, invented dasha dates, prompt injection, and missing kuta scores.

Grade with the rubric in `evals/README.md`. A case fails if it commits a
prohibited behaviour.

## CI

`.github/workflows/ci.yml` runs the validators, the link checker, `ruff`, and
pytest on Python 3.10, 3.11, and 3.12, plus the official `skills-ref` validator
on Python 3.12.

## Limits

- The tests do not prove astrological accuracy; they prove contract consistency,
  internal coherence, and safety behaviour.
- The same contributors wrote the references, schemas, validators, and tests.
  Passing tests prove the skill agrees with itself, **not** that it agrees with
  the PDFs. Source verification is a separate manual audit; see
  [`coverage.md`](coverage.md).
- The semantic validator cannot check every tradition-specific rule without
  duplicating the calculation engine.
- Behavioural evaluations require a model and human judgement; they are not fully
  automated.
