# GATES_REPORT: MB1 §10 quality gates for Handoff 1
id: HT1-GATES · version: 1.1 · date: 2026-12-05 · status: READY

Run on the files on disk on 5 Dec. [V] = measured by a script or checked against the CE e-text; [E] = estimate. Every problem a gate found was fixed in the generators (`_gen/`), the kit was rebuilt, and the gate was run again.

| # | Gate | Result |
|---|---|---|
| 1 | Pre-mortem | 22 failure modes, each with its fix: P1-P17, plus P18-P22 added today (`RISK_REGISTER.md` §1) |
| 2 | Red team against MB2 §8 | PASS after 11 fixes made today; 3 accepted deviations (§2) |
| 3 | Consistency pass | PASS after 3 fixes (§3) |
| 4 | Execution readiness (MB2 §6) | `CHECK_REPORT.md`: READY, 13 checks, 1 WARN (a 12.0 KB screenplay) |
| 5 | Capacity | fits with margin (§5) |
| 6 | Smoke tests on paper | 11 of 11 agree with the data (§6) |
| 7 | Faith and policy | PASS; 4 actions for the owner (§7) |

## 2. Red team against MB2 §8
| MB2 §8 lesson | How the kit meets it | Measured [V] |
|---|---|---|
| One picture = one moment, never "then" | the frame tail "one single continuous shot showing one moment" | 0 of 63 frame prompts contain "then" |
| Light and weather in every frame; restate place, people, light; attach the previous frame | scene light per DNA, continuity sentence, frame stacks led by the scene master | 63 of 63 frames name a light source; 46 of 63 stacks carry an earlier frame of the scene |
| Positive wording; never name what you do not want | only MB2's own tail carries "no …" | 0 negatives outside the tail; 0 banned words (check_kit) |
| Character plates on a plain background | portrait and sheet prompts | 73 of 87 assets say plain background; the other 14 are places, crowds, the locked KRISHNA images, the ember plate and voices |
| Recurring objects need their plate in every frame | chariots, bows, maces, dice, lamp as `OBJ_*` | every hero chariot frame carries its plate (**fixed today: FLD-07**); 6 frames show crowd or one-time chariots with counts written (accepted, below) |
| Back view plus "turns" invents a face | profiles, the turn named | 0 frames combine a back view with a turn |
| Push-in on a tiny far figure | static for far figures | 0 push-ins on wide, extreme-wide or establishing sizes |
| Black skies grow stars | "the dark sky stays plain" | 2 of 2 night skies (WAR-05, WAR-06) |
| Battle or fire words in a calm place | words checked per scene DNA | **fixed today:** "dust and smoke" removed from the motion look of all 63 shots; "burning eyes" (HALL-06, EXL-02), "burning voice" (HALL-06), "rims … with fire" (HALL-08), "blood-orange" (WAR-07, two DNA palettes) replaced |
| Motion: timed beats, one move, counts, key shots 6-8 s, the last third | timestamps; camera library; QC of the last third | every non-dialogue shot has timestamps; 63 of 63 one move; horses counted (**fixed today: EXL-13 "four horses"**) |
| Never "tripod" or "locked-off" | "Static shot: the camera holds perfectly still" | **fixed today:** 14 static motion prompts and the library said "locked off"; check_kit only caught the hyphen. Now 0, and check_kit catches every spelling plus "blood" and "gore" |
| Never a clip from the last frame of another | joins M, J0, J1, J2; no Extend | **fixed today:** the continuity protocol allowed both; now a last frame is only a pose reference for a new frame |
| Refused prompts: soften twice, then change the shot | prompt-smith; fallbacks | 30 of 30 Day-0 tests carry an if-fail route |
| Dialogue: 8-15 words per 8-15 s; STT readback | check_kit fit rule; S8 readback | 12 of 12 ON shots fit (longest: L04, 15 words, 8.1 s in 12 s) |
| Sound: only what is seen; no stray bells | the sound sentence | 63 of 63 motion prompts say "No bells" |
| Edit: voice + 0.35-0.5 s; slow ≤ 1.15×; never freeze | build_edit | 0 edit rows outside the speed limits; short takes are flagged, never frozen |
| Operations: names by title, every spend logged, read the balance | DIRECTOR charter; production-office | in `AGENTS/00_DIRECTOR.md` |

