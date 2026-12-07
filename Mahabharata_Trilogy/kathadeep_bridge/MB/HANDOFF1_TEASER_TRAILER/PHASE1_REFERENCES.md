# PHASE1_REFERENCES: make and lock every reference picture before any video
id: HT1-PHASE1 · version: 1.4 · date: 2026-12-05 · status: READY

The owner's order (5 Dec, night): first make every character, object, animal, vehicle, weapon, place and crowd that the teaser and the trailer need. The owner picks, the Brain reviews, and only then does the real work start. The laptop automates; it does not judge.

## Scope [V: `PHASE1_BATCHES.csv`]
- **134 prompts for 83 assets, in 20 batches and 4 waves.** Each prompt makes 4 variants.
- **Not in Phase 1:**
  - KRISHNA: locked; never regenerated.
  - Voices: S4.
  - GFX_PLATE: a moving ember plate, made on Day-0 (GFX-01) with Flow credits.
- **ALT rows** (tier ALT: KRS_A, KUN_D, UTR_A, ARJ_G and their full-lengths): make them only when the owner says (`review_pack.py next --alt`).
- **Owner faces (B27, B30, B34):** nine looks use the owner's earlier photos as the face reference. See `PHASE1_OWNER_FACES.md` and `PHASE1_VERDICTS\`.
- **Self-pick (B33):** the DIRECTOR picks and LOCKs by `PHASE1_SELF_PICK.md`; the owner sees the pick sheets; the Brain sees the FLAG rows. Where this page says "owner picks" or "Brain verdict", read that.
- **Cost: zero.** Use Flow image mode only. No Vids seconds, no Flow credits, no ElevenLabs, no subagents.

## Waves
| Wave | Makes | Attach | Starts when |
|---|---|---|---|
| 1 | Portraits of the base characters and KRS_B; the main view of every object, animal, vehicle, weapon, place and crowd | Nothing. KRS_B gets the Flow Character KRISHNA. OBJ_GANDIVA and OBJ_CHARIOT_ARJUNA start with their existing image as round 0. | now |
| 2 | Full-length of each base character; portraits of the variants (ARJ_H, BHS_D, ARJ_E, YUD_E, ARJ_C, DRP_A, DRP_B, DUR_D, KRN_E); second views of objects, places and crowds | The LOCKED portrait or main view named in `attach` | its `needs` are LOCKED |
| 3 | Turnaround sheets of the base characters; full-length of the variants | LOCKED portrait + LOCKED full-length | its `needs` are LOCKED |
| 4 | Sheets of the variants | the same | its `needs` are LOCKED |

`python tools\review_pack.py next` always prints what can be made now and what is waiting for a verdict.

