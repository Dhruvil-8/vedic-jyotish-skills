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