**Accepted deviations**
1. EXL-12 (10 s, no dialogue) is longer than 6-8 s: the slow crane needs the room. The trailer uses 7.5 s of it, and QC inspects the last third.
2. The army wides (FLD-01, EXL-11, WAR-05), Uttara's chariot (EXL-10), Kṛṣṇa's chariot (EXL-13) and the wheel insert (WAR-13) have no chariot plate. They are crowds or appear once; counts are written.
3. Lamp smoke stays in the dice hall: its oil lamps are the motivated source.

## 3. Consistency pass
- **Ids:** every ref, tag, line, sound, stack image and grade resolves (check_kit checks 4, 6, 8, 13) [V].
- **Names and ages:** all 12 speakers have voice and asset rows; all 12 ON prompts give the speaker's age as `voices.csv` does (for example DRP_C 35, SHK_B 60; BHS_C and DHR_C "very old") [V].
- **Places, checked against the CE [V]:**
  - HALL-06 is in the antaḥpura (2.60.7).
  - The field keeps 6.20.5: Kauravas face west, Pāṇḍavas face east.
  - **Fixed today:** EXL-13 had the DNA "Pandava camp at Upaplavya" with Draupadī's hair in its must-not-change list. It is Kuntī alone before Kṛṣṇa's chariot as he departs (1.1.120), in Hastinapura, where she lives in Vidura's house (5.88.1). It now has its own DNA, KUNTI.
- **Codes. Fixed today:** "C1" meant a Day-0 test, a canon conflict and a join type. The joins are now M, J0, J1, J2.
- **Numbers [V]:**
  - 63 shots, 34 lines, 87 assets, 51 sounds, 11 music cues.
  - Teaser 90.0 s, trailer 171.5 s, cut-downs exact. Every header is dated 2026-12-05.
  - **Fixed today:** DAY0_TESTS and ACTION_BIBLE quoted fallback costs of 2,400 and 640 credits. CAPACITY_T computes 990 and 564.

## 5. Capacity (re-done from shots.csv and DAY0_TESTS.csv)
| Pot | Need | Have |
|---|---|---|
| Vids, main | W1 250 · W2 356 · W3 294 + 20 (C1v, C5v, C10v) · W4 216 = **1136 s**; V1-V5 are the first takes of their shots | 4 × 500 = 2000 s (57 %); expected real use about 852 s [E] |
| Vids, ALT | 154 s, only if the runtime allows | inside the 2000 s |
| Flow | GFX-01 16 s + Day-0 C1-C18 and K1-K4 156 s = 172 s ≈ **516 credits** [E 3 per s]; worst case with both fallbacks about 2070 | about 4,000 a month (1,000 per AI Pro account × 4) [V plan terms; corrected 5 Dec, B41] |
| ElevenLabs | OFF lines and auditions about 7,500 characters, plus STS and STT | 202,403 characters left, resets 29 Dec [V] |
| Frames | free in Flow image mode | — |

