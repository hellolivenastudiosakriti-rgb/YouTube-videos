# SEQ_WAR — The war montage
id: HT1-SQ_WAR-README · version: 1.0 · date: 2026-12-05 · status: READY

**Purpose.** Act IV of the trailer: 19.5 s of music and sound only. Volley, arrow storm, the grandsire, elephants, the wheel formation, the boy, night battle, the giant, Karṇa and Arjuna drawing, the mace spark. Made after Day-0 decides the platform.

| | |
|---|---|
| Production order | 6 (0 = first, made with the Day-0 tests; 6 = last) |
| Platform and account | Vids W3, Vids W3 9:16 (one sequence = one platform + one account) |
| Shots | 16 main + 0 ALT; HERO: TT-WAR-01 TT-WAR-02 TT-WAR-03 TT-WAR-04 TT-WAR-05 TT-WAR-06 TT-WAR-08 TT-WAR-09 TT-WAR-10 TT-WAR-11 TT-WAR-15 |
| Raw seconds | 260 main + 0 ALT (sec × takes, upper bound) |
| Spectacle level | 5 of 5 |
| Used in | TEASER, TRAILER, TR_60, TR_30, TR_15, TZ_RK, TR_RW |

## What the owner looks for on the phone page

- no blood, no wounds, no falling bodies in close-up
- counts: horses, wheels, tusks, trunks
- readable action in every 1.5-2.5 s
- Pāṇḍava side left facing right, Kaurava side right facing left

## Risks and fallbacks (from shots.csv)

- **TT-WAR-02**: med: Day-0 C1
- **TT-WAR-03**: high: Day-0 C2
- **TT-WAR-04**: high: Day-0 C3
- **TT-WAR-05**: high: Day-0 C4
- **TT-WAR-06**: high: Day-0 C5 (also re-run on Vids)
- **TT-WAR-10**: med: Day-0 C6
- **TT-WAR-11**: med: Day-0 C7
- **TT-WAR-12**: med: combat filter; Day-0 V5
- **TT-WAR-14**: med: the mirror or the letter fix may change the arrow; fallback: the owner's image with only the letters removed; never flip a picture that carries the ✦ mark (B46)
- **TT-WAR-15**: med: the impact may look like a cartoon; keep it to fire, dust and light
- **TT-WAR-14V**: med: the mirror or the letter fix may change the arrow; fallback: the owner's image with only the letters removed; never flip a picture that carries the ✦ mark (B46)

## Files

- `shots.csv`: one row per shot with final frame and motion prompts (MB2 §6 columns + line_id, priority, used_in).
- `assets_needed.csv`: plates to attach; `sound.csv` and `music.csv`: what this unit needs; `edit_plan.csv`: where each shot lands.
- `qc.csv`: checks per shot; `screenplay.md`: scenes and lines in Devanagari with CE source and delivery.

Run order: START_HERE.md step 6. Prompts are final: paste them as they are; map [TAGS] to the locked plates (BUILD_SPEC §1).
