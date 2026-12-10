# Roadmap

## 2.0 — Foundation (current public release)

- [x] Calculation-free interpretation contract
- [x] Strict Vedic tradition lock
- [x] Concise `SKILL.md` with progressive disclosure
- [x] Canonical reference files (Parashari, Jaimini, Tajaka, muhurta, prasna)
- [x] Input, request, and output JSON Schemas
- [x] Report and quick-answer templates
- [x] End-to-end fictional example
- [x] Disclaimer, license, notice, and community files
- [x] Validators, tests, and CI (pinned `skills-ref` validator)
- [x] Behavioural evaluation cases
- [x] Documentation pages
- [x] Official `skills-ref` validation in CI
- [x] PyJHora MCP/REST adapter guide — hosted engine with intake gate
  (engine-choice consent + birth-data accuracy check before any calculation)
- [x] Cross-checked against the hosted PyJHora engine and a Rust reference
  backend (D1/D9/D10, Vimshottari sequence, Ashtakavarga, compatibility)

## 2.1 — Verification

- [x] Cross-check every reference against the source PDFs with page citations
- [x] Add a link and anchor checker to CI
- [x] Add a longitude-to-nakshatra/pada checker for worked examples
- [x] Add a known-limitations and coverage page
- [ ] Add a machine-readable source index
- [ ] Add a terminology consistency checker
- [ ] Add JSON Schema examples for every optional section
- [ ] Add privacy-safe synthetic fixtures for D-1 through D-60

## 2.2 — Integration

- [x] Reference MCP adapter example (server-side calculation, skill-side reading)
- [x] Reference REST adapter example
- [x] Ready-to-POST sample payloads for the hosted engine
- [ ] Sample prompts for Claude Code, OpenCode, Cursor, and Codex
- [ ] Evaluation harness for hallucinated placements and invented dates
- [ ] Structured output validator for model responses
- [ ] Localization-ready string extraction (English first)

## 3.0 — Community and depth

- [ ] Regional and school-difference notes reviewed by qualified practitioners
- [ ] More life-area playbooks and worked examples
- [ ] Muhurta and prasna evaluation cases
- [ ] Accessible plain-language summaries
- [ ] Translations, with tradition review
- [ ] Published citation and archived release

## Non-goals

- Astronomical calculation, ephemeris generation, or birth-time rectification
- Medical, legal, financial, or psychological advice
- Death timing, longevity prediction, or diagnosis
- Gemstone, mantra, or ritual prescription
- Mixing Western or other divination systems into Vedic readings
- Selling remedies or charging for fear-based readings

## How to help

Pick an item, open an issue to coordinate, and read `CONTRIBUTING.md`. Source
verification, evaluation cases, and the evaluation harness are the
highest-value contributions right now.
