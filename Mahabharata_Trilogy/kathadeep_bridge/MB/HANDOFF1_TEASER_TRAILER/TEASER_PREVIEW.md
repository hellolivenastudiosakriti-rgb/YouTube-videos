# TEASER_PREVIEW: the complete teaser now, frames first, then clips
id: HT1-TEASER-PREVIEW · version: 1.4 · date: 2026-12-07 · status: READY

The owner's order (6 Dec, night; B64-B67): give Arjuna his aura, bind Draupadī's hair in the hall, and show the complete teaser now, with every sound, so the owner can judge it while the laptop's week resets. The Brain made the sound (`<MB>\PACK`, B66). This page follows `TEASER_NOW.md` §3b (done: the storyboard the owner saw) and replaces its §4 (the animatic STOP) and, for the preview, `TEASER_AFTER_OK.md` §5-7. `TEASER_NOW.md` §0, §8 and §9 still hold, except STOP 3 (B67: the owner's message is the OK for Vids).

**6 Dec, later (B69, the owner):**
- The teaser ends on the Sanskrit question alone; its Hindi meaning is only in the subtitle.
- Draupadī's question is fiercer.
- A new beat: as Duḥśāsana pulls her garment, she cries "गोविंद!" (CE 5.58.21). It is shown only as his hand on the cloth and her face, fully covered.
- The Pāṇḍavas lost their ornaments at the dice and threw off their upper garments (CE 2.58.9-10, 2.61.39).

What this changes on the laptop: ARJ_D is made bare-headed (§1), three hall frames are edited and three are new (§2, §2b), there is a pack v2 (§0), and HALL-06 is made again (§4). The rest of this page is as before.

**7 Dec (B70, the owner): first `SCENE_TEASERS.md`.** Two scene teasers from the dice hall (TZ_PUKAR, TZ_PRASHN) come before the 90 s teaser. That page orders the hall work first and then sends you back here for the rest.

The laptop has about 5% of its week [owner, 6 Dec]. Frames cost no credits, so: the edits of §1-§2b, one build from frames (§3), then Vids clips as the week allows (§4), rebuilding as they come. Stop cleanly when the week ends: §6.

