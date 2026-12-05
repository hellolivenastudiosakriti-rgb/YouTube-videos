# A0_INVENTORY: what the research workspace holds
id: MB-A0 · version: 1.1 · date: 2026-12-05 · status: READY
[V] measured on 5 Dec · [E] estimate · [O] owner. Paths are relative to `Mahabharata_Trilogy/`.

## 1. Assets
| Area | Where | Coverage | Status |
|---|---|---|---|
| CE Sanskrit, star passages, App. I | indology.info (© BORI); lookup `04_Production/tools/mbh.py` | 1,995 adhyāyas; 73,816 units (73,436 verses + 380 prose) [V] | lookup only, never redistributed |
| **Hindi translation (new)** | `01_Research/anuvad_hi/` | started 5 Dec; `PROGRESS.csv` tracks all 1,995 adhyāyas | in progress |
| Story bibles and fact-check | `02_Master_Bible/`, `01_Research/` | all 18 parvas, summary level | usable |
| Screenplays | `03_Screenplays/`, `04_Production/Part1-3/` | 3 films, 25 chapters, 298 scenes, 603:45 [V]; compiler: 0 problems | to strengthen after translation |
| Hindi lines | `04_Production/build/P*_vo.csv` | 1,358 lines, 34,567 words [V] | needs flags and splitting |
| Shot lists | `04_Production/build/P*_shots.csv` | 6,014 rows; cover ~52% of runtime [V] | rebuild in packs |
| Cast and looks | `04_Production/01_Cast_and_Look_Bible.md` | 144 characters (94 speak), 256 looks, 33 extras, 29 creatures [V]; the CE has 370 speaker names [V] | to grow into a full register |
| Places | `04_Production/02_Location_Bible.md` | 88 places [V] | usable |
| Sound | `04_Production/03_Audio_Bible.md` | voices, SFX, music | music over-spotted |
| Trailer and teaser | `04_Production/Trailer/`, `kathadeep_bridge/jobs/TEASER60/` | TRL01 2:54 script; teaser 19 shots, v2 prompts, build tool, v01 animatic [V] | usable; faces to be redesigned (only Kṛṣṇa locked) |
| Audio made | ElevenLabs; owner's zip | 25 trailer lines, 43 SFX [V] | usable |
| Public-domain scans | `01_Research/sources_raw/` (2.8 GB, not in git) | Calcutta 1834-39 vols 1-4, Nīlakaṇṭha, Kumbakonam [V] | vulgate; OCR noisy; comparison only |

## 2. How much of the CE the script covers [V]
A unit counts as covered when it falls inside a range the script cites. An adhyāya counts as touched when the script cites any part of it.

| Parva | Adhyāyas touched | Units covered | Parva | Adhyāyas touched | Units covered |
|---|---|---|---|---|---|
| 1 Ādi | 92/225 | 2,037/7,197 | 10 Sauptika | 13/18 | 325/772 |
| 2 Sabhā | 39/72 | 1,140/2,390 | 11 Strī | 13/27 | 229/730 |
| 3 Āraṇyaka | 92/299 | 2,860/10,316 | 12 Śānti | 6/353 | 36/12,866 |
| 4 Virāṭa | 41/67 | 906/1,824 | 13 Anuśāsana | 3/154 | 34/6,536 |
| 5 Udyoga | 51/197 | 1,204/6,063 | 14 Āśvamedhika | 8/96 | 73/2,743 |
| 6 Bhīṣma | 24/117 | 565/5,406 | 15 Āśramavāsika | 5/47 | 70/1,062 |
| 7 Droṇa | 26/173 | 577/8,152 | 16 Mausala | 6/9 | 81/273 |
| 8 Karṇa | 11/69 | 144/3,871 | 17 Mahāprasthānika | 3/3 | 57/106 |
| 9 Śalya | 15/64 | 290/3,315 | 18 Svargārohaṇa | 5/5 | 80/194 |

- **Total:** 453 of 1,995 adhyāyas touched (23%). 10,708 of 73,816 units covered (14.5%).
- **Not covered: 63,108 units.**
  - Śānti and Anuśāsana teachings: 19,332.
  - War books, Bhīṣma to Śalya: 19,168.
  - Ādi, Āraṇyaka and Udyoga (mostly embedded stories and the embassies): 17,475.
  - All other parvas: 7,133.
- **QA done on the existing lines [V]:**
  - All 1,436 citation ranges exist in the CE.
  - 12 random lines were checked; all 12 are faithful.
- **Still to do:** every line counts as flag **M** until its line-by-line check. CREATIVE lines become **NR**.

## 3. Gaps against MB1/MB2
1. No V/M/NR/मान्यता flags yet.
2. 408 lines run past 30 words. The 221 narrator lines must be split to at most 15 s per shot.
3. Shot lists cover about half the runtime.
4. Music sits in 285 of 298 scenes.
5. Action share of picture: F1 5%, F2 5%, F3 13% [V]. The war books are the thinnest part of the script.
6. `look_india.py` uses negative wording.
7. The Viśvarūpa appears twice (P2C07, P3C01).
8. The 60 s teaser has lines that need 64.5 s [V].

## 4. Locked assets after the owner's 5 Dec update
- **Locked: only KRISHNA** (Vishnu's face; the charioteer look). His age and costume phases are variants of that locked face.
- **Not locked.** MB2's other ids (ARJUNA, BHISHMA, DRONA, SANJAYA, DHRITARASHTRA, VYASA, CHARIOT, GANDIVA, VISHVARUPA) become **candidates**.
  - Our CE-based designs win, for example DRONA: dark-skinned, white hair to the ears, 85 years old at the war (CE 7.165.49).
  - An old portrait is reused only if it matches the CE design.
- **Rules that still apply:**
  - The Viśvarūpa is shown only once, in the Gītā.
  - The narrator voice stays locked.
  - The Kṛṣṇa voice follows the 1 Dec decision (the Arjun voice) [O].
