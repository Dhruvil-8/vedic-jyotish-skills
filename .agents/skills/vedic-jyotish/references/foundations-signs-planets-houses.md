# Foundations: Signs, Planets, and Houses

This reference supplies the grammar of a Jyotish reading. It does **not** authorise
you to cast a chart. Every longitude, house cusp, nakshatra, pada, dignity, and
aspect must arrive from the user, a Jyotish MCP server, or an astrology API. Use
this file only to interpret values that are already supplied.

Primary source: *Vedic Astrology: An Integrated Approach*, Part 1, chapters 2–7
(printed pp. 21–78). Where a rule is convention-dependent, the dependency is
stated explicitly.

---

## 1. The Four Pillars and the Three Anchors

Jyotish rests on four pillars: **grahas** (planets), **rasis** (signs), **bhavas**
(houses), and **varga chakras** (divisional charts). A reading becomes reliable
when these layers agree.

Before judging any house, establish the reference point. The same sign can be the
2nd house from Lagna, the 6th from Moon, and the 10th from Arudha Lagna.

| Anchor | What it shows | Best used for |
| :--- | :--- | :--- |
| **Lagna** | The true self, body, intentions, overall path | Character, vitality, agency, inner experience |
| **Chandra Lagna** (Moon) | The mind, emotional reception, public/social experience | Happiness, ambition, mental state, transits |
| **Surya Lagna** (Sun) | The soul, vitality, authority, inner will | Purpose, father, rank, vitality |
| **Arudha Lagna** (AL) | How the world perceives the native; status | Reputation, worldly outcomes, public standing |
| **Paaka Lagna** | The physical self (Lagna lord's rasi) | Health, stamina, physical manifestation |
| **Hora Lagna / Ghatika Lagna** | Wealth-self / power-self | Financial flow, authority, promotion |
| **Karakamsa** | The soul's inner chart (AK's D-9 sign) | Spiritual orientation, moksha |

A conclusion confirmed from two or three independent anchors is stronger than a
conclusion based on one. Do not blend anchors mechanically; say which anchor
supports which claim.

### House system provenance

Classical Parashari work uses **whole-sign bhavas**: the rasi containing the
reference point is the 1st bhava, and each following rasi is the next bhava.
Some Vedic schools also use **bhava chalit**, which shifts planetary effects to
bhava madhya and sandhi. This skill interprets **whole-sign bhavas only**. If the
payload uses bhava chalit or another scheme, do not convert it: request a
whole-sign payload or state plainly that the reading is outside the supported
convention. Do not import non-Vedic house systems.

### Ayanamsa choice

The skill does not choose an ayanamsa. Use the one named by the source and do not
convert between them.

| Ayanamsa | Common use | Note |
| :--- | :--- | :--- |
| **Lahiri / Chitrapaksha** | Widely used in India | Common software default |
| **True Chitra** | Some schools | Close to Lahiri, slightly different |
| **Raman** | Older Indian convention | Differs from Lahiri |
| **KP** | Krishnamachari convention | A calculation choice only; not KP system support |
| **Yukteshwar** | Alternative convention | Used by some schools |
| **Pushya-paksha** | Rao's research | Divisional-chart research; not universal |

If you compare two readings, use the same ayanamsa for both or state the
difference. Do not silently “correct” one to match the other.

---

## 2. The Twelve Rasis

Each rasi is 30°. The tables below give interpretive correspondences, not
calculation instructions.

