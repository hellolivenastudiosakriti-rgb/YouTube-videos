# CUTDOWNS: eight shorter versions
id: HT1-CUTDOWNS-README · version: 1.1 · date: 2026-12-07 · status: READY

All rows are in `cutdowns.csv` (cut, order, item, src, start, dur, lines, fx, letterbox, v_crop_x, card_text, runtime). Every cut was checked like the main edits: exact runtime, ON lines fit their rows, no overlapping lines, 0.3 s handles inside every clip. They reuse the main shots only: no extra generation.

| Cut | Length | Format | Use | Built from |
|---|---|---|---|---|
| TZ_60 | 60.0 s | 16:9 | ads, embeds, shares | teaser with a shorter field act; ends on the whisper stinger |
| TZ_30 | 30.0 s | 16:9 | pre-roll | "जितम्!" → Draupadī's question → Bhīṣma's silence → release card |
| TZ_15 | 15.0 s | 16:9 and 9:16 | bumper, Short | the question → a thousand suns → he rises → title |
| TZ_V45 | 45.0 s | 9:16 | Shorts and Reels launch | dice → "जितम्!" → the full question → Bhīṣma → the vow → the field → he rises |
| TR_60 | 60.0 s | 16:9 | ads, shares | prologue line, the target, the dice, the vow, the embassy, Kurukṣetra, the montage, "केवल दस बचे", title |
| TR_30 | 30.0 s | 16:9 | pre-roll | the question, the vow, the suns, three war shots, the maces, "केवल दस बचे", title |
| TR_15 | 15.0 s | 16:9 and 9:16 | bumper, Short | "केवल दस बचे" → war → title → release |
| TR_06 | 6.0 s | 16:9 | YouTube bumper ad | "स्वयं को, या मुझे?" → title |
| TZ_PUKAR | 27.3 s | 16:9 | scene teaser "पुकार" (B70) | the dice → he stakes her → "जितम्!" → the pull → her cry "गोविंदा!" → 0.7 s silence → the sung title (`SCENE_TEASERS.md`) |
| TZ_PRASHN | 38.9 s | 16:9 | scene teaser "प्रश्न" (B70) | "जितम्!" → her question, fierce → Bhīṣma cannot answer → "हर युद्ध एक प्रश्न से शुरू होता है।" → the vow → the sung title |

## Rules
- **Disclaimer:** `build_edit.py --disc auto` adds DISC (5 s) after cuts of 45 s and more, DISC-S (2 s) after the 15 s and 30 s cuts, and nothing after the 6 s bumper (its disclosure is the platform's AI label and the description). The card is not counted in the runtime.
- **Music:** a cut-down borrows, row by row, the music that plays under the same item in the main edit (automatic draft music edit). If a join sounds abrupt, EDITORIAL moves the join to a cut or a hit, or the owner generates a dedicated cue from the main cue's prompt with the cut's length.
- **Sanskrit with meaning:** TZ_60 and TR_60 keep L08 + L09; TZ_15 keeps L09 only (Hindi); no cut keeps Sanskrit without its meaning.
- **Vertical (9:16):** `--vertical` crops each row at `v_crop_x` (the subject's place in the frame, 0 = left edge, 1 = right edge). EDITORIAL checks every row on the contact sheet of the chosen take and corrects `v_crop_x` in the CSV before the final. Subtitles are burned (`--subs hi`), placed clear of the platform buttons.

## Commands
```
python tools\build_edit.py TZ_60 --mode final --preset slow
python tools\build_edit.py TZ_V45 --vertical --subs hi --mode final
python tools\build_edit.py TR_06 --mode final
```
