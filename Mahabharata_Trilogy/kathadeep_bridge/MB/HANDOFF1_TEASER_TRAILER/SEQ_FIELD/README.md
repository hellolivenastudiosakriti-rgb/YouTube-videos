# SEQ_FIELD — Kurukṣetra, first dawn
id: HT1-SQ_FIELD-README · version: 1.0 · date: 2026-12-05 · status: READY

**Purpose.** Two armies, the conches, the bow slipping, Arjuna's "why fight", Kṛṣṇa's answer "कालोऽस्मि", the form of Time, a sky of fire swallowing the hosts, and Arjuna rising. The emotional and visual peak of the teaser.

| | |
|---|---|
| Production order | 3 (0 = first, made with the Day-0 tests; 6 = last) |
| Platform and account | Vids W2, Vids W2 9:16 (one sequence = one platform + one account) |
| Shots | 14 main + 0 ALT; HERO: TT-FLD-01 TT-FLD-02 TT-FLD-03 TT-FLD-04 TT-FLD-06 TT-FLD-07 TT-FLD-08 TT-FLD-09 TT-FLD-10 TT-FLD-11 |
| Raw seconds | 292 main + 0 ALT (sec × takes, upper bound) |
| Spectacle level | 5 of 5 |
| Used in | TEASER, TRAILER, TZ_60, TZ_30, TZ_15, TZ_V45, TR_60, TR_30, TZ_RK, TR_RW |

## What the owner looks for on the phone page

- Kṛṣṇa = the locked KRISHNA images, two arms, one peacock feather
- four white horses, the orange ape banner, one tall dark bow (Gāṇḍīva plate attached)
- sun rising screen-right behind the Kauravas; Pāṇḍavas left facing right
- FLD-08: pure light in the sky, no figure and no face in it

## Risks and fallbacks (from shots.csv)

- **TT-FLD-01**: med: the thunderbolt shape; fallback: drop that sentence and keep the scale
- **TT-FLD-03**: med: horse count; the chariot must match its LOCKED plate and FLD-08/09 (B55)
- **TT-FLD-08**: high: the model may draw calendar art or one calm figure; fallback: the variant with the most real fire and light, and in the edit the 3.5 s with the streams and the mouths
- **TT-FLD-11**: med: fingers and string (count them); fallback: FLD-09 alone
- **TT-FLD-11V**: med: fingers and string (count them); fallback: FLD-09 alone

## Files

- `shots.csv`: one row per shot with final frame and motion prompts (MB2 §6 columns + line_id, priority, used_in).
- `assets_needed.csv`: plates to attach; `sound.csv` and `music.csv`: what this unit needs; `edit_plan.csv`: where each shot lands.
- `qc.csv`: checks per shot; `screenplay.md`: scenes and lines in Devanagari with CE source and delivery.

Run order: START_HERE.md step 6. Prompts are final: paste them as they are; map [TAGS] to the locked plates (BUILD_SPEC §1).
