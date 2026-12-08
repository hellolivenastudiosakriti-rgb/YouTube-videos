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