| Rasi | Element | Modality | Ruler | Nature | Body | Core themes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Aries (Ar)** | Fire | Movable | Mars | Rajas, male, cruel | Head | Initiative, courage, impulse, leadership, conflict |
| **Taurus (Ta)** | Earth | Fixed | Venus | Rajas, female, benign | Face | Stability, resources, beauty, loyalty, possessiveness |
| **Gemini (Ge)** | Air | Dual | Mercury | Tamas, male, benign | Arms, chest | Communication, curiosity, duality, commerce, restlessness |
| **Cancer (Cn)** | Water | Movable | Moon | Sattva, female, benign | Heart, breast | Nurture, memory, home, emotion, protection |
| **Leo (Le)** | Fire | Fixed | Sun | Sattva, male, cruel | Stomach | Authority, dignity, self-expression, pride |
| **Virgo (Vi)** | Earth | Dual | Mercury | Tamas, female, benign | Hip, abdomen | Analysis, service, craft, discrimination, anxiety |
| **Libra (Li)** | Air | Movable | Venus | Rajas, male, cruel | Lower abdomen | Balance, relationship, exchange, aesthetics |
| **Scorpio (Sc)** | Water | Fixed | Mars | Rajas, female, cruel | Genitals | Depth, secrecy, transformation, research, intensity |
| **Sagittarius (Sg)** | Fire | Dual | Jupiter | Sattva, male, benign | Thighs | Dharma, truth, teaching, travel, optimism |
| **Capricorn (Cp)** | Earth | Movable | Saturn | Tamas, female, cruel | Knees | Structure, ambition, endurance, duty, pragmatism |
| **Aquarius (Aq)** | Air | Fixed | Saturn | Tamas, male, cruel | Ankles | Networks, ideals, innovation, detachment, service |
| **Pisces (Pi)** | Water | Dual | Jupiter | Sattva, female, benign | Feet | Compassion, imagination, release, mysticism |

### Reading the columns

- **Element:** Fire signals transformation and drive; earth, stability and
  memory; air, movement and exchange; water, feeling and imagination.
- **Modality:** Movable signs initiate; fixed signs sustain; dual signs adapt and
  oscillate.
- **Nature:** The classical benign/cruel labels are temperamental, not moral.
  A "cruel" sign can produce decisive courage.
- **Body:** Useful for health themes only when confirmed by the 6th/8th houses,
  the relevant planet, and medical advice. Never diagnose from a sign alone.
- **Odd/even:** Odd signs (Ar, Ge, Le, Li, Sg, Aq) are male; even signs (Ta, Cn,
  Vi, Sc, Cp, Pi) are female. Used in some dasha and progeny rules.
- **Day/night:** Ar, Ta, Ge, Cn, Sg, Cp are night-strong; Le, Vi, Li, Sc, Aq, Pi
  are day-strong.

### Rising classification and dasha delivery

The classical rising classification is a timing clue:

- **Seershodaya** (head-rising): Ge, Le, Vi, Li, Sc, Aq. Planets here tend to
  deliver results in the first half of their dasha.
- **Prishthodaya** (feet/back-rising): Ar, Ta, Cn, Sg, Cp. Planets here tend to
  deliver results in the second half.
- **Ubhayodaya** (both): Pi. Results can come in either half.

This is a tendency, not a rule. Use it only to refine timing that the dasha and
transit already support.

### Sign-based dignity

A planet in a sign it owns, exalts in, or has moolatrikona in is strong. The
reverse is true for debilitation. Do not reduce dignity to a single label: a
debilitated planet can be cancelled or strengthened by retrogradation, Neecha
Bhanga, vargottama status, or a strong dispositor.

---

## 3. The Nine Grahas

Rahu and Ketu are **chaaya grahas** (shadow points), not physical planets. Their
node type (true or mean) must come from the payload.

| Graha | Natural nature | Primary karaka (significator) | Owns | Exalts | Debilitates | Moolatrikona |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Sun** | Malefic | Soul, father, authority, vitality | Leo | Aries 10° | Libra 10° | Leo 0°–20° |
| **Moon** | Benefic when waxing; malefic when waning | Mind, mother, emotion, nourishment | Cancer | Taurus 3° | Scorpio 3° | Taurus 3°–30° |
| **Mars** | Malefic | Courage, siblings, land, energy | Aries, Scorpio | Capricorn 28° | Cancer 28° | Aries 0°–12° |
| **Mercury** | Benefic with benefics; malefic with malefics | Speech, intellect, commerce, skill | Gemini, Virgo | Virgo 15° | Pisces 15° | Virgo 15°–20° |
| **Jupiter** | Benefic | Wisdom, dharma, children, wealth | Sagittarius, Pisces | Cancer 5° | Capricorn 5° | Sagittarius 0°–10° |
| **Venus** | Benefic | Relationships, beauty, comfort, art | Taurus, Libra | Pisces 27° | Virgo 27° | Libra 0°–15° |
| **Saturn** | Malefic | Discipline, longevity, service, grief | Capricorn, Aquarius | Libra 20° | Aries 20° | Aquarius 0°–20° |
| **Rahu** | Malefic | Ambition, foreignness, obsession, illusion | Aquarius | Gemini | Sagittarius | Virgo |
| **Ketu** | Malefic | Moksha, detachment, research, loss | Scorpio | Sagittarius | Gemini | Pisces |

