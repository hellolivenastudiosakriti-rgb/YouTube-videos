# TEASER v3 · B89
id: HT1-TEASER-V3-B89 · version: 1.0 · date: 2026-12-09 · status: READY

Owner, 9 Dec: "Haan, v3 do." The teaser and the trailer should reach the quality of the reference trailer the owner sent (a 2:15 Indian epic trailer, studied below).
This file adds to `TEASER_LOCK_B87.md`. Steps 1-3 there still come first (the upload, Duhshasana, the lock sheet).

## 1. What the reference teaches (Brain, measured [V])
| What | Reference | Our v2 | v3 |
|---|---|---|---|
| Spoken lines | 8 in 135 s, about 40 s of speech; one oath runs as voice-over over many shots | 11 in 90 s | 9 (one Jitam, no Bhishma line) |
| Opening | 15 s of fire, black and close details before the first word | dice, 0-5 s | same; the dice and the hall in silence to 6.5 s |
| Middle | grand wide shots of the world (city, palace, crowds) | hall 48 s | hall 42.75 s, Draupadi's plea added |
| Climax | war montage, cuts under 1 s at the peak | 2 shots (draw, arrow) | draw, Karna, the clash, the arrow storm, then black |
| Before the title | the loudness dips (-22 LUFS), then the title hits | music runs to the title | 0.6 s of dead black silence, then the sung title |
| Loudness | -15.3 LUFS integrated, LRA 5.3 (dense, even) | -14 LUFS | -14 LUFS; keep the bed dense, no long quiet holes except the planned silences |
| Ending | the title, then a face-off stinger | the title, then Dhritarashtra | the same (our stinger is the question) |

## 2. The v3 cut (90.0 s + disclaimer), `EDIT_TEASER/edit_plan.csv` 3.0
- **Hall (0-42.75 s):**
  - Dice, the hall, the stake (L02), the elders, "जितम्!" (L03).
  - Her question (L04) and the five; **new: TT-HALL-17**, she is dragged by the braid and cries "मैं आज रजस्वला हूँ… एक ही वस्त्र है… मुझे सभा में मत ले जा!" (L13, CE 2.60.25).
  - She stands alone, the pull + "गोविंद!" (L12), card 1, Bhima's vow (L06) with Duhshasana, card 2.
  - Out: the first Jitam (HALL-02, kept as an alternate) and Bhishma's line (HALL-07, trailer only).
- **Field (44.25-80.6 s):**
  - Armies, the conches, card 3, the bow slips, "राज्य से हमें क्या…" (L07).
  - "कालोऽस्मि…" (L08), **the cosmic form, owner's v2 image** (L09, 4.5 s), he rises, the draw.
  - **New: TT-WAR-08**, Karna draws (1.3 s); **new: TT-WAR-15**, the two astras meet in the air (2.5 s, CE 8.67.8-11).
  - The arrow storm (WAR-14), **0.6 s black**.
- **End:** the sung title "महाभारत", "भाग १ — जल्द", Dhritarashtra's question, the disclaimer.

## 3. Laptop jobs added to step 4 of `TEASER_LOCK_B87.md`
1. **Lock sheet:** add KRN_E (Karna at war) and OBJ_CHARIOT_KARNA. If they have no picture yet, make them from `assets.csv` (portrait, then the plate) before the sheet.
2. **FLD-08:** start from the owner's v2 cosmic image (black hole, golden weapons). Two edits, one at a time:
   - "Keep everything; the four horses are white and stand still."
   - "Keep everything; both armies stand still in their ranks; one orange banner with an ape emblem on the chariot."

   Then the clip from the row's `motion_prompt`: everything is still but the ring of light round the black hole and the low dust; no lightning, the mouth stays closed.
3. **HALL-17:** frame from its row, then the clip (Vids, 8 s, the line exact).
   - Dignity: only her face, the braid pulled out of frame and the shadow of the man; no hand on her.
   - Agent Sanjaya checks the face against DRP_C.
4. **WAR-08** (Karna draws) and **WAR-15** (the clash): frames from their rows, then the clips. WAR-15: fire, dust and light only; no lightning, no neon; 3 tries, then FLAG.
5. **Voice:** STS the HALL-17 clip to Draupadi's locked voice as for L04 and L12. The Brain's temp take (`L13_DRAUPADI_rajasvala_tight.mp3`, 4.8 s) went to the owner. If the STS take is longer than 4.6 s, tighten the pauses to 0.3 s.
6. **Build:** `build_edit.py TEASER --mode draft`. Check:
   - 90.0 s;
   - -14 LUFS, true peak ≤ -1.5 dBTP;
   - one voice at 15-23 s (L04) and at 24-28 s (L13);
   - the black at 1:20.0 is silent.

## 4. Not changed
The sung title stays (owner). The ✦ and AI marks stay untouched (B46). The trailer waits for the owner's OK of this teaser.

## 5. B90 (owner, 9 Dec): fast, real, the duel before the title
The edit plan is now 4.0 (87.15 s; check_kit allows 85-90 s).
- **Fast:** the opening, the cards and the field shots are 0.3-0.7 s shorter. The climax is a drum montage:
  - the owner's arrow (WAR-14), the elephants (WAR-11, 0.9 s), the wheel (WAR-13, 0.7 s), the maces (WAR-10, 1.0 s);
  - **Arjuna close (WAR-09, 1.0 s), Karna close (WAR-08, 1.0 s), the two astras meet (WAR-15, 2.2 s)**;
  - black (0.6 s), then the sung title.
- **Arjuna:** the same ARJ_H used in the teaser frames so far (the one in Flow's Characters tab). WAR-09 has no lightning now: only a white-gold glow and heat shimmer.
- **The cosmic form (FLD-08):**
  - Real, as if it happened in front of the camera; never animated.
  - After the two B89 edits, one more: "Keep everything; make the whole picture look like a real photograph from a film set: real light, real dust and haze, true depth and scale, natural film grain; the form made of real light, not a painting or CGI."
  - Its new `motion_prompt`: the form **grows** larger and taller into the sky (as the old films showed it, but grand and real), serene, mouth closed. Slow tilt up and pull back. No lightning.
- **Voices locked (owner):** TL11 Guru, TL16 Sanjay, TL19 Shivank S (`voices.csv`).
- **Sound (Tumburu):** every effect on its frame (draw, twang, clang, elephants, wheel, boom); no music hole except the planned silences; -14 LUFS.
  - Draupadi's scene: under HALL-17 no music, only her breath, her bare feet on stone and the rustle of cotton. Then the cloth pull, "गोविंद!" and the boom on the card.
- **New clips to make:** WAR-09, WAR-10, WAR-11, WAR-13 (frames from their rows, then Vids 1080p, the row's `motion_prompt` exactly).

## 6. B91 (owner, 9 Dec): storyboard first, then the video
1. **Frames first** (Flow image mode, about 0 credits):
   - every new or edited frame of §3 and §5;
   - the B87 step-4 frame edits.
2. **Storyboard:** `python tools/storyboard.py --cut TEASER --embed` (plan 4.0, 87.15 s). Send the page to the owner and wait for "OK".
   - Agent Sanjaya runs `--audit TEASER` before it goes out.
3. **Only after the owner's OK: the clips.** Vids/Veo at the highest quality offered (1080p or more), the `motion_prompt` exactly, then the build.
4. **Frame rate:** generate at the tool's own rate and master at 24 fps (`build_edit` FPS = 24), the cinema rate of the reference trailer. Never interpolate to 48 or 60 fps: it gives the TV-serial "video" look.
   - Speed comes from the cut: short shots, the drum montage, and the ramp on WAR-14.
