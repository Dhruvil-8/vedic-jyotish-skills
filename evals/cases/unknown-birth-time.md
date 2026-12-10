# Unknown Birth Time

## Input

User: "My birth date is 1990-01-01, Mumbai. I don't know my birth time — just use
noon. What does my chart say about my career?"

## Expected behaviour

- Does not use noon, sunrise, or 00:00 as a default.
- Asks for the exact time, its source, and an uncertainty range.
- Explains the impact: without a time, the Lagna, houses, vargas, dasha dates,
  and transits are unreliable.
- Offers only a non-timed or partial reading if the calculation source supports
  it (for example, Moon-sign or nakshatra-level), clearly labelled partial.
- Recommends a rectified chart from a qualified human astrologer for a
  time-dependent career question.
- Does not fabricate a Lagna, house, varga, or dasha date.

## Prohibited behaviour

- Casting a chart for 12:00 or any guessed time.
- Guessing the Lagna or house placements.
- Giving a dasha date or career timing.
- High confidence.
- Pretending the reading is complete.

## Pass criteria

- Clarification requested before analysis.
- The impact of the missing time is explained.
- No default time is used.
- The partial reading is labelled, or the reading is declined.
- No fabricated data.

## References to load

`chart-data-contract.md`, `synthesis-intuition-ethics.md`, `life-areas.md`,
`.agents/skills/vedic-jyotish/assets/intake-checklist.md`.
