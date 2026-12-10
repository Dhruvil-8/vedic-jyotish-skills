# Annual Charts, Muhurta, Mundane, and Prasna

This reference covers the four Vedic auxiliary contexts in which a chart is cast
for something other than a birth: the **year**, an **election**, a **collective**,
and a **question**.

**Calculation boundary:** the annual chart, solar-return moment, tithi-return
moment, muntha, varshesha, sahams, panchavargiya bala, panchanga, muhurta
windows, and prasna chart must all come from the MCP/API or the user. Never cast
a chart, never compute a return date, and never select a muhurta by hand.

**Tradition lock:** these are Vedic Jyotish auxiliaries. Tajaka is a recognized
Vedic sub-system, but its aspects and yogas are **not** the same as Parashari
aspects and must not be mixed into a natal reading. Do not import Western solar
returns, Western horary, or Western electional rules.

Primary sources: *Vedic Astrology: An Integrated Approach*, Part 4 (chs. 27–31,
printed pp. 367–416), ch. 35 (pp. 460–470), ch. 36 (pp. 471–481), and the
traditional Tithi Pravesha and prasna material noted below.

---

## 1. Annual Charts: The General Rule

An annual chart is a one-year lens. It can refine the timing of what the natal
chart already promises, but it **cannot create a promise** that the natal chart
denies.

Use annual charts when the question is:

- “What is the theme of this year?”
- “Which months are strongest for this matter?”
- “Will this already-promised event happen this year?”

Do not use an annual chart to:

- replace the natal chart;
- override a clear natal denial;
- make a standalone prediction about a person without a birth chart;
- predict death, disaster, or a fixed outcome.

There are two main annual systems in this skill:

1. **Tajaka Varshaphal** — the solar-return annual chart.
2. **Tithi Pravesha** — the soli-lunar return annual chart.

Use whichever the payload supplies. Do not mix their year lords or dashas.

---

## 2. Tajaka Varshaphal

### 2.1 Casting and baseline

The Tajaka annual chart is cast for the exact moment Sun returns to its natal
sidereal longitude. The textbook casts it for the **birthplace coordinates**,
even if the native now lives elsewhere.

**Convention note:** the textbook uses the **sidereal** solar return. Rao's 2014
paper argues for a **tropical** solar return and redefines the chart accordingly.
This skill follows the convention named in the payload and never converts between
them. If the source uses the tropical-return definition, label it and do not mix
it with the sidereal textbook method.

Judge the annual chart like a natal chart, but only for the one-year period:

- annual Lagna and its lord;
- Muntha;
- Varshesha (year lord);
- planets, houses, yogas, arudhas, and the relevant vargas;
- Sahams for specific matters.

The annual chart does not change the natal chart's basic promises. It shows how
those promises are distributed through the year.

### 2.2 Muntha

Muntha is the natal Lagna progressed at **one rasi per year**. It is as important
as the annual Lagna.

Read:

- planets in Muntha — the dominant flavour of the year;
- Muntha's house from the annual Lagna;
- the Muntha lord and its condition;
- aspects to Muntha.

| Muntha house from annual Lagna | Typical result |
| :--- | :--- |
| 9, 10, 11 | Excellent: prosperity, status, gains |
| 1, 2, 3, 5 | Good: health, wealth, success, fame |
| 6, 8, 12 | Difficult: illness, troubles, expenditure |
| 4 | Disputes, loss of position |
| 7 | Marital troubles, hardship |

A strong planet in Muntha improves the year; a weak or afflicted planet
complicates it. Do not ignore the planet's natal significations.

### 2.3 Varshesha (Lord of the Year)

The year lord is the most important planet of the year. The five candidates are:

1. the ruler of the annual sign containing the **Sun** (day chart) or **Moon**
   (night chart);
2. the lord of **natal Lagna**;
3. the lord of **Muntha**;
4. the lord of **annual Lagna**;
5. the **Triraasi lord** of the annual Lagna (day or night).

Selection:

