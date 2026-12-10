# Dashas and Timing

A natal chart shows **what is promised**. A dasha shows **when the promise is
allowed to ripen**. A transit shows **when the ripening becomes visible**.

**Calculation boundary:** every dasha balance, start date, end date, antardasha
boundary, and pratyantardasha boundary must come from the MCP/API or from
user-supplied structured data. Never compute a dasha by hand, never estimate a
date from memory, and never “correct” a supplied dasha table.

**Tradition lock:** use only Vedic dasha systems. Do not import Western
progressions, solar arc directions, transits of outer planets, or any non-Vedic
time-lord technique.

Primary source: *Vedic Astrology: An Integrated Approach*, Part 2, chs. 16–24
(printed pp. 209–312).

---

## 1. The Three Layers of Timing

| Layer | Question | Main tools |
| :--- | :--- | :--- |
| **Promise** | Is this event supported by the chart at all? | D-1, domain varga, yogas, arudhas, strength |
| **Activation** | Is the promise currently switched on? | Mahadasha, antardasha, pratyantardasha |
| **Trigger** | What makes it visible now? | Gochara, vedha, ashtakavarga, annual chart |

Never announce an event from a dasha alone. A dasha can only deliver what the
chart promises. If the promise is absent, the dasha brings the **theme** of the
planet, not the event.

### The convergence rule

State an event window only when:

1. the natal promise is clear in D-1 and the domain varga;
2. the mahadasha lord and antardasha lord both support the matter;
3. a transit or annual-chart trigger confirms the timing;
4. the birth time is accurate enough for the dasha level being used.

If any layer is missing, give a **theme window**, not an event date.

---

## 2. Vimsottari Dasha

Vimsottari is the default nakshatra dasha of Kali yuga. Its full cycle is 120
years, which matches the classical paramayush of human life in this age.

### 2.1 Dasha lengths and order

| Planet | Years |
| :--- | ---: |
| Sun | 6 |
| Moon | 10 |
| Mars | 7 |
| Rahu | 18 |
| Jupiter | 16 |
| Saturn | 19 |
| Mercury | 17 |
| Ketu | 7 |
| Venus | 20 |
| **Total** | **120** |

The order always follows this sequence, wrapping from Venus back to Sun. The
first dasha is the lord of the nakshatra occupied by Moon, unless a documented
variation is used.

### 2.2 Sub-periods

- **Mahadasha (MD):** the main planetary period.
- **Antardasha (AD):** the nine sub-periods inside a mahadasha.
- **Pratyantardasha (PD):** the nine sub-periods inside an antardasha.
- **Sookshma (SD), prana (PAD), deha (DAD):** progressively finer divisions.

The first antardasha of a mahadasha belongs to the mahadasha lord. The rest
follow the Vimsottari order. Periods are divided in proportion to the planetary
dasha lengths.

**Birth-time warning:** the textbook gives an approximate error rule. If the
birth time is wrong by *m* minutes and the first dasha is *n* years long, the
dasha dates may be off by about **m × n / 4 days**. A five-minute error in a
Venus mahadasha can shift dates by about 25 days. Do not use sookshma or prana
levels unless the birth time has been rectified and the source states the
rectification basis.

### 2.3 Vimsottari variations

The classical variations start the dasha from:

