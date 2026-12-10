# Houses, Lords, Karakas, Arudhas, and Vedic Influences

This is the structural grammar of a Jyotish reading. Use it to interpret supplied
placements in D-1 and in divisional charts. Do not use it to cast a chart.

**Tradition lock:** use only Vedic Jyotish categories. Do not import Western
aspects, Western house systems, Chinese elements, or any non-Vedic technique.
The only aspects used here are **graha drishti** and **rasi drishti**. The only
elements used here are the **pancha mahabhuta** of Vedic philosophy.

Primary source: *Vedic Astrology: An Integrated Approach*, chs. 7–10 and 13
(printed pp. 67–108 and 166–179).

---

## 1. The Three Karaka Systems

A **karaka** is a significator, “one who causes.” The three systems are distinct
and must not be mixed.

| System | Number | Presided by | What it shows | Main use |
| :--- | :--- | :--- | :--- | :--- |
| **Naisargika** (natural) | 9 | Brahma | Everything in creation, impersonal matters, general significations | General phalita analysis |
| **Chara** (variable) | 8 | Vishnu | People who play a role in sustenance, achievement, and spiritual progress | Raja yogas, life roles, spiritual evolution |
| **Sthira** (fixed) | 7 | Shiva | The physical bodies of relatives and their destruction | Timing of death of relatives; use with extreme ethical care |

The same planet can be a natural significator of one thing, a chara karaka of a
person, and a sthira karaka of a relative. Keep the frames separate.

---

## 2. Chara Karakas

Chara karakas are calculated from the advancement of each planet within its rasi.
Rahu's advancement is measured from the **end** of its rasi. Ketu is excluded.
The eight planets are ranked from highest to lowest advancement.

| Rank | Karaka | Symbol | Person / theme |
| :--- | :--- | :--- | :--- |
| 1 | **Atma Karaka** | AK | The self, the soul's core karmic agenda |
| 2 | **Amatya Karaka** | AmK | Advisors, ministers, career counsel |
| 3 | **Bhratri Karaka** | BK | Siblings, mentors, courage |
| 4 | **Matri Karaka** | MK | Mother, home, nurturing |
| 5 | **Pitri Karaka** | PiK | Father, boss, paternal authority |
| 6 | **Putra Karaka** | PK | Children, followers, creative legacy |
| 7 | **Jnaati Karaka** | GK / JK | Rivals, obstacles, health challenges, relatives |
| 8 | **Dara Karaka** | DK | Spouse, partnership |

**Calculation boundary:** the karaka ranking is a calculated field. Use the
payload's `chara_karakas`. Never rank planets by hand, and never guess a tie. If
two planets share a longitude, the textbook allows them to share a karakatwa; the
next karaka may have no ruler, in which case the corresponding sthira karaka is
used. This is rare and must be handled by the calculation source.

### Interpreting each chara karaka

- **AK:** the soul's lesson. Its sign, house, nakshatra, and D-9 placement
  (Karakamsa) describe the inner self. The 12th from AK in D-9 is the moksha
  direction. An afflicted AK shows karmic tests, not a cursed person.
- **AmK:** the professional self and the people who advise it. AmK with AK or
  the 10th lord can strengthen Raja Yoga.
- **BK:** siblings, mentors, and the courage to act. Affliction can show rivalry
  or distance, not necessarily loss.
- **MK:** mother, emotional foundation, and home. Affliction can show a demanding
  mother or a restless home, not a fixed outcome.
- **PiK:** father, boss, and paternal lineage. Affliction can show authority
  friction.
- **PK:** children, students, followers, and creative output. Affliction can show
  delay or responsibility, not childlessness.
- **GK:** rivals, obstacles, and health vulnerabilities. GK is not “the enemy”;
  it shows where competition and effort concentrate.
- **DK:** the spouse and partnership. DK is the person, not the 7th from DK. Read
  DK with the 7th house, UL, and D-9.

**Karakamsa:** the rasi occupied by AK in D-9. Read the D-9 from Karakamsa for
the soul's inner orientation. The 12th from Karakamsa is the moksha house.

---

## 3. Sthira Karakas

Sthira karakas are fixed significators of relatives. The textbook uses them
mainly for timing the death of relatives. Because this skill never predicts
death, use them only for lineage, relationship quality, and ancestral themes.

