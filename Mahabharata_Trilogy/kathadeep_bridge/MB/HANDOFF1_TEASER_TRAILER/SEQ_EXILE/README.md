# SEQ_EXILE — Exile, the gods and the embassy
id: HT1-SQ_EXILE-README · version: 1.0 · date: 2026-12-05 · status: READY

**Purpose.** Act II tail and Act III of the trailer: the exile walk, the hunter (Kirāta), the gift, the Yakṣa's lake, the embassy light and Duryodhana's refusal (the trailer stinger).

| | |
|---|---|
| Production order | 5 (0 = first, made with the Day-0 tests; 6 = last) |
| Platform and account | Vids W4 (one sequence = one platform + one account) |
| Shots | 11 main + 3 ALT; HERO: TT-EXL-01 TT-EXL-02 TT-EXL-06 TT-EXL-08 TT-EXL-12 TT-EXL-14 |
| Raw seconds | 216 main + 52 ALT (sec × takes, upper bound) |
| Spectacle level | 4 of 5 |
| Used in | TRAILER, TR_60 |

## What the owner looks for on the phone page

- Śiva as a real actor-hunter whose face is lost in light; no statue look
- the Yakṣa is only a voice over the lake and the crane
- embassy: light from the envoy, two arms, four seers distinct; kings shield their eyes
- Duryodhana cold and quiet in the stinger, no shouting

## Risks and fallbacks (from shots.csv)

- **TT-EXL-01**: med: seven people; faces small by design
- **TT-EXL-05**: high: animal + two archers; Day-0 C11
- **TT-EXL-06**: high: deity look may drift; Day-0 C12
- **TT-EXL-08**: med: five people; refusal risk "dead bodies" -> wording "as if asleep"
- **TT-EXL-11**: med
- **TT-EXL-12**: high: deity iconography drift; Day-0 C13; fallback: light + reactions only

## Files

- `shots.csv`: one row per shot with final frame and motion prompts (MB2 §6 columns + line_id, priority, used_in).
- `assets_needed.csv`: plates to attach; `sound.csv` and `music.csv`: what this unit needs; `edit_plan.csv`: where each shot lands.
- `qc.csv`: checks per shot; `screenplay.md`: scenes and lines in Devanagari with CE source and delivery.

Run order: START_HERE.md step 6. Prompts are final: paste them as they are; map [TAGS] to the locked plates (BUILD_SPEC §1).
