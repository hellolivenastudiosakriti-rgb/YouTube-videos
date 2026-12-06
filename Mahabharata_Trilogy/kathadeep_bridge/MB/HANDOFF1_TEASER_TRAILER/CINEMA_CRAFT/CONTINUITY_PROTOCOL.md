# CONTINUITY_PROTOCOL: nothing important changes between clips
id: HT1-CONTINUITY-PROTOCOL · version: 1.2 · date: 2026-12-06 · status: READY

Every AI clip is generated without memory of the clip before it. We give it memory with pictures. The rule of this kit: **the frame carries continuity; the video only animates it.**

## 1. Build the bibles once (START_HERE step 5, before any frame)
| Order | Asset | Made from | Approved by |
|---|---|---|---|
| 1 | Character portrait (`prompt` in `assets.csv`) | text | owner |
| 2 | Full-length reference (`prompt_full`) | the portrait attached | owner |
| 3 | **Turnaround sheet** `SHEET_<id>`: five views + four expressions | portrait + full length attached | owner (same face, same ornaments in every view) |
| 4 | Location master plate + reverse-angle plate (`LOC_*`) | text | owner |
| 5 | Objects, animals, crowds (`OBJ_*`, `CR_*`, `X_*`) | text | LOOK_DESIGN |
Krishna: the locked images are his sheet. Never regenerate them and never make a `SHEET_KRISHNA` (owner decision U3). His variants (`KRS_A`, `KRS_B`) are made with the locked images attached.

## 2. Make order inside a scene
`shot_design.csv` lists shots per scene DNA in making order (`make_order` such as `HALL 1/12`).
1. **The scene master** (chain `M`, usually the widest shot) is made first and approved: it fixes the architecture, the positions of everyone, the light direction, the time of day and the palette.
2. Then every other shot in cut order. A frame is made only after its anchors exist.
3. A frame the owner liked can be moved earlier so that it anchors a shot that drifted (B57: HALL-07, Bhīṣma on his throne, is made before HALL-04). A shot made alone in its own light (`J0 made alone`) anchors no other shot (WAR-14 is dusk; WAR-02 is midday).

## 3. The frame stack (`ref_stack_frame`)
Attach every image in the listed order, up to what the tool accepts (Flow image mode: up to 14 [E]; if it takes fewer, keep the first ones):
1. `F-<master>`: the approved master frame of the scene (set, light, positions).
2. `F-<neighbour>`: the frame this shot cuts from in the edit (eyelines, props, same moment).
3. `F-<previous made>`: the last frame made in this scene (fresh costume and light state).
4. `SHEET_<id>` for every named character in the frame (faces from five angles).
5. The character portraits and full-length references. An id written `<id>:full_length` is that character's LOCKED full-length (`portraits\<id>_full.png`); it stands where his sheet cannot be used (B50).
6. Objects, animals, crowds.
7. Location plates (master and reverse).

An anchor frame that is not made yet (FLAG) is left out; the scene master carries the continuity (B50).
The frame prompt already ends with the continuity sentence ("Keep the set, the light direction, the time of day, the colour palette and every costume and ornament exactly as in the attached earlier frames of this scene"). In Flow, name each attached character as its tag (`DRP_C` and so on) so the `[TAGS]` in the prompt point to the right image; in Vids, attach the images and delete the brackets.

## 4. The motion stack (`ref_stack_motion`)
- `START=F-<shot>` always: the approved frame is the first frame. This is the main lock.
- `REF=`: character sheets and portraits, when the generator accepts reference images **together with** a start frame (Omni modes differ; Day-0 V-tests record what each account allows). If it does not, the start frame alone carries identity; it was made with the full stack.
- `CLIP=last 3 s of <shot>`: for J2 joins on Omni (reference clip of up to 3 s [E]). Export it from the chosen take of the outgoing shot.
- The motion prompt begins "Start from this exact picture; every face, costume, object and the number of people stay exactly as in it" and ends with the light-and-colour sentence. Do not remove either.

## 5. Join types (`chain` column)
The codes are J for "join", so they never mix with the Day-0 tests (C1-C18) or the canon conflicts (C1, C2).
| Type | Meaning | What to do |
|---|---|---|
| `M` | scene master | make and approve first |
| `J0` | the cut changes scene | normal stack; match only grade and sound level |
| `J1` | same scene, new angle | full stack; QC checks the `must_not_change` list of the DNA |
| `J2` | the action continues across the cut | S5: make the incoming frame with the outgoing frame in its stack, in the same phase of the action. S7: if the picked outgoing take ends in another phase, export its last frame and remake the incoming **frame** with that picture as a pose reference plus the full stack; look-design checks it like any frame. On Omni also attach the last 3 s of the outgoing take as the reference clip. The edit cuts on the action (HALL-01→02 dice, FLD-04→05 bow, FLD-07→08→09 light, EXL-08→09 lake) |

