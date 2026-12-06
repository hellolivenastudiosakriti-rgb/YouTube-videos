# CINEMA_CRAFT: camera, light and continuity
id: HT1-CRAFT · version: 1.2 · date: 2026-12-06 · status: READY

This folder turns the teaser and trailer from "good AI clips" into one film: every shot has a named camera grammar, a scene-correct light, and a reference stack that keeps faces, costumes, sets and light identical from clip to clip. The data is generated with the rest of the kit; the prompts in `SEQ_*/shots.csv` already contain it.

| File | What it is | Who uses it |
|---|---|---|
| `camera_library.csv` | 78 camera terms: shot sizes, angles, compositions, moves, lens and focus, speed, edit rules. Each has the exact prompt phrase, what it says, where we use it, the AI risk and its fix | DIRECTOR, PROMPT_SMITH, ACTION_UNIT |
| `lighting_library.csv` | 47 lighting styles: period status (yes, adapt, no), our period version, prompt phrase, mood, where we use it | LOOK_DESIGN, PROMPT_SMITH |
| `scene_dna.csv` | 17 scene DNAs: place, time, key and fill light, practicals, atmosphere, palette, lenses, camera language, face lighting, **what must not change**, grade, master shot | everyone; QC checks against `must_not_change` |
| `shot_design.csv` | the 75 shots (63, 4 inserts, 8 native 9:16 twins) in making order: join type (M, J0, J1, J2), camera (size · angle · lens · move), lights, anchors, frame and motion reference stacks, why | DIRECTOR (making), QC (checking) |
| `grades.csv` | ffmpeg grade per scene + the shared film finish | `build_edit.py` |
| `CONTINUITY_PROTOCOL.md` | how the reference stacks, join types and seam checks work | read before S3 |
| `REALISM_PLAYBOOK.md` | how frames stop looking like AI | read before writing any new prompt |
| `GRAND_LOOK.md` | the owner's Grand Look (6 Dec): scale, formations by day, chariots, halls, effects ladder L0-L2, each warrior's colour, lessons from ep08 | everyone; LOOK_DESIGN and QC check frames against it |

## 1. What the owner's five screenshots gave us
| Screenshot | What we took | What we changed |
|---|---|---|
| 12 camera moves (painterly 3D) | Dolly in, dolly out, crane, follow, close-up, overhead dive, ground skim, counter-motion, rising spiral → `MV_*` | FPV: one arrow-cam (WAR-14) after Day-0 K5, never in drama; pendulum swing: Day-0 test only. Snap zoom rejected: it reads as an old TV serial |
| The same post's **character sheet + location plate** | The real secret of their consistency: every shot is made from the same turnaround sheet and the same location plate | 17 new `SHEET_*` turnaround sheets (five views + four expressions) in `assets.csv`; location master and reverse plates were already there |
| 24 camera shots | Every size, angle and composition → `SZ_*`, `AN_*`, `CO_*`; frame within a frame and reflection shot are now used (NGT-02, EXL-08) | Each shot now names size, angle, lens and move |
| 12 storytelling moves (2D) + male/female sheets | Pan, push-in, OTS, side tracking, S-curve, low angle, POV, push-out, reverse tracking, two-shot, crane out | Reverse tracking (EXL-02), crane out (HALL-10, EXL-01) used; whip pan moved to the edit |
| 34 lighting styles + 20 lighting prompts | 43 unique styles + 4 of ours (divine light, dust-filtered sun, snow bounce, water caustics) = 47 | 29 usable as they are; 12 adapted to the period (venetian blinds → **jali lattice**, coloured gels → **silk canopies**, candle → **clay lamp**, flashlight → **torch**, theatrical → **one sun shaft**, monochrome red → **sunset through war dust**, strobe → lightning, window → crystal arches, practicals → oil lamps, passing light → torch procession, day for night and teal-orange → grade only); 6 rejected (neon, fluorescent, sodium, screen glow, direct flash, red emergency) |
| Caption: "'Cinematic' doesn't tell the model anything" | Vague words removed | The old motion sentence "Cinematic film look" is now concrete: 24 fps, motion blur, real weight; the frame tail names the camera, lenses, skin, materials and light |

## 2. What changed in the teaser and trailer
- **Camera.** Before: 30 of 63 shots used a slow push-in. Now 20 camera grammars, each with a reason (`design_why`): 14 static frames (stillness is power: Śakuni's eyes, Bhīṣma's silence, Kṛṣṇa's calm), 7 push-ins only where a decision lands (Draupadī's question is the one *timed* push, arriving on her last three words), creep-ins for spoken lines, side and reverse tracking for journeys, crane out for isolation, arcs for heroes, a pedestal rise for "he rises", one handheld for Arjuna's breakdown, one Dutch angle for Duryodhana's laughter, a rising spiral for the gift (tested first).
- **Light.** Every shot carries the lights of its scene DNA, plus a face pattern on key shots: Draupadī Rembrandt through the jali; Bhīṣma top light (eyes in shadow); Dhṛtarāṣṭra split light (half his face in darkness); Kṛṣṇa butterfly light; Śakuni short light; Duryodhana rim light with floor bounce; the empress in clamshell beauty light; Draupadī alone in one theatrical sun shaft. On the field the Pāṇḍavas face the sunrise (front-lit) and the Kauravas are backlit: light itself takes sides, as the CE's geography does.
- **A real error fixed.** HALL-06 (the question) happens in the women's quarters, not the dice hall (CE 2.60.7): it now has its own DNA, its own light (sun through a jali) and no dice-hall anchors.
- **Realism.** New tails for frames, motions and portraits: visible pores, fine lines, unevenness, wear on gold and cloth, light motivated by a visible source, haze, vignette, 35 mm grain, 24 fps motion blur, real weight. See `REALISM_PLAYBOOK.md`.
- **Continuity.** Every frame prompt asks the model to keep the set, light direction, time of day, palette and costumes of the attached earlier frames; every shot has an ordered reference stack (up to 14) and a join type (J2 cuts on continuing action); `tools/seam_check.py` measures every cut.
- **Tests.** Day-0 K1–K4 (28 s on Flow) prove the risky moves before they cost real takes; each has a fallback. Craft v2 adds K5–K10 (44 s).

