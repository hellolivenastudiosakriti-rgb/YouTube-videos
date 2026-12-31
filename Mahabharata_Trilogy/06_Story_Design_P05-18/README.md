# 06 · Story Design, Films 2A to 3B (Parvas 5–18)

This folder holds the story design of the later films, sequence by sequence, minute by minute. It is built only from the scene spines in `../01_Research/07_Scene_Spine_P05-18/` (BORI CE). The screenplay is written from these files. The first two films (1A, 1B) are in `../06_Story_Design_P01-04/`.

## What is here

| File | What it is |
|---|---|
| `STORY_DESIGN_2A_Udyoga_Bhishma.md` | Film 2A · धर्मक्षेत्र (working title; Udyoga + Bhīṣma): 48 sequences, 3h22, interval at 1:47 |
| `STORY_DESIGN_2B_Drona.md` | Film 2B · निमित्त (working title; Droṇa): 57 sequences, 3h22, interval at 1:31 |
| `STORY_DESIGN_3A_Karna_Shalya_Sauptika.md` | Film 3A · शेष (working title; Karṇa, Śalya, Sauptika): 68 sequences, 3h22, interval at 1:42 |
| `tools/check_story.py` | The checker. It reads the files and writes `generated/` |
| `generated/BEAT_MAP_2A.md`, `BEAT_MAP_2B.md`, `BEAT_MAP_3A.md` | Minute-by-minute intensity and beats, plus a continuity checklist per sequence (sets and characters from the 05 registers) |
| `generated/INTENSITY_2A.svg`, `INTENSITY_2B.svg`, `INTENSITY_3A.svg` | The beat/drop charts |

3B (Strī to Svargārohaṇa) is added here when its parvas have been read and their spines are ready. Then move it from `PLANNED` to `FILMS` in the checker. Until then a card that 3A hands on to 3B is accepted and printed as "waiting".

Each Story Design file has the same ten sections as in `../06_Story_Design_P01-04/README.md`; the overview for the Captain is in Hinglish.

## How to run the check

From this folder:

```bash
python3 -I tools/check_story.py
```

It must end with `problems: none`. Every run rewrites `generated/`; do not edit those files by hand. The rules (cards, time, beats, climax) and the table formats are the same as in `../06_Story_Design_P01-04/README.md`, with these differences:

- **Sequence IDs:** `C01`–`C48` for 2A, `E01`–`E57` for 2B, `F01`–`F68` for 3A. (`D` is kept for the deferred rows, so 3B goes on with G.)
- **Series rows** run on from 1B: S32–S43 for 2A, S44–S49 for 2B, S50–S65 for 3A.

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

## 2B in numbers

| | 2B · निमित्त |
|---|---|
| Running time | 3h22 (202 min) |
| Interval | 1:31 (45%): Arjuna's oath, the fire before the sunset (7.51.37) |
| Sequences | 57 |
| Own cards | 249 (MAIN 207, EXT 7, MENTION 35) |
| Longest gap between hooks | 4 min |
| Minutes at 10 | 3: Abhimanyu, the spear, Droṇa |
| Climax | Day fifteen: Droṇa lays his weapon down |
| First and last image | A king's wheel that does not touch the ground; a man in front whose feet do not touch it |
| Series episodes | S44–S49 |
| Shorter cut available | 3h06 (−16 min) |

## 3A in numbers

| | 3A · शेष |
|---|---|
| Running time | 3h22 (202 min) |
| Interval | 1:42 (50%): a light goes out of Karṇa's body into the sky (8.67.27) |
| Sequences | 68 |
| Own cards | 353 (MAIN 280, EXT 37, MENTION 36); four of them wait for 3B |
| Longest gap between hooks | 3 min |
| Minutes at 10 | 2: Karṇa at the wheel, two suns over a river |
| Climax | The morning after the night: one reed, two weapons, two old men between them |
| First and last image | Four men who do not sleep; a woman who gets up |
| Series episodes | S50–S65 |
| Shorter cut available | 3h06 (−16 min) |

## Open for the Captain

**2A**

1. The title: धर्मक्षेत्र or शरशय्या.
2. Whether 6.23.1 is the one line spoken in Sanskrit in 2A.
3. The needle's point at full size only once, in the hall (5.125.26).
4. Whether Kṛṣṇa's words at 5.138.15 stay out of the film.
5. The CE knots in section 7: each proposed staging stands until the Captain says otherwise.

**2B**

1. The title: निमित्त, सत्य का कवच or चक्रव्यूह.
2. The length: 3h22, or the 3h06 cut of section 9.
3. The man of fire as a shimmer three times on day fourteen, and those three shots again in the last scene.
4. Kṛṣṇa's dance after Ghaṭotkaca's fall: without music, without explanation.
5. Yudhiṣṭhira's silent wheels, which nobody mentions before the lie.
6. The CE knots in section 7.

**3A**

1. The title: शेष, सूर्यपुत्र or नींद.
2. The length: 3h22, or the 3h06 cut of section 9.
3. The last image: Draupadī gets up, the deer among the stars, or both (as designed).
4. One silent shot of Kālarātri in a night of 2A and one in a night of 2B.
5. The hand on the shoulder: five seconds, no music, no reason given.
6. Kṛṣṇa's loud weeping (9.62.36) shown in full.
7. The CE knots in section 7; the hardest is F56–F57: nobody warns the camp.

## Next step

2A is complete: screenplay `../03_Screenplays/2A/` (C01–C48), production `P2C07`–`P3C03`, Continuity Bible, series S32–S43. 2B is complete too (29 Dec): screenplay `../03_Screenplays/2B/` (E01–E57), production `P3C04` and `P3C05`, Continuity Bible. The series episodes S44–S49 are written as well (29 Dec, 187:25). Parvas 8, 9 and 10 have been read, with master bibles, spines and registers, and the Story Design of 3A is ready (30 Dec). 3A is complete as well (31 Dec): screenplay `../03_Screenplays/3A/` (F01–F68), production `P3C06`–`P3C08`, Continuity Bible. The series episodes S50–S65 are written as well (31 Dec, 562:10). Next: Parvas 11–18 for 3B.
