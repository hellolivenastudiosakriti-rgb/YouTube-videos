# BRAIN · LESSONS
id: HT1-BRAIN-LESSONS · version: 2.2 · date: 2026-12-07 · status: READY

One line per lesson: what went wrong → the rule. Any agent proposes; the DIRECTOR appends.

## From the failure catalogue (MB2 §8)
| Id | Lesson |
|---|---|
| F01 | "then" in a picture prompt makes two moments → one picture, one moment |
| F02 | missing light or weather drifts between shots → state both in every frame; restate place, people and light in every shot of a scene |
| F03 | "no X" brings X; a named unwanted object appears → positive wording; never name what you do not want |
| F04 | busy plate backgrounds leak into video → character plates on a plain background |
| F05 | chariots, bows, thrones and banners drift (six horses, wrong canopy) → a locked object plate attached to every frame that shows it |
| F06 | a back view plus "turns" invents a face → show a profile and say which way he turns |
| F07 | a push-in on a tiny far figure became a deity picture → static shot |
| F08 | a plain black sky grows stars → "the dark sky stays plain" |
| F09 | battle or fire words in a calm place turn it into a battlefield → keep them out |
| F10 | motion: time the beats; the action ends inside the line; strong visible actions; one move that agrees with the end picture; never "tripod" or "locked-off"; write counts; key shots 6-8 s; inspect the last third |
| F11 | a clip made from the last frame of another drifts more each time → never |
| F12 | harmless prompts get refused (a child, a dark ocean) → soften twice, then change the shot |
| F13 | the model drops, repeats or swaps words and mispronounces Sanskrit → 8-15 words per 8-15 s; STT readback; trim, TTS splice or retake; echo → isolate first |
| F14 | native audio is unreliable → ambience only for what is seen; no stray bells |
| F15 | edit: shot = voice + 0.35-0.5 s; slow at most 1.15× plain, 2× with frame blending; never freeze |
| F16 | operations: map downloads by the generator's title; log every spend; a missing file is usually a blocked download; read the account and balance on the page before submitting |