**Convention warning:** Rahu/Ketu exaltation, ownership, and moolatrikona vary by
school. The table follows the primary textbook (ch. 3, Table 6). If the payload
uses another convention, interpret its values as given and do not "correct" them.
Some traditions give Rahu exaltation in Taurus and Ketu in Scorpio. State the
school when it matters.

### Natural benefics and malefics

- **Natural benefics:** Jupiter, Venus, waxing Moon, Mercury when alone or with
  more benefics.
- **Natural malefics:** Sun, Mars, Saturn, Rahu, Ketu, waning Moon, Mercury when
  with more malefics.
- **Neutral:** Mercury is context-dependent; do not force it into a fixed camp.

Natural nature describes temperament. **Functional nature** describes what the
planet does for a particular Lagna. Never confuse the two.

### Planetary significations

| Graha | Significations (interpretive, not exhaustive) |
| :--- | :--- |
| **Sun** | Soul, father, king, government, authority, bones, vitality, honor, ego |
| **Moon** | Mind, mother, queen, public, blood, fluids, memory, comfort, mood |
| **Mars** | Strength, brothers, soldiers, land, surgery, accidents, courage, anger |
| **Mercury** | Speech, intellect, writing, trade, students, skin, communication |
| **Jupiter** | Wisdom, teachers, children, wealth, dharma, fat, growth, blessing |
| **Venus** | Love, marriage, art, luxury, vehicles, semen, beauty, pleasure |
| **Saturn** | Time, labor, servants, grief, delay, muscles, discipline, old age |
| **Rahu** | Ambition, foreigners, technology, taboo, smoke, obsession, innovation |
| **Ketu** | Renunciation, moksha, occult, research, loss, past karma, liberation |

### Dignity hierarchy

Use this order when weighing a planet, but keep it flexible:

1. **Exaltation / moolatrikona / own sign** — strong expression.
2. **Friend's sign** — supported expression.
3. **Neutral sign** — mixed expression.
4. **Enemy's sign** — friction, but not failure.
5. **Debilitation** — constrained expression; check Neecha Bhanga.

Add retrogradation, combustion, planetary war, direction strength (digbala),
time strength, and varga confirmation before assigning a confidence level.
Dignity alone is not a verdict.

### Natural relationships

The classical natural friendship scheme is calculated from each planet's
moolatrikona. Because the agent must not calculate it, use the relationships
supplied by the API. If they are absent, you may describe the broad temperamental
affinities (for example, Sun and Mars are temperamentally allied), but label the
statement as general and do not present it as a chart-specific fact.

### Temporary relationships

Temporary friendship is based on the houses planets occupy from each other:
planets in the 2nd, 3rd, 4th, 10th, 11th, and 12th from a planet are temporary
friends; those in the 1st, 5th, 6th, 7th, 8th, and 9th are temporary enemies.
Compound relationship combines natural and temporary status. Use only supplied
values for compound relationships.

### Combustion, retrogradation, and special states

- **Combustion (astangata):** a planet too close to the Sun loses brightness.
  Orbs differ by planet and school; use the payload's flag, never a memorised orb.
- **Retrograde:** the planet's expression turns inward, repeats, or delays. A
  retrograde planet is not automatically weak. Check its dignity and dispositor.
- **Planetary war:** two planets within one degree in the same sign; the loser
  loses strength. Use supplied values; do not compute the winner from memory.
- **Sandhi:** a planet at the junction of signs or houses is unstable. The exact
  orb is convention-dependent.
- **Gandanta:** a junction between water and fire signs, traditionally associated
  with karmic transition. It must be supplied; do not derive it.
- **Vargottama:** the same sign in D-1 and D-9. It strengthens a planet. Use the
  supplied flag.

---

## 4. The Twelve Bhavas

Whole-sign houses are counted from the reference point. The meanings below are
the classical core; the divisional chart and the reference point colour them.

