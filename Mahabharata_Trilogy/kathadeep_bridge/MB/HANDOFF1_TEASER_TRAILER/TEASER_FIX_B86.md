# TEASER_FIX_B86: teaser v2 — the owner's Krishna, cosmic form and arrow, and the Bible's good notes
id: HT1-TEASER-FIX-B86 · version: 1.0 · date: 2026-12-09 · status: READY

For the laptop DIRECTOR. One job at a time, in this order. Every prompt and stack is in `SEQ_*/shots.csv` (run `git pull` first; then `python _gen/make_kit.py` is NOT needed, the files are already generated).
Every new frame: agent **Sanjaya** (qc-inspector) audits it beside its neighbours (`python tools/storyboard.py --audit TEASER --embed`) before FRAME OK. The maker never audits its own frame. ✦ and AI marks stay untouched (B46).
3-strike rule: a job that fails 3 times stops with a FLAG in `LAPTOP_LOG.md`; go on with the next job.

## 0. Setup (once)
1. Reinstall the agents: copy `AGENTS/subagents/*.md` over the old ones in the laptop's agent folder. They now have names (Vyasa … Shuka, see `AGENTS/00_ROSTER.md` B86) and memory files in `AGENTS/memory/`. Do NOT install the Gemini Bible's 7 agents; remove them if they were installed.
2. From Flow, download the owner's three images of 9 Dec into `media\refs\owner_9dec\`: the Krishna portrait → `KRISHNA_SHYAMA.png`, the cosmic form → `FAV_COSMIC.png`, the arrow → `FAV_ARROW.png`. These are LOCKED (assets KRISHNA, FAV_COSMIC, FAV_ARROW). Never regenerate them.
3. Line in `BRAIN_SEED/LAPTOP_LOG.md` after each job below.

## 1. Krishna: the same frames, only Krishna changed (Flow image edit)
| Row | Shot | Stack (in this order) |
|---|---|---|
| 24 | FLD-03 | the current frame, KRISHNA_SHYAMA |
| 27 | FLD-05 | the current frame, KRISHNA_SHYAMA (only his shoulder is in it: edit only if his skin shows) |
| 30 | FLD-09 | the current frame, KRISHNA_SHYAMA |
| trailer | FLD-06 | the same edit, after the teaser (it is not in the teaser cut) |
Prompt: the `frame_prompt` of the row (it starts "The first attached image is the current frame … change only the charioteer").
Sanjaya checks: dark warm brown skin (never blue), the same face as KRISHNA_SHYAMA, gold headband with one peacock feather, everything else unchanged, Arjuna behind him where the shot has him.

## 2. FLD-08 (row 29) from the owner's cosmic image (one edit at a time)
Start from `FAV_COSMIC.png`. Four edits, each on the result of the one before; check after each:
1. "Keep everything; change only the horses: four white horses, standing still, facing screen-right."
2. "Keep everything; change only the chariot: the golden-brown carved chariot of the attached plate, with its dome canopy and one orange banner with an ape emblem." (attach OBJ_CHARIOT_ARJUNA)
3. "Keep everything; change only the kneeling archer: bronze armour with gold trims and the bronze kirita crown of the attached portrait, seen from behind, joined palms." (attach ARJ_H)
4. "Keep everything; the two armies stand still in their ranks; nobody runs or fights."
If an edit changes the cosmic form itself, undo it and FLAG; the form must stay as the owner made it.

## 3. WAR-14 (row 32) from the owner's arrow (one edit)
Start from `FAV_ARROW.png`: "Keep everything; the arrow flies toward screen-right instead of screen-left (mirror the composition), and the shaft is plain carved wood with no letters, signs or writing." (The letters on the shaft are not real words; Pandavas shoot screen-right.)
Never flip the picture yourself: the ✦ must stay as it is. If Flow cannot do it in 3 tries: keep the owner's image with only the letters removed and FLAG the direction.

## 4. HALL-08B (row 18): a new angle (the Bible found the duplicate)
New frame from its row (Duhshasana alone, medium close-up, 85 mm, holding the cloth taut toward screen-left, sneering). Stack from `ref_stack_frame`. It must not look like the 14B frame.

## 5. Arjuna: one face
FLD-07 (row 28) and FLD-11 (row 31) (full beard in the clips): frame edit from their rows (`_ARJ_EDIT`: change only Arjuna to his ARJ_H portrait, short neat beard). FLD-04 only if Sanjaya finds it differs.

## 6. Clips (Vids, 1080p, Animate from the frame, the row's `motion_prompt` pasted exactly)
FLD-03, FLD-05 (if edited), FLD-09, FLD-08, WAR-14, HALL-08B, FLD-07, FLD-11, and new takes of HALL-02 and HALL-05 (their prompts now say the dice stay nuts, never pip cubes).
After each: `qc_clip.py` + a 12-frame grid; Sanjaya: Krishna's skin in every frame, dice in every frame, no drift in the part the edit uses.

## 7. Teaser v2
1. `python tools/build_edit.py TEASER --mode draft` (as B84). Rows 9 and 12: the L-cut now equals the cutaway (1.5 s, 1.4 s); listen at 22 s and 31 s: one voice, no echo.
2. Loudness -14 LUFS ±0.5, true peak ≤ -1.5 dBTP.
3. Storyboard audit of all rows.
4. Report: `BRAIN_SEED/FIX_RESULTS_8DEC.md` §14 (what was done, picks, FLAGs, credits) and `LAPTOP_LOG.md`; then one bundle as before. Name in the report every generated file you changed by hand.

## 8. Not now
The trailer's 34 frames wait until the owner says the teaser v2 is OK.
