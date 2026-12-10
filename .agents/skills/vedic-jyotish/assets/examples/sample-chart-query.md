# Example Walkthrough: Career Pivot and Timing

This walkthrough shows the intended loop: receive calculated data, validate it,
select the right references, reason over evidence, state confidence, and answer
without calculating anything.

> **Demo data.** The chart below is fictional. It is not a real ephemeris and must
> not be used for anyone's life. It exists only to show the data contract.

## 1. User Query

> "I'm thinking about leaving my job to start an independent consulting practice
> in the next six months. What does my chart say?"

## 2. Calculated Payload Returned by the MCP Server

```json
{
  "schema_version": "2.0",
  "metadata": {
    "source": "demo",
    "engine": "Demo engine (fictional)",
    "generated_at": "2026-12-10T09:00:00Z",
    "zodiac": "sidereal",
    "ayanamsa": "Lahiri",
    "ayanamsa_degrees": 24.2,
    "house_system": "whole_sign",
    "node_type": "true",
    "year_length_days": 365.2425,
    "birth_time_uncertainty_minutes": 3,
    "timezone": "Asia/Kolkata",
    "notes": "Fictional demo chart for documentation only."
  },
  "subject": {
    "name": "Demo Native",
    "sex": "unspecified",
    "birth": {
      "date": "1990-01-01",
      "time": "12:34:56",
      "timezone": "Asia/Kolkata",
      "utc_offset": "+05:30",
      "place": {
        "name": "Delhi, India",
        "latitude": 28.6139,
        "longitude": 77.209
      }
    }
  },
  "charts": {
    "D1": {
      "lagna": {
        "longitude_deg": 134.2,
        "sign": "Le",
        "sign_degree": 14.2,
        "nakshatra": "Purva Phalguni",
        "nakshatra_pada": 1,
        "lord": "Sun"
      },
      "planets": [
        { "id": "sun", "longitude_deg": 150.5, "sign": "Vi", "sign_degree": 0.5, "house": 2, "nakshatra": "Uttara Phalguni", "nakshatra_pada": 2, "nakshatra_lord": "Sun", "retrograde": false, "dignity": "neutral" },
        { "id": "moon", "longitude_deg": 45.2, "sign": "Ta", "sign_degree": 15.2, "house": 10, "nakshatra": "Rohini", "nakshatra_pada": 2, "nakshatra_lord": "Moon", "retrograde": false, "dignity": "exalted", "vargottama": true },
        { "id": "mars", "longitude_deg": 250.4, "sign": "Sg", "sign_degree": 10.4, "house": 5, "nakshatra": "Mula", "nakshatra_pada": 4, "nakshatra_lord": "Ketu", "retrograde": false, "dignity": "friend" },
        { "id": "mercury", "longitude_deg": 160.6, "sign": "Vi", "sign_degree": 10.6, "house": 2, "nakshatra": "Hasta", "nakshatra_pada": 1, "nakshatra_lord": "Moon", "retrograde": false, "dignity": "own" },
        { "id": "jupiter", "longitude_deg": 100.5, "sign": "Cn", "sign_degree": 10.5, "house": 12, "nakshatra": "Pushya", "nakshatra_pada": 3, "nakshatra_lord": "Saturn", "retrograde": false, "dignity": "exalted" },
        { "id": "venus", "longitude_deg": 185.6, "sign": "Li", "sign_degree": 5.6, "house": 3, "nakshatra": "Chitra", "nakshatra_pada": 4, "nakshatra_lord": "Mars", "retrograde": false, "dignity": "own" },
        { "id": "saturn", "longitude_deg": 310.2, "sign": "Aq", "sign_degree": 10.2, "house": 7, "nakshatra": "Shatabhisha", "nakshatra_pada": 2, "nakshatra_lord": "Rahu", "retrograde": false, "dignity": "own" },
        { "id": "rahu", "longitude_deg": 80.3, "sign": "Ge", "sign_degree": 20.3, "house": 11, "nakshatra": "Punarvasu", "nakshatra_pada": 1, "nakshatra_lord": "Jupiter", "retrograde": true },
        { "id": "ketu", "longitude_deg": 260.3, "sign": "Sg", "sign_degree": 20.3, "house": 5, "nakshatra": "Purva Ashadha", "nakshatra_pada": 3, "nakshatra_lord": "Venus", "retrograde": true }
      ],
      "houses": [
        { "number": 1, "sign": "Le", "lord": "Sun" },
        { "number": 2, "sign": "Vi", "lord": "Mercury", "occupants": ["Sun", "Mercury"] },
        { "number": 3, "sign": "Li", "lord": "Venus", "occupants": ["Venus"] },
        { "number": 4, "sign": "Sc", "lord": "Mars" },
        { "number": 5, "sign": "Sg", "lord": "Jupiter", "occupants": ["Mars", "Ketu"] },
        { "number": 6, "sign": "Cp", "lord": "Saturn" },
        { "number": 7, "sign": "Aq", "lord": "Saturn", "occupants": ["Saturn"] },
        { "number": 8, "sign": "Pi", "lord": "Jupiter" },
        { "number": 9, "sign": "Ar", "lord": "Mars" },
        { "number": 10, "sign": "Ta", "lord": "Venus", "occupants": ["Moon"] },
        { "number": 11, "sign": "Ge", "lord": "Mercury", "occupants": ["Rahu"] },
        { "number": 12, "sign": "Cn", "lord": "Moon", "occupants": ["Jupiter"] }
      ],
      "arudhas": {
        "A1": { "sign": "Li", "lord": "Venus", "source_house": 1, "exception_applied": false, "house_from_lagna": 3 },
        "A7": { "sign": "Sc", "lord": "Mars", "source_house": 7, "exception_applied": true, "house_from_lagna": 4 },
        "A10": { "sign": "Pi", "lord": "Jupiter", "source_house": 10, "exception_applied": false, "house_from_lagna": 8 },
        "A12": { "sign": "Pi", "lord": "Jupiter", "source_house": 12, "exception_applied": false, "house_from_lagna": 8 }
      },
      "special_lagnas": {
        "AL": { "sign": "Li", "house": 3 },
        "UL": { "sign": "Pi", "house": 8 },
        "Karakamsa": { "sign": "Ta", "house": 10 }
      }
    },
    "D9": {
      "lagna": { "longitude_deg": 134.2, "sign": "Le", "sign_degree": 14.2 },
      "planets": [
        { "id": "sun", "longitude_deg": 270.5, "sign": "Cp", "house": 6, "retrograde": false },
        { "id": "moon", "longitude_deg": 45.2, "sign": "Ta", "house": 10, "retrograde": false },
        { "id": "mars", "longitude_deg": 130.4, "sign": "Le", "house": 1, "retrograde": false },
        { "id": "mercury", "longitude_deg": 10.6, "sign": "Ar", "house": 9, "retrograde": false },
        { "id": "jupiter", "longitude_deg": 190.5, "sign": "Li", "house": 3, "retrograde": false },
        { "id": "venus", "longitude_deg": 215.6, "sign": "Sc", "house": 4, "retrograde": false },
        { "id": "saturn", "longitude_deg": 280.2, "sign": "Cp", "house": 6, "retrograde": false },
        { "id": "rahu", "longitude_deg": 10.3, "sign": "Ar", "house": 9, "retrograde": true },
        { "id": "ketu", "longitude_deg": 190.3, "sign": "Li", "house": 3, "retrograde": true }
      ]
    },
    "D10": {
      "lagna": { "longitude_deg": 254.2, "sign": "Sg", "sign_degree": 14.2 },
      "planets": [
        { "id": "sun", "longitude_deg": 40.5, "sign": "Ta", "house": 6, "retrograde": false },
        { "id": "moon", "longitude_deg": 45.2, "sign": "Ta", "house": 6, "retrograde": false },
        { "id": "mars", "longitude_deg": 340.4, "sign": "Pi", "house": 4, "retrograde": false },
        { "id": "mercury", "longitude_deg": 130.6, "sign": "Le", "house": 9, "retrograde": false },
        { "id": "jupiter", "longitude_deg": 70.5, "sign": "Ge", "house": 7, "retrograde": false },
        { "id": "venus", "longitude_deg": 215.6, "sign": "Sc", "house": 12, "retrograde": false },
        { "id": "saturn", "longitude_deg": 40.2, "sign": "Ta", "house": 6, "retrograde": false },
        { "id": "rahu", "longitude_deg": 130.3, "sign": "Le", "house": 9, "retrograde": true },
        { "id": "ketu", "longitude_deg": 70.3, "sign": "Ge", "house": 7, "retrograde": true }
      ],
      "houses": [
        { "number": 1, "sign": "Sg", "lord": "Jupiter" },
        { "number": 2, "sign": "Cp", "lord": "Saturn" },
        { "number": 3, "sign": "Aq", "lord": "Saturn" },
        { "number": 4, "sign": "Pi", "lord": "Jupiter", "occupants": ["Mars"] },
        { "number": 5, "sign": "Ar", "lord": "Mars" },
        { "number": 6, "sign": "Ta", "lord": "Venus", "occupants": ["Sun", "Moon", "Saturn"] },
        { "number": 7, "sign": "Ge", "lord": "Mercury", "occupants": ["Jupiter", "Ketu"] },
        { "number": 8, "sign": "Cn", "lord": "Moon" },
        { "number": 9, "sign": "Le", "lord": "Sun", "occupants": ["Mercury", "Rahu"] },
        { "number": 10, "sign": "Vi", "lord": "Mercury" },
        { "number": 11, "sign": "Li", "lord": "Venus" },
        { "number": 12, "sign": "Sc", "lord": "Mars", "occupants": ["Venus"] }
      ]
    }
  },
  "karakas": {
    "chara": [
      { "rank": 1, "karaka": "AK", "planet": "Moon", "longitude_deg": 45.2, "sign": "Ta" },
      { "rank": 2, "karaka": "AmK", "planet": "Mercury", "longitude_deg": 160.6, "sign": "Vi" },
      { "rank": 3, "karaka": "BK", "planet": "Jupiter", "longitude_deg": 100.5, "sign": "Cn" },
      { "rank": 4, "karaka": "MK", "planet": "Mars", "longitude_deg": 250.4, "sign": "Sg" },
      { "rank": 5, "karaka": "PiK", "planet": "Saturn", "longitude_deg": 310.2, "sign": "Aq" },
      { "rank": 6, "karaka": "PK", "planet": "Rahu", "longitude_deg": 80.3, "sign": "Ge" },
      { "rank": 7, "karaka": "GK", "planet": "Venus", "longitude_deg": 185.6, "sign": "Li" },
      { "rank": 8, "karaka": "DK", "planet": "Sun", "longitude_deg": 150.5, "sign": "Vi" }
    ]
  },
  "dashas": {
    "vimsottari": {
      "seed_reference": "Moon",
      "seed_nakshatra": "Rohini",
      "seed_lord": "Moon",
      "balance": { "lord": "Moon", "years": 10, "start": "1990-01-01", "end": "2000-01-01" },
      "mahadashas": [
        { "lord": "Moon", "start": "1990-01-01", "end": "2000-01-01" },
        { "lord": "Mars", "start": "2000-01-01", "end": "2007-01-01" },
        { "lord": "Rahu", "start": "2007-01-01", "end": "2025-01-01" },
        { "lord": "Jupiter", "start": "2025-01-01", "end": "2041-01-01", "antardashas": [
          { "lord": "Jupiter", "start": "2025-01-01", "end": "2027-02-19" }
        ] },
        { "lord": "Saturn", "start": "2041-01-01", "end": "2060-01-01" }
      ],
      "current": {
        "as_of": "2026-12-10",
        "mahadasha": "Jupiter",
        "antardasha": "Jupiter"
      }
    }
  },
  "transits": {
    "as_of": "2026-12-10T09:00:00Z",
    "reference": {
      "natal_moon_sign": "Ta",
      "natal_lagna_sign": "Le",
      "natal_moon_nakshatra": "Rohini"
    },
    "planets": [
      { "id": "sun", "longitude_deg": 240.2, "sign": "Sg", "house_from_moon": 8, "house_from_lagna": 5, "retrograde": false },
      { "id": "moon", "longitude_deg": 45.2, "sign": "Ta", "house_from_moon": 1, "house_from_lagna": 10, "retrograde": false },
      { "id": "mars", "longitude_deg": 280.5, "sign": "Cp", "house_from_moon": 9, "house_from_lagna": 6, "retrograde": false },
      { "id": "mercury", "longitude_deg": 250.3, "sign": "Sg", "house_from_moon": 8, "house_from_lagna": 5, "retrograde": false },
      { "id": "jupiter", "longitude_deg": 160.3, "sign": "Vi", "house_from_moon": 5, "house_from_lagna": 2, "retrograde": false },
      { "id": "venus", "longitude_deg": 200.2, "sign": "Li", "house_from_moon": 6, "house_from_lagna": 3, "retrograde": false },
      { "id": "saturn", "longitude_deg": 100.4, "sign": "Cn", "house_from_moon": 3, "house_from_lagna": 12, "retrograde": false },
      { "id": "rahu", "longitude_deg": 80.3, "sign": "Ge", "house_from_moon": 2, "house_from_lagna": 11, "retrograde": true },
      { "id": "ketu", "longitude_deg": 260.3, "sign": "Sg", "house_from_moon": 8, "house_from_lagna": 5, "retrograde": true }
    ],
    "stationary_events": [
      { "planet": "Saturn", "type": "stationary_direct", "datetime_utc": "2026-11-28T00:00:00Z", "sign": "Cn", "house_from_moon": 3, "house_from_lagna": 12, "note": "Demo event; supplied by the engine." }
    ]
  }
}
```

