# Master bibles, Parvas 5–18 (CE only)

One CE-only story bible for each parva, in the same four parts as `../03_Master_Bibles_P01-04/`.

| File | Parva | CE range | Acts |
|---|---|---|---|
| `MASTER_BIBLE_P05_Udyoga.md` | 5 Udyoga | 5.1–5.197 | 14 |
| `MASTER_BIBLE_P06_Bhishma.md` | 6 Bhīṣma | 6.1–6.117 | 13 |
| `MASTER_BIBLE_P07_Drona.md` | 7 Droṇa | 7.1–7.173 | 29 |
| `MASTER_BIBLE_P08_Karna.md` | 8 Karṇa | 8.1–8.69 | 9 |
| `MASTER_BIBLE_P09_Shalya.md` | 9 Śalya | 9.1–9.64 | 4 |
| `MASTER_BIBLE_P10_Sauptika.md` | 10 Sauptika | 10.1–10.18 | 3 |
| `MASTER_BIBLE_P11_Stri.md` | 11 Strī | 11.1–11.27 | 6 (the sixth: threads and knots) |

**The four parts:** A · before you write a scene (act map, what is not CE, what is easy to miss, knots, calendar, verses that come twice) · B · corrections to our earlier papers · C · the story, act by act · D · Ganguli compared with the CE.

**How they are made.** `tools/build_bible.py 05` (or `06` … `11`; no number builds all) makes the file from the reading notes (`../05_Master_Read_P05-18/notes_P05_Udyoga.md`) and the two hand-written files in `front/`. Do not edit `MASTER_BIBLE_*.md` by hand: correct the notes or the front files, then build again.
