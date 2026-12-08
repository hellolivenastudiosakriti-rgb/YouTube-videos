# FRAME_RULES: how every frame is asked for, checked and picked (continuity, camera, light, composition)
id: HT1-FRAME-RULES · version: 1.1 · date: 2026-12-08 · status: READY

The owner's order (8 Dec; B79): every frame keeps continuity and likeness across scenes so the cut is seamless, with camera angles, light and composition held in every frame. This page turns `OWNER_VISION.md` into the steps for each Flow job. It sits on top of `BRAIN_SEED/FIX_PACK_8DEC.md` (the hall map §A, the canon checks §B, the object locks §C, the row fixes §D, §G).

## 1. The prompt = scene block + shot line + the shots.csv prompt (pasted exactly)
Write the scene block and the shot line as a prefix, then paste the shots.csv `frame_prompt` unchanged after them. Log every prefix in `qc_log.csv` (row, prefix, refs, pick).

**Scene block, the dice hall (every HALL frame, word for word):**
> Continuity: the same hall as the first attached image: a long hall of golden pillars and crystal arches, galleries of kings on rising tiers on both long sides; at its centre a square gaming court sunk three steps, polished stone with gold inlaid lines around a dark carpet, a low dark gaming board on the carpet. Kauravas on screen-right, Pandavas on screen-left; the elders on separate golden lion-thrones on a low stone dais at the screen-right rim (Bhishma nearest the court, then Drona, then Vidura). Light: hard late-afternoon sunbeams from high screen-right through the crystal arches, haze in the air, warm amber bounce from the floor; faces lit by this light.

**Scene block, the field (every FLD frame, word for word):**
> Continuity: the same Kurukshetra plain and the same chariot as the attached images: Arjuna's chariot with four white horses, the ape banner, and a silver-white dome canopy on four carved pillars, centred over the rear platform and fully in frame above Arjuna. Arjuna in bronze armour with gold trims, the tall dark bow Gandiva with gold bands at the grip and tips, as in the attached plate. Light: first dawn, the sun rising at screen-right behind the Kaurava host, the Pandava side lit from the front, a gold rim light, ground mist and lifted dust, a cold blue sky (scene_dna FIELD).

**Shot line (fill in from shots.csv and `shot_design.csv`; one sentence each):**
1. Size and lens: e.g. "Medium close-up, 85 mm, shallow depth of field, focus on her eyes, the hall soft behind."
2. Angle and height: low for power, high for defeat, eye level for truth.
3. Composition: subject on a third line (say which), a foreground layer (a pillar, a shoulder, dust), the background named; the eye line toward the next shot's subject.
4. Who is where (from the map), what they wear at this moment (FIX_PACK §G), what they hold (`SIGNATURE_OBJECTS.csv`).
5. The join: "The frame opens where <previous shot> ends", with the same screen direction.

## 2. The reference stack
First ref = geography (HALL-12 for the hall; FLD-03 or FLD-05 for the field). Then the faces (the owner's DRP and ARJ portraits, the locked sheets). Then the object plates (OBJ_GANDIVA, OBJ_CHARIOT_ARJUNA, OBJ_DICE, the conches). At most as many as Flow takes; geography and faces never drop.

## 3. Before submit (the DIRECTOR ticks all)
- [ ] scene block word for word
- [ ] shot line names size, lens, depth, angle, composition, who/where/wears/holds, the join
- [ ] shots.csv prompt pasted exactly after it
- [ ] refs in the order of §2
- [ ] the moment's costume state (grand before the loss; bare-headed after the dice; bare-chested only from HALL-15)

## 4. Picking (4 variants; reject any variant that fails one line)
1. **Geography:** pillars, court, carpet, board, dais, thrones, the field and the chariot match the first ref.
2. **Light:** the sun from the same side as the scene block; shadows agree; no face lit from nowhere ("pasted in" = reject).
3. **Likeness:** each face matches its portrait; hair, beard, braid, marks the same.
4. **Costume and objects:** grand; the right state for the moment; the same garment colour, armour colour (bronze), bow, dice, banner as before.
5. **Camera:** the size, angle and lens asked for; horizon level unless the shot asks for a tilt.
6. **Composition:** the subject on its third or a deliberate centre; a foreground layer; clean edges, no cut-off heads or hands at the frame edge.
7. **Realism:** looks filmed: skin pores, fabric weave, metal wear, real smoke and dust; never painted, plastic, cartoon or game.
8. **Join:** it cuts cleanly from the frame before and into the frame after (put them side by side).
9. **Dignity:** CANON_POLICY §4.1 as amended by the owner (8 Dec): no hand on Draupadī's body, she holds her garment; a bare shoulder only where FIX_PACK allows.
10. **Clean:** no text, no logo, no extra limbs or fingers, no modern object, the ✦ mark untouched (B46).

None passes: one more round of 4 with the same prompt; still none: save the best, write `FLAG <shot>` with the failing line numbers.

## 5. After each pick
Put the pick next to its neighbours in the storyboard (`python tools\storyboard.py --cut TEASER --embed`) every 4 frames and look at the row as a sequence: if a cut jumps (light side, carpet, thrones, armour), remake the weaker frame.

## 6. The frame audit (B82, the owner: "detailing 100%")
A frame is judged with its neighbours, never alone. Before FRAME OK, agent 08 (qc-inspector, opus) opens `storyboard.py --audit <CUT> --embed` and checks the row against `CINEMA_CRAFT/STORY_STATE.csv` (who is in frame, where they sit, the board, costumes, hair) and against master, before and after. Typical misses the owner caught on 8 Dec:
- a background that is not the master's (row 4);
- seats that move between two cuts (rows 5-6);
- new players at the board after the game (rows 16, 19);
- people who vanish because the camera would see them (rows 17, 28);
- a cartoon face or broken hands (row 27).
One NO = REDO. The maker never audits its own frame.
