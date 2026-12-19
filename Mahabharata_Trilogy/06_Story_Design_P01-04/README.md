# 06 · Story Design, Part 1 (films 1A and 1B)

This folder holds the story design of Part 1: the two theatrical films, sequence by sequence, minute by minute. It is built only from the scene spines in `../01_Research/04_Scene_Spine_P01-04/` (BORI CE). The screenplay is written from these files.

## What is here

| File | What it is |
|---|---|
| `STORY_DESIGN_1A_Adi_Sabha.md` | Film 1A · प्रतिज्ञा (Ādi + Sabhā): 36 sequences, 3h15, interval at 1:30 |
| `STORY_DESIGN_1B_Vana_Virata.md` | Film 1B · अज्ञातवास (Vana + Virāṭa): 42 sequences, 3h20, interval at 1:45 |
| `tools/check_story.py` | The checker. It reads both files and writes `generated/` |
| `generated/BEAT_MAP_1A.md`, `generated/BEAT_MAP_1B.md` | Minute-by-minute intensity and beats, plus a continuity checklist per sequence (sets and characters from the 05 registers) |
| `generated/INTENSITY_1A.svg`, `generated/INTENSITY_1B.svg` | The beat/drop charts |

Each Story Design file has the same sections:
- a Hindi overview for the Captain;
- 1 the central story, the bookend and Karṇa's thread;
- 2 the act structure;
- 3 the sequence table (checked);
- 4 sequence notes: See, Lines (with verses), [BRIDGE], Cut, Not CE;
- 5 the character introduction plan (name cards and CE markers);
- 6 mirrors in the film, and the series table for the extended version (checked);
- 7 CE knots to lock before the screenplay;
- 8 the "deliberately not shown" list for the QR video;
- 9 trims, if a shorter cut is needed;
- 10 a link to the beat map.

## How to run the check

From this folder:

```bash
python3 -I tools/check_story.py
```

It must end with `problems: none`. Every run rewrites `generated/`; do not edit those files by hand.

**What it checks:**
- **Cards.** Every MAIN, MENTION and FRAME card of the film's two parvas is placed exactly once: in a sequence, in the series table, or in the deferred table. A MAIN card is never only in the series table.
  - Every EXT card is in the series table exactly once, and in at most one sequence (as a short mirror).
  - A card one film defers must be staged in exactly one sequence of the other film. No other card of the other film may appear.
- **Time.** Sequences run back to back from minute 0, with one intensity value (1–10) per minute. At most four minutes per film are at 10.
- **Beats.**
  - There is exactly one TITLE, one INTERVAL and one END.
  - No gap between hook-class beats (HOOK, SET, TURN, TITLE, INTERVAL, END) is longer than 12 minutes.
  - Every SET (intensity 7 or more) is followed within 8 minutes by a QUIET (intensity 5 or less).
  - The interval falls between 45% and 55% of the running time.
- **Climax.** In the last 30 minutes before the coda (the minutes after the last SET):
  - the film's highest intensity occurs;
  - no run of 4 or more minutes falls below 6;
  - the end of the rise is at least as high as its start.

## Table formats (for anyone editing)

- **Sequence row:** `| A01 | start | end | title | cards | intensity per minute | beats |`. Cards are IDs or ranges (`AD-12-01..AD-12-06`). Beats are `TYPE@minute`, comma-separated.
- **Excerpt:** an ID written `~VI-02-02` shows a card in advance (a flash-forward). It is not counted; the card must still be placed where it really happens.
- **Series row:** `| S16 | episode | cards |`. The numbers run on across both films: S01–S15 for 1A, S16–S31 for 1B.
- **Deferred row:** `| D01 | cards | staged in | why |`. "Staged in" must start with the other film (`1A` or `1B`).
- **Chart label:** `<!-- chart-label MINUTE Text -->`. After changing labels, render the SVG and look for collisions.

## The two films in numbers

| | 1A · प्रतिज्ञा | 1B · अज्ञातवास |
|---|---|---|
| Running time | 3h15 (195 min) | 3h20 (200 min) |
| Interval | 1:30 (46%): the lac house burns | 1:45 (52%): four brothers dead at the lake |
| Sequences | 36 | 42 |
| Own cards | 359 (MAIN 242, EXT 77, MENTION 29, FRAME 11) | 357 (MAIN 253, EXT 91, MENTION 13) |
| Longest gap between hooks | 6 min | 3 min |
| Minutes at 10 | 4 | 3 |
| Climax | The dice hall, the vows, Nārada | The cattle raid, Bhīṣma carried off, the unmasking |
| Ending image | Bhīṣma leaves the empty hall | Kṛṣṇā outshines all at the wedding; the army gathers |
| Series episodes | S01–S15 | S16–S31 |
| Told tales in the film | 10–40 s each | Nala 3½ min, Rāma 3 min, Sāvitrī 50 s; the rest 10–30 s |
| Shorter cut available | 3h05 (−10 min) | 3h05 (−15 min) |

## The Captain's decisions (19 Dec 2026)

1. **Length: confirmed.** 1A stays 3h15 and 1B is 3h20. Section 9 of each file still shows a 3h05 cut, in case one is ever needed.
2. **Mirrors: long form in 1B (+6 min).** Nala (B10) is about 3½ minutes and Rāma (B21) about 3 minutes, each in its CE beats only. Sāvitrī is 50 seconds. The other told tales stay 10–40 seconds, and every tale is told whole in the series.
3. **1B's cold open: confirmed.** It is an excerpt of the śamī scene (B26), shown in advance and then shown in full.
4. **The CE knots** in section 7 of each file: **still open.** The Captain will look at them; until then each proposed staging stands.

## Next step

1. **The screenplay**, in Hindi, every line tagged with its card ID and [CE]/[BRIDGE]. The format is in `../00_START_HERE_HANDOFF.md`, section 5.
2. **First sample: 1A, sequence A04 (the vow)**, in `../03_Screenplays/1A/`: written (19 Dec). The Captain locked Hindi register B, with the vow (1.94.88ab) as the one Sanskrit line in 1A. A01, A02, A03 and A05 followed the same day, so 1A is written from 0:00 to 0:24. The other sequences follow in film order.
3. Then the fact-check index, the QR video, and the trailer script.
