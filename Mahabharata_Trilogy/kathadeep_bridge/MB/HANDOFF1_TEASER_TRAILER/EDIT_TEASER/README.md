# EDIT_TEASER — Teaser "प्रश्न" (the question)
id: HT1-TEASER-README · version: 1.0 · date: 2026-12-05 · status: READY

**Concept.** One question breaks a family and calls eighteen armies to a field. Every act ends on a question that is not answered: Draupadī asks, Bhīṣma cannot answer; Arjuna asks, Kṛṣṇa answers with Time; the blind king asks what they did, and we cut to black.

| | |
|---|---|
| Runtime | 1:30.0 (90.0 s) + 5 s disclaimer |
| Rows | 25 (18 shots, 6 cards) |
| Spoken lines | 11 (L01 L02 L03 L04 L05 L06 L07 L08 L09 L10 L11) |
| Music cues | TZ-M1 TZ-M2 TZ-M3 TZ-M4 |
| Spectacle level | 5 of 5 |

## Beats (times computed from edit_plan.csv)

- 0:00.0 hear first: one die on black
- 0:01.0 the dice, the stake, "जितम्!" (music stops dead)
- 0:15.5 10 s of near silence under Draupadī's question
- 0:25.5 Bhīṣma: "धर्म सूक्ष्म है…"; card 1; Bhīma's vow; card 2
- 0:44.0 Kurukṣetra: armies, conches, card 3, the bow slips
- 0:56.5 "राज्य से हमें क्या, गोविंद?"
- 1:06.5 "कालोऽस्मि…" and its meaning; a thousand suns; he rises
- 1:16.5 title, release card, the king's whisper, black
- 1:30.0 disclaimer card (5 s, not counted in the runtime)

## The owner checks

- every word exact (STT)
- the music drop and the stop land on the frame
- cards readable on a phone in 1.5 s

## Files

- `edit_plan.csv`: the cut, row by row (start, dur, cut rule, letterbox, lines, fx, music, card text). `tools/build_edit.py` builds from it.
- `sound.csv`: spotting list (every line, sfx and ambience bed with its time and level). `music.csv`: cue times, fades, ducking, prompts.
- `screenplay.md`: the timecoded script. `subtitles_hi.srt`, `subtitles_en.srt`: sidecar subtitles. `qc.csv`: build checks.
