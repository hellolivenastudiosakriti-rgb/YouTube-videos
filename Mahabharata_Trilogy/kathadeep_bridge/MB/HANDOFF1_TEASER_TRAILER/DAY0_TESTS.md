# DAY0_TESTS: what we measure before spending on the real shots
id: HT1-DAY0 · version: 1.1 · date: 2026-12-05 · status: READY

The exact frame and motion prompts, refs, seconds and pass conditions are in `DAY0_TESTS.csv` (36 rows). Every test is a real shot of the kit: a take that passes is kept and used. Results change routes and parameters, never the story or a line.

## 1. Before the tests
- Frames and plates for the tested shots exist and are approved (START_HERE step 5). The tests need: HALL-01, HALL-04, HALL-06, HALL-07, WAR-02…06, WAR-10…13, RISE-03, RISE-05, EXL-05, EXL-06, EXL-11, EXL-12, FLD-01, FLD-03, FLD-04, FLD-08 and the GFX plate; for K1-K10 also EXL-07, HALL-02, HALL-09, HALL-13, HALL-06V (made from the approved HALL-06 frame), NGT-05, FLD-11 and WAR-14.
- Write down each account's credits and Vids seconds before and after (read on the page, MB2 §8). Log every submit in the spend ledger.

## 2. Order and budget
| Block | Tests | Platform | Spend [E] | Decides |
|---|---|---|---|---|
| 1 | V1 HALL-01 (6 s) | Vids W1 | 6 s | how Vids counts seconds (c); whether refused or failed takes cost; download naming |
| 2 | V2 HALL-06 (12 s), V3 HALL-07 (10 s), V4 HALL-04 (6 s) | Vids W1 | 28 s | maximum key-shot length; the ON route; faces per frame |
| 3 | GFX-01 ember plate | Flow Omni 1.2 W1 | ~16 s, ~48 credits | the card plate (needed by every build) |
| 4 | C1-C18, one take each | Flow Omni 1.2, W1-W4 in turn | 128 s, ~384 credits | action success rate r, usable share u, combat wording |
| 4b | K1-K4 camera craft: EXL-07 rising spiral, HALL-02 rack focus during a word, NGT-05 drift past a flame, HALL-09 held Dutch angle | Flow Omni 1.2, W1-W4 | 28 s, ~84 credits | which advanced moves we may use; each has a written fallback (`CINEMA_CRAFT/shot_design.csv`) |
| 4c | K5-K10 Craft v2: WAR-14 arrow-cam, FLD-11 flare out, FLD-01 dust out, HALL-09 body out, HALL-06V native 9:16, HALL-13 slow-motion hand | Flow Omni 1.2, W1-W3 | 44 s, ~132 credits | which Craft v2 moves we may use; each has a written fallback (`if_fail` in the CSV) |
| 5 | V5 WAR-12, C1v WAR-02, C5v WAR-06, C10v RISE-03 | Vids W3 | 26 s | the war route and the spectacle route |
Total about 60 Vids seconds and about 650 Flow credits (`CAPACITY_T.md`). Stop a block at an "unusual activity" warning.

## 3. How to judge a take
Pass needs all of: identity and counts right against the plates; no morphing, extra limbs or melting in **the last third**; the action readable and finished inside the clip; nothing the faith rules forbid (`CANON_POLICY.md` §4); for ON tests, STT of the STS output matches the line (V3: at least 10 of 11 words, then the fixes of `SOUND_BIBLE.md` §4). Use `qc_clip.py --sheet` for every take and look at the sheet; RED_TEAM gives the second opinion on V2, V3, C13 and C14.

## 4. Decisions the results make
| If | Then |
|---|---|
| V1 shows Vids charges per generated second, failed takes free | keep `CAPACITY_T.md` as is |
| V1 shows failed or refused takes cost seconds | cut planned takes of support shots to 1; re-run the capacity sum |
| V2 passes (12 s holds face, garment and words) | key ON shots may run 10-12 s on Vids |
| V2 fails | split L04 at the first dash into two 8 s clips (HALL-06a, HALL-06b); the edit plan already cuts there for the trailer |
| V3 passes | all ON shots stay on Vids |
| V3 fails | ON shots of HALL, FIELD, NIGHT, EXILE move to Flow Omni 1.2 on the same accounts (about 990 credits, `CAPACITY_T.md`) |
| V4 fails | at most two named faces per frame: HALL-04 becomes two shots |
| V5 passes and C1v/C5v look at least as good as C1/C5 | SEQ_WAR stays on Vids W3 |
| V5 refused, or Flow clearly better | SEQ_WAR moves to Flow Omni 1.2 (about 564 credits, `CAPACITY_T.md`) |
| C-test fails twice after softening | use that shot's fallback (risk column) or a spare type from `ACTION_BIBLE.md` §2 |
| C10v better than C10 | RISE-03 stays on Vids; otherwise it moves to Flow |
| C9 or C17 fail | the ALT stays out (Khāṇḍava, Virāṭa) |
| K5 fails twice | WAR-14 is dropped: the draw flashes straight into the title (teaser) or the volley (trailer) |
| K6, K7 or K8 fails | that shot ends on a plain cut: the fill is taken out of its prompt and its join becomes a cut |
| K9 fails | no twins: the reels use 9:16 crops of the 16:9 takes (saves about 120 Vids s) |
| K10 fails | the teaser opens on HALL-01 as in v1 |

## 5. Report back (EXEC_REPORT_<date>.md, at most 2 pages)
```
| test | shot | platform/account | takes | pass | seconds or credits charged | what failed | wording that worked |
Parameters: c(Vids) = … s per s; c(Flow 1.2) = … credits per s; r(action) = …; u(cut 3-4 s) = …; max ON length = … s
Routes chosen: ON → Vids|Flow; WAR → Vids|Flow; RISE-03 → Vids|Flow
Operator throughput: … accepted clips per hour
```
The Production Brain updates the plan from this report; the DIRECTOR does not redesign shots.