| Relative | Sthira karaka |
| :--- | :--- |
| Father | Sun or Venus, whichever is stronger |
| Mother | Moon or Mars, whichever is stronger |
| Younger siblings | Mars |
| Maternal relatives | Mercury |
| Husband, sons, paternal grandparents | Jupiter |
| Wife, parents-in-law, maternal grandparents | Venus |
| Elder siblings | Saturn |

**Variations:** some authorities assign Saturn to children rather than elder
siblings; some use Jupiter for the spouse in male charts. State the convention
if it matters. Do not use sthira karakas as if they were natural significators in
general readings.

---

## 4. Naisargika Karakas

Naisargika karakas are the natural significators. The classical method often
takes the relevant house **from** the karaka, not the karaka itself.

| House | From planet | Matters |
| :--- | :--- | :--- |
| 1st | Sun | Self, body, soul, health |
| 2nd | Jupiter | Family, wealth |
| 3rd | Mars | Younger siblings, courage |
| 4th | Moon | Mother, home, peace |
| 5th | Jupiter | Children, intelligence |
| 6th | Mars | Enemies, disease, service |
| 7th | Venus | Spouse, marriage, relationships |
| 8th | Saturn | Longevity, troubles |
| 9th | Jupiter | Teacher, dharma, fortune |
| 10th | Mercury | Work, achievement, honors |
| 11th | Jupiter | Elder siblings, gains |
| 12th | Saturn | Losses, expenditure |

**Examples of the “house from karaka” method:**

- 4th from Moon: mother.
- 5th from Jupiter: children.
- 7th from Venus: spouse and marital happiness.
- 9th from Sun: father.
- 10th from Mercury: work and honors.
- 12th from Saturn: losses.

Do not replace these with sthira or chara karakas. Each system answers a
different question.

---

## 5. Bhava Analysis: The Four Pillars

For any life area, evaluate four things together:

1. **Bhava** — the house itself: occupants, drishti, argala, and strength.
2. **Bhavesha** — the house lord: dignity, placement, conjunctions, functional
   role.
3. **Karaka** — the natural and chara significators.
4. **Arudha pada** — the worldly perception and manifestation of the house.

A house can be strong internally but weak in manifestation, or vice versa. The
bhava shows the inner experience; the arudha shows how it appears and what
actually happens in the world.

### Functional nature

Functional nature is determined by house ownership from the Lagna, not by the
planet's natural benevolence.

- **Functional benefics:** lords of trines (1, 5, 9).
- **Functional malefics:** lords of 3, 6, 11.
- **Neutral/challenging:** lords of 2, 8, 12.
- **Yogakaraka:** a planet owning both a kendra (4, 7, 10) and a trikona (5, 9).
  The Lagna lord is always auspicious but is not usually called a yogakaraka
  merely for owning the 1st.

Standard yogakarakas:

| Lagna | Yogakaraka | Ownership |
| :--- | :--- | :--- |
| Taurus | Saturn | 9th + 10th |
| Cancer | Mars | 5th + 10th |
| Leo | Mars | 4th + 9th |
| Libra | Saturn | 4th + 5th |
| Capricorn | Venus | 5th + 10th |
| Aquarius | Venus | 4th + 9th |

Other Lagans have no strict yogakaraka. The Lagna lord remains auspicious.

### Badhaka

For any bhava or arudha, the badhaka sthana is:

- 11th from a movable rasi;
- 9th from a fixed rasi;
- 7th from a dual rasi.

The badhaka lord and occupants can create obstruction and delay. The textbook
applies badhaka to every house and arudha, not only to Lagna. For Scorpio and
Aquarius, the co-lord question must be settled by the supplied strength values.

### Maraka

The 2nd and 7th houses are maraka sthanas; their lords can be maraka grahas. The
textbook uses marakas in longevity analysis. This skill does **not** predict
death. Mention maraka only as a theme of transition or termination when the user
asks a longevity question, and always redirect to medical and practical care.

---

## 6. Arudha Padas

### What an arudha is

An arudha pada is the **maya** (perceived image) of a house. It shows how the
world sees that matter, not the true inner state. Lagna shows the true self;
Arudha Lagna shows the public image and status. Both matter.

The 12 arudhas:

