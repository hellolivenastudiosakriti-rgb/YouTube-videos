# 05 · Design registers · Parvas 5–18 (Films 2A, 2B, 3A, 3B)

These registers go on from `../05_Design_Registers_P01-04/`. Same idea: each person, thing, place and creature is designed once, locked, and used as the reference image every time it returns. They are filled parva by parva, after the scene spine of the parva is finished.

**State:** Parvas 5 (Udyoga) and 6 (Bhīṣma) are in: all of Film 2A. Each file has Part I (Parva 5) and Part II (Parva 6). Parvas 7–18 follow.

## Files

| File | What it holds |
|---|---|
| `01_CHARACTERS_AND_AGES.md` | The count; the year of the parva and the ages; CE bodies and faces; which LOOK in which cards; new people; one sign for each king of the two armies; people of the told tales. **Part II:** the war looks with and without mail, the new people, the kings' signs |
| `02_PROPS_WEAPONS_CHARIOTS.md` | Chariots, banners, one horse team per hero, weapons and armour, regalia and gifts, small things that carry a scene; NOT-CE list. **Part II:** the war slots filled, the conches, the bed, the pillow, the water |
| `03_SETS_LOCATIONS.md` | The road of the film place by place with its hours; the Kuru hall on Kṛṣṇa's day (seating plan); what old sets gain; seven new sets; the style of told tales. **Part II:** who stands where (Pāṇḍavas west, Kurus east), the ten days, the tent, the two camps, the bed of arrows |
| `04_CREATURES_DIVINE.md` | Horses, divine beings, non-humans, animals, six omen sets. **Part II:** the form of Time, the swans, the magic of the rākṣasas, elephants, omen sets E7–E11 |
| `05_REUSABLE_SCENES_AND_ASSETS.md` | Action kits K17–K23; events told twice; crowds; plates; build order for Film 2A. **Part II:** kits K24–K31, the arrays, one thing for each day |
| `generated/P05_G1_…`, `P06_G1_CHARACTER_APPEARANCES.md` | Every character: cards, speaking cards, first and last card |
| `generated/P05_G2_…`, `P06_G2_SET_REUSE.md` | Every set and told tale with all its cards |
| `generated/P05_G3_…`, `P06_G3_PROP_REUSE.md` | Prop families with their cards |
| `tools/build_registers.py`, `tools/registers_P05.py`, `tools/registers_P06.py` | The builder, and the hand-made data of the parva |

## Legend

- **CE** — stated by the BORI Critical Edition at the reference given (parva.adhyāya.verse).
- **[DESIGN]** — our choice where the CE is silent.
- **NOT CE** — star passages (`*NNNN`), Appendix passages, later retellings: never designed as CE.
- **NEW** — not yet in the Look Bible or the Location Bible.

IDs (`CH_`, `CHR_`, `BNR_`, `PR_`, `LOC_`, `INL_`, `K…`) are the same as in Parvas 1–4.

## Counts

| | Parva 5 | Parva 6 |
|---|---|---|
| Spine cards | 180 | 197 |
| Characters and groups | 112 | 76 |
| Sets | 25 (7 NEW) | 7 (1 NEW) |
| Told tales and pictures inside speeches | 15 | 6 |

## How to rebuild

From `Mahabharata_Trilogy/`:

```
python3 -I 05_Design_Registers_P05-18/tools/build_registers.py
```

The script stops with a list of problems if a card has no set, a character or a prop finds no card, or an ID does not exist in the Look Bible or the Location Bible.

## Copyright

The BORI e-text is © Bhandarkar Oriental Research Institute. These files quote only single words and short phrases, with references.