## Set-up (once)
- **Account.** Use the Google account whose Flow already holds the Character KRISHNA, and only that account for all of Phase 1 (one operator session). Write its label (W1-W4) in the diary, never the address.
- **Flow.** Start a new project "HT1 references" in image mode: 16:9, 4 outputs, the default image model. Write the model's name and version in the diary once.
- **Folders.** The tool makes `media\refs\`, `media\review\`, `media\portraits\`, `media\sheets\` and `media\plates\` when it needs them.

## The loop for one batch
1. Run `review_pack.py next` to get the batch and its rows.
2. Work through the rows in order. For each row:
   1. **Prompt.** Use the `prompt_col` cell of `assets.csv` for that asset, copied exactly: the whole cell, nothing added or taken out. When `next` names a Brain prompt file, use that file's text instead.
   2. **Attach.** Attach exactly what `attach` says, in that order. Locked files are in `media\portraits\` and `media\plates\`. For KRS_B, attach the Flow Character KRISHNA.
   3. **Generate.** Generate once (4 variants). Download all four before you start the next prompt, so takes of two prompts never mix.
   4. **Save.** Save the takes as `media\refs\<asset>\<view>_r<round>_<A-D>.png`, with A-D in the order Flow shows them (left to right, then top to bottom). Save the exact prompt text beside them as `<view>_r<round>_prompt.txt`.
   5. **Round 0 candidates.** For OBJ_GANDIVA and OBJ_CHARIOT_ARJUNA, save the existing image as `main_r0_A.png`. Generate round 1 only after a REDO verdict.
   6. **Refusal or warning.** Soften at most twice, removing only the word that triggered it (LESSONS F12), and save every prompt you tried. If it is still refused, note the row in the diary, go on to the next row, and leave the fix to the Brain.
3. Run `review_pack.py pack <batch>`. It writes `media\review\<batch>\`, which holds:
   - a 2×2 grid per row (A top-left, B top-right, C bottom-left, D bottom-right);
   - `REVIEW_<batch>.md`.
4. **The owner picks.** The owner looks at the grids and says, for example, "ARJ_D=B, BHM_D=C", or "none" for a row. Run `review_pack.py pick <batch> ARJ_D=B BHM_D=C`, then `pack` again. The pick gets a gold frame, and a full-size pick JPG and a lineup of the picks are added.
5. **To the Brain.** The owner attaches the whole `media\review\<batch>\` folder (JPGs + `REVIEW_<batch>.md`) in the Brain's chat.
6. **Verdict.** The Brain answers with verdict lines and the owner pastes them to you. Save them as `media\review\<batch>\VERDICT_in.txt` and run `review_pack.py apply <batch> media\review\<batch>\VERDICT_in.txt`.
   - LOCK copies the chosen take to `media\portraits\`, `media\sheets\` or `media\plates\` and marks it LOCKED in `media\status.csv`.
   - REDO opens the next round, with a new prompt file when the Brain gives one.
   - A line it cannot apply is printed and goes back to the Brain.
7. **Flow Characters.** Add every LOCKED portrait to Flow Characters under its asset id (for example ARJ_D); add the sheet to it once that is LOCKED. Objects and places stay as files and are attached by path.
8. **Diary.** Write three lines per batch: made, refused, locked or redone.

While a batch waits for its verdict, make the next batch that `next` shows. The whole of wave 1 can be made while its reviews are pending.

## Verdict lines (format)
```
LOCK ARJ_D:portrait=B                 the latest round, take B
LOCK OBJ_GANDIVA:main=r0A             a given round
REDO DRP_C:portrait :: <the exact new prompt>
REDO X_KINGS:main                     the same prompt, a new round
REDO ARJ_D:portrait +attach owner_refs\ARJ_D.png :: <prompt>   what to attach in that round (v1.2)
```

## What the DIRECTOR never does in Phase 1
- Pick, judge or "improve" a picture. Never edit, crop, upscale or retouch one.
- Change a prompt. Only a Brain prompt file changes a prompt.
- Use older pictures, apart from the two round-0 candidates and the owner's face photos (`PHASE1_OWNER_FACES.md`).
- Make frames or clips, spend seconds or credits, call ElevenLabs, or install agents.
- Touch the prologue's files or folders, or commit and push to GitHub.
- Load pictures into its own context, apart from one quick look to confirm a download. Screenshots cost tokens.

## What the Brain checks (so the owner knows)
- **The spec and the CE notes.** Skin, age, build, hair, beard, ornaments, garments and colours. Counts: two dice, four horses, one diadem.
- **Distinct faces.**
  - No two characters look alike. The twins NAK_D and SAH_D must differ; Sahadeva has a mole on his LEFT cheekbone.
  - No face resembles a known actor or public figure.
  - The Kṛṣṇa variants keep the locked face.
- **Realism.** Pores and real cloth, no plastic skin, correct hands and eyes (Dhṛtarāṣṭra's are open and clouded), a plain grey background, and no text or watermark (Google's own ✦ corner mark excepted, B46).
- **Dignity.** `CANON_POLICY.md` §4: Draupadī; Śiva's face dissolved in light; no cosmic forms except FLD-08 (Kāla, B73).
- **Continuity.** The full-length and the sheet keep the locked face exactly. A second view keeps the design of the main view.

## Done
- Every TEASER, DAY0 and TRAILER row is LOCKED: `review_pack.py status` shows locked = 134 minus the ALT rows not made.
- `storyboard.py --assets all --embed` shows every asset as LOCKED.
- The Brain writes "Phase 1 closed". Phase 2 then starts: S4 voices and Day-0 on Vids (Omni 1.2, 1080p), START_HERE steps 6-7.

## Numbers [E]
- About 134 minutes of generating, spread over 2-3 sittings.
- Four review rounds (one per wave), plus redos (expect 15-25 % of rows).
