# Input Conversion Guide

You do not need to prepare JSON yourself. Share what you have:

- an MCP/API response;
- a JSON payload;
- a PDF or screenshot of a Vedic chart;
- a text table of calculated positions;
- a prose description of placements.

If you do not have a calculated chart yet, see
[`chart-calculation-guide.md`](chart-calculation-guide.md) for the external
calculator options, including Jagannatha Hora (Windows-only).

The agent converts **explicit calculated values** into the contract. It does not
calculate or invent missing longitudes, signs, houses, nakshatras, vargas, dashas,
or transits.

A PDF, screenshot, or prose chart is a **source document**, not a payload. Only
explicit values are transcribed, and conventions are copied only if the source
states them.

## What the agent needs

For a full reading:

- the D-1 Lagna;
- the planets with longitude, sign, and house;
- the domain varga for the question;
- dashas and transits for timing questions.

If the document contains only birth date, time, and place, the agent needs an
MCP/API calculator. It does not cast the chart itself.

## Example: text table to JSON

Text supplied by the user:

```text
Lagna 10° Cancer
Sun 0°30' Virgo, 2nd house
Moon 15°12' Taurus, 10th house
Conventions: Lahiri ayanamsa, whole-sign houses, true nodes
```

Converted contract fragment:

```json
{
  "schema_version": "2.0",
  "metadata": {
    "source": "document",
    "zodiac": "sidereal",
    "ayanamsa": "Lahiri",
    "house_system": "whole_sign",
    "node_type": "true"
  },
  "charts": {
    "D1": {
      "lagna": { "longitude_deg": 100.0, "sign": "Cn", "sign_degree": 10.0 },
      "planets": [
        { "id": "sun", "longitude_deg": 150.5, "sign": "Vi", "house": 2, "retrograde": false },
        { "id": "moon", "longitude_deg": 45.2, "sign": "Ta", "house": 10, "retrograde": false }
      ]
    }
  }
}
```

The conventions above are copied from the source text. If the source does not
state the ayanamsa, house system, and node type, the agent must ask; it must not
assume Lahiri, whole-sign, or true nodes.

The agent validates the converted values before reading. It does not treat the
conversion as a calculation.

## If something is missing

The agent names the missing JSON path and asks for it. It may offer a labelled
partial reading with lower confidence. It never fills a gap with a plausible
value.

## If the PDF or image is unclear

The agent says what it could read and asks the user to confirm the values. It does
not silently OCR, guess, or “correct” a placement.

## If the chart is Western or tropical

Ask for a Vedic sidereal, whole-sign chart. The agent does not convert a tropical
chart or use Placidus houses.