## 2b. Craft v2 (5 Dec, night; owner OK)
What the owner's reference reels taught (pacing, peaks, joins), rebuilt in our own way. Their music, shots and look are never used.
- **Joins.** Five, named in the `transition` column of every edit row (the join into the row): `cut`; `flash` (2 frames to white, 6 from white) into light or a release; `whip` (horizontal blur over 4 frames on each side) only inside the war montage; `wipe` (an 8-frame blend on real handles) out of an in-camera fill; `dissolve` (14 frames, MB2's 0.6 s). Never a dip to black. Library rows `ED_FLASH`, `ED_WHIP`, `ED_WIPE`.
- **Hidden joins.** Six shots end on a fill (dust, pillar, body, flare; `LOOK_BIBLE.md` rule 13). The last second of the motion prompt asks for it, and when the next row wipes, flashes or dissolves out of it, the edit takes the end of that take (`cut_rule`); otherwise it stays clear of the fill.
- **Inserts.** Four new close details give the cut its punctuation: HALL-13 the hand and the dice, FLD-10 the conch blown, FLD-11 the string drawn and released, WAR-14 the arrow-cam (`MV_FPV`, Day-0 K5). They use reference pictures that Phase 1 already makes.
- **Speed.** Native slow motion at peaks (`SP_SLOWMO`); ramps in the edit (`SP_RAMP`, for example 1.0>2.2 on the arrow) between 0.87x and 3x; rows with a spoken line, an L-cut or a continued take stay at 1.0.
- **Same take, L-cuts, overlays.** `take=cont` returns to the same take after a cutaway; `lcut` lets a line run on under the next rows; `over` sets a card over the picture.
- **Native 9:16 twins.** Eight hero shots get a `<shot>V` twin composed for the tall frame (2 takes, made only after the 16:9 shot is approved; Day-0 K9) for the reels TZ_RQ (30 s), TZ_RK (25 s) and TR_RW (20 s). The 16:9 teaser and trailer are also delivered turned 90° (`build_edit.py --rotate`) for Instagram full screen.

## 3. The twelve laws
1. The frame carries continuity; the video only animates it. No clip starts from text alone.
2. The scene master is made and approved first; every other frame of that scene attaches it.
3. Use every reference slot the tool allows, in the order of `ref_stack_frame`.
4. One camera move per shot, stated as its own sentence, and it must mean something.
5. Dialogue shots get the simplest camera (static, creep, drift); action gets the movement.
6. Name the lens: 24 mm space, 35–50 mm truth, 85 mm intimacy, 100 mm the decisive detail.
7. Light has a source you could point to; its direction does not change inside a scene.
8. The line is sacred: Pāṇḍavas screen-left facing right, Kauravas screen-right facing left; never flip a take.
9. Krishna is never moved by the camera and never in underlight; his look is locked.
10. Slow motion only at the peaks in `SP_SLOWMO`, never in dialogue; speed changes in the edit stay within 0.87-3.0x (MB2: never slower than 1.15x plainly, never a freeze).
11. Check every seam (`seam_check.py`) before the owner sees a draft.
12. One grade per scene and one grain over everything: the glue between clips.

## 4. Research notes (5 Dec 2026)
Tool limits change often; Day-0 measures the real numbers on our accounts. [V] = checked here; [E] = read in third-party sources, not yet measured.
- Flow: Ingredients to Video takes up to **3 references** per prompt [E]; Frames to Video takes a start and an end frame [E]; Extend continues from the last second of a clip [E] (we do not use Extend or last-frame restarts: drift compounds, MB2 §8).
- Omni 1.1 in Flow (Aug 2026): first and last frame control, scene extension in 10 s steps up to 40 s, a reference clip of up to 3 s for consistency, 4K output [E].
- Omni 1.2 Flash (Nov 2026), also in Vids: clips of 3–15 s; reference-image counts differ by source (6 to 10) and reference or first/last-frame modes may be capped at 10 s [E]. Our ON shots of 12 s were planned from text and start frames; V2 tests the 12 s case.
- Nano Banana Pro (Flow image mode): up to **14 reference images**, identity of up to 5 people [E]. This is why the frame stack holds up to 14.
- Google's Veo 3.1 guide: cinematography is the strongest lever in a prompt; state the camera move as its own sentence; one primary move; lens and focus terms; timestamped beats [E].
- Common failure across tools: identity drift between clips without locked reference sheets; long or complex moves increase morphing [E].
Sources: blog.google (Veo 3.1 in Flow; Ingredients to Video, Jan 2026), workspaceupdates.googleblog.com (Omni 1.2 Flash in Vids, Nov 2026), cloud.google.com (Veo 3.1 prompting guide), docs.cloud.google.com (Veo prompt guide), datacamp.com and fonearena.com (Omni 1.2 Flash), androidauthority.com (Flow with Omni 1.1), datastudios.org (Nano Banana Pro limits), lumalabs.ai (realism), invideo.io and hackernoon.com (coverage and screen direction).
