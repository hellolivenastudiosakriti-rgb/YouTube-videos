# EDIT_TRAILER — Trailer "यदाश्रौषम्" (when I heard)
id: HT1-TRAILER-README · version: 1.0 · date: 2026-12-05 · status: READY

**Concept.** The CE's own opening device: the blind king recites what he heard, and after each blow says that he lost all hope of victory. The refrain comes three times: quiet (rise), heavy (exile), broken and on screen (after the war). The audience sees what he only heard.

| | |
|---|---|
| Runtime | 2:49.3 (169.3 s) + 5 s disclaimer |
| Rows | 62 (56 shots, 4 cards) |
| Spoken lines | 18 (TL01 TL02 TL03 TL05 L03 TL07 L04b L06 TL09 TL10 TL11 TL12 L08 L09 TL15 TL16 TL17 TL19) |
| Music cues | TR-M1 TR-M2 TR-M3 TR-M4 TR-M5 TR-M6 TR-M7 |
| Spectacle level | 5 of 5 |

## Beats (times computed from edit_plan.csv)

- 0:00.0 prologue: "मैं अंधा हूँ, संजय।"
- 0:07.5 Act I rise: arena, bow, target, bride, empress (R1)
- 0:22.0 Act II dice: the hall, "जितम्!", Draupadī alone, her question, the vow, exile (R2)
- 1:05.1 Act III gods: the boar, the hunter, the gift, the Yakṣa's riddle, the embassy light
- 1:24.8 Act IV Kurukṣetra: card, the dive into dust, the conch in slow motion, "कालोऽस्मि", a flash into the form of Time swallowing the hosts
- 1:48.8 Gita to war: he rises, the draw, a flash into the arrow-cam
- 1:50.8 war montage (19 s): arrow, whips and ramps, wheel to wheel, to the slow-motion mace spark, stopping dead into silence
- 2:11.3 finale: "केवल दस बचे", "काल प्राणियों को पकाता है" running on over the sunset chariot, R3 broken, lamp out, title, Duryodhana's needle, one conch on black
- 2:49.3 disclaimer card (5 s, not counted in the runtime)

## The owner checks

- the lament reads as one voice, one performance
- the montage stops dead on the spark
- nothing gory; nothing mocking

## Files

- `edit_plan.csv`: the cut, row by row (start, dur, cut rule, letterbox, lines, fx, music, card text). `tools/build_edit.py` builds from it.
- `sound.csv`: spotting list (every line, sfx and ambience bed with its time and level). `music.csv`: cue times, fades, ducking, prompts.
- `screenplay.md`: the timecoded script. `subtitles_hi.srt`, `subtitles_en.srt`: sidecar subtitles. `qc.csv`: build checks.