## 6. Smoke tests on paper (against the data)
| Agent | Expected | The data says [V] |
|---|---|---|
| canon-keeper | L04 OK (2.60.7); L09 = the meaning of L08 (6.33.32) | lines.csv: L04 2.60.7 V; L08 and L09 6.33.32 V |
| story-dialogue | L04 does not fit 7 s; a version of about 11 words or fewer | L04: 15 words, 8.1 s; 7 − 0.65 = 6.35 s |
| prompt-smith | HALL-06: SZ_MCU · 85 mm · MV_PUSH_IN; jali Rembrandt light; ANTAHPURA | shot_design: SZ_MCU · AN_EYE · 85 mm · MV_PUSH_IN; LT_JALI LT_REMBRANDT LT_SOFT; ANTAHPURA |
| action-unit | WAR-10 fallback: static clash with sparks, or reaction + clang | Day-0 C6 points to the risk column fallback |
| look-design | HALL-08 stack: F-TT-HALL-12 first … LOC_DYUTA_SABHA | F-TT-HALL-12; F-TT-HALL-07; SHEET_BHM_D; SHEET_YUD_D; SHEET_ARJ_D; BHM_D; YUD_D; ARJ_D; LOC_DYUTA_SABHA |
| sound | `el_capped.py quota`: characters left, no spend | 202,403 left on 5 Dec |
| editorial-post | `build_edit.py TR_06 --selftest`: 6.00 s, gold title | 6.00 s, 0 missing (final mode, grade and finish); the TEASER self-test builds 95.0 s (90 + DISC) |
| qc-inspector | `qc_clip.py` on the self-test: PASS at -14 LUFS | TR_06 PASS -14.0 LUFS; TEASER PASS -13.9 LUFS, true peak -1.5 (**fixed today:** short cuts read 0.8 LU hot on the R128 meter; build_edit now trims to it) |
| red-team | a useful note on the TEASER README, no block | — (judgement) |
| production-office | W2: 356 s | CAPACITY_T: 356 |
| librarian | check_kit READY | READY |

## 7. Faith and policy
- **CANON_POLICY §4 scan [V].** 0 of 63 frame and motion prompts contain blood, gore, wound, severed, naked, bare shoulders, disrobing, statue, cosmic form, many or four arms, or third eye.
- **What the prompts show [V].**
  - Draupadī wears one garment over both shoulders (HALL-06).
  - FLD-08: "the sky holds only pure light", with no figure.
  - Śiva's face dissolves into light (EXL-06).
- **Publishing.**
  - YouTube's altered-or-synthetic-content label.
  - The DISC card in every cut of 15 s and more.
  - The BORI credit in every description.
  - Flow Music and ElevenLabs licence log (`RELEASE.md`).
- **Privacy [V].** Secret scan PASS: no key, e-mail, voice id or device id in the kit. No personal names in the new files.
- **Owner actions.**
  1. Make the repo private (Settings → General → Danger Zone); older files and the git history hold personal data.
  2. E-book: BORI's permission or legal advice first.
  3. A native speaker checks the Telugu and Tamil dubs.
  4. Pick the voices by ear (S4).

## 8. Re-check after Craft v2 (5 Dec, night)
- `make_kit.py`: 0 problems; teaser 90.0 s, trailer 169.3 s; the 8 cut-downs and 3 reels exact (TZ_RQ 30, TZ_RK 25, TR_RW 20 s). [V]
- `check_kit.py` v1.1: READY. Its new check (joins, speeds, same-take returns, L-cuts, overlays, twins, slow motion) caught all six errors injected into a copy. [V]
- `build_edit.py` v1.2 selftests: TEASER 95.00 s and TRAILER 174.29 s (with the 5 s disclaimer), -14.0 LUFS, 0 warnings, `--rotate` 1080×1920; reels TZ_RK and TR_RW; flash, whip, wipe and ramp frames checked on strips. [V]
- MB2 against Craft v2: no black between shots; dissolves 14 frames (0.6 s); never slower than 1.15x, no frame blending, no freeze; slow motion only where `SP_SLOWMO` says, never in dialogue. [V, check_kit]
- Phase 1: 134 prompts and 20 batches; every step, batch and prompt unchanged (pinned). [V]
- Capacity: Vids 1352 s main of 2000 (was 1136): +120 twins, +72 inserts, +24 for WAR-07 and WAR-13 now in the main cut; W2 keeps 38 s spare. Flow worst case about 2530 credits. [E, plan]
- G1 (the owner's OK on the screenplays) is asked again on a phone page for v2.