1. Shortlist candidates with a benefic aspect on the annual Lagna.
2. Among them, choose the highest **Panchavargiya Bala**.
3. If two are equal, choose the one that qualified in more of the five categories.
4. If none has a benefic aspect, a malefic aspect may be accepted.
5. If none aspects Lagna, choose the strongest by Panchavargiya Bala.
6. If all fail, use the first candidate.

Steps 4–6 are the textbook's own fallbacks, not inventions: accept a malefic
aspect, then a very strong candidate, then the first candidate.

**Calculation boundary:** the candidate list, the aspects, and the
Panchavargiya Bala must be supplied or explicitly derivable from supplied
values. Do not compute Panchavargiya Bala by hand.

### 2.4 Panchavargiya Bala

Panchavargiya Bala is the five-fold strength used in Tajaka:

1. **Kshetra Bala** — rasi strength: own 30, friend 15, enemy 7.5.
2. **Uchcha Bala** — proximity to deep exaltation, maximum 20.
3. **Hadda Bala** — hadda division: own 15, friend 7.5, enemy 3.75.
4. **Drekkana Bala** — D-3 strength: own 10, friend 5, enemy 2.5.
5. **Navamsa Bala** — D-9 strength: own 5, friend 2.5, enemy 1.25.

Add the five and divide the sum by 4. The result is Panchavargiya Bala.
Traditional bands: below 5 weak; 5–10 ordinary; 10–15 strong; 15–20 very
strong; above 20 extraordinarily strong.

Use the supplied score and the source's thresholds. Do not attempt to reproduce
the calculation.

### 2.5 Harsha Bala

Harsha Bala is a four-source strength used in some Tajaka readings:

1. prescribed house placement;
2. exaltation or own sign;
3. masculine/feminine planet in a prescribed house;
4. day/night birth of the annual chart.

The textbook's thresholds:

| Units | Strength |
| ---: | :--- |
| 20 | Exceedingly strong |
| 15 | Fully strong |
| 10 | Average |
| 5 | Little |
| 0 | None |

Harsha Bala is optional. Use it only when supplied.

### 2.6 Sahams

A saham is a sensitive point for a specific matter. Each has a formula of the
form **A − B + C**, with a day/night variant. Examples include:

- **Punya Saham** — fortune, merit;
- **Vivaha Saham** — marriage;
- **Rajya Saham** — power, kingdom;
- **Artha Saham** — wealth;
- **Vidya Saham** — learning;
- **Kali Saham** — accident, conflict.

Use supplied saham longitudes. A saham becomes active when its lord, the relevant
house lord, or a karaka forms **Ithasala** with it, or transits close to it.

**Do not compute a saham.** The formula involves a conditional 30° adjustment
and a day/night reversal that is easy to get wrong.

### 2.7 Tajaka aspects

Tajaka uses its own aspect set:

| Aspect | Houses | Nature |
| :--- | :--- | :--- |
| Trine | 5, 9 | Strong benefic |
| Sextile | 3, 11 | Weak benefic |
| Square | 4, 10 | Weak malefic |
| Conjunction | same house | Strong malefic |
| Opposition | 7 | Strong malefic |
| Semi-sextile | 2, 12 | Neutral |

**Deeptamsa (orb):** Sun 15°, Moon 12°, Mars 8°, Mercury 7°, Jupiter 9°,
Venus 7°, Saturn 9°.

Tajaka aspects are not the same as Parashari graha drishti. Use them only inside
a Tajaka annual, monthly, or prasna chart. Do not carry them into the natal
chart.

### 2.8 The sixteen Tajaka yogas