## Added by the Brain (5 Dec)
| Id | Lesson |
|---|---|
| B01 | libass misplaces Devanagari matras → cards and subtitles typeset by headless Chrome |
| B02 | `background-clip:text` on a parent paints hidden letters → the gold gradient sits on each akshara |
| B03 | a take shorter than its row breaks the cut → 0.3 s handles inside every raw clip; short takes are flagged, never frozen |
| B04 | "cinematic" tells the model nothing → name size, angle, lens, one move and the light source |
| B05 | too many push-ins made the cut monotonous → mix static, lateral, crane, arc; push-ins kept for the turns of the story |
| B06 | a line was staged in the wrong room → check the CE location of every line before designing its shot |
| B07 | the same code meant three things (C1 = Day-0 test, canon conflict, chain) → one code family per thing (J for joins) |
| B08 | modern light words (neon, fluorescent, flash) pull modern looks → the period versions in `lighting_library.csv` |
| B09 | a word search for a move matched "archer" as "arc" → edit the camera sentence as a whole, never by keyword |
| B10 | a test build left files in `tools\` → builds go to `media\builds\` only |
| B11 | loudnorm read -14.0 but the R128 meter read -13.2 on a 6 s cut → build_edit trims the gain to the R128 meter (the one QC and platforms use) |
| B12 | the kit assumed 10,000 Flow credits a month; the plan gives 1,000 per AI Pro account → read the plan's terms before any capacity sum, and tag the figure [V plan terms] or [E] |
| B13 | Voice Design answers without a cost, and the account counter lags → read the counter a few minutes after the run and log the difference as that call's cost |
| B14 | a library voice's name changed ("Gentle" became "Soothing") → find voices by their current account name and need exactly one match before any spend |
| B15 | the owner picked a v3 take with direction tags, but el_capped sent every line on multilingual_v2 → a LOCKED voice names its model in `settings`, and production uses the audition's model and text (el_capped 1.2) |
| B16 | the locked old voice ran 5.6 s where the words/pace estimate gave 3.8 s → time a cut from a measured take before its slots are final; stt checks every take against its slot (el_capped 1.3) |
| B17 | the pick rule failed the ✦ mark that Google puts on every image from our accounts, so no take could pass → try every new rule on a real take from the platform before it ships |
| B18 | the kings' crowd prompt named turbans and jewels but no garment, and two rounds came out in Mughal court coats → a prompt for people names every garment; whatever it leaves out, the model fills with its most common picture |
| B19 | Sahadeva's sheet put his mole on the other cheek in two rounds; "left" can mean the viewer's left or his own → a one-sided mark follows the LOCKED portrait ("exactly as in the attached portrait, never mirrored"), never a side word |
| B20 | a take made with attached images can carry a second ✦ copied from them, next to Google's own → check all four corners (check 1); a prompt the Brain writes for attached images ends with "Do not copy the small star mark from the corner of any attached image" |
| B21 | one eye close-up waited on a scene master that needed three more unlocked rows (Sañjaya's full-length and sheet, the lamp) → a close-up that needs only a face and a light can be made alone; check the chain behind a master before a cut depends on it |
| B22 | the laptop's ffmpeg 9.0.2 no longer has `-filter_complex_script`, so the animatic stopped → a tool probes the CLI option it needs and keeps a fallback (build_edit 1.4: `-/filter_complex`, then the old option, then inline) |
| B23 | twins in one frame came out alike: the prompt named only one twin's hair, and one twin had twice the reference images → name each look-alike's hair, beard and clothes, and give each the same number of references |
| B24 | the hall prompts said kings sat on "tiers", and in one frame the elders sat on the stairs → name the seat itself (a lion-throne, a golden seat, "never on steps"), give each important person a fixed place, and attach the frame the owner liked as that shot's anchor |
| B25 | Arjuna's chariot changed between scenes 21 and 27-28, because its plate was looser than the frames → when the owner likes an object in a frame, keep that frame and make the object's plate from it; every later frame attaches that plate |
| B26 | a portrait template asked for a sharp "beard" even for a clean-shaven man → a word in a template can add what the look forbids; check each fixed sentence against the look (no beard words for clean-shaven men and women) |
| B27 | a shot made alone at dusk (WAR-14) became the "previous frame" anchor of a midday shot → a frame made alone in its own light never anchors another shot |
| B28 | the first grand place template asked for carved, gilded surfaces everywhere, which would gild a snowy mountain or a lake → a style sentence is checked against every kind of thing it reaches; landscapes get their own wording (`nature`) |
| B29 | the ep08 cut ghosted characters with cross-dissolves between different takes, and let a push-in carry the subject out of frame → no dissolve between takes of the same people; the last frame of every move is checked like a still |
| B30 | a CE verse read from memory (6.47.1) put a krauñca on the wrong side → every cite in a doc is read again in the e-text before it is written down |
| B31 | the owner rejected Arjuna twice: a strong, grim warrior read as "some army's commander" → a hero's face is written from the CE's own praise (beauty, radiance, calm eyes) and a mood line, never from strength words alone |
| B32 | STT heard लोगों in every L09 take while the line says लोकों → STT's word confidence (logprob) shows which take it doubts; respell the word in the lexicon, and the owner's ear decides |
| B33 | Eleven Music did not land plan sections on their times (no drop where the plan put it) → music is cut to the picture from takes (drop, swell peak, hard stop), checked on an envelope; the plan only shapes the takes |
| B34 | an SFX take of "five hits" was one hit with a ringing tail, and the title letters followed its echoes → build multi-hit sounds from one clean hit; a hit is a sharp rise in level, not a loud moment (build_edit 1.5 onsets) |
| B35 | ffmpeg 6.1 ended amix at once when its first input was trimmed and delayed, so every ambience bed was lost and no error showed → a silent anchor is the first mix input; a test build checks each bus's length, not only the final loudness |
| B36 | one Drive upload holds about 7.5 MB, and the pack zip was 7.9 MB → plan big deliveries in parts below that size, or another channel the owner picks |
| B37 | Eleven Music sang a romanized word as nonsense (STT: मा अवारदर) and the Devanagari word clearly (महाभारत) → sung words in their own script; check every sung take with STT, letter by letter (`stt --stt-grain character`) |
| B38 | the best drawn-out take was 1.6 s too long for its slot → shorten held notes by splicing inside the held vowels with short crossfades rather than time-stretching, which speeds up the vibrato |
| B39 | asked for five hits in a four-hit sound, the hit detector took a ripple in the tail as the fifth → tell it how many hits each sound has (TITLE_N, build_edit 1.6) |
| B40 | the temp take of an ON line could not be made fiercer in the locked voice's model → a local v3 cast row (names only) and tts_v3 direction tags for the temp take; the LOCKED voice and its final STS stay as they are |
| B41 | two new cut-downs were refused by build_edit's fixed list of edits, and a title sound that starts late would have put the letters off its hits → add a new edit to `EDITS`; the letters follow the title sound's own start (1.7) |
| B42 | an insert whose action comes late in its clip (the yank at 3 s) shows only the run-up at the default in-point 0.3 s → give such a shot its in-point in `picks.csv` |
| B43 | the Brain picked the cry by loudness and pitch, and the owner heard a whisper → measure breathiness (CPPS) and pitch range too, against [whispers] and [shouting] anchors in the same voice; a "piercing cry to someone far away" tag gave a steady thin call; "furious, desperate scream" and "yelling with furious rage" gave force; STT sound events tag no crying or shouting |
| B44 | the Brain read "I want it like that" about the owner's ep08 as a new visual bar and offered to change a canon rule → a reference the owner shows is only a reference; the lock stays what the owner locked, unless the owner says to change it |
| B45 | Kṛṣṇa's candidates included Bhīṣma's locked voice → check voices.csv before offering a voice for another character |
- **B80 (8 Dec):** before giving a costume order for a shot, check the shot's moment in shots.csv (what has been lost by then). "Grand always" never overrides a CE loss already shown.
- **B82 (8 Dec):** the laptop marked frames FRAME OK one at a time, and the owner found eight continuity errors in one look at the storyboard. Judge a frame only beside its master and neighbours, against a written story state (who is present, who sits where, what has been lost), and never by the maker.
- **B85 (9 Dec):** the laptop edited generated files by hand (grades, the teaser edit plan, sounds) and added shots straight into shots.csv; the next make_kit run would have wiped them, and check_kit failed on the copied columns. List such files in `_gen/frozen.txt` at once, port new shots into `_gen` with their own design, and give the laptop the rule: change `_gen`, or say which generated file it changed in its report.
- **B86 (9 Dec):** an outside review (the Gemini Bible) caught what the makers missed: the same frame used twice reads as a duplicate, the blue Kṛṣṇa breaks realism, a day-to-violet jump. Look at a cut once as a stranger would, at full speed, before calling it done. And when the owner tests a prompt style and likes the result, adopt its useful part at once.
