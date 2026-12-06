# TEASER_AFTER_OK: Day-0, clips and build, after the owner's OK
id: HT1-TEASER-AFTER-OK · version: 1.1 · date: 2026-12-06 · status: READY

**1.1 (6 Dec, last; B66, B67):** for the preview, `TEASER_PREVIEW.md` comes first: Vids starts without the animatic OK, one take each, and the Brain made every voice, sound and music cue (`<MB>\PACK`), so the Flow Music and OFF-take lines of §6 do not apply. The rest of this page holds for the final teaser.

Sections 5-7 of `TEASER_NOW.md`, moved here unchanged on 6 Dec (1.7) so that page stays under 12 KB. Start here only after the owner's OK on the animatic (`TEASER_NOW.md` §4). §0, §8 and §9 of `TEASER_NOW.md` still hold.

## 5. Day-0: the teaser tests only (after the OK)
Install 06 sound and 08 qc-inspector (Phase 2); smoke tests first. Every test is a real teaser shot, so a take that passes is kept.

| Where | Tests | Spend [E] |
|---|---|---|
| Vids W1 | V1 HALL-01, V2 HALL-06, V3 HALL-07, V4 HALL-04 | 34 s |
| Flow Omni 1.2 | GFX-01 ember plate; C14 FLD-08, C15 FLD-04, C16 FLD-03, C18 FLD-01; K2 HALL-02, K5 WAR-14 (the Māhendra arrow, B56), K6 FLD-11, K7 FLD-01, K10 HALL-13 | 78 s, about 234 credits |

- Prompts, refs and pass conditions: `DAY0_TESTS.csv`. Read the seconds and credits before and after.
- **Marks (B46):** for every clip note whether a mark shows (from the start frame, or the platform's own), where, how big, and whether the 2.39 bars cover it: one line per test in the EXEC_REPORT.
- Apply the table in `DAY0_TESTS.md` §4 yourself. Write `EXEC_REPORT_<date>.md` in its §5 format and send it to the Brain. Wait only for a result the table does not cover.
- The other Day-0 tests (V5, C1-C13, C17, K1, K3, K4, K8, K9) wait for the trailer.

## 6. Clips on Vids
- **Accounts:** W1 HALL (256 s planned), W2 FIELD and NGT-03 (268 s), W3 WAR-14 (18 s). 1080p, Omni 1.2. 542 s is sec × takes, an upper bound; expect about 400 s [E].
- **Each clip** starts from its approved frame, with the `motion_prompt` exactly. Submit a scene's shots together, then judge each take.
- **QC each take:** `python tools\qc_clip.py media\clips\<shot>_t<n>.mp4 --shot <shot> --sheet --log media\qc_log.csv`, and look at the sheet. Keep every take.
- **ON lines (L01-L07):** `el_capped.py sts <shot>` on the chosen take → `el_capped.py stt` on its wav → `qc_clip.py ... --stt media\stt\<shot>.json`. The words must match the line.
- **OFF lines (L08-L11):** `el_capped.py tts <line> --takes 5`, then `el_capped.py stt` on each take. A take is a candidate only when the words match and stt says OK (within its slot); the owner picks at the draft review (`QC_SPEC.md`). Three takes LONGER: STOP, send the lengths to the Brain. The king's slots (B44): L10 5.6 s, L11 5.5 s.
- **Sound:** the 30 Nov sounds first (`sounds.csv`); new ones via `el_capped.py sfx`. Music TZ-M1 to TZ-M4, made by the owner in Flow Music (`EDIT_TEASER/music.csv`).
- Install 10 production-office and 11 librarian (Phase 4); smoke tests first.

## 7. Build
1. `build_edit.py TEASER --mode draft`.
2. `seam_check.py TEASER --write-trims`: approve the trims, then rebuild.
3. The owner's review page (STOP). Fixes come back by shot id.
4. `--mode final --preset slow`, then `qc_clip.py TEASER_final.mp4 --build TEASER`.
5. Release by `RELEASE.md` (STOP for the owner's go).
