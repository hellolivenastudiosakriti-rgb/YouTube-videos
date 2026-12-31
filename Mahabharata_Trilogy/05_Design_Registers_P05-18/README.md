# 05 · Design registers · Parvas 5–18 (Films 2A, 2B, 3A, 3B)

These registers go on from `../05_Design_Registers_P01-04/`. Same idea: each person, thing, place and creature is designed once, locked, and used as the reference image every time it returns. They are filled parva by parva, after the scene spine of the parva is finished.

**State:** Parvas 5 (Udyoga) and 6 (Bhīṣma), Film 2A, Parva 7 (Droṇa), Film 2B, Parvas 8 (Karṇa), 9 (Śalya) and 10 (Sauptika), Film 3A, and Parva 11 (Strī), Film 3B, are in. Each file has Part I (Parva 5), Part II (Parva 6), Part III (Parva 7), Part IV (Parva 8), Part V (Parva 9), Part VI (Parva 10) and Part VII (Parva 11). Parvas 12–18 follow.

## Files

| File | What it holds |
|---|---|
| `01_CHARACTERS_AND_AGES.md` | The count; the year of the parva and the ages; CE bodies and faces; which LOOK in which cards; new people; one sign for each king of the two armies; people of the told tales. **Part II:** the war looks with and without mail, the new people, the kings' signs. **Part III:** who falls, the clothes of day fourteen, the five who saw Droṇa go, the banners of 7.80. **Part IV:** two days, who falls, the last hour of Karṇa and the white cloth of Arjuna, Draupadī's five sons get faces, those who know. **Part V:** Duryodhana's six clothes in one day, who falls on day eighteen, Aśvatthāman's portrait, the two who know. **Part VI:** the night looks without iron, who falls and who lives (seven and three), three lists of those who must not be killed, the fathers. **Part VII:** women without names and one gesture for each, the hours of the day, who is guilty (nine answers) |
| `02_PROPS_WEAPONS_CHARIOTS.md` | Chariots, banners, one horse team per hero, weapons and armour, regalia and gifts, small things that carry a scene; NOT-CE list. **Part II:** the war slots filled, the conches, the bed, the pillow, the water. **Part III:** all war slots closed, the tied mail, the one spear, the lamps, the bed of grass, what the CE does not have (no eclipse, no conch over the king's word). **Part IV:** the two cars side by side, the arrow in sandal powder, what falls from whom, sweat and cloth. **Part V:** three maces side by side, the spear of Tvaṣṭṛ, the coat of an enemy, the car that was already ash, one jar. **Part VI:** the jewel from hand to hand, the father's reeds and the son's reed, the sword of the god and the hilt, the third wheel, Kṛṣṇa's own car. **Part VII:** the man of iron, a fire in a cloth, her cloth from inside, what lies on the field and what is burnt |
| `03_SETS_LOCATIONS.md` | The road of the film place by place with its hours; the Kuru hall on Kṛṣṇa's day (seating plan); what old sets gain; seven new sets; the style of told tales. **Part II:** who stands where (Pāṇḍavas west, Kurus east), the ten days, the tent, the two camps, the bed of arrows. **Part III:** day fourteen as a road (map), the night in five lights, the house of arrows, the dream, the old king's river. **Part IV:** the plain with a hinge (two wars on one day), the low ground where Karṇa falls, the tent with the golden bed as a stage, the lonely pasture. **Part V:** map of the last day, the day in light, the lake in six states, the ring, the empty camp, Rāma's river road. **Part VI:** one night on the map, the night in light, the banyan, the camp in seven states, the shore below Dvārakā. **Part VII:** from a floor to a river, the gate for the second time, the field seen in two ways, the night of the fires, the bank that sinks |
| `04_CREATURES_DIVINE.md` | Horses, divine beings, non-humans, animals, six omen sets. **Part II:** the form of Time, the swans, the magic of the rākṣasas, elephants, omen sets E7–E11. **Part III:** the horses of 7.22, Śiva seen three times from far, the serpents that become a bow, the night's people, the seers who come for Droṇa, the weapon of Nārāyaṇa, omen sets E12–E16. **Part IV:** two white teams, horses that kneel, the Sun without a face, the ape and the girth, omen sets E17–E20. **Part V:** the last great elephant, two rains of flowers, omen sets E21–E25. **Part VI:** the being at the gate and the god at the altar, the glad companions, Kālarātri, owl and crows, the deer of stars, omen sets E26–E27. **Part VII:** birds that are only wings, the Earth in the gods' hall, the well; no omen at all |
| `05_REUSABLE_SCENES_AND_ASSETS.md` | Action kits K17–K23; events told twice; crowds; plates; build order for Film 2A. **Part II:** kits K24–K31, the arrays, one thing for each day. **Part III:** kits K32–K38, the film of the fathers and sons, build order 16–25. **Part IV:** kits K39–K46, Karṇa's sons, the hall comes back, build order 26–35. **Part V:** kits K47–K53, the film of what is left, build order 36–44. **Part VI:** kits K54–K59, one night in eleven breaths, build order 45–55. **Part VII:** kits K60–K64, the comforters who are in greater pain, build order 56–63 |
| `generated/P05_G1_…`, `P06_G1_…`, `P07_G1_…`, `P08_G1_…`, `P09_G1_…`, `P10_G1_…`, `P11_G1_CHARACTER_APPEARANCES.md` | Every character: cards, speaking cards, first and last card |
| `generated/P05_G2_…`, `P06_G2_…`, `P07_G2_…`, `P08_G2_…`, `P09_G2_…`, `P10_G2_…`, `P11_G2_SET_REUSE.md` | Every set and told tale with all its cards |
| `generated/P05_G3_…`, `P06_G3_…`, `P07_G3_…`, `P08_G3_…`, `P09_G3_…`, `P10_G3_…`, `P11_G3_PROP_REUSE.md` | Prop families with their cards |
| `tools/build_registers.py`, `tools/registers_P05.py`, `tools/registers_P06.py`, `tools/registers_P07.py`, `tools/registers_P08.py`, `tools/registers_P09.py`, `tools/registers_P10.py`, `tools/registers_P11.py` | The builder, and the hand-made data of the parva |

## Legend

- **CE** — stated by the BORI Critical Edition at the reference given (parva.adhyāya.verse).
- **[DESIGN]** — our choice where the CE is silent.
- **NOT CE** — star passages (`*NNNN`), Appendix passages, later retellings: never designed as CE.
- **NEW** — not yet in the Look Bible or the Location Bible.

IDs (`CH_`, `CHR_`, `BNR_`, `PR_`, `LOC_`, `INL_`, `K…`) are the same as in Parvas 1–4.

## Counts

| | Parva 5 | Parva 6 | Parva 7 | Parva 8 | Parva 9 | Parva 10 | Parva 11 |
|---|---|---|---|---|---|---|---|
| Spine cards | 180 | 197 | 249 | 166 | 122 | 65 | 62 |
| Characters and groups | 112 | 76 | 89 | 69 | 73 | 42 | 41 |
| Sets | 25 (7 NEW) | 7 (1 NEW) | 8 (3 NEW) | 9 (2 NEW) | 13 (2 NEW) | 9 (2 NEW) | 5 |
| Told tales and pictures inside speeches | 15 | 6 | 7 | 5 | 20 | 3 | 5 |

## How to rebuild

From `Mahabharata_Trilogy/`:

```
python3 -I 05_Design_Registers_P05-18/tools/build_registers.py
```

The script stops with a list of problems if a card has no set, a character or a prop finds no card, or an ID does not exist in the Look Bible or the Location Bible.

## Copyright

The BORI e-text is © Bhandarkar Oriental Research Institute. These files quote only single words and short phrases, with references.
