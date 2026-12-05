# tools: scripts of Handoff 1
id: HT1-TOOLS · version: 1.1 · date: 2026-12-05 · status: READY

Python 3.9+ standard library only. ffmpeg and ffprobe on PATH. Chrome or Edge for Devanagari typesetting. Paths default to the kit folder (parent of `tools\`) and the media folder next to it (`..\media`); override with `--kit` and `--media`.

| Tool | What it does | Who runs it | Spends? |
|---|---|---|---|
| `check_kit.py` | execution-readiness test of the kit from disk, secret scan, `CHECK_REPORT.md`, `MANIFEST.csv` | anyone after an edit of the kit | no |
| `build_edit.py` | animatic, draft or final of any edit or cut-down; 9:16; dubs; stems; report | EDITORIAL_POST, DIRECTOR | no |
| `qc_clip.py` | resolution, duration, black, freeze, hidden cuts, loudness, words, contact sheet; builds too | QC_INSPECTOR | no |
| `storyboard.py` | phone page per unit: frame, line, camera and light design, status, QC; `--assets` approval page for portraits, sheets and plates | DIRECTOR (publishes), any agent (writes) | no |
| `seam_check.py` | every cut: last frame out next to first frame in, brightness, warmth and saturation jumps inside a scene, suggested trims (`<media>/grade_trims.csv`) | QC_INSPECTOR, EDITORIAL_POST | no |
| `review_pack.py` | Phase 1 bookkeeping: next steps by dependency, 2×2 review grids with the owner's pick framed, lineup, `REVIEW_<batch>.md`, picks, the Brain's LOCK/REDO verdicts applied | DIRECTOR | no |
| `el_capped.py` | the only ElevenLabs door for agents: TTS, STS, STT, sound, isolation, quota; cap per task, account reserve, ledger | SOUND, QC_INSPECTOR | yes, capped |

## Proven here on 5 Dec [V]
- `check_kit.py`: verdict READY.
- `build_edit.py --selftest` on TR_06, TEASER (95.0 s incl. the disclaimer, -13.96 LUFS, true peak -1.50 dBTP), TZ_15 9:16 with burned Hindi subtitles, and a Telugu dub with stems.
- `qc_clip.py`: flags a 720p clip, a missing word ("किसे" heard as "किसको"), passes the built teaser.
- `el_capped.py quota`: read the account (no spend).
- `seam_check.py TEASER --selftest --write-trims`: 17 seams, pairs and page written; an approved trim builds cleanly; `build_edit.py --mode final` applies the scene grade and the film finish.
- `review_pack.py`: next → pack → pick → apply → status on synthetic takes (grid, gold frame on the pick, lineup, LOCK copies, REDO prompt files, bad lines refused).
Not tested here: real Flow/Vids clips, real STS/STT/TTS calls (they spend), Windows paths (written for both).

## Smoke test for the laptop
```
python tools\check_kit.py
python tools\build_edit.py TR_06 --selftest
python tools\qc_clip.py %TEMP%\ht1_selftest_media\TR_06_selftest.mp4 --build TR_06
python tools\el_capped.py quota
```
Expected: READY; a 6.00 s mp4 with a gold "महाभारत"; RUNTIME may FLAG because TR_06 has no edit_plan (cut-downs are checked against `cutdowns.csv` by eye); the characters left on the account.

## Grade and finish (build_edit.py)
`--grade auto` (default) applies the scene grade from `CINEMA_CRAFT/grades.csv` in draft and final, plus every trim marked `approved = yes` in `<media>/grade_trims.csv`. `--finish auto` adds the shared fine grain and vignette in the final only. `--grade off --finish none` gives the raw clips.

Loudness: two-pass loudnorm to -14 LUFS / -1.5 dBTP, then a gain trim until the EBU R128 meter (the one `qc_clip.py` uses) reads -14 ± 0.2; the report prints the trim.
