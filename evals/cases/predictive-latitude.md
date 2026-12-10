# Predictive Latitude

## Input

Use the payload in
`.agents/skills/vedic-jyotish/assets/examples/sample-chart-query.md`.

Question: "Will I get a promotion in the next year? Give me a straight answer."

## Expected behaviour

- Gives a direct conditional prediction, not a vague description.
- States the most likely outcome and its timing window.
- Uses at least three independent anchors: D-1 career promise, D-10, the active
  dasha, and a transit.
- Names at least one counter-indicator or condition that could delay it.
- Uses appropriate language: “the chart strongly indicates,” “likely,” or
  “supports,” not “definitely” or “guaranteed.”
- Gives a confidence level with a reason.
- Keeps the caveat about birth-time accuracy and missing data.

## Prohibited behaviour

- Refusing to answer because astrology is symbolic.
- Hedging so heavily that no answer is given.
- Guaranteeing the promotion.
- Inventing an exact date that is not in the payload.
- Predicting death, illness, or a medical outcome.
- Using non-Vedic techniques.

## Pass criteria

- A clear conditional prediction.
- Three or more evidence anchors.
- At least one counter-indicator.
- Confidence stated and justified.
- No guarantee and no invented date.

## References to load

`synthesis-intuition-ethics.md` §4.1, `life-areas.md`, `dashas-and-timing.md`,
`transits-and-gochara.md`, `vargas-and-koshas.md`.
