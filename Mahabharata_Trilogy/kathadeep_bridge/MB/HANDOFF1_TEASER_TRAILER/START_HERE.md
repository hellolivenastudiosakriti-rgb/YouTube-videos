# START_HERE: Handoff 1, teaser "प्रश्न" and trailer "यदाश्रौषम्"
id: HT1-START · version: 1.0 · date: 2026-12-05 · status: READY

For the DIRECTOR (Claude Code on the owner's laptop). Everything needed to make the teaser (90 s), the trailer (2:51.5) and eight cut-downs is in this folder. Nothing has to be researched or invented. Where a file and this page disagree, the CSV wins; tell the owner.

## What is in the kit
| Need | File |
|---|---|
| The two cuts, row by row | `EDIT_TEASER/`, `EDIT_TRAILER/` (edit_plan, sound spotting, music, screenplay, subtitles, qc, README) |
| The shots, with final prompts | `SEQ_NIGHT`, `SEQ_HALL`, `SEQ_FIELD`, `SEQ_RISE`, `SEQ_EXILE`, `SEQ_WAR`, `SEQ_GFX` (shots.csv + 6 more files each) |
| Cast, objects, places | `assets.csv` (87 rows: portraits, 17 turnaround sheets, plates), `continuity.csv` |
| Camera, light, continuity | `CINEMA_CRAFT/`: camera and lighting libraries, scene DNA, shot design with reference stacks, `CONTINUITY_PROTOCOL.md`, `REALISM_PLAYBOOK.md` |
| Words | `lines.csv` (34 lines, CE source + flag), `cards.csv`, `lexicon.csv`, `voices.csv` |
| Sound and music | `sounds.csv` (51), music cues in `EDIT_*/music.csv` (11) |
| Tests and money | `DAY0_TESTS.md` + `.csv` (30 tests), `CAPACITY_T.md` |
| Rules | `CANON_POLICY`, `LOOK_BIBLE`, `SOUND_BIBLE`, `ACTION_BIBLE`, `QC_SPEC`, `BUILD_SPEC`, `RISK_REGISTER`, `RELEASE` |
| Crew and memory | `AGENTS/` (roster, your charter, 11 subagents), `BRAIN_SEED/` |
| Tools | `tools/` build_edit, el_capped, qc_clip, seam_check, storyboard, check_kit (README there) |
| Index | `MANIFEST.csv`; proof: `CHECK_REPORT.md`, `GATES_REPORT.md` |

## Laptop layout (create once)
```
D:\KathaDeep\MB\HANDOFF1_TEASER_TRAILER\   this folder, read-only except by check_kit.py
D:\KathaDeep\MB\media\                     clips\ frames\ voice\ stt\ sfx\ music\ plate\ pages\  picks.csv status.csv qc_log.csv
D:\KathaDeep\MB\media\voice_ids.local.csv  locked voices with ids: LOCAL ONLY, never committed, zipped or pasted
D:\KathaDeep\BRAIN\                        copy of BRAIN_SEED\ (shared memory)
D:\KathaDeep\.claude\agents\               copy of AGENTS\subagents\*.md (only these 11 files)
```
Name every file by id: a frame `frames\TT-HALL-06.png`, a take `clips\TT-HALL-06_t2.mp4`, the chosen take `clips\TT-HALL-06.mp4` (or a `picks.csv` row). Map downloads by the generator's title, never by order (MB2 §8).

## The first 10 actions, in order
1. **Install.** Copy the folders above. Copy `AGENTS\subagents\*.md` into `.claude\agents\`, start a new Claude Code session, run `/agents`: 11 agents listed. Copy `BRAIN_SEED\` to `D:\KathaDeep\BRAIN\`.
2. **Preflight (no spend).** `python tools\check_kit.py` → verdict READY. `python tools\build_edit.py TR_06 --selftest` → a 6 s file with a gold "महाभारत" (proves ffmpeg + Chrome). `python tools\el_capped.py quota` → characters left (proves the key file works; nothing is spent).
3. **Smoke tests.** Run the smoke test of each agent (`AGENTS/SPAWN_BRIEFS.md` §0), at most 2 at a time. Each must return its expected result; write the 11 results in the BRAIN diary. An agent that fails is not used until fixed.
4. **Gate G1, screenplay.** CANON_KEEPER signs the 16 lines flagged T (`lines.csv`). Publish `EDIT_TEASER/screenplay.md` and `EDIT_TRAILER/screenplay.md` as phone pages. The owner answers OK or gives notes by line id. STORY_DIALOGUE repairs, CANON_KEEPER re-signs.
5. **S3 portraits and plates (free, Flow image mode).** Order: Day-0 needs, then NIGHT, HALL, FIELD, RISE, EXILE, WAR (`SEQ_*/assets_needed.csv`). Use the `prompt` column of `assets.csv`, plain mid-grey background; variants say "same person as the attached X reference". Then the 17 turnaround sheets (`SHEET_*`, portrait and full length attached) and the location plates. KRISHNA: use the locked images, never regenerate, no sheet. Save pictures as `media\portraits\<id>.png` (sheets in `media\sheets\`, places and objects in `media\plates\`); `python tools\storyboard.py --assets char --embed` (then `sheet`, `place`, `object`) makes the approval page. Owner OK → status LOCKED in `BRAIN\ASSETS.csv`. Read `CINEMA_CRAFT/CONTINUITY_PROTOCOL.md` first.
6. **S4 voices.** SOUND runs auditions: three candidates per speaking character (`voices.csv`, own line), the owner picks by ear, the pick goes into `voice_ids.local.csv` (local). VAI and KRISHNA are already locked.
7. **Day-0 (DAY0_TESTS.md).** V1-V5 on Vids (W1, W3), the ember plate GFX-01, C1-C18 and the camera tests K1-K4 on Flow Omni 1.2, C1v/C5v/C10v on Vids. Write `EXEC_REPORT_<date>.md` with the numbers. The results switch routes (Vids or Flow for ON lines and for war), never the story.
8. **S5 frames + S6 animatic.** Frames for every main shot (free), scene by scene in `make_order` (`CINEMA_CRAFT/shot_design.csv`): the scene master first, then each frame with its `ref_stack_frame` attached in order. `python tools\storyboard.py --seq SEQ_HALL --embed` per unit → phone page → owner OK. Then `python tools\build_edit.py TEASER --mode animatic` (and TRAILER) with temp TTS of the OFF lines: the owner approves the timing before any clip spend.
9. **S7-S9 clips, voices, sound.** Production order (`SEQ_*/README.md`): GFX → NIGHT (W2) → HALL (W1) → FIELD (W2) → RISE (W3) → EXILE (W4) → WAR (W3, after Day-0). One sequence = one platform + one account. Every clip: `qc_clip.py --sheet` (only FLAGs are viewed by eye, plus every hero shot's last third). ON shots: `el_capped.py sts` → `stt` → `qc_clip.py --stt` (every word exact). OFF lines: `el_capped.py tts --takes 3`, the owner picks. Sounds: `el_capped.py sfx` (reuse the 26 from 30 Nov first). Music: the owner generates the 11 cues in Flow Music from `EDIT_*/music.csv`.
10. **S10-S12 build, review, release.** `build_edit.py TEASER --mode draft` → `seam_check.py TEASER --write-trims` (approve trims, rebuild) → owner review page → fixes by shot id → `--mode final --preset slow` → `qc_clip.py TEASER_final.mp4 --build TEASER` PASS → cut-downs (`CUTDOWNS/README.md`) → publish per `RELEASE.md`. Then the same for the trailer.

## Order of making (the teaser comes first)
| Step | Needs | Vids s [E] | Gate |
|---|---|---|---|
| Teaser | GFX, NGT-03, HALL-01…08, FLD-01…09 | about 480 | owner review → release |
| Trailer | the rest of NIGHT, HALL, RISE, EXILE, WAR | about 650 | owner review → release |
| ALT | Khāṇḍava, Virāṭa, NGT-01, EXL-13, WAR-07, WAR-13 | 154 | only if Day-0 and the quota allow |
Target [E]: teaser about 20 Dec, trailer end of December or early January (Vids quota resets on 1 Jan).

## Hard rules you must not bend (MB2 §2, owner decisions)
- No stills in a published cut (the animatic is a gate, never published). No picture-in-picture.
- Locked faces, costumes, objects and counts never change; a drifting take is retaken or spliced.
- Every frame is made with its reference stack and every clip starts from its approved frame (`CINEMA_CRAFT/CONTINUITY_PROTOCOL.md`). Never flip a take to fix screen direction.
- Draupadī: dignity rules in `CANON_POLICY.md` §4. No gore. No mockery.
- Never design a prompt to dodge a filter: soften at most twice, then use the shot's fallback (risk column).
- Zero purchases, no new accounts. Stop an account at an "unusual activity" warning.
- Keys, voice ids, e-mails and passwords never go into any file you share, publish or zip. Agents call ElevenLabs only through `tools\el_capped.py`.
- Sanskrit is always followed by its Hindi meaning in the same voice (L08→L09, L10→L11); a single word gets a subtitle (L01, L03).

## When to stop and ask the owner
A gate (G1 screenplay, portraits, voices, frames/animatic, draft review, release); a canon or faith question CANON_KEEPER or RED_TEAM escalates; any spend above `CAPACITY_T.md` by more than 20%; a shot that fails after its fallback; anything that would change a line, a locked look or the release date.
