# A0_INVENTORY: what the research workspace holds
id: MB-A0 · version: 1.0 · date: 2026-12-04 · status: READY
[V] measured on 4 Dec · [E] estimate · [O] owner. Paths are relative to `Mahabharata_Trilogy/`.

## 1. Assets
| Area | Where | Coverage | Status |
|---|---|---|---|
| CE Sanskrit, star passages, App. I | indology.info (© BORI); lookup `04_Production/tools/mbh.py` | 1,995 adhyāyas, ~73.4k ślokas | lookup only, never redistributed |
| Story bibles and fact-check | `02_Master_Bible/`, `01_Research/` | all 18 parvas, summary level | usable |
| Screenplays | `03_Screenplays/`, `04_Production/Part1-3/` | 3 films, 25 chapters, 298 scenes, 603:45 [V]; compiler: 0 problems | re-cut to MB2 limits |
| Hindi lines | `04_Production/build/P*_vo.csv` | 1,358 lines, 34,567 words [V] | needs flags and splitting |
| Shot lists | `04_Production/build/P*_shots.csv` | 6,014 rows; cover ~52% of runtime [V] | rebuild in packs |
| Cast and looks | `04_Production/01_Cast_and_Look_Bible.md` | 144 characters (94 speak), 256 looks, 33 extras, 29 creatures [V] | usable, minus §4 |
| Places | `04_Production/02_Location_Bible.md` | 88 places [V] | usable |
| Sound | `04_Production/03_Audio_Bible.md` | voices, SFX, music | music over-spotted |
| Trailer and teaser | `04_Production/Trailer/`, `kathadeep_bridge/jobs/TEASER60/` | TRL01 2:54 script; teaser 19 shots, v2 prompts, build tool, v01 animatic [V] | usable |
| Audio made | ElevenLabs; owner's zip | 25 trailer lines, 43 SFX [V] | usable |
| Public-domain scans | `01_Research/sources_raw/` (2.8 GB, not in git) | Calcutta 1834-39 vols 1-4, Nīlakaṇṭha, Kumbakonam [V] | vulgate; OCR noisy; comparison only |

## 2. Hindi translation: coverage, provenance, QA
- No full Hindi translation of the CE exists [V].
- The Hindi exists only as the film's lines, written by Claude directly from the CE Sanskrit. It is our own wording; no modern translation was copied.
- Coverage: 375 of 1,995 adhyāyas (19%), 3,230 ślokas (4.4%) [V].

| Parva | Adhy. | Ślokas | Parva | Adhy. | Ślokas |
|---|---|---|---|---|---|
| 1 Ādi | 75/225 | 562 | 10 Sauptika | 13/18 | 270 |
| 2 Sabhā | 29/72 | 230 | 11 Strī | 10/27 | 77 |
| 3 Āraṇyaka | 58/299 | 435 | 12 Śānti | 6/353 | 24 |
| 4 Virāṭa | 32/67 | 216 | 13 Anuśāsana | 3/154 | 27 |
| 5 Udyoga | 48/197 | 320 | 14 Āśvamedhika | 8/96 | 51 |
| 6 Bhīṣma | 23/117 | 245 | 15 Āśramavāsika | 5/47 | 61 |
| 7 Droṇa | 26/173 | 228 | 16 Mausala | 6/9 | 68 |
| 8 Karṇa | 10/69 | 86 | 17 Mahāprasthānika | 3/3 | 45 |
| 9 Śalya | 15/64 | 211 | 18 Svargārohaṇa | 5/5 | 74 |

**QA done [V]**
- All 1,436 citation ranges exist in the CE.
- 12 lines sampled at random: all 12 faithful.
- 1,340 lines carry a CE reference; 18 are CREATIVE.

**QA not done:** a line-by-line meaning check. Until then every line counts as **M**, and CREATIVE lines become **NR**.

## 3. Gaps against MB1/MB2
1. No V/M/NR/मान्यता flags yet.
2. 408 lines run past 30 words. The 221 narrator lines must be split to at most 15 s per shot.
3. Shot lists cover about half of the runtime.
4. Music sits in 285 of 298 scenes.
5. Action is a small share of picture: F1 5%, F2 5%, F3 13% [V].
6. `look_india.py` uses negative wording.
7. The Viśvarūpa appears twice (P2C07, P3C01).
8. Teaser: 60 s, but its lines need 64.5 s [V].
9. Śānti and Anuśāsana are almost absent.

## 4. Conflicts with locked assets (locked wins)
| Locked | Our research | Resolution |
|---|---|---|
| ARJUNA ~35, golden armour | ARJ_H: older, grey temples, bronze scale | locked for all adult phases |
| KRISHNA in yellow silk | KRS_C: ~49, cuirass | locked |
| BHISHMA ~90, silver-white crown | BHS_D: white turban, quilted armour | locked |
| DRONA ~80, topknot, saffron | DRO_D: 85, hair to the ears (CE 7.165.49), white cotton | locked; "85" only in narration |
| SANJAYA ~45 | SNJ_B ~63 | locked |
| DHRITARASHTRA ~70, purple-gold | DHR_C 78-95, white silk | locked; later phases are approved costume variants |
| CHARIOT, orange Hanuman flag | CR_APE_BANNER | locked (same meaning as the CE kapidhvaja) |
| VISHVARUPA, once | two uses | Gītā only; P2C07 by light and reactions |
| Narrator voice | VOX_00 | locked voice as Vaiśampāyana |
| Kṛṣṇa voice "pending" (MB2) | 1 Dec: Arjun voice [O] | 1 Dec stands |
| VYASA, GANDIVA | VYA_A/B, OBJ_GANDIVA | compatible |
