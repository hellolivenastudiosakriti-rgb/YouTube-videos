# START_HERE: Handoff 1, teaser "प्रश्न" and trailer "यदाश्रौषम्"
id: HT1-START · version: 1.9 · date: 2026-12-06 · status: READY

For the DIRECTOR (Claude Code on the owner's laptop). Everything needed to make the teaser (90 s), the trailer (2:49.3), eight cut-downs and three 9:16 reels is in this folder. Nothing has to be researched or invented. Where a file and this page disagree, the CSV wins; tell the owner.

## v1.1: how the owner runs this kit now (5 Dec, night)
- **Phase 1 comes first: references only.** Follow `PHASE1_REFERENCES.md` (134 prompts in `PHASE1_BATCHES.csv`, bookkeeping by `tools\review_pack.py`). No frame, clip, voice or credit is spent until the Brain writes "Phase 1 closed".
- **The Brain reviews; the laptop automates.** The Brain is the owner's cloud Claude session. Review packs reach it through the owner, and verdicts come back the same way. Where this kit names a judgement agent (canon-keeper, story-dialogue, prompt-smith, action-unit, look-design, red-team), read "the Brain".
- **Agents are installed per phase, never all at once** (`AGENTS/00_ROSTER.md` §v1.1). Phase 1 uses none. At most 2 run at a time, and they never talk to each other.
- **Your own effort level.** Opus at effort *high* is enough; the judging happens in the Brain.
- **The prologue stays untouched.** The kit lives in its own folder inside the owner's Mahabharat folder (layout below). The laptop never commits or pushes; it only pulls.

## v1.2: Craft v2 (5 Dec, night)
- **Phase 1 is unchanged.** The same 134 prompts in the same 20 batches (pinned): only the `tier` of NAK_D and SAH_D moved to TEASER and the `shots` counts grew. Carry on with the batch you are on.
- **New in the cut:** five join types (cut, flash, whip, wipe, dissolve; never a dip to black), hidden joins, slow motion at peaks, speed ramps, four inserts (HALL-13, FLD-10, FLD-11, WAR-14) and eight native 9:16 twins for three reels (`CINEMA_CRAFT/README.md` §2b). They need no new reference pictures.
- **Day-0 gains K5-K10** (44 s on Flow) before any of those shots is made (`DAY0_TESTS.md`).
- **Music is our own AI music:** Flow Music first; ElevenLabs Music by hand is the option; never another creator's track (`SOUND_BIBLE.md` §7).
- After `git pull`, run `python tools\check_kit.py` (v1.1): it must say READY.
- **Memory:** append the B lines of `BRAIN_SEED\DECISIONS.md` (B47 on; B01-B46 sit in `DECISIONS_1.md` and `DECISIONS_2.md`) and the top six lines of `BRAIN_SEED\CHANGELOG.md` that your `<MB>\BRAIN\` copies lack; never overwrite your own lines.
- **Owner faces (5 Dec, night):** follow `PHASE1_OWNER_FACES.md` once, before the next pick.
- **Picks (5 Dec, night; B33):** the DIRECTOR picks Phase 1 takes itself by `PHASE1_SELF_PICK.md` and tells the owner the counts. Keep every file for the proof (`PROOF/README.md`) and log costs (`COSTS.md`).

## v1.3: the teaser now (5 Dec, night; B39-B43)
- **Follow `TEASER_NOW.md` from its step 0.** G1 passed and the voices are locked by name. The teaser is made first and fast: teaser pictures, frames, storyboard and animatic (STOP for the owner), Day-0 teaser tests, clips on Vids, build. It replaces the earlier chat messages; the trailer waits.
- Flow credits are about 4,000 a month (1,000 per AI Pro account), not 10,000 (`COSTS.md`).
- v1.4 (B44-B45): all seven teaser voices are locked (Dhṛtarāṣṭra: take 5, eleven_v3); the teaser end is re-timed for his real voice; `el_capped.py` 1.3 checks each take's length.
- v1.5 (B46): Google's ✦ corner mark is allowed on references and frames, never edited out (`PHASE1_SELF_PICK.md` 1.1).
- v1.6-1.7 (B47-B51): FLAG answers in `PHASE1_VERDICTS\BF_*.txt`; 26 teaser frames (NGT-03 alone); build_edit 1.4 runs on ffmpeg 9.

## What is in the kit
| Need | File |
|---|---|
| The two cuts, row by row | `EDIT_TEASER/`, `EDIT_TRAILER/` (edit_plan, sound spotting, music, screenplay, subtitles, qc, README) |
| The shots, with final prompts | `SEQ_NIGHT`, `SEQ_HALL`, `SEQ_FIELD`, `SEQ_RISE`, `SEQ_EXILE`, `SEQ_WAR`, `SEQ_GFX` (shots.csv + 6 more files each) |
| Cast, objects, places | `assets.csv` (87 rows: portraits, 17 turnaround sheets, plates), `continuity.csv` |
| Camera, light, continuity | `CINEMA_CRAFT/`: camera and lighting libraries, scene DNA, shot design with reference stacks, `CONTINUITY_PROTOCOL.md`, `REALISM_PLAYBOOK.md` |
| Words | `lines.csv` (34 lines, CE source + flag), `cards.csv`, `lexicon.csv`, `voices.csv` |
| Sound and music | `sounds.csv` (52), music cues in `EDIT_*/music.csv` (11) |
| Tests and money | `DAY0_TESTS.md` + `.csv` (36 tests), `CAPACITY_T.md` |
| Rules | `CANON_POLICY`, `LOOK_BIBLE`, `SOUND_BIBLE`, `ACTION_BIBLE`, `QC_SPEC`, `BUILD_SPEC`, `RISK_REGISTER`, `RELEASE` |
| Crew and memory | `AGENTS/` (roster, your charter, 11 subagents), `BRAIN_SEED/` |
| Tools | `tools/` build_edit, el_capped, qc_clip, seam_check, storyboard, check_kit (README there) |
| Index | `MANIFEST.csv`; proof: `CHECK_REPORT.md`, `GATES_REPORT.md` |

## Laptop layout (v1.1; create once)
`<ROOT>` is the owner's Mahabharat folder, the one the Claude Code session opens. The prologue lives there: never move, change or delete anything already in it.
```
<ROOT>\HT1\                                  sparse git clone of the kit's branch: update with `git restore .` then `git pull --ff-only`; never commit or push
<ROOT>\HT1\Mahabharata_Trilogy\kathadeep_bridge\MB\HANDOFF1_TEASER_TRAILER\   this folder (KIT), read-only except by check_kit.py
<MB>\media\        refs\ review\ portraits\ sheets\ plates\ frames\ clips\ voice\ stt\ sfx\ music\ pages\  picks.csv status.csv qc_log.csv
<MB>\media\voice_ids.local.csv               locked voices with ids: LOCAL ONLY, never committed, zipped or pasted
<MB>\BRAIN\                                  copy of BRAIN_SEED\ (shared memory)
<ROOT>\.claude\agents\                       only the agents of the current phase (none in Phase 1); never overwrite a file already there
```
`<MB>` = `<ROOT>\HT1\Mahabharata_Trilogy\kathadeep_bridge\MB`. `media\` and `BRAIN\` are git-ignored, so `git pull` never touches them. The tools find `media\` next to the kit by default.
Name every file by id: a frame `frames\TT-HALL-06.png`, a take `clips\TT-HALL-06_t2.mp4`, the chosen take `clips\TT-HALL-06.mp4` (or a `picks.csv` row). Map downloads by the generator's title, never by order (MB2 §8).

## The first 10 actions, in order
1. **Install.** Make the layout above and copy `BRAIN_SEED\` to `<MB>\BRAIN\`. Install no agents now (v1.1): each phase installs only its own agents (`AGENTS/00_ROSTER.md` §v1.1).
2. **Preflight (no spend).** `python tools\check_kit.py` → verdict READY. `python tools\build_edit.py TR_06 --selftest` → a 6 s file with a gold "महाभारत" (proves ffmpeg + Chrome). `python tools\el_capped.py quota` → characters left (proves the key file works; nothing is spent).
3. **Smoke tests (v1.1: per agent, at its first install).** When a phase installs an agent, run its smoke test (`AGENTS/SPAWN_BRIEFS.md` §0) before its first real task and write the result in the BRAIN diary. An agent that fails is not used until it is fixed.
4. **Gate G1, screenplay (v1.1: the Brain does the punch-up and the canon pass; the owner says OK).** CANON_KEEPER signs the 16 lines flagged T (`lines.csv`). Publish `EDIT_TEASER/screenplay.md` and `EDIT_TRAILER/screenplay.md` as phone pages. The owner answers OK or gives notes by line id. STORY_DIALOGUE repairs, CANON_KEEPER re-signs.
5. **S3 portraits and plates (free, Flow image mode). v1.1: this is Phase 1; follow `PHASE1_REFERENCES.md`, which replaces the rest of this step.** Order: Day-0 needs, then NIGHT, HALL, FIELD, RISE, EXILE, WAR (`SEQ_*/assets_needed.csv`). Use the `prompt` column of `assets.csv`, plain mid-grey background; variants say "same person as the attached X reference". Then the 17 turnaround sheets (`SHEET_*`, portrait and full length attached) and the location plates. KRISHNA: use the locked images, never regenerate, no sheet. Save pictures as `media\portraits\<id>.png` (sheets in `media\sheets\`, places and objects in `media\plates\`); `python tools\storyboard.py --assets char --embed` (then `sheet`, `place`, `object`) makes the approval page. Owner OK → status LOCKED in `BRAIN\ASSETS.csv`. Read `CINEMA_CRAFT/CONTINUITY_PROTOCOL.md` first.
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
- Sanskrit is followed by its Hindi meaning in the same voice (L08→L09); in the teasers L10 ends the film alone, its meaning only in the subtitle (B69, the owner); a single word gets a subtitle (L01, L03).

## When to stop and ask the owner
A gate (G1 screenplay, portraits, voices, frames/animatic, draft review, release); a canon or faith question CANON_KEEPER or RED_TEAM escalates; any spend above `CAPACITY_T.md` by more than 20%; a shot that fails after its fallback; anything that would change a line, a locked look or the release date.