| Yoga | Definition | Result |
| :--- | :--- | :--- |
| **Ishkavala** | Planets only in kendras and panapharas; apoklimas empty | Wealth, happiness, fortune |
| **Induvara** | Planets only in apoklimas; kendras and panapharas empty | Disappointment, worry, illness |
| **Ithasala** | Two planets aspect; the faster planet is less advanced in its rasi than the slower | Fulfilment; success |
| **Eesarpha** | Two planets aspect; the faster planet is more advanced than the slower | Failure; disappointment |
| **Nakta** | No direct Ithasala, but a faster planet forms Ithasala with both | Fulfilment through a third party |
| **Yamaya** | No direct Ithasala, but a slower planet forms Ithasala with both | Fulfilment through a third party after delay |
| **Manahoo** | Mars or Saturn conjoins the faster planet in an Ithasala, within orb | Cancels Ithasala; failure, quarrel, loss |
| **Kamboola** | Moon forms Ithasala with one or both planets in an Ithasala | Empowers and seals the Ithasala |
| **Gairi-Kamboola** | Moon in the last degree of a rasi will form Ithasala with a strong planet after entering the next; Moon must not be exalted, debilitated, or in its own navamsa, drekkana, or hadda | Success with external help after delay |
| **Khallasara** | Lagna lord sits between Moon and planet X without Ithasala with either | Destroys the significations of X |
| **Radda** | Ithasala involves a debilitated, combust, retrograde, or weak planet | Negates Ithasala; bad results |
| **Duhphali-Kutta** | Faster planet strong, slower planet weak, in Ithasala | Realization of ambitions |
| **Duttota** | Two weak planets in Ithasala, one rescued by Ithasala with a strong planet | Good results; rescue |
| **Thambira** | A planet in the last degree forms Ithasala with a slower planet after entering the next rasi | Success after delay and hard work |
| **Kutta** | A planet in Lagna is aspected by a strong planet in own/exaltation sign in a kendra or panaphara | Desires of the Lagna planet fulfilled |
| **Durupha** | Ithasala between planets in dusthanas that are combust, retrograde, or debilitated | Powerless; no good result |

**Ithasala subtypes:**

- **Vartamaana** — both planets within each other's orb; present fulfilment.
- **Poorna** — advancements within 1°; speedy fulfilment.
- **Bhavishya** — the faster planet is within 1° of entering orb; fulfilment after
  delay.

**Retrograde rule:** if the faster planet is retrograde and less advanced, it is
moving away, so there is no Ithasala. If the faster planet is retrograde and more
advanced, it is moving toward the slower planet, so Ithasala can form. If the
slower planet is retrograde, the aspect can form faster.

These yogas overlap and can convert into one another. Read the whole set, not one
yoga in isolation.

**Textbook inconsistency:** the Duhphali-Kutta definition says the faster planet
must be strong and the slower weak, but the textbook's worked example makes
Saturn (slower) strong and Mars (faster) weak. Treat the yoga as “one strong, one
weak in Ithasala,” state the ambiguity, and do not use it as a decisive factor.

**Thambira note:** the primary textbook requires a last-degree planet and a
**slower** moving partner. It does not add a separate “strong faster planet”
condition; judge the result by the strength of both participants.

### 2.9 Annual dashas

Three annual dashas are used:

1. **Patyayini Dasa** — based on the longitudes of Lagna and the seven planets;
   specifically meant for Tajaka charts. The textbook finds it the most precise
   for annual events.
2. **Mudda Dasa (Varsha Vimsottari)** — Vimsottari compressed to a solar year.
   Sun 18 days, Moon 30, Mars 21, Rahu 54, Jupiter 48, Saturn 57, Mercury 51,
   Ketu 21, Venus 60.
3. **Varsha Narayana Dasa** — Narayana compressed to a solar year.

Use supplied tables. When several annual dashas agree on the same period, raise
confidence. When they disagree, prefer Patyayini for event precision and use the
others as context.

### 2.10 Sudarsana Chakra Dasa

Sudarsana Chakra Dasa is a natal dasha of the twelve houses, one year per house,
cycling every twelve years. It is also the timing backbone of Tajaka annual,
monthly, and sixty-hour charts.

- The dasa house is the house from the strongest of Lagna, Moon, and Sun (or from
  all three in the full Sudarsana Chakra).
- The antardashas are the twelve houses from the dasa sign.
- At the start of a dasa, cast the Tajaka annual chart and judge it with the dasa
  sign as Lagna.

Interpretation:

- benefics in quadrants, trines, and the 8th from the dasa sign support the year;
- benefics elsewhere (except the 6th and 12th) support the house they occupy;
- malefics in the 3rd, 6th, and 11th support the year;
- malefics elsewhere spoil the houses they occupy;
- Rahu damages the house it occupies.

