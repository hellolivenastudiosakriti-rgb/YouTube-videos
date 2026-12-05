# SEQ_GFX — Ember plate for cards
id: HT1-SQ_GFX-README · version: 1.0 · date: 2026-12-05 · status: READY

**Purpose.** One looping plate of molten-gold embers behind every card and the title. Typography is added in post (BUILD_SPEC §4).

| | |
|---|---|
| Production order | 0 (0 = first, made with the Day-0 tests; 6 = last) |
| Platform and account | Flow (Omni 1.2) (one sequence = one platform + one account) |
| Shots | 1 main + 0 ALT; HERO: - |
| Raw seconds | 16 main + 0 ALT (sec × takes, upper bound) |
| Spectacle level | 2 of 5 |
| Used in | every card |

## What the owner looks for on the phone page

- no letters in the plate
- centre of the frame empty
- no stars

## Risks and fallbacks (from shots.csv)

- none above low

## Files

- `shots.csv`: one row per shot with final frame and motion prompts (MB2 §6 columns + line_id, priority, used_in).
- `assets_needed.csv`: plates to attach; `sound.csv` and `music.csv`: what this unit needs; `edit_plan.csv`: where each shot lands.
- `qc.csv`: checks per shot; `screenplay.md`: scenes and lines in Devanagari with CE source and delivery.

Run order: START_HERE.md step 6. Prompts are final: paste them as they are; map [TAGS] to the locked plates (BUILD_SPEC §1).
