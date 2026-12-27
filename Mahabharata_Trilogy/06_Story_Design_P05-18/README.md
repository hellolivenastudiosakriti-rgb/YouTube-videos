# 06 · Story Design, Films 2A to 3B (Parvas 5–18)

This folder holds the story design of the later films, sequence by sequence, minute by minute. It is built only from the scene spines in `../01_Research/07_Scene_Spine_P05-18/` (BORI CE). The screenplay is written from these files. The first two films (1A, 1B) are in `../06_Story_Design_P01-04/`.

## What is here

| File | What it is |
|---|---|
| `STORY_DESIGN_2A_Udyoga_Bhishma.md` | Film 2A · धर्मक्षेत्र (working title; Udyoga + Bhīṣma): 48 sequences, 3h22, interval at 1:47 |
| `tools/check_story.py` | The checker. It reads the files and writes `generated/` |
| `generated/BEAT_MAP_2A.md` | Minute-by-minute intensity and beats, plus a continuity checklist per sequence (sets and characters from the 05 registers) |
| `generated/INTENSITY_2A.svg` | The beat/drop chart |

2B (Droṇa), 3A (Karṇa, Śalya, Sauptika) and 3B (Strī to Svargārohaṇa) are added here when their parvas have been read and their spines are ready. Then add the film to `FILMS` in the checker.

Each Story Design file has the same ten sections as in `../06_Story_Design_P01-04/README.md`; the overview for the Captain is in Hinglish.

## How to run the check

From this folder:

```bash
python3 -I tools/check_story.py
```

It must end with `problems: none`. Every run rewrites `generated/`; do not edit those files by hand. The rules (cards, time, beats, climax) and the table formats are the same as in `../06_Story_Design_P01-04/README.md`, with these differences:

- **Sequence IDs:** `C01`–`C48` for 2A. (`D` is kept for the deferred rows, so the next films go on with E, F, G.)
- **Series rows** run on from 1B: S32–S43 for 2A.

## 2A in numbers

| | 2A · धर्मक्षेत्र |
|---|---|
| Running time | 3h22 (202 min) |
| Interval | 1:47 (53%): Arjuna sits down in the chariot (6.23.47) |
| Sequences | 48 |
| Own cards | 377 (MAIN 284, EXT 73, MENTION 20) |
| Longest gap between hooks | 6 min |
| Minutes at 10 | 3: the form of Time, the ring of armies, the fall |
| Climax | Day ten: Bhīṣma falls and does not touch the ground |
| First and last image | Eyes refused by a blind king; closed eyes that open for Karṇa, and a car driving away |
| Series episodes | S32–S43 |
| Shorter cut available | 3h08 (−14 min) |

## Open for the Captain

1. The title: धर्मक्षेत्र or शरशय्या.
2. Whether 6.23.1 is the one line spoken in Sanskrit in 2A.
3. The needle's point at full size only once, in the hall (5.125.26).
4. Whether Kṛṣṇa's words at 5.138.15 stay out of the film.
5. The CE knots in section 7: each proposed staging stands until the Captain says otherwise.

## Next step

Done 27 Dec: the screenplay of 2A, `../03_Screenplays/2A/` (C01–C48, 202:00), its production (`P2C07`–`P3C03`) and the Continuity Bible. Next: the series episodes S32–S43 (`../03_Screenplays/Series_2A/`), then the Story Design of Film 2B (Parva 7) in this folder.
