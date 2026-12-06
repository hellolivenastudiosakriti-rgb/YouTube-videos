# LOOK_BIBLE: picture rules for the teaser and trailer
id: HT1-LOOK · version: 1.5 · date: 2026-12-06 · status: READY

Standard: a colossal-budget live-action Indian epic. Real actors, real silk, cotton, gold and carved stone, motivated light, deep atmosphere. Every prompt in `shots.csv` already follows these rules; this page is for checking frames and for any repair.

**Grand Look (owner, 6 Dec; B59-B63):** real physics, mythic scale. Hosts to the horizon, formations by the CE day, chariots built for two, halls as large as the CE makes them, the effects ladder L0-L2 and each warrior's colour: `CINEMA_CRAFT/GRAND_LOOK.md`. Where an older line here is smaller, that page wins.

## 1. Twelve look rules
1. **Scale ladder.** Each unit has one wide that shows the world: HALL-12 (the sabhā), RISE-01 (the arena), FLD-01 (two armies, aerial), EXL-12 (the court flooded with light), WAR-03 (the wheel formation from above). Intimate shots earn their power from these.
2. **One moment per picture.** A frame is a single instant; the motion prompt carries the change (MB2 §8).
3. **Motivated light, named in every frame.** Hall: one slanting late-afternoon sunbeam through lamp smoke. Field: dawn sun low at screen-right. Night: one clay lamp. Khāṇḍava: firelight and storm. Embassy: light from the envoy's body.
4. **Depth in three layers.** Foreground texture (lamp, rail, banner edge, dust), the subject, a deep soft background (pillars, armies, banners).
5. **Atmosphere is texture.** Lamp smoke (hall), dust (field, war), mist (lake), steam (Khāṇḍava), embers (cards). Never in a calm interior a battle word (MB2 §8).
6. **Screen direction** (CE 6.20.5): Pāṇḍavas screen-left facing right; Kauravas screen-right facing left; the sun rises screen-right behind the Kauravas. The dice hall keeps the same sides. A turn is shown as a profile, never a back (MB2 §8).
7. **Lens language.** 24 mm for scale; 35 mm for action and groups; 50 mm for two people; 85 mm for faces; 100 mm macro for objects (dice, the hand on the bow). Never a fish-eye.
8. **One camera move per shot,** agreeing with the end picture: slow push-in for a revelation, crane for scale, track along rows, a slow pull back to reveal, static for a small far figure (a push toward a tiny figure turned it into a deity picture, MB2 §8). Never "tripod" or "locked-off".
9. **Slow motion only at peaks** (Craft v2, owner OK 5 Dec): HALL-01 (dice), HALL-13 (the hand), FLD-04 (the bow slips), FLD-10 (the conch), FLD-11 (the draw), EXL-04 (sand), RISE-03 (the target), WAR-10 (maces), WAR-11 (elephants), WAR-14 (the arrow), and their 9:16 twins; never in a dialogue shot. Each plays 1.5-2.5 s in the cut, so it still lands as a peak. The list is `SP_SLOWMO` in `CINEMA_CRAFT/camera_library.csv`; `check_kit.py` enforces it.
10. **Colour script** (grade tags, §2): warm amber hall → cool dawn → white-gold vision → black-ember night → bright rise → grey exile → white-gold embassy → bleached war dust → orange night battle → molten-gold title.
11. **Letterbox** 2.39:1 for drama; it opens to full 16:9 on scale and vision shots (`letterbox` column), the way large-format moments open up. Cards and the title are full frame. Vertical masters have no letterbox.
12. **Identity is sacred.** Plates attached to every frame that shows a character, a chariot, a bow, a conch or a banner (counts drift without them). Locked faces never change across shots or ages.
13. **Hidden joins** (Craft v2): six shots end on an in-camera fill: dust (FLD-01, EXL-01), a pillar (HALL-04), a body crossing the lens (HALL-09), a light flare (FLD-07, FLD-11). The next shot wipes or flashes out of it. The edit never dips to black (MB2: no black blinks).