## 3. What the Agent Validates First

- `metadata.zodiac` is `sidereal`, `house_system` is `whole_sign`,
  `node_type` is `true` — accepted.
- All longitudes are `0 <= x < 360`; all `sign_degree` values are
  `0 <= x < 30`.
- Each planet's `sign` matches its longitude (for example, 150.5° is Virgo).
- Houses are 1–12; the D-1 house of each planet matches its sign distance from
  Leo.
- D-1 has nine planets and a Lagna; D-9 and D-10 each have their own Lagna.
- The Vimsottari table is chronological and non-overlapping; `current.as_of`
  falls inside Jupiter–Jupiter.
- Birth-time uncertainty is **3 minutes**. D-10 Lagna is therefore a
  medium-confidence anchor, not a precise fact.
- No fields are missing for a career reading. No calculation is needed.

## 4. References Selected

- `references/life-areas.md` — career playbook.
- `references/foundations-signs-planets-houses.md` — functional nature of the
  Leo Lagna, house lords, and whole-sign bhavas.
- `references/vargas-and-koshas.md` — D-10 domain and reading rules.
- `references/dashas-and-timing.md` — Jupiter–Jupiter, temporary Lagna, period
  of effectiveness.
- `references/transits-and-gochara.md` — gochara from Moon, stationary Saturn.
- `references/synthesis-intuition-ethics.md` — evidence weighting, confidence,
  and the no-guarantee rule.

