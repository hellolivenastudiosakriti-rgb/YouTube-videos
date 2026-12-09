# CINEMA_CRAFT · FLOW_VIDS_MAX: getting the most out of Flow and Vids
id: HT1-FLOW-VIDS-MAX · version: 1.0 · date: 2026-12-09 · status: READY

The Gemini Bible's §11 checked against what we already do and what went wrong in the teaser (B85-B86). [V] = seen in our own results; [E] = taken from the Bible or expected, not yet tested by us.
The owner (9 Dec): prompts written the Bible's way gave him very good pictures. So new prompts follow the order below, and every frame prompt carries the anti-Roman clause (already in `FRAME_TAIL`).

## 1. How many faces in one frame
| Shot | Named faces in focus | Others |
|---|---|---|
| Dialogue, emotion | 1-2 | over the shoulder, or a separate reverse shot |
| Sabha, chariot pair | 2-3 | out of focus or in a reaction cutaway |
| Crowd, battle | 1-2 in front | anonymous, helmeted, in haze |
Proof [V]: HALL-11 with five brothers drifted after 2 s; the close-ups (HALL-06, HALL-16, FLD-05) held.
For the trailer: a shot that needs more named faces becomes two shots.

## 2. The reference stack (Flow ingredients)
Our order stays (`shot_design.csv`): the shot's own frame or the owner's favourite first, then the scene master and the shot before, then sheets and portraits, then objects, then the place.
At most 7 images in Flow per job [E: the Bible says 7 slots; use fewer if Flow refuses].
Never a hero face from words alone: always his locked image attached.

## 3. Length of a clip
- 3-5 s: impacts, arrow release, astra flashes, reactions.
- 6-9 s: dialogue, slow push-ins, chariot talk. (Most of ours.)
- 10-15 s: only slow, calm, big moments (a vow, an aerial reveal).
Use only the best 1.5-4 s in the edit: the end of a clip drifts first [V: HALL-11, FLD-03, dice].

## 4. Start frame and end frame
For exact action (the bow lifted, the arrow loosed, the cloth pulled), give Flow both a start frame and an end frame and let it move between them [E: Flow frames-to-video]. Make the end frame as an edit of the start frame.

## 5. Sound in the clip
Every motion prompt already says no music. Add for dialogue clips: "dry natural voice and real foley only, no background music, no orchestral score, no drones". Our own score goes under it in the build.

## 6. Fix before you regenerate
A clip that is 90% right (acting, camera) but has one fault (a shiny armour, a wrong object): first try one targeted edit in Flow, describing only the fault [E]. A frame: an edit of the finished frame (the method of B64-B86).
3-strike rule (B86): the same shot fails 3 times, stop: change the prompt (smaller cast, simpler move) or the shot; FLAG to the Brain. Never 10 tries.

## 7. Prompt order (natural sentences, not a list of tags)
1. Shot size, angle, lens, depth of field.
2. Who (with [TAG]), age, skin, eyes, costume and its state.
3. One clear action and one small expression for the length of the clip.
4. Place in three layers: foreground, middle, background; weather, dust, smoke.
5. Light: where the key comes from, contrast, rim, flame flicker, light from the effect.
6. Astra physics if any: heat haze, ash, sparks with gravity, shock rings.
7. One camera move with a clear start and end.
8. Sound line and the negatives: no music, no plastic skin, no gloss, no text.
Then the tail: realism and "Authentic ancient Indian epic design only…" (`FRAME_TAIL`).

## 8. Not adopted
- Cropping or scaling to hide the ✦ or AI mark: never (B46; Google's terms; honest AI disclosure).
- Tool names, camera brands or film-maker names as magic words: allowed in the owner's own prompts; our generator does not depend on them.
- Parallel agents: one agent at a time (B86).
