# BRAIN · STATE
id: HT1-BRAIN-STATE · version: 2.1 · date: 2026-12-06 · status: READY

Overwritten (never appended) at the end of each session: by the DIRECTOR until production-office is installed (Phase 4). At most 3 KB.

**Stage:** the teaser now (`TEASER_NOW.md` 1.5). Phase 1 for the teaser is done (79 LOCKED). Frames: 25 of 26 FRAME OK; HALL-11 round 3 waits (B50). The storyboard page is made. The animatic waits only for the build_edit 1.4 pull; voices wait for the key.
**Next gate:** the animatic with temp voices (owner).

## Done
- Kit: teaser 90.0 s, trailer 2:49.3, 8 cut-downs, 3 reels; 75 shots, 34 lines, 87 assets.
- Voices LOCKED by name, all seven teaser characters (B40, B44); slots L10 5.6 s, L11 5.5 s.
- FRAME OK (25): HALL 01-08, 10, 12, 13; FIELD 01-11; WAR-12, WAR-14; NGT-03.
- X_KINGS LOCKED (round 3, B47). SHEET_SAH_D not used (B48, B50): `SAH_D:full_length` in its place.
- Tools: build_edit 1.4 (ffmpeg 9), check_kit 1.2, el_capped 1.3, review_pack 1.3.

## Budget
| Pot | Plan | Left |
|---|---|---|
| Vids W1-W4 (500 s each) | teaser: Day-0 34 s + at most 542 s of clips | 2,000 s |
| Flow credits | teaser: about 234 (Day-0, GFX); frames free | about 4,000 a month [V plan terms] |
| ElevenLabs | teaser about 530 temp + 1,170 OFF takes + STT + STS | about 195,300 characters, resets 29 Dec [V 5 Dec] |

## Blocked or waiting on the owner
- The key: `ELEVENLABS_KEY_FILE` (B51). Agent 07: copy, or approve that one write (B51).
- VPS price; repo to private; Flow Music terms; Telugu and Tamil check; e-book permission. Wan only by the owner (B45). A ✦ mark in the final cut: the owner decides (B46).

## Next five actions
1. `git restore .`, `git pull --ff-only`, `check_kit.py` READY; append B50-B51 to `BRAIN\DECISIONS.md`.
2. `build_edit.py TR_06 --selftest`, then animatic v1 without voices to the owner (a glance).
3. HALL-11 round 3 with its new prompt and stack (fallback in `TEASER_NOW.md` §3); remake the storyboard page.
4. When the key works: `el_capped.py quota`, temp voices L01-L11 (stt on L08-L11), animatic v2: STOP for the owner.
5. After the OK: Day-0 teaser tests, then clips on Vids (`TEASER_NOW.md` §5-6).

## Today's files
- `TEASER_NOW.md` 1.5, `tools\build_edit.py` 1.4, `tools\check_kit.py` 1.2, `CINEMA_CRAFT\CONTINUITY_PROTOCOL.md` 1.1, `_gen\kit_shots.py`, `_gen\kit_craft.py`
