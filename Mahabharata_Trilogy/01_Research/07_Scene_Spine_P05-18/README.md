# Scene Spine · Parvas 5–18

Step 1 of the screenplay work for Films 2A, 2B, 3A and 3B. Every event of the CE, parva by parva, as numbered scene cards that the screenplay can pick from. Same method as `../04_Scene_Spine_P01-04/`.

| File | Parva | CE range | Film | Status |
|---|---|---|---|---|
| `SCENE_SPINE_P05_Udyoga.md` | Udyoga | 5.1–5.197 | 2A | done · 180 cards · every verse covered |
| `SCENE_SPINE_P06_Bhishma.md` | Bhīṣma | 6.1–6.117 | 2A | done · 197 cards · every verse covered |
| `SCENE_SPINE_P07_Drona.md` | Droṇa | 7.1–7.173 | 2B | done · 249 cards · every verse covered |
| `SCENE_SPINE_P08_Karna.md` | Karṇa | 8.1–8.69 | 3A | done · 166 cards · every verse covered |
| `SCENE_SPINE_P09_Shalya.md` | Śalya | 9.1–9.64 | 3A | done · 122 cards · every verse covered |
| `SCENE_SPINE_P10_Sauptika.md` | Sauptika | 10.1–10.18 | 3A | done · 65 cards · every verse covered |
| `SCENE_SPINE_P11_Stri.md` | Strī | 11.1–11.27 | 3B | done · 62 cards · every verse covered |

- ID prefix: `UD` Udyoga, `BH` Bhīṣma, `DR` Droṇa, `KA` Karṇa, `SH` Śalya, `SP` Sauptika, `ST` Strī (`SA` is the Sabhā spine). The middle number is the act in the master bible.
- Tags and card format: as in the README of `../04_Scene_Spine_P01-04/`, with one addition: "⚠ CE knot" marks two CE places that do not say the same; both are respected.
- Only "Lines (CE)" may be spoken as dialogue. Anything written to connect scenes is marked [BRIDGE] in the screenplay and states no fact.
- The cards come from `../06_Master_Bibles_P05-18/` (Part C of each bible) and were compared again with the BORI CE e-text, line by line. The e-text is © BORI and is not copied here; only verse numbers and short renderings are given.
- Coverage: `python3 ../04_Scene_Spine_P01-04/check_coverage.py SCENE_SPINE_P05_Udyoga.md <MBh05_UR.txt> 5`
