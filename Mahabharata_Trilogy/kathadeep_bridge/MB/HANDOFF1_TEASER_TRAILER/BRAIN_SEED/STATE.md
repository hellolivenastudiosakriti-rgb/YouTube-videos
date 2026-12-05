# BRAIN · STATE
id: HT1-BRAIN-STATE · version: 1.7 · date: 2026-12-05 · status: READY

Overwritten (never appended) at the end of each session: by the DIRECTOR until production-office is installed (Phase 4). At most 3 KB.

**Stage:** the teaser now (`TEASER_NOW.md`, B41). G1 passed (B39). Phase 1 wave 1 made; owner-face rounds and self-picks next.
**Next gate:** the storyboard and animatic (owner). The DHR_C voice (owner, audition takes 4-8).

## Done
- Kit: teaser 90.0 s, trailer 2:49.3, 8 cut-downs, 3 reels; 75 shots, 34 lines, 87 assets, 52 sounds, 11 music cues.
- Phase 1: 134 prompts, 20 batches, 4 waves; wave 1 made (212 images); `next --tier TEASER` (63 teaser rows).
- Voices LOCKED by name (B40): VAI, KRISHNA, SHK_B, YUD_D, DRP_C, BHS_C, BHM_D, ARJ_H. Tools: el_capped 1.1, storyboard 1.1 (`--cut`), build_edit 1.3 (temp voices in the animatic), review_pack 1.3.

## Budget
| Pot | Plan | Left |
|---|---|---|
| Vids W1-W4 (500 s each) | teaser: Day-0 34 s + at most 542 s of clips | 2,000 s |
| Flow credits | teaser: about 234 (Day-0, GFX); frames free | about 4,000 a month (1,000 per AI Pro account × 4) [V plan terms] |
| ElevenLabs | Brain 2,344 spent; teaser about 1,350 + STS | 195,378 characters, resets 29 Dec [V 5 Dec] |

## Blocked or waiting on the owner
- DHR_C voice pick (takes 4-8). VPS price; the bills. Repo to private (owner, about a day). Flow Music terms. Telugu and Tamil native check. E-book: BORI permission or legal advice.

## Next five actions
1. `git restore .`, `git pull --ff-only`, `python tools\check_kit.py` (READY); append B20-B43 to `BRAIN\DECISIONS.md` (only the lines it lacks).
2. Owner faces once (`PHASE1_OWNER_FACES.md` steps 1-6), then self-pick all of wave 1 (`PHASE1_SELF_PICK.md`).
3. Waves 2-4, teaser rows only: `review_pack.py next --tier TEASER` until it lists nothing; LOCKED portraits into Flow Characters.
4. 27 frames in make order (`TEASER_NOW.md` §3), then `storyboard.py --cut TEASER --embed` and the animatic with temp voices: STOP for the owner.
5. After the OK: Day-0 teaser tests, then clips on Vids (`TEASER_NOW.md` §5-6). Memory page for the Brain once a day (§8).

## Today's files
- `TEASER_NOW.md`, `PHASE1_OWNER_FACES.md`, `PHASE1_SELF_PICK.md`, `tools\review_pack.py`, `tools\storyboard.py`