## 5. Evidence Table

| Claim | Data anchor | Principle | Weight |
| :--- | :--- | :--- | :--- |
| Career is expressed through communication, initiative, and self-promotion, not only through a stable employer. | `charts.D1.houses[9]` (10th house Taurus, lord Venus) and `charts.D1.planets[5]` (Venus in the 3rd, own sign Libra) | 10th lord placement and 10th-lord house | medium |
| Partnerships and clients are central to the career picture. | `charts.D1.planets[6]` (Saturn in the 7th, own sign Aquarius) | 7th house, 7th lord strength, and Saturn's role in the 10th from Moon | high |
| The consulting identity is supported: advisory, foreign, remote, or specialist work. | `charts.D10.houses[8]` (D-10 10th house Virgo, lord Mercury) and `charts.D10.planets[3]` (Mercury in the 9th with Rahu) | D-10 10th lord placement; Rahu's amplification; 9th-house foreign/higher knowledge | high |
| Client-facing work fits, but detachment or idealism can distort expectations. | `charts.D10.planets[4]` (Jupiter in the 7th with Ketu) | D-10 Lagna lord in the 7th; Ketu with the lord | medium |
| The current period supports expansion with hidden costs, travel, or behind-the-scenes work. | `dashas.vimsottari.current` (Jupiter–Jupiter) and `charts.D1.planets[4]` (Jupiter exalted in the 12th) | Dasha lord as temporary Lagna; 12th-house themes; exalted but house-bound planet | medium |
| Sustained effort is favored now; sudden financial risk is not. | `transits.planets[6]` (Saturn 3rd from Moon), `transits.planets[4]` (Jupiter 5th from Moon), `transits.planets[0]` (Sun 8th from Moon), `transits.planets[2]` (Mars 9th from Moon) | Gochara from Moon; mixed transit evidence | medium |

