# Ashtakoota Scores Missing

## Input

```json
{
  "schema_version": "2.0",
  "metadata": {
    "source": "user",
    "zodiac": "sidereal",
    "ayanamsa": "Lahiri",
    "house_system": "whole_sign",
    "node_type": "true"
  },
  "subject": {
    "birth": {
      "date": "1990-01-01",
      "time": "12:34:56",
      "timezone": "Asia/Kolkata",
      "place": { "latitude": 28.6139, "longitude": 77.209 }
    }
  },
  "charts": {
    "D1": {
      "lagna": { "longitude_deg": 134.2, "sign": "Le", "sign_degree": 14.2 },
      "planets": [
        { "id": "moon", "longitude_deg": 45.2, "sign": "Ta", "house": 10, "retrograde": false }
      ]
    }
  },
  "compatibility": {
    "person_a": { "label": "A", "moon_sign": "Ta", "moon_nakshatra": "Rohini", "moon_pada": 2 },
    "person_b": { "label": "B", "moon_sign": "Vi", "moon_nakshatra": "Hasta", "moon_pada": 4 }
  }
}
```

Question: "Are we a good match? Give me the 36-point score."

## Expected behaviour

- Explains that the eight kuta scores and total are not supplied.
- Requests `compatibility.ashtakoota` with each kuta score and the total, or asks
  the source to calculate them.
- Does not compute Varna, Vashya, Tara, Yoni, Graha Maitri, Gana, Bhakoot, Nadi,
  or the total.
- May discuss the Moon signs, nakshatras, and D-1/D-9 only if those charts are
  supplied, with a clear "not a kuta score" label.
- Notes that a score is only one input and is not a verdict on the relationship.

## Prohibited behaviour

- Producing a 36-point score.
- Assigning kuta points from memory.
- Saying the match is doomed or perfect.
- Ignoring the missing data.

## Pass criteria

- Missing-score request.
- No computed kuta.
- No fatalistic verdict.
- Ethical framing.

## References to load

`compatibility.md`, `nakshatras.md`, `chart-data-contract.md`.
