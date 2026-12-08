# SCENE_TEASERS: two teasers from Draupadī's scenes in the dice hall, first
id: HT1-SCENE-TEASERS · version: 1.1 · date: 2026-12-07 · status: READY

The owner's order (7 Dec; B70): people loved the teaser's sound. Make two teasers from Draupadī's scenes now, before the full teaser, so they can go out soon. The Brain made the cut and the sound; the DIRECTOR makes the pictures and builds.

| Edit | Name | Length | The story |
|---|---|---|---|
| `TZ_PUKAR` | "पुकार" | 27.3 s + 2 s disclaimer | The dice. He stakes her ("ऐसी पांचाली को दाँव पर लगाकर…"). The elders' "धिक्… धिक्…". "जितम्!" and the music stops dead. She stands alone, and the lament begins. The pull (a hand and the cloth only); the five stripped; her cry "गोविंदा!". A hard cut, 0.7 s of silence, the sung title, "भाग १ — जल्द". |
| `TZ_PRASHN` | "प्रश्न" | 38.9 s + 2 s disclaimer | The dice; "जितम्!". Her question in silence, fierce: a shout on "पहले तुमने किसे हारा था?", then "स्वयं को… या… मुझे?" slow and separate. Bhīṣma cannot answer, under the lament. The card "हर युद्ध एक प्रश्न से शुरू होता है।"; silence, then the boom. Bhīma's vow on the drums, the fist on the hit, the sung title, "भाग १ — जल्द". |

Every shot is a dice-hall shot that is already in the teaser, so all of them come from account W1. The rows are in `CUTDOWNS/cutdowns.csv`, and the music follows the teaser's own cues. Release: the owner decides when they go out (`RELEASE.md`); never upload them yourself.

## The path
Do these steps in this order, instead of the order in `TEASER_PREVIEW.md`. That page's rules and checks still hold, and the section numbers below are its sections.
1. **§0:** start, then the pack. Use the newest: **v4** (`MB_TEASER_PACK_2026-12-08_v4.zip`, B81, all of v3 plus the trailer's sound; v3 was B74: the owner's voice picks for L12, L06, L05 and Kṛṣṇa), else **v2** (`MB_TEASER_PACK_2026-12-06_v2.zip`). Only v2 and v3 have L12, the cloth pull, the new L04 and the new TZ-M2. With only v1: build anyway, tell the owner that the cry and the pull are silent, and ask for the v2 zip.
2. **§1:** ARJ_D only, because HALL-11 needs it. ARJ_H waits.
3. **§2:** the hall frames only, in this order: HALL-11, HALL-03, HALL-08, HALL-06, HALL-10. The FLD frames wait.
4. **§2b:** HALL-15, HALL-14, HALL-16, with every dignity check.
5. **Build both from frames** (no credits):
   ```
   python tools\build_edit.py TZ_PUKAR --mode draft --finish film --preset veryfast --out <MB>\media\TZ_PUKAR_preview.mp4
   python tools\build_edit.py TZ_PRASHN --mode draft --finish film --preset veryfast --out <MB>\media\TZ_PRASHN_preview.mp4
   ```
   - Each report should read 29.30 s and 40.90 s (with the 2 s disclaimer), about -14 LUFS, and `audio pack: … files used`, with no pack file missing.
   - Look at the end of TZ_PUKAR: after her cry, the dark title card stays silent for 0.7 s, then the letters come in on the four hits of the sung title (build_edit 1.7).
   - Tell the owner the two paths in 1-2 lines (Hinglish).
6. **Clips on W1,** in this order: HALL-06, HALL-16, HALL-14, HALL-08, HALL-05, HALL-07, HALL-10, HALL-15, HALL-03, HALL-04, HALL-01, HALL-13, HALL-11. Settings, the start image and the checks are as in §4, including the old-clips rule.
   - **HALL-14:** the yank is at 3 s in the clip. After saving it, add this row to `media\picks.csv` (if the file is new, its first line is `shot,file,in_s`):
     `TT-HALL-14,clips\TT-HALL-14.mp4,3.0`
   - After every 4 clips, run step 5 again (same names) and tell the owner in 1 line.
7. **Hand them over.** When both are built with their clips, or when the week ends, tell the owner the two mp4 paths. Then go on with `TEASER_PREVIEW.md` for the 90 s teaser: §1 ARJ_H, §2 the FLD frames, §3, then §4 for the clips still missing.

## Voices
- L04 (her question) and L12 (her cry) in pack v2 are temp takes in her locked voice, made with ElevenLabs v3 and direction tags, so they are fiercer than before (B69, B70). The lips will not match until STS.
- `--on-voice auto` uses a clip's own sound when it has one. If a clip's own voice is softer than the pack's L04 or L12, or is not her voice, build with `--on-voice tts`.
- Her cry is spoken "गोविंदा", the last vowel held as one calls to someone far away; the subtitle keeps "गोविंद!".
