# 05 · Design registers · Parvas 5–18 (Films 2A, 2B, 3A, 3B)

These registers go on from `../05_Design_Registers_P01-04/`. Same idea: each person, thing, place and creature is designed once, locked, and used as the reference image every time it returns. They are filled parva by parva, after the scene spine of the parva is finished.

**State:** Parva 5 (Udyoga) is in. Parvas 6–18 follow.

## Files

| File | What it holds |
|---|---|
| `01_CHARACTERS_AND_AGES.md` | The count; the year of the parva and the ages; CE bodies and faces; which LOOK in which cards; new people; one sign for each king of the two armies; people of the told tales |
| `02_PROPS_WEAPONS_CHARIOTS.md` | Chariots, banners, one horse team per hero, weapons and armour, regalia and gifts, small things that carry a scene; NOT-CE list |
| `03_SETS_LOCATIONS.md` | The road of the film place by place with its hours; the Kuru hall on Kṛṣṇa's day (seating plan); what old sets gain; seven new sets; the style of told tales |
| `04_CREATURES_DIVINE.md` | Horses, divine beings, non-humans, animals, six omen sets |
| `05_REUSABLE_SCENES_AND_ASSETS.md` | Action kits K17–K23; events told twice; crowds; plates; build order for Film 2A |
| `generated/P05_G1_CHARACTER_APPEARANCES.md` | Every character: cards, speaking cards, first and last card |
| `generated/P05_G2_SET_REUSE.md` | Every set and told tale with all its cards |
| `generated/P05_G3_PROP_REUSE.md` | Prop families with their cards |
| `tools/build_registers.py`, `tools/registers_P05.py` | The builder, and the hand-made data of the parva |

## Legend

- **CE** — stated by the BORI Critical Edition at the reference given (parva.adhyāya.verse).
- **[DESIGN]** — our choice where the CE is silent.
- **NOT CE** — star passages (`*NNNN`), Appendix passages, later retellings: never designed as CE.
- **NEW** — not yet in the Look Bible or the Location Bible.

IDs (`CH_`, `CHR_`, `BNR_`, `PR_`, `LOC_`, `INL_`, `K…`) are the same as in Parvas 1–4.

## Counts (Parva 5)

| | Count |
|---|---|
| Spine cards | 180 |
| Characters and groups | 112 |
| Sets | 25 (7 NEW) |
| Told tales and pictures inside speeches | 15 |

## How to rebuild

From `Mahabharata_Trilogy/`:

```
python3 -I 05_Design_Registers_P05-18/tools/build_registers.py
```

The script stops with a list of problems if a card has no set, a character or a prop finds no card, or an ID does not exist in the Look Bible or the Location Bible.

## Copyright

The BORI e-text is © Bhandarkar Oriental Research Institute. These files quote only single words and short phrases, with references.
