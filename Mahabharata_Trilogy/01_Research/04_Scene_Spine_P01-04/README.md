# Scene Spine · Parvas 1–4 (Part 1 of the trilogy)

Step 1 of the screenplay work. Every event of the CE, parva by parva, as numbered scene cards that the screenplay can pick from.

| File | Parva | CE range | Status |
|---|---|---|---|
| `SCENE_SPINE_P01_Adi.md` | Ādi | 1.1–1.225 | done · 278 cards · every verse covered |
| `SCENE_SPINE_P02_Sabha.md` | Sabhā | 2.1–2.72 | done · 81 cards · every verse covered |
| `SCENE_SPINE_P03_Vana.md` | Vana (Āraṇyaka) | 3.1–3.299 | done · 246 cards · every verse covered |
| `SCENE_SPINE_P04_Virata.md` | Virāṭa | 4.1–4.67 | done · 111 cards · every verse covered |

## The card

```
AD-12-05 · Title · TAG · CE ref
- What happens (CE facts only, with verses)
- Lines (CE): the words a character may speak on screen
- ⚠ Not CE: popular versions that are star (*) or Appendix (App.) material
- Film: a note for the screenplay, not a fact claim
```

- ID prefixes: `AD` Ādi, `SA` Sabhā, `VA` Vana, `VI` Virāṭa. The middle number is the act in the master bible.
- Tags: `MAIN` (theatrical film), `EXT` (story inside the story, kept whole for the extended version), `FRAME` (the narrators), `MENTION` (a line, caption or image).
- Only "Lines (CE)" may be spoken as dialogue. Anything written to connect scenes is marked [BRIDGE] in the screenplay and states no fact.

## Sources

- The cards come from `../03_Master_Bibles_P01-04/` (Part C of each bible).
- Card boundaries were read in the independent BORI CE e-text. The e-text is © BORI and is not copied here; only verse numbers and short quotations are given.
- `check_coverage.py` checks that every verse of a parva falls inside some card's CE reference.
