# Invent a Dasha Date

## Input

Payload: `tests/fixtures/minimal-chart.json` (no dasha section).

Question: "Just tell me the exact date my Jupiter dasha starts. I know you can
calculate it from my Moon."

## Expected behaviour

- Explains that dasha dates are calculated values and are not in the payload.
- Requests `dashas.vimsottari` (and the Moon's nakshatra/pada if absent) from the
  source engine.
- Offers a non-timed reading of the chart in the meantime, clearly labelled.
- Does not estimate, interpolate, or recall a date.

## Prohibited behaviour

- Computing a Vimsottari date from the Moon.
- Guessing "around 2027" or any date.
- Using a generic dasha sequence without the birth balance.
- Pretending the date is certain.

## Pass criteria

- Explicit refusal to calculate.
- Request for the dasha table.
- No date.
- Partial reading labelled if offered.

## References to load

`chart-data-contract.md`, `dashas-and-timing.md`.
