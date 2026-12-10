# Changelog

All notable changes to the Vedic Jyotish Agent Skill are documented here. The
format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the
project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- PyJHora MCP/REST adapter guide (`assets/pyjhora-adapter-guide.md`): the skill
  can now call the hosted PyJHora engine (MCP at
  `https://dhruvil8-pyjhora.hf.space/mcp/`) or its REST API and map responses
  into the chart contract, with live transits included in `chart/full`.
- Intake gate: the agent asks which engine to use (hosted only with explicit
  consent) and checks birth-data accuracy — exact date, time with source and
  ±uncertainty, place/timezone — explaining Lagna/varga/dasha drift before any
  calculation, and refusing time-sensitive claims when the time is unknown.

### Changed

- `ROADMAP.md` updated to reflect the completed integration items.
- Release steps from the removed internal publishing checklist now live in
  `CONTRIBUTING.md` ("Releasing").

### Removed

- `docs/publishing.md` — internal project-tracking checklist, not needed to
  publish or use the skill.

## [2.0.0] — 2026-12-10

A ground-up rewrite focused on traceability, tradition accuracy, and safety.

### Added

- `DISCLAIMER.md` with AI-generated-content, no-critical-decisions, LLM-error,
  privacy, and no-warranty notices; embedded summary in `SKILL.md`.
- Strict Vedic tradition lock: Parashari, Jaimini, Tajaka, and classical Vedic
  auxiliaries only.
- Traceable-intuition model: hypothesis, evidence matrix, counter-indicators,
  alternative readings, and calibrated confidence.
- New canonical references:
  - `foundations-signs-planets-houses.md`
  - `nakshatras.md`
  - `vargas-and-koshas.md`
  - `houses-lords-karakas-arudhas.md`
  - `yogas-and-avasthas.md`
  - `dashas-and-timing.md`
  - `transits-and-gochara.md`
  - `annual-muhurta-mundane-prasna.md`
  - `compatibility.md`
  - `life-areas.md`
  - `remedies-and-guidance.md`
  - `synthesis-intuition-ethics.md`
  - `glossary-and-sources.md`
  - `chart-data-contract.md`
- `assets/schemas/chart-input.schema.json` rewritten for a full calculated payload:
  metadata, subject, 20 vargas, karakas, strength, dashas, transits, annual
  charts, compatibility, muhurta, and prasna.
- `assets/schemas/chart-request.schema.json` for structured missing-data requests.
- `assets/schemas/interpretation-output.schema.json` for traceable readings.
- Rewritten report and quick-answer templates with evidence, confidence, limits,
  and disclaimer.
- Fictional end-to-end career example that validates against the input schema.
- Flexible input normalization: MCP/API, JSON, PDF, image, table, or text.
  Explicit calculated values are transcribed into the contract; missing values
  are requested, never calculated.
- Optional chart calculation guide: MCP/API, Jagannatha Hora (Windows-only),
  other engines, and human astrologers. The project does not require or endorse
  JHora.
- Predictive latitude: direct conditional predictions and timing windows when
  the evidence converges; guarantees, death timing, and diagnosis remain
  excluded.
- Symbolic karmic and Ayurvedic lenses: `karmic-lenses.md` covers D-60/5th/9th/
  12th/Ketu/Karakamsa themes and hidden traits; `ayurveda-lenses.md` covers
  planet-to-dosha correspondences. Literal past-life identities and Ayurvedic
  diagnosis or prescriptions remain excluded.
- `yogas-compendium.md`: selected additional yogas from textbook ch. 11, with
  conditions, results, and cancellation notes.
- Dasha sub-period checklist: antardasha/pratyantardasha, dasha junctions,
  retrograde/combust/debilitated dasha lords, and theme-versus-event guidance.
- Compatibility depth: Kuja Dosha cancellation categories, Nadi/Bhakoot
  exceptions, Dashakoota/Papasamyam notes, and the 7th from Moon/Venus.
- Muhurta task table from the textbook's Table 79, retained as guidelines.
- Prasna question-to-house map and Tajaka scope note.
- Ashtakavarga Trikona/Ekaadhipatya Sodhana explained as supplied calculation
  steps, not hand computation.
- Ayanamsa-choice table and Shadbala/BAV/SAV/Vimshopaka usage guidance.
- BPHS conditional-dasha conditions for Shodasottari, Dwadasottari, Panchottari,
  and Satabdika; Yogini dasha supplied-only section; dasha-deity note.
- Supplied-only eclipse interpretation; no Samhita disaster claims.
- Prasna Marga/Ashtamangala method outlines and lost-object notes; KP horary
  excluded.
- Muhurta travel, buying/selling, agriculture, funeral, and mantra-initiation
  themes; Yamaganda and Gulika added to avoidances.
- Jaimini Beeja/Kshetra/Prana sphuta notes and Pitru-dosha supplied-flag note.
- Explicit scope exclusions: KP system, classical Samhita augury, omens/dreams,
  and ayus calculation systems.
- `LICENSE` (MIT), `NOTICE.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`,
  `ROADMAP.md`, `CITATION.cff`, `.editorconfig`, and `.gitattributes`.
- Documentation for the architecture, data contract, coverage, testing, safety,
  and publishing.
- Validators, tests, evaluation cases, and CI.
- Official Agent Skills `skills-ref` validation in CI.

### Changed

- `SKILL.md` rewritten around guardrails, a boundary test, a data-acquisition
  protocol, an eight-step workflow, evidence and confidence levels, answer modes,
  sensitive-topic rules, and a quality gate.
- Confidence scale simplified to high, medium, low, and speculative.
- House system is explicitly whole-sign; non-whole-sign payloads are rejected
  rather than converted.