## 2. Grade tags (the look each unit must match)
| Tag | Look | Units |
|---|---|---|
| HALL_AMBER | warm amber highlights, deep brown-black shadows, rich gold, natural skin, slight haze | HALL |
| FIELD_DAWN | cool grey-blue shadows, warm orange rim from the sun, dust lifted | FIELD |
| FIELD_VISION | highlights bloom to white-gold, shadows lift, slight halation | FLD-07, FLD-08 |
| NIGHT_EMBER | near-black with one warm lamp key; blacks crushed but with detail; more grain | NIGHT |
| RISE_NOON / MAYA_GOLD | bright clean saturated silk / gold and crimson with glittering reflections | RISE |
| KHANDAVA_DUSK | orange fire against blue-black storm, white steam | RISE-05, 06 (ALT) |
| EXILE_GREY / HIMALAYA_COLD / LAKE_DUSK | desaturated grey-brown / blue-white snow, gold only on the hunter / lilac sky, silver water | EXILE |
| EMBASSY_LIGHT / COURT_COLD | neutral morning then white-gold bloom / cool neutral, black-gold costume | EXL-12, EXL-14 |
| WAR_DUST / WAR_NIGHT / WAR_SUNSET | bleached ochre, hard contrast, bronze accents / orange torchlight on blue-black / blood-orange sun, black silhouettes | WAR |
| TITLE_GOLD | core #FFB23F, edge #8A4B12, void #050505 | cards, title |
**Grading in post is matching, not restyling:** fix exposure, white balance and saturation between neighbours so a cut does not jump. No look LUT on top of the generated look. A light uniform grain in the final master is allowed to hide banding in NIGHT and on the cards.

## 3. Typography (BUILD_SPEC §4 builds it)
- **Title "महाभारत":** Rozha One (open licence), molten-gold gradient #FFE3A6 → #FFB23F → #C9741E → #8A4B12 with a warm glow, on the ember plate. The five aksharas म · हा · भा · र · त appear one by one on the five drum hits of SFX_TITLE_HITS. In the teaser the title is sung (B68): म, हा and भा on the first three of four hits, र and त together on the fourth.
- **Cards:** Tiro Devanagari Hindi, the same gold, centred, about 104 px at 1080p; one idea per card; readable on a phone in 1.5 s.
- **Release card:** "भाग १ — जल्द" plus a small line "महाभारत के समीक्षित संस्करण (BORI) पर आधारित" in Noto Sans Devanagari.
- **Disclaimer:** white Noto Sans Devanagari on pure black, Hindi above English, room tone only (DISCLAIMERS.md design).
- **Subtitles:** Noto Sans Devanagari (Nirmala UI on Windows), white with a soft dark shadow; on 16:9 inside the lower letterbox bar; on 9:16 at about a quarter of the height from the bottom (clear of the Shorts and Reels buttons).
- Never any text inside a generated frame or clip (prompts say so).

## 4. Frame checklist (LOOK_DESIGN makes, RED_TEAM checks)
- The right plates attached; the [TAGS] mapped (BUILD_SPEC §1).
- Faces: age, skin tone, beard, marks (Sahadeva's mole on the same cheek as his LOCKED portrait, B48; Bhīma clearly the biggest; Arjuna warm medium-brown, clean-shaven with a thin moustache, the only brother without a beard (B54); Draupadī warm golden-brown with blue-black curling hair (C4, B53); Dhṛtarāṣṭra's eyes open and clouded).
- Counts: four horses per chariot, one bow, one discus, two dice, five Pāṇḍavas, two tusks and one trunk per elephant, two arms on every god in Handoff 1.
- Light and place match the neighbours (`continuity.csv`); the dark sky stays plain; no stars at night unless written.
- Seats (B57): in the dice hall every elder and king sits on his own seat, never on steps: the elders on lion-thrones on the dais at screen-right (Bhīṣma nearest the centre, then Droṇa, then Vidura), the kings on golden seats on the galleries (CE 2.53.17-19). Arjuna's chariot is always the plate made from the frames the owner chose (B55).
- Costume per `assets.csv`; Draupadī per `CANON_POLICY.md` §4.
- No text, no logos, no modern objects, no Roman or Greek look (temple jewellery, uttarīya, dhoti, mukuṭa, kavaca). Kings and nobles wear draped silk and gold crowns, never Mughal or Rajput court coats (B47); a lamp is an open clay diya (B49).
- Full-bleed 16:9: if Flow letterboxes a frame, take another variant (never crop a face).

## 5. Portraits and plates
- Characters: waist-up portrait on plain mid-grey (the `prompt` column), then the full-body costume plate (`prompt_full`). Variants (age, costume phase) are made from the approved base with "same person as the attached X reference".
- Objects, animals and places: plate prompts in `assets.csv`; places have a wide master and a reverse angle.
- Rejected as "prominent people" on upload: use another variant of the same portrait; never an altered picture.
- After the owner's OK a plate is LOCKED (`BRAIN/ASSETS.csv` status) and is attached, unchanged, to every frame that shows it.

## Camera and light libraries (added 5 Dec)
The full camera grammar (75 terms) and lighting styles (47, with period versions) are in `CINEMA_CRAFT/`. Every shot's size, angle, lens, move and lights are in `CINEMA_CRAFT/shot_design.csv`; face lighting per character: Draupadī Rembrandt (through the jali in the question), Bhīṣma top light, Dhṛtarāṣṭra split light, Kṛṣṇa butterfly light (never underlight), Śakuni short light, Duryodhana rim light, the empress in clamshell light.