| Pada | Name | Shows |
| :--- | :--- | :--- |
| **A1 / AL** | Arudha Lagna | Public image, status, worldly standing |
| **A2** | Dhana pada | Visible wealth and resources |
| **A3** | Bhratri pada | Visible courage, communication, siblings, books |
| **A4** | Matri pada | Visible home, property, vehicles, mother |
| **A5** | Putra / Mantra pada | Visible children, creativity, awards, mantra |
| **A6** | Roga / Shatru pada | Visible disease, enemies, service, debt |
| **A7** | Dara pada | Visible relationships and the kinds of people one deals with |
| **A8** | Mrityu / Kashta pada | Visible crises, inheritance, occult, obstacles |
| **A9** | Bhagya / Pitri pada | Visible fortune, father, guru, dharma |
| **A10** | Karma / Rajya pada | Visible career, workplace, status, power |
| **A11** | Labha pada | Visible gains, friends, networks |
| **A12 / UL** | Upapada Lagna | Marriage, spouse, the marriage institution |

### How arudhas are used

- **AL:** status and image. The 2nd from AL shows visible wealth; the 11th from
  AL shows gains; the 3rd and 6th from AL show how the native is perceived in
  courage and conflict; the 10th from AL shows public status; the 12th from AL
  shows loss of status.
- **UL:** marriage and spouse. Planets in UL show the kind of marriage and
  spouse. The 8th from UL shows the longevity of the marriage; the 2nd and 7th
  from UL show its ending. This is descriptive, not a divorce verdict.
- **A7:** the kind of people one associates with; in D-10, professional
  associates; in D-24, classmates; in D-20, fellow seekers.
- **A10:** the visible workplace and career environment.
- **A4:** the visible school, home, or property environment.
- **A3:** the visible books, writings, weapons, or communication.
- **A5:** the visible children, awards, or mantras.
- **A8:** crises, inheritance, occult visibility.
- **A9:** visible fortune and the guru/father image.
- **A11:** visible gains and networks.
- **A12 / UL:** visible marriage, spouse, and the marriage institution. Do not
  confuse A12 with the 12th bhava; the bhava itself signifies expenditure, loss,
  foreign residence, and moksha.

### Arudha rules (for transparency only)

The classical computation is:

1. Take the rasi of the house.
2. Find its lord's rasi.
3. Count from the house to the lord.
4. Count the same number from the lord.
5. If the result is the 1st or 7th from the original house, take the 10th from
   the result.
6. The final rasi holds the arudha.

For Scorpio and Aquarius, the stronger co-lord (Mars/Ketu or Saturn/Rahu) is
used. **Do not perform this computation.** The payload must supply the arudhas,
and must state which co-lord was used. If arudhas are missing, ask for them or
omit arudha-based claims.

### Graha arudhas

Every planet also has an arudha pada, calculated from its rasi and its own
stronger sign. Graha arudhas show the native's illusions and perceptions about
the people and matters the planet signifies. They are optional; use them only
when supplied.

---

## 7. Special Lagnas

Special lagnas are Vedic reference points, not separate charts.

| Lagna | Meaning | Use |
| :--- | :--- | :--- |
| **Bhava Lagna (BL)** | Sun's position at sunrise, moving one rasi per 2 hours | Rarely used in this system; interpret only if supplied |
| **Hora Lagna (HL)** | Sun's position at sunrise, moving one rasi per hour | Wealth, money, prosperity |
| **Ghatika Lagna (GL)** | Sun's position at sunrise, moving one rasi per 24 minutes | Power, authority, fame |
| **Sree Lagna (SL)** | Lakshmi sthana, derived from Moon's nakshatra fraction and Lagna | Prosperity; seed of Sudasa |

**Yogada:** a planet that conjoins, aspects, or owns both Lagna and HL becomes a
yogada for wealth. A planet that conjoins, aspects, or owns both Lagna and GL
becomes a yogada for power. Such a planet brings good luck regardless of its
functional nature. Use this only when the connections are explicit in the
supplied chart.

**Birth-time sensitivity:** HL, GL, and SL move quickly. A small birth-time error
can shift them, especially GL. Downgrade claims based on them when the birth time
is uncertain.

**Additional lagnas:** Pranapada and Indu lagna are classical reference points.
Varnada is also classical. Bhrigu Bindu is a modern/regional point. Their
formulas are calculation-side; use supplied values only and do not compute them
by hand. Label Bhrigu Bindu as modern.

---

## 8. Graha Drishti and Rasi Drishti

### Graha drishti (planetary aspect)

Every planet aspects the 7th rasi from it. In addition:

- **Mars:** 4th, 7th, 8th.
- **Jupiter:** 5th, 7th, 9th.
- **Saturn:** 3rd, 7th, 10th.
- **Sun, Moon, Mercury, Venus, Rahu, Ketu:** 7th only.

A planet in an aspected rasi is also aspected. The nature of the aspect depends on
the aspecting planet's nature, dignity, and functional role.

**Do not use Western aspect sets** (sextile, square, trine, opposition) or
Western orbs. Jyotish uses whole-rasi graha drishti, with degree-based refinement
only where a classical Vedic source and the payload explicitly provide it.

### Rasi drishti (sign aspect)

- A movable rasi aspects all fixed rasis except the adjacent one.
- A fixed rasi aspects all movable rasis except the adjacent one.
- A dual rasi aspects all other dual rasis.

Rasi drishti is structural and permanent. A planet aspects the rasis aspected by
the rasi it occupies. Rasi drishti shows the environment and the structural
support or friction; graha drishti shows the active influence.

### Combining the two

- **Graha drishti:** active, deliberate influence.
- **Rasi drishti:** environmental, structural influence.
- **Argala:** decisive intervention in the affairs of a house or planet.

When all three agree, the indication is strong. When they conflict, say so.

---

## 9. Argala and Virodhargala

**Argala** means “bolt” or intervention. It shows the factors that decisively
shape a house or planet.

### Primary argala

Planets or houses in the **2nd, 4th, and 11th** from a house or planet cause
primary argala.

- 2nd: the basic ingredient for sustenance.
- 4th: the mood, state, and driving factor.
- 11th: the catalyst for gains.

### Secondary argala

The **5th** from a house or planet causes secondary argala: additional
contributing factors.

### Virodhargala

Virodhargala obstructs argala. It comes from:

- 12th house, obstructing 2nd-house argala;
- 10th house, obstructing 4th-house argala;
- 3rd house, obstructing 11th-house argala;
- 9th house, obstructing 5th-house argala.

If both argala and virodhargala are present, compare the number and strength of
the planets. The stronger side prevails. If equal, compare planetary strength.

**Ketu exception:** if a rasi contains Ketu, count argala and virodhargala
anti-zodiacally from that rasi.

**3rd-house exception:** several malefics in the 3rd from a house can cause
argala instead of virodhargala.

Use argala on the relevant bhava, karaka, or arudha. It is one of the most
decisive Vedic tools for understanding why a matter turns out as it does.

---

## 10. Synthesis Procedure

For a life-area question:

1. **Select the bhava and the varga.** State why.
2. **Read the bhava:** occupants, drishti, argala, and strength.
3. **Read the bhavesha:** dignity, placement, ownership, and functional role.
4. **Read the karaka:** natural, chara, and (only if relevant) sthira.
5. **Read the arudha:** how the matter is perceived and manifested.
6. **Check badhaka and maraka** only where relevant; do not use them as doom
   labels.
7. **Check special lagnas** if the question is wealth, power, or prosperity.
8. **Compare D-1 and the varga.** Is the theme confirmed or contradicted?
9. **Add dasha and transit activation** if timing is asked.
10. **Assign confidence and state the limits.**

---

## 11. Common Errors

- Mixing chara, sthira, and naisargika karakas as if they were one system.
- Treating DK as “the 7th from DK.”
- Forgetting that Rahu's chara-karaka advancement is measured from the end of its
  rasi, and that Ketu is excluded.
- Computing arudhas or chara karakas by hand.
- Treating AL as the true self rather than the public image.
- Treating UL as a marriage guarantee or divorce verdict.
- Using Western aspects or orbs.
- Applying badhaka only to Lagna.
- Predicting death from maraka or D-11.
- Ignoring argala when a house looks good but consistently underdelivers.

---

## 12. Source Notes

- Karaka systems and chara karakas: textbook ch. 8, printed pp. 79–84.
- Arudha padas and graha arudhas: textbook ch. 9, pp. 85–99.
- Graha drishti, rasi drishti, argala, and virodhargala: textbook ch. 10,
  pp. 100–108.
- Functional nature, yogakaraka, badhaka, and maraka: textbook ch. 13,
  pp. 166–179.
- Special lagnas: textbook ch. 5, pp. 45–50.
- Sthira karaka variants: textbook p. 82, footnotes 26–28.
- Arudha and co-lord strength: textbook pp. 86–87 and ch. 15.
