# BRAIN · STATE
id: HT1-BRAIN-STATE · version: 2.5 · date: 2026-12-06 · status: READY

Overwritten (never appended) at the end of each session: by the DIRECTOR until production-office is installed (Phase 4). At most 3 KB.

**Stage:** the teaser preview (`TEASER_PREVIEW.md`, B64-B67). The owner saw the storyboard: Arjuna has no aura (new ARJ_D, ARJ_H; seven frames edited in place) and Draupadī's hair must be braided in the hall (HALL-06, HALL-10). The owner's message is the OK for Vids without the animatic STOP. The Brain made all the teaser's sound (`<MB>\PACK`), and the title is sung, drawn out, in our own tune (B68).
**Next gate:** the complete teaser built from frames, then from clips, shown to the owner.

## Done
- Kit: teaser 90.0 s (95 s with the release card), trailer 2:49.3, 8 cut-downs, 3 reels; 75 shots, 34 lines, 87 assets.
- Frames: all 25 teaser frames in the Grand Look; the storyboard shown to the owner.
- Sound (B66): L08-L11 picked by STT, L01-L07 temp TTS, the walla, 15 sounds, 5 beds, TZ-M1 to TZ-M4 cut to the picture, the sung title on four hits (B68), the ember plate. Test build here: 95.00 s, -14.06 LUFS.
- Tools: build_edit 1.6, el_capped 1.6, storyboard 1.2, make_plate 1.1, check_kit 1.2, review_pack 1.3.

## Budget
| Pot | Plan | Left |
|---|---|---|
| Vids W1-W4 (500 s each) | teaser clips, one take each | 2,000 s less what the laptop used [E] |
| Flow credits | frames free | about 4,000 a month [V plan terms] |
| ElevenLabs | STS of the ON lines later | 187,830 characters, resets 29 Dec [V 6 Dec] |
| The laptop's week | about 5% left, resets in about 4 days | [owner, 6 Dec] |

## Blocked or waiting on the owner
- How the pack zip reaches the laptop (the Drive upload failed: too big for one call). VPS price; repo to private; Telugu and Tamil check; e-book permission. Wan only by the owner (B45). The owner may change Arjuna's pick from pack B01. L09 by ear (लोकों).

## Next five actions
1. `git restore .`, `git pull --ff-only`, check_kit READY; append B64-B67; the pack into `<MB>\PACK`.
2. D8_B01, D8_B09: the two Arjuna portraits; pack B01 to the owner as a glance.
3. The nine in-place frame edits (`TEASER_PREVIEW.md` §2).
4. `build_edit.py TEASER --mode draft --finish film` from frames: the path to the owner.
5. Vids clips in the preview's order, a rebuild after every 6; before the week ends the Plan B page (`storyboard.py --vids TEASER --embed`).

## Today's files
- `TEASER_PREVIEW.md` 1.1, `SOUND_BIBLE.md` 1.2, `LOOK_BIBLE.md` 1.5, `TEASER_NOW.md` 1.9, `TEASER_AFTER_OK.md` 1.1, `CINEMA_CRAFT/GRAND_LOOK.md` 1.1, `PHASE1_VERDICTS/D8_*.txt`, `MB/PACK/` (README, PACK.csv), tools (build_edit, el_capped, storyboard, make_plate), `_gen` (assets, shots, craft, edit)