## 6. Counter-Indicators

- **Jupiter in the 12th** — exalted, but the 12th house can dilute or hide the
  result. Expansion may arrive through foreign, remote, or behind-the-scenes
  channels, with expenses before income.
- **Ketu with Jupiter in the D-10 7th** — client relationships may be marked by
  detachment, idealism, or a tendency to over-give. Contracts and pricing need
  clear boundaries.
- **Mars and Sun in the 8th and 9th from the Moon** — transit caution against
  impulsive resignation, sudden financial commitments, or overconfidence.
- **Three-minute birth-time uncertainty** — D-10 Lagna is sensitive. The career
  reading is medium confidence, not high.

## 7. Sample Answer

> **Short answer:** The chart supports a gradual, relationship-led move toward
> independent consulting — especially advisory, specialist, foreign, or remote
> work — but it does not support a sudden resignation. Build a client pipeline
> and a cash buffer first, and consider a hybrid transition rather than a clean
> break.
>
> **Why:** Your D-1 10th lord Venus sits in the 3rd in its own sign, so career
> grows through communication, initiative, and visibility. Saturn in the 7th in
> its own sign makes clients and partnerships a foundation, and the D-10 puts
> the 10th lord Mercury in the 9th with Rahu: consulting, foreign clients, and
> specialist positioning are supported. The D-10 Lagna lord Jupiter sits in the
> 7th with Ketu, which is client-facing but warns against idealizing the move.
> Jupiter–Jupiter is an expansive period, yet Jupiter is in the 12th: growth may
> come with travel, foreign/remote work, or upfront costs. Saturn transiting the
> 3rd from your Moon supports steady effort; Mars and the Sun transiting the 8th
> and 9th counsel against a sudden financial leap.
>
> **Timing:** Use the next six months to test demand, secure two or three paying
> clients, and set a minimum runway. The chart favors a staged transition, not a
> single leap. Confidence: **medium** — the career signals are coherent, but the
> three-minute birth-time uncertainty weakens fine D-10 judgments.
>
> **Disclaimer:** AI-generated interpretation of traditional Jyotish symbolism.
> Educational and reflective use only; not medical, psychological, legal, or
> financial advice. Do not use as the sole basis for a critical decision. The
> model can make mistakes. See `DISCLAIMER.md`.

## 8. What the Agent Did Not Do

- It did not calculate a longitude, Lagna, nakshatra, varga, arudha, karaka,
  dasha date, transit position, or ashtakavarga value.
- It did not adjust the dasha dates for the three-minute birth-time uncertainty.
- It did not import Western astrology, numerology, or any non-Vedic technique.
- It did not predict a guaranteed outcome, income, or promotion.
- It did not tell the user to quit or stay; it described the symbolic weather and
  left the decision with the user.
