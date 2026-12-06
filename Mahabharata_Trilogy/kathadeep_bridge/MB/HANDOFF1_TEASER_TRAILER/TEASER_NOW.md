# TEASER_NOW: make the teaser now, start to finish
id: HT1-TEASER-NOW · version: 1.6 · date: 2026-12-06 · status: READY

The owner's order (5 Dec, night; B39, B41): the script is OK (G1 passed), the voices are picked, so make the teaser now. This page is the whole path for the DIRECTOR, in order. It replaces the earlier chat messages and the "next five actions" in `BRAIN_SEED/STATE.md`. The trailer waits. Where this page is silent, `START_HERE.md` and the files it names still hold.

The owner's flow: pick all the pictures → make the owner-face pictures → lock everything → frames → show the storyboard → generate on Vids.

## 0. Start (every session)
1. `cd <ROOT>\HT1`, then `git restore .`, then `git pull --ff-only`. Once the repo is private, Git asks for a GitHub sign-in. Sign in once, in the browser window, with the owner's GitHub; Git Credential Manager keeps it. Never put a token in chat or in a file.
2. `python tools\check_kit.py` must say READY. If not: STOP.
3. Memory: append to `<MB>\BRAIN\` the B lines of `BRAIN_SEED\DECISIONS.md` (B47 on) and the top lines of `BRAIN_SEED\CHANGELOG.md` that your copies lack. B01-B33 now sit unchanged in `DECISIONS_1.md`. Never overwrite your own lines. Read `STATE.md` and `LESSONS.md` before work.
4. `python tools\review_pack.py status`.

## 1. Pictures: Phase 1 for the teaser (done, 6 Dec)
- 79 teaser rows LOCKED; 20 portraits in Flow Characters under their ids. A Flow Character holds one image, so sheets are attached as files.
- FLAG answers (B47-B50): X_KINGS LOCKED in round 3. SHEET_SAH_D failed round 3 and is not used: his LOCKED full-length takes its place in every stack (`SAH_D:full_length`). In his portrait the mole is on the right side of the picture. The lamp's round 3 (`BF_B06`) waits for the trailer.
- With the trailer rows, not now: X_KINGS second view, SNJ_B full-length round 2, SHEET_SNJ_B, the lamp, NGT-02.
- Any new round follows `PHASE1_SELF_PICK.md`. A FLAG goes to the Brain through the owner; carry on with everything that does not need that asset.

## 2. Voices: locked by name, no ids anywhere
- LOCKED in `voices.csv`: VAI (narrator), KRISHNA, SHK_B, YUD_D, DRP_C, BHS_C, BHM_D, ARJ_H (B40), and DHR_C (B44: take 5, a Voice Design voice). `el_capped.py` v1.3 finds a LOCKED voice by its name in the account and keeps the id in memory only. A row in `voice_ids.local.csv` still wins.
- DHR_C runs on the model the owner heard (eleven_v3, from its `settings` cell): its OFF lines are sent as their `tts_v3` text, with the direction tags. Nothing to set by hand.
- If `el_capped.py` finds 0 or 2 voices for a name: STOP and send the name to the Brain.
- **The key (B52: the DIRECTOR already has it):** test, no spend: `python tools\el_capped.py quota`. Characters left: done. "No key": check that the existing key file is there (KathaDeep `Tools\elevenlabs_key.txt`) with `Test-Path`, which prints only True or False; run `quota` again with `--key-file "<path>"`, and put the same `--key-file "<path>"` on every `el_capped.py` call (no setx, no restart). Never open, print, copy or move that file, never type a key into a command or a file, and keep the path out of every repo file. No key file, or HTTP 401: STOP, 1 line to the owner.

## 3. Frames (Flow image mode, free)
- **26 frames:** the 25 teaser shots, plus the master F-TT-WAR-12 that WAR-14 needs. NGT-03 is made alone, without NGT-02 (B49): its stack is SHEET_DHR_C, DHR_C, LOC_DHR_CHAMBER.
- **Order** (`CINEMA_CRAFT/shot_design.csv`, make_order):
  - HALL: 12 (master), 13, 01, 02, 03, 04, 05, 11, 07, 10, 08;
  - ANTAHPURA: HALL-06 (master);
  - FIELD: 01 (master), 02, 10, 03, 04, 05, 06, 07, 08, 09, 11;
  - WAR-12, then WAR-14; NGT-03 alone.
- **Done (6 Dec):** 25 of 26 FRAME OK. HALL-07, made without the missing F-TT-HALL-11, is accepted (an anchor that is not made yet is left out).
- **HALL-11 round 3 (B50):** the new prompt names both twins' hair, beard and silk; the stack has `SAH_D:full_length` (`portraits\SAH_D_full.png`) in place of his sheet. Judge the twins first. No pass: take the best take where the twins' hair clearly differs (one loose and wavy, one in a knot). None: HALL-11 stays a slate in the animatic and its takes go to the Brain (FLAG, no STOP).
- **Each frame:** the shot's `frame_prompt` exactly, with its `ref_stack_frame` attached in order (`CINEMA_CRAFT/CONTINUITY_PROTOCOL.md`).
- **Pick it yourself:** the hard checks of `PHASE1_SELF_PICK.md`, the shot's `qc` and `continuity` cells, and screen direction as in the scene master. Two rounds with no pass: FLAG it for the Brain.
- **The ✦ mark (B46):** every Flow image carries Google's small corner mark. It is allowed on references and frames; never crop, blur or paint it over. A second mark copied from an attached image fails check 1: pick another take.
- **Glances, no STOP:** when the HALL frames are made, and again after FIELD, send the owner `storyboard.py --cut TEASER --embed` (1 line). Do not wait for an answer.
- **Files:** the pick as `media\frames\<frame_id>.png` (for example `F-TT-HALL-12.png`). Every variant and its prompt file stay in `media\frames\takes\`. Set the shot's status to FRAME OK.

## 4. Storyboard and animatic (STOP for the owner)
1. **07 editorial-post (B52):** with full access, the DIRECTOR copies `AGENTS\subagents\07_editorial-post.md` into `.claude\agents\` itself (make the folder if needed). If Claude Code does not find the agent, the owner restarts Claude Code once (`claude --continue`). Still not a gate: until then run the scripts yourself.
2. `build_edit.py` 1.4 works with ffmpeg 9: first `python tools\build_edit.py TR_06 --selftest`, 07's smoke test (a 6.00 s file, 0 missing). Any error: STOP, send its last lines to the Brain.
3. The storyboard page is made and sent (`media\pages\STORYBOARD_TEASER.html`); remake it after HALL-11.
4. **No animatic v1 without voices while the key works (B52):** the owner sees one animatic, with temp voices. Only if the key fails: `python tools\build_edit.py TEASER --mode animatic` (the lines as subtitles, a missing frame as a slate) as a glance; do not wait.
5. **Temp voices** once the key works: `python tools\el_capped.py tts L01 --task S6-TEMP --cap 1000 --temp`, and the same for L02 … L11 (about 530 characters; for the animatic only). For L08-L11 also `el_capped.py stt <media>\voice_temp\L08.mp3 --task S6-TEMP`: LONGER means one more temp take; still LONGER, tell the Brain the numbers. Add `--key-file "<path>"` to each call if §2 needed it. Then the animatic: `python tools\build_edit.py TEASER --mode animatic` (it takes `voice_temp\` by itself).
6. **STOP** on the animatic with temp voices: send the owner the page and the mp4 (1-2 lines, Hinglish). No Vids second is spent before the owner's OK. A change comes back as a verdict per shot id.

## 5. Day-0: the teaser tests only (after the OK)
Install 06 sound and 08 qc-inspector (Phase 2); smoke tests first. Every test is a real teaser shot, so a take that passes is kept.

| Where | Tests | Spend [E] |
|---|---|---|
| Vids W1 | V1 HALL-01, V2 HALL-06, V3 HALL-07, V4 HALL-04 | 34 s |
| Flow Omni 1.2 | GFX-01 ember plate; C14 FLD-08, C15 FLD-04, C16 FLD-03, C18 FLD-01; K2 HALL-02, K5 WAR-14, K6 FLD-11, K7 FLD-01, K10 HALL-13 | 78 s, about 234 credits |

- Prompts, refs and pass conditions: `DAY0_TESTS.csv`. Read the seconds and credits before and after.
- **Marks (B46):** for every clip, note whether a mark shows (carried from the start frame, or the platform's own), where, how big, and whether the 2.39 bars cover it. One line per test in the EXEC_REPORT.
- Apply the table in `DAY0_TESTS.md` §4 yourself (the Brain wrote it). Write `EXEC_REPORT_<date>.md` in its §5 format and send it to the Brain. Wait only for a result the table does not cover.
- The other Day-0 tests (V5, C1-C13, C17, K1, K3, K4, K8, K9) wait for the trailer.

## 6. Clips on Vids
- **Accounts:** W1 HALL (256 s planned), W2 FIELD and NGT-03 (268 s), W3 WAR-14 (18 s). 1080p, Omni 1.2. The 542 s planned is sec × takes, an upper bound; expect about 400 s [E].
- **Each clip** starts from its approved frame, with the `motion_prompt` exactly. Submit a scene's shots together (Vids runs them side by side), then judge each take.
- **QC each take:** `python tools\qc_clip.py media\clips\<shot>_t<n>.mp4 --shot <shot> --sheet --log media\qc_log.csv`, and look at the sheet. Keep every take.
- **ON lines (L01-L07):** `el_capped.py sts <shot>` on the chosen take → `el_capped.py stt` on its wav → `qc_clip.py ... --stt media\stt\<shot>.json`. The words must match the line.
- **OFF lines:** L08-L11, `el_capped.py tts <line> --takes 5` (3 candidates and 2 retakes), then `el_capped.py stt` on each take. A take is a candidate only when the words match and stt says OK (speech within its slot); the owner picks among the candidates at the draft review (`QC_SPEC.md`). If three takes are LONGER: STOP, send the lengths to the Brain. The king's slots (B44): L10 5.6 s, L11 5.5 s; one L10 take already measured 5.58 s.
- **Sound:** reuse the 30 Nov sounds first (`sounds.csv`); new ones via `el_capped.py sfx`. Music: TZ-M1 to TZ-M4, made by the owner in Flow Music (`EDIT_TEASER/music.csv`).
- Install 10 production-office and 11 librarian (Phase 4); smoke tests first.

## 7. Build
1. `build_edit.py TEASER --mode draft`.
2. `seam_check.py TEASER --write-trims`: approve the trims, then rebuild.
3. The owner's review page (STOP). Fixes come back by shot id.
4. `--mode final --preset slow`, then `qc_clip.py TEASER_final.mp4 --build TEASER`.
5. Release by `RELEASE.md` (STOP for the owner's go).

## 8. Memory: how the crew learns (owner, 5 Dec: "brain ban jaye")
- **After every agent call:** 3 lines in `<MB>\BRAIN\DIARY.md` (done, learned, next).
- **Every mistake and its fix:** one line in `LESSONS.md`: `date · agent · lesson · fix`. Before a task, each agent reads the LESSONS lines with its name.
- **End of each stage:** overwrite `STATE.md` (at most 3 KB).
- **Once a day:** write `media\pages\BRAIN_DAILY_<date>.md` (at most 6 KB): today's new LESSONS lines, the last 15 DIARY lines and STATE. The owner sends it to the Brain. The Brain moves the lessons that hold into `BRAIN_SEED\LESSONS.md` and into that agent's own file (its "Learned" list, version up).
- **After a pull:** when an installed agent's file has a higher version in `AGENTS\subagents\`, replace the installed copy with it. This is the only overwrite allowed in `.claude\agents\`; note it in the diary.

## 9. STOP points
Tell the owner in 1-2 lines (Hinglish), with the path.
1. check_kit is not READY.
2. A FLAG row (Phase 1 or frames).
3. The storyboard and animatic: the owner's OK comes before any Vids second.
4. A Day-0 result the table does not cover; any spend above `CAPACITY_T.md` by more than 20%.
5. An "unusual activity" warning: stop that account.
6. A shot that fails after its fallback; a canon or faith question.
7. No key, or HTTP 401 (§2); a voice name with 0 or 2 matches; three takes of an OFF line LONGER than its slot.
8. The draft review (with the list of shots where a mark shows, B46), and the release.

## 10. Numbers [E]
| Pot | Teaser | This month |
|---|---|---|
| Vids | 34 s Day-0 + at most 542 s of clips (expect about 400 s) | 2,000 s (500 per account) |
| Flow credits | about 234 (Day-0 and GFX); frames are free | about 4,000 (1,000 per AI Pro account) [V plan terms] |
| ElevenLabs | about 530 (temp) + about 1,170 (L08-L11, 5 takes each) + STT about 2 a take + STS by audio length | about 195,300 characters left, resets 29 Dec [V 5 Dec] |

Target: the teaser about 20 Dec (`START_HERE.md`) [E].
