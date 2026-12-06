# TEASER_PREVIEW: the complete teaser now, frames first, then clips
id: HT1-TEASER-PREVIEW · version: 1.0 · date: 2026-12-06 · status: READY

The owner's order (6 Dec, night; B64-B67): give Arjuna his aura, bind Draupadī's hair in the hall, and show the complete teaser now, with every sound, so the owner can judge it while the laptop's week resets. The Brain made the sound (`<MB>\PACK`, B66). This page follows `TEASER_NOW.md` §3b (done: the storyboard the owner saw) and replaces its §4 (the animatic STOP) and, for the preview, `TEASER_AFTER_OK.md` §5-7. `TEASER_NOW.md` §0, §8 and §9 still hold, except STOP 3 (B67: the owner's message is the OK for Vids).

The laptop has about 5% of its week [owner, 6 Dec]. Frames cost no credits, so: the edits of §1-§2, one build from frames (§3), then Vids clips as the week allows (§4), rebuilding as they come. Stop cleanly when the week ends: §6.

## 0. Start
1. `TEASER_NOW.md` §0 (restore, pull, check_kit READY, memory: B64-B67 and the top CHANGELOG line).
2. **The pack (B66):** once the owner has put `MB_TEASER_PACK_2026-12-06.zip` on the laptop, extract it into `<MB>\` so that `<MB>\PACK\voice\L08.mp3` exists, then `git restore .` (the zip carries its own copy of the pack's README). `<MB>\PACK\PACK.csv` lists every file with its size and sha256. No pack yet: carry on; the build fills the gaps with silence and lists them.
3. `python tools\build_edit.py TR_06 --selftest` (a 6.00 s file, 0 missing). An error: STOP, send its last lines to the Brain.

## 1. Arjuna's aura (B64): two portraits only
1. `python tools\review_pack.py apply B01 PHASE1_VERDICTS\D8_B01.txt`, then `apply B09 PHASE1_VERDICTS\D8_B09.txt`.
2. `python tools\review_pack.py next --tier TEASER`: ARJ_D:portrait, then ARJ_H:portrait (it attaches the new ARJ_D). The prompt file exactly, 4 variants, self-pick (`PHASE1_SELF_PICK.md` plus the checks at the top of the D8 file), apply, `pack`.
3. Hard checks: youthful and radiant, a face of rare beauty, calm fearless eyes; clean-shaven with a thin moustache, never a beard; long glossy wavy black hair; ARJ_D a slim gold crown, white silk and pearls; ARJ_H the tall gold kirīṭa and gold armour. No grim stare: he is not a general.
4. Send the owner pack B01 as a glance (1 line, Hinglish; to change a pick, one line like `ARJ_D=C`). Do not wait.
5. Not now: their full-lengths and sheets (trailer). No stack attaches the old sheets (SHEET_STALE): `shots.csv` already says so.
6. After both LOCK: the new portraits into Flow Characters as ARJ_D and ARJ_H; rename the old ones `ARJ_D_OLD` and `ARJ_H_OLD` and never attach them.

## 2. Frames edited in place (B64, B65)
1. Copy (never move) into `media\frames\keep\`: F-TT-FLD-03, 04, 05, 07, 09, 11 and F-TT-HALL-06, 10, 11.
2. Order: FLD-05, FLD-07, FLD-09, FLD-03, FLD-11, HALL-11, HALL-06, HALL-10; FLD-04 last, only if the week allows (an extreme close-up of his hand: only the armguard changes).
3. Each in Flow image mode: attach `ref_stack_frame` from `shots.csv` exactly and in order (first the shot's own frame from `frames\keep\`, then the new ARJ_H or ARJ_D portrait; HALL-06 and HALL-10 attach only their own frame); paste `frame_prompt` exactly (it starts with the edit). 4 variants. Pick the one where only Arjuna, or only the hair, changed. Save it as `media\frames\F-TT-<shot>.png`; the old one stays in `keep\`.
4. Checks: Arjuna as in §1.3, and the pose, set, light, horses and other people as in the old frame. HALL-06: one long thick braid over her right shoulder, face and garment unchanged. HALL-10: the same braid with a few strands torn loose.
5. Two rounds with no pass: keep the old frame, note it, go on.

## 3. Build from frames (no credits)
`python tools\build_edit.py TEASER --mode draft --finish film --preset veryfast --out <MB>\media\TEASER_preview.mp4`
- A missing clip shows its frame with the shot's camera move; the pack gives every voice, sound, bed and music cue; a short shake on the hits; the title on its five hits. About 5-15 min [E].
- Read the first lines of `TEASER_preview.report.md`: about 95 s, about -14 LUFS, `audio pack: … (35 files used)`. A pack file missing: say which.
- Tell the owner in 1-2 lines (Hinglish), with the path: the whole teaser from frames, with full sound; clips follow. Not a STOP: go on with §4.

## 4. Clips on Vids, as the week allows
- **Order:** HALL-06, HALL-08, FLD-05, FLD-07, FLD-08, WAR-14, HALL-05, HALL-07, FLD-01, FLD-11, NGT-03, then the rest in teaser order. The first eleven carry the teaser; each later clip only replaces a moving frame.
- **Accounts:** W1 HALL, W2 FIELD and NGT-03, W3 WAR-14. 1080p, Omni 1.2, the shot's `sec`. The start image is the shot's frame as it stands now (§2, else `TEASER_NOW.md` §3b); `motion_prompt` from `shots.csv` exactly. One take each now; no QC sheet, one look: face, hands, no text.
- The ✦ mark or an "AI" badge in its fixed bottom-right place is allowed (B46): never crop or paint over it; note the shot.
- Save as `media\clips\<shot>.mp4`. After every 6 clips, and after the last, the §3 command again (same name); tell the owner in 1 line.
- **Plan B (the owner by hand):** `python tools\storyboard.py --vids TEASER --embed` writes `media\pages\VIDS_TEASER.html`: per shot the frame to upload, the account, the prompt with a Copy button, the save-as name. Make it before the week ends and give the owner its path. With the clips saved, the owner, or the DIRECTOR after the reset, runs the §3 command.

## 5. Voices
- OFF lines (L08-L11) and the walla come from the pack: final (B66).
- ON lines (L01-L07), `--on-voice auto` (the default): an STS file if there is one, else the clip's own sound, else the pack's temp TTS. The temp voice is the locked voice but the lips will not match; the clip's own voice matches the lips but is not the locked voice. A clip whose own voice is wrong for its character: rebuild with `--on-voice tts`.
- No ElevenLabs key on the laptop: not needed now. STS (agent 06) replaces the ON lines when the key is found.

## 6. When the week ends
Build once more (§3), make the Plan B page (§4), write `EXEC_REPORT_<date>.md` (frames edited or kept, clips made with their seconds, the account balances, marks seen), overwrite `<MB>\BRAIN\STATE.md`, and tell the owner the two paths: the mp4 and the page.

## 7. Answers to the DIRECTOR's report of 6 Dec
| Question | Answer |
|---|---|
| Bhīṣma's chariot in FLD-02 | fine as made; the two-wheeled ratha wording comes with the trailer |
| Arjuna's chariot side view; Kurukṣetra second view | with the trailer |
| ✦ or "AI" badge | allowed in its fixed bottom-right place (B46; check 1 already says so) |
| KRS_B for Kṛṣṇa | yes, while it is the locked face |
| Flow Characters | after the D8 LOCKs (§1.6) |
| HALL-07 | fine as it is |
| No ElevenLabs key | not needed now (§5) |
