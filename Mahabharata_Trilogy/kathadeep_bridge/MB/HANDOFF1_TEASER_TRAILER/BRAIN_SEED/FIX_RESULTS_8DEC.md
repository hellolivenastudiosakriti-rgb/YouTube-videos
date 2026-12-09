# FIX RESULTS · 2026-12-08 · laptop (FIX_PACK_8DEC.md done in order)
id: HT1-FIX-RESULTS-8DEC · version: 1.0 · date: 2026-12-08 · status: READY
Text only. Images stay on the laptop in `<MB>\media\` (never in git). Every pick is in `media\qc_log.csv`; all variants are in `media\frames\takes\owner_refs_8dec\`, and old frames are kept there as `*_before_*`.

## 1 Plates (new locks, both checked)
| Lock | File | From | Note |
|---|---|---|---|
| OBJ_GANDIVA | `media\plates\OBJ_GANDIVA.png` (r1 A) | F-TT-FLD-04 | whole bow; small gold bosses on the limbs; gold bands at the grip and tips. Flow title: "Dark bow standing upright". The old plate is kept as `_old_before_8dec`. |
| OBJ_CHARIOT_ARJUNA | `media\plates\OBJ_CHARIOT_ARJUNA.png` (r1 B) | F-TT-FLD-03 + FLD-05 | silver-white dome canopy on four pillars, centred over the rear platform; ape banner; four white horses. Flow title: "Golden carved wooden war chariot". The old plate is kept. |

**Note:** the frames show the canopy dome as **silver-white**, not gold (FIX_PACK §C said "golden"). The plate keeps what the frames show.

## 2 Hall rows (owner review 8 Dec)
| Row | Frame | Pick | What changed |
|---|---|---|---|
| 4 | HALL-02 | r4 A | dice are nuts (described in text; cube dice rejected); in the sunken court |
| 6 | HALL-03 | r3 C | new Arjuna face. FLAG: the board is a raised inlaid table, not the low board of HALL-02 |
| 7 | HALL-04 | r3 A | Bhishma in his full white-gold hall costume |
| 9 | HALL-06 | r3 A | light and depth fixed in the chamber |
| 10 | HALL-11 | r3 B | the five stand beside the board (no chairs) |
| 12/14 | HALL-07 | r3 C | Bhishma's costume; Drona on the next throne |
| 13 | HALL-10 | r3 C | the five stand at the left edge; Draupadi in the centre |
| 16 | HALL-15 | r3 A | the five sit on the court floor |
| 17 | HALL-16 | r3 A | on the court floor, never a balcony |
| 19 | HALL-08 | r3 C | the court and kings stay visible behind Bhima |

## 3 Field rows
| Row | Frame | Pick | What changed |
|---|---|---|---|
| 27 | FLD-05 | r4 B | camera pulled back; whole canopy in frame centred over him; beard and face kept. r3 rejected (it lost the beard), so ARJ_H_NEW is now attached as the third ref. |
| 28 | FLD-06 | r3 D | Krishna under the canopy line with the whole dome in frame. The old FLD-06 is not in the Flow project, so this one was made fresh from the chariot plate + FLD-03 + KRS_B. |
| 30 | FLD-08 | r4 C | K11 kept; canopy moved over Arjuna; a weapon in every arm; the discus spins with fire. Flow title of K11: "Archer standing in chariot…" (search "Archer"). B rejected (two canopies). |
| 31 | FLD-09 | r3 B | full chariot in 3/4 view; he bends and lifts Gandiva from the floor; no flexing. FLAG: he stands just forward of the canopy line. |

## 4 Flow events today
- **"Unusual activity":** once (HALL-04). Retried after 30 s and it worked.
- **"Failed", no charge:** three jobs (FLD-05 r4, FLD-08 r4, FLD-09 r3). Each was retried with the tile retry buttons after 30 s, and each worked.
- No JavaScript was used on the page. One job ran at a time.
- The "Running low on credits" banner is still showing.

## 5 Open
1. **Owner check:** the new storyboard (`media\pages\STORYBOARD_TEASER.html`, rebuilt 8 Dec evening).
2. **Optional HALL-03 redo:** the board must match HALL-02 (low dark board with nut dice).
3. **FLD-09:** redo only if the owner wants Arjuna fully under the canopy.
4. **Video pass (row 30):** the discus must turn in the clip. Row 22: Bhishma's conch must be big and lion-like (SOUND).
5. **Gandiva in other scenes:** every Arjuna frame from now on attaches OBJ_GANDIVA; other heroes' bows get plates the same way.
6. **Flow assets missing:** F-TT-HALL-01/04/08, OBJ_DICE, F-TT-FLD-06/08 are not in the project and cannot be uploaded (no file input). Use the Characters and the auto-titles instead.

## 6 Re-check with the FRAME_RULES §4 10-line test (laptop, after B79)
Armour lock: bronze with gold trims in every field frame (owner, B79). Line numbers are those of FRAME_RULES §4.

| Row | Frame | Verdict | Failing lines / note |
|---|---|---|---|
| plate | OBJ_GANDIVA | PASS | |
| plate | OBJ_CHARIOT_ARJUNA | PASS | |
| 4 | HALL-02 | PASS | Shakuni grand; nut dice on the low board; court steps behind; light from the right. |
| 6 | HALL-03 | **FAIL 1**; line 4 HOLD | Raised inlaid table, not the low HALL-02 board. CONFLICT: the shots.csv prompt for TT-HALL-03 (pasted exactly) says the ornaments are already lost (2.58): bare-headed, no jewellery. That is what the frame shows. The owner's B79 order wants crowns and jewels. HALL-03 waits for the owner/Brain decision. |
| 7 | HALL-04 | **FAIL 2** | The beams come from high screen-left; the scene block says screen-right. Costumes and thrones pass. |
| 9 | HALL-06 | PASS | Chamber kept; light from the lattice at screen-right; fully covered; braid. |
| 10 | HALL-11 | **FAIL 1** | Raised dark block board on bare stone, no carpet. The HALL-02 board is low, on the carpet. Standing, bare-headed and no jewels all pass. |
| 12, 14 | HALL-07 | **FAIL 1, 4** | Drona sits on the court side of Bhishma (HALL-04 has Bhishma nearest the court). Bhishma's right shoulder and arm look bare; D-0803 says the upper cloth goes over both shoulders. |
| 13 | HALL-10 | PASS | Wide shot; the five at the screen-left edge; she is alone in the centre; light from the right. |
| 16 | HALL-15 | PASS | Seated on the floor, bare-chested, garments beside them. (Small figures at the board on the right: check in the video pass.) |
| 17 | HALL-16 | PASS (revised) | First marked FAIL 3. The shots.csv prompt itself asks for blue-black hair with strands torn loose, so the frame follows the text. In sequence it reads bluer than HALL-06: optional remake only. |
| 19 | HALL-08 | **FAIL 4** | The men at the board on the right (the Kaurava side) look bare-chested; the Kauravas must stay grand. |
| 22 | FLD-03 | **FAIL 3, 4** | Arjuna's face comes from the raw owner image, not the ARJ_H portrait (open since 8 Dec). Armour is bronze (pass). |
| 27 | FLD-05 | **FAIL 4** | Gold armour and white silk; must be bronze. |
| 28 | FLD-06 | PASS | Krishna at the reins, no weapon, under the canopy. |
| - | FLD-07 | PASS | The owner's favourite; the bronze armour is the lock. |
| 30 | FLD-08 (K11) | **FAIL 4** | Arjuna (small, from behind) wears gold armour. Edit the armour only to bronze; keep the rest. |
| 31 | FLD-09 | **FAIL 4** | Gold armour. The canopy-line flag still stands. |
| - | FLD-11 | **FAIL 4** | Gold armour and crown. |

**Redo order:** (HALL-03 on hold) → HALL-04 → HALL-07 → HALL-11 → HALL-16 → HALL-08 → FLD-03 → FLD-05 → FLD-08 → FLD-09 → FLD-11. The storyboard is rebuilt after every 4 picks.

## 7 Redo results (laptop, after B79)
Every job: the FRAME_RULES scene block, a shot line, then the shots.csv prompt pasted exactly; refs in §2 order; 4 variants; the §4 test. All picks are in `media\qc_log.csv`; old frames are kept as `*_before_b79.png`.

| Row | Frame | Pick | Result |
|---|---|---|---|
| 6 | HALL-03 | - | **HOLD** (see the conflict in §6). Not remade. |
| 7 | HALL-04 | r4 C | PASS. Beams now from screen-right; Bhishma's cloth over both shoulders. |
| 12, 14 | HALL-07 | r4 B | PASS. Drona on the far side; Bhishma covered. |
| 10 | HALL-11 | r4 D | PASS. Low board flat on the carpet with nut dice; the five standing. |
| 19 | HALL-08 | r4 C | **FLAG line 4.** Kauravas now crowned, but two standing Kauravas are still bare-chested. r5 did not do better (A/C AI badge). |
| 22 | FLD-03 | r6 C | PASS. ARJ_H face and beard; dark bronze armour; gold diadem. r5 had bright gold armour. |
| 27 | FLD-05 | r5 C | PASS. Bronze armour; brown upper cloth as in FLD-07. |
| 30 | FLD-08 | r5 A | PASS. Bronze armour only; under the canopy; the rest kept. |
| 31 | FLD-09 | r4 C | PASS on armour. **FLAG** (still): he stands at the front edge of the canopy line. |
| - | FLD-11 | r3 D | PASS. Bronze armour and crown; Gandiva with bosses. |

**Sequence check (storyboard rebuilt 8 Dec, 13:14):**
- Hall: the light reads from the upper right throughout. Two jumps remain: HALL-03 (raised table, on hold), and HALL-16's blue hair against HALL-06.
- Field: the armour is bronze in every frame, the light comes from the right, and the canopy is silver-white. Two jumps remain:
  - the crown: FLD-05 wears a bright gold sun-diadem, while FLD-07 and FLD-11 wear a bronze crown;
  - FLD-09: the canopy line.

**For the Brain:**
1. The shots.csv FLD prompts say "gold armour" (FLD-03 also says "sun-bright gold diadem"). The lock is bronze. Pasted exactly, the text pulls the armour back to gold; FLD-03 r5 came out gold. Please change shots.csv to "dark aged bronze armour with gold trims".
2. HALL-03: the shots.csv prompt (ornaments already lost) and the B79 order (crowns and jewels) conflict. Owner to decide.
3. Lock the crown, the same in every field frame: the bronze crown of FLD-07, or a gold diadem?

**Flow today (B79 jobs):**
- "Unusual activity": once (FLD-03 r5). Retried after 30 s and it worked.
- "Failed", no charge: a few jobs. Each was retried and worked.
- No JavaScript; one job at a time.
- Credits are low.

## 8 Cloud B80 redo (laptop, 8 Dec afternoon)
Prompts were pasted from the B80 shots.csv as they are: bronze armour with gold trims, a dark-bronze kirita crown with gold rays, and Arjuna's short neat beard.

| Row | Frame | Pick | Result |
|---|---|---|---|
| 6 | HALL-03 | r5 A | **FLAG line 1.** Bare-headed, no jewels, silk upper garments, bearded Arjuna, nut dice: all pass. The board is still a carved table on short legs, lower than before but not the flat HALL-02 board. In both rounds the low plain board came only in a variant with the AI badge (r5 D). |
| 22 | FLD-03 | r7 C | PASS. Dark-bronze kirita crown as in FLD-07; pose and conch kept. |
| 27 | FLD-05 | r6 C | PASS. Dark-bronze kirita crown; brown upper cloth; beard. |
| 19 | HALL-08 | r4 C (kept) | **FLAG line 4 stays.** The round with the owner's prefix still showed bare-chested men on the Kaurava side (B, C); A and D had the AI badge. |
| 17 | HALL-16 | - | Optional; not done, so that Flow could stop for the day. |

**Sequence:** FLD-03, 05, 07 and 11 now share one crown and one bronze armour. The one jump left is HALL-02 → HALL-03 (the board).

**Flow:**
- "Unusual activity" came on the first submit of every job this afternoon (HALL-03, FLD-05, FLD-03, HALL-08; the HALL-03 second round went through without it).
- Each time I waited 30 s and retried once, and every retry worked.
- Flow stopped for the day after HALL-08, so HALL-16 was not made.

**For the Brain:**
- HALL-03 board: the text with a ref alone does not get rid of the table. Suggestion: start from the HALL-02 frame itself (the board is already right there) and change the people, not the board.
- HALL-08: the edit keeps the bare-chested men from the ref. Suggestion: a fresh frame from HALL-12 + BHM_D rather than an edit.

## 9. B82 laptop: storyboards and animatics, no Flow (8 Dec evening)

Checked:
- Pull merged; check_kit says READY. The pack `MB_TEASER_PACK_2026-12-07_v3.zip` is not in the project folder or in Downloads, so it was not extracted. `MB/PACK/` has only PACK.csv and README.md.
- Storyboards: TEASER has 37 rows and 30 of 30 frames. TRAILER has 62 rows and 22 of 56 frames.
- Animatics:

| Edit | Length | Missing | Shot frames missing | Sound |
|---|---|---|---|---|
| TEASER | 95.0 s | 39 | 0 | All voice, music and sfx; plate TT-GFX-01 |
| TZ_PUKAR | 29.3 s | 15 | 0 | Rest is sound and plate TT-GFX-01 |
| TZ_PRASHN | 40.9 s | 17 | 0 | Rest is sound and plate TT-GFX-01 |

- The Hindi and English srt files are written next to each mp4.
- The trailer's missing frames, in edit order (34):
  - TT-NGT-02
  - TT-RISE-01, TT-RISE-02, TT-RISE-03, TT-RISE-04, TT-RISE-07
  - TT-HALL-09
  - TT-EXL-01, TT-EXL-03, TT-EXL-04, TT-EXL-02, TT-EXL-05, TT-EXL-06, TT-EXL-07, TT-EXL-08, TT-EXL-09, TT-EXL-12
  - TT-WAR-02, TT-WAR-01, TT-WAR-11, TT-WAR-03, TT-WAR-13, TT-WAR-04, TT-WAR-05, TT-WAR-06, TT-WAR-08, TT-WAR-09, TT-WAR-10
  - TT-NGT-05, TT-NGT-06
  - TT-WAR-07
  - TT-NGT-04, TT-NGT-07
  - TT-EXL-14

Next Flow day (one job at a time):
1. HALL-03: an edit of the HALL-02 frame. Keep its low board and change only the people.
2. HALL-08: a fresh frame from HALL-12 + BHM_D.
3. The trailer's missing frames, in the order above.

Not done: the trailer animatic. It waits for the trailer sound pack v4. All three animatics are silent until the v3 pack is in place.

## 10. The owner's notes on B82 (8 Dec, evening; the laptop's words, from Hindi)

1. **Throne behind a player.** "Never a throne behind a player" is not a blanket ban. The background must fit the scene, and the frame must look good and seamless from any camera angle. The far throne and stairway in the master are part of the hall and stay where the scene asks for them.
2. **The two standing Kauravas look alike.** Make character refs for Duryodhana and Duhshasana if they are missing, and attach them.
3. **Keep the cast small.** Use only as many people as the scene needs, so that every person still looks right when Vids makes the clip. How many characters Vids can hold is not known yet; it will show when the clips are made. Do not stand extra people in a frame.
4. **When a Flow job fails.** Wait 30 s, rephrase the prompt a little and resubmit. The old retry-once rule does not apply to failed jobs.
5. **Edit prompts.** The owner does not need the edit wording. What matters is that each frame is adjusted so the next shot follows properly.
6. **Seamless.** Every cut in the teaser must be seamless and keep changing, so the teaser is a joy to watch. Pieces of the teaser and the whole trailer will later sit inside the film, so the continuity must hold there too. Think ahead to what the script needs before and after each scene.
7. **HALL-16 hair.** Her hair is black, not blue-black. Colour shifts from camera or light are fine; the grade can handle those.
8. **Detail.** Every frame is super ultra hyper-realistic, with 100% detail and every small thing checked. No frame may fail.
9. **Credits.** Do not worry about the low Flow credits; the clips are made in Google Vids.
10. **Order of work.** Finish the frames, then the final teaser storyboard, then the animatic with sound for the owner. After that, the bundle goes to the cloud.

## 11. B82 laptop results (8 Dec, evening)
All 8 orders done on Flow, one job at a time; agent 08 audited every pick (qc_log.csv has every round).
| # | Row | Shot | Pick | Verdict |
|---|---|---|---|---|
| 1 | 5 | HALL-12 | b82r1 D | PASS |
| 2 | 4 | HALL-02 | b82r4 C | PASS (after 3 REDO rounds; Kaurava pair plate added as ref) |
| 3 | 6 | HALL-03 | b82r2 C (edit of r1 D) | FLAG line 6: board corner touches right edge; framing-only edit (r3) gave the same frame |
| 4 | 16 | HALL-15 | b82r3 B | PASS |
| 5 | 17 | HALL-16 | b82r1 C, cropped 100-1200 x 50-669 | PASS after crop; black hair, loose (as DRP_C portrait), five soft at screen-left |
| 6 | 19 | HALL-08 | b82r1 C | PASS with FLAG: 3 brothers visible; Kaurava left/right order swapped vs row 16 |
| 7 | 27 | FLD-05 | b82r2 B | PASS (five fingers; Hanuman banner on pole; drape + mala) |
| 8 | 28 | FLD-06 | b82r1 B | PASS with notes: Krishna faces front; canopy carved gold; horses now at left |
New ref made: KAURAVA_PAIR_r1_B (media/takes/b82): Duryodhana crimson + black-gold sash, bearded; Duhshasana green + emerald crown, moustache. Duhshasana's look is a creative gap (no text detail) - owner to approve.
Previous frames are kept as media/takes/owner_refs_8dec/F-TT-<shot>_before_b82.png.
The ✦ Flow mark is left untouched on every frame (B46).

### 11b. Full 30-row audit (agent 08) and fixes
First pass: 14 PASS, 13 FLAG, 3 REDO. REDO fixes:
- HALL-08 -> b82r2 C: four brothers visible; PASS. Flow put an "AI" badge on the carpet; covered with the same carpet (✦ untouched).
- FLD-06 -> b82r2 C: silver dome as row 27; Krishna glances back (~20°), not a full over-shoulder turn; FLAG.
- FLD-02: Bhishma's bow is dark, the must says white. The frame is not in the Flow project and no upload is possible from the laptop tools; FLAG for the owner.
Open FLAGs for the owner: Kaurava costume order (row 5 master shows two crimson; row 16 swaps sides vs rows 4 and 19; row 15 pulling sleeve crimson); board looks differ in rows 2-3 and 8; rows 12/14 double ✦; FLD-03 and FLD-08 look painted; FLD-07 gold bow vs dark Gandiva; NGT-03 no visible tear; HALL-03 board corner at edge.
Animatic with pack sound: media/TEASER_animatic.mp4 (95.0 s, 0 missing, 0 warnings).

## 12. B83 laptop: all 29 teaser clips on Vids, the teaser cut (8-9 Dec night)
Conch: media/sfx/SFX_CONCH_BHISHMA.wav = the PACK conch pitched down (~800 -> ~360 Hz), longer hold, echo; level -24 -> -18 LUFS in sounds.csv and EDIT_TEASER/sound.csv. PACK file untouched.
Frame fixes (local, before the clips): HALL-14 sleeve green (Duhshasana), HALL-12 right Kaurava dark green, FLD-07 Gandiva darkened. Backups in media/takes/owner_refs_8dec/*_before_b82*.png. ✦ untouched.
Clips: Vids (Omni, 1080p, Animate from the frame, the shots.csv motion prompt pasted exactly), three batches, cut on scene changes into media/clips/TT-<shot>.mp4; batch files in media/takes/vids_w1..w3. qc_clip: 28 PASS, 1 FLAG (HALL-07 "freeze" = the still grandsire). Grids: media/review/b83/<shot>_grid.jpg.
Rephrased once: FLD-10 was refused ("against our terms"); "blows the conch ... blast" -> "sounds the white conch shell ... long deep note"; passed. Retake: HALL-02 (take 1 froze 0-1.2 s; kept as takes/vids_w1/TT-HALL-02_take1_freeze.mp4).
Teaser: media/TEASER_preview.mp4 (draft, film finish) 95.00 s, -14.07 LUFS, TP -1.5; 0 missing; 8 warnings = ON lines use the clip's own voice (no STS yet). Phone copy media/review/TEASER_preview_v2_small.mp4.

### 12a. Lip sync (checked: faster-whisper medium STT + voice energy + lip strips)
| shot | line heard | voice (s) | lips | in-point |
|---|---|---|---|---|
| HALL-02 | जितम् | 0.77-1.45 | open 0.7-1.1, then smile | 0.47 |
| HALL-03 | ऐसी पांचाली को दाँव पर लगाकर, मैं खेलता हूँ सौबल (exact) | 1.4-3.4, 5.8-7.0 | move with both parts | 1.25 (clip has a hard cut at 1.2 s) |
| HALL-05 | जितम् | 1.4-2.1 | open on the word, smile after | 1.10 |
| HALL-06 | सभा में उस जुआरी से पूछो… स्वयं को या मुझे? (exact) | 1.2-8.5 | move | 0.90 |
| HALL-07 | धर्म सूक्ष्म है, मैं तुम्हारे प्रश्न का उत्तर नहीं दे सकता (exact) | 1.3-2.5, 3.7-5.9 | small but in time (1.8, 3.8-5.4 s); eyes lift at the end | 1.00 |
| HALL-08 | इस पापी की छाती चीर कर मैं इसका रक्त पियूँगा | 1.1-6.0 | move | 0.76 |
| HALL-16 | गोविन्द | 1.6-3.0 | move | 1.32 |
| FLD-05 | राज्य से हमें क्या, गोविंद, भोगों से क्या, जीवन से भी क्या (exact) | 1.2-7.4 | move | 0.92 |
FLD-07 has muffled garbage speech at 5-8 s although the prompt says no voices; not heard in the edit (native audio is used only on ON rows).

### 12b. Picture vs prompt (checked on 12-frame grids)
Match: HALL-01, 04, 06, 08, 10, 12, 13, 14, 15, 16; FLD-01, 02, 04, 05, 06, 07, 08, 09, 10, 11; WAR-14; NGT-03 (tear 4-8 s).
Notes:
- Dice: in HALL-02 and HALL-05 the nut dice turn into cube dice with pips after ~1.5 s. The edit uses the first 2 s only; a retake would fix it.
- HALL-03: Vids put a hard cut at 1.2 s (wide -> MCU). In-point 1.25 hides it.
- HALL-11: faces drift and a ghost frame ~2 s; only 0.1-2.3 s is used. Retake candidate.
- HALL-14: the green sleeve vanishes for ~1 frame near 4 s. The edit uses 3.6-4.9 s, so it may show; check in playback.
- FLD-03: the background changes in the last 4 s (armies -> a camp); the edit uses 0.5-2.5 s.
- FLD-02: the horse count looks uncertain in the last 2 s; the edit uses 0.5-2.5 s.
- FLD-07, FLD-08, FLD-11: end in a white flare; as planned (flash joins).
- FLD-09: the pedestal rise is barely visible.
Guessed, not checked: skin and cloth realism read as live action on the grids; a real check needs full-speed playback by the owner.
Still open: HALL-05 board (mother-of-pearl vs the dark board), HALL-03 board edge, FLD-02 white bow (the clip shows a white bow), FLD-06 Krishna's turn, Arjuna's beard (full in FLD-07/11; the prompts say short neat), STS voices for the 8 ON shots.

## 13. B84 laptop: the owner's 12 teaser notes (9 Dec)
Fixed:
- 0-5 s: the dice rattle runs under the fist shake (0.55-2.25 s); the clacks land at 4.35 and 4.83 s, on the throw and the landing.
- 22-26 s: her line plays at 22.4-23.9 s, on her lips. The low hum under her silent stare was AMB_CHAMBER, a -51 LUFS room tone lifted 21 dB. build_edit v1.9 now lifts a bed at most 12 dB, so the hum is 9 dB lower (about -29 dB).
- 31-34 s: Bhishma's mouth moves only while his voice plays (30.9-31.5 s) and stays closed after that.
- The pull: new clip HALL-14B (Vids) replaces the old rows 15-17. It shows Duhshasana's hand-over-hand pull and Draupadi in one frame, with no tear. The "गोविंद!" cry (L12) is on her lips at 37.3-38.1 s, 4 dB above the voice level (voice/levels.csv). The pull uses SFX_CLOTH_PULL; no wood sound.
- The vow: Bhima, then HALL-08B (Duhshasana holding the cloth taut, 43.3-45.0 s), then Bhima's "रक्त पीऊँगा" with the chest hit.
- Bow slip: 58.9-61.15 s, before the clip starts melting at 2.3 s.
- Arjuna: one unbroken shot, 61.15-68.4 s, with no cut to Krishna.
- Arrow: the hand opens at about 78.8 s and the arrow is on screen at 78.97 s.
- Voices: ElevenLabs STS, one voice per character (Bhima, Bhishma, Draupadi, Shakuni, Yudhishthira, Arjuna).
- Kept the war-dust opening.
Checked: frame sheets at 0, 20, 31 (mouth), 34 (cut), 40, 58, 61 and 77 s; the audio envelope at 0-5, 22-27 and 30-39 s; loudness -13.95 LUFS, true peak -1.5 dBTP; 95.00 s, 0 missing, 0 warnings.
Guessed, not checked: how the cloth-pull and cry sound at full speed (I can measure levels, not hear them); the overall feel of the grade.
Still open: the Vids sparkle mark at the bottom right of the Vids clips; the card zoom-boom and the cinematic grade were not checked again in this build.

## 14. B86 laptop: teaser v2 jobs 0-7 (9 Dec)
- Job 0: DONE. The 11 named agents were copied to the project agent folder. The Gemini Bible's 7 agents were never installed: they sit only inside the extracted Bible folder. KRISHNA_SHYAMA.png, FAV_COSMIC.png and FAV_ARROW.png are in `media/refs/owner_9dec/`, from the Flow project "Gemini Characters". Flow gave jpg; png was made losslessly from it and the jpg was kept.
- Jobs 1-5: FLAG. Flow has no file input (upload opens a native dialog), so neither the current frames nor the owner refs could be attached. The old frames exist in Flow only among dozens of similarly named assets, and the picker preview did not change on hover, so a safe match was not possible. The Flow balance is 57 credits [V]. Suggestion [E]: the owner uploads F-TT-FLD-03/05/09/07/11 and HALL-08B's stack into "Gemini Characters" once; then each edit is a picker job.
- Job 6: FLAG. It waits for jobs 1-5. The HALL-02/05 nut-dice retakes were not made.
- Job 7: DONE (partial). `media/TEASER_v2_preview.mp4`: 95.00 s, -13.94 LUFS, true peak -1.50 dBTP, 0 missing, 0 warnings, built with the B86 edit plan (L-cut = cutaway). The storyboard audit is in `media/pages/AUDIT_TEASER.html` (2 shots have no STORY_STATE row). No new frame was made, so Sanjaya had nothing to audit.
- Checked [V]: the envelope at 20-22 s and 29-31 s shows one voice, with no doubled onset. Guessed [E]: there is no echo by ear; the owner listens.
- Generated files changed by hand: none this time. In B84, `build_edit.py` got AMB_LIFT_MAX and voice/levels.csv.
- Credits: 0 Flow, 0 Vids, 0 ElevenLabs.
