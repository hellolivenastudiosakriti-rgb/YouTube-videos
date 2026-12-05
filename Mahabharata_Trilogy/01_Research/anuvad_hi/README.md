# anuvad_hi: complete Hindi translation of the Mahābhārata (BORI CE)
id: MB-HI-00 · version: 1.0 · date: 2026-12-05 · status: ACTIVE

**Owner decision (5 Dec):** translate the whole CE before the script is strengthened, so nothing important is missed.

## Scope
- **Source:** the BORI Critical Edition constituted text.
  - 18 parvas, 1,995 adhyāyas, 73,816 units (73,436 verses and 380 prose units) [V].
- **Star passages (*) and Appendix I** are not translated. When a famous one belongs to an adhyāya, its number is noted in that adhyāya's file.
- **Progress:** `PROGRESS.csv` has one row per adhyāya.
  - `in_script` = Y if the current script touches that adhyāya.
  - `units_cited` = units inside the script's cited ranges.

## File format
One file per adhyāya, for example `P01/01.001.md`.
- **Header:** id, version, date, status, units.
- **Front matter:**
  - सार (2-5 lines);
  - पात्र;
  - स्थान;
  - फ़िल्म-उपयोग: scene id, narrate, or candidate;
  - रस-टैग: action, emotion, conflict, heroism, humour, romance, wonder, teaching.
- **Body:** every unit, in order, in groups of 1-4 per paragraph, with the unit numbers in bold. Speaker lines follow the CE.

## Rules
1. **Complete and in order.** Nothing summarised, skipped or added.
2. **Faithful to the constituted text,** in clear modern Hindi that reads well aloud.
3. **Names** use standard Hindi spelling. An epithet is kept and glossed once per adhyāya: पार्थ (अर्जुन).
4. **Notes** are rare, in square brackets, and start with "टि.".
5. **No Sanskrit text is reproduced here,** because the CE e-text is © BORI. Look up any unit with `python3 04_Production/tools/mbh.py v 1.1.1`.
6. **QA flag:** every file is M (translated by Claude, not checked by a scholar). Any line that goes into the film gets the CANON_KEEPER check and becomes V or NR.