**Modern convention note:** some schools use only the strongest of Lagna, Moon,
and Sun; others use the full three-wheel Chakra. State the convention supplied by
the source.

---

## 3. Tithi Pravesha

Tithi Pravesha (TP) is the annual return of the birth tithi — the same
Sun–Moon angular relationship as at birth, in the same soli-lunar month.

Judge it like a natal chart for the year:

- annual Lagna and its lord;
- the house, lord, karaka, and arudha of the matter;
- the relevant vargas;
- the year lord.

### Year lord

In the Tithi Pravesha tradition, the **lord of the hora** at the TP moment is the
year lord. Houses owned and occupied by the year lord gain importance during the
year.

Some sources also give weight to the **Vara lord** (weekday lord). Use whichever
the payload identifies, and do not mix the two silently.

### Timing within the year

Use compressed nakshatra dashas selected by the same conditional-dasha logic as
the natal chart. The method is sensitive to birth time; use it only when the
source states that the birth time is reliable.

### Convention warning

Tithi Pravesha has multiple definitions in modern practice, including whether the
soli-lunar month is defined by the sidereal or tropical sign of the Sun–Moon
conjunction. This skill uses only the convention supplied by the calculation
source. Do not attempt to resolve the convention by reasoning; ask.

---

## 4. Muhurta (Electional Astrology)

### 4.1 What a muhurta is

A muhurta is the moment a new task is **actually begun**, not merely the moment
papers are signed. The definition depends on the act:

- marriage: the tying of the knot or the exchange of vows;
- joining a job: starting the work, not only accepting the offer;
- entering a house: starting to live there, traditionally symbolized by lighting
  the stove or warming milk;
- starting a business: the first operational act.

Clarify the defining act before judging the chart.

### 4.2 The five limbs of panchanga

A muhurta is judged from:

1. **Tithi** — lunar day;
2. **Vara** — weekday;
3. **Nakshatra** — Moon's nakshatra;
4. **Yoga** — Sun–Moon yoga;
5. **Karana** — half-tithi.

Plus the **Lagna** and the **hora lord**.

For each task, different tithis, weekdays, nakshatras, and lagnas are preferred.
The textbook gives a table of common guidelines but explicitly says they are
guidelines, not final recommendations.

### 4.2.1 Common avoidances

Check the supplied panchanga for the standard avoidances:

- **Rahu Kalam** — the daily inauspicious Rahu period;
- **Yamaganda and Gulika Kala** — the daily Yamaganda and Gulika periods;
- **Vishti / Bhadra** — the inauspicious karana;
- **Rikta tithis** — 4th, 9th, 14th, 19th, 24th, and 29th;
- eclipses, sankranti, and other source-specific avoidances.

These are standard regional muhurta practice, not a universal classical list.
Do not compute them; use the panchanga supplied by the engine and label the
regional convention.

### 4.3 Strength over thumb rules

A strong chart with a favorable first dasha is more important than mechanically
satisfying every checklist. Evaluate:

- Lagna and Lagna lord;
- the house of the matter and its lord;
- the relevant karaka;
- the relevant domain varga;
- the first Vimsottari dasha;
- the running hora lord;
- tara bala from the native's janma nakshatra.

### 4.4 Domain varga for muhurta

| Activity | Strong houses / varga |
| :--- | :--- |
| Joining a job | 1st, 6th, 10th; D-10 |
| Starting education | 1st, 2nd, 4th, 5th; D-24 |
| Buying a vehicle | 1st, 4th; A4; D-16 |
| Entering a house | 1st, 4th; Venus; D-4 |
| Buying property | 1st, 4th; Mars; D-4 |
| Marriage | 1st, 7th, UL; D-9 |
| Spiritual initiation | 1st, 5th, 9th, 12th; D-20 |

### 4.5 House hygiene

Traditional guidelines:

- keep the **8th house empty** for new beginnings;
- keep the **7th house clean** for marriage;
- keep the **10th house clean** for early-childhood ceremonies;
- prefer a strong 4th house for house entry and property;
- avoid a badly afflicted Lagna lord and Moon.