| Bhava | Core significations | Class |
| :--- | :--- | :--- |
| **1st** | Body, appearance, self, vitality, head, birth, fame | Kendra, trikona |
| **2nd** | Wealth, family, speech, food, eyes, values, assets | Artha, maraka |
| **3rd** | Siblings, courage, communication, effort, short travel, hands | Upachaya, dusthana from some references |
| **4th** | Mother, home, property, vehicles, education, inner peace | Kendra, chaturasra |
| **5th** | Children, intelligence, creativity, mantra, past merit, romance | Trikona |
| **6th** | Service, enemies, disease, debt, competition, discipline | Dusthana, upachaya |
| **7th** | Marriage, partners, business, public dealings, passion | Kendra, maraka |
| **8th** | Longevity, transformation, occult, inheritance, sudden events | Dusthana, chaturasra |
| **9th** | Dharma, father, teacher, fortune, higher learning, pilgrimage | Trikona |
| **10th** | Career, status, action, authority, public conduct | Kendra, upachaya |
| **11th** | Gains, friends, elder siblings, aspirations, networks | Upachaya |
| **12th** | Loss, expenditure, liberation, sleep, foreign lands, solitude | Dusthana |

### House classifications

- **Kendras (1, 4, 7, 10):** pillars; planets here shape visible life.
- **Trikonas (1, 5, 9):** dharma and prosperity; the most benevolent houses.
- **Upachayas (3, 6, 10, 11):** growth through effort; malefics often do well.
- **Dusthanas (6, 8, 12):** friction, transformation, loss; not simply "bad."
- **Marakas (2, 7):** termination and transition; relevant to longevity analysis,
  never to a death prediction.
- **Artha trikonas (2, 6, 10):** wealth, service, career.
- **Kama trikonas (3, 7, 11):** desire, partnership, gains.
- **Moksha trikonas (4, 8, 12):** inner life, transformation, liberation.

### Relative house judgment

Any house, planet, or arudha can be treated as a mini-Lagna:

- Kendras from it sustain it.
- Trikonas from it prosper it.
- Upachayas from it help it grow.
- Dusthanas from it create friction, expenditure, or sudden change.

This is how a reader derives "the wealth of the spouse" (2nd from the 7th),
"the health of the mother" (6th from the 4th), or "the reputation of the
career" (10th from the 10th). Show the chain explicitly so the user can audit it.

### Functional nature by Lagna

Functional benefics are lords of trines (1, 5, 9). Functional malefics are lords
of 3, 6, and 11. A quadrant lord is a functional malefic if it is a natural
benefic, and functionally neutral if it is a natural malefic — unless it also owns
a trine, in which case it is a yogakaraka. Lords of 2, 8, and 12 are functionally
neutral, with the 8th the most difficult of the three. A planet that owns both a
kendra and a trikona is a **Yogakaraka** and is usually the most beneficial planet
for that Lagna.

When a planet owns two signs, combine both indications. A trine + quadrant owner
is a yogakaraka; a trine + Lagna owner is strong but also carries the other
house's themes. Do not reduce a dual owner to a single label. A trine + 8th or
12th owner is mixed: the trine benefits, the dusthana burdens. Judge it by
placement, strength, and dasha rather than calling it a pure benefic or malefic.
The same applies to a trine + 6th/11th owner.

| Lagna | Yogakaraka | House ownership |
| :--- | :--- | :--- |
| Aries | None in the strict sense | Lagna lord Mars is auspicious but also owns the 8th. |
| Taurus | Saturn | 9th (trikona) + 10th (kendra) |
| Gemini | None in the strict sense | Venus owns the 5th but also the 12th; no kendra-trikona overlap. |
| Cancer | Mars | 5th (trikona) + 10th (kendra) |
| Leo | Mars | 4th (kendra) + 9th (trikona) |
| Virgo | None in the strict sense | Venus owns the 9th but also the 2nd. |
| Libra | Saturn | 4th (kendra) + 5th (trikona) |
| Scorpio | None in the strict sense | No planet owns both a kendra and a trikona other than the Lagna lord. |
| Sagittarius | None in the strict sense | Jupiter owns the 1st and 4th; the 1st is already both. |
| Capricorn | Venus | 5th (trikona) + 10th (kendra) |
| Aquarius | Venus | 4th (kendra) + 9th (trikona) |
| Pisces | None in the strict sense | Mars owns the 9th but also the 2nd. |

