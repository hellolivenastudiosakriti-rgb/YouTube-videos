# BRAIN · DECISIONS, part 1 (B01-B33)
id: HT1-BRAIN-DECISIONS-1 · version: 1.1 · date: 2026-12-06 · status: READY

B01-B19, moved here unchanged from `DECISIONS.md` on 5 Dec (B44) so that file stays under 12 KB. B20-B33 followed, unchanged, on 6 Dec (B47). Append-only: never edit a line; a change is a new line in `DECISIONS.md` that names the one it replaces.

| Date | Id | Decision | Reason |
|---|---|---|---|
| 2026-12-05 | B01 | Teaser "प्रश्न" 90 s and trailer "यदाश्रौषम्" 2:51.5, plus 8 cut-downs | U4: teaser and trailer first, at full effort |
| 2026-12-05 | B02 | Story told through questions (dice → Draupadī's question → Kurukshetra); no answers in the teaser | P6 and P7: a hook in 5 s, curiosity over exposition |
| 2026-12-05 | B03 | Disclaimer card after the last frame, not before (veto: `build_edit.py --disc first`) | the first seconds decide retention; the card runs 5 s in cuts of 45 s and more, 2 s in 15-30 s cuts, none in the 6 s bumper |
| 2026-12-05 | B04 | TT-HALL-06 is set in the antaḥpura, not the hall | CE 2.60.7: Draupadī sends the messenger to ask in the hall |
| 2026-12-05 | B05 | Every shot names size, angle, lens and one move from the 75-term camera library; 14 static, 7 push-ins | "cinematic" tells the model nothing; push-in monotony |
| 2026-12-05 | B06 | Light per scene DNA from a 47-style library; 6 modern styles rejected, 12 adapted to the period | the light must have a source that existed then |
| 2026-12-05 | B07 | 17 turnaround sheets for every non-locked character in 2 or more shots | faces and costumes drift without a sheet in the stack |
| 2026-12-05 | B08 | Scene master first, then make order; frame stacks of up to 14 images in a fixed order | continuity across cuts (owner's screenshot request) |
| 2026-12-05 | B09 | Joins M, J0, J1, J2; never a last frame as a start frame; never Extend | MB2 §8: drift compounds |
| 2026-12-05 | B10 | Camera tests K1-K4 on Day-0 before those moves are spent on | spiral, rack focus, drift and Dutch angle are unproven on the generators |
| 2026-12-05 | B11 | Realism tails on every frame, motion and portrait prompt (large-format camera, pores, grain, motivated light) | AI tells: plastic skin, flat light |
| 2026-12-05 | B12 | Grade per DNA, approved per-shot trims from seam_check, film finish only in the final | one look per scene; seams measured, not guessed |
| 2026-12-05 | B13 | Cards and burned subtitles typeset by headless Chrome | libass misplaces Devanagari matras |
| 2026-12-05 | B14 | One sequence = one platform and one account | the same model version within a scene keeps the look |
| 2026-12-05 | B15 | 11 agents; a maker never checks its own work; opus only for judgement | MB1 §7B; token economy |
| 2026-12-05 | B16 | v1.1: Phase 1 = every reference for teaser and trailer first (134 prompts, 4 waves); owner picks, Brain verdict locks; no video before "Phase 1 closed" | owner, 5 Dec night |
| 2026-12-05 | B17 | v1.1: the laptop automates only; the Brain judges pictures, words, canon and gates; judgement agents (01-05, 09) not installed | owner: "udhar sirf automation, review sab Brain" |
| 2026-12-05 | B18 | v1.1: agents installed per phase, at most 2 at once, never talking to each other; model and effort set in each agent file | owner: tokens must not be wasted |
| 2026-12-05 | B19 | v1.1: kit in its own sparse clone (`<ROOT>\HT1`) inside the owner's Mahabharat folder; prologue untouched; laptop never commits or pushes | owner: new session in the existing folder |
| 2026-12-05 | B20 | v1.2 Craft v2: five joins (cut, flash, whip, wipe, dissolve), set per edit row; never a dip to black | MB2 rule 8 (no black blinks, 0.6 s dissolves); the reference reels' energy without cheap effects |
| 2026-12-05 | B21 | Slow motion only at peaks (`SP_SLOWMO`: 10 shots and their twins), never in dialogue; edit speed 0.87-3.0x, no frame blending, no freeze. Replaces LOOK_BIBLE rule 9 "four times" | owner OK, 5 Dec night; MB2 edit rule (at most 1.15x slower) |
| 2026-12-05 | B22 | Hidden joins: six shots end on an in-camera fill (dust, pillar, body, flare); four inserts HALL-13, FLD-10, FLD-11, WAR-14 (arrow-cam); all gated by Day-0 K5-K10 | joins the viewer does not see; punctuation for the cut |
| 2026-12-05 | B23 | Teaser v2 90.0 s and trailer v2 2:49.3, with same-take returns, L-cuts and overlays. Replaces the runtimes in B01; B01's story stays | the G1 "dhamakedar" pass |
| 2026-12-05 | B24 | Instagram: teaser and trailer turned 90° full screen (`--rotate`), plus reels TZ_RQ 30 s, TZ_RK 25 s, TR_RW 20 s from 8 native 9:16 twins (2 takes each, about 120 Vids s, made only after the 16:9 shot is approved) | owner, 5 Dec night |
| 2026-12-05 | B25 | Music is our own AI music: Flow Music first, ElevenLabs Music by hand as the option; instrumental; never another creator's track; the reference reels teach craft only | owner, 5 Dec night: "music hmara khud ka AI generated hoga" |
| 2026-12-05 | B26 | Phase 1 batches are pinned: a re-run of `make_phase1.py` keeps every step and batch; new rows go to new batches (`--fresh` renumbers) | the DIRECTOR is in the middle of wave 1 |
| 2026-12-05 | B27 | Owner faces: ten looks take the face from the owner's earlier photos (`media\owner_refs\`), made again with the kit's prompts as REDO rounds (`PHASE1_OWNER_FACES.md`, `PHASE1_VERDICTS\OF_*.txt`); kit costume kept for DRP_C, DRP_B braid, KRN_C age 45, BHS_C at court. Replaces "the MB2 image is a candidate only; the CE design wins" for these looks; canon flag C3 | owner, 5 Dec night |
| 2026-12-05 | B28 | The laptop and the Brain run on different accounts: status and review folders come by hand through the owner; verdicts and Brain prompt files go to the laptop by git only (`PHASE1_VERDICTS\`); `review_pack.py` v1.2 adds `+attach` | the DIRECTOR's three routes; the owner's go |
| 2026-12-05 | B29 | S4 teaser audition: 7 characters × 3 voices already in the account, chosen by name; 21 takes, multilingual v2, one setting, 585 characters; ids looked up at run time and never written; candidates in `S4_AUDITION_TEASER.csv` | owner: "haan, voice audition shuru karo" |
| 2026-12-05 | B30 | Photo 6 is Sañjaya (SNJ_B), not Droṇa: `OF_B02_SNJ_B.txt` takes his face, beard, build and gold hoop earrings from the photo and keeps the kit's white turban with a small gold jewel and the orange-and-gold sash (the shots name him by the turban); `OF_B01_DRO_C.txt` is withdrawn and DRO_C goes the usual way. Corrects the Brain's guess in B27 | owner, 5 Dec night: "Photo 6 sanjay hai" |
| 2026-12-05 | B31 | One timbre per character; the emotion changes per line: ON lines take it from the video performance through STS, OFF lines from eleven_v3 English direction tags written from the `delivery` column. Brain picks for the owner's ear, by measurement (pitch, depth, roughness, timing), not by ear: SHK 3 Kabir R, YUD 1 Viraj, DRP 2 Riya Rao, BHS 3 Shardul K, BHM 2 Taksh, ARJ 1 Vikram, DHR 3 Sanjay (time: Grandpa Danish is truer to 90 but 46% slower than the plan). 14 situation takes, 971 characters (`S4_AUDITION_TEASER.csv` rows `<n>v3`). The owner confirms; then `pick` is filled | owner: "har situation ke hisaab se ... tm chun ke btao" |
| 2026-12-05 | B32 | Beauty within canon: every CE fact of a look is fixed (age, build, skin, hair, costume, ornaments, weapons); within them the pick goes to the most screen presence | owner: "authentic bhi rehna hai ... thoda character acha banayenge" |
| 2026-12-05 | B33 | The DIRECTOR picks and LOCKs Phase 1 takes itself by `PHASE1_SELF_PICK.md` (hard checks, then presence, expression, sharpness, continuity; FLAG after two failed rounds); the owner sees the pick sheets and may change any pick; the Brain sees FLAG rows. Replaces B17 for Phase 1 pictures; canon, words and gates stay with the Brain | owner: "udhar khud se select krwa du" |