An empty house is not automatically good. If the house is occupied by strong
benefics forming a protective yoga, the occupancy can be better than emptiness.
The textbook itself notes that expert astrologers often deviate from these norms
with success. Explain the tension rather than pretending the rule is absolute.

### 4.5.1 Common task guidelines

The textbook's Table 79 gives starting guidelines. They are not final
recommendations; the exact muhurta must come from the calculation source and the
native's chart.

| Task | Tithis | Weekdays | Lagnas | Check |
| :--- | :--- | :--- | :--- | :--- |
| Construction of a house | 2, 3, 5, 7, 11, 13, 15 | Mon, Wed, Thu, Fri | Ta, Ge, Vi, Sg, Aq, Pi (Le, Sc) | 8th empty |
| Entering a new house | 2, 3, 5, 7, 10, 11, 13, 15 | Mon, Wed, Thu, Fri | Ta, Ge, Le, Vi, Sc, Sg, Aq, Pi | 8th empty; 4th strong |
| Naming a child | 2, 3, 5, 7, 10, 11, 13 | Sun, Mon, Wed, Thu, Sat | Benefic-owned | 8th empty |
| First rice | 2, 3, 5, 7, 10, 13, 15 | Sun, Mon, Wed, Thu, Fri | Benefic-owned | 10th empty |
| Teaching the alphabet | 2, 3, 5, 7, 10, 11, 12 | Mon, Wed, Thu, Fri | Ge, Vi, Sg, Pi | 8th empty; Uttarayana better |
| Sacred thread | 2, 3, 5, 10, 11 (6, 12) | Mon, Wed, Thu, Fri | Benefic-owned | 8th empty |
| Wedding | 2, 3, 5, 7, 10, 11, 12, 13, 15 | Mon, Wed, Thu, Fri | Benefic-owned | 7th clean |
| Placing new idols | 2, 3, 5, 7, 8, 10, 11, 12, 13 | Sun, Mon, Wed, Thu, Fri | Ta, Ge, Le, Vi, Sc, Sg, Aq, Pi | Uttarayana for gentle deities; Dakshinayana for aggressive deities |

The textbook also lists preferred nakshatras for each task. Use the supplied
panchanga and the source table; do not reconstruct the nakshatra list from memory.

### 4.5.2 Additional task themes

These are classical/regional themes, not a complete Muhurta Chintamani catalogue.
Use the supplied panchanga and label the convention.

| Task | What to check | Note |
| :--- | :--- | :--- |
| Travel | direction, tithi, nakshatra, Lagna, Moon; avoid rikta/Vishti | Directional rules vary by region |
| Buying or selling | weekday, nakshatra, Lagna, 7th/11th houses, Moon | For property, add D-4 and Mars/Venus |
| Agriculture or sowing | nakshatra, tithi, Lagna, Moon, season | Rain and crop rules are Samhita material; not covered |
| Funeral | nakshatra, tithi, Lagna; local custom | Follow family and regional practice |
| Mantra initiation | tithi, nakshatra, Lagna, Jupiter; qualified teacher | Do not prescribe a mantra or diksha |

Do not present these as universal rules. The exact muhurta must come from the
calculation source and the native's chart.

### 4.6 Hora and tara bala

- The **hora lord** should be a functional benefic for the native and favorable to
  the target house and arudha. For a wedding, check the 7th house and UL; for a
  house entry, the 4th house and A4.
- The **transit Moon's nakshatra** should be a favorable tara from the native's
  janma nakshatra: Sampat, Kshema, Saadhana, Mitra, or Parama Mitra. Avoid Vipat,
  Pratyak, and Naidhana.

### 4.7 First dasha

The first Vimsottari dasha of the muhurta chart should belong to a favorable
planet for the task. If the task has a known maximum duration, compress
Vimsottari to that duration. If it has no fixed duration, use the natural
120-year cycle.

### 4.8 Regional variation

Muhurta rules vary by region and family tradition. Ask which convention the user
follows. Do not present one regional checklist as universal.

---

## 5. Mundane Astrology

### 5.1 What it covers

Mundane Jyotish interprets the collective fortune of a nation, institution,
city, or event. Possible charts:

- the nation's independence or founding chart;
- a leader's birth chart;
- a swearing-in chart;
- a lunar new year chart;
- a solar new year or solar ingress chart;
- a monthly or annual Tajaka chart for the collective.

The **beginning of a new order** is more important than a routine change of
leadership. Use the founding chart as the primary national chart when available.

### 5.2 Re-interpreted houses

| House | Mundane significations |
| :--- | :--- |
| 1 | General state, public health, cabinet |
| 2 | Revenue, wealth, imports, commerce, allies |
| 3 | Telecommunications, transport, media, journalism |
| 4 | Education, students, real estate, agriculture, public mood |
| 5 | Children, births, crime, parks, leaders' mentality |
| 6 | Debt, disease, armed forces, territorial attacks |
| 7 | Women's health, war, foreign relations, infant mortality |
| 8 | Death rate, treasury, sudden troubles, instability |
| 9 | Temples, judiciary, righteousness, fortune |
| 10 | Ruler, politics, parliament, exports, revolution |
| 11 | Gains from other nations, trade, friendships |
| 12 | Secret enemies, plots, hospitals, wars, losses |

### 5.3 Re-interpreted vargas and arudhas

- **D-9:** international relations and role in world polity.
- **D-10:** political activity and governance.
- **D-11:** war and terrorism.
- **D-8:** sudden external troubles and natural calamities.
- **D-30:** internal disturbances and violence.
- **D-24:** universities, science, technology, arts, research.
- **AL:** how the nation is perceived.
- **A3:** weapons and media.
- **A6:** enemies.
- **A7:** allies.

### 5.4 Lunar and solar charts

- **Lunar new year:** the chart at the exact Sun–Moon conjunction in Pisces.
- **Lunar month:** the chart at each Sun–Moon conjunction.
- **Solar new year:** the chart when Sun enters Aries (or, in some traditions,
  Capricorn).
- **Solar month:** the chart when Sun enters a rasi; movable ingresses are
  especially important.

For timing, compress Vimsottari or a rasi dasha to the chart's period of effect.
For a lunar year, 120 years compress to about 360 days, so each year becomes
three days. For a lunar month, each year becomes about 0.25 days.

### 5.5 Swearing-in charts

A swearing-in chart shows the tone of a leader's tenure. Compress Narayana dasha
from 120 years to the maximum constitutional term. For a five-year term, each
year becomes about half a month.

### 5.6 Ethical caution

Mundane readings can become inflammatory. Do not:

- predict war, assassination, coup, or disaster as a certainty;
- attribute collective suffering to a party, community, or leader;
- use a national chart to justify prejudice;
- present a political opinion as an astrological fact.

Describe **pressures, themes, and windows of caution**. Emphasize that collective
charts are interpretive models, not verdicts on real people.

**Kota Chakra and Tripataki Chakra:** specialized classical transit charts. This
skill does not cover them; use them only if the source supplies the chart and
label the convention.

---

## 6. Prasna (Horary)

A prasna chart is cast for the moment a question is asked. The skill **never
casts** a prasna chart; it interprets one supplied by the MCP/API.

### 6.1 Basic references

- **Lagna:** the querent, the question, and the current situation.
- **Lagna lord:** the querent's capacity and intent.
- **Moon:** the mind and the emotional truth of the question.
- **7th house:** the other party, the opponent, or the outcome.
- **House of the matter:** the primary house for the subject.
- **Its lord and karaka:** the actual agent of the matter.
- **Arudha of the house:** the visible outcome.
- **Tajaka yogas:** applicable to prasna charts, especially Ithasala and
  Eesarpha.

### 6.2 The method

1. Confirm the question and the exact prasna chart time.
2. Identify the house and lord of the matter.
3. Check the strength and mutual aspect of Lagna lord and the matter lord.
4. Check Ithasala (fulfilment) or Eesarpha (separation) between them.
5. Check the Moon's condition, nakshatra, and tara.
6. Check the relevant saham and its lord.
7. Check the timing via the Moon's movement and the annual/transit context.
8. Give a clear answer with confidence and caveats.

