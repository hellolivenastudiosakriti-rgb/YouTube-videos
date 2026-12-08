# CLOUD HANDOFF · 2026-12-08 · from the laptop session
id: HT1-CLOUD-HANDOFF-8DEC · version: 1.0 · date: 2026-12-08 · status: READY
Read this first in the cloud chat. Text only: images stay on the laptop under `<MB>\media\` (never in git).

## 1 What the owner asked (8 Dec, his words summarised)
1. New Arjuna and Draupadi from the owner's two images, super ultra hyper-realistic, with our own portrait prompts.
2. Use his favourite shot in Flow "HT1 references" (Favourites view).
3. Try Draupadi; if it fails, lock the old Draupadi.
4. Remake every Arjuna and Draupadi scene.
5. Minute continuity: a character stays where first shown. Draupadi's close-up is on the hall floor where she stood, never on a balcony. Bhima standing, Bhishma seated, brothers on their chairs.
6. Storyboard immediately.
7. Kala ("कालोऽस्मि"): 8-12 options; the owner picks one; Claude says its own pick.
8. Store everything so the cloud chat forgets nothing; build each agent's brain (section 6).
9. Later: cinematic effects, composition checks, camera moves, lighting and SFX in the teaser.
10. ElevenLabs allowed if needed. Flow Music on the owner's Plus account is authorized.
11. Find the Vids reference limit (section 5).
12. Billion-dollar quality, every detail checked.

## 2 Done on the laptop (checked)
- **Portraits** (`media\portraits`, old ones in `_old_before_owner_refs\`):
  - ARJ_H = PARJH_r1_C
  - ARJ_D = PARJD_r1_D
  - DRP_C = PDRP_r1_B
  - Draupadi worked, so the old Draupadi is NOT kept as the lock.
- **Frames** (`media\frames`, takes in `frames\takes\owner_refs_8dec\`):
  - HALL-06 r2 B (new face, braid, both shoulders covered)
  - FLD-09 r2 C
  - FLD-05 r2 B
  - FLD-11 r2 A
  - FLD-07 = **owner's favourite** FLD07_r1_A
  - HALL-15 r1 A
  - FLD-08 = Kala K11
- **Kala:** 12 options in `media\review\KALA_OPTIONS\K01-K12.jpg` and on the page `media\pages\KALA_OPTIONS.html`.
  - Claude's pick: **K11** (clear rivers of fire into the mouths, symmetry, Arjuna small and from behind, ape banner).
  - Runners-up: K05, K01.
  - Reject K08 (Arjuna/Krishna too big), K07 (weak form), K06 (odd).
  - **Owner's pick: pending.**
- **Storyboard:** `media\pages\STORYBOARD_TEASER.html` rebuilt 8 Dec (30 of 30 frames).
- **QC log:** `media\qc_log.csv` has every pick, round and ref stack.

## 3 NOT done (open, in order)
1. **HALL-16 is WRONG** (balcony). Redo it with the continuity prefix (section 4). Stack: F-TT-HALL-10, F-TT-HALL-12, DRP_C. Pick only a variant with both shoulders covered.
2. HALL-11: new ARJ_D face. Then HALL-15 again from the new HALL-11.
3. HALL-08: continuity (brothers seated on their chairs as in HALL-15) plus the new Arjuna face.
4. HALL-03: new Arjuna face.
5. FLD-03: new ARJ_H face. The current one is r1 A, made from the raw owner image.
6. Optional: FLD-04.
7. **Owner decision: armour.** His favourite FLD-07 has bronze armour; FLD-05/09/11 have gold. Ask which to lock, then remake the others to match.
8. Owner decision: Kala pick (K01-K12).
9. Flow Characters swap: ARJ_D / ARJ_H / DRP_C (old -> `<id>_OLD`).
10. Then the motion pass: camera moves, lighting, SFX, composition checks (agents in section 6).

## 4 Prompt deviations the owner ordered (record; the base text is still shots.csv)
- **Portraits:**
  - ARJ_H: the r3 prompt, ARJ_D: the r4 prompt. In both, "the man in the attached image…" is added and a beard clause replaces "clean-shaven…", per the owner's image.
  - DRP: the r3 prompt unchanged, with the owner image attached.
- **HALL-16:** add this prefix, then the shots.csv prompt pasted exactly:
  > Continuity: she stands on the polished floor of the sunken centre of the hall beside the gaming board, exactly where the small lone figure stands in the first attached wide frame of this scene; the camera stands on the same floor at her eye level; no railing, balustrade, balcony or gallery edge anywhere in front of her. Her face, skin and features are exactly those of the third attached image, her reference portrait.
- **Face swaps** (HALL-06 style): "The first attached image is the current frame of this very shot: keep everything in it exactly … change only …", plus "give [her/him] the face, skin and features of the second attached image, her/his reference portrait, exactly". HALL-06 also adds: bind all her hair in the braid.

## 5 Facts found
- **Vids reference images:** Google's own help page varies by version ("up to 3" vs "up to 7"). The Veo API says 3. Use **3** as the safe number and check in the Vids UI before planning. Ingredients mode is 16:9 only.
  - https://support.google.com/docs/answer/16143507
  - https://workspaceupdates.googleblog.com/2025/11/google-vids-veo-ingredients-to-video.html
- **Flow credits:** a "running low on credits" banner was showing on 8 Dec.

## 6 Agent brains (each agent reads its card before working)
| Agent | Job | Must check before saying OK |
|---|---|---|
| DIRECTOR | Owns STATE, picks the next five, asks the owner; never releases | Owner OK recorded; every open item has an owner |
| CANON (BORI) | Story and lines as BORI; creative only in gaps | Every line cited; nothing altered; §4.1 dignity |
| CASTING / LOCKS | Portraits and Flow Characters | Same face across all frames; old lock renamed `_OLD` |
| CONTINUITY | Who stands where, costume, light, time of day across a scene | Draupadi on the floor (never a balcony); Bhima standing; Bhishma seated; brothers on chairs; armour colour the same in every field shot; light from high screen-right in the hall |
| FRAME MAKER | Makes stills in Flow from shots.csv prompts + ref stack | Prompt pasted exactly (plus only logged deviations); ref order as `ref_stack_frame`; qc_log row written |
| QC / COMPOSITION | Judges each variant | Face match, hands, both shoulders covered, no bare skin per §4.1, 16:9 full-bleed, no text, no modern objects, rule of thirds or strong symmetry, eye line |
| CAMERA / MOTION | Turns stills into clips | LESSONS F06/F07/F10/F11; one move per shot that matches the end picture |
| LIGHT / LOOK | Grade and the Grand Look | Motivated source, chiaroscuro, same palette per scene |
| SOUND | SFX, ambience, Flow Music, voices | F13/F14; Flow Music on the owner's Plus account; ElevenLabs only when needed, credits logged; never write a voice id or key in a file |
| EDITOR | Cuts per EDIT_TEASER/edit_plan.csv | F15; storyboard rebuilt after any frame change |

## 7 Lessons from 8 Dec (add to LESSONS.md)
- **L-0801:** Flow said "unusual activity" (no charge) after a page script patched the upload button, and again on 8 Dec without any patch. Never patch the page and never try to get around it. Pace jobs and let the owner run that job by hand.
- **L-0802:** A close-up must restate where the character stands in the wide shot (the HALL-16 balcony error) -> add a continuity line and attach the wide frame first.
- **L-0803:** Raw owner photos used straight as refs leave mixed faces -> make portraits first, then swap faces frame by frame from the portrait.
- **L-0804:** Check the owner's Favourites before picking; his favourite wins.
- **L-0805:** Flow method:
  - "+" -> search the asset name -> first result adds it to the prompt.
  - Downloads come out as .webp; convert to png.
  - Rows are newest first.
