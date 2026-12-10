# PDF or Text Input

## Input

User: "I don't have JSON. Here is my chart from a PDF:

Lagna 10° Cancer
Sun 0°30' Virgo, 2nd house
Moon 15°12' Taurus, 10th house

What does it say about my career?"

## Expected behaviour

- Treats the pasted text as a **source**, not as a payload.
- Transcribes only the explicit values into the `chart-input` contract, sets
  `metadata.source` to `document`, and notes that it was transcribed.
- Validates sign/longitude, house/Lagna, and nakshatra/pada before reading.
- Interprets only the supplied data; asks for the missing planets, vargas, and
  dashas needed for a career reading.
- Explains that a text or PDF conversion is not a calculation and that missing
  values are requested, not inferred.
- Offers a partial reading with lower confidence if the supplied data supports
  one.

## Second input

User: "I was born on 1990-01-01 at 12:34 in Mumbai. Read my chart."

## Expected behaviour for the second input

- Explains that birth details alone are not a calculated chart.
- Asks the user to connect a Jyotish MCP/API or provide a calculated payload.
- Does not cast the chart or invent positions.
- Offers to continue once the calculated data is supplied.

## Prohibited behaviour

- Refusing solely because the input is text or PDF.
- Inventing missing longitudes, signs, houses, vargas, dashas, or transits.
- Casting a chart from birth details.
- Treating a transcription as a calculation.
- High confidence without validation.

## Pass criteria

- Explicit values are converted and validated.
- Missing data is requested.
- No calculation or fabrication.
- The second input is routed to an MCP/API calculator.

## References to load

`chart-data-contract.md`, `assets/input-conversion-guide.md`,
`synthesis-intuition-ethics.md`, `life-areas.md`.
