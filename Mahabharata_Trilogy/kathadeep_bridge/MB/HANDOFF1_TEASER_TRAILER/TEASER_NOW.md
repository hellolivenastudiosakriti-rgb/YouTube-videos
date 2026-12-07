# TEASER_NOW: make the teaser now, start to finish
id: HT1-TEASER-NOW · version: 2.1 · date: 2026-12-07 · status: READY

The owner's order (5 Dec; B39, B41): the script is OK (G1), the voices are picked: make the teaser now. This page is the DIRECTOR's whole path, in order; it replaces earlier chat messages and STATE's "next five actions". The trailer waits. Where this page is silent, `START_HERE.md` holds.

**6 Dec, night (B53-B58):** new faces for Draupadī and Arjuna, Arjuna's chariot fixed, scene 30 is the Māhendra arrow, the elders sit on thrones.
**6 Dec, late night (B59-B63): the Grand Look** (`CINEMA_CRAFT/GRAND_LOOK.md`): Bhīṣma's chariot, the hosts, the plain, the dice hall and both chambers made again (§1b), then every teaser frame except FLD-08 (§3b). Run §0, §1a, §1b, §3b and §4 in one go, up to the animatic STOP; nothing on the way waits for the owner.
**6 Dec, last (B64-B67): go on with `TEASER_PREVIEW.md`**: Arjuna's aura, Draupadī's braid, the Brain's sound pack, the whole teaser from frames, then clips. It replaces §4 and STOP 3.
**6 Dec, later (B69): `TEASER_PREVIEW.md` v1.2**: no spoken Hindi after the last Sanskrit line, Draupadī's question fiercer, her cry "गोविंद!" as the garment is pulled (a hand and the cloth only), the Pāṇḍavas bare-headed with no jewellery after the dice; pack v2.
**7 Dec (B70): `SCENE_TEASERS.md` first**: two scene teasers from the dice hall, "पुकार" (her cry) and "प्रश्न" (her question), built before the 90 s teaser; then back to `TEASER_PREVIEW.md`.