## 0. Start
1. `TEASER_NOW.md` §0 (restore, pull, check_kit READY, memory: B64-B69 and the top CHANGELOG line).
2. **The pack (B66; v2 B69; v3 B74):** use the newest zip the owner has put on the laptop: `MB_TEASER_PACK_2026-12-08_v4.zip` (v4, B81, adds the trailer's sound to v3: the owner's voice picks), else `MB_TEASER_PACK_2026-12-06_v2.zip`, else `MB_TEASER_PACK_2026-12-06.zip`. Extract it into `<MB>\`, overwriting every file, so that `<MB>\PACK\voice\L08.mp3` exists; then `git restore .`. `<MB>\PACK\PACK.csv` lists every file with its size and sha256. With v1 only, the build lists L12 and SFX_CLOTH_PULL as missing and plays silence there: go on. No pack at all: carry on; the build fills the gaps with silence and lists them.
3. **The owner's own listening files** `TEASER_ant_mahabharat.mp4` and `TEASER_awaaz_preview_v2.m4a` (wherever they lie) are previews for the owner's ears. Never use them in a build, never copy them into `PACK\`, never delete them.
4. `python tools\build_edit.py TR_06 --selftest` (a 6.00 s file, 0 missing). An error: STOP, send its last lines to the Brain.

## 1. Arjuna's aura (B64; bare-headed B69): two portraits only
1. `python tools\review_pack.py apply B01 PHASE1_VERDICTS\D8_B01.txt` (v1.1). If B01 was applied before, apply it again anyway: v1.1 starts a new round with the bare-headed prompt. Then `apply B09 PHASE1_VERDICTS\D8_B09.txt`.
2. `python tools\review_pack.py next --tier TEASER`: ARJ_D:portrait, then ARJ_H:portrait (it attaches the new ARJ_D). The prompt file exactly, 4 variants, self-pick (`PHASE1_SELF_PICK.md` plus the checks at the top of the D8 file), apply, `pack`.
3. Hard checks:
   - Youthful and radiant, a face of rare beauty, calm fearless eyes.
   - Clean-shaven with a thin moustache, never a beard; long glossy wavy black hair.
   - **ARJ_D:** bare-headed with his own hair; white silk with a gold border; no crown, no earrings, no necklace, no armlets, no jewellery at all (B69).
   - **ARJ_H:** the tall gold kirīṭa and gold armour.
   - No grim stare: he is not a general.
4. Send the owner pack B01 as a glance (1 line, Hinglish; to change a pick, one line like `ARJ_D=C`). Do not wait.
5. Not now: their full-lengths and sheets (trailer). No stack attaches the old sheets (SHEET_STALE): `shots.csv` already says so.
6. After both LOCK: the new portraits into Flow Characters as ARJ_D and ARJ_H. Rename the old ones `ARJ_D_OLD` and `ARJ_H_OLD`, including a crowned ARJ_D locked before B69, and never attach them.

## 2. Frames edited in place (B64, B65, B69)
1. **Back up the frames.** Copy (never move) into `media\frames\keep\`:
   - F-TT-FLD-03, 04, 05, 07, 09, 11;
   - F-TT-HALL-03, 06, 08, 10, 11.

   Copy a frame only if `keep\` does not have it yet: `keep\` must hold the frame from before any edit.
2. **Order:** FLD-05, FLD-07, FLD-09, FLD-03, FLD-11, HALL-11, HALL-03, HALL-08, HALL-06, HALL-10. FLD-04 goes last, only if the week allows: it is an extreme close-up of his hand, and only the armguard changes.
3. **Each frame,** in Flow image mode:
   - Attach `ref_stack_frame` from `shots.csv` exactly and in order: first the shot's own frame from `frames\keep\`, then the new ARJ_H or ARJ_D portrait where the stack names one. HALL-03, HALL-06, HALL-08 and HALL-10 attach only their own frame.
   - Paste `frame_prompt` exactly (it starts with the edit). Make 4 variants.
   - Pick the variant where only what the edit names has changed. Save it as `media\frames\F-TT-<shot>.png`; the old one stays in `keep\`.
4. **Checks.** In every frame, the pose, set, light, horses and other people stay as in the old frame. Per shot:
   - **Arjuna:** as in §1.3.
   - **HALL-03:** the king and the two brothers behind him are bare-headed, with no diadem, no pearls and no jewellery; his face, pose and white silk are unchanged.
   - **HALL-08:** the giant and the brothers behind him are bare-chested in their lower garments, their upper garments thrown down, with no crown and no jewellery. His red cloth band, face, clenched fists and the low angle are unchanged.
   - **HALL-11:** Arjuna has his new face and hair; all five are bare-headed with no jewellery; the other four faces are unchanged.
   - **HALL-06:** one long thick braid over her right shoulder; face and garment unchanged.
   - **HALL-10:** the same braid, with a few strands torn loose.
5. Two rounds with no pass: keep the old frame, note it, go on.

## 2b. Three new frames (B69), after HALL-10 and HALL-11 are saved
Their stacks use the new HALL-10 and HALL-11. In Flow image mode: attach `ref_stack_frame` exactly and in order, paste `frame_prompt` exactly, make 4 variants and pick one. Save it as `media\frames\F-TT-<shot>.png`; there is no `keep\` copy, because these frames are new.
1. **HALL-15**, the five after they threw off their upper garments. Attach only the new F-TT-HALL-11.
   - Check: the same five faces, places and framing as HALL-11. Each is bare-chested in his lower garment, his upper garment crumpled on the floor before him. All are bare-headed with no jewellery, heads bowed, the giant's fists on his knees. The twins look different.
2. **HALL-14**, the pull: an insert of the hand and the cloth.
   - Check: one right hand with five fingers, gold rings, the ruby armlet and the edge of a crimson sleeve, the fist closed on coarse unbleached cotton pulled taut.
   - No face, no body, no woman and no skin but his hand and forearm.
3. **HALL-16**, her cry "गोविंद!".
   - Check: Draupadī's locked face. The braid falls over her right shoulder with a few loose strands. Her eyes are shut, her face lifted and her lips parted.
   - **Dignity (`CANON_POLICY.md` §4.1):** she is fully covered, the garment over both shoulders down to her ankles, and both her hands hold it at her chest. No hand and no person touches her, and no shoulder is bare.
   - No Kṛṣṇa, no light from the sky, no flying cloth.
   - A variant that fails any of this is rejected, whatever else is good in it.
4. A refusal by the filter: soften the wording at most twice (`START_HERE.md`), never against the dignity rules. Still refused: build without that frame and note it.

## 3. Build from frames (no credits)
`python tools\build_edit.py TEASER --mode draft --finish film --preset veryfast --out <MB>\media\TEASER_preview.mp4`
- A missing clip shows its frame with the shot's camera move. The pack gives every voice, sound, bed and music cue. There is a short shake on the hits, and the title is sung, its letters on four hits (B68). This takes about 5-15 min [E].
- Read the first lines of `TEASER_preview.report.md`: about 95 s, about -14 LUFS, `audio pack: … files used`, and no pack file missing (with v1: only L12 and SFX_CLOTH_PULL; §0.2). Any other file missing: say which.
- Check the end of the teaser: L10 alone over the king's eyes and the cut on "संजय?"; its Hindi meaning only as the subtitle, never spoken (B69).
- Tell the owner in 1-2 lines (Hinglish), with the path: the whole teaser from frames, with full sound; clips follow. Not a STOP: go on with §4.

## 4. Clips on Vids, as the week allows
- **Old clips:** a clip of HALL-03, HALL-06, HALL-08 or HALL-11 made before B69 shows the old clothes or the old voice. Move it into `media\clips\old\` (never delete it), and remove that shot's row from `media\picks.csv` if it has one, so the build shows the new frame until the new clip is made.
- **Order:** HALL-06 (made again: its prompt is now fiercer), HALL-16, HALL-08, HALL-14, FLD-05, FLD-07, FLD-08, WAR-14, HALL-05, HALL-07, FLD-01, FLD-11, NGT-03, then the rest in teaser order. The first thirteen carry the teaser; each later clip only replaces a moving frame.
- **Accounts:** W1 HALL (HALL-14, 15 and 16 too), W2 FIELD and NGT-03, W3 WAR-14.
- **Settings:** 1080p, Omni 1.2, the shot's `sec`. The start image is the shot's frame as it stands now (§2, §2b, else `TEASER_NOW.md` §3b); paste `motion_prompt` from `shots.csv` exactly.
- **One take each** now. No QC sheet, one look: face, hands, no text.
  - HALL-16: both her hands stay on the garment, no hand reaches her, nothing appears in the sky, and the cry comes with her lips.
  - HALL-14: only the hand and the cloth; the cloth slides through the fist.
  - A take that breaks the dignity rules is never kept.
- **Marks:** the ✦ mark or an "AI" badge in its fixed bottom-right place is allowed (B46). Never crop or paint over it; note the shot.
- **HALL-14:** the yank is at 3 s in the clip. Add `TT-HALL-14,clips\TT-HALL-14.mp4,3.0` to `media\picks.csv` (first line `shot,file,in_s` if the file is new), so every edit starts the insert at the yank.
- **Rebuild:** save as `media\clips\<shot>.mp4`. After every 6 clips, and after the last, run the §3 command again (same name) and tell the owner in 1 line.
- **Plan B (the owner by hand):** `python tools\storyboard.py --vids TEASER --embed` writes `media\pages\VIDS_TEASER.html`: per shot the frame to upload, the account, the prompt with a Copy button and the save-as name. Make it before the week ends and give the owner its path. With the clips saved, the owner, or the DIRECTOR after the reset, runs the §3 command.

## 5. Voices
- OFF lines (L08-L10) and the walla come from the pack: final (B66). L11 is no longer in the teaser (B69).
- ON lines (L01-L07 and L12), `--on-voice auto` (the default): an STS file if there is one, else the clip's own sound, else the pack's temp TTS.
  - The temp voice is the locked voice, but the lips will not match. The clip's own voice matches the lips but is not the locked voice.
  - A clip whose own voice is wrong for its character, or too soft for L04 and L12: rebuild with `--on-voice tts`.
- No ElevenLabs key on the laptop: not needed now. STS (agent 06) replaces the ON lines when the key is found.

## 6. When the week ends
1. Build once more (§3) and make the Plan B page (§4).
2. Write `EXEC_REPORT_<date>.md`: frames edited or kept, new frames made, clips made with their seconds, the account balances and marks seen.
3. Overwrite `<MB>\BRAIN\STATE.md`.
4. Tell the owner the two paths: the mp4 and the page.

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