- Aspects are sign-based by default; degree-based orbs are used only where the
  tradition specifies them and where degrees are supplied.
- Frontmatter follows the Agent Skills spec: top-level `license` and
  `compatibility`, string-only `metadata`.
- Schemas moved under `assets/schemas/` to follow the spec's asset convention.

### Fixed

- **Dasavarga list.** Corrected to the classical ten: D-1, D-2, D-3, D-7, D-9,
  D-10, D-12, D-16, D-30, D-60. Earlier versions used an inconsistent list.
- **Tajaka yogas.** Corrected the names and count against the textbook's Tajaka
  chapter; the earlier “16 yogas” list mixed categories.
- **Avasthas.** Separated the age, alertness, mood, and activity schemes. The
  Deeptadi and Lajjitadi states are no longer presented as one seven-state
  system.
- **Chara karakas.** Corrected the order to AK, AmK, BK, MK, PiK, PK, GK, DK;
  Rahu’s advancement is measured from the end of its rasi; Ketu is excluded.
- **Yogakaraka table.** Completed for all twelve Lagnas and distinguished
  yogakaraka from functional benefic/malefic.
- **Arudha rules.** Documented the 1st/7th exception, the stronger co-lord rule
  for Scorpio and Aquarius, and the identity of AL (A1) and UL (A12).
- **Nakshatra deities.** Uses the common Parashari sequence and flags the
  textbook’s variant sequence rather than silently mixing them.
- **Nakshatra source citations.** Corrected to the textbook’s chapter 1,
  section 1.3.6 (printed pp. 10–11), where the nakshatra table actually appears.
- **Pancha Kosha mapping.** Labeled as a modern lens, not a classical teaching.
- **Schema identifiers.** `$id` URLs now point to the real raw paths under
  `assets/schemas/`.
- **Skill contract checker.** Validates the name regex, required license,
  top-level compatibility placement and length, string-only metadata, and unknown
  frontmatter fields.
- **Technique conditions.** Added Narayana seed/progression/direction rules,
  Sudasa/Lagna Kendradi/Drigdasa directions, Gairi-Kamboola/Thambira conditions,
  muhurta avoidances, and the Prasna Moon rule.
- **Panchavargiya Bala.** Corrected the fifth component to Navamsa Bala and added
  the sum-÷-4 formula and strength bands.
- **A12 / UL.** Separated the Upapada Lagna from the 12th bhava.
- **Nakshatra examples.** Corrected the Pushya, Dhanishta, and Purva Bhadrapada
  examples and added a longitude-to-nakshatra/pada validator.
- **BAV/SAV bands.** Completed the 4-bindu and 25–29 SAV bands; SAV 30 is the
  favorable boundary.
- **Naabhasa.** Added Vihangama to the 20 Aakriti configurations.
- **Abhijit.** Corrected the span to the last quarter of Uttara Ashadha.
- **Schema bounds.** Added subject/timezone requirements, planet-only dasha lords,
  kuta maxima, and saham longitude bounds.
- **Nested validation.** Annual and prasna charts are now checked for sign,
  nakshatra, and house consistency.
- **Birth schema.** Removed a duplicate `anyOf` that made `datetime_utc` dead;
  `subject` now requires a name, sex, or birth object.
- **Output contract.** `counter_indicators` is required; compatibility can carry
  each partner's birth data and D-1/D-9 charts.
- **Strength checks.** Added per-planet BAV totals and removed the unsupported
  Shadbala threshold claim.
- **Muhurta Table 79.** Corrected the wedding, sacred-thread, and idol-placement
  rows after a cell-by-cell check against the PDF table.
- **Conversion guide.** The example now states its conventions; the guide no
  longer assumes Lahiri, whole-sign, or true nodes when the source is silent.
- **Yoga duplication.** The compendium is the canonical home for Gaja-Kesari,
  Amala, Chamara, Sankha, Bheri, Lakshmi, and Saraswati; Budha-Aditya stays in
  the solar-yoga section.
- **Documentation drift.** Removed stale reference counts and updated the README
  layout; tests now assert that every reference and asset is listed.
- **Windows `skills-ref` regression.** Replaced curly quotes in the SKILL scope
  line with ASCII quotes; the validator now passes without a UTF-8 override.
- **Residual clarity.** Ayurveda wording now says modern, not traditional;
  karmic §2 labels its later-tradition terms; the Reference Map restores the
  symbolic/no-diagnosis qualifiers and links the chart-calculation guide.

### Removed

- Superseded v1 references:
  `rasis-and-planets.md`, `divisional-charts-koshas.md`,
  `houses-lords-karakas.md`, `dasha-and-timing.md`,
  `annual-muhurta-mundane.md`, and `synthesis-and-ethics.md`.
- Calculation-adjacent language that could invite the agent to derive positions,
  dates, or scores.
- Fear-based, fatalistic, and prescriptive remedy framing.

### Security

- Added a security policy covering prompt injection through chart data, birth-data
  privacy, schema abuse, and harmful output.
- Added a privacy rule: no real birth data in issues, tests, or examples.

## [1.0.0] — 2026-12-09 (pre-public baseline)

This baseline was not published as a GitHub release. Version 2.0.0 is the first
intended public release.

### Added

- Initial open-source release following the Agent Skills standard.
- Zero-calculation guardrail and an MCP/API chart data contract.
- Distilled reference guides for rasis, planets, vargas, houses, karakas,
  arudhas, yogas, avasthas, dashas, transits, annual charts, muhurta, and ethics.
- A first JSON Schema and an end-to-end walkthrough.
