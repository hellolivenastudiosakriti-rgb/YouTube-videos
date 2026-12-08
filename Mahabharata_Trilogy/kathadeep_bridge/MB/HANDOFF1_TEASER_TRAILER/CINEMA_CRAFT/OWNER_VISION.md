# OWNER_VISION: what the owner wants on screen, and which agent guards each part
id: HT1-OWNER-VISION · version: 1.1 · date: 2026-12-08 · status: READY

Every agent and every Claude (cloud Brain, laptop) reads this first, before its own card. The owner's words (7 Dec, in Hinglish; meaning): "Make it grand, or how will people watch? Boom-bam visuals all the time, no weakness anywhere. Cinematics and detailing matter most. Continuity and seamlessness with no slip: what belongs to a character looks the same in every scene. Frames so exact that Vids has no room to make a mistake. Super ultra hyper-realistic. The reference creator could do it; we have the chance; do it. Save everything in the Brain and in each agent." Then the same script and frames make the films (CDs) later.

## 1. The bar
- **Super ultra hyper-realistic**, as in the owner's screen recordings (`GRAND_LOOK.md`): it must look filmed, never painted, never game or cartoon.
- **Grand always.** Costumes, jewels, armour, halls and chariots are rich and royal, in a style true to the era (`LOOK_BIBLE.md`). The CE fixes the story facts: who is where, what happens, what is lost. It does not fix plain or tired costumes, so the look is ours to make grand.
- **Story facts stay.** When the CE takes something away, it stays away in that moment: the Pāṇḍavas' ornaments after the dice, their upper garments when Karṇa orders it (2.61.38-39). That loss is the drama. Shoot it once and hard (HALL-15), and show them grand in every shot before it.
- **Dramatic is allowed** where the text is silent: staging, camera, light, weather, sound. Mark it as dramatisation in `CANON_POLICY.md`; never invent a story fact.

## 2. The craft checklist (every frame, 0 to 100 %)
1. **Composition:** rule of thirds or a deliberate centre; leading lines; foreground, middle ground and background; headroom; balance; a clear subject.
2. **Camera angle and height:** low for power, high for defeat, eye level for truth. Named in the prompt.
3. **Lens and depth:** focal length named; deep focus for the hall and the armies; shallow depth (soft background) for faces and hands; where the focus sits.
4. **Camera move:** one move per shot, named, motivated (`camera_library.csv`).
5. **Light:** a named source in the scene (sun, fire, lamps, the form of fire), its direction and colour, its contrast; faces lit by the scene's own light, never pasted in (`lighting_library.csv`).
6. **Effects:** real and physical: smoke, dust, embers, heat haze, sparks with gravity (`GRAND_LOOK.md`).
7. **Detailing:** fabric weave, metal wear, skin, hair, the floor, the pillars, the props: the same in every shot of a place.
8. **Continuity:** the same hall plan, seats, floor and light direction; the same costume, hair, wounds, jewels and weapons per character per scene (`CONTINUITY_PROTOCOL.md`, `continuity.csv`, the hall map).
9. **Signature objects:** each character's own weapons and things, right for the point in the story (`SIGNATURE_OBJECTS.csv`). Gāṇḍīva only after Khāṇḍava; before that, another bow.
10. **Seamlessness:** each frame ends where the next begins (joins, eye lines, screen direction), so Vids only has to move what the frame already shows.

**How each frame is asked for, checked and picked: `FRAME_RULES.md` (B79).** The hall map and the per-row fixes: `BRAIN_SEED/FIX_PACK_8DEC.md`.

## 3. Who guards what (agents in `AGENTS/subagents/`)
| Part | Owner agent | Checked by |
|---|---|---|
| Story facts, what a character may carry when | 01 canon-keeper | 09 red-team |
| Composition, angle, lens, depth, move, light in the prompt | 03 prompt-smith | 08 qc-inspector |
| Action, astras, effects, physical realism | 04 action-unit | 08 qc-inspector |
| Costumes, jewels, faces, signature objects, hall and chariot design, grandness | 05 look-design | 01 canon-keeper |
| Continuity across shots, seamless joins, cut rhythm | 07 editorial-post | 08 qc-inspector |
| Every frame against this checklist; reject what fails | 08 qc-inspector | the DIRECTOR |
| Dignity, refusals, platform rules | 09 red-team | the owner |
| Saving every owner wish into the Brain (MEMORY, this file, DECISIONS, NOW.md) | 11 librarian | the Brain |

## 4. Saving (owner, 7 Dec)
Every new wish of the owner goes the same day into `BRAIN_SEED/MEMORY.md` (one line), here (if it is about the look or the craft), into `DECISIONS.md` and into a new dated section of `NOW.md`. Agents read files, never the whole chat: this saves tokens and loses nothing.
