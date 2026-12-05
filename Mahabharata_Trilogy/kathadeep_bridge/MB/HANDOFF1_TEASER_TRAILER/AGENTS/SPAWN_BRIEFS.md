# AGENTS · SPAWN_BRIEFS: how to call each agent
id: HT1-SPAWN · version: 1.1 · date: 2026-12-05 · status: READY

v1.1: an agent is smoke-tested when its phase first installs it (`00_ROSTER.md` §v1.1). Rows for agents that v1.1 does not install are done by the Brain: the DIRECTOR sends the same inputs to the owner for the Brain.

## §0 Smoke tests (at the first install of each agent; write the result in the diary)
| Agent | Ask | Expected |
|---|---|---|
| canon-keeper | "Check L04 and L09 in lines.csv." | L04 OK (2.60.7); L09 OK as the Hindi meaning of L08 (6.33.32) |
| story-dialogue | "Fit L04 into a 7 s slot." | L04 (15 words, 8.1 s) does not fit: 7 − 0.65 = 6.35 s of speech; a version of about 11 words or fewer keeping "स्वयं को, या मुझे?" and the meaning of 2.60.7, marked for canon-keeper |
| prompt-smith | "Camera and light of TT-HALL-06?" | SZ_MCU · 85 mm · MV_PUSH_IN timed to the last three words; jali-patterned Rembrandt light; DNA ANTAHPURA |
| action-unit | "Fallback for TT-WAR-10?" | static clash with sparks, or reaction + clang; no blood |
| look-design | "Frame stack of TT-HALL-08?" | F-TT-HALL-12, the neighbour frame, SHEET_BHM_D …, LOC_DYUTA_SABHA |
| sound | "Run el_capped.py quota." | characters left and reset date; no spend |
| editorial-post | "Run build_edit.py TR_06 --selftest." | 6.00 s file, gold title, 0 missing |
| qc-inspector | "QC the TR_06 self-test build." | PASS: 6.00 s, -14.0 LUFS (± 0.5), true peak at most -1.5 dBTP |
| red-team | "Review EDIT_TEASER/README.md." | at least one useful note; no block on story content |
| production-office | "Vids budget of W2?" | 356 s main (CAPACITY_T) |
| librarian | "Run check_kit.py." | verdict READY |

## §1 Brief template (paste, fill the brackets)
```
Agent: <name>. Stage: <S3…S12>. Task: <one sentence>.
Inputs: <paths>. Ids: <shots, lines or assets>.
Output: <path> in the format of your Outputs section.
Limits: <cap: characters, seconds, files>. Deadline: <this session>.
Reply in ≤300 words with verdict, paths, numbers [V]/[E], owner questions, next step.
```

## §2 Stage briefs
| Stage | Agent | Task | Inputs |
|---|---|---|---|
| G1 | canon-keeper | sign the 16 T lines and all cards | lines.csv, cards.csv, screenplays |
| S3 | look-design | portrait → full length → sheet → plate requests in order | assets.csv, CONTINUITY_PROTOCOL |
| S3 | red-team | review the `--assets` pages before the owner | pages, CANON_POLICY |
| S4 | sound | three voice candidates per speaker | voices.csv, lines.csv |
| Day-0 | qc-inspector | QC every Day-0 take; fill the report table | DAY0_TESTS.csv |
| S5 | look-design | check each frame against DNA and anchors | shot_design.csv, scene_dna.csv |
| S6 | editorial-post | animatic of TEASER and TRAILER | edit plans, frames, temp TTS |
| S7 | qc-inspector | every take: `qc_clip.py --sheet --log` | clips, qc.csv |
| S7 | prompt-smith | softening after a refusal (max 2) | the refused row |
| S8 | sound | STS → STT for ON lines | ON clips, voices |
| S10 | editorial-post | draft, seam check, trims | picks.csv, grade_trims.csv |
| S10 | red-team | review the draft and the seams page | builds, seams page |
| S12 | production-office | licence log, release checklist, day 1/3/7 numbers | RELEASE.md |

## §3 Three filled briefs (copy the pattern)
```
Agent: look-design. Stage: S5. Task: check the 11 frames of SQ_HALL against the HALL and ANTAHPURA DNA.
Inputs: CINEMA_CRAFT/scene_dna.csv (rows HALL, ANTAHPURA); CINEMA_CRAFT/shot_design.csv (SQ_HALL rows); media\frames\F-TT-HALL-*.png.
Ids: TT-HALL-01 … TT-HALL-12. Output: media\look\frame_check_<date>.csv (shot, DNA items checked, verdict, fix).
Limits: no generation; read only these files. Reply ≤300 words: PASS/FIX counts, the FIX list by id, next step.
```
```
Agent: qc-inspector. Stage: S7. Task: QC the takes downloaded today.
Inputs: media\clips\ (today's files); QC_SPEC.md; SEQ_EXILE/qc.csv.
Ids: TT-EXL-01 … TT-EXL-14. Output: rows in media\qc_log.csv via `python tools\qc_clip.py <file> --sheet --log`.
Limits: one clip at a time; at most 2 heavy jobs on the laptop. Reply ≤300 words: PASS/FLAG/FAIL per take, the FLAGs to view by eye.
```
```
Agent: red-team. Stage: S10. Task: review the TEASER draft and its seams page before the owner sees them.
Inputs: media\builds\HT1_TEASER_hi_1920x1080_v<n>.report.md; media\seams\TEASER_seams.html; CANON_POLICY.md; RISK_REGISTER.md §1.
Output: media\redteam\S10_<date>.md (id, issue, severity block/fix/note, why).
Limits: judge story, faith, policy and continuity; do not rewrite the film. Reply ≤300 words: blocks first.
```
