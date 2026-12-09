# SEQ_HALL — The dice hall (द्यूत-सभा)
id: HT1-SQ_HALL-README · version: 1.0 · date: 2026-12-05 · status: READY

**Purpose.** The question at the heart of both cuts: the stake, "जितम्", Draupadī's question, Bhīṣma's silence, Bhīma's vow. Performance first, scale second (HALL-12 shows the whole sabhā).

| | |
|---|---|
| Production order | 2 (0 = first, made with the Day-0 tests; 6 = last) |
| Platform and account | Vids W1, Vids W1 9:16 (one sequence = one platform + one account) |
| Shots | 22 main + 1 ALT; HERO: TT-HALL-01 TT-HALL-05 TT-HALL-06 TT-HALL-07 TT-HALL-08 TT-HALL-10 TT-HALL-13 TT-HALL-16 TT-HALL-14B TT-HALL-17 |
| Raw seconds | 424 main + 18 ALT (sec × takes, upper bound) |
| Spectacle level | 4 of 5 |
| Used in | TEASER, TRAILER, TZ_60, TZ_30, TZ_15, TZ_V45, TR_60, TR_30, TR_06, TZ_PUKAR, TZ_PRASHN, TZ_RQ |

## What the owner looks for on the phone page

- Draupadī in one plain cotton garment draped over both shoulders; no pulling of cloth anywhere (dignity rule)
- Shakuni silky and calm; Yudhiṣṭhira hollow; Bhīṣma ashamed, eyes lowered
- five Pāṇḍavas distinct (Bhīma biggest, Arjuna dark-skinned, Sahadeva's mole on the left cheekbone)
- screen direction: Pāṇḍavas screen-left facing right, Kauravas screen-right facing left
- one amber late-afternoon sunbeam, lamp smoke; same pillars in every shot

## Risks and fallbacks (from shots.csv)

- **TT-HALL-03**: med: if words drift, trim to "ऐसी पांचाली को दाँव पर लगाता हूँ, सौबल।"
- **TT-HALL-04**: med: identity of three elders (Day-0 V4)
- **TT-HALL-06**: med: 15 words; if drift, split at the dash and retake the second half (Day-0 V2 uses this shot)
- **TT-HALL-11**: med: five identities in one frame; fallback crop to three
- **TT-HALL-13**: med: fingers (count them); fallback: start with the dice already in the air
- **TT-HALL-14**: med: fingers (count them); dignity: no body in the frame
- **TT-HALL-15**: med: five identities in one frame; made as an edit of the HALL-11 frame
- **TT-HALL-16**: med: dignity (fully covered, no hand on her); the one word exact
- **TT-HALL-14B**: med: dignity (fully covered, no hand on her); the one word exact
- **TT-HALL-08B**: low: one face, one action
- **TT-HALL-17**: med: dignity (only her face, the braid and a shadow); the line exact
- **TT-HALL-13V**: med: fingers (count them); fallback: start with the dice already in the air
- **TT-HALL-06V**: med: 15 words; if drift, split at the dash and retake the second half (Day-0 V2 uses this shot)

## Files

- `shots.csv`: one row per shot with final frame and motion prompts (MB2 §6 columns + line_id, priority, used_in).
- `assets_needed.csv`: plates to attach; `sound.csv` and `music.csv`: what this unit needs; `edit_plan.csv`: where each shot lands.
- `qc.csv`: checks per shot; `screenplay.md`: scenes and lines in Devanagari with CE source and delivery.

Run order: START_HERE.md step 6. Prompts are final: paste them as they are; map [TAGS] to the locked plates (BUILD_SPEC §1).