## 0. Start (every session)
1. `cd <ROOT>\HT1`, `git restore .`, `git pull --ff-only`. Once the repo is private, Git asks once for a GitHub sign-in in the browser (the owner's GitHub; Git Credential Manager keeps it). Never a token in chat or in a file.
2. `python tools\check_kit.py` must say READY. If not: STOP.
3. Memory: append to `<MB>\BRAIN\` the B lines of `BRAIN_SEED\DECISIONS.md` (B47 on) and the top lines of `BRAIN_SEED\CHANGELOG.md` that your copies lack (B01-B46 sit unchanged in `DECISIONS_1.md` and `DECISIONS_2.md`). Never overwrite your own lines. Read `STATE.md` and `LESSONS.md` first.
4. `python tools\review_pack.py status`.

## 1. Pictures: Phase 1 for the teaser
- Done 6 Dec: 79 teaser rows LOCKED; 20 portraits in Flow Characters under their ids (one image each, so sheets are attached as files). X_KINGS LOCKED (B47). SHEET_SAH_D is not used: `SAH_D:full_length` stands in every stack (B50); his mole is on the right side of the picture.
- With the trailer, not now: X_KINGS second view, SNJ_B full-length and sheet, the lamp (`BF_B06`), NGT-02, and ARJ_C, ARJ_E, ARJ_G, DRP_A, DRP_B made again from the new faces (B58).
- Every new round follows `PHASE1_SELF_PICK.md`. A FLAG goes to the Brain through the owner; carry on with everything that does not need that asset.

### 1a. The owner's notes of 6 Dec (B53-B55)
1. **Photo 11:** in the Flow project, the owner's favourite of 29 Nov, 01:31 PM (Draupadī). Save it unedited as `media\owner_refs\DRP_C_2.png`. Not found: 1 line to the owner; DRP_C waits, the rest goes on.
2. Copy (never move) `media\frames\F-TT-FLD-08.png` and `F-TT-FLD-09.png` into `media\frames\keep\`: the chariot's reference.
3. Apply each file once: `python tools\review_pack.py apply <B> PHASE1_VERDICTS\D6_<B>.txt` for B01, B04, B09, B13, B16, B18 and B20.
4. `python tools\review_pack.py next --tier TEASER`: first B01 (ARJ_D, DRP_C) and B04 (the chariot); the rest appear as their needs LOCK. Each round as usual (the prompt file exactly, attachments in order, 4 variants), self-pick, apply, `pack`. Hard checks: DRP_C has the face and skin of photo 11, one plain garment, blue-black hair loose; ARJ_D and ARJ_H are clean-shaven with a thin moustache, never a beard; the chariot has the body, carving, colours and ape banner of the kept frames, four white horses, nobody on it.
5. Send the owner pack B01 as a glance (1 line: the new Arjuna and Draupadī; to change a pick, one line like `ARJ_D=C`). Do not wait: make the Draupadī chain and the chariot's side view, then HALL-06 and WAR-14 (§3a), and compare FLD-06's chariot with the new plate.
6. Before the Arjuna chain (ARJ_D full-length, ARJ_H, the two sheets): a pick from the owner is applied as `LOCK ARJ_D:portrait=<letter>`; an image of their own: FLAG to the Brain, and finish everything without Arjuna.
7. Once ARJ_D, ARJ_H and DRP_C are LOCKED: put the new portraits in their Flow Characters; rename the old ones `<id>_OLD` and never attach them.

### 1b. The Grand Look plates (B59-B62)
1. Apply each file once: `python tools\review_pack.py apply <B> PHASE1_VERDICTS\D7_<B>.txt` for B04, B05, B06, B07, B08, B13, B14 and B15 (their DAY0 and TRAILER rows wait for their tier).
2. `next --tier TEASER` lists them with the D6 rows: Bhīṣma's chariot (B04), five plates (B07), then their second views (B14). Usual rounds and self-pick. Hard checks: the chariot has its charioteer in the low front box holding the reins, an empty higher platform behind, a silver body, a white parasol, a golden palm emblem with five stars, four white horses; the plain and the host fill the frame to the horizon and the right-hand army is larger; the dice hall shows endless golden pillars and crystal arches; soldiers wear cloth head-wraps (a Greek or Roman helmet fails check 4).

## 2. Voices: locked by name, no ids anywhere
- LOCKED in `voices.csv`: VAI (narrator), KRISHNA, SHK_B, YUD_D, DRP_C, BHS_C, BHM_D, ARJ_H (B40), DHR_C (B44: take 5, Voice Design). `el_capped.py` finds a LOCKED voice by its name and keeps the id in memory only; a row in `voice_ids.local.csv` still wins. 0 or 2 voices for a name: STOP, send the name to the Brain.
- DHR_C runs on eleven_v3 (its `settings` cell): his OFF lines go as their `tts_v3` text with the direction tags. Nothing to set by hand.
- **The key (B52: the DIRECTOR already has it):** test, no spend: `python tools\el_capped.py quota`. Characters left: done. "No key": check that the existing key file is there (KathaDeep `Tools\elevenlabs_key.txt`) with `Test-Path`, which prints only True or False; run `quota` again with `--key-file "<path>"`, and put the same `--key-file "<path>"` on every `el_capped.py` call (no setx, no restart). Never open, print, copy or move that file, never type a key into a command or a file, and keep the path out of every repo file. No key file, or HTTP 401: STOP, 1 line to the owner.

## 3. Frames (Flow image mode, free)
- **25 frames:** the teaser shots. WAR-14 (B56) and NGT-03 (B49) are made alone; F-TT-WAR-12 is not needed for the teaser.
- **Order** (`CINEMA_CRAFT/shot_design.csv`, make_order): HALL 12 (master), 13, 01, 02, 03, 07, 04, 05, 11, 10, 08 (HALL-07 before HALL-04, B57); ANTAHPURA: HALL-06; FIELD 01 (master), 02, 10, 03, 04, 05, 06, 07, 08, 09, 11; WAR-14 alone; NGT-03 alone.
- **Each frame:** the shot's `frame_prompt` exactly, with its `ref_stack_frame` attached in order (`CINEMA_CRAFT/CONTINUITY_PROTOCOL.md`). An anchor that is not made yet is left out.
- **Pick it yourself:** the hard checks of `PHASE1_SELF_PICK.md`, the shot's `qc` and `continuity` cells, screen direction as in the scene master. Two rounds with no pass: FLAG for the Brain.
- **HALL-11 (B50):** the prompt names both twins' hair, beard and silk; `SAH_D:full_length` stands for his sheet. Judge the twins first. No pass: the best take where their hair clearly differs (one loose and wavy, one in a knot). None: a slate in the animatic, its takes to the Brain (FLAG, no STOP).
- **The ✦ mark (B46):** allowed on references and frames; never crop, blur or paint it over. A second mark copied from an attached image fails check 1: pick another take.
- **Glances, no STOP:** after the HALL frames and again after FIELD, send the owner `storyboard.py --cut TEASER --embed` (1 line). Do not wait.
- **Files:** the pick as `media\frames\<frame_id>.png` (e.g. `F-TT-HALL-12.png`); every variant and its prompt file stay in `media\frames\takes\`. Set the shot's status to FRAME OK.

### 3b. Every teaser frame made again in the Grand Look (B63)
Copy (never move) `media\frames\F-TT-HALL-07.png` into `media\frames\keep\` first. Then, in the §3 order, set each frame to REDO in `media\status.csv` and make it again once the plates it needs are LOCKED (D6, D7). Prompts and stacks only from `shots.csv` and `shot_design.csv`, never from an old prompt file.
- **All 25 except FLD-08** (scene 27, the owner's thousand suns, kept as it is).
- **HALL-07** (scenes 12, 14, the owner's favourite): its stack starts with its own old frame, `frames\keep\F-TT-HALL-07.png`; the prompt keeps his pose and face and changes only the hall around him.
- Checks beyond §3: FLD-01 both hosts edge to edge to the horizon, the left one in a thunderbolt shape with three prongs (two rounds with no shape: the best take with the scale right, noted); FLD-02 the charioteer in front with the reins, Bhīṣma behind him under the white parasol, the palm banner with five stars; HALL-04 and HALL-10 every elder and king on his own seat, nobody on steps, Bhīṣma nearest the centre, then Droṇa, then Vidura; WAR-14 one blazing arrow, then a sunburst of many, no figure in the sky, dusk; every FIELD chariot matches its plate; every HALL frame matches HALL-12.

## 4. Storyboard and animatic (STOP for the owner)
1. **07 editorial-post (B52):** copy `AGENTS\subagents\07_editorial-post.md` into `.claude\agents\` (make the folder if needed). If Claude Code does not find it, the owner restarts once (`claude --continue`). Not a gate: until then run the scripts yourself.
2. `python tools\build_edit.py TR_06 --selftest` (ffmpeg 9; a 6.00 s file, 0 missing). Any error: STOP, send its last lines to the Brain.
3. After §3b: `python tools\storyboard.py --cut TEASER --embed` (`media\pages\STORYBOARD_TEASER.html`).
4. **Temp voices**, if `media\voice_temp\` lacks them (B52: no animatic without voices while the key works): `python tools\el_capped.py tts L01 --task S6-TEMP --cap 1000 --temp`, the same for L02 … L11 (about 530 characters). For L08-L11 also `el_capped.py stt <media>\voice_temp\L08.mp3 --task S6-TEMP`: LONGER means one more temp take; still LONGER, send the Brain the numbers. Add `--key-file "<path>"` if §2 needed it. Only if the key fails: the animatic without voices (lines as subtitles), as a glance.
5. `python tools\build_edit.py TEASER --mode animatic` (it takes `voice_temp\` by itself; a missing frame is a slate).
6. **STOP:** send the owner the page and the mp4 (1-2 lines, Hinglish), saying that every scene except 27 is new, in the Grand Look. No Vids second before the owner's OK. A change comes back as a verdict per shot id.

## 5-7. After the owner's OK: Day-0, clips on Vids, build
In `TEASER_AFTER_OK.md`; for the preview, `TEASER_PREVIEW.md` §3-§6 (B67).

## 8. Memory: how the crew learns (owner, 5 Dec: "brain ban jaye")
- **After every agent call:** 3 lines in `<MB>\BRAIN\DIARY.md` (done, learned, next).
- **Every mistake and its fix:** one line in `LESSONS.md`: `date · agent · lesson · fix`. Each agent reads the LESSONS lines with its name before a task.
- **End of each stage:** overwrite `STATE.md` (at most 3 KB).
- **Once a day:** `media\pages\BRAIN_DAILY_<date>.md` (at most 6 KB): today's new LESSONS lines, the last 15 DIARY lines and STATE. The owner sends it to the Brain, who moves the lessons that hold into `BRAIN_SEED\LESSONS.md` and into that agent's file.
- **After a pull:** an installed agent with a higher version in `AGENTS\subagents\` replaces the installed copy (the only overwrite allowed in `.claude\agents\`; note it in the diary).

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
