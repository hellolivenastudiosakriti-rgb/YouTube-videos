# 05 · Design registers · Part 1 (Parvas 1–4: Film 1A = Ādi + Sabhā, Film 1B = Vana + Virāṭa)

These registers list everything that must be designed before the screenplay is written:
- characters and their age versions;
- props, weapons, chariots and banners;
- sets;
- creatures;
- scenes and actions that repeat.

The goal is consistency. Each thing is designed once, locked, and used as the reference image every time it returns.

Every register is built from the four scene spines in `01_Research/04_Scene_Spine_P01-04/` (716 cards). Those spines are checked against the BORI Critical Edition.

## Files

| File | What it holds |
|---|---|
| `01_CHARACTERS_AND_AGES.md` | The count (153); CE age anchors; which LOOK in which cards; fixes to the old Cast and Look Bible; the 40 NEW characters |
| `02_PROPS_WEAPONS_CHARIOTS.md` | Chariots (CHR_), banners (BNR_), bows, arrows, swords, maces, armour, astras, conches, regalia, dice, disguise kits, story props — each with its CE reference and a NOT-CE list |
| `03_SETS_LOCATIONS.md` | The master-plate rule; the big repeat sets; time states of the same room; the 19 NEW sets; CE facts for the hero sets |
| `04_CREATURES_DIVINE.md` | Horse teams, banner beings, gods and their mounts, rākṣasas and nāgas, story animals, the omen kit |
| `05_REUSABLE_SCENES_AND_ASSETS.md` | Action kits (chariot charge, bow-stringing, conch, Bhīma's lifts…); stories told twice; crowd kits; establishing shots; build order |
| `generated/G1_CHARACTER_APPEARANCES.md` | Every character: number of cards, speaking cards, film, first and last card, full card list |
| `generated/G2_SET_REUSE.md` | Every set and every told tale (INL_), with all its cards |
| `generated/G3_PROP_REUSE.md` | Keyword list of cards per prop family |
| `tools/build_registers.py` | Builds the three generated files from the spines |

## Legend

- **CE** — stated by the BORI Critical Edition at the reference given (parva.adhyāya.verse). The design must not contradict it.
- **DESIGN** — our choice where the CE is silent. It may change, but once locked it stays the same in every scene.
- **NOT CE** — star passages (`*NNNN`), Appendix passages (App.) or later retellings. Do not design or show these as CE.
- **NEW** — not yet in `04_Production/01_Cast_and_Look_Bible.md` or `04_Production/02_Location_Bible.md`.

## IDs

| Prefix | What | Source |
|---|---|---|
| `CH_`, `GRP_`, `X_` | Characters, groups, extras | Cast and Look Bible; NEW ones listed in 01 |
| `ARJ_A` etc. | LOOKs (age or costume versions) of a character | Cast and Look Bible; NEW LOOKs listed in 01 |
| `CHR_` | Chariots | 02 |
| `BNR_` | Banners | 02 |
| `PR_` | Other props | 02 and G3 |
| `CR_` | Creatures | Cast and Look Bible; NEW ones in 04 |
| `LOC_` | Sets | Location Bible; `_NEW` ones in 03 |
| `INL_` | Told tales, staged in the inlay style | G2 |
| `K01`… | Action kits | 05 |

## Counts

| | Count |
|---|---|
| Spine cards | 716 (Ādi 278, Sabhā 81, Vana 246, Virāṭa 111) |
| Characters and groups on screen | 153 (40 NEW) |
| Sets | 84 (19 NEW) |
| Told tales (inlay) | 37 |
| Chariots in 02 | 23 |
| Banners in 02 | 13 |
| Other props in 02 (PR_) | 105 |

## The continuity flags that matter most

1. **Karṇa has no armour and no earrings in the Virāṭa.** He gives them to Indra in VA-32-08 (3.294), before the Virāṭa battle (01).
2. **Arjuna does not ride his Varuṇa chariot in the Virāṭa.** He drives Uttara's chariot. Only his ape banner comes to it at the śamī (4.41.3) (02).
3. **Bhīṣma in the Virāṭa wears golden armour and a golden helmet** (4.50.20). His all-white look is Film 2A (01, 02).
4. **Duryodhana's banner is an elephant**, not a serpent (4.50.12, read with 7.80.25–26) (02).
5. **Draupadī as the sairandhrī wears one large black, dirty garment, her hair hidden on her right side** (4.8.1–2) (01).
6. **The Pāṇḍavas in hiding after the lac house have matted hair, bark and deerskin** (1.144.3) (01).
7. **The svayaṃvara has no fish and no water** — a bow, an aerial yantra and a golden target (1.176.9–11) (02, 03).

## Regenerate the generated files

From this folder:

```
python3 -I tools/build_registers.py
```

The script reads only the spine files. It writes the three files in `generated/` and prints a check line. It must end with `problems: none`: every card has a set, and every listed prop and character is found in at least one card.

## Copyright

These files quote no BORI Sanskrit text beyond single words. All references point to the BORI Critical Edition by chapter and verse.
