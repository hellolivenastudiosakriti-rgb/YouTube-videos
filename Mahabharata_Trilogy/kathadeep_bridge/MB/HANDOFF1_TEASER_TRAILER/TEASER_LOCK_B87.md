# TEASER LOCK · B87
id: HT1-TEASER-LOCK-B87 · version: 1.0 · date: 2026-12-09 · status: READY

Owner, 9 Dec: remake Duhshasana's look with new prompts; look at every teaser character together and lock them at once; finish the teaser first, then the trailer.
This file replaces jobs 1-6 of `TEASER_FIX_B86.md` in the order below. Job 0 and job 7 of B86 are done (LAPTOP_LOG).
One agent at a time; each agent updates its memory file and leaves.

## 0. Answers to the B86 FLAGs
- **Flow has no file input.** Right: the browser cannot drive the native upload dialog. The owner does one upload (step 2), then every edit picks from that project.
- **Same-named old frames.** Step 1 copies them under unique names first, so the picker shows one file per name.
- **57 Flow credits [V].** Frames and edits in Flow's image mode are believed free [E]; Vids clips draw on the Vids quota. Check the balance after the first image edit and write it in LAPTOP_LOG. If an image edit costs credits, stop and FLAG before the second one.
- **Jobs 2 and 3** (FLD-08 and WAR-14): the owner images already sit in the Flow project "Gemini Characters"; work there.

## 1. Upload folder (DIRECTOR, no credits)
Make `media\upload_b87\` and copy into it, renamed with the prefix `B87_`, exactly these files:
`F-TT-FLD-03`, `F-TT-FLD-04`, `F-TT-FLD-05`, `F-TT-FLD-07`, `F-TT-FLD-09`, `F-TT-FLD-11`, `F-TT-HALL-14B` (the current picked frames),
`KRISHNA_SHYAMA`, the locked `ARJ_H` portrait, the `OBJ_CHARIOT_ARJUNA` plate.
Then ask the owner (one message): "Flow → project 'Gemini Characters' → upload → select all files in `media\upload_b87\` → open." One dialog, one time.

## 2. Duhshasana, new look (Chitrasena, then Sanjaya)
The B82 face (lean, thin moustache, green silk) is retired. Make the new look in Flow image mode, 16:9:
- **A (the Brain's pick):** the `prompt` of DSH_C in `assets.csv`: heavy-set, bull-necked, same family face as Duryodhana, a thin scar through the left eyebrow, curled moustache and short coarse beard, emerald diadem, bottle-green upper cloth over maroon. 4 takes.
- **B (option):** the same prompt with the costume part (from "a hammered antique-gold diadem" to the end of the ornaments) replaced by:
  "a plain hammered bronze circlet on his brow, a fitted breastplate of hammered antique bronze plates with worn gold rivets over black raw silk, a black hand-woven silk lower garment with a dull gold border, broad bronze armlets and heavy bronze rings on thick fingers". 2 takes.
Sanjaya checks: one face, no text, no modern objects, no Roman look, the scar through the LEFT eyebrow (the side as seen in the picture is what later frames follow).
Do not make the full-length yet: it follows the owner's lock.

## 3. The lock sheet (Shuka builds, no credits)
One local image `media\review\TEASER_LOCK_B87.jpg` (and a phone-size copy), a grid of the portrait each frame was made from, with its id under it:
SHK_B, YUD_D, BHM_D, ARJ_D, NAK_D, SAH_D, DRP_C, BHS_C, DRO_C, VID_B, DHR_C (the hall and the night),
BHS_D, ARJ_H, KRISHNA (the field),
and the six DSH_C takes (A1-A4, B1-B2).
Use the picture actually used in the frames (the picked take, or the owner's photo); if a character has none, a grey box with "NONE".
Send the sheet to the owner with one question: "Each id: LOCK, or REMAKE + what to change. Duhshasana: which take (A1-B2)?"
Write the answers in LAPTOP_LOG, word for word.

## 4. After the owner's answers (one job at a time)
1. Every REMAKE: one portrait from its `assets.csv` prompt plus the owner's note; back to the owner; 3 tries, then FLAG (3-strike).
2. Duhshasana's pick: the full-length from DSH_C `prompt_full` with the picked portrait attached.
3. The B86 jobs, now from the uploaded files:
   - Krishna edits FLD-03, FLD-05, FLD-09 (`EDIT_OWN`, `_KRS_EDIT`).
   - FLD-08 from FAV_COSMIC: the four edits of B86 §2.
   - WAR-14 from FAV_ARROW: B86 §3.
   - Arjuna, one face, on FLD-07 and FLD-11 (and FLD-04 only if Sanjaya finds it differs).
   - **New:** HALL-14B frame edit, his new look (`EDIT_OWN`, `_DSH_EDIT`: only the man changes, his hands only on the cloth).
   - HALL-08B: a new frame from its row (the new DSH_LOOK words), anchored on the edited 14B.
4. Clips (Vids, 1080p, the row's `motion_prompt` exactly): FLD-03, FLD-05, FLD-09, FLD-08, WAR-14, FLD-07, FLD-11, HALL-14B, HALL-08B, and HALL-02/05 new takes (nut dice).
5. Teaser v2 as B86 §7: `build_edit.py TEASER --mode draft`, -14 LUFS, TP ≤ -1.5, one voice at 22 s and 31 s.
6. Report in `FIX_RESULTS_8DEC.md` §15 + LAPTOP_LOG lines, then one bundle.

## 5. Sound (Brain, done here)
- The sung title "महाभारत" stays (owner, 9 Dec).
- Trailer voices TL11, TL16, TL19: the Brain's picks are in `voices.csv` (AUDITION until the owner confirms by ear). Nothing to do on the laptop.

## 6. Not now
The trailer's 34 frames wait until the owner says the teaser v2 is final.
