# BRAIN · STATE
id: HT1-BRAIN-STATE · version: 1.9 · date: 2026-12-05 · status: READY

Overwritten (never appended) at the end of each session: by the DIRECTOR until production-office is installed (Phase 4). At most 3 KB.

**Stage:** the teaser now (`TEASER_NOW.md` 1.3, B41). G1 passed (B39). All seven teaser voices locked (B40, B44). Owner-face round 2 made (8 rows, 32 takes); the wave 1 self-pick resumes with Google's ✦ mark allowed (B46).
**Next gate:** the storyboard and animatic (owner).

## Done
- Kit: teaser 90.0 s, trailer 2:49.3, 8 cut-downs, 3 reels; 75 shots, 34 lines, 87 assets, 52 sounds, 11 music cues.
- Phase 1: 134 prompts, 20 batches, 4 waves; wave 1 made (212 images); `next --tier TEASER` (63 teaser rows).
- Voices LOCKED by name: VAI, KRISHNA, SHK_B, YUD_D, DRP_C, BHS_C, BHM_D, ARJ_H (B40); DHR_C take 5 on eleven_v3 (B44). The teaser end is re-timed for the king's real voice: L10 after the title hits, L11 on his face; slots L10 5.6 s, L11 5.5 s.
- Tools: el_capped 1.3 (model from the LOCKED row; stt checks a take against its slot), storyboard 1.1, build_edit 1.3, review_pack 1.3.

## Budget
| Pot | Plan | Left |
|---|---|---|
| Vids W1-W4 (500 s each) | teaser: Day-0 34 s + at most 542 s of clips | 2,000 s |
| Flow credits | teaser: about 234 (Day-0, GFX); frames free | about 4,000 a month (1,000 per AI Pro account × 4) [V plan terms] |
| ElevenLabs | Brain 2,381 spent; teaser about 530 temp + 1,170 OFF takes + STT + STS | about 195,300 characters, resets 29 Dec [V 5 Dec] |

## Blocked or waiting on the owner
- VPS price; the bills. Repo to private (owner, about a day). Flow Music terms. Telugu and Tamil native check. E-book: BORI permission or legal advice. Wan: only by the owner's decision (B45). A ✦ mark in the final cut: the owner's decision before release (B46).

## Next five actions
1. `git restore .`, `git pull --ff-only`, `python tools\check_kit.py` (READY); append the B lines from B20 on that `BRAIN\DECISIONS.md` lacks; close `FLAG_WAVE1_MARK` (B46).
2. Self-pick all of wave 1 (`PHASE1_SELF_PICK.md` 1.1; owner-face rows from round 2), then `apply` and `pack`; counts to the owner.
3. Waves 2-4, teaser rows only: `review_pack.py next --tier TEASER` until it lists nothing; LOCKED portraits into Flow Characters.
4. 27 frames in make order (`TEASER_NOW.md` §3), then `storyboard.py --cut TEASER --embed` and the animatic with temp voices L01-L11 (stt on the OFF ones): STOP for the owner.
5. After the OK: Day-0 teaser tests, then clips on Vids and the OFF takes (`TEASER_NOW.md` §5-6). Memory page for the Brain once a day (§8).

## Today's files
- `TEASER_NOW.md`, `PHASE1_OWNER_FACES.md`, `PHASE1_SELF_PICK.md`, `tools\el_capped.py`, `tools\review_pack.py`, `tools\storyboard.py`
