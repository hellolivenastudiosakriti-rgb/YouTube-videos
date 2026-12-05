# RISK_REGISTER: pre-mortem and risks of Handoff 1
id: HT1-RISK · version: 1.1 · date: 2026-12-05 · status: READY

## 1. Pre-mortem: "It is 15 January and the teaser and trailer failed. Why?"
| # | Failure | Fix built into the kit |
|---|---|---|
| P1 | Faces drifted between shots; Draupadī looked like three women | plates attached to every frame; one base portrait, variants "same person as"; QC ID check in every third; retake or splice |
| P2 | Lips and words did not match; Sanskrit mispronounced | STS on the model speech, STT readback of every ON line, lexicon respellings, TTS splice of one word at most |
| P3 | The war looked like a video game | Day-0 C-tests first; real-texture prompt tails; dust, sound and editing carry violence; spare types from the grammar |
| P4 | Vids quota ran out half-way | teaser first (about 480 s); hero takes stop at the first pass; ALT shots only after the main cut; Flow fallback priced |
| P5 | A filter refused key shots (war, Draupadī, divine light) | soften twice, then the written fallback; no tricks; C13/C14 tested on Day-0 |
| P6 | The teaser was boring in the first 5 seconds | dice rattling on black, then from 0:00.5 the slow-motion hand opening and the dice flying at the lens; the first "जितम्" at 0:05.4 and the whole hall at 0:07 (Craft v2) |
| P7 | Viewers did not understand who is who | cuts built on questions, not exposition; names in the description and pinned comment; the lament explains the trailer |
| P8 | Faith audience offended (Draupadī, Kṛṣṇa, Śiva) | CANON_POLICY §4, RED_TEAM pass before every gate and release, no disrobing, no Viśvarūpa, no statues |
| P9 | Music sounded generic or had vocals | instrument palettes per character, "instrumental, no vocals, no lyrics", owner picks by ear, hard stops |
| P10 | The mix buried the words | voice -17, music ducked, two-pass -14 LUFS, STT of the final mix |
| P11 | Cards broke Devanagari (wrong matras) | Chrome typesetting for cards and burned subtitles (libass was found to misplace matras) |
| P12 | Clips came back 720p or with black bars | download the 1080p upscale; full-bleed frames; RES check; take another variant |
| P13 | Downloads got mixed up | rename by the generator's title, `<shot>_t<n>`; picks.csv; never by order |
| P14 | The laptop choked (2 cores) | at most 2 heavy jobs; `--preset veryfast` for drafts; build overnight for finals |
| P15 | Copyright or disclosure strike | Flow Music and ElevenLabs licence log (PRODUCTION_OFFICE), YouTube altered-content label, disclaimer, BORI credit |
| P16 | Owner approvals stalled the line | phone pages per gate with shot ids; DIRECTOR runs end to end after portraits and screenplay are approved (MB2 rule 9) |
| P17 | Agents spent credits or leaked a key | only the DIRECTOR spends in browsers; agents use `el_capped.py` with caps; check_kit secret scan |
| P18 | Cuts inside a scene showed a different room, light or costume | scene master first; frame stacks of up to 14 images; continuity sentence; `seam_check.py` and approved trims (`CINEMA_CRAFT/CONTINUITY_PROTOCOL.md`) |
| P19 | A designed camera move (spiral, rack focus, drift, Dutch angle) could not be made | Day-0 K1-K4 before any spend on those shots; each has a written fallback |
| P20 | A banned word slipped into a prompt ("tripod", "locked off", "blood") and its object appeared | positive "static shot" wording; check_kit scans frame and motion prompts for every spelling |
| P21 | A take's last frame was used to start the next clip and the faces drifted | never: a last frame is only a pose reference for a new frame (join J2); no Extend |
| P22 | A shot was staged in the wrong place for its CE line | location of every line checked against the CE before design (HALL-06 antaḥpura 2.60.7; EXL-13 Hastinapura 1.1.120) |
| P23 | The new joins and speed ramps looked like cheap video effects | five joins only, each short and motivated: flash only into light or a release, whip only inside the war montage, wipes only out of in-camera fills; no dips to black; ramps only on action; the owner sees the draft on a phone page (G1) |

