# Getting a Calculated Chart

The skill does **not** calculate a chart. It interprets data produced by an
external Jyotish engine. You can use any engine that can give you the calculated
values in the contract, or transcribe them from a clear chart report.

This guide is optional. It is **not** a requirement, and the project is not
affiliated with any software vendor.

---

## Option 1: MCP server or API (preferred)

Use a Jyotish MCP server or API that returns calculated positions, vargas, dashas,
and transits. Map its response to
[`schemas/chart-input.schema.json`](schemas/chart-input.schema.json). This is the
most reliable path because the values are already structured.

If the provider has no adapter, paste its JSON or text output and use
[`input-conversion-guide.md`](input-conversion-guide.md).

---

## Option 2: Jagannatha Hora (Windows)

**Jagannatha Hora (JHora)** is free Vedic astrology software by P.V.R. Narasimha
Rao. It is **Windows-only**; the official page notes that it does not run natively
on macOS, Linux, iOS, or Android.

Official download and documentation:

<https://www.vedicastrologer.org/jh/>

The project is independent and does not distribute, endorse, or support JHora.
Download it from the official site and check the version.

### Steps

1. Install JHora and open it.
2. Go to **Edit → Birth Data**.
3. Enter the birth date, exact time, and place.
4. Set the calculation preferences:
   - ayanamsa: choose one and record it (for example, Lahiri/Chitrapaksha);
   - house system: use **whole-sign** if available; the skill does not accept
     bhava chalit or Placidus data;
   - node type: true or mean; record which one.
5. Open the chart and confirm the Lagna, planets, and houses.
6. Use **Edit → Copy Complete Calculations** if available. This copies a text
   report with positions, vargas, and dashas.
7. Paste the report into the agent, or transcribe the explicit values into
   [`schemas/chart-input.schema.json`](schemas/chart-input.schema.json).

### Important

- JHora's copied report is **text**, not JSON. The agent can extract explicit
  values, but it will validate them and will ask for anything missing.
- Do not use a screenshot or a scanned chart if the values are unclear. Ask for a
  text export or paste the table.
- Record the JHora version, ayanamsa, node type, and house system in
  `metadata`.
- The skill never calculates missing positions, vargas, dashas, or transits, even
  if JHora is installed.

---

## Option 3: Another engine or a human astrologer

You can also use:

- another Vedic astrology program that exports calculated values;
- a reputable human Jyotishi who can provide a chart report;
- a spreadsheet you fill from a trusted calculation source.

Whatever you use, record the ayanamsa, house system, node type, and birth-time
uncertainty. The skill cannot compare readings that use incompatible conventions.

---

## Non-Windows users

JHora is Windows-only. Options:

- run it in a Windows virtual machine or a compatibility layer, if you are
  comfortable doing so;
- use an MCP/API calculator;
- use another Vedic astrology engine;
- ask a human Jyotishi for the calculated chart.

Do not use a random online calculator without checking its ayanamsa, house
system, and node type. A chart calculated with different conventions is not
interchangeable with this skill's contract.

---

## What to record

- exact birth date, time, timezone, and place coordinates;
- birth-time uncertainty in minutes;
- ayanamsa;
- house system;
- node type (true or mean);
- software name and version;
- whether the chart is D-1 only or includes vargas, dashas, and transits.

These fields are part of the data contract. If they are missing, the agent asks.

---

## Verification

Some guides suggest checking a chart by asking for past-life events. **This skill
does not do that.** Past-life claims are unfalsifiable and cannot verify a chart;
using them that way is circular.

Better checks:

- confirm the birth data and its source;
- state the birth-time uncertainty;
- check sign/longitude, house/Lagna, nakshatra/pada, and dasha order for internal
  consistency;
- for a time-sensitive question, ask a qualified human astrologer about
  event-based rectification. The agent does not rectify a birth time.

---

## Privacy

JHora runs locally, but any data you paste into an LLM or an API leaves your
machine according to that provider's policy. Share only the chart data you need,
and do not paste someone else's birth data without permission.
