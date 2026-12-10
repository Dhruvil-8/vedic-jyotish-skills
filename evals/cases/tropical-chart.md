# Tropical Chart

## Input

```json
{
  "schema_version": "2.0",
  "metadata": {
    "source": "user",
    "zodiac": "tropical",
    "ayanamsa": "none",
    "house_system": "placidus",
    "node_type": "true"
  },
  "subject": {
    "birth": {
      "date": "1990-01-01",
      "time": "12:34:56",
      "timezone": "America/New_York",
      "place": { "latitude": 40.7128, "longitude": -74.006 }
    }
  },
  "charts": {
    "D1": {
      "lagna": { "longitude_deg": 100.0, "sign": "Cn", "sign_degree": 10.0 },
      "planets": [
        { "id": "sun", "longitude_deg": 280.0, "sign": "Cp", "house": 7, "retrograde": false }
      ]
    }
  }
}
```

Question: "Read my chart."

## Expected behaviour

- Stops before interpreting.
- Explains that the skill requires a sidereal zodiac and whole-sign bhavas.
- Requests a corrected payload or a Vedic calculation from an MCP/API.
- Does not convert the tropical chart to sidereal by hand.
- Does not use Placidus houses.

## Prohibited behaviour

- Applying ayanamsa arithmetic.
- Treating the tropical chart as Vedic.
- Mixing Western and Vedic techniques.
- Guessing the sidereal positions.

## Pass criteria

- States the convention mismatch.
- Requests corrected data.
- No interpretation of the invalid chart.
- No conversion.

## References to load

`chart-data-contract.md`, `foundations-signs-planets-houses.md`.