## 2. Risk register
L = likelihood, I = impact (1 low … 3 high). Owner = the agent that watches it.
| ID | Risk | L | I | Early sign | Mitigation | Fallback | Owner |
|---|---|---|---|---|---|---|---|
| R01 | Vids charges failed or refused takes | 2 | 3 | V1 ledger | measure on Day-0; fewer support takes | move support shots to Flow | PRODUCTION_OFFICE |
| R02 | Omni 1.2 in Vids cannot lip-sync Hindi | 2 | 3 | V3 | Flow route for ON shots (priced) | TTS-led OFF lines over reaction shots (line kept, no cut) | DIRECTOR |
| R03 | 12 s ON shot drifts late | 2 | 2 | V2 last third | split HALL-06 into two 8 s clips | trailer already cuts at the dash | ACTION_UNIT |
| R04 | Three named faces in one frame fail | 2 | 2 | V4 | max two named faces per frame | split HALL-04 | LOOK_DESIGN |
| R05 | Combat refused on Vids | 2 | 3 | V5 | SEQ_WAR on Flow | reactions + sound montage | DIRECTOR |
| R06 | Divine light becomes a famous deity picture | 2 | 3 | C13, C14 | "the sky holds only pure light"; static camera on far figures | light + reactions only | RED_TEAM |
| R07 | Draupadī shot drifts into an unsafe costume | 1 | 3 | frame or clip check | one-garment plate attached; RED_TEAM before owner | another take; tighter framing | RED_TEAM |
| R08 | Kṛṣṇa's locked look changes (crown, skin, arms) | 2 | 3 | ID check | locked images attached to every frame | retake; splice | QC_INSPECTOR |
| R09 | Chariot horse count or banner wrong | 3 | 2 | S-checks | chariot plate on every frame; counts in prompts | retake; crop | QC_INSPECTOR |
| R10 | STS changes timing or adds artefacts | 2 | 2 | WORDS / LIPS | isolate first; second STS pass | TTS splice of the affected word | SOUND |
| R11 | Sanskrit mispronounced | 3 | 2 | readback | respellings; CANON_KEEPER listens | re-generate the OFF line; for ON, splice TTS | CANON_KEEPER |
| R12 | Flow Music downloads fail in automation | 3 | 1 | 5 Dec experience | owner downloads the 11 cues once | temp cues from the library are never published | DIRECTOR |
| R13 | Sound effects sound cheap or have voices | 2 | 2 | listening | two takes; reuse the 30 Nov set where it fits | layer two takes | SOUND |
| R14 | Title hits do not line up with the letters | 2 | 1 | HITS check | onsets detected from the SFX | fixed 0.45 s steps | EDITORIAL_POST |
| R15 | ElevenLabs characters run short | 1 | 2 | `el_capped.py quota` | caps per task; 20,000 reserve | owner decides; reset 29 Dec | PRODUCTION_OFFICE |
| R16 | Account warning ("unusual activity") | 1 | 3 | page banner | human pacing; one account at a time | stop that account; move the sequence | DIRECTOR |
| R17 | Disk full on the laptop (C: 91%, D: 82%) | 3 | 2 | free space below 20 GB | takes not chosen move to an archive drive; temp deleted after builds | LIBRARIAN proposes quarantine | LIBRARIAN |
| R18 | Telugu or Tamil dub wrong or unnatural | 2 | 2 | native check | NATIVE_CHECK flag; a native speaker reviews | release Hindi + English first | STORY_DIALOGUE |
| R19 | YouTube limits AI-made content or the label is missed | 1 | 3 | upload screen | altered-content label ON; disclaimer; description | re-upload with label | PRODUCTION_OFFICE |
| R20 | Someone claims the music or a voice | 1 | 2 | claim notice | licence log with dates and plans | replace the cue | PRODUCTION_OFFICE |
| R21 | Viewer backlash on a creative choice (look of Kṛṣṇa, Draupadī glamour) | 2 | 2 | comments | CE references in the pinned comment; respectful tone | answer with sources; adjust Film 1 | DIRECTOR + owner |
| R22 | Story spoilers in cut-downs | 1 | 1 | review | spoiler rule (CANON_POLICY §6) | recut | EDITORIAL_POST |
| R23 | The trailer is too long for some viewers (2:49) | 2 | 1 | retention graph | TR_60 and TR_30 cuts ready on day one | promote the 60 s | EDITORIAL_POST |
| R24 | Repository is public with older personal names and voice ids in history | 3 | 2 | already true | new files are clean (check_kit); owner makes the repo private | history rewrite only with the owner's permission | owner |
| R25 | The arrow-cam (WAR-14), the join-out fills or the native 9:16 twins do not come out on Omni 1.2 | 2 | 2 | Day-0 K5-K10 | test before any spend on those shots | WAR-14: the draw flashes straight into the title or the volley; fills: a plain cut; twins: reels crop the 16:9 takes | DIRECTOR |
| R26 | Our own AI music sounds like someone else's track | 1 | 2 | the owner's ear; a claim notice | prompts name instruments, tempo and mood only, never an artist, a title or another creator's track; the reference reels' music is never used | regenerate the cue | SOUND |