**Do not use the table above as a substitute for the payload.** House ownership
depends on the Lagna and the house system. The safest procedure is:

1. Read the Lagna from the payload.
2. List the houses each planet owns.
3. Mark trine lords, kendra lords, and dual kendra-trikona lords.
4. Apply functional nature in that specific chart.

The table is a memory aid, not a calculation engine.

### Badhaka

The Badhaka Sthana is an obstruction house:

- Movable Lagna: 11th house.
- Fixed Lagna: 9th house.
- Dual Lagna: 7th house.

The Badhaka lord and occupants can introduce delays or blocks. Apply the same
logic to any reference point, not only Lagna. Verify the Lagna's modality from
supplied data.

---

## 5. Strength: What to Weigh

Jyotish has several strength systems. They are not interchangeable. Use what the
payload provides and name it.

| System | What it measures | Interpretation caution |
| :--- | :--- | :--- |
| **Dignity** | Sign-based comfort and power | Necessary but not sufficient |
| **Shadbala** | Six-fold strength in rupas | School-dependent; use supplied scores |
| **Ashtakavarga** | Transit support by sign | Not a natal promise by itself |
| **Vimshopaka / Varga strength** | Consistency across divisional charts | Depends on varga convention |
| **Avastha** | Age, alertness, mood, activity | Do not collapse all avasthas into one label |
| **Panchavargiya Bala** | Tajaka strength | Annual charts only |
| **Ishta/Kashta** | Benefic/malefic potency | Use supplied values |

A practical weighting for interpretation:

1. **Chart promise:** D-1 placement, lordship, dignity, and yogas.
2. **Domain confirmation:** the relevant varga.
3. **Activation:** dasha and transit.
4. **Manifestation:** arudha and status references.

A planet can be strong in dignity but weak in effect because it rules a
dusthana, is combust, or is isolated. Say which layer is speaking.

---

## 6. Reading Procedure

Use this sequence for a foundations-level question:

1. **Confirm the data source and conventions.** Ayanamsa, node type, house
   system, varga convention, birth-time uncertainty.
2. **Identify the reference point.** Lagna for self, Moon for mind, Sun for
   soul, AL for image, or the relevant karaka/arudha.
3. **Describe the sign.** Element, modality, ruler, and dispositor's condition.
4. **Describe the planet.** Natural nature, functional nature, dignity,
   retrogradation, combustion, and house placement.
5. **Describe the house.** Occupants, lord, karaka, aspects, argala, and arudha.
6. **Check confirmation and contradiction.** Does the same theme appear from
   another anchor or varga?
7. **Assign confidence.** Use the scale in `SKILL.md`.
8. **State what is missing.** If a required value is absent, stop and ask.

---

## 7. Common Errors to Avoid

- Treating natural benefics as always good and natural malefics as always bad.
- Ignoring functional lordship for the specific Lagna.
- Judging a house only by its occupants and ignoring its lord.
- Judging a planet only by dignity and ignoring combustion, retrogradation, or
  the dispositor.
- Mixing whole-sign and bhava-chalit houses in one argument.
- Using a varga placement to override a clear D-1 denial without explaining the
  exception.
- Presenting a classical rule as universal when it is school-dependent.
- Forgetting that the Moon's nakshatra, not the Sun sign, is the default seed for
  Vimsottari dasha.
- Predicting death, disease, or guaranteed outcomes from a single placement.

---

## 8. Source Notes and School Differences

- Rasi characteristics: textbook ch. 2 (printed pp. 21–27).
- Planetary nature, significations, and dignities: textbook ch. 3 (pp. 28–40).
- Nakshatras: textbook ch. 1, section 1.3.6 (pp. 10–11).
- Vargas: textbook ch. 6 (pp. 51–66).
- Houses: textbook ch. 7 (pp. 67–78).
- Arudhas: textbook ch. 9 (pp. 85–99).
- Strength and avasthas: textbook ch. 15 (pp. 187–208).

Where the textbook and a modern software package disagree, the package's
convention wins for that reading, but the disagreement must be disclosed. The
agent's job is not to adjudicate astronomical conventions; it is to interpret the
chart it was given without silently changing it.
