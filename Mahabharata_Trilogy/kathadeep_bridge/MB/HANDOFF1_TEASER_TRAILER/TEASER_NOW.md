# TEASER_NOW: make the teaser now, start to finish
id: HT1-TEASER-NOW · version: 1.4 · date: 2026-12-06 · status: READY

The owner's order (5 Dec, night; B39, B41): the script is OK (G1 passed), the voices are picked, so make the teaser now. This page is the whole path for the DIRECTOR, in order. It replaces the earlier chat messages and the "next five actions" in `BRAIN_SEED/STATE.md`. The trailer waits. Where this page is silent, `START_HERE.md` and the files it names still hold.

The owner's flow: pick all the pictures → make the owner-face pictures → lock everything → frames → show the storyboard → generate on Vids.

## 0. Start (every session)
1. `cd <ROOT>\HT1`, then `git restore .`, then `git pull --ff-only`. Once the repo is private, Git asks for a GitHub sign-in. Sign in once, in the browser window, with the owner's GitHub; Git Credential Manager keeps it. Never put a token in chat or in a file.
2. `python tools\check_kit.py` must say READY. If not: STOP.
3. Memory: append to `<MB>\BRAIN\` the B lines of `BRAIN_SEED\DECISIONS.md` (B47 on) and the top lines of `BRAIN_SEED\CHANGELOG.md` that your copies lack. B01-B33 now sit unchanged in `DECISIONS_1.md`. Never overwrite your own lines. Read `STATE.md` and `LESSONS.md` before work.
4. `python tools\review_pack.py status`.

## 1. Pictures: the 63 TEASER rows of Phase 1
Wave 1 is made (53 rows, 212 images). The teaser needs 63 rows: 26 in wave 1, 22 in wave 2, 13 in wave 3, 2 in wave 4.
1. **Owner faces first.** `PHASE1_OWNER_FACES.md`, "DIRECTOR: once", steps 1-6: the photos are in the Flow project "HT1 references" (attach them from there; a copy into `media\owner_refs\`; never in a frame or clip), the five OF_ files, `next`, the new rounds. Round 1 of those rows needs no pick.
2. **Self-pick all of wave 1** by `PHASE1_SELF_PICK.md` (owner-face rows from the new round): verdict file, `apply`, `pack`, counts to the owner. Do not wait for an answer. A change from the owner is applied the same way.
3. **Waves 2-4, teaser rows only.** Loop `python tools\review_pack.py next --tier TEASER` → make the rounds → self-pick → `apply` → `pack`, until it lists nothing.
4. Add each LOCKED portrait, and each LOCKED sheet, to Flow Characters under its asset id (`PHASE1_REFERENCES.md` step 7).
5. **Phase 1 is closed for the teaser** when `next --tier TEASER` lists nothing and no FLAG row is open. No message from the Brain is needed for this. A FLAG row goes to the Brain through the owner; carry on with everything that does not need that asset. A FLAG the Brain answered with a `BF_` file is closed once its new round is judged, pass or fallback.
6. Send the owner the assets page, `python tools\storyboard.py --assets all --embed`. It is a glance: do not wait.
7. **The Brain's answers to the three FLAGs (6 Dec, B47-B49).** Apply all three now: `review_pack.py apply B07 PHASE1_VERDICTS\BF_B07.txt`, the same for `B19 … BF_B19.txt` and `B06 … BF_B06.txt`.
   - **X_KINGS round 3** (new prompt: draped silk, gold crowns, no turbans). Make it first: HALL-12 waits for it. No pass: make HALL-12, -04 and -10 without the X_KINGS plate, judge the kings' dress in the frame (check 4); no STOP.
   - **SHEET_SAH_D round 3** (the mole and the single earring follow the portrait). Judge the side against `portraits\SAH_D.png`: in a front view, the same side of the picture. No pass: HALL-11 without the sheet; no STOP. In your next report, say once which side of the picture the mole is on in that portrait.
   - **OBJ_LAMP_CLAY round 3** (an open clay diya): with the trailer rows, not now. NGT-03 no longer needs it (B49).
   - **Not for the teaser now:** SNJ_B full-length round 2, SHEET_SNJ_B, the lamp and NGT-02. They come back with the trailer rows.

## 2. Voices: locked by name, no ids anywhere
- LOCKED in `voices.csv`: VAI (narrator), KRISHNA, SHK_B, YUD_D, DRP_C, BHS_C, BHM_D, ARJ_H (B40), and DHR_C (B44: take 5, a Voice Design voice). `el_capped.py` v1.3 finds a LOCKED voice by its name in the account and keeps the id in memory only. A row in `voice_ids.local.csv` still wins.
- DHR_C runs on the model the owner heard (eleven_v3, from its `settings` cell): its OFF lines are sent as their `tts_v3` text, with the direction tags. Nothing to set by hand.
- If `el_capped.py` finds 0 or 2 voices for a name: STOP and send the name to the Brain.

## 3. Frames (Flow image mode, free)
- **26 frames:** the 25 teaser shots, plus the master F-TT-WAR-12 that WAR-14 needs. NGT-03 is made alone, without NGT-02 (B49): its stack is SHEET_DHR_C, DHR_C, LOC_DHR_CHAMBER.
- **Order** (`CINEMA_CRAFT/shot_design.csv`, make_order):
  - HALL: 12 (master), 13, 01, 02, 03, 04, 05, 11, 07, 10, 08;
  - ANTAHPURA: HALL-06 (master);
  - FIELD: 01 (master), 02, 10, 03, 04, 05, 06, 07, 08, 09, 11;
  - WAR-12, then WAR-14; NGT-03 alone.
- **Done (6 Dec):** 14 of 26 FRAME OK (HALL-06, FIELD 01-11, WAR-12, WAR-14). Left: the 11 HALL frames and NGT-03.
- **Each frame:** the shot's `frame_prompt` exactly, with its `ref_stack_frame` attached in order (`CINEMA_CRAFT/CONTINUITY_PROTOCOL.md`).
- **Pick it yourself:** the hard checks of `PHASE1_SELF_PICK.md`, the shot's `qc` and `continuity` cells, and screen direction as in the scene master. Two rounds with no pass: FLAG it for the Brain.
- **The ✦ mark (B46):** every Flow image carries Google's small corner mark. It is allowed on references and frames; never crop, blur or paint it over. A second mark copied from an attached image fails check 1: pick another take.
- **Glances, no STOP:** when the HALL frames are made, and again after FIELD, send the owner `storyboard.py --cut TEASER --embed` (1 line). Do not wait for an answer.
- **Files:** the pick as `media\frames\<frame_id>.png` (for example `F-TT-HALL-12.png`). Every variant and its prompt file stay in `media\frames\takes\`. Set the shot's status to FRAME OK.

## 4. Storyboard and animatic (STOP for the owner)
1. Install 07 editorial-post (Phase 3) and run its smoke test (`AGENTS/SPAWN_BRIEFS.md` §0).
2. `python tools\storyboard.py --cut TEASER --embed` → `media\pages\STORYBOARD_TEASER.html`: the cut in order, with time, frame, card, lines, music and joins.
3. Temp voices for L01-L11, one take each, about 530 characters. They are for the animatic only, never a draft or a final:
   `python tools\el_capped.py tts L01 --task S6-TEMP --cap 1000 --temp`, and the same for L02 … L11.
   For the OFF lines (L08-L11), also `python tools\el_capped.py stt <media>\voice_temp\L08.mp3 --task S6-TEMP`: it prints the speech length against the line's slot. LONGER: one more temp take; still LONGER: tell the Brain with the numbers (the animatic still goes ahead).
4. `python tools\build_edit.py TEASER --mode animatic` → the 90 s animatic mp4.
5. **STOP.** Send the owner the page and the mp4 (1-2 lines, Hinglish). No Vids second is spent before the owner's OK. A change comes back as a verdict per shot id.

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
7. A voice name with 0 or 2 matches; three takes of an OFF line LONGER than its slot.
8. The draft review (with the list of shots where a mark shows, B46), and the release.

## 10. Numbers [E]
| Pot | Teaser | This month |
|---|---|---|
| Vids | 34 s Day-0 + at most 542 s of clips (expect about 400 s) | 2,000 s (500 per account) |
| Flow credits | about 234 (Day-0 and GFX); frames are free | about 4,000 (1,000 per AI Pro account) [V plan terms] |
| ElevenLabs | about 530 (temp) + about 1,170 (L08-L11, 5 takes each) + STT about 2 a take + STS by audio length | about 195,300 characters left, resets 29 Dec [V 5 Dec] |

Target: the teaser about 20 Dec (`START_HERE.md`) [E].