- the **birth star** (Moon's nakshatra) — the default;
- the **kshema star** (4th from Moon's star);
- the **utpanna star** (5th from Moon's star);
- the **adhana star** (8th from Moon's star);
- the **Lagna** instead of Moon, when Lagna is considerably stronger.

The 4th and 8th stars are used mainly in longevity analysis. The 5th star may be
preferred for general results when its sign is stronger than Moon's sign.

**Do not select a variation by hand.** The payload must state which star or
reference was used. If it does not, ask. Comparing the results of two
Vimsottari variations is a legitimate interpretive exercise only when both
tables are supplied.

### 2.4 How to read a Vimsottari period

Read the dasha lord on five levels:

1. **Natural and functional nature.** What does the planet signify? Which houses
   does it own from Lagna, Moon, and the relevant reference?
2. **Placement.** House, sign, dignity, nakshatra, retrogradation, combustion,
   and avastha.
3. **Associations.** Conjunctions, graha drishti, rasi drishti, argala, and the
   yogas it participates in.
4. **Varga results.** A planet gives the results promised by its positions in
   the divisional charts. The 5th lord in D-7 can give a child; the 7th lord in
   D-9 can give marriage; an exalted planet in D-10 can give career power.
5. **Sub-period relationship.** Treat the mahadasha lord as a temporary Lagna.
   Read the antardasha lord's house from it. A supportive house (kendra, trine,
   11th) flows; a challenging house (6th, 8th, 12th) creates friction or hidden
   effort.

### 2.5 The tripod of life

Sun, Moon, and Lagna are the tripod:

- **Sun** is the reference for the **mahadasha** and for soul-level, slow-moving
  results.
- **Moon** is the reference for the **antardasha** and for mind-level results.
- **Lagna** is the reference for the **pratyantardasha** and for body-level,
  fast-changing results.

The textbook adds a useful rule:

- a planet in a **Ravi yoga** gives that yoga's result mainly in its
  **mahadasha**;
- a planet in a **Chandra yoga** gives that yoga's result mainly in its
  **antardasha**;
- a planet in other yogas, such as a Raja Yoga, gives the result mainly in its
  **pratyantardasha**.

Use this to decide which layer should carry which claim.

### 2.6 Dasha lord as a temporary Lagna

For any period, the dasha lord can be treated as a temporary Lagna. Read:

- the houses and planets from the dasha lord;
- yogas formed with respect to the dasha lord;
- the dasha lord's dispositor and its condition;
- the antardasha lord's house from the dasha lord;
- the arudhas and special lagnas that the period activates.

This is a symbolic re-centering, not a new chart. No new longitudes are created.

### 2.7 Sub-period checklist

For each antardasha and pratyantardasha, check:

1. The sub-lord's house from the parent lord, treated as a temporary Lagna.
2. The sub-lord's dignity, nakshatra, retrogradation, combustion, and avastha.
3. The sub-lord's functional nature for the Lagna and the domain varga.
4. The yogas the sub-lord participates in.
5. The sub-lord's dispositor and its condition.
6. Whether the sub-lord is in the 6th, 8th, or 12th from the parent lord:
   friction, hidden effort, health, expense, or release.
7. Whether the sub-lord is a maraka (2nd or 7th lord). Do not predict death;
   discuss transition and health caution only.
8. The domain varga: a planet may promise in D-1 but deliver in D-10, D-9, D-7,
   or D-24.
9. The transit trigger.

Read the mahadasha as the climate, the antardasha as the season, and the
pratyantardasha as the weather. Do not read a sub-period in isolation.

### 2.8 Dasha junctions

- **Dasha sandhi:** the junction between two periods. The end of one and the start
  of the next may mix themes; a change of context is normal.
- **Dasha chidra:** an apparent gap or discontinuity in the sequence. Treat it as
  a transition, not a disaster. Use the supplied dates; do not calculate a gap.

These two terms are later-tradition technical vocabulary; the primary textbook
does not define them. Use them as descriptive labels, not calculated events.

At a junction, check:

- the incoming lord's house from the outgoing lord;
- whether the incoming lord is stronger or weaker;
- whether the same house or karaka is activated by both;
- whether a transit or annual chart confirms the change.

Do not assign exact event dates from a junction alone.

### 2.9 Condition of the dasha lord

Use supplied dignity and avastha:

- **Exalted, own, or moolatrikona:** delivers more fully in its own domain.
- **Debilitated:** constrained; results may be delayed or require effort. Check
  Neecha Bhanga.
- **Combust:** significations are dimmed or internalized; check the orb and the
  planet's role.
- **Retrograde:** results may repeat, return, or mature late; not automatically
  weak.
- **Afflicted by functional malefics:** friction; check cancellation.
- **Strong in a domain varga:** can deliver in that domain even if D-1 is mixed.

Do not reduce a dasha to “good” or “bad.” State which domain and which house are
activated.

**Dasha deities:** some Phaladeepika-style readings use the adhidevata and
pratyadhidevata of the dasha lord. Use them only if the source supplies the
mapping; they are a contemplative layer, not a separate prediction.

---

## 3. Ashtottari Dasha

Ashtottari is the second most common nakshatra dasha. Its cycle is **108 years**,
divided among eight arcs ruled by the seven planets and Rahu. Ketu has no dasha
in this system.

| Planet | Years |
| :--- | ---: |
| Sun | 6 |
| Moon | 15 |
| Mars | 8 |
| Mercury | 17 |
| Saturn | 10 |
| Jupiter | 19 |
| Rahu | 12 |
| Venus | 21 |
| **Total** | **108** |

**Distinctive rule:** the first antardasha belongs to the planet that comes
**after** the dasha lord in the Ashtottari order, and the last antardasha
belongs to the dasha lord itself. Do not apply the Vimsottari antardasha rule to
Ashtottari.

### Applicability

Classical and modern authorities disagree. The textbook records three views:

1. Ashtottari applies to all charts.
2. It applies when Rahu, not in Lagna, is in a quadrant or trine from the Lagna
   lord.
3. It applies to daytime births in Krishna paksha and nighttime births in Sukla
   paksha.

Because the conditions are contested, the skill must use the **source's stated
applicability flag**. Do not pick Ashtottari because it gives a more
interesting reading.

### Use

Ashtottari can be read as a phalita dasha or as an ayur dasha. Because its
lords are the chara-karaka planets plus Rahu, it is especially suited to themes
of sustenance, achievement, Raja Yogas, and moksha. Read it alongside Vimsottari
when the payload supplies both; do not silently replace one with the other.

---

## 4. Conditional Nakshatra Dashas

Parashara lists several conditional nakshatra dashas after Vimsottari. Each has
an applicability condition and a controlling planet. Examples include
Shodasottari, Dwadasottari, Ashtottari, Panchottari, Sataabdika, Chaturaseeti
Sama, Dwisaptati Sama, Shashtisama, and Shattrimsa Sama.

The exact conditions (paksha, hora, navamsa, D-12, and so on) are school- and
source-specific. The primary textbook lists the dashas but does not give a
complete condition table. This skill does not select a conditional dasha from
memory. Use the condition and controlling planet supplied by the engine or a
cited classical text. If the condition is absent, interpret with Vimsottari only
and say why.

#### Verified BPHS conditions

| Dasha | Condition | Seed / controller |
| :--- | :--- | :--- |
| **Shodasottari** | Day birth in Krishna Paksha, or night birth in Shukla Paksha; Lagna in Moon hora (Krishna) or Sun hora (Shukla) | Pushya; Jupiter |
| **Dwadasottari** | Lagna in a Venus navamsa (Taurus or Libra navamsa) | Revati; Ketu |
| **Panchottari** | Lagna in Cancer in both rasi and D-12 | Anuradha; Venus |
| **Satabdika** | Lagna vargottama | Revati; Sun |

These are the conditions most consistently translated from BPHS; chapter
numbering varies by edition (roughly ch. 46–48), and translations differ on some
details. For Chaturaseeti Sama, Dwisaptati Sama, Shashtisama, and Shattrimsa Sama,
use a cited BPHS translation; do not infer the condition from the name.

A conditional dasha is not automatically superior to Vimsottari. It becomes
the primary lens only when:

1. its applicability condition is met in the supplied chart;
2. its controlling planet is genuinely strong;
3. the source explicitly recommends it.

If the payload does not include a conditional dasha, do not calculate one. You
may explain the classical condition as education, but not as a reading.

### 4.1 Yogini Dasha (supplied table only)

Yogini dasha is a 36-year nakshatra dasha with eight yoginis:

| Yogini | Years |
| :--- | ---: |
| Mangala | 1 |
| Pingala | 2 |
| Dhanya | 3 |
| Bhramari | 4 |
| Bhadrika | 5 |
| Ulka | 6 |
| Siddha | 7 |
| Sankata | 8 |

The starting yogini depends on Moon's nakshatra. That is a calculation; use the
table supplied by the source and do not derive the start by hand.

Interpret it as a nakshatra dasha: the yogini's nature, the dasha lord's house
from Lagna and Moon, and the sub-period. Cross-check with Vimsottari; do not use
one to cancel the other. The primary textbook does not cover Yogini dasha, so
label it as a BPHS/Phaladeepika tradition rather than textbook-derived.

---

## 5. Rasi Dashas

Rasi dashas time events through **signs** rather than planets. They are
especially effective when calculated for the domain varga: D-7 for children,
D-9 for marriage and dharma, D-10 for career, D-20 for spiritual life, D-24 for
learning.

### 5.1 Narayana Dasha

Narayana dasha is the main phalita rasi dasha in this system. It shows the
**progression of the Lagna** through life.

#### Computation (for explanation only)

The engine calculates the sequence; the agent uses the supplied table. The
classical rules are:

- **Seed:** the stronger of Lagna and the 7th house.
- **Progression:** a movable seed uses the regular 1st, 2nd, 3rd sequence
  (Brahma); a fixed seed uses every 6th (Shiva); a dual seed uses the trines
  (1st, 5th, 9th), then the trines from the 10th, 7th, and 4th (Vishnu).
- **Direction:** if the 9th house from the seed is odd-footed (Ar, Ta, Ge, Li,
  Sc, Sg), count forward; if even-footed (Cn, Le, Vi, Cp, Aq, Pi), count
  backward.
- **Exceptions:** Saturn in the seed makes the progression regular and zodiacal;
  Ketu in the seed reverses the normal direction.
- **Length:** count from the rasi to its lord, forward for an odd-footed rasi and
  backward for an even-footed rasi; the textbook's length is that count minus one
  year. If the lord occupies the same rasi, the length is 12 years. An exalted
  lord adds one year; a debilitated lord subtracts one. For Scorpio and Aquarius,
  use the stronger co-lord. In the second cycle, each length is 12 minus its
  first-cycle length.

Do not calculate the sequence by hand. Use it to audit a supplied table, not to
replace one.

#### Reading the dasha

- The dasa rasi, or the 7th from it when the sequence starts from the 7th house,
  becomes the **dasa lagna**.
- The rasi containing the dasa lagna's lord is the **paaka rasi**. Its strength
  shows how well the period can digest and deliver its results.
- The lord of the dasa lagna is the key planet of the period.

#### Interpretation rules

Read the chart with the dasa lagna as the temporary Lagna:

- malefics occupying the 3rd or 6th from the dasa lagna tend to help ventures
  succeed; benefics in those houses tend to delay or obstruct them;
- natural benefics in trines and the 8th give happiness and success;
- natural malefics there give obstruction and unhappiness;
- any planet in the 11th gives gains;
- Rahu in the 8th or 12th gives constant fear or anxiety;
- the lord of the dasa lagna, or a trine/quadrant lord from it, exalted or in
  own sign gives excellent results; debilitation is difficult;
- a debilitated dusthana lord from dasa lagna can give good results;
- malefics in the 4th from dasa lagna reduce comfort; benefics increase it;
- benefics in the 2nd and 5th from dasa lagna give reputation and favors from
  authorities; malefics there reverse this;
- affliction to the 7th from dasa lagna and paaka rasi can stress marriage;
- Raja Yogas and Dhana Yogas formed with respect to dasa lagna bring success.

#### Three-part division of a Narayana dasha

The textbook reads a long dasha in three phases:

1. the **rasi** dominates the first part;
2. its **lord** dominates the second part;
3. the occupants and aspecting planets dominate the third part.

The phase boundaries are calculated values. If the source supplies them, use
them. If only the whole period is supplied, describe the qualitative shift and do
not assign exact transition dates.

#### Arudha and special-lagna triggers

- Dasha of **A10** can bring career success.
- Dasha of **UL** can bring marriage.
- Dasha of the 2nd or 7th from UL can stress marriage.
- Dasha of **GL** can bring power.
- Antardashas that aspect **UL** can bring marriage; antardashas that aspect
  **GL** can bring promotion.

#### Narayana dasha of vargas

Narayana dasha can be calculated for any varga. Use the varga's own dasha table
to time events in that varga's domain. Do not substitute the D-1 Narayana dasha
for a D-10 career dasha.

### 5.2 Lagna Kendradi Rasi Dasha

This is a rasi dasha based on kendras, panapharas, and apoklimas from Lagna. It
is a legitimate Vedic rasi dasha, but it is less commonly supplied. Use it only
when the payload provides it.

- **Seed:** the stronger of Lagna and the 7th house.
- **Direction:** forward if Lagna is an odd sign, backward if it is even. Saturn
  in the seed makes it forward; Ketu in the seed reverses it.
- **Order:** the four kendras from the seed, then the four panapharas, then the
  four apoklimas.
- **Lengths:** as in Narayana dasha.

Read it with the same dasa-lagna method as Narayana.

**Moola dasha** is a Kendradi Graha dasha. The primary textbook calls it beyond
its scope; use it only if the source supplies the table and do not calculate it.

### 5.3 Sudasa (Sree Lagna Kendradi Rasi Dasha)

Sudasa is the wealth and prosperity rasi dasha. It starts from **Sree Lagna
(SL)** and proceeds through kendras, panapharas, and apoklimas.

- **Direction:** forward if SL is in an odd sign, backward if it is even.
- **Order:** the four kendras from SL, then the four panapharas, then the four
  apoklimas.
- **First dasha:** only the remainder is left at birth; its fraction is
  `(30° − SL's advancement in its sign) / 30°`.
- **Lengths:** as in Narayana dasha.

Interpretation:

- dashas of **HL**, the **7th from HL**, and signs aspecting **HL** bring
  financial prosperity;
- if the lord of the dasha sign occupies or aspects HL, or the lord of HL
  occupies or aspects the dasha sign, the chance of prosperity improves;
- the same logic applies to **GL**, but the result is power and authority
  rather than money;
- dashas of **upachayas from AL** (3rd, 6th, 10th, 11th) grow status; the 11th
  from AL is especially favorable;
- dashas of the **8th and 12th from AL** can set status back.

Sudasa is not a substitute for the D-2 or the 11th house. It is a timing layer
for wealth already promised by the chart.

### 5.4 Drigdasa

Drigdasa is the dasha of **spiritual vision**. It begins from the 9th house and
moves through the 9th, 10th, and 11th houses and the signs aspecting them.

- **First four:** the 9th house and the three signs aspecting it; count forward
  if the 9th is odd-footed, backward if even-footed.
- **Next four:** the 10th house and its three aspecting signs; direction by the
  10th's odd/even-footed nature.
- **Last four:** the 11th house and its three aspecting signs; direction by the
  11th's odd/even-footed nature.
- **Lengths:** as in Narayana dasha.

Interpretation:

- dasha of **AL** can bring renunciation when Parivraja Yogas are present;
- dashas of signs aspecting **AL** can bring external spiritual activity;
- dasha of **Lagna** and the **7th** can bring inner awakening and
  self-realization;
- dasha of Lagna can also bring fame and power in spreading spiritual
  knowledge;
- dashas of signs containing or aspecting **A5 (Mantrapada)** can bring mantra
  initiation or sadhana;
- dasha of the sign containing **A8 (Mrityupada)** can activate yogic sadhana
  and Kundalini themes;
- dasha of the sign containing **Ketu** can turn the native toward moksha;
- dasha of the sign containing **Rahu** can bring progress after inner turmoil,
  or materialism when Rahu is unfavorable.

Drigdasa is descriptive of spiritual development. It is not a prediction of
enlightenment, and it must never be used to pressure a person into a spiritual
role.

### 5.5 Shoola and Niryaana Shoola Dashas

These are ayur dashas, traditionally used to time death. They are documented
here for completeness and for understanding the classical system, **not** for
prediction.

- **Niryaana Shoola Dasha** starts from the stronger of the 2nd and 8th houses
  and moves through the 12 rasis. It is described as the motion of *prana*.
- **Shoola Dasha** starts from the stronger of Lagna and the 7th and moves
  zodiacally. It is described as the motion of Shiva's force.

**Ethical rule:** this skill does not predict death, does not estimate
longevity, and does not tell a user that a dasha is “fatal.” If a user asks for
longevity, explain that classical ayur dashas exist, state that a responsible
reading cannot give a death date, and direct the user to qualified medical and
practical care. You may discuss vitality themes and the importance of health
screening, never a terminal verdict.

### 5.6 Kalachakra Dasha

Kalachakra is a nakshatra-based rasi dasha with a distinctive sequence of
savya (zodiacal) and apasavya (anti-zodiacal) nakshatras. It is sensitive to
the exact nakshatra pada and to the elapsed portion of the pada.

Interpretation layers:

- **SAV support:** a dasha rasi with 30 or more SAV bindus in the relevant varga
  is supported; a low count shows strain. The textbook specifically recommends
  checking D-10 SAV for career and D-24 SAV for learning.
- **Deha rasi:** the body sign. Malefic transits over Deha can indicate
  accidents or physical strain. Do not turn this into a death prediction.
- **Jeeva rasi:** the spirit sign. Benefic transits over Jeeva support cheer and
  resilience; malefic transits can dampen enthusiasm.
- **Gatis (leaps):** Simhavalokana (lion's leap), Markati (monkey's reversal),
  and Mandooki (frog's skip) mark abrupt changes. The classical results are
  harsh. Interpret them as **periods requiring caution and adjustment**, not as
  fixed disasters.

Kalachakra is complex and easy to miscalculate. Use it only when the payload
supplies the full table, including Deha, Jeeva, and gati labels.

---

## 6. Dasha Activation and Transit Convergence

A dasha is a permission slip, not an event. Confirm it with a trigger.

### 6.1 The activation chain

1. **Natal promise:** the matter is supported in D-1 and the domain varga.
2. **Mahadasha:** the MD lord owns, occupies, aspects, or signifies the matter.
3. **Antardasha:** the AD lord reinforces, transfers, or obstructs the MD theme.
4. **Pratyantardasha:** the PD lord narrows the timing.
5. **Transit:** a slow planet activates the relevant natal point; a fast planet
   marks the day.
6. **Annual chart:** the year chart confirms that this year is relevant.

### 6.2 Dasha–transit agreement

Favor a time window when:

- the dasha lords are strong in the relevant varga;
- the dasha lord is transited by Jupiter, Saturn, Rahu, or Ketu over a key
  natal point;
- the transit does not suffer vedha;
- the ashtakavarga bindus of the transit rasi are supportive;
- the annual chart's year lord or Muntha supports the matter.

If the dasha is strong but the transit is hostile, the period may bring the
theme with friction. If the transit is strong but the dasha is unrelated, the
event is likely minor or external.

### 6.3 Double transit

The double transit (a **modern** technique) is the conjunction of Jupiter and Saturn influence
on the same house or planet, from the Moon or Lagna. It is a slow, structural
trigger. Use it for major life changes, not for daily timing.

### 6.4 Dasha synchronization between two charts

For relationship questions, compare the two Vimsottari tables:

- periods of the 7th lord, UL lord, or DK in both charts;
- periods of planets aspecting or conjoining the other chart's 7th house;
- overlapping periods that activate marriage or relationship themes in both
  charts;
- periods that activate conflict themes in one chart while the other is
  peaceful.

Agreement across both charts raises confidence. A one-chart trigger is only a
personal theme.

---

## 7. Birth-Time Sensitivity

Dasha dates inherit the birth-time error. The finer the level, the larger the
relative error.

| Level | Typical sensitivity | Safe use |
| :--- | :--- | :--- |
| Mahadasha | Low to moderate | Broad life chapters |
| Antardasha | Moderate | Year-level themes |
| Pratyantardasha | High | Month-level themes, only with good birth time |
| Sookshma and below | Very high | Only after rectification |

Also check:

- nakshatra boundary (pada and gandanta);
- dasha start date near a sign or nakshatra junction;
- vargottama or varga boundary;
- special lagna movement;
- whether the source used solar, savana, or another dasha year.

If the birth time is uncertain by more than a few minutes, present dasha
findings as **windows**, not dates.

---

## 8. Timing Output Template

Use this structure for a timing answer:

1. **Question and scope:** what event, whose chart, what window.
2. **Promise:** the D-1 and varga evidence, with confidence.
3. **Active period:** MD, AD, PD, and the source's dates.
4. **Dasha logic:** why these lords activate the matter.
5. **Trigger:** transit, annual chart, ashtakavarga, vedha.
6. **Window:** the most likely sub-window and its confidence.
7. **Counter-indicators:** what could delay or divert the event.
8. **What would change the reading:** missing data, birth-time error, school
   difference.
9. **Guidance:** practical preparation, not fatalistic expectation.

---

## 9. Common Errors

- Treating a dasha as a guarantee regardless of the natal promise.
- Reading only the mahadasha and ignoring the antardasha.
- Using the Vimsottari antardasha rule for Ashtottari.
- Selecting a conditional dasha because it is exotic or convenient.
- Mixing dasha year conventions without declaring it.
- Computing dasha dates by hand or “adjusting” a supplied table.
- Using sookshma dashas with an unrectified birth time.
- Predicting death from Shoola or Niryaana Shoola.
- Treating Kalachakra gati results as fixed disasters.
- Calling a transit event when the dasha does not support it.
- Ignoring the domain varga when timing a domain event.

---

## 10. Source Notes

- Vimsottari: textbook ch. 16, printed pp. 209–225.
- Vimsottari variations and birth-time error: textbook pp. 213–215 and 225.
- Ashtottari: textbook ch. 17, pp. 226–230.
- Narayana: textbook ch. 18, pp. 231–258.
- Lagna Kendradi Rasi Dasha: textbook ch. 19, pp. 259–262.
- Sudasa: textbook ch. 20, pp. 263–266.
- Drigdasa: textbook ch. 21, pp. 267–272.
- Niryaana Shoola: textbook ch. 22, pp. 273–280.
- Shoola: textbook ch. 23, pp. 281–288.
- Kalachakra: textbook ch. 24, pp. 289–312.
- Conditional nakshatra dashas: classical list and conditions summarized from
  the textbook and the tradition; exact applicability flags must come from the
  calculation source.
- Dasha–transit convergence: textbook ch. 16 and Part 3; see
  [`transits-and-gochara.md`](./transits-and-gochara.md).
