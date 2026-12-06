# tools: scripts of Handoff 1
id: HT1-TOOLS · version: 1.6 · date: 2026-12-06 · status: READY

Python 3.9+ standard library only. ffmpeg and ffprobe on PATH. Chrome or Edge for Devanagari typesetting. Paths default to the kit folder (parent of `tools\`) and the media folder next to it (`..\media`); override with `--kit` and `--media`.

| Tool | What it does | Who runs it | Spends? |
|---|---|---|---|
| `check_kit.py` | execution-readiness test of the kit from disk (v1.1 adds the Craft v2 rules: joins, speeds, same-take returns, L-cuts, twins, slow motion, reel lengths), secret scan, `CHECK_REPORT.md`, `MANIFEST.csv` | anyone after an edit of the kit | no |
| `build_edit.py` | animatic, draft or final of any edit, cut-down or reel; Craft v2 joins, speed ramps, same-take returns, L-cuts, overlays; 9:16; `--rotate`; dubs; stems; report; v1.5: the Brain's audio pack, frames with camera moves for missing clips, camera shake on hits, ON-voice fallback; v1.6: a sung title row, its letters on its own hits | EDITORIAL_POST, DIRECTOR | no |
| `qc_clip.py` | resolution, duration, black, freeze, hidden cuts, loudness, words, contact sheet; builds too | QC_INSPECTOR | no |
| `storyboard.py` | phone page per unit: frame, line, camera and light design, status, QC; `--assets` approval page for portraits, sheets and plates; v1.2 `--vids TEASER`: clips by hand (frame, account, prompt with Copy, save-as name) | DIRECTOR (publishes), any agent (writes) | no |
| `seam_check.py` | every cut: last frame out next to first frame in, brightness, warmth and saturation jumps inside a scene, suggested trims (`<media>/grade_trims.csv`) | QC_INSPECTOR, EDITORIAL_POST | no |
| `review_pack.py` | Phase 1 bookkeeping: next steps by dependency, 2×2 review grids with the owner's pick framed, lineup, `REVIEW_<batch>.md`, picks, the Brain's LOCK/REDO verdicts applied; v1.2: `+attach` in a REDO line names what to attach in that round | DIRECTOR | no |
| `el_capped.py` | the only ElevenLabs door for agents: TTS, STS, STT, sound, isolation, quota; v1.5: `music` (Eleven Music, instrumental), `plan` and `music --plan`, one take per voice for a walla; v1.6: a sung VOX cue of sounds.csv, `stt --stt-grain character`; cap per task, account reserve, ledger | SOUND, QC_INSPECTOR | yes, capped |
| `make_plate.py` | the ember plate TT-GFX-01 by code (numpy + ffmpeg): embers, gold dust, smoke, one amber flare; same seed, same file | Brain, DIRECTOR | no |
| `make_facts.py` | the public facts file `PROOF/HT1_FACTS.md`: every spoken line and card with its CE reference and fidelity flag, Hindi and English (B35) | Brain, DIRECTOR | no |
| `token_usage.py` | Claude Code tokens per day and model from the local transcripts, numbers only; `--csv media\token_log.csv` for `COSTS.md` (B36) | DIRECTOR (weekly), Brain | no |

## Proven here on 5 Dec [V]
- `check_kit.py`: verdict READY.
- `build_edit.py --selftest` on TR_06, TEASER (95.0 s incl. the disclaimer, -13.96 LUFS, true peak -1.50 dBTP), TZ_15 9:16 with burned Hindi subtitles, and a Telugu dub with stems.
- `qc_clip.py`: flags a 720p clip, a missing word ("किसे" heard as "किसको"), passes the built teaser.
- `el_capped.py quota`: read the account (no spend).
- `seam_check.py TEASER --selftest --write-trims`: 17 seams, pairs and page written; an approved trim builds cleanly; `build_edit.py --mode final` applies the scene grade and the film finish.
- `review_pack.py`: next → pack → pick → apply → status on synthetic takes (grid, gold frame on the pick, lineup, LOCK copies, REDO prompt files, bad lines refused); v1.2 `+attach` on synthetic takes (`next` and `pack` show it; rows wait for their needs).
- Craft v2 (5 Dec, night): `build_edit.py --selftest` on TEASER v2 (95.00 s incl. the disclaimer, -14.0 LUFS, `--rotate` 1080×1920), TRAILER v2 (174.29 s incl. the disclaimer, -14.0 LUFS, `--rotate` 1080×1920), the reels TZ_RK and TR_RW (9:16); 0 warnings; the flash, whip, wipe and ramp frames checked on frame strips. `check_kit.py` v1.1: READY, and it catches injected errors (a dip join, speed 0.5, speed on a dialogue row, a twin in a 16:9 cut, slow motion in a dialogue shot, a continued take without its source).
Not tested here: real Flow/Vids clips, real STS/STT/TTS calls (they spend), Windows paths (written for both).

## Proven here on 6 Dec, night [V]
- `build_edit.py` 1.5, TEASER draft with the real pack and synthetic clips (a third with sound, a third silent, a third missing): 95.00 s, -14.01 LUFS, true peak -1.50 dBTP, 35 pack files, 18 shake hits, 8 frames standing in with their camera moves; the five title aksharas land on the five hits; the letterbox stays still under the shake. Every bus checked for its length (the ambience bus had come out 0.35 s long before the anchor fix). TR_06 `--selftest`: 6.00 s, 0 missing.
- `el_capped.py` 1.5: 7 music takes, 4 plan-timed takes, 1 plan, 30 sound takes, 15 voice takes, STT of each [V ledger].
- `storyboard.py --vids TEASER --embed`: 25 shots, the Copy button, phone width.
- B68, `build_edit.py` 1.6, TEASER draft with the sung title: 95.00 s, -14.06 LUFS, 38 pack files, 17 shake hits; STT of the end: महाभारत 1:16.02-1:18.92, L10 from 1:19.20, L11 ends 1:29.80; the letters on the four hits (frames checked). TR_06 `--selftest`: 6.00 s, 0 missing; the selftest's four synthetic title hits read at 0.08, 1.03, 1.98, 2.74 s.

## Smoke test for the laptop
```
python tools\check_kit.py
python tools\build_edit.py TR_06 --selftest
python tools\build_edit.py TR_RW --selftest
python tools\qc_clip.py %TEMP%\ht1_selftest_media\TR_06_selftest.mp4 --build TR_06
python tools\el_capped.py quota
```
Expected: READY; a 6.00 s mp4 with a gold "महाभारत"; a 22.00 s 9:16 reel with flash and whip joins (20 s + the 2 s disclaimer); RUNTIME may FLAG because TR_06 has no edit_plan (cut-downs are checked against `cutdowns.csv` by eye); the characters left on the account.

## Craft v2 columns (build_edit.py v1.2)
`transition` cut | flash | whip | wipe | dissolve (the join into the row) · `speed` 1.2 or 1.0>2.2 (0.87-3.0) · `take` new | cont · `lcut` seconds · `over` a card id. `--rotate` also writes `<out>_rot9x16.mp4`. The reels TZ_RQ, TZ_RK and TR_RW are 9:16 by themselves and use the `<shot>V` twins; until a twin exists, the draft shows a slate for it.

## Grade and finish (build_edit.py)
`--grade auto` (default) applies the scene grade from `CINEMA_CRAFT/grades.csv` in draft and final, plus every trim marked `approved = yes` in `<media>/grade_trims.csv`. `--finish auto` adds the shared fine grain and vignette in the final only. `--grade off --finish none` gives the raw clips.

Loudness: two-pass loudnorm to -14 LUFS / -1.5 dBTP, then a gain trim until the EBU R128 meter (the one `qc_clip.py` uses) reads -14 ± 0.2; the report prints the trim.