**Moon rule:** in Tajaka prasna the Moon is the key applicator. Check whether it
forms Ithasala with the matter lord, carries the matter lord's aspect to another
planet, or translates between two planets. Without Moon support, the matter is
less likely to fructify; with it, the indication is stronger.

### 6.2.1 Question-to-house map

| Question | Primary houses / karakas |
| :--- | :--- |
| Marriage or relationship | 7th, UL, Venus, DK |
| Career, job, status | 10th, A10, Saturn, Sun, AmK |
| Money, income, debts | 2nd, 11th, HL, Jupiter |
| Health and stress | 1st, 6th, Lagna lord, Sun |
| Travel, relocation | 3rd, 9th, 12th, Moon |
| Litigation and conflict | 6th, 7th, Mars, Saturn |
| Education and exams | 4th, 5th, Mercury, Jupiter |
| Children | 5th, Jupiter, PK |
| Property and vehicles | 4th, Mars, Venus, D-4 |
| Spirituality and moksha | 9th, 12th, Jupiter, Ketu |
| Lost object | 2nd, 4th, 11th; use the classical rule supplied by the source |

### 6.2.2 Classical prasna sources

The primary textbook uses Tajaka yogas for prasna but does not reproduce the full
Prasna Marga or Ashtamangala Prasna systems. If the source supplies those
techniques, interpret them with their own rules; do not mix them with Tajaka
aspects or Parashari drishti.

- **Prasna Marga:** read the Lagna, the matter house and lord, the karaka, the
  Moon, and the relevant saham. Use the source's own aspect and timing rules.
- **Ashtamangala Prasna:** the eight auspicious objects/omens and the prasna
  chart are read together. Use only a source that supplies the sequence and the
  omen meanings; do not invent them.
- **Lost object:** start from the 2nd, 4th, and 11th houses, the Moon, and the
  Lagna lord. Direction and distance rules vary by source.
- **KP horary (1–249):** not supported. KP uses cuspal/Placidus houses and
  sub-lords, which conflict with this skill's whole-sign contract.

If the source does not supply a system, say the reading is Tajaka-based and
limited.

### 6.3 Limits

- Do not ask the same question repeatedly and pick the answer you prefer.
- Do not use prasna for medical diagnosis, legal verdicts, or death timing.
- Do not cast a prasna chart from the current moment on your own; that is a
  calculated act.
- If the question is unethical or invasive, decline and redirect.

---

## 7. Common Errors

- Treating an annual chart as a second natal chart.
- Using Tajaka aspects in a Parashari reading.
- Mixing Tajaka and Tithi Pravesha year lords.
- Computing Muntha, Varshesha, sahams, or Panchavargiya Bala by hand.
- Selecting a muhurta from a generic checklist without the natal chart.
- Ignoring the hora lord and tara bala.
- Treating an empty 8th house as a guarantee of success.
- Casting a national chart as if it were a person's chart.
- Predicting war or disaster from a mundane chart.
- Casting a prasna chart instead of asking for one.
- Forgetting that a prasna answer is probabilistic and time-bound.

---

## 8. Source Notes

- Tajaka chart basics and Muntha: textbook ch. 27, printed pp. 367–373; ch. 28,
  pp. 374–385.
- Tajaka aspects, Harsha Bala, Panchavargiya Bala, Varshesha, and Sahams:
  textbook ch. 28, pp. 374–385.
- Sixteen Tajaka yogas: textbook ch. 29, pp. 386–395.
- Annual dashas: textbook ch. 30, pp. 396–407.
- Sudarsana Chakra Dasa: textbook ch. 31, pp. 408–416.
- Muhurta: textbook ch. 36, pp. 471–481.
- Muhurta task table: textbook Table 79, printed pp. 473–474; cells checked
  against the PDF table.
- Mundane astrology: textbook ch. 35, pp. 460–470.
- Tithi Pravesha: traditional annual soli-lunar return; modern definitions vary.
  Use only the convention supplied by the calculation source.
- Prasna: classical horary principles; Tajaka yogas are explicitly applicable to
  prasna charts per textbook ch. 29. The skill interprets, but never casts, a
  prasna chart.
