# REALISM_PLAYBOOK: frames that do not look like AI
id: HT1-REALISM · version: 1.2 · date: 2026-12-06 · status: READY

The kit's prompts already follow this page. Use it for every new prompt, retake or remake.

## 1. Specific beats "cinematic"
A model cannot act on "cinematic", "epic" or "beautiful". It acts on a camera, a lens, a light source, a material, an imperfection and a motion. Every frame prompt names: shot size, angle, lens in mm, the light and where it comes from, the materials, the time of day, and the one moment shown. Every motion prompt names: the beats with timestamps, one camera move as its own sentence, the sound, and what must stay as it is.

## 2. Faces
- Ask for visible pores, fine lines, natural unevenness and slight asymmetry. Never "flawless", "perfect skin" or "beautiful face".
- Real ages: grey at the temples, sun lines on warriors, tired eyes in exile, sweat and dust in war (no blood on faces).
- Eyes with moisture and catch-lights from the scene's real source (a lamp, a sun shaft), not studio dots.
- Skin tones from the character bible and the LOCKED portraits (Draupadī warm golden-brown by the owner's choice, C4, B53; Arjuna warm medium-brown, B54; Krishna as locked); the grade never lightens or darkens skin.

## 3. Materials and wear
Hand-woven silk and cotton with weave, creases and frayed hems; hammered gold with scratches; bronze with patina; carved stone with chips; wood with grain; dust on hems and feet; mud on wheels; horses with sweat on the neck. New-looking everything is the strongest AI tell after plastic skin.

## 4. Light
- One motivated key: name the source (sun shaft from high screen-right, a clay lamp, torches, overcast sky).
- Natural falloff into shadow; haze or beams only where something can scatter the light (smoke, dust, mist).
- The direction stays the same inside a scene (`scene_dna.csv`).
- Practicals in frame (lamps, braziers) make the light believable.
- Period only: no electric light, no glass panes, no wax candles on modern stands. Use `lighting_library.csv` period versions.

## 5. Camera physics
- 24 frames per second with natural motion blur; nothing moves faster than a real camera could follow.
- Real lenses: 24 mm space, 35–50 mm figures, 85 mm faces, 100 mm macro. Faces never at the edge of a 24 mm frame (distortion).
- Depth of field only where stated; deep focus for group geography.
- One camera move per shot; arcs under 90 degrees; no passes through solid objects.

## 6. Motion physics
Weight and inertia in every body; cloth and hair moving with the air and the body; breathing; blinking; micro-expressions before the line. Horses with a real gait; wheel spokes turning at the speed of the chariot; arrows in an arc, not a laser line; maces with mass (the swing slows before impact). Slow motion only at the peaks listed in `SP_SLOWMO` (`camera_library.csv`), never in a dialogue shot; name what is slow (dice, dust, sparks, the string).

## 7. Crowds and armies
Give a crowd shape (tiers, ranks, rows, banners) and variety (ages, builds, costume colours inside the palette). Keep faces small in wides. Never clones: write "men of different ages and builds". Armies have depth layers: near warriors, middle chariots, far dust.

## 8. The AI tells and their fixes
| Tell | Fix |
|---|---|
| plastic, airbrushed skin | pores, fine lines, unevenness, "no smoothing" |
| perfect symmetry | slight asymmetry, a head turned, weight on one leg |
| over-saturated colour | "natural colour"; saturation in the grade |
| extra or fused fingers | count them; hands holding a named object |
| floating feet | "feet planted, contact shadows on the floor" |
| morphing faces in motion | shorter clip, simpler move, stronger start frame, sheet attached |
| mushy background | name two or three concrete background objects |
| letters and signs appear | "no letters, no writing anywhere" (already in every tail) |
| jittering camera | "Static shot: the camera holds perfectly still" (never the words tripod or locked-off, MB2 §8) or one named move |
| modern objects | name the period object instead ("clay lamp", not "lamp") |
| everything glows | one source, deep shadows; glow only for the divine light |

## 9. How we write "no"
Google's guidance prefers describing what you want over listing what you do not want. We describe the wanted thing first (bare stone floor, clay lamp, plain sky of light) and keep only short exclusions where they are proven to help: text, modern objects, music and narration in the audio. Day-0 confirms the audio exclusions on our accounts.

## 10. Post finishing
Scene grade (`grades.csv`), approved seam trims, one shared fine grain and soft vignette (`build_edit.py --mode final`), 2.39 letterbox for story shots, two-pass loudness. Realism is half sound: room tone under every scene, Foley for cloth, jewellery, feet and breath (`SOUND_BIBLE.md`).

## 11. Ten checks before any submit
1. Size, angle, lens named. 2. One camera move, own sentence, with a reason. 3. The light source named and on the scene's side. 4. Pores and wear asked for. 5. Period objects only. 6. Screen direction right for the side. 7. The reference stack attached in order. 8. The start frame approved. 9. Slow motion only where allowed. 10. The line (for ON shots) pasted exactly, within 15 words.
