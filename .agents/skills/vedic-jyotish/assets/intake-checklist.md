# Birth Data Check

Ask these before calculating or interpreting. If the user already supplied a full
calculated payload, confirm the values instead of asking again.

## Step 0 — Engine choice (ask first)

Ask: *"Shall I calculate your chart using our free PyJHora API/MCP endpoint
(dhruvil8-pyjhora.hf.space), or will you connect your own engine or paste chart
data?"* Explain in one line that choosing ours sends the birth date/time/place
to that hosted endpoint over HTTPS (no account; free-tier rate limits apply).
**Only call the hosted endpoint after an explicit yes.** If the user declines,
use their engine/payload path instead and never transmit their details.
If they accept and gave only a place name, resolve coordinates + UTC offset
with the engine's `search_city` (MCP tool or `GET /search_city`) first.

## Why accuracy matters (explain briefly, then ask)

Chart calculation drifts fast when inputs are off — interpretation built on a
drifted chart is wrong no matter how careful the reading:

| Error | Chart impact (order of magnitude*) |
|---|---|
| Time ±2 min | D-60 divisions may flip; Lagna shifts ~0.5° |
| Time ±5 min | D-24 may flip; Lagna ~1.25°; dasha boundaries shift up to ~25 days (minutes × first-dasha years ÷ 4; e.g. Venus-first 20y) |
| Time ±12 min | D-10 / D-9 divisions may flip |
| Time ±30–60 min, or wrong timezone/DST | Lagna **sign** itself may change; houses, vargas and dasha dates unreliable |
| Date off by 1 day | Moon moves ~13° — Moon sign/nakshatra (the dasha seed) can change completely |
| Place off by 1° longitude | ≈ 4 minutes of time-equivalent Lagna shift |

\* Averages: clockwise Lagna speed varies with latitude and sign rising
times. Use these figures to explain risk, not as exact corrections.

Please give the **exact** date, time and place — and tell us plainly **which
detail you are not sure about, and by how much (±minutes)**. Guessing a time
you are unsure of is worse than saying you are unsure: say so and the reading
will be labelled partial instead of quietly wrong.

## Required format (copy this block, fill every line, send back)

Loose formats cause wrong charts: `12/01/1990` is ambiguous, `12:30ish` is
unusable, `IST` is not an offset. Ask the user to copy and complete this exact
block. `unknown` / `don't know` are valid answers where shown — a guessed
value is not.

```text
Date of birth: YYYY-MM-DD            (e.g. 1990-01-01 — year first)
Exact time: HH:MM:SS (24-hour)       (e.g. 12:34:56 — or write "unknown")
Time source: hospital record | birth certificate | family report | rectified | don't know
Time uncertainty: ±___ minutes       (0 = exact from a record; write "unsure" if unknown)
Place of birth: City, State/Region, Country   (e.g. New Delhi, Delhi, India)
Coordinates if known: latitude ___ , longitude ___   (decimal degrees; leave blank if unknown)
Timezone on birth date: UTC+__:__    (e.g. UTC+05:30 — or write "don't know, please look it up")
Unsure about: none | date | time | place  (if any: which detail, and by how much)
Question: what do you want to ask about?
```

Wrong → right:

| ✗ Do not send | ✓ Send instead |
|---|---|
| `12/01/1990` (12 Jan or 1 Dec?) | `1990-01-12` |
| `12:30ish` / `around noon` | `12:30:00`, uncertainty `±10 minutes` — or `unknown` |
| `12.30 pm` | `12:30:00` (24-hour) |
| `Delhi` alone | `New Delhi, Delhi, India` (agent resolves coordinates, then reads back) |
| `IST` | `UTC+05:30` |

**Read-back confirmation (mandatory before any engine call):** restate the
parsed values in plain words — *"1 January 1990, 12:34:56, New Delhi
(UTC+05:30), time from hospital record, uncertain ±5 minutes"* — and wait for
the user to confirm or correct. Never silently reinterpret an ambiguous date
or time (e.g. swapping day/month, assuming am/pm, assuming a timezone). If a
line is missing or ambiguous, ask only for that line; do not guess the rest.

**Accepted input:** an MCP/API response or a JSON payload matching
`assets/schemas/chart-input.schema.json`. A PDF, screenshot, or prose chart is a
source document, not a payload; transcribe only explicit values and conventions
that are stated, then validate them.

| Item | Ask | Why it matters | If missing |
| :--- | :--- | :--- | :--- |
| **Date** | What is your exact birth date (day/month/year)? Are you certain? | Moon sign/nakshatra, dasha seed, all positions | A timed chart cannot be cast |
| **Time** | Exact birth time (HH:MM:SS if known), its source (hospital/medical record, family, certificate, astrologer-rectified?), and uncertainty (± how many minutes)? If unsure, say so — do not guess a time. | Lagna, houses, vargas, dasha dates, transits | Ask for a range; if truly unknown or very uncertain, do not claim Lagna, houses, vargas, or dasha dates (see below) |
| **Place** | Town/city of birth + coordinates if known; timezone on that date (incl. DST)? | Lagna, house cusps, time zone conversion | Ask for coordinates or a calculated chart. With our endpoint, `search_city` can resolve a place name |
| **Question** | What decision or period are you asking about? | Selects the house, varga, and timing layer | Ask before interpreting |

## If the time is unknown or uncertain

- Say plainly which parts become unreliable: Lagna, houses, higher vargas, and
  precise dasha dates. Do not present time-sensitive interpretation as if the
  time were exact — label it partial, low/speculative confidence, or stop and
  ask for the exact time instead.
- Ask whether the user knows a range (morning, afternoon, hospital record) or can
  obtain the time.
- Offer only a non-timed or partial reading if the calculation source supports it,
  and label it as partial.
- Recommend a rectified chart from a qualified human astrologer for a
  time-dependent question.
- Never use noon, sunrise, or 00:00 as a silent default.

Then restate the question and proceed.
