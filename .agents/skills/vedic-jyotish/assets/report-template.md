# Full Jyotish Report Template

Use for a multi-factor reading, a life-area analysis, or any answer that combines
rashi, vargas, dashas, and transits. Keep the headings; delete any that the
payload cannot support and say why.

## 1. Direct Answer

- **Question restated:** [the user's question in one sentence]
- **Answer:** [two to four sentences, provisional and non-fatalistic]
- **Confidence:** [high / medium / low / speculative] — [one-line reason]

## 2. Data Used and Data Quality

- **Payload:** [schema version, source: MCP / API / user / demo]
- **Conventions:** [ayanamsa, house system, node type, varga conventions]
- **Birth-time status:** [exact / approximate / unknown; source; uncertainty in
  minutes; which vargas and dashas it affects]
- **Charts used:** [D-1, D-9, D-10, ...]
- **Timing data:** [dasha system and `as_of`; transit `as_of`; annual chart year]
- **Missing or conflicting data:** [JSON paths, or "none found"]

Do not proceed silently if the conventions are not Vedic sidereal and whole-sign.
Request corrected data.

## 3. Key Evidence

| # | Claim | Data anchor (JSON path) | Jyotish principle | Weight | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [claim] | `charts.D1...` | [named principle] | high / medium / low | [classical text or textbook chapter] |
| 2 | [claim] | `charts.D9...` | [named principle] | | |
| 3 | [claim] | `dashas...` | [named principle] | | |
| 4 | [claim] | `transits...` | [named principle] | | |

Every row must be traceable. If a row cannot cite a data path and a named
principle, remove it.

## 4. Counter-Indicators and Alternative Readings

- **Counter-indicator 1:** [data + principle] — [how it limits the main reading]
- **Counter-indicator 2:** [data + principle] — [how it limits the main reading]
- **Alternative reading:** [a second plausible interpretation] — [why it is less
  likely, or why the evidence is balanced]

## 5. Timing Convergence

- **Mahadasha / antardasha / pratyantardasha:** [as supplied, with dates]
- **Transit support:** [gochara from Moon, vedha, murthi, tara, BAV/SAV, stations]
- **Annual chart:** [Muntha, Varshesha, sahams, annual dasha, if supplied]
- **Window:** [a supplied date range, or "no reliable window"]
- **Timing confidence:** [high / medium / low / speculative] — [birth-time and
  data reasons]

Never derive a date. If the payload does not contain the period, say so.

## 6. Life-Area Detail

Use only the playbook that matches the question. Cover:

- the relevant bhava, its lord, occupants, and aspects;
- the karaka and, where relevant, the arudha;
- the domain varga and its own lagna;
- the dasha and transit layer;
- the strongest counter-indicator.

## 7. Practical Guidance

Constructive, agency-preserving steps that follow from the symbolism:

- [step 1]
- [step 2]
- [step 3]

Prefer behaviour, skill-building, communication, and planning over prediction.
Do not promise an outcome.

## 8. Remedies (only if requested or clearly appropriate)

Explain the classical remedy category and its rationale. Do not prescribe
gemstones, mantras, rituals, or paid services. Refer to a qualified human for
practice-specific instruction. See `references/remedies-and-guidance.md`.

## 9. Boundaries and Referrals

- **Sensitive-topic flags:** [health / mental health / death / marriage /
  children / fertility / money / legal / minor]
- **What this reading will not do:** [death timing, diagnosis, guaranteed
  outcomes, decisions for other people]
- **Suggested human help:** [medical doctor, mental-health professional, lawyer,
  financial adviser, reputable Jyotishi]

## 10. Limits

- [what would change the reading: a different birth time, a different ayanamsa,
  missing varga, conflicting dasha table]
- [what was not assessed because the data was absent]

## 11. Disclaimer

> **AI-generated content.** This report is an AI interpretation of traditional
> Vedic Jyotish symbolism. It is for education and reflection only. It is not
> medical, psychological, legal, or financial advice, and it must not be used as
> the sole basis for a critical decision. Astrology is symbolic, not scientifically
> validated. The model can misread data or make mistakes. For health, safety,
> legal, or financial concerns, consult a qualified professional. For a full
> traditional consultation, consult a reputable human Jyotishi. See
> `DISCLAIMER.md`.

## 12. Machine-Readable Output

For integrations, produce the same content as JSON conforming to
`assets/schemas/interpretation-output.schema.json`. At minimum:

- `data_used` — one entry per supplied anchor;
- `evidence` — claim, data paths, principle, weight, source;
- `counter_indicators` — at least one when the chart is mixed;
- `answer.confidence` and `answer.confidence_reason`;
- `limits` and `disclaimer`.
