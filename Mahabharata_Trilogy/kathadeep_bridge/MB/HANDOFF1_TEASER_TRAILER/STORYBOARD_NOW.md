# STORYBOARD_NOW: the new frames, picked by the DIRECTOR, then the storyboard for the owner
id: HT1-STORYBOARD-NOW · version: 1.1 · date: 2026-12-07 · status: READY

The owner's order (7 Dec; B73): make the new frames fast, pick them yourself, and show the owner the storyboard straight away. Scene 27 (FLD-08) is now Kāla, "मैं काल हूँ": the shot that must make the audience lose their minds. The laptop has about 5% of its week left. Run it on Opus, effort low. This run makes frames only (Flow image mode, no credits): no clips, no builds, no voices. The rules and checks of `TEASER_PREVIEW.md` still hold; its section numbers are used below.

## 0. Start
1. `TEASER_NOW.md` §0: `git restore .`, `git pull --ff-only`, check_kit READY. Read `BRAIN_SEED/MEMORY.md` (the owner's standing points).
2. **Skip what is done.** Your notes and `qc_log.csv` say where you stopped. A frame or portrait is done only if it was made from its current prompt, that is after you pulled B69 (6 Dec); skip those.
3. No pack is needed for this run. If a pack zip lies in `<ROOT>` (the newest: v3 from 7 Dec, else v2), extract it as `TEASER_PREVIEW.md` §0.2 says (one minute); else go on.

## 1. The order: most valuable first
1. **ARJ_H, then ARJ_D** (`TEASER_PREVIEW.md` §1): FLD-08 and the field edits attach ARJ_H.
2. **FLD-08, Kāla** (§2 below).
3. **Frames edited in place** (`TEASER_PREVIEW.md` §2, its order): FLD-05, FLD-07, FLD-09, FLD-03, FLD-11, HALL-11, HALL-03, HALL-08, HALL-06, HALL-10; FLD-04 last.
4. **Three new hall frames** (`TEASER_PREVIEW.md` §2b): HALL-15, HALL-14, HALL-16, with every dignity check.
5. **The storyboard** (§3). Always made, even with frames missing.

## 2. FLD-08: Kāla, scene 27 (B73)
1. Copy (never move) the old thousand-suns frame `F-TT-FLD-08.png` into `media\frames\keep\`.
2. Flow image mode. Attach `ref_stack_frame` from `SEQ_FIELD\shots.csv` exactly and in order: F-TT-FLD-01, F-TT-FLD-07, ARJ_H, OBJ_CHARIOT_ARJUNA, X_ARMY, LOC_KURU_PLAIN. Paste `frame_prompt` exactly. Make 4 variants. This is a new frame, not an edit.
3. **Pick it yourself.** The best variant has all of these:
   - A colossal form of fire and white-gold light fills the sky from horizon to horizon.
   - It has many arms holding raised maces, discuses and bows, many crowned heads, and great open mouths that blaze like fire.
   - Both armies are tiny on the plain, and streams of warriors, chariots and banners rise from them into the mouths.
   - Arjuna is small, seen only from behind, in the chariot under the ape banner.
   - Real fire, smoke, haze and light: it looks filmed, never a painting, calendar art, cartoon or game.
4. **Reject** any variant with any of these:
   - blood or crushed heads;
   - one calm two-armed figure;
   - a poster or statue face;
   - text or modern objects.
5. **No variant passes:** make one more round of 4 with the same prompt. Still none: save the best one, and write `FLAG FLD-08` with one line on what is wrong; the Brain adjusts the prompt.
6. **The filter refuses:** soften the wording as `START_HERE.md` says, at most twice. Never drop the form.
7. Save the pick as `media\frames\F-TT-FLD-08.png`.

## 3. The storyboard
1. Run `python tools\storyboard.py --cut TEASER --embed`. It writes `<MB>\media\pages\STORYBOARD_TEASER.html`, the teaser in edit order with every frame, line and card.
2. Tell the owner in 1-2 lines (Hinglish):
   - the path of the page;
   - which frames are new, including scene 27 (Kāla);
   - which frames are still old or missing.
3. **STOP.** Wait for the owner's notes.

## 4. When the week is nearly gone
When about 1% of the week is left, stop making frames and do §3 at once, so the owner always gets the storyboard.

## 5. After the owner's OK
`SCENE_TEASERS.md` (the two scene teasers: builds, then clips), then `TEASER_PREVIEW.md` §3-§4 for the 90 s teaser. FLD-08's clip uses its new motion prompt: the form breathes, the hosts pour into the mouths, and the sky ignites to white.