Never use the last frame of a take as the **start frame** of the next clip, and never Extend a clip: drift compounds (MB2 §8). A shot that must run longer is cut into two angles (J1) or slowed within MB2 §8 limits (≤ 1.15× plain, ≤ 2× with frame blending).
Export a last frame (pose reference only): `ffmpeg -sseof -0.05 -i take.mp4 -frames:v 1 last.png`.

## 6. Scene DNA (`scene_dna.csv`)
One row per scene: place, time, key and fill light, practicals, atmosphere, palette, lenses, camera language, face lighting and **must_not_change**. Rules:
- The light direction and the time of day never change inside a DNA (the dice hall stays at the same late-afternoon minute).
- Screen direction is part of the DNA (CE 6.20.5): Pāṇḍavas screen-left facing right, Kauravas screen-right facing left; the sun rises screen-right on the field.
- Costume states move forward only: once Draupadī is in one garment with loose hair, she stays so in every later shot of that scene.
- **The dice-hall seating plan (B57; CE 2.53.17-19: the kings with Dhṛtarāṣṭra at their head, then Bhīṣma, Droṇa, Kṛpa and Vidura, took many splendid lion-thrones; 2.51.19: golden seats).** Everyone sits on his own seat, never on steps or stairs:
  - the elders' dais at screen-right, one step high: separate tall carved golden lion-thrones with red cushions and footstools; Bhīṣma nearest the centre of the hall, then Droṇa, then Vidura;
  - the kings on their own golden seats along the raised galleries, which rise in tiers behind the dais (the master HALL-12);
  - the Pāṇḍavas screen-left, the Kauravas and Śakuni screen-right, the board in the sunken centre; Dhṛtarāṣṭra's high seat at the far end (trailer);
  - a crowd plate (X_KINGS) shows only how the kings dress, never where they sit.
- **Arjuna's chariot (B55):** golden-brown carved wood with gold work, a canopy, two large spoked wheels, the orange ape banner on a tall pole, four white horses: always the LOCKED plate, made from the frames the owner chose (FLD-08 and FLD-09 of 6 Dec, kept in `media\frames\keep\`).

## 7. When something drifts (fix ladder, cheapest first)
1. Another variant of the same submit (Flow gives several).
2. Remake the **frame** with the drifting thing named: "the same gold armlet as in the attached frame 2".
3. Edit the frame (Flow image edit on the wrong part only), then animate again.
4. Use only the clean part of the take (the edit needs 2–4 s, the take has 6–10).
5. Cover the seam with a reaction shot or an insert of the same scene.
Never fix a wrong screen direction by flipping a take: ornaments, the sacred thread and banners would flip too. Never fix a face in post by pasting another face.

## 8. Seam check (after every draft, before the owner)
```
python tools\seam_check.py TEASER --write-trims
```
It shows the last frame out and the first frame in for every cut, measures brightness, warmth and saturation, flags jumps inside the same scene, and suggests trims in `<media>\grade_trims.csv`. EDITORIAL_POST looks at each flagged seam, sets `approved = yes` on the trims it accepts, and rebuilds; `build_edit.py` applies only approved trims. The eye checklist on the page: faces, costume, props, light side, screen direction, eyelines, no modern object, action phase.

## 9. The glue in post
- One grade per scene (`grades.csv`, applied by `build_edit.py` in draft and final), approved trims on top.
- One shared film finish (fine grain + soft vignette) over every shot in the final: different generators and accounts now share one texture.
- Sound carries continuity: the ambience bed of a scene runs across its cuts; the next scene's sound may start before its picture (J cut). A seam the eye might catch is hidden when the room tone does not change.
- Letterbox 2.39 on all story shots; cards full frame.

## 10. Who does what
LOOK_DESIGN makes the bibles and masters; PROMPT_SMITH keeps the stacks and prompts; the DIRECTOR attaches and generates; QC_INSPECTOR checks every take against the DNA and runs the seam check; EDITORIAL_POST approves trims; RED_TEAM looks at the seams page before the owner.
