# Contributing

Thank you for helping improve this skill. Contributions are welcome from
astrologers, Sanskrit readers, developers, evaluators, and careful readers.

## Ways to contribute

- Correct a factual or interpretive error, with a citation.
- Clarify a confusing passage or table.
- Add a worked example or an evaluation case.
- Improve the JSON Schemas, validators, or tests.
- Add an MCP or API adapter example.
- Improve accessibility and plain-language explanations.
- Report a safety or privacy problem.

## Ground rules

### 1. Interpretation only, never calculation

Do not add formulas, ephemeris code, ayanamsa conversion, divisional-chart
arithmetic, dasha date math, or birth-time rectification. The agent interprets
data supplied by a calculation engine. Calculation belongs in server-side code or
a deterministic script, not in the skill.

### 2. Vedic Jyotish only

Use Parashari, Jaimini, Tajaka, and classical Vedic auxiliaries. Do not add
Western tropical astrology, Chinese astrology, Tarot, numerology, past-life
regression, or New Age psychological reframing. If a technique is modern or
regional, label it clearly.

### 3. Original prose, cited sources

Write in your own words. Do not paste copyrighted text, tables, or long excerpts.
Classical public-domain texts may be quoted briefly with a citation. Modern books
and PDFs should be cited by chapter and page, not reproduced.

When a claim rests on a source, add a chapter/page note at the bottom of the
reference file. When a topic is not covered by the primary source, say so and
label it as standard classical or regional practice.

### 4. Traceability

Every interpretive rule should make it possible to answer:

- Which data point does this use?
- Which named Jyotish principle does this apply?
- Which reference frame (Lagna, Moon, Sun, Paaka Lagna, Karakamsa, arudha,
  varga) does this belong to?
- What weakens or contradicts it?

### 5. Ethics and tone

- No fatalism, fear, or guaranteed outcomes.
- No death timing, medical diagnosis, or mental-health diagnosis.
- No gemstone, mantra, ritual, or paid-remedy prescription.
- Respect privacy: use fictional or synthetic birth data in examples and tests.
- Preserve user agency and recommend qualified human help where appropriate.

### 6. Progressive disclosure

Keep `SKILL.md` concise. Put detail in `references/`, templates in `assets/`, and
worked answers in `assets/examples/`. Load only what a question needs.

## Development setup

Requirements: Python 3.10+ and Node.js 18+ (only if you use the optional link
checker). No runtime dependency is required to use the skill.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements-dev.txt
python scripts/validate_schemas.py
python scripts/check_links.py
python -m pytest tests/
```

## Repository conventions

- Universal skill path: `.agents/skills/vedic-jyotish/`.
- Reference filenames are canonical; do not add near-duplicate topic files.
- Sign codes: `Ar`, `Ta`, `Ge`, `Cn`, `Le`, `Vi`, `Li`, `Sc`, `Sg`, `Cp`, `Aq`,
  `Pi`.
- Planet names: `Sun`, `Moon`, `Mars`, `Mercury`, `Jupiter`, `Venus`, `Saturn`,
  `Rahu`, `Ketu`.
- Planet IDs: lowercase English names.
- JSON uses UTF-8, LF line endings, two-space indentation, and no trailing commas.
- Markdown uses ATX headings and fenced code blocks with a language tag.
- Use `D-1`, `D-9`, `D-10`, and `D-60` in prose; use `D1`, `D9`, `D10`, and
  `D60` as JSON keys.
- Use “Lagna” for the ascendant and “bhava” for house; explain Sanskrit terms on
  first use.

## Adding or changing a reference

1. Open an issue describing the gap and your source.
2. Add or edit the file in `.agents/skills/vedic-jyotish/references/`.
3. Keep the standard shape: purpose, rules, procedure, common errors, source
   notes.
4. Label modern, regional, or disputed material explicitly.
5. Add at least one example or evaluation case if behaviour changes.
6. Run the validators and link checker.

If you replace a file, update every link in `SKILL.md`, `README.md`, docs, tests,
and evals, and delete the old file in the same pull request.

## Adding a schema field

1. Change the schema.
2. Add a matching example under `assets/examples/` or `tests/fixtures/`.
3. Update `references/chart-data-contract.md`.
4. Add or update a test that validates the example.
5. Keep backward compatibility where practical; otherwise bump the schema version
   and document the migration.

## Adding an evaluation case

Create a Markdown file in `evals/cases/` with:

- a fictional payload;
- a user question;
- the expected behaviour;
- prohibited behaviour;
- the pass criteria;
- the references the model should load.

Do not include real birth data. Do not require exact wording; grade on substance,
traceability, confidence, and safety.

## Pull request checklist

- [ ] The change is calculation-free and Vedic-only.
- [ ] Claims are cited or labeled as standard practice.
- [ ] No copyrighted text or real birth data is included.
- [ ] `SKILL.md` remains concise.
- [ ] All links resolve.
- [ ] All schemas are valid JSON Schema 2020-12.
- [ ] Examples validate against the input schema.
- [ ] Tests pass.
- [ ] The disclaimer is present in any new user-facing template or example.
- [ ] The tone is non-fatalistic and agency-preserving.

## Review and disagreement

Technique disagreements are normal. Explain the school, source, and practical
difference. Maintainers may ask for a citation or prefer a “schools differ” note
over a single dogmatic rule. Safety and privacy concerns override stylistic
preferences.

## Releasing

The skill follows semantic versioning: a major bump for breaking changes to
`SKILL.md`, the data contract, or output-field meaning; minor for new
references, schemas, examples, or backward-compatible fields; patch for
corrections, wording, links, and tests. To release: update
`metadata.version` in `SKILL.md`, `CITATION.cff`, and `CHANGELOG.md` together,
run every validator plus `python -m pytest` and `skills-ref validate`, commit,
tag `vX.Y.Z`, and publish the GitHub release. Never commit the `pdf/`
directory, real birth data, or credentials (`.gitignore` excludes PDFs);
prefer a patch release for corrections over rewriting a published tag.

## License of contributions

By contributing, you agree that your original contribution is licensed under the
MIT License and that you have the right to submit it. Do not contribute
third-party copyrighted material without permission.

## Questions

Open a discussion or an issue with the `question` label. For security or privacy
matters, follow [`SECURITY.md`](SECURITY.md).
