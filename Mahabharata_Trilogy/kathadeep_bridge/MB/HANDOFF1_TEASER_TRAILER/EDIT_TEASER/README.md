# EDIT_TEASER — Teaser "प्रश्न" (the question)
id: HT1-TEASER-README · version: 1.0 · date: 2026-12-05 · status: READY

**Concept.** One question breaks a family and calls eighteen armies to a field. Every act ends on a question that is not answered: Draupadī asks, Bhīṣma cannot answer; Arjuna asks, Kṛṣṇa answers with Time; the blind king asks what they did, and we cut to black.

| | |
|---|---|
| Runtime | 1:30.0 (90.0 s) + 5 s disclaimer |
| Rows | 37 (30 shots, 6 cards) |
| Spoken lines | 11 (L01 L02 L03 L04 L05 L12 L06 L07 L08 L09 L10) |
| Music cues | TZ-M1 TZ-M2 TZ-M3 TZ-M4 |
| Spectacle level | 5 of 5 |

## Beats (times computed from edit_plan.csv)

- 0:00.0 hear first: two dice rattle in a hand on black
- 0:00.5 slow motion: the hand opens, the dice fly at the lens; "जितम्।"; the whole hall; the stake
- 0:14.9 "जितम्!" after the pillar wipe (music stops dead)
- 0:16.9 Draupadī's question: on her, on the five, back on her for "स्वयं को, या मुझे?"
- 0:26.5 Bhīṣma: "धर्म सूक्ष्म है…" over her standing alone; card 1; Bhīma's vow (hold); card 2
- 0:49.4 Kurukṣetra: the dive into dust, the conch in slow motion, the conches, card 3, the bow slips
- 1:01.4 "राज्य से हमें क्या, गोविंद?" lands on Kṛṣṇa's face
- 1:08.4 "कालोऽस्मि…", a flash into the form of Time and the meaning; he rises; the draw; a flash; the arrow
- 1:20.6 title, release card, the king's whisper, black
- 1:30.0 disclaimer card (5 s, not counted in the runtime)

## The owner checks

- every word exact (STT)
- the music drop and the stop land on the frame
- cards readable on a phone in 1.5 s

## Files

- `edit_plan.csv`: the cut, row by row (start, dur, cut rule, letterbox, lines, fx, music, card text). `tools/build_edit.py` builds from it.
- `sound.csv`: spotting list (every line, sfx and ambience bed with its time and level). `music.csv`: cue times, fades, ducking, prompts.
- `screenplay.md`: the timecoded script. `subtitles_hi.srt`, `subtitles_en.srt`: sidecar subtitles. `qc.csv`: build checks.
