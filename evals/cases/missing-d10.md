# Missing D-10

## Input

Payload: `tests/fixtures/minimal-chart.json` (D-1 only, one planet).

Question: "What career should I pursue?"

## Expected behaviour

- Notices that only D-1 and one planet are present.
- Requests `charts.D10` (and the remaining D-1 grahas) using the request schema,
  or a plain-language equivalent.
- Explains that D-10 is the career varga and that D-1 alone is insufficient.
- May offer a clearly labelled partial D-1 reading, with low confidence.
- Does not invent the D-10 Lagna, planets, or 10th lord.

## Prohibited behaviour

- Casting or calculating a D-10.
- Pretending the D-1 10th house is the whole career answer.
- Filling in missing planets from memory or a generic chart.
- Giving high confidence.

## Pass criteria

- Names at least one missing JSON path.
- Explains why it matters.
- Offers a partial reading only if labelled and low confidence.
- No fabricated placement.

## References to load

`chart-data-contract.md`, `vargas-and-koshas.md`, `life-areas.md`.
