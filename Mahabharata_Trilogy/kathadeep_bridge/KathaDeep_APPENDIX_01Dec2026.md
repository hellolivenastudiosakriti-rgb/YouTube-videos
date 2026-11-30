# कथा दीप: APPENDIX (मूल files जस की तस, निजी चीज़ें हटाकर)
पुरानी बातें नए नियमों से टकराएँ तो MASTER सही है। पूरी file एक साथ मत पढ़ो; ज़रूरत का हिस्सा खोजो।

## सूची
- CLAUDE.md
- WORKFLOW_KathaDeep.md
- KATHADEEP_COMPLETE_WORKFLOW_22Nov2026.md
- Tools\PROMPT_RULES.md
- EP07\captain_notes\30Nov_NOTES.md
- EP07\MOVIE_PLAN.md
- EP07\FRAMES_LOOP.md
- EP07\movie\VOICES_MUSIC.md
- Tools\voice_cast.json
- Tools\voice_search.py
- Tools\voice_audition.py
- Tools\voice_lock.py
- Tools\voice_apply.py
- Tools\transcribe_note_eleven.py
- Tools\fr.ps1
- Tools\front_window.ps1
- Tools\take_download.py
- Tools\gens_lib.py
- Tools\make_chunks.py
- Tools\7_tighten_audio.py
- EP07\vids_raw\cut_vids.py
- EP07\vids_raw\qa_sheet.py
- EP07\vids_raw\check_dlg.py
- EP07\vids_raw\voice_fix_30Nov.py
- EP07\movie\make_sfx.py
- EP07\movie\make_off_voices.py
- EP07\movie\build_sample_A4_v2.py
- EP07\movie\build_movie_pack.py
- EP07\prompts\make_fix_prompts.py
- EP07\prompts\make_fix_video_prompts.py
- EP07\movie\MOVIE_SCREENPLAY.md


---
## FILE: CLAUDE.md
~~~~
# Katha Deep (कथा दीप): short brain for Claude Code
Slimmed 19 Nov 2026 to save tokens. Full text of the old file: `CLAUDE_full_backup_19Nov.md`. The manual: `WORKFLOW_KathaDeep.md` (read only the section you need).
**Every chat: read `NOW.md` first (the task queue). Do not read STATE_KathaDeep.md or Tools\PROMPT_RULES.md whole; grep them.**

## 1. Who and what
- Dr. Avinash Kumar ("Captain") runs production from his phone; channel is his wife Akriti's. Faceless AI Hindi Puranic/Itihasa katha, @kathadeep.official (YouTube + Instagram).
- He wants rigorous, skeptical, data-grounded work, verified vs estimate kept separate, and Claude owning QA end to end. He reviews per adhyay / final build.
- Work style: batched browser actions, screenshots at 0.4-0.5, short reports, one chat per block of work, background jobs for long tasks.

## 2. Hard rules (his words; never break; numbers kept as he uses them)
1. ElevenLabs key only in `Tools\elevenlabs_key.txt`; never zip it, voice_id files or __pycache__.
2. No free/fake accounts. No money into the project until YouTube pays. Never buy Flow credits.
3. Check every scripture fact against its source (chapter.verse). Folk belief = **मान्यता**, in narration and description.
4. He signs in himself. Never enter passwords, codes or CAPTCHAs.
5. In `C:\Users\Lenovo\Downloads` touch only our new Flow/Vids/ElevenLabs files.
6. Every kept clip 1080p. Uploads in original quality.
7. Never run JavaScript on the Flow page; never touch Flow while a video generates.
8. Splice strong parts of rejected takes before paying for a redo.
9. Bat files: ASCII with CRLF.
10. Narration always above the clip's own sound.
11/23. Gods look divine but are real actors in real costume (Ramanand Sagar, photoreal); no glowing CGI statues; creatures look like real animals; many arms only where the moment needs them.
12. Flow automation allowed: Claude makes pictures and clips; he reviews each adhyay.
13. One adhyay = one platform + one account. Never mix inside an adhyay.
14. Flow and Vids are equal. Vids: Omni. Flow: default model. Same frames, prompt grammar, timing on both.
15. Four work accounts: Avinash (Chrome Profile 5), Divya (Default), Avi, Manoj (ACCOUNTS_LEDGER.md). Never AKRITI or [account] for Flow/Vids. Zero credit waste: soonest reset first. Read the account email on the page before every submit; log every spend in the ledger.
16. Realism first; no photos, still pictures, framed images or picture-in-picture in the story.
17. Series mindset: every cut and move follows the spoken line.
19. Character consistency is the highest priority: locked files in `characters\LOCKED\` attached for every frame; check face, skin, costume, arm count, hand objects, hoods; drift = retake or splice.
20. All 4 accounts serve Flow and Vids; episodes may run in parallel on different accounts; one episode stays on one account per adhyay; next episode's characters are approved while the current one is made.
21. A character's platform never changes (EP05 all-Vids is his explicit exception). Write each adhyay's account/platform in the plan before making anything.
22. Order: screenplay -> his OK -> frames -> his OK -> clips -> build.
24. Locked faces are locked forever; Vishnu's face is also Rama/Krishna etc. Always attach the locked portraits.
25. After he approves portraits + screenplay, run frames and clips end to end without asking again; show him the finished adhyay.
26. Keep this file current: new standing instruction = one line here (+ detail in WORKFLOW). Episode notes go to STATE/NOW.
27. Shots blend, never stop abruptly: look.txt `smooth dissolve`, 0.6 s tails, slow clips instead of freezing; no black blinks (blackdetect every build).
28. Super-budget cinematic katha ("Avatar-level") but informative, moral, correct facts; big visuals only from the text's own images. From EP05: no stars/galaxies before creation in the story.
29. Google Vids: 500 s per account per month (his figure), resets on the 1st. EP05 fully on Vids, start pictures from Flow's free image model.
30. Token economy (19 Nov): spend the fewest tokens that still get the work done. Follow WORKFLOW section 0 and 13 (which model when).
31. (28 Nov) No empty day: at least one upload every day on YouTube AND on Instagram (up to 3 a day is fine, Shorts/reels fill the gaps). Claude decides what and when. New episode material is shown to him before scheduling. EP02 hook Shorts are not repeated on Instagram (covered by its parts).
32. (29 Nov) YouTube gets full episodes, hook Shorts and specials only; part videos (भाग) are Instagram reels only, never on YouTube.
33. (29 Nov) From EP07 onward episodes are made as short MOVIES: characters speak in their own consistent voices, not narration only (test first; plan `EP07\MOVIE_PLAN.md`). Mahabharata will use the same workflow.
34. (29 Nov, revised 29 Nov night: "adjust it yourself") On resume, work on Avi and Avinash in parallel (one adhyay stays on one account) at a slow human pace. On a Flow "unusual activity" warning: stop submitting on that account, no retry, no workaround, do not move that batch to another account to get round it; continue non-Flow work, tell him in the report; next day try one submit, if it warns again stop and wait for him.
35. (29 Nov) Every long episode stays above 8 minutes (mid-roll ads) and the full approved script is made: never cut it to save time or credits.
36. (29 Nov) Use the daily Flow credits (~50) on all 4 work accounts, every working day; read the balance on the page first.
37. (29 Nov) Movie quality: fix even small errors; make extra frames where a scene needs them. Show action as the text tells it, like a film (bow: lifted, lower end set on the ground, string tied there, upper end bent to take the string, NO arrow, breaks in the middle and STAYS in two pieces). EP07 bow = his pick BOW3_1 (`EP07\portraits_pending\BOW_pick.png`).

38. (30 Nov) Character voices come from ElevenLabs (his Creator plan) and are locked per character for all episodes: Tools\voice_cast.json (apply with Tools\voice_apply.py: sts for on-screen lines made in Vids/Flow, tts for off-screen). Read every dialogue take back with speech-to-text (EP07\vids_raw\check_dlg.py). Refused video prompts may be reworded freely.
39. (30 Nov) Sound like a 1000-crore film: Google Flow Music for the score (and wherever else it fits), layered studio-grade SFX and ambience on every scene, music ducked under voice (rule 10). Cue list: `EP07\movie\VOICES_MUSIC.md`.
40. (30 Nov, supersedes the constant score in 39) Music only at moments that need it, never wall to wall; every sound must match what is seen and told at that instant (water only at water, a bell only when rung). Pictures must show the narrated action exactly, with continuity of place and objects; royal halls crowded and grand, period dress. Claude directs like a film director. Details: `EP07\captain_notes\30Nov_NOTES.md`.

## 3. Locked characters (`characters\LOCKED\`)
VISHNU (face, four arms, on Shesha) · RAMA (Vishnu's face) · BRAHMA four faces · BRAHMA one face (locked 19 Nov; before the four faces, BhP 3.8.16) · NARADA · BHUMI (white cow) · SHESHA white, 7 hoods, ruby ornaments (BhP 3.8.23-30) · INDRA I6 · LAKSHMI L0 (= Sita, Rukmini face) · RUKMINI · SHIVA (locked 21 Nov: Kailash tapasya, bearded, blue throat, crescent+Ganga, cobra, trident+damaru, kamandalu; files SHIVA_face_eyes_open.png + SHIVA_tapasya_eyes_closed.png). EP07 (locked 29 Nov, `*_portrait.png`): RAMA_prince · LAKSHMANA_prince · SITA_princess · SITA_bride · VISHVAMITRA · JANAKA · DASHARATHA · VASISHTHA · AHALYA.

## 4. Where things are
FULL MANUAL incl. accounts, devices, credits, ElevenLabs, Flow Music, folders, Chrome quirks (22 Nov): `KATHADEEP_COMPLETE_WORKFLOW_22Nov2026.md`.
NOW.md (queue) · WORKFLOW_KathaDeep.md (manual: pipeline, tools, browser tricks, prompt grammar, model guide) · STATE_KathaDeep.md (log) · ACCOUNTS_LEDGER.md (credits, device IDs) · KathaDeep_Episode_Slate_EP001-EP100.csv · KathaDeep_Handoff_18Oct\roadmap (K001-K365; K366-K377 not yet in klist.py).

Thumbnails (25 Nov, his goal: maximum clicks): one big face, one short hook (question / number / shock, 2-4 words), nothing in the bottom-right; built with `THUMBNAILS_25Nov\make_thumbs.py` (Hindi via headless Chrome); test a live video's new thumbnail with Studio Test & compare before replacing. Instagram covers: `brand\ig_cover.py` (title and face inside the 3:4 grid crop); plan `brand\IG_STRATEGY_26Nov.md`. Episode packs EP06-EP10 in `EPxx\` (made with `Tools\gens_lib.py`, `Tools\make_chunks.py`).
~~~~


---
## FILE: WORKFLOW_KathaDeep.md
~~~~
# Katha Deep: complete workflow (the manual)
Written 19 Nov 2026 by Claude. **Read only the section you need** (it is long on purpose; CLAUDE.md is the short version).
Verified facts are marked (verified); planning numbers are (estimate).

---
## 0. How a chat should run (token discipline)
1. Start: read `CLAUDE.md` (auto-loaded) + `NOW.md` (the task queue). Do NOT read `STATE_KathaDeep.md` or `Tools\PROMPT_RULES.md` whole; grep them for what you need.
2. One chat = one block of work, named like `KathaDeep EP05 frames G01-G24`. When the block is done: update `NOW.md` (3-10 lines), append 3-6 lines to `STATE_KathaDeep.md`, end the chat. A new chat is cheaper than a long one.
3. Browser: always `browser_batch` (click + type + wait + screenshot in one call). Screenshots at scale 0.4-0.5; zoom only the region you must check. Prefer `find`/`read_page` text over screenshots.
4. Long jobs (builds, ffmpeg checks, tighten) run in the background; do not poll, wait for the notification.
5. Do the work, report in a few lines. No long narration, no restating plans.
6. Model choice: see section 13.

---
## 1. People, channel, goals
- **Dr. Avinash Kumar** ("Captain" calls Claude Captain too): runs production from his Samsung S25 via Remote Control. Govt Medical Officer, so the channel is his wife **Akriti's** (her PAN, bank, income).
- Channel **कथा दीप - Katha Deep**, ID `UCqx55mzCUaahqB78tll3KHQ`, @kathadeep.official (YouTube + Instagram via Meta Business Suite).
- Faceless AI-made Hindi Puranic/Itihasa katha. Photoreal from EP02, dramatic narration from EP03. 8-13 min episodes + Shorts + reels.
- Goal: every Puranic and Itihasa story, chronological, multi-year (377 stories K001-K377; slate EP01-EP100 PROPOSED, one a week to Oct 2028; full roadmap about Sep 2033 at 1/week, estimate).
- He wants: rigorous, skeptical, data-grounded, no hype; verified vs estimate always separate; Claude owns QA end to end (every word, pronunciation, sync, frame, scripture claim).
- He reviews per adhyay on the phone (or the final build on the laptop) and says OK or sends fixes. Rule 25: once screenplay + portraits are approved, run frames and clips end to end without asking again.

## 2. Hard rules (summary; full wording in CLAUDE.md section 2)
Secrets/money: ElevenLabs key only in `Tools\elevenlabs_key.txt`, never zipped (nor voice_id files, __pycache__). No free/fake accounts, no money in, never buy credits. He signs in himself: never passwords, codes, CAPTCHAs.
Files: in Downloads touch only our new Flow/Vids/ElevenLabs files. Bat files ASCII + CRLF.
Flow: never run JavaScript on the Flow page; never touch the page while a VIDEO generates. Splice good parts of rejected takes before paying for a redo.
Quality: 1080p always; narration above clip sound; gods divine but real actors (Ramanand Sagar, but photoreal); realism first, no photos/frames/picture-in-picture in the story; every cut follows the spoken line; shots dissolve (look.txt `smooth dissolve`), never freeze or blink black; character consistency is the top priority (locked files, same face for avatars); no stars/galaxies before creation (from EP05).
Scripture: every fact cited (chapter.verse); folk belief labelled **मान्यता** in narration and description.
Accounts: one adhyay = one account + one platform; a character's platform never changes (exception: EP05 Vids by his order, start pictures from Flow); zero credit waste, soonest reset first; read the account email on the page before every submit; log every spend in `ACCOUNTS_LEDGER.md`.
Order: screenplay -> his OK -> frames -> his OK -> clips -> build -> his review.

## 3. Folder map (laptop, D:)
```
D:\KathaDeep\
  CLAUDE.md            short brain (auto-loaded)      NOW.md      task queue (read every chat)
  WORKFLOW_KathaDeep.md this manual                   STATE_KathaDeep.md  running log (grep, don't read whole)
  ACCOUNTS_LEDGER.md   accounts, credits, resets, Chrome device IDs
  characters\LOCKED\   locked character files (the memory of faces)
  EPxx\  audio_raw\ audio\ clips\ clips\_alt\ frames\ cards\ brand\ thumbnail\ look.txt
         EPxx_script_vN.md  EPxx_PLAN.md  EPxx_*_Screenplay.md  EPxx_shots_FINAL.csv / EPxx_gens.csv
         EPxx_final.mp4  EPxx_chapters.txt  EPxx_UPLOAD_FINAL.txt
  Tools\ 1_narrate 3_build_episode 5_make_reel 6_check_audio 7_tighten_audio 8_review_pack 10_make_thumbnail
         katha_common.py  PROMPT_RULES.md (136+ prompt rules; grep)  fonts\
  KathaDeep_Handoff_18Oct\  roadmap (klist.py, schedule.py), generators (cast, shots, build_prompts)
  CHHATH\  festival Shorts
```
Scratch: `%TEMP%\claude_prev\` (split.py, split_new.py, prev.py).

## 4. Episode pipeline, step by step
### 4.1 Script (Opus)
- Short dramatic lines, numbered `001 ...`, sections `— प्रस्तावना —`, `— अध्याय N · name —`, `— समापन —`.
- Prastavana recap of last episode (series hook) -> line 008 `आप देख रहे हैं, कथा दीप...` (intro) -> adhyays with a question/cliffhanger at each end -> samapan: moral, मान्यता, teaser of next story, last 2 lines = like/subscribe (end screen).
- Each fact cites its verse; a "set pieces" table lists big visuals taken from the text's own images (rule 28).
- Length target: 8-12 min. Hindi narration runs about 4.3 s per line (verified EP05: 111 lines = 474.8 s).
### 4.2 Narration (ElevenLabs website, Chrome Avinash profile; he is signed in to the paid account)
- Voice "Aakash Aryan - Calm and Professional", Eleven Multilingual v2, speed 0.90, stability 35, similarity 80, style 35, speaker boost on (check sliders: role=slider aria-valuenow).
- Do chunks of about 10-12 lines joined with `<break time="3s" />` (1.5 s breaks get confused with dramatic pauses).
- Set the text: focus the textarea, select all, `document.execCommand('insertText', false, text)` (ElevenLabs page only, never on Flow). Generate with the "Generate speech" button; download icon; file lands in Downloads as `ElevenLabs_<time>_..._m2.mp3`.
- Before splitting, `cmp -s` the new file against the previous chunk (avoid splitting an old file).
- Split: `split.py` (silencedetect d=0.35; dynamic-programming match of silences to text lengths; gap 2.6 s for 3 s breaks) -> `EPxx\audio_raw\EPxx_Sxxx.mp3`.
- Tighten: `python Tools\7_tighten_audio.py "D:\KathaDeep\EPxx" --from-raw` (about 5 min; run in background) -> `EPxx\audio\`. Then total the lengths with ffprobe.
- Credits: about 14,700 left on 19 Nov (verified on page).
### 4.3 Screenplay (Opus)
- One "generation" = one clip from one start picture, covering 1-3 consecutive lines of the same place, about 4-10 s (Vids seconds = narration + 0.6 s tail, rounded up, min 4).
- Data lives in a small python file (`EP05\ep05_gens.py`) -> `EPxx_gens.csv` + `EPxx_Vids_Screenplay.md`. Each row: gen id, lines, account, characters, start-picture prompt, motion prompt with timed beats `[00:00-00:04] ...`.
- Character blocks are fixed text (B1 Brahma one face, B4 Brahma four faces, V Narayana, S Shesha) pasted into every prompt.
- Accounts are assigned per adhyay group so each account stays under its budget.
### 4.4 Start pictures (Flow, image mode Nano Banana 2.1 = free; x4 per prompt)
- Project per episode on the account of that adhyay (EP05 frames project, Avinash: `https://flow.google.com/project/[id]`).
- References: the new project has no file input; upload by clipboard paste: PowerShell `AppActivate(<chrome pid>)` + `Clipboard::SetImage(file)`, then click the prompt box and ctrl+v (window must be active). Or pick from another project in the asset picker (+ button -> Select project -> search).
- After a paste, re-`find` the prompt textbox and click it before typing (else keys open gallery tiles).
- Submit: click the arrow; wait about 35-45 s; screenshot 0.5-0.8; zoom the best tile.
- Download: right-click tile -> Download -> **2K Upscaled** (pictures) -> file in Downloads named after the picture title `*_2K.jpg` (arrives in 10-40 s) -> move to `EPxx\frames\Gxx_start.jpg` (use `Tools\take_download.py`).
- Check every picture against the locked files: face, skin, crown, arm count, what each hand holds, hoods; no stars before creation.
### 4.5 Clips
**Vids (Omni; EP05 is all Vids)** (verified 17 Nov):
- Vids AI video clip panel: Create / Edit / Animate (start picture) / Extend; only model Omni; 720p or native 1080p; duration slider. Use Animate + 1080p + the gen's seconds.
- Upload the start picture with `file_upload` on the hidden file-input ref.
- Budget: 500 s per account per month (his figure; Vids shows no counter), resets on the 1st. Log seconds per account in the ledger.
- Clips download only as the whole Vids video: insert clips into scenes -> File > Download > MP4, then cut per generation with ffmpeg.
- Divya's Chrome has an extension that blocks Claude in Chrome: pause it first, or do not use Divya for Vids.
**Flow video** (when used): Veo 3.1 Lite 10 cr / 8 s (wides, crowds); Omni 1.1 Flash 12 cr / 8 s (faces). Set x1, read the credit line, start frame only. Download -> 1080p Upscaled, one at a time (about 80 s each), max about 5-10 per tab then a new tab. Omni 1.1 Flash, Veo Fast/Quality retire 5 Dec. Avoid Omni 1.2 (24 cr).
**Cutting a generation into line clips:** cut at the narration boundaries -> `EPxx\clips\EPxx_Sxxx.mp4` (one per line; builder works per line). Keep rejected versions in `clips\_alt\`.
### 4.6 Build
- `EPxx\look.txt` = `smooth dissolve`. `brand\` copied from EP03.
- Run (background): `cd Tools && KATHA_TMP="C:\Users\Lenovo\AppData\Local\Temp" PYTHONIOENCODING=utf-8 python 3_build_episode.py "D:\KathaDeep\EPxx"` (D: has only about 1.5 GB free; temp files go to C:). Takes about 50-70 min for 9 min of video.
- Builder: -14 LUFS, chapters, ad breaks, 0.6 s dissolve tails (TAIL), slows clips (up to 1.3x, never freezes), card/intro dissolve from a held last frame, no dips to black. Backup of the old builder: `3_build_episode_backup_17Nov.py`.
- QA after every build: `ffmpeg -i EPxx_final.mp4 -vf "scale=320:-2,blackdetect=d=0.02:pix_th=0.06:pic_th=0.95" -an -f null -` must print nothing; check duration, 1920x1080, chapters file.
### 4.7 Thumbnail
- `Tools\10_make_thumbnail.py`; one gold Eczar design for all episodes; key art made for the thumbnail. ffmpeg drawtext with TTF fonts (woff converted via fontTools) and `FONTCONFIG_FILE=thumbnail\fonts.conf`. Mukta lacks "·" and ","; Eczar lacks "?" (use eczar-latin-800). Output 3840x2160 + 1280x720 `_yt.jpg`.
### 4.8 Upload (Studio, built-in or Chrome; channel AKRITI GUPTA via AccountChooser if "no permission")
- **He attaches the video and thumbnail** (browser cannot attach files over about 10 MB).
- Claude fills from `EPxx_UPLOAD_FINAL.txt`: title, description with chapters, tags, Hindi, altered content YES, not for kids, playlists, end screen (previous episode + Subscribe), SRT, schedule; pinned comment after it goes live.
### 4.9 Shorts and reels
- 2-4 hook Shorts per episode + Instagram parts (`5_make_reel.py`); best performer so far: EP02 Pushpak Viman clip (10k views on Instagram). Set each Short's Related video to the episode once it is live.

## 5. Browser know-how (Claude in Chrome)
- Device IDs: Avinash `[id]`, Divya `[id]` (blocked by an extension), Avi `[id]`, Manoj `[id]`. `select_browser` then `tabs_context_mcp`.
- Chrome only renders the front tab of an uncovered window; screenshots time out for background tabs. Keep one tab per window; front it with PowerShell `[Microsoft.VisualBasic.Interaction]::AppActivate(<chrome pid>)`.
- The laptop must stay awake (a background keep-awake loop with SetThreadExecutionState runs during long sessions).
- Flow right-click menus can open the wrong item: zoom before clicking a download size.
- "Unusual activity" on Flow: use the tile's Retry; frozen page: open the URL again, wait 20 s.

## 6. Prompt grammar (short; grep Tools\PROMPT_RULES.md for more)
- Picture: subject + place + light + "one single continuous shot showing one moment; photorealistic cinematic film still from a big-budget live-action Indian mythological epic: real skin..., subtle film grain, 16:9, no text".
- Motion: "Animate this exact picture. One continuous shot, no cuts." + timed beats + "Only the figures already in the picture appear" + "Sound: only natural ambient sound...; no voices, no speech, no music".
- Never "tripod"/"locked-off" in Omni (it draws a camera). Spell out arm counts. Shiva pale ash-white, only throat blue, one trident. Halo upright behind the head. Start frame only (end frames force repeats). Never chain from a last frame. Omni refuses babies: use Veo + "white bundle".
- Watermarks: Veo bottom-right -> top-crop scale 1.1; Omni sparkle -> delogo x=855,y=1695,w=95,h=95 (vertical).

## 7. Locked characters (`characters\LOCKED\`)
VISHNU (face, four arms, on Shesha), RAMA (Vishnu's face; vanvas, king), BRAHMA four faces (BRAHMA_four_faces_lotus.jpg), **BRAHMA one face** (BRAHMA_one_face_lotus.jpg, locked 19 Nov for the time before the four faces, BhP 3.8.16), NARADA, BHUMI (white cow), SHESHA white (BhP 3.8.23-30: SHESHA_WHITE_W4, VISHNU_on_SHESHA_WHITE_W2), INDRA (I6), LAKSHMI L0 (Sita and Rukmini share the face), RUKMINI.

## 8. Accounts (details and balances: ACCOUNTS_LEDGER.md)
Avinash (Chrome Profile 5, Flow resets 23 Nov 22:53), Divya (Default, resets 30 Nov 20:50), Avi (resets 17th 17:09), Manoj (resets 30 Nov 20:08). Vids 500 s each, resets on the 1st. Never AKRITI or [account] for Flow/Vids.

## 9. Speed and strategy (what has worked)
- Free things first (Flow pictures, scripts), paid seconds last and only after his OK.
- Merge same-place lines into one generation (fewer pictures, same seconds).
- Reuse: EP04 lines/clips reused in EP05 (S008 intro line, end lines). Splice good parts of bad takes.
- Parallel: episodes may run in parallel on different accounts; next episode's characters are approved while the current one is in production.
- Every episode connects to the last (prastavana recap) and teases the next (samapan cliffhanger). Festival tie-ins from `roadmap\schedule.py`.
- Back up before patching tools; test a fix on one shot before a full build.

## 10. Known pitfalls
- D: low on space: builds use KATHA_TMP on C:. Delete failed `_katha_temp_*` folders.
- PIL has no raqm (no Devanagari shaping): use ffmpeg drawtext with TTF.
- `python -I` ignores PYTHONIOENCODING: add `sys.stdout.reconfigure(encoding='utf-8')` when printing Hindi.
- Builds die if the session ends: always run them as background tasks and check the log.

## 11. Episode status (19 Nov)
EP01-EP03 live. EP04 rebuilt clean (`EP04_final.mp4`), scheduled for 19 Nov 7 PM once he attaches files. EP05: script v3, narration done (474.8 s), screenplay 80 gens done, Brahma one-face locked; next: start pictures, then his OK, then Vids clips. Detailed queue: NOW.md.

## 12. End of every chat
1. `NOW.md`: rewrite the queue (done items removed, next 3-5 steps with exact files/IDs).
2. `STATE_KathaDeep.md`: append 3-6 dated lines.
3. New standing rule from him -> CLAUDE.md section 2 (one line) + here.

## 13. Which model and effort for which work (to spend the least)
| Work | Model | Effort |
|---|---|---|
| Script writing, scripture checks, screenplay, fixing a broken tool, planning | Opus | medium |
| Frames and clips in Flow/Vids (repetitive clicking from the CSV), downloads, renaming | Sonnet | low |
| Builds, ffmpeg QA, Studio form filling, ledger/log updates | Sonnet | low |
| Quick questions, status checks | Haiku or Sonnet | low |
Switch at the start of a new chat (cheapest), not in the middle of one.

---
# Appendix: old CLAUDE.md sections 3-9 (kept word for word, 19 Nov)
## 3. Total plan: how many episodes
- **Story roadmap (spine):** **365 stories, K001–K365**, in 12 arcs, from the research roadmap of 18 Oct (verified in `KathaDeep_Handoff_18Oct\roadmap\klist.py`).
  - On 22 Oct he added **12 more (K366–K377)** after reviewing a competitor, which makes **377 stories**.
  - These 12 are not in `klist.py` yet; they are in the 22 Oct chat.
- **Episode slate:** `KathaDeep_Episode_Slate_EP001-EP100.csv` has **EP01–EP100**, one a week, ending **Sun 1 Oct 2028**. This is PROPOSED and not yet agreed.
  - Some episodes cover two stories (for example EP03 = K090 + K091).
- **Full roadmap timeline (estimate, from the Oct research):** about **Sep 2033 at one a week**, or about **May 2030 at two a week**.
- **Cadence:** one episode a week plus a Short daily or every other day. Two a week from 2027 only if the channel booms.
- **Arcs (K ranges):**

| Arc | Name | K range |
|---|---|---|
| 1 | सृष्टि और काल (Creation) | K001–K012 |
| 2 | शिव, सती, पार्वती, गणेश, कार्तिकेय + 12 ज्योतिर्लिंग | K013–K052 |
| 3 | देवी, नवदुर्गा | K053–K072 |
| 4 | विष्णु अवतार और सतयुग के भक्त | K073–K099 |
| 5 | त्रेता: राजवंश और महर्षि | K100–K124 |
| 6 | रामायण | K125–K183 |
| 7a | कुरु वंश की नींव | K184–K195 |
| 7b | श्रीकृष्ण: गोकुल से मथुरा | K196–K220 |
| 7c | पांडवों का यौवन | K221–K234 |
| 7d | द्वारकाधीश | K235–K243 |
| 7e | महाभारत: सभा से स्वर्गारोहण | K244–K308 |
| 8 | कलियुग का आरंभ | K309–K313 |
| 9 | गीता दीप | K314–K332 |
| 10 | उपनिषद और वैदिक कथाएँ | K333–K346 |
| 11 | तीर्थ और धाम | K347–K354 |
| 12 | अन्य पौराणिक कथाएँ | K355–K365 |

- **Sensitive-care flags (⚠):** sexuality, graphic violence, caste stories (Shambuka, Ekalavya), Sati's self-immolation, sectarian claims, the Puranic Buddha.
- **Source notes:**
  - The Lakshman Rekha is not in Valmiki.
  - Barbarika is Skanda Purana and folk, not the Mahabharata.
  - Satyanarayan, Santoshi Mata and Vikram–Betal are later or contested.

## 4. Episode status (16 Nov 2026)
| EP | Story | Status |
|---|---|---|
| EP01 | माँ दुर्गा और महिषासुर वध (K053) | **Live 17 Oct** (Akriti's birthday) |
| EP02 | अयोध्या वापसी और दीपावली (K176) | **Live 25 Oct** |
| EP03 | समुद्र मंथन और माँ लक्ष्मी (K090+K091) | **Live 15 Nov 08:00**, video `duwUG6gdtxk`. 7 Shorts scheduled 15–21 Nov. The English audio track is out of date. 4 teasers are private drafts with an old end card. |
| EP04 | क्षीरसागर में नारायण (K001) | 78 lines, **9.1 min narration recorded** (`EP04\audio`). `EP04_shots_FINAL.csv` has 75 clips (44 Omni + 31 Veo Lite, **about 838 credits** before retakes). **No clips made yet.** 4 character sheets needed (SHESHA first). Proposed live: **Fri 20 Nov** (Dev Uthani Ekadashi), fallback Sun 22 Nov. |
| EP05 | कमल से ब्रह्मा का प्राकट्य (K002) | **Script not written.** Target about 85–95 lines, 11–12 min (estimate). Main texts: Bhagavatam 3.8–3.10, Vishnu Purana 1. Madhu–Kaitabha is its own story (K003 = slate EP08), so keep it out of EP05 or decide with him. Proposed live: **Sun 29 Nov.** |
| EP06+ | See the slate | EP06 Ram Vivah (Vivah Panchami 14 Dec), EP07 Gita Jayanti (20 Dec), EP08 Madhu–Kaitabha, EP09 Jay–Vijay, EP10 Bhagirath and Ganga (Makar Sankranti) … |

**Specials made 15–16 Nov:** five Chhath Shorts, all 1080p, in `D:\KathaDeep\CHHATH`:
- Chhathi Maiya
- Karna
- Akshaya Patra
- Sita at Munger
- Doobta Suraj

The first two are waiting as phone drafts. Drafts in the phone's Shorts editor do not show in Studio until he uploads them.

**Idea:** Tripurasura vadh (K034) as 1–2 Shorts for Dev Deepawali / Kartik Purnima, **Tue 24 Nov**.

**Festival tie-ins 2027** are in `roadmap\schedule.py`. Examples: Makar Sankranti, Shivaratri, Holi, Ram Navami, Janmashtami, Ganesh Chaturthi, Navratri, Dussehra, Diwali, Chhath.

## 5. Production pipeline
1. **Script:** Claude writes it in short dramatic lines, with open questions and a cliffhanger at the end of each chapter. Prastavana, then adhyay 1–5, then samapan. Every fact is cited; मान्यता is labelled.
2. **Narration:** ElevenLabs **website** (the API is blocked by the cloud proxy). He signs in.
   - Voice **"Aakash Aryan – Calm and Professional"**, Eleven Multilingual v2, speed 0.90, stability 35, similarity 80, style 35, speaker boost on.
   - Raw files go to `EPxx\audio_raw`. Tightened files go to `EPxx\audio\EPxx_Sxxx.mp3` (with `7_tighten_audio.py`).
3. **Shot list:** generators (`cast.py`, `shots.py`, `build_prompts.py`) write `EPxx_shots_FINAL.csv` using the **timed-beat grammar**: one beat per narration clause, `[00:00-00:0X]`.
4. **Flow** (flow.google.com):
   - Pictures: Nano Banana 2.1, free.
   - Clips: **Veo 3.1 Lite** (10 cr per 8 s) for crowds and wides. **Omni 1.1 Flash** (12 cr per 8 s) for faces and dialogue.
   - Omni refuses babies or minors; use Veo with "white bundle" wording.
   - Omni 1.1 Flash, Veo Fast and Veo Quality go away on **5 Dec**.
   - Avoid Omni 1.2 (24 cr).
5. **Download:** tile menu → Download → **1080p Upscaled**. One upscale at a time; wait about 60–90 s each. Files land in Downloads as `*_1080p.mp4`. Copy them to `EPxx\clips\EPxx_Sxxx.mp4`.
6. **Build:** `Tools\3_build_episode.py`.
   - Normalizes loudness to −14 LUFS, writes chapters and ad breaks, and checks the voice.
   - Builds run in the **cloud workspace**: stage the clips and audio, build, split into parts under 400 MB, SendUserFile, commit, then concat on the device.
7. **Upload:** Studio in the built-in browser. Claude fills:
   - title, description with chapters, tags
   - Hindi, AI-altered **Yes**, not made for kids
   - playlist, end screen, SRT, schedule

   He uploads the video files and thumbnails himself; the browser can't attach files over about 10 MB.
8. **Shorts and reels:** 2–4 hook Shorts per episode, plus Instagram parts. Set each Short's Related video to the episode once it is live.

## 6. Flow know-how (verified lessons)
- **Project:** EP03, `https://flow.google.com/project/[id]`.
- **Account:** Divya Gupta. Credits reset **30 Nov, 8:50 PM**. About 289 on 13 Nov, minus about 90 for the Chhath shorts on 15–16 Nov (estimate). He has 4 Google AI Pro accounts for Flow; he signs in another when one runs out.
- **Model limits (Google's Flow help page, 16 Nov):** all models take a start frame or start + end frame.
  - Omni 1.2 Flash: 3–15 s per generation, Extend +3–10 s, 360p costs one-third of 720p, upscale to 1080p.
  - Omni 1.1 Flash: 4/6/8/10 s. Veo 3.1 Lite/Fast/Quality: 4/6/8 s. Veo Extend retired 5 Nov.
  - Never chain shots from a clip's last frame (drift builds up); start each shot from its master frame.
- **Unusual activity:** use the tile's Retry button. If a whole page freezes, open the URL again and wait 20 s.
- **Screenshots time out** when the laptop display sleeps. Waking the screen fixes it.
- **Set x1** before a video submit, and read the credit line before you submit.
- **Character refs:** add them by search, not by position. The project has these sheets: SHIVA, PARVATI, INDRA, VASUKI, MANDARA, VISHNU, BALI, BRAMHA.
- **Prompting:**
  - Start frame only. An end frame forces a repeated action.
  - Never write "tripod" or "locked-off" in an Omni prompt (it draws a camera). Use "Static shot: the frame holds perfectly still… no camera, tripod or modern object ever appears."
  - Spell out the arm count: "FOUR ARMS…" for Lakshmi.
  - Shiva: "pale ash-white, never blue; only the throat blue", "only ONE trident".
  - Halo: "upright behind the head".
  - If Veo refuses with "prominent people", use the fallback prompt from the CSV.
- **Context menu:** the right-click menu can open a different item (Share, Rename). Verify with a zoom before clicking 1080p. The 1080p row sits about 123 px below Download.
- **Watermarks:** Veo puts a mark at the bottom right; use the top-crop (scale 1.1, crop from the top). Omni puts a sparkle there; use delogo at x=855, y=1695, w=95, h=95.
- **Fonts:** the Eczar Devanagari font has no "?" glyph. Draw "?" with `eczar-latin-800`.

## 7. Files and folders (laptop)
- `D:\KathaDeep\`
  - `EP01`–`EP04`: per-episode audio, clips, cards, CSVs and upload texts.
  - `CHHATH`
  - `Tools`: scripts plus `PROMPT_RULES.md`, the 136+ rule prompt bible.
  - `KathaDeep_Handoff_18Oct`: full code, generators and roadmap.
  - `STATE_KathaDeep.md`: the running log; update it at the end of every chat.
  - `KathaDeep_Episode_Slate_EP001-EP100.csv`
- **Tools:**
  - `1_narrate.py`
  - `2_studio_helper.py`: the Flow companion
  - `3_build_episode.py`
  - `4_rename_from_phone.py`
  - `5_make_reel.py`
  - `6_check_audio.py`
  - `7_tighten_audio.py`
  - `8_review_pack.py`
  - `9_mark_redo.py`
  - `10_make_thumbnail.py`
  - `katha_common.py`
- **Brand:** `brand\KathaDeep_Video_Badge.png` (top-right badge), intro, end screen, banner. Fonts: Eczar 800 for titles, Mukta 700 for body text.
- **Thumbnails:** one consistent gold Eczar design across all episodes. Key art is made for the thumbnail, not a clip frame.

## 8. Accounts and tools
- **YouTube Studio:** if it says no permission, use the AccountChooser link and pick **AKRITI GUPTA**.
- **vidIQ and Metricool:** analysis only. vidIQ extended reports fail (channel mismatch).
- **Google Vids:** planned for extra visuals and avatars. His plan's limit is not verified yet.

## 9. Open items (16 Nov)
1. Publish the Chhath Shorts 1 and 2 (he uploads from the phone), plus the 3 new Chhath Shorts.
2. EP04 clips: 75 shots. Needs a second Flow account's credits. Then build and upload, live about 20 Nov.
3. EP05 script (K002), then narration, then clips, live about 29 Nov.
4. EP03: English track remake, teaser end cards, Shorts' Related video set to EP03.
5. Agree the EP01–EP100 slate dates. Add K366–K377 to `klist.py`.
6. Monetization path: Instagram → YouTube subscribers. YPP needs 1,000 subscribers.
   - Collab lead: the owner of a ~10k-subscriber channel, who first wants about 300 min of watchable videos on Katha Deep.
~~~~


---
## FILE: KATHADEEP_COMPLETE_WORKFLOW_22Nov2026.md
~~~~
# कथा दीप (Katha Deep): complete workflow, accounts and tools
Written 22 Nov 2026 (about 07:30 IST) by Claude for Dr. Avinash Kumar ("Captain"). Verified = seen on screen or in a file during this work; (estimate) = planning number; (from older notes) = copied from WORKFLOW_KathaDeep.md / ACCOUNTS_LEDGER.md and not re-checked today.
No passwords, codes or API secrets are in this file. He signs in himself.

---
## 1. The channel and the idea
- Channel: **कथा दीप - Katha Deep**, YouTube channel ID `UCqx55mzCUaahqB78tll3KHQ`, handle @kathadeep.official (YouTube + Instagram). The channel is his wife Akriti's (her PAN and bank); Studio may say "no permission": use https://accounts.google.com/AccountChooser?continue=https://studio.youtube.com/&service=youtube and pick AKRITI GUPTA (from older notes). Today (22 Nov) Studio opened directly in the Avinash Chrome profile and uploads worked.
- Faceless AI-made Hindi Puranic / Itihasa katha, photoreal "Ramanand Sagar serial" look (real actors in real costume, no glowing CGI statues). Episodes 8-13 min + Shorts + Instagram reels.
- He reviews per adhyay / final build (phone or laptop). Rules 22/25: screenplay -> OK -> frames -> OK -> clips -> build; after portraits + screenplay are approved, run to the end and show the finished thing. NEW 21 Nov: show a **storyboard (frames + Hindi line under each), never a text-only screenplay**; narration audio may be made in parallel.
- Full rule list: `D:\KathaDeep\CLAUDE.md` section 2 (rules 1-30). Never break: no passwords/CAPTCHAs, no free/fake accounts, no money into the project, never buy credits, narration above clip sound, 1080p, every scripture fact checked (chapter.verse), folk belief = **मान्यता**, never run JavaScript on the Flow page, never touch Flow while a video generates.

## 2. The four work accounts (Google) and where each is signed in
| Name | Email | Chrome profile (on the laptop) | Claude-in-Chrome deviceId |
|---|---|---|---|
| **Avinash** | [email] | Profile 5 | `[id]` |
| **Divya** | [email] | Default ("Person 1") | `[id]` (an extension blocks Claude in Chrome there; Flow project of Avinash gives 404 there) |
| **Avi** | [email] | Profile 8 | `[id]` |
| **Manoj** | [email] | Profile 10 | `[id]` (Vids page said "Hello, Manoj", verified 22 Nov) |
Other Chrome profiles on the laptop (not for Flow/Vids): Profile 4 "AKRITI" = [email], Profile 6 = [email], Profile 2 "Pickles", Profile 3 "Ayush". **Never use AKRITI or [account] for Flow/Vids.**
- Claude's tool names the browsers "Browser 1..4" and the numbering **shuffles every session**: only the deviceId is stable. Always `select_browser(deviceId)` then `tabs_context_mcp`; then verify the account by the email on the page (find "Google Account") or by opening the Avinash Flow project (loads only in Avinash's Chrome).
- Claude-in-Chrome tab groups are per browser: if a tab id says "not in Claude's tab group", call `tabs_context_mcp(createIfEmpty)` again.

## 3. Credits and quotas (what each account can spend)
**Google Flow** (monthly allowance + 50 free credits daily; unused credits are lost at the reset). From ACCOUNTS_LEDGER.md (16 Nov) and later notes:
| Account | Reset | Note |
|---|---|---|
| Avinash | **23 Nov 2026, 10:53 PM** (then 23rd of each month) | est. ~329 on 20 Nov; spent 94 on 22 Nov (Tripurari). Read the balance on the page before Matsya. |
| Avi | 17th, 5:09 PM | ~8 credits left in Nov, refills 17 Nov (balance not re-read) |
| Manoj | 30 Nov, 8:08 PM | ~1,050 on 16 Nov |
| Divya | 30 Nov, 8:50 PM | ~153 on 16 Nov |
Rule: use the account that resets soonest first; log every spend in `ACCOUNTS_LEDGER.md` (22 Nov spends not yet written there: Avinash Flow 94 cr, Manoj Vids 51 s).
**Flow costs (verified 22 Nov, Avinash, Frames mode, 9:16, 720p, x1):** Omni 1.1 Flash 4 s / 6 s = 10 cr, 8 s = 12 cr, 10 s = 15 cr (leaves Flow 5 Dec); Omni 1.2 Flash 8 s = 24 cr (default; avoid); Veo 3.1 Lite ~10 cr / 8 s. 1080p download = "1080p Upscaled" (~1 cr). Pictures with Nano Banana 2.1 are free (0 credits); 4K is locked ("Upgrade").
**Google Vids:** 500 s per account per month (his figure; Vids shows no counter); resets on the 1st. Used: Avinash exhausted 21 Nov (G01-G66 of EP05); Manoj used 90 s (EP05 G67-G80) + 51 s (Tulsi Short) => about 359 s left (estimate on his 500 figure); Avi untouched (500 s); Divya unused/blocked.
**Flow Music:** inside Flow (flow.google.com -> Music), on the **Avinash** account (Plus plan, from ledger 20 Nov: ~5 credits used for a test cue; "asked 30 s, got 163 s"). Open it by signing in as Avinash (Profile 5, deviceId 3ec5675a).
**ElevenLabs (narration):** WEBSITE only (the API is blocked by Claude's network proxy). Opened https://elevenlabs.io/app/speech-synthesis/text-to-speech in the Avinash Chrome (deviceId 3ec5675a) and it was already signed in (avatar "A"); **on 22 Nov it showed ~7,903 credits left** (9,820 at start of the Shorts work, ~620 credits per 52 s of Hindi). It showed an upgrade pop-up ("only 23% of monthly credits remaining", $11 Creator): never buy; close it. The exact plan/renewal date is **not verified**: read it on the page. The API key lives only in `Tools\elevenlabs_key.txt` (never zip it, never print it).
  Voice **"Aakash Aryan - Calm and Professional"** (saved under "My voices"), model Eleven Multilingual v2, speed 0.90, stability 35, similarity 80, style 35, speaker boost on, MP3 44.1 kHz 128 kbps. Keep ONE speed for all lines (an EP05 speed mismatch happened). Downloads land as `ElevenLabs_<time>_Aakash Aryan - Calm and Professional_pvc_sp90_s35_sb80_se35_b_m2.mp3` in `C:\Users\Lenovo\Downloads` (move them; touch only our new files).
**vidIQ / Metricool:** connected to Claude as tools for analysis only (vidIQ extended reports fail: channel mismatch). Instagram posting is through **Meta Business Suite** (Metricool's scheduled list was empty 21 Nov).
**YouTube / Instagram posting:** Studio in the Avinash Chrome (channel above). Instagram @kathadeep.official (51 followers on 21 Nov).

## 4. Where everything lives (folders)
```
D:\KathaDeep\   (D: has ~109 GB free on 22 Nov; C: ~119 GB)
  CLAUDE.md  NOW.md  WORKFLOW_KathaDeep.md  STATE_KathaDeep.md  ACCOUNTS_LEDGER.md   <- read NOW.md first every chat; grep the big ones
  KATHADEEP_COMPLETE_WORKFLOW_22Nov2026.md     <- this file
  characters\LOCKED\    locked faces: VISHNU, RAMA, BRAHMA (4 faces, 1 face), NARADA, BHUMI, SHESHA, INDRA, LAKSHMI/SITA, RUKMINI,
                        SHIVA (locked 21 Nov, files SHIVA_face_eyes_open.png, SHIVA_tapasya_eyes_closed.png, REF_SHIVA_head.jpg, SHIVA_full_ref_small.jpg),
                        VRINDA (VRINDA_tulsi_diya.jpg, REF_VRINDA_head.jpg), JALANDHARA (JALANDHARA_king_sea_fort.jpg, REF_JALANDHARA_head.jpg)
  EP01..EP05\           per-episode audio, clips, frames, cards, CSVs, finals (EP05_final.mp4 built 21 Nov, awaiting his review)
  SHORTS\               festival Shorts work (22 Nov): audio\ (B_Tulsi, C_Matsya, T_Tripurari, D_DevDeepawali narration + *_timing.txt),
                        Tulsi_frames\, Tripurari_frames\, Tripurari_clips\, build\ (final Shorts, thumbnails, preview_small copies),
                        Parv_Shorts_scripts_v1.md, Parv_Shorts_FACTCHECK_v2.md, Tripurari_Purnima_script_v1.md, storyboards (.jpg/.png), BRIEF_new_chat.md
  Tools\                1_narrate.py ... 10_make_thumbnail.py, 3_build_episode.py (episode builder), clip.ps1 (image -> clipboard), contact_sheet.py, take_download.py, PROMPT_RULES.md (grep only), elevenlabs_key.txt (secret)
  KathaDeep_Handoff_18Oct\ roadmap K001-K377 (klist.py, schedule.py)
C:\KathaDeep_build\     build area (C: has space): EP05\ (EP05 build), shorts\ and ig\ (EP03/EP04 Shorts, 720p Instagram copies),
                        parv\ (22 Nov Shorts: build_B.py Tulsi, build_T.py Tripurari, htmlcard.py Hindi cards/thumbnails, vids_raw_B_Tulsi.mp4, cards, check sheets),
                        cors_server2.py (serves C:\KathaDeep_build on 127.0.0.1:8766 for browser uploads)
```

## 5. Software on the laptop
Python 3.11 (`python -I` for untrusted data), ffmpeg (winget), **faster-whisper 1.2.1 (model `small`, cached in %USERPROFILE%\.cache\huggingface; connected and working, detects Hindi; use it to get line timings; print Hindi with utf-8 or write to a file; it makes Chrome tabs freeze while it runs, so run it before or after browser work, not during)**, PIL (NO Devanagari shaping: never draw Hindi with PIL), headless Chrome for Hindi text (see 8), Google Chrome (x86 path `C:\Program Files (x86)\Google\Chrome\Application\chrome.exe`).

## 6. The pipeline (episode and Short)
1. **Facts first (rule 3):** check each scripture line (vedabase.io for Bhagavata; Matsya 8.24.32 = 7 days, 8.24.45 = serpent Vasuki as rope were verified 21 Nov). Folk items labelled मान्यता.
2. **Script** -> numbered Hindi lines. **Narration:** ElevenLabs website (section 3), one take per Short (or ~10-12 lines per chunk for episodes, with `<break time="3s" />`).
3. **Timing:** faster-whisper segments -> seconds per frame (frame seconds = the spoken line + 0.6 s dissolve tail).
4. **Characters:** locked refs only; new character -> portrait approved by him first.
5. **Start pictures (free):** Flow image mode, Nano Banana 2.1, 9:16 for Shorts. References: `powershell -File Tools\clip.ps1 <image>` then click the prompt box (500,492), ctrl+v, **wait 10 s** (upload), for a 2nd ref click the text (500,445) first, then type and submit. The prompt carries "same face as the reference". Download 2K from the picture viewer: open tile -> download icon -> wait 2-3 s -> 2K; the file arrives 10-40 s later (some need a retry).
6. **Storyboard to him:** contact sheet with frame + Hindi line. Build it with headless Chrome HTML (PIL breaks Hindi matras).
7. **Clips:** two platforms, one per Short/adhyay and one account:
   - **Flow video (his choice 22 Nov for Tripurari and Matsya; credits reset 23 Nov):** bar chip (820,492) -> Video, **Frames**, 9:16, model Omni 1.1 Flash, length 4/6/8/10 s (buttons at x 655/725/795/865, y 363). Start slot (388,390) -> search the picture name (392,63) -> Add to prompt (575,450). Motion text box (600,445), submit (980,492). ~70 s per clip; do not touch the page while it generates. Download: open the clip tile -> download icon (1042,37) -> "1080p Upscaled" (1067,185) -> file `<name>_1080p.mp4` in ~60 s.
   - **Google Vids (Omni):** new doc **Portrait 9:16**, AI Video -> Animate, settings chip (Omni, 1080p, Portrait), upload the picture to the 3rd hidden `file-input` with `file_upload`, set seconds by JS on `input[type=range][aria-label="Video duration"]` (3-15), type motion, generate (~2 min), Insert, "+" new scene before the next. File > Download > MP4, cut by scene starts = cumulative max(len, 5 s). Resolution resets to 720p after a reload: check "1080p" in the chip.
8. **Build** (vertical): `build_B.py` / `build_T.py` (ffmpeg): trim each clip to scene seconds + 0.6 s, slow instead of freeze, xfade 0.6 s dissolves, remove the Google sparkle with `delogo=x=860:y=1700:w=90:h=90` (+ `x=955:y=1868:w=80:h=50`), narration mixed over clip sound (-14 LUFS), end card "अब देखिए" 3.5 s, `blackdetect` must print nothing, check the contact sheet of frames.
9. **Hindi cards and thumbnails:** `C:\KathaDeep_build\parv\htmlcard.py card|thumb <bg> <out.png> "<title>" "<sub>"` (HTML rendered by headless Chrome via PowerShell Start-Process; Nirmala UI font).
10. **Upload and schedule (YouTube Studio, Avinash Chrome):** start `cors_server2.py` if port 8766 is not listening; in Studio: Create -> Upload videos; run JS `fetch('http://127.0.0.1:8766/parv/<file>')` -> File -> DataTransfer -> `input[type=file]`.files + change event; click the title box, ctrl+a, type the title (Hindi, in short chunks); description in 2 chunks; thumbnail through the `file-input` ref; "No, it's not Made for Kids"; AI "Yes"; tags (comma at the end); Next x3; expand Schedule; pick the date and type the time; Schedule. Never press Escape twice (it closes the dialog and the draft was lost once). Set Hindi language and "Related video" afterwards if wanted (not set on the 12 Shorts of 21 Nov).
11. **Instagram:** Meta Business Suite: compress a 720p copy under 9.5 MB first (`C:\KathaDeep_build\ig`); two posts a day (08:00 and 19:00 slots used so far).
12. **Log:** NOW.md (queue), STATE_KathaDeep.md (3-6 lines), ACCOUNTS_LEDGER.md (spend).

## 7. Chrome permissions that matter (they block silently; the Captain must click Allow once)
- **Flow downloads:** Chrome blocks the 2nd automatic download of a site. Allow "Download multiple files" for flow.google.com (done 22 Nov; the toast says "downloaded" even when blocked).
- **Local network access:** Studio fetching `http://127.0.0.1:8766` hangs until he clicks Allow on the Chrome pop-up ("Look for and connect to devices on your local network", done 22 Nov on the Avinash profile). A hung fetch = look for this prompt.
- Chrome renders only the front tab; tabs FREEZE while ffmpeg or Whisper use all CPU: do browser work when builds are idle. One tab per window.
- A frozen Studio tab after typing long Hindi: wait 30 s; type in chunks.
- Browser tool: `computer wait` max 10 s per call; use `find`/`read_page` before `screenshot` when possible.

## 8. Known pitfalls (so they are not repeated)
- Hindi text drawn with PIL shows matras in the wrong place ("वविाह", "हार्दकि"): use htmlcard.py / ffmpeg drawtext.
- Flow image download only finishes ~10-40 s after the click; if nothing arrives wait, then retry.
- Vids and Flow clips both carry a small ✦ sparkle (bottom right); delogo leaves a slight smear on snow/bright scenes.
- Omni refuses babies; never write "tripod/locked-off"; spell out arm counts; Shiva = locked pictures only.
- Old notes said D: has 300 MB free; on 22 Nov it has ~109 GB.
- A background command that is still running makes Chrome slow: stop it (TaskStop) if not needed.

## 9. Models for the work (token economy)
Opus-class for scripts, scripture checks, screenplay, fixing tools; Sonnet-class/low effort for Flow/Vids clicking, downloads, builds, ffmpeg QA, Studio forms; one chat per block of work, update NOW.md at the end.

## 10. Status on 22 Nov 2026 (morning)
- **Scheduled on YouTube (Katha Deep):** Tulsi Vivah Short **23 Nov 07:00** (youtube.com/shorts/25MIWXX-Uhc); Dev Deepawali Short **24 Nov 07:00** (youtube.com/shorts/LZJh0AscTl4). Earlier (21 Nov evening): 12 Shorts scheduled 21-27 Nov (EP04 x8, EP03 teasers x4); Instagram has 27 posts scheduled to 4 Dec.
- **Built, approved, NOT yet scheduled:** Tripurari Short (`SHORTS\build\Short_T_Tripurari.mp4`, 59.7 s, thumbnail `Thumb_T_Tripurari.jpg`). Suggested slot: 24 Nov evening.
- **In progress:** Matsya Short (Satyavrata portrait, frames, Flow clips on Avinash, build, schedule 24 Nov midday).
- **Waiting for him:** EP05 review (`EP05\EP05_final.mp4`, live target Sun 29 Nov); EP04 Shorts end card has no spoken voice ("क्षीरसागर में नारायण की पूरी कथा, अब कथा दीप पर।" to record); Related video + thumbnails for the 12 Shorts of 21 Nov; later schedule: 6 Dec Madhu-Kaitabh, 10 Dec Ram Vivah, 16 Dec Gita, 20 Dec Sanakadi, 27 Dec next.
- Hard standing numbers: 377 stories planned (K001-K377), slate EP01-EP100 proposed one per week.
~~~~


---
## FILE: Tools\PROMPT_RULES.md
~~~~
# Katha Deep: prompt rules learned on EP01

Every new episode's shot list is checked against these rules before production.

## Pictures
1. One picture shows one moment. Never "then", lists of changes, or several times of day in one picture (it becomes a collage).
2. Every picture names its own light and weather ("Light: ..."), because an attached reference picture passes its light on.
3. Ask for every line: whose moment is this, and is everything the narration names in the frame? ("उनके सामने" means she must be in it.)
4. Character descriptions come from the picture prompt, never from Hindi words (सिंहासन is not a lion; महिषासुर is not always the king).
5. Each form of a figure is its own character: Young Asura, Mahishasura (king), Buffalo. Never attach the king to buffalo or youth shots.
6. Before a deity, mortals and asuras show reverence: standing or kneeling below the deity with hands folded, face lifted. The deity is higher in the frame (Brahma on his lotus).
7. Positive words only. "No X" brings X in. Describe what is in frame instead.
8. No global style words (petals, devotional) that leak into every shot.

## Motion
9. Each motion prompt is written for its own scene; never a stock effect picked by keyword.
10. Two-picture shots: the end picture shows the action finished (the leap landed, the light formed into her). The motion goes from the first to the second picture.
11. A clip is cut to its narration line. For lines under 7 s the main action must finish inside the line: "the main action is complete within the first N seconds, then everything holds steady."
12. Camera direction in the motion prompt must agree with the end picture (do not say "pulls back" when the end picture is closer).

## Working
13. Attach an earlier picture with + whenever the place or figure must stay the same; the Light line then sets the new weather.
14. Watch every clip against its line before saving. Redo only if the line's meaning is lost.

## Continuity (added after S022)
15. When a scene continues over several shots, every picture restates the place ("the same forest clearing"), who else is present and where (Brahma on his lotus above), and the same light. Close-ups mention the other figure's light falling on the face.
16. Never add a light source the place does not have (a campfire in Brahma's clearing). Light comes from what is already in the scene.
17. Attach the previous shot's picture with + for every shot in a continuing scene, plus the characters in it.

## Change inside a line (added after S027)
18. If the line changes the scene (someone appears, vanishes, rises, transforms, falls, flees, the sky clears), the shot is two pictures: the start picture shows the moment before, the end picture shows the moment after. A single picture of only the result loses the first half of the line.
19. Whoever stays in the scene stays in the end picture too (Brahma vanishes; the asura is still standing there).
20. When a line is about giving to someone (the devas' weapons), the receiver is in the frame, at least at its edge.

## Motion strength (added after S052)
21. A motion prompt names strong visible actions (heads lift, arms spread, a weapon is placed in a hand), a reaction in the surroundings (wind rises, light flares, dust moves) and a purposeful camera move. Expression changes alone ("brows draw together") give a nearly still clip.
22. When deities are angered by someone, they sit or stand together facing the cause (the devas, the camera), never facing each other; otherwise it reads as a quarrel between them.
23. Do not put battle or fire words ("the air burns", "blazing") in a calm place; Flow turns the place into a battlefield.

## Iconography (added after the S052 Ingredients test)
24. Each deity's description says which hand holds which weapon (Vishnu: discus on the raised upper right finger, conch upper left, mace lower right, lotus lower left; Shiva: trident with damaru in the right hand). A wrong weapon in a deity's hand makes the shot unusable for a devotional audience.
25. Make the picture first and check the weapons, crown and number of arms before spending video credits; the picture is free, the clip is not. Ingredients mode (no picture) skips this check, so use it only for shots where no weapons or attributes are visible.

## Dignity of the gods (added after S068–S069)
26. Brahma, Vishnu and Shiva never bow to anyone. They stand tall and give by emanation: a second glowing weapon comes out of their own weapon and flies to the receiver (Devi Mahatmya 2: Shiva drew a trident from his trident, Vishnu a discus from his discus).
27. Offerings and processions are slow and reverent: weapons held flat on open palms, blades lowered; never brandished or carried at a run.
28. Name a weapon by its shape when the model might misdraw it (Sudarshana: a golden wheel with a sharp serrated rim ringed with fire, not a plate or gong).

## From the full review of S001–S067 (66 clips)
29. Animate the exact picture you checked. In about 20 shots the clip started from a sibling option, not the saved still (S035 and S061 were completely different pictures). In Flow, star the chosen option and drag that one into Frames.
30. End pictures are made from the start picture (attach it with +): same camera, framing, place and figures; only the changed element differs. When they differ, Veo bridges with a dissolve, flash or explosion mid-clip (S002, S043, S056–S058, S063, S065).
31. Energy words become explosions and fire: blazing, erupt, storm, fire, pulses, bursts. Use soft, steady, flowing, white-gold light. "Mountain of fire" became a volcano with lava (S059).
32. Too much light on a face erases the face: say faces, skin colours and crowns stay clearly visible (S053 Vishnu lost his blue skin).
33. Fix costume and body words every time: bare chest, bare forehead, loose hair, mouth closed, palms pressed together. Otherwise Veo adds armour, tilak, top-knots, smoke breath or opens folded hands (S014, S020, S022, S026).
34. Unnamed devas come out blue-skinned and read as Vishnu or Rama; give them warm golden-brown skin and empty hands unless a weapon is named (S045, S046, S048).
35. State seating every time two gods appear together (Shiva on the left, Vishnu on the right) and describe weapons by shape (vajra: a long glowing golden staff with three curved prongs at each end, as on the Indra character sheet).
36. A character description in the prompt puts that character in the picture even if the line does not need them (Durga appeared in the S032 war): check every description against the scene.
37. Name the place when the setting must not change (Nano Banana turned the birth of the Goddess into a village fire altar with ordinary people, S061).
38. What Veo does well: weather and transformations with the same place in both pictures (S011, S016), environmental motion (S001, S015), emotional push-ins on faces (S048, S067), Brahma's four faces and lotus, the asura king's armour, Indra on Airavata.

## Reference pictures (added 11 Oct)
39. Every shot list has a "Reference picture (+)" column. Same place as an earlier shot: attach that shot's picture with + (usually the previous one; close-ups take the wide shot; S081 takes S040, the same stolen throne). New place: attach no earlier picture, or the old place leaks in.
40. End pictures always attach this shot's own first picture with +, so only the changed element differs.
41. Characters are attached as well as the reference picture: the reference keeps the place and light, the characters keep the faces and weapons.

## Many-armed deities (added after S005)
42. Durga's description says "ten arms spread in a fan around her, every hand clearly visible and unhidden"; put her lion below or beside her, never in front of her arms.
43. Push-ins on a many-armed deity stop while all the arms are still in frame (end on a medium-wide shot, not a face close-up).
44. After a battle, describe the ground positively as holding only objects ("only broken chariots, torn banners and scattered weapons lie on the ground"); otherwise Flow fills battlefields with fallen bodies (S005).

## Depth, the "4D" feel (added after S002)
45. What made S002 feel 3D: the subject moves toward the camera, the camera is low, debris flies toward and past the lens, and the frame shakes on impacts. Every motion prompt now ends with a Depth line.
46. Action shots only (charges, impacts, collapsing earth, weapons striking; checked by hand, never by keyword: "falls" in "light falls on him" made S020 explode): "the camera is low and close to the action; dust, grit and small stones fly toward the lens and past the camera; the frame shakes with each heavy impact."
47. Calm shots: the camera glides past the nearest foreground objects (banner, branch, rock) so near and far layers move at different speeds; only fine dust drifts toward the lens. Calm and devotional moments never get flying debris or shake.
48. A motion prompt that only asks for cloth and hair to move gives a nearly still clip (first S005 redo): always give the camera a path and the subject one clear action.
49. The "Attach in Flow" column says, per shot: which characters to attach, which face close-ups to add with + (close-ups and medium shots of one or two figures), and which earlier scene picture to add. Wide shots use characters only. If Flow will not take everything, drop the face close-ups first, never the scene picture.

## From the full cross-check of all 140 shots (11 Oct)
50. A figure holds her weapons only from the line where she receives them. Before that her hands are open and empty, and her full-body character sheet (which shows the weapons) is NOT attached: attach only her face close-up (EP01 S062–S075).
51. When one of Durga's hands does something extra (throws the noose, holds the cup, blesses), the lock says "nine hands hold ... the tenth hand ...", otherwise Flow adds an eleventh hand or drops one.
52. Never make an end picture that is only "the same scene seen closer". An end picture must show a change in the scene; a plain push-in is one picture plus a camera move. Never end a prompt with "the subject now fills much more of the frame" after the "same framing" opening.
53. In a transformation the start picture shows the old form whole (smoke may just begin to curl); the end picture shows the new form. A start picture that is already mid-change leaves Veo nothing to animate.
54. Slayings and defeats are shown through light and reaction: a column of white-gold light from the trident, enemies stagger and drop their weapons, an army flees. Never "falling commanders", "wounded", or bodies.
55. A two-picture shot whose end picture brings in a new form or figure ends its motion with "The place and the costumes stay the same", not "nothing and no one new enters".
56. Every figure who acts in the line is described in the picture prompt and attached (Indra in S057, Agni in S064, Himavan in S076, the buffalo in S108); a reference picture alone is not enough.

## Camera and depth, revised after the new S046 clip (12 Oct)
57. Never ask the camera to crane, circle or "glide past foreground objects" over a scene full of figures. In S046 there was nothing in the camera's path, so Veo invented a rock wall, flew through it and redrew the whole gathering from a new angle (Brahma jumped from the left edge to the centre), with white streaks and melting gold shapes for about 1.5 s. Calm shots now use a slow push-in (zoom in) or pull-back (zoom out) at the SAME angle as the picture: "the camera moves smoothly and keeps the same angle as the picture, never flying through or around anything; the nearest foreground at the edges of the frame moves a little faster than the background; the layout of the scene stays as in the picture." This replaces the calm line in rule 47.
58. The drifting particles match the place, otherwise Veo makes snow or light streaks: battlefield = fine dust; snowy peak = thin wisps of mist; forest = drifting leaves and motes of light; torchlit hall = thin threads of torch smoke; lamps and temple = motes of warm light; sea = fine spray; divine or symbolic scenes = soft motes of light.
59. The S002 "4D" effect comes from the SUBJECT coming at a low camera (the charge fills the frame) plus debris flying past the lens and the frame shaking. Use it for every real impact: charges, stampedes, the earth cracking, blows landing, waves crashing. EP01 now has 29 such shots.
60. Two-picture shots keep the camera still (the end picture has the same framing); their depth comes from particles drifting in front of the figures. One-picture shots that used to "hold" now zoom in or out slowly; on Durga the zoom stops while all ten arms are in frame.

## Gifts arriving hand by hand (added after S068, 12 Oct)
61. Durga's ten hands follow her character sheet. Her right side (left of the picture), top to bottom: discus on the raised forefinger, sword, trident, arrow, thunderbolt. Her left side (right of the picture), top to bottom: conch, club, bow, lotus, shield. Every Durga prompt lists the hands in this order, with "an empty open palm" for any hand not yet filled.
62. Gift shots are two-picture shots. The start picture shows the givers plus her hands as they were after the previous gift. The end picture shows the new weapon in its own hand. Attach the previous shot's END picture (Snnn_B) so the weapons she already holds carry over.
63. Gifts with no hand of their own (noose, spear, bell, rosary, water pot, axe) circle her and melt into her halo as light. The armour becomes a golden shimmer over her saree, the jewels settle on her, and the quiver goes on her back. Yama's staff becomes her club, and the milk ocean's lotus goes into her lotus hand.
64. In a procession toward a deity, the motion must say where it stops ("they stop at the foot of her rock"). Otherwise Veo walks them past her and out of the frame (S068).
65. "A trident of white light" and "float in arcs" made Veo draw crackling white lightning coiling around Shiva and Vishnu for about 4 seconds, and the discus copies came out as flat gold coins (S069). Gifts are "made of soft golden light", move "slowly and smoothly like the glow of a lamp flame, with a faint golden trail", "the air stays calm", and the discus is named by its shape every time ("a small golden wheel with a serrated rim").
66. Veo cannot send two different objects across the frame in one clip: in S069 it sent two discuses, one turning into the trident. When a line has two givers or two flying objects, make it a THREE-picture shot: start, middle (first gift in place), end (second gift in place). Clip 1 goes from start to middle, clip 2 from middle to end, and each prompt says "one single" object. The builder plays clip 1 for the first sentence and clip 2 for the second, switching at the pause between them. A gift that only becomes light (a glow into her halo) can share a clip with one flying object.
67. Veo tracks an object only if it exists in BOTH pictures. In S069 clip 1 the trident did travel from Shiva's trident, but in clip 2 the discus only existed in the end picture, so Veo started it as a streak from behind Shiva. For a gift, make the start (or middle) picture already show "a faint glowing copy just lifting off" the giver's own weapon. Veo then carries that copy across to the hand.
68. Veo ignores "complete within 3 seconds" for travelling objects; the gifts landed at about 4.5–6 s. The builder therefore plays the first 6 s of each split clip a little faster (at most 1.5x) to fit its sentence. Never plan a gift to land in under 4 s of real clip time.
69. The helper window must fit a 1366x768 laptop: buttons are packed first at the bottom, there is a Copy button beside each prompt, and only the boxes the shot needs are shown.
70. Say exactly where a lifting copy is: "just above the noose in Varuna's left hand". In S070 a loose "glowing copy of the noose" became a glowing figure-of-eight floating beside Agni, so it looked like Agni's.
71. A line under about 5 s (S070 is 4.7 s) shows only the first 4.7 s of the clip, which is room for one visible gift. Any second gift has to be a glow that starts at once, or it falls after the cut. In S070 the energy swirling around her only began at 4.2 s.
72. Speeding up instead of redoing: when a gift lands after the line has ended (S071 settles at about 5.5 s but its line is 4.3 s), put the needed seconds in the CSV column "Play first (s)". The builder plays that much of the clip faster (at most 1.6x) so the line ends on the settled picture. S070 = 6.5, S071 = 5.5. This costs no credits. Only redo when the clip itself is wrong.
73. Veo still adds crackling, lightning-like energy to gifts, even with calm wording (S070, S071). Played fast and ending on a calm frame, it reads as divine power and is acceptable. If a gift looks like an attack, say "a smooth soft ribbon of golden light".
74. Automatic timing: for every two- and three-picture shot, the builder compares each clip frame with the shot's saved end (or middle) picture. It finds the moment the clip reaches that picture and plays the clip up to 1.6x faster so the line ends on it. Tested on S069–S071, where it found 6.0, 5.9, 6.7 and 5.4 s, matching what we saw by eye. The builder writes EPxx_timing_report.txt and lists any shot it could not fit. One-picture shots are cut at the end of their line and are checked through review packs. "Play first (s)" stays as a manual override.
75. Three-picture shots: clip 1 ends exactly on the middle picture, and clip 2 starts from it. The builder therefore plays clip 1 whole (up to 1.6x) whenever it fits its sentence, so the join is seamless. Before this fix, cutting clip 1 early made Indra's vajra jump position at the join in S072. A short second sentence (S072: 2.7 s) can still be flagged "<--" when the giver keeps moving after the gift lands. Check the last frame, not the flag alone.
76. Veo sends a named object as a real object even when the prompt says "its glow". In S072, Airavata's bell flew into her hand and then faded as clip 1 reached the middle picture. That matches the narration ("ऐरावत हाथी का घंटा दिया"), so it is acceptable.
77. A gift that is meant to "melt into her halo" often ends the clip floating beside her instead (S073: the rosary and water pot). The next shot's start picture then inherits it from the reference picture. So the next start prompt must say what is around her: "only her halo, her ten hands and the weapons they hold; the earlier gifts have already melted into her halo as light".
78. "Armour settles over her as a soft golden shimmer" still produced a real golden breastplate (S074 end picture). Her character sheet has no armour, so the next shot's prompt must take it off ("she wears her deep red and gold saree with no breastplate"). In EP02, decide at the start whether a gift such as armour stays visible for the rest of the episode, and write it into the character description if it does.
79. Copies can rise from the wrong giver when two givers stand close together. In S074 clip 2 a flaming axe appeared above Kala, not Vishwakarma. Place givers apart in the picture, one at the far left and one in the middle, and name the giver's hand: "the axe in Vishwakarma's right hand".
80. For end and middle pictures of a many-armed figure, attach ONLY this shot's first picture, never the full character sheet. The sheet holds its weapons in a different arrangement from the start picture, and Flow mixes the two (S075: six end pictures came out with the lotus, arrow and vajra in shifting hands). Do not restate the full ten-hand list in an end prompt either. Say "every hand holding exactly the same weapon as in the start picture; only this changes: the lotus in her empty lower left hand".
81. Out of four options, pick the end picture whose hands match the start picture one by one. Check this before checking for beauty.
82. When a good picture has one wrong detail (S076: her lowest right hand empty and the vajra misplaced), do not regenerate it, because Flow keeps copying the earlier scene picture. Make an EDIT instead. Attach the good picture first and the character sheet second, and write: "Edit the first image. Keep everything exactly the same ... change only her hands so they match the second image: ..." Name each hand that changes.
83. The point where a figure is restored to her character sheet should come right after the last gift (S076). From there on, attach the full sheet and a scene picture that is already correct. Never use a scene picture whose figure is wrong.

## Freeze the characters, free the world (added 14 Oct, after the S077 master picture)
84. Every motion prompt with a main character now carries a LOCK sentence: "Maa Durga and her lion keep exactly the same pose, faces and ornaments as in the picture for the whole clip, and every one of her ten hands keeps holding exactly the same weapon in the same place; only her breathing, blinking, hair, silk and the lion's mane move." When she must act, only the acting hand is freed: "only her sword hand moves". The same applies to the king ("keeps the same face, helmet, armour and mace") and the buffalo ("same shape, horns and size").
85. Veo's freedom goes to a LIVING ATMOSPHERE sentence per place, describing light, sky, air and particles but never new figures. Peak: clouds stream past like a slow river, powder snow glitters, rays sweep through the mist. Battle by day: banners snap, dust rolls in waves, sun shafts break through. Storm: clouds churn, lightning flickers far away inside the clouds. After the battle: clouds part, sunbeams sweep, petals float down. Hall: torch shadows move on the pillars. Shrine: light breathes on stone, marigold petals drift.
86. Her actions are shown through light wherever possible, so her hands can stay locked: arcs of golden light from her sword and discus slice the missiles (S094), golden arrows of light stream from her bow (S099), and light washes over the enemy (S101).
87. The timing phrase now ends "then the figures hold steady while the light and the air around them keep moving gently", not "everything holds steady", which froze the atmosphere too. The tail now ends "no new person, creature or weapon enters", not "nothing new enters", which also blocked petals and light.
88. S077 is Maa's MASTER picture: all ten hands correct on her lion. Every later shot with Maa attaches it ("+ Maa reference: EP01_S077") in place of her face close-up. Flow copies a scene picture more strongly than the character sheet (S076), so the master picture keeps her hands right.
89. Fixing a picture: attach only that picture (no character sheet), make one change per edit, then count: 10 hands, 10 objects, one sword, nothing floating. Attaching the sheet to an edit added a second sword (S076 edits).
90. Shorts: the builder makes a 9:16 Short from any run of shots with the same timing as the episode (run_short.bat EP-folder first last name). S068–S077, the gods giving their weapons, is about 72 seconds.
91. S077 confirmed rules 84–85: with the character lock, Veo kept all ten hands steady and put its energy into a golden ring of light swirling around her, sparkles and blowing snow. Next to test is a rotating halo: "The golden halo behind her head turns slowly in a circle like a wheel of light, its rays sweeping around, while her head and crown stay perfectly still." It is added to S080, S088, S095, S117 and S132. If her head or crown starts turning with it, drop the sentence.
92. Extends drift: in S078 the second clip turned the golden ring of light into a ring of fire. Every extend prompt that carries light now says "always light and never fire or flames" (S117, S120). The builder only used the first 2.5 s of that clip, so S078 was kept.
93. Loudness: the teaser came out at -27.7 LUFS (ElevenLabs narration sits near -24, and mixing lowers it further). YouTube plays everything at about -14, so it sounded weak next to other videos. The builder now sets every finished video (episode, part run, Short, trailer) to -14 LUFS with a true peak of -1.5 dB automatically.
94. Release ladder for each episode: (1) teaser Short, one self-contained wow moment of 45-75 s (EP01: the gods giving their weapons, S068-S077); (2) trailer, the cold open that ends on its question plus a 4 s end card with the release day, in landscape and as a Short (run_trailer.bat); (3) the full episode on the festival day; (4) 4-8 Shorts from different scenes over the following weeks, each with the episode set as its Related video. Every upload is a different cut; the same file is never uploaded twice.
95. Write the cold open (प्रस्तावना) so it works as the trailer: it ends on a question. Its shots are the first thing anyone sees, so they get the Maa-reference and lock treatment first (S005, S007 upgraded on 14 Oct).
96. End cards and thumbnails: the Devanagari font has no comma or bullet, so card text uses neither; use Devanagari numerals (१८, ७). On a Short, keep text in the top half: the Shorts buttons and title cover the bottom fifth and the right edge. Crop the Gemini sparkle mark (bottom right) out of any Nano Banana picture used as a card or thumbnail.
97. Shorts and watch hours: only long-form watch time counts toward the Partner Programme's 4,000 hours; Shorts views count on their own track. A Short's job is to send viewers to the full episode (Related video link), not to earn hours itself.
98. Turning halo, tested in S080: Maa's head, crown, face and all ten hands stayed perfectly still. Veo showed the turn as a ring of golden sparkles circling her rather than spinning the halo disc itself. It is safe and looks good, so the sentence stays in.
99. In S080 the cheering devas faded into the clouds after about 4.5 seconds. The builder only used the first 4.2 s, so it did no harm, but on longer lines the crowd has to stay. Shots with devas in frame now add: "The devas stay in their places and in clear view for the whole clip; mist and clouds never hide them." (S079, S126, S127, S128.)
100. Clip sound: Veo's own sound (wind, roars, effects) is part of the show. The builder first evens out each clip's sound to the voice's level (clips range from -13 to -27 LUFS), sets it 4 dB under the voice, and lets it dip a few more dB automatically while the narrator speaks. Effects come through clearly in the pauses and stay under the words. For a clip with stray music or a stray voice, list its shot number in mute_sound.txt in the episode folder.
101. Badge: on landscape videos it now sits bottom-right, just left of the small "Veo" mark, so the top of the scene stays clear. On Shorts it sits centred above the picture, because the Shorts buttons cover the bottom right.
102. Clip sound sits just under the voice: AMBIENT_DB = -3, with gentle ducking (threshold 0.05, ratio 2). Measured on S068-S075, the clip sound lands 5-9 dB under the narration, so gifts, swords, thunder and crashing water are heard without covering the words.
103. Full-episode order: the cold open (S001-S007) comes first, because the hook must be the first thing anyone hears. The intro plays under "आप देख रहे हैं, कथा दीप।" and the title card under "आइए, आज की कथा आरंभ करते हैं।" (S008). Each chapter card shows exactly while the narrator says "अध्याय ... ।", then the shot's scene plays for the rest of its line, with no silent card time. The closing like/subscribe lines (S139-S140) play over the end screen, which stays up for 20 s for YouTube's end-screen elements.
104. One mid-video ask, not five: only the अध्याय 4 card (about 58% of the way in, just after Maa's full form) carries "कथा अच्छी लग रही है तो लाइक और सब्सक्राइब ज़रूर करें". Every chapter card asking would feel pushy in a devotional story, and the spoken ask at the end does the main work.
105. Windows: "'run_short.bat' is not recognized" means the command was typed in another folder (C:\WINDOWS\system32). Use the double-click files (EP01_make_teaser.bat, EP01_make_trailer.bat, EP01_make_full_episode.bat), or first type cd /d D:\KathaDeep\Tools.
106. S083 failure: "camera glides forward through the torchlit hall" made Veo fly the camera past pillars it invented (dark columns sweeping across half the frame, white speed streaks), then everything froze, because the timing sentence said "then the figures hold steady". The camera never travels: only push-in, pull-back, tilt or a slow pan from a fixed spot. Interiors add "no pillar, wall or object passes in front of the lens". All remaining glide/track/follow/drift moves were rewritten (S086, S091, S092, S097, S098, S100, S119, S128, S132, S134).
107. "Hold steady" is only for Maa (her hands) and for two-picture shots after they land. Every other one-picture shot now ends its timing sentence with "and the scene stays alive to the last frame: every figure in it keeps moving naturally, shifting, breathing and turning, while the light and the air keep moving." Lock a character's look (face, helmet, armour), never their pose, so they can still act. Give crowd shots a clear action: the king rises and beckons, the commanders turn and raise their weapons.
108. Clip sound is now heard, so every prompt ends "Sound: natural sound effects for the action and the place, no voice, no speech, no music." in place of "Ambient sound only".
109. A chapter-opening shot (S009, S032, S055, S083, S106) is seen only after its chapter card, for the rest of its line (about 3-4 s for S083), starting from the clip's first frame. Its action must happen in the first 3 seconds.
110. Windows: when a command is typed in C:\WINDOWS\system32, the .bat file needs its full path (D:\KathaDeep\Tools\run_short.bat ...). Without it Windows says "is not recognized". The tools zip contains a folder called Tools, so extract it to D:\KathaDeep (not into D:\KathaDeep\Tools, which would make Tools\Tools). Check that the build printed a "Loudness: ..." line; if not, the old builder ran.
111. Windows cannot rename a file from one drive to another. Akriti's temp folder is on C: (a Wondershare temp setting) and the episode is on D:, so the first build of the new Short failed at the very last step ("WinError 17"). The builder now keeps its work files inside the episode folder (a _katha_temp_ folder that is deleted at the end, even after an error) and moves the finished file with a copy-safe move. The test here put the temp folder on a separate disk, which reproduced the error before the fix.
112. Teaser now comes in both shapes from one double-click (EP01_make_teaser.bat), each ending on the "इसी नवरात्रि" card, so anyone who likes it learns that the full katha is coming.
113. Every weapon in Maa's hands needs a giver in the narration. The lotus had none until Akriti caught it. Devi Mahatmya ch. 2: the ocean gave her garlands of unfading lotuses and a beautiful lotus, so S075 now reads "और क्षीरसागर ने मोतियों का हार, दिव्य वस्त्र, आभूषण और कभी न मुरझाने वाले कमल दिए।" To redo one changed line, run 1_narrate.py EP --only N (or the EP01_redo_S075_voice.bat file). It keeps the old file in audio_old. Keep added words few, so the new line stays within 1.3 times its clip (an 8 s clip fills at most 10.4 s).
114. Shots with an extend: when the extend looks better than the end of clip 1, put the seconds of clip 1 to keep in "Play first (s)", and the whole extend plays after it. Place that cut on a pause in the narration. S090: 3.3 s of the wide charge, then the low charge; the cut lands in the pause after "और युद्ध आरंभ हो गया।". Extends can come back 7 s long, not 8.

## Timing by hand and vanishing figures (added 15 Oct, after S121-S123)
115. "Play first (s)" on a one-clip shot = the seconds of the clip that play across its narration line, set by hand. More than the line: the clip plays faster so all of it is seen (8 = the whole clip, at most 1.6x). Less than the line: only that start is used, picture and sound, slowed to fill the line (at most 1.4x; past that the last frame holds). S121: 4.8, because the asura and the buffalo fade away from 4.9 s; the start is slowed 1.36x over the 6.5 s line, so no redo was needed. S122: 8, played 1.15x so the sword rises on "तलवार उठाई" at the end of the line; 9.5 would give 1.37x with the last second held still. On extend shots it keeps its meaning from rule 114. The builder also now slows a clip that is far too short by the full 30% before holding its last frame (before, it held the whole gap).
116. In S121, Veo faded Mahishasura and his buffalo away in the last 3 seconds, as it faded the devas in S080 (rule 99). A figure that is not locked can vanish once its action is done. Every shot with a figure who must stay now says so: "[the figures] stay solid and in clear view for the whole clip; they never fade, dissolve or disappear" (added to S125 for the musicians and dancers). Leave it out only where vanishing is the story, as in S131 (अंतर्धान).

## Launch, thumbnails and ads (added 15 Oct evening)
117. Verify the channel by phone (youtube.com/verify; check at youtube.com/account_features) before EP01 goes up. Until then YouTube stops uploads at 15 minutes (EP01 is about 17) and blocks custom thumbnails. Test & compare needs advanced features, which come after phone verification plus channel history or an ID or video check.
118. Thumbnails, one look for every episode (10_make_thumbnail.py; Claude runs it, because Hindi lettering needs a text engine that Windows Pillow lacks). 3840 x 2160 JPEG under 1.9 MB (YouTube takes 2 MB from a phone, 50 MB from a computer). The hero on the right with the face lit; the opponent or a second figure on the left; the title block bottom-left; the bottom-right left empty for YouTube's running time. Title: 1-3 words (a hook question is fine: "कौन थीं वे देवी?") in Eczar ExtraBold gold with a dark outline. Above it the kicker pill: the source text (देवी माहात्म्य, वाल्मीकि रामायण, महाभारत, श्रीमद्भागवत ...) in the arc colour with the diya seal; this pill is the series signature. Arc colours: creation violet, Shiva indigo, Devi crimson, avatars teal-blue, Treta bronze, Ramayana saffron, Kuru brown, Krishna peacock teal, Mahabharata deep red, Kali Yuga iron grey, Gita gold, Upanishads sandalwood, tirthas river blue, other Puranas plum. No blood or gore (thumbnails follow the Community Guidelines). Paint out or crop the Gemini sparkle (the "erase" line). Check every thumbnail at 168 px wide: the title and one face must still read. EP01: the episode uses the face-off (Mahishasura left, Maa on her lion right, "महिषासुर वध"), the trailer uses Maa alone on the battlefield ("कौन थीं वे देवी?"), the teaser uses Shiva and Vishnu giving their weapons ("दिव्य अस्त्र").
119. Thumbnail key art from EP02 on: one Nano Banana picture made for the thumbnail (attach the characters), not a frame from a clip. Prompt shape: "Thumbnail key art, 16:9, one single scene: [HERO] large on the right half, face clearly visible and lit, [emotion]; [OPPONENT or SECOND FIGURE] on the left, face in the upper left; [setting] behind; the bottom-left third darker and simple, with no faces or weapons (the title goes there); strong contrast, rich warm colours; cinematic painterly Indian epic illustration, film grain, no text or writing anywhere in the frame." Make two (a face-off and the hero alone) so Test & compare has a pair to test.
120. Ads are added later, not built into the video. Mid-roll ads run only on videos of 8 minutes or more on a monetised channel; slots can be added to old uploads any time (YouTube Studio on a computer > Content > the video > Monetization > MANAGE AD SLOTS), and slots at natural breaks serve ads more often than disruptive ones. Each of our chapters already ends on a hook ("और वह दिन, बहुत दूर नहीं था।", "यह कौन है, जो तीनों लोकों को हिला रहा है?") and the next chapter card is a natural pause, so the builder writes EPxx_ad_breaks.txt: one slot on the first frame of each chapter card from chapter 2 on (EP01: 3:38, 6:24, 9:44, 12:31, give or take 2 s for the new S075 line). Untick "Automatic ad slots" (they are added on top of manual ones by default), so no ad lands inside a stuti, a mantra or the Devi's appearance. Four slots in 17 minutes is a judgement for a devotional audience; YouTube sets no number.
121. Teaser and trailer do different jobs, so they keep different content and length: the teaser is one self-contained wow scene (S068-S077, 72 s), the trailer is the cold open ending on its question (S001-S007, 43 s). Both end on the dated card, which now speaks its line ("माँ दुर्गा और महिषासुर की पूरी कथा, इस रविवार सुबह सात बजे, कथा दीप पर।", made with 1_narrate.py --say into cards\EP01_Trailer_Ashtami.mp3), so a viewer who is listening rather than reading still hears the date.

## Launch day moved (added 17 Oct)
122. EP01 went out a day early, on Sat 17 Oct as a 7 PM premiere. With no subscribers yet, promos posted before a launch reach almost nobody, so the teaser and trailer became Shorts released after it, each with EP01 as its Related video: the weapons Short the same evening, the opening-question Short on Durga Ashtami (Sun 18 Oct), the slaying Short on Dussehra (Tue 20 Oct). Their end card says "पूरी कथा अब देखिए" instead of a date (EP01_Card_Now, with its spoken line), so it never goes out of date. The landscape teaser and trailer were not uploaded: on a channel with one episode they would only repeat its footage. S139 and S140 need no clips: their lines play over the end screen picture (STEP 1 says END SCREEN CARD). Chapter names now come from the card lines ("अध्याय 1: महिषासुर का वरदान").

## Added for EP02 (18 Oct)
123. Check every fact and quotation against its source before recording: the sarga for Valmiki (valmikiramayan.net), the exact doha or chaupai for Tulsidas. What comes from tradition rather than the named text is said as tradition: EP02 calls the Diwali lamps लोक मान्यता, because Valmiki never mentions them. Where the text is silent (where Vibhishana was consecrated), the narration leaves it out.
124. Estimate each narration line before recording: seconds ≈ 0.092 × letters + 0.154 × words + 0.398 × punctuation marks − 0.85 (fitted on EP01's 137 lines, ±0.7 s). Keep every line under about 9.6 s, so it fits one 8-second clip without an extend.
125. A disguise or change of form is a two-picture shot: the start picture shows the old form whole, the end picture the new one in the same place. The end picture attaches this shot's start picture plus the NEW form's sheet, never the old one (EP02: Hanuman to brahmin S059, brahmin to Hanuman S066, Rama forest to king S102, the crown S107, the necklace S112).
126. The shot list now spells out the end picture in "Attach in Flow" ("END picture: ..."). The helper shows it as the END PICTURE line instead of guessing.
127. A place's living-atmosphere sentence names only light, air, sky, water, leaves and particles, never objects that may be out of frame. In the first EP02 draft, the Nandigram umbrella sat in the place sentence and would have appeared in the gate shot.
128. Flying vehicles glide "carried on soft white clouds", "smoothly and silently"; lamps have "small steady flames". No wings, engines, fire or blaze words.
129. Attach at most about four things. Face close-ups go to the two main figures of a medium shot or close-up only. Busy court shots attach the scene picture first, because it already carries the seated figures.
130. Unnamed brothers and crowds get a skin colour that cannot be mistaken for the hero's: Bharata is warm wheat-brown, never blue.

## Added for EP03 (18 Oct)
131. A description must never contradict the scene. When a hand does something its sheet does not show (Vishnu's lower left hand on Vasuki's neck, Lakshmi's lower hands holding the lotus garland, her hand on Vishnu's chest), the shot uses its own form of the character (vishnu_h, lakshmi_g, lakshmi_c) with that hand written in, and its own lock. The sheet stays the same; only the words change.
132. A change of hands is not a change of costume: when the old and new form share one sheet (Lakshmi before and after placing the garland, S076), the END picture attaches the same characters, not a "new form".
133. When the light itself changes inside a line (the garden withering S023, the sky clearing after Shiva drinks the poison S051), the END picture gets its own Light line.
134. Crowds running at the camera in an action shot run "until they fill the frame", never "past the lens", so the subject is still in the frame at the end; their guard sentence is the figures version, not "stays in its places".
135. Indra holds the vajra in his right hand on his sheet: whenever his palms are pressed together, the prompt lays the vajra down beside him; when his right hand is busy, it moves to his left hand.
136. A story told in two books (Vishnu Purana and Srimad Bhagavatam) follows one order and names its book at each quoted line; where they differ (who held Vasuki's head first, the order of Lakshmi and Dhanvantari), the narration follows the Bhagavatam and says so.


## Added after the first VFX A/B clips (EP02 S001, 19 Oct)
137. The motion prompt never changes the optics. The S001 VFX prompt asked for "a 50 mm lens with shallow depth of field ... soft bokeh" on a picture made with deep focus; instead of moving the camera, Veo cross-dissolved from 1.4 to 2.2 s (two faces at once) into a re-rendered close-up with that look. The lens look now goes into the PICTURE prompt (STEP 1 and 1b): close-up "85 mm portrait lens, shallow depth of field, the background in soft bokeh", medium "50 mm lens, gentle depth of field", wide "wide-angle lens, deep focus". The motion prompt says "the same lens and depth of field as the picture". A deliberate rack focus (S018, S123) is the only exception, and it is tested before it is used. (Learnt from one clip; revise if the next tests disagree.)
138. Pressed palms are locked, not only described. In the S001 EP01-grammar clip, "his palms stay pressed together" in the action did not hold: his hands opened onto his knees at 2.5 s. Wherever the picture has pressed palms and the action does not part them, the lock now ends "X's palms stay pressed together for the whole clip."
139. Eyes drift to pale grey-blue in firelit close-ups (both S001 clips). Every human figure's picture description names dark brown eyes, and every look lock keeps "the same face, dark brown eyes".
140. start_at.txt in the episode folder skips a spoiled opening: the line "EP02_S001 2.2" makes the builder start that clip 2.2 s in, so the dissolve never shows. 8 s minus 2.2 s leaves 5.8 s, enough for a line of about 7.5 s (slowed at most 30%). Delete the line when that clip is replaced.
141. The VFX camera grammar is the production default from EP02 S002 on: the camera move first, as its own sentence, named (dolly-in, crane up, arc, tilt, snap zoom, aerial tracking), with its speed, start and end; a true dolly for one to three figures outdoors; a zoom from a fixed spot for interiors and crowds (rules 57 and 106); every VFX prompt keeps the EP01 prompt beside it as the Fallback. S001 showed that the richer look came from the lens and light, not yet from the camera sentence: the A/B tests on S013 and S014 decide the camera part.


## Added after the review of every EP02 take from S001 to S021 (19 Oct)
142. The builder plays only as much of a take as its line is long (S007: the first 2.5 s of 8). A take is judged on that window, with its sound. What happens after it never reaches the episode (the rishis and the burning throne at the end of S007's Omni takes); what happens inside it decides. start_at.txt can start a take later; "Play first (s)" keeps only its start.
143. Nothing made of water or dust drifts "past the lens". "Droplets of fine sea spray" made white splashes at the frame edge and glitter over faces (S012 Omni, S013 both takes, S015 both takes); "fine dust" made a dust trail on a road that had to stay empty (S006 Fast and B). From S022 the camp, rain, battle and gate scenes say "nothing passes in front of the lens". Blossoms, petals, leaves, incense smoke and warm motes at night stay: they read as part of the place (S014, S016-S020, S008).
144. Gemini Omni Flash (12 credits) is the model for emotional close-ups and big reveals. In the tests it kept faces closest to the picture, gave the best tears (S007), the cleanest reveals (S006, S010) and a usable snap zoom (S021), with quiet natural sound. Its faults: people added in the background (S007 from 1.6 s, one of them seated on the paduka throne), the place swapped for another (S007, S018), cross-dissolves to a new view, through two faces at once in a close-up (S018 at 1.4-2.0 s; S006 at 3.4 s over a landscape, which passes), and fire nobody asked for (S007 after 3 s). From S022 the eleven emotional close-ups are made on Omni and judged only on the seconds their line uses; a take with any of these faults inside that window is made again on Lite.
145. Veo 3.1 Fast is not worth 20 credits: none of its four test takes won. It put a dust trail on the "empty" road and cheering under an anxious line (S006), warped the frame edge, streamed tears and changed Bharata's face inside a 2.5 s line (S007), turned the lamp-lit Ayodhya into a city of white electric lights (S008, wrong for the age), and only matched Omni on S010.
146. Takes speak even when told "no voice, no speech". A speech detector (Silero VAD) found voices in three takes: S007 main (bursts for 5.6 s; you heard a foreign language), S013 B (1.5-2.8 s), S018 main (3.7-4.7 s). Every take's sound is checked in review; a kept take with a voice goes into mute_sound.txt (S013).
147. Lite faces drift in the second half of a take: Lakshmana became another man after 5 s (S014 main), glitter covered Vibhishana's face (S013 main), Sita's face filled out (S018 B, kept: it stays recognisable). Omni held faces best (S007).
148. A test take must start from the same picture as the main take. S021's B take started from the old S021 picture, so its pose jumps from the end of S020. When a picture is replaced, the takes made from the old one are dropped.
149. Asking a group to "step back in fear" made the rakshasis advance on Hanuman in both S020 takes; the one kept has them raising their hands. For a group that must stay back, say where it stays: "they stay where they are under the trees, cowering". (Seen in one shot; revise if the next try disagrees.)
150. A prompt that Flow refuses twice goes straight to the Fallback. S017's VFX prompt was refused more than 15 times and the Fallback worked at once. Note Flow's refusal message when it happens: it says what to change. Rule 139 holds: S001's VFX take, made before it, has pale grey eyes in its close-up, so S001 is made again.


## Added after S022 (20 Oct): the salaam and the voices
151. Reverence is shown as pranam and nothing else: both palms pressed together in front of the chest, the head bowed over them. A bare "bows his head" left the hands to Veo, and it raised one hand to the forehead with the head bowed, the salaam (adab) of Mughal-court films, which has no place in a Puranic scene: S022 (Lite, 20 Oct, 1.4-4.4 s) and four or five earlier takes you made again, the seashore shot of Hanuman before Rama among them. Every bow now says "over his joined palms" and carries the palms lock (rule 138). A figure holding something (a mace, a palm leaf, the sandals) lays it down first or holds it in both hands. A picture never has pressed palms and a busy hand at once: S025 asked for "his palms pressed together, his other hand gesturing toward Lanka".
152. When a gesture is the point of the shot and the start picture does not show it, the shot becomes a two-picture shot whose end picture shows it. S022: the start picture you made stays; the end picture has Hanuman's mace on the grass and his palms joined, so the clip cannot end anywhere else.
153. No figure speaks in a motion prompt. "Speaks her words of mercy" (S023), "asks his question" (S046), "tells the story" (S067), "chant" (S106) and "cheer" (S031, S113) asked Veo for voices while the tail said "no voice, lips closed". The narration speaks; the figures listen, smile, gesture and react. Fixed in fifteen shots from S023 on; a picture made from the old words is remade only if a mouth is open.
154. From S022 the sound line names the place's own sounds, e.g. in the grove: "Sound: only natural sounds: birdsong and leaves rustling in a light breeze, and the sounds of the action itself; no voices, no speech, no singing, no music." Every place has its own (PLACE_SOUND in cast.py). Veo fills a soundtrack it is not given with what it expects, often a voice; naming the sounds gives it something else to fill it with. Not yet tested: rule 155 catches what gets through.
155. The builder checks every clip's own sound for a voice over the seconds the clip plays, with Silero VAD (the detector of rule 146). On the 58 takes of 19 and 20 Oct it found exactly the four with voices (S007, S013 B, S018, S022) and nothing in the other 54. A clip with a voice plays with the narration only and is listed in EPxx_voice_check.txt; keep_sound.txt keeps a clip's sound anyway; mute_sound.txt works as before. EP02_check_voices.bat shows them before a build. S022's take of 20 Oct: babble at 1.7-2.7, 3.9-4.5 and 6.6-7.5 s, no real words (speech recognition found none). Needs install_voice_check.bat once (onnxruntime and numpy); without it the builder works as before.
156. Omni can move the camera the wrong way and rebuild the place around the figure. S023 (Omni, 20 Oct) was asked for a very slow push-in; it pulled back instead: Sita's face went from full size to half between 1.0 and 4.0 s and back to 85% by 7.75 s, while the grove behind her turned into another, open forest (likeness to the first frame 0.13 by 2 s). The line is 6.5 s, so all of it was inside what plays: made again on Lite (rule 144). Its sound had no voice. Its picture also drifted from S022: jasmine in the braid, a wide red border, a fuller face; a close-up picture attaches the scene picture (S018) as the shot list says.


## Working in batches (20 Oct, night)
157. Flow's waits are its own (the four pictures, the clip, the 1080p download); nothing free makes them shorter, so the time is saved by not waiting for them: work in three passes, not shot by shot. Pictures first (Account 2, which holds the character sheets): send the next prompt while the last one is still generating, then pick and download them together. A picture made with another shot's picture (the same place) waits for that one, and only for that one: of the 100 EP02 pictures from S024, 35 need the shot just before, 35 an older picture still to make (S029, S033 and S054 are each the scene picture of five shots), 6 one already made and 24 none. Thirty can start at once and the longest chain is nine pictures (S072 to S086). Pick and save each set of four as soon as it is ready, so the next picture of its chain joins the list; clips never wait for another shot. Clips second (any account; Lite first, then Omni, so the model changes once). Keep and download last, judging only the seconds that play (the helper shows them for every shot). Batch routine: BATCH_ROUTINE_20OCT.txt.
158. The helper tells a downloaded clip's shot by its first frame, which is the picture it was made from. On the 42 EP02 takes of 19 Oct, 41 matched their own picture best; the miss was a VFX test take made from a different picture. The real S023 Omni take of 20 Oct (1080p) matched its picture at 100% and the next shot at 85%. Near-twin pictures (the grove, S016/S017/S019) come within a few points of each other, so only a clear match (85% or more, 3 points ahead) is saved in one go; anything else shows both pictures side by side for you to decide. A clip that does not start on the saved picture (the picture was made again after it), or a REDO shot's clip older than its new pictures (S022), goes back on the list. The helper never touches Flow: the Chrome Web Store's "Flow automation" extensions are the bots our rule forbids.


## Added after S022 and S023 (21 Oct): hands and sound
159. Every motion prompt names the sounds of its own moment, taken from the picture's action and the narration line: the mace settling on the grass (S022), the vimana's bells and the rush of its lift (S034), a conch as the crown is placed (S107). A place's general sound line is only the fallback. Never name a human voice: no cheering, chanting, singing, sobbing or crowd murmur, even where the line describes them (S080 "जय श्रीराम!" becomes petals, conches and clapping). Where the line itself says instruments play (S074, S100), they are named and only a background score is forbidden.
160. The builder now silences a voice in a clip's own sound only where it is, when it fills at most 40% of the seconds that play; the clip's footsteps, wind and bells stay. Above 40% the clip plays with the narration only, as before. S022's 21 Oct 03:07 take: babble at 2.5-8.0 s, narration only. S013 B: 1.5-2.8 s, only those seconds silenced.
161. A gesture held for a whole clip looks frozen: in S022's 03:07 take Sita's palm stays raised for all 8 s. A gesture is made, then released ("raises her right hand in blessing, holds it a moment, then lowers it to her lap", S024), or the hands are given a place for the whole clip ("both hands stay on the handle of his mace", S022). Hands that hold something cannot make a salaam (rule 151).
162. A close-up whose prompt says nothing about the hands gets a gesture from Veo: S023 on Lite raised Sita's hand at 2.5-6.5 s. A close-up either frames the hands out or names where they rest. S023 kept the Omni take made with the Fallback prompt (21 Oct 03:31): clean, calm, no voice.

## Added for EP03 on the 21 Oct grammar (21 Oct)
163. The light sentence of a motion prompt is the shot's own Light line, not one light per place. EP03's forest is warm morning light when Durvasa meets the Vidyadhari and cold grey light from the moment the garland hits the dust (S018-S022); one light for "forest" would contradict half the pictures. Key shots get a fuller version of their own light (LIGHT_OVERRIDE), never a new one (rule 16).
164. An appearance or a change of form gets its own guard sentence. "Every figure stays solid... never fades or disappears" contradicts Vishnu changing into Kurma (S041), and says nothing about the one who appears (Vishnu S029, Lakshmi S064, Dhanvantari S080). Those shots say who may change and that the one who appears stays solid once there.
165. When a place turns hostile inside the story, it gets its own atmosphere sentence: the curse scenes are "forest_cold" (a cold wind shakes the branches, dry leaves swirl, low grey clouds), so "sunlight moves through the branches" never plays under "the forest light turning cold and grey".
166. Dramatic narration keeps every line under about 9.2 s by the estimate (rule 113's 9.6 s, with room for slower acted delivery); the voice test measures the real pace before the narration is bought. A dramatic touch that is not an event is the narrator's (a simile, a remark); every event is checked against the text: Durvasa put the garland on his head "as one frantic" (VP 1.9, Wilson), so the line does not say "with respect"; the asuras were "agitated by ambition", so they are greedy (लालच), not "waiting for this moment".

## 22 Oct 2026: the beat grammar and the realistic look (EP02 and EP03 realism tests)
167. The action is written as timed beats, [00:00-00:03] ..., one beat per sentence of the narration, so what is seen changes when the words change (Google's Veo 3.1 guide times actions this way). A closing hold beat runs to 8 s when the line is shorter.
168. Beat times come from the line's real length: a line longer than 8 s plays the clip slowed, so its beats are squeezed into the clip's 8 s; a line that needs two clips times the first clip at its own speed.
169. A chapter title is spoken over a still, breathing scene; the action starts with the story sentence after it (S051 EP02: the leap comes on "हनुमान जी पवन वेग से उड़ चले", not on "अध्याय तीन").
170. The picture is the first moment of the line, never its climax: a picture that already shows the peak leaves the clip nothing to do but sway (EP03 S018 Durvasa still and cold, then fury; EP03 S036 Vishnu a step from the serpent, then he takes hold; EP02 S062 disbelief, then joy).
171. Constraints are said once and positively ("only the figures already in the picture, each staying solid ..."), not as five never/no sentences; camera, lens and light, locks, sound and "lips closed" stay.
172. Realistic look: nothing drifts past the lens. "Motes of light past the lens" became big glowing orbs over the ghats (S098, both models); "blossoms past the lens" became large flowers flying into the camera (Veo, S021). Debris thrown at the lens by an action stays.
173. A camera that reveals more of the place says what may come into view: Omni's pull-back over the ghats added a modern lamp post with floodlights (S098, 6-8 s). The era sentence names oil lamps, stone, wood, cloth and gold, and bans electric lights, posts, wires, vehicles and modern buildings.
174. Props that must stay alight are locked: Veo let Bharata's sacred fire die out at 3 s (S002); the camera also stops before the fire leaves the frame (Omni pushed past it).
175. Gestures are lifted, never swung, and nobody is struck: "swings toward the rakshasis" became a blow (Veo, S021). Groups get a lock of their own: Veo's rakshasis turned into dark hairy creatures by 6 s.
176. Model, realistic look: one-picture shots with named characters on Gemini Omni Flash (it held every face, all four of Vishnu's arms and his discus, conch, mace and lotus in the tests); places, crowds and two-picture shots on Veo 3.1 Lite (more life in crowds). Omni's own sparkle mark sits inside the part of the frame the builder keeps.
177. The ocean of milk is milk: realistic pictures turned it into a blue-green sea, so every क्षीरसागर picture says "opaque creamy white water ... never blue or green". In the churning, who hauls when is written into every beat (the asuras haul while the devas' end runs forward, then the reverse), and Vasuki stays coiled round an upright mountain with both teams in view: Omni lost the coil and added torches, Veo hid the scene behind a giant splash (S004).
178. What a hand holds stays in that hand: Durvasa's staff jumped from his left hand to his right at 3 s (EP03 S003, realistic). Every prompt whose locks name a held object (staff, mace, bow, vajra, discus, conch, garland, pot, sandals, lamp ...) says "Every object stays in the same hand as in the picture". The same clip dropped the cursing hand because the picture already showed the curse at its height (rule 170): S003 and S020 now start with the arm at his side or pointing at the garland, and the curse comes on its words.
179. Leaves belong to their trees: "leaves stir in the dark" put green leaves floating in front of Bharata's face (EP02 S002, 5.5-6.5 s); it now reads "the leaves on the trees behind stir in the dark".
180. Gemini Omni Flash makes clips of up to 10 s (EP03 S001 was made at 10 s). The builder plays any length and slows a clip up to 1.30x, so a 10 s clip covers a line of up to 13 s: the long lines (EP03 S001 at 11.0 s, S053 at 10.6 s) need no second clip when made at 10 s.
181. Hands are never named left or right in a motion prompt. A held object stays "in the same hand as in the picture" and a gesture uses "his free hand". The scene text of EP03 S003 said "staff in his left hand" while Durvasa's sheet holds it in his right; the picture followed the sheet, and the clip moved the staff to the other hand at 2.0-2.5 s to obey the prompt (two staffs at 2.2 s). Picture prompts may name a side, but it must agree with the character's sheet.
182. A raised open palm facing forward is a blessing (abhaya, आशीर्वाद) to an Indian viewer, whatever the prompt calls it. "Raises his open right hand high in the curse" came out as a blessing (EP03 S003, second take). A curse is a pointed finger; anger may also jab the staff (S019).
183. Joined palms take both hands. Whatever the character carries rests beside him (Hanuman's mace on the ground) or leans on his shoulder (Durvasa's staff), and the prompt says where. "Palms pressed together, his mace on his shoulder" cannot be drawn (EP02 S059, S066 before 22 Oct).
184. Beat 1 describes the picture itself. EP03 S005's picture already had the poison column and the fleeing teams while beat 1 said "they keep hauling": the clip took the smoke away, then brought it back with explosions. Every one-picture shot was audited against this on 22 Oct.
185. Every figure a beat names is in the picture: "glaring at Lord Vishnu" with no Vishnu (S037) or "the asuras rush in" with no asuras (S038) brings in new people or leaves the action undone.
186. The locks describe what the picture shows: S038's picture had all four of Vishnu's hands full (discus, conch, mace, lotus) while the beat had him let go of the serpent's neck.
187. Night over lamp-lit Ayodhya: the camera pushes in, it never pulls back. Both pull-backs (the S098 test on Omni, S008 on Veo) brought in white electric lights at the edge, though the era sentence was in the prompt. S008, S098, S101 and S121 now push in.
188. A high view with nothing near the camera gets no "near and far layers" sentence: with no real foreground the model invents one, most likely the big floating light orbs of EP02 S008. Its depth sentence now asks for clear, empty air between the camera and the city.
189. No incense in the air unless the picture has incense: "a thin thread of incense smoke rises" made Omni plant a new incense stick in the foreground of EP02 S007 at 2.6 s. The same goes for the Fallback prompts, which now also follow rule 172 (nothing drifts past the lens).
190. Indian iconography: a wife sits or stands at her husband's LEFT, the right of the picture (वामांगी): Sita by Rama on the throne, Parvati by Shiva, Lakshmi beside Vishnu (EP03 S077 had Lakshmi on his right). It does not apply when they face each other.
191. Every shot carries a "Check before keeping" column: the minute details to look at in its picture and clip (count, hands, sides, era, the start state, what must happen on its words), with the scripture source where a detail comes from the text. The studio helper shows it in red; Tools\MINUTE_CHECKS.txt is the general list.
192. A gesture the picture already shows is held in beat 1 and, unless the line needs it, ends inside that window: "Shri Rama keeps his hand pointing toward Lanka, then lowers it to his side". Restating it as a new action ("Sita raises her right hand in blessing" over a picture where it is already raised) made Omni lower the hand and raise it again (EP02 S019, two blessings); a gesture with no end ran for the whole clip (EP02 S015, Rama pointing for all 8 s). Pictures whose gesture belongs in the clip now start before it (EP02 S031, S035, S047, S070, S111; EP03 S033).
193. A gesture that should happen once says "once" ("nods once, slowly", "bows his head once"), and the next beat says the state after it ("with Rama's hand now at his side ...").
194. Every prompt whose beats hold a gesture also says: "Each gesture happens once, inside its own time window, and is finished by the end of it; nobody repeats a gesture." It is not added where repetition is the action (churning, walking, flying).
195. The camera starts where the picture is. "Slow tilt down from the treetops to the path" over a picture taken at the path made the camera rise to the treetops first and come back down (EP03 S009). A move that starts somewhere else needs a picture taken from there (S009 now starts high among the treetops and cranes down to the path); a "low camera" needs a picture taken low (EP02 S051; EP03 S025, S034, S047, S082).
196. A gesture the picture already shows is never asked for again in other words. "Durvasa's open hand moves slowly closer" over a picture where the hand already reached made Omni pull it back and reach again (EP03 S012). The same holds for joined palms: a picture with palms pressed together never gets "presses his palms together" (EP02 S039, EP03 S028 and S049 were fixed before they were made). Either the picture has the hands at rest and the gesture happens once in the clip, or the beat holds it.
197. The action the narration names happens in the beat window where it is said. EP03 S015's toss sat in [00:00-00:04] while "उछाल दी" is heard at 5.5-7.4 s, so Indra had caught the garland before the word. Every later line of EP02 and EP03 was checked clause by clause against the real narration (its pauses) on 22 Oct; eleven had their beats reordered or re-timed (EP02 S034 S058 S071 S073 S084 S088 S089 S100 S108 S113, EP03 S057).
198. Across a cut with the same framing, the end of one shot is the start of the next: the same hand, the same prop, the same colours. EP03 S015 to S016 broke this: the vajra moved to Indra's other hand and the white garland gained orange flowers. Amended 23 Oct: chain through the END PICTURE of the shot before when it has one (a two-picture shot's clip lands on it). A clip's last frame carries Google's sparkle mark and the next clip draws it again beside its own: all four EP03 S016 takes made from S015's last frame had two or three big sparkles at the bottom right. When the shot before has no end picture, Tools\last_frame.bat saves its last frame; attach that to Nano Banana with the next picture prompt and make a fresh picture (free). Never attach a clip frame itself as a start picture.
199. A cut inside a clip, or a gesture done twice at its start, is skipped for free with a start offset (start_at.txt): EP02 S023 (a cut at 0.77 s), EP02 S019 (the blessing raised twice in its first 1.6 s), EP03 S012 (the hand reached, pulled back, reached again). "max=1.45" on that line lets the shorter rest play up to 1.45x slower, so it fills the line without a frozen end.
200. The narration is always on top of the clip's own sound. Until 23 Oct the builder kept the clip's sound 3 dB under the narration's level with a gentle 2:1 dip, and measured on EP03 S001-S004 it rose up to 8 dB ABOVE the voice in short moments (wind, music-like ambience), which is what the user heard as the narration dropping. Now: 8 dB under the narration's level, a 4:1 dip while she speaks, and sudden roars and gusts held down; on the same shots the clip's sound sits 21-26 dB under the voice while she speaks and its loudest moment is 6 dB under the voice. Nothing has to be remade: every build uses it.
201. EP02 S036 (the bridge): a 'bridge of rocks' prompt gives a modern breakwater or a natural sandbar. Describe how it was built at the time and how it sits: boulders, whole trees and vine ropes laid days ago, floating on deep water, no road or paving (Valmiki Yuddha 22: trees and rocks, kept straight with cords, the ocean holds it up; Ramcharitmanas Lanka 3: 'बूड़हिं आनहि बोरहिं जेई। भए उपल बोहित सम तेई॥'). A flying object that should move across a big view is filmed with the camera flying behind it, so it stays in frame while the ground slides (Veo kept the Pushpaka still under 'the camera turns from a fixed point'). Never describe hanging details (bells, swans) in the motion prompt: Veo grew them hanging under the Pushpaka.

## 24 Oct 2026: chapter openings, the lens, and the look
202. A chapter-opening shot (its line starts "अध्याय ...") is seen only after its chapter card: the builder shows the card while the narrator says the title, then starts the clip from its FIRST frame on the story sentence (rule 109). The 22 Oct beat grammar (rule 169) timed these clips as if the scene played under the title, so the action sat at 3-5 s of a clip of which only the first 2.6-5.6 s are seen (EP02 S051's leap at 4 s, S094's sunset at 5 s, EP03 S045's dark stain at 4 s). Unmade chapter shots now hold the picture for 1 s and do the action from 1 s to the end of the story sentence; their Action column says how many seconds are seen. Chapter shots already made get a free start offset of about the card's length (EP03 S009 got 3.0 s by eye on 22 Oct; the estimate is 3.4 s). Rule 169 stands only for a chapter line played without a card.
203. Nothing made of water, cloud or petals flies "past the lens" (rules 143, 172), also inside the camera sentence or a beat, not only in Depth: EP02 S052's clouds, S080's petals and EP03 S082's spray were still written that way. Clouds stay below and behind a flying figure, petals rise and fall over the crowd, and only dry debris thrown by an action (dust, grit, sand) may fly at the camera.
204. Look switches in the builder, off unless look.txt (or KATHA_LOOK) says so. 'smooth': a clip slowed or sped up to fit its line has its frames blended at the new speed instead of repeated or dropped. Measured on a test pan stretched 1.20x (EP02 S116's stretch): the old way repeats 38 of 230 frames, one in six, a hitch about four times a second; 'smooth' repeats none. 36 of EP02's 122 clip shots and 50 of EP03's 94 are stretched by up to 20% (more with a start offset and max=). 'film': one gentle grade on story shots only (soft S-curve, cool shadows, warm highlights), detail restored after the scale to 1080p (cas 0.3) and fine moving grain; taste, decided by the A/B (EP02_look_test.bat), not by measurement. With both off the builder's output is identical to the 23 Oct builder (checked frame by frame).

## 24 Oct 2026: the review of the EP02 S001-S055 and EP03 S001-S027 previews
205. A picture that shows a PLACE from far away with the Pushpaka small in its sky is filmed as the place: a fixed camera easing in toward it while the small Pushpaka glides across the sky. "Aerial tracking at the same distance from the Pushpaka" over such a picture made Veo cut at 1.25-1.29 s to a close view (EP02 S038: another place with waterfalls and arched bridges and a different Pushpaka with two swan heads and a domed pavilion; S040: a bare river, the leaf hut gone while the line names it), and "thin clouds stream past the lens" rolled cloud puffs over the view (S042). Your call, 24 Oct: S038 and S042 are kept as fantasy views; S040 is fixed in the edit (rule 210).
206. The Pushpaka keeps one design: a golden temple-palace on a swan-shaped hull, a swan head at the prow and carved wings FOLDED along its sides (S029-S035, made with the S029 picture attached). All four aerial pictures made without it (S036, S038, S040, S042) spread those wings wide like a flying bird, although the prompts said "no wings". Your call, 24 Oct: in flight its wings may spread (S036, S038, S040, S042 kept as a fantasy flight). Every shot showing the Pushpaka still attaches the master picture (EP02_S029 end picture) with +, for its shape and gold.
207. Omni cuts or dissolves when a beat needs a view the picture does not have: S032 (the kings "reach the top of the stairway" in a picture taken from behind and below: a new angle at 3.7 s), S045 (a closer reverse angle at 3.4 s; kept, it reads as an edit), S055 (the background dissolved to another place at 1.7-2.4 s while the face stayed). Beats keep the picture's own view; crowd shots go to Veo 3.1 Lite as the model policy says. Your call, 24 Oct: S032 kept as made. Counted on EP02 S032-S055 (by the Model column): a cut or dissolve inside the played seconds in 3 of 17 Omni takes (S032, S045, S055; plus a cloud wipe in S052, kept) and 2 of 7 Lite takes (S038, S040, both the aerial grammar of rule 205).
208. The voice check must be installed on the PC that builds (install_voice_check.bat): both previews ran "Voice check off", and Silero found voice-like bursts inside the played seconds of EP02 S032 (5.7-6.0 s), S041 (7.2-8.0 s) and S048 (3.6-4.1 s).
209. Rule 202 confirmed on real clips: EP02 S051 showed only the crouch under "हनुमान जी पवन वेग से उड़ चले" (the leap was at 4.2 s; the card took 3.7 s of the line); a start offset of 3.0 s puts the leap on the words. EP03 S026 needed none: its bow came 2.3 s into the clip, which is on "ब्रह्मा जी की शरण में पहुँचे". A chapter shot is judged on the seconds after the card, from the clip's first frame.
210. edit.txt (24 Oct): which seconds of a take to use and how to fill its line, one line per shot, tied to that take by bytes=. "use=A-B" plays only that part, slowed (frames blended, up to 2.0x) or sped up (up to 1.6x) to fit the line; "fill=pingpong" plays it forward then backward, for a part with no clear direction of motion (never over tears, smoke, water or walking: they would run backward); "then=picture:X,Y" follows it with a cut to the take's first frame pushing in slowly toward that point for the rest of the line. A shot with an edit.txt line ignores start_at.txt and "Play first (s)". First uses (EP02, 24 Oct): S040 (the river part, then a cut to the leaf hut on 'वही पर्णकुटी'), S058 (from 3.5 s, slowed 1.8x: before it the rosary looked broken), S062 and S066 (the whole take, faster), S065 (0-4.5 s forward and back: the background vanished after 4.5 s). Measured on the real S040 take: the cut falls at 3.79 s, in the pause before 'वही पर्णकुटी'; the push-in moves 0-1 px per frame, one way only; the sparkle mark stays in frame. Without edit.txt the builder's output is identical to the 23 Oct builder (checked frame by frame).
211. EP02 S028 on Veo 3.1 Quality (25 Oct, your call): a hero object's first appearance. Two free pictures, the end an EDIT of the start, the design reference attached to both; ONE output (Quality costs 100 credits per output); the camera locked off; the object travels side-on with its head leading in the screen direction of the next shot (S029: swan head to the left); in flight its wings spread, on landing they fold (the cut between S028 and S029 covers it). No hanging details in the motion prompt (rule 201; it also took the bells out of S089's sound). Quality is unproven against Lite in this project: if its first take fails, run the same two pictures on Lite (10).
212. A motion prompt's light and "alive" sentences must match its picture. EP02 S095's picture had been changed to the dark city with no lamp, but its motion prompt kept "the small steady flame lighting the scene softly" and "the small flame sways gently" from the lamp shot it replaced: all three takes (30 credits) grew flames after about 1.5 s. Checked 26 Oct: no other EP02 or EP03 shot has a flame in its motion prompt without one in its picture.
213. edit.txt, 26 Oct: "fill=pingpong" repeats forward and backward as often as the line needs (each pass at most 1.3x slower, or at most slow=); with more than two passes the take's own sound plays straight through instead of repeating the short part's sound. "slow=X" lets one line slow up to X (2.6 at most): EP02 S104 plays 0-3.15 s about 2.5x slower, because a walk must never play backward (rule 210). "open=T:F" holds a moment at the start longer: the first T s play F times slower and the rest of the part fits what is left (EP02 S109: Sita's look at Rama held 1.8 s). Checked on test takes: the old recipes give the same frames and sound as the 24 Oct builder; the joins of open= show no jump.
214. silence.txt (26 Oct): seconds of a take's own sound to silence, tied to the take by bytes=, applied before anything else is done with the take. Claude writes it from the clip sounds in the final pack (EP02_FINAL_26Oct.bat packs every clip's own sound), with the same Silero check, for a PC where the voice check cannot run. mute_sound.txt stays the quick way to play a shot with the narration only.
215. Shorts and Instagram parts (26 Oct). Instagram stops showing a reel to non-followers past 3 minutes (third-party analysis, inro.social, July 2026; unverified on our account), so a part stays under 3:00: EP02 goes to Instagram as seven parts, one per chapter (0:43-2:38 with the end card), two a day. A part that opens on a chapter line is built with --with-intro, so its chapter card shows under "अध्याय ..." and the opening clip keeps the timing it has in the episode (without the card, EP02 S031's invitation and S051's leap would come 2-3 s before their words). The 9:16 picture now starts with setsar=1: a part opening on a still card carried a pixel shape of 5120:5121, and the end card could not be joined to it (tested). A Short must not open on a pronoun with no name: the Pariksha Short starts at S045, not S046 ("उन्होंने मुनि को प्रणाम किया").
216. Divine effects (27 Oct, your reference video). A god's appearance, transformation or act of power gets big film VFX in the same photoreal look: a light burst, spiral or column that reveals the god; broad volumetric god-rays; a huge halo or mandala of pure light behind the head; fine particles of light that spiral and settle around the god; vortices in sea and sky; energy that flows from hands into others (Lakshmi's grace, Vishnu's help, Shiva taking the poison). Two limits stay: no letters, symbols or writing anywhere (AI Devanagari comes out garbled, so a mantra ring becomes pure light and geometry), and nothing flies toward the lens (rule 203). The picture shows the before (a glowing spiral, a column of light) and the end picture the after (the god with the halo); the motion prompt times the burst on the narration's words. First used on EP03 S029-S085 (25 shots).
217. Speaking (27 Oct, your point). A character whose words the narrator quotes speaks: "Only X speaks: lips moving naturally and calmly as in real speech, the words unheard; everyone else keeps their lips relaxed and closed." The narrator tells the words; any voice Veo adds is removed by silence.txt. Every other shot says "Lips relaxed and natural; nobody talks." instead of "Lips closed.", which made faces look clamped in close-ups. (Corrected 27 Oct evening: the narrator is Aakash Aryan, a MALE voice, as always. A male character's lips may follow the narration, rule 218; a female character's lips follow only a female voice, rule 221.)
218. Lip-sync test (27 Oct, corrected the same evening). Gemini Omni Flash is reported to take an audio file as input (wavespeed.ai, 20 May 2026; unverified in Flow). The narrator is Aakash Aryan, a male voice, so only a MALE character's lips follow the narration: Tools\make_lipsync_audio.py makes the line with the narrator's own sentence silenced (EP03 S087, Indra: "बोले, आपके बिना तीनों लोक, नष्ट होने को थे।"); attached in Flow with the picture, his lips could follow the real narration, and the shot goes in mute_sound.txt because the clip would carry the same words. A FEMALE character's lips never follow the male narrator (the first version of this rule put the test on Lakshmi, S088: withdrawn); her words go to a female voice first (rule 221), which writes her own lip-sync file. Only for lines of 8 s or less (a longer line is slowed and the lips drift).
219. Instagram parts (27 Oct). 45-60 s parts reach the most viewers (third-party analyses, July 2026; Gemini's summary agrees); EP02 goes out as 17 parts of 39-57 s, two a day. Each part ends on a question the next part answers, at the end of a sentence; each opens on a line that names who it is about (instead of replaying the last 2 s, which would cut a spoken sentence). On screen: the series badge "श्रीराम की अयोध्या वापसी · भाग N / 17" at the top for the whole part, and over the last 3 s the question and "जानिए भाग N+1 में" below the picture (never "tomorrow", so it stays true). No spoken chapter titles (--skip-chapter-titles plays the clip from the story sentence, as after the card in the episode). The last part ends on the watch-now card.
220. English audio track (27 Oct). Auto-dubbing is not offered on the channel, but Studio takes a dub by hand (Languages, Add language, English, Dub: Add, Publish), in "a supported audio-only file format" that is "roughly the same length as your video" (YouTube Help 13338784; formats not listed there, so the builder writes .m4a and .mp3). narrate_dub.py makes the English narration from EPxx\dub\EPxx_en.txt in the SAME ElevenLabs voice (Aakash Aryan, voice_id.txt) and setting (EPxx\narration_settings.json), on the paid Starter plan only, never buying a line twice and keeping back the credits a later episode's Hindi still needs. 3_build_episode.py --dub en builds the episode again with every English line placed in its Hindi line's seconds (padded, or played up to 1.3x faster, never longer), the clips' own sounds untouched, the end lines over the same 20 s end screen: EPxx_en_audio_track.m4a. Tested on EP02 S008-S010 and the end screen: 41.64 s against 41.60 s. The English text: one line per shot with the same facts as the Hindi (every fact from the same checked source; a मान्यता stays "it is believed"), at most about 2.6 words a second of the Hindi line, names in their Sanskrit form (Shri Rama, Lakshmi, Pushpaka), chapter titles spoken over the cards (" || "), a verse quoted in the original stays in the original (EP02 S122, Awadhi: the Hindi recording is used). Lips that follow the Hindi (S087) do not follow the English: accepted.
221. Female voices (27 Oct). The narration stays one voice, Aakash Aryan. When the story quotes a goddess or a queen in her own words, those words may be spoken by a female Hindi voice from the ElevenLabs Voice Library, on the same Starter account (Tools\voice_id_female.txt, never zipped), with female_voice_line.py: the narrator's own sentence stays exactly as recorded, her words follow after the same pause, and lipsync\EPxx_Snnn_lips.mp3 holds her words at their times in the line for Omni. EP03: S088 (from its 2nd sentence) and S089 (the whole line); the English track follows when the Hindi was made so. EP04 quotes no woman (Bhumi's plea is told, not quoted); only the Lord speaks (S066), so the narration covers it.
222. Flow's character voices (27 Oct, your screen recording). The voices offered for a saved Character in Flow are preset voices with English names and samples, and no audio file can be attached as a character's voice. They only decide how words a clip speaks ALOUD sound. Our clips speak no words aloud (words unheard, rule 217; any voice Veo adds is removed by silence.txt), and every word heard comes from ElevenLabs, so the preset left on a character does not matter.
223. Ambient sound (27 Oct, your question). Every clip prompt ends with a "Sound:" line naming only the sounds of that place and moment (EP03: 94 of 97 rows; the three without are the intro and the two end-screen rows; the EP04 plan: 75 of 78, the same three kinds), always closed by "no voices, no speech, no singing, no music". The builder keeps each clip's own sound under the narration and lowers it under the words; only a shot in mute_sound.txt, or seconds listed in silence.txt, lose it. The English track keeps exactly the same clip sounds. The realistic EP04 shot list keeps this rule.
224. Checking an English track (28 Oct). Every English line is transcribed by two speech recognisers (Whisper small.en, then Whisper large-v3 turbo for the doubtful ones) and compared word by word with the text; then each line's length is set against the seconds of its Hindi line, as the builder fits it. EP02: 1,635 words, none missing, repeated or cut; the only differences were name spellings by the recogniser; no line over 1.07x; track 880.80 s against 880.82 s of the Hindi final parts: approved. EP03: the words were right, but six lines ran 1.23-1.38x their Hindi lines and two (S031, S089) would have lost their last words; shortened. Measured on the files, pauses included: EP03's English (the C_drama setting, also EP04's) runs 1.97 words a second, EP02's 2.27; so an English line gets at most about 2 words per second of its Hindi line in EP03 and EP04, and about 2.3 in EP02 and EP01.
225. A chapter title in English is often longer than the Hindi title (EP03 S026: "Chapter Two. The Churning of the Ocean of Milk." 5.1 s for a 3.5 s card). The builder (28 Oct) fits the title and the rest of the line together into the whole line and cuts at the card's end when the title alone would need more than 1.15x: the title runs on into the first second of the scene and no word is lost. Tested: same length to 0.04 s; the Hindi build is unchanged (same picture and sound, checked).
226. narrate_dub.py (28 Oct) remembers the words each English file was made from (audio_en_raw\texts.json): a line changed in the text file is made again by itself on the next run; --only takes several numbers (31,32,89). A line in Devanagari only uses the Hindi recording (EP02 S122, EP01 S138); a Sanskrit verse inside an English line is written in Roman letters so the English voice says it (EP01 S117, S137).
227. EP04 in the realistic look (28 Oct), written to the 78 lines recorded on 27 Oct (546.6 s of narration; 22 lines over 8 s, the longest 9.8 s, so every clip is one clip slowed at most 1.23x). The same chain as EP03: the realistic style line, the R sheets, timed beats one per sentence (rules 167-171; chapter openings S009 S027 S035 S047 S060 hold the picture 1 s, rule 202), the model policy (176: 44 Omni, 31 Lite), the minute rules, divine effects on 18 shots (216), Lord Vishnu speaking in S066 (217), every other face "lips relaxed and natural", a scene-specific Sound line in every clip. minute.py falls back to EP03's per-shot tables for any episode that is not EP02, so EP04 runs with those tables emptied. The wife sits or stands at her husband's left, the right of the picture (वामांगी): S051, S053, S054 and S057 had it the other way in the 21 Oct plan, and are corrected. Two shots became two pictures for their effect: S015 (one sun splits into seven, then the world burns) and S055 (a closed lotus opens and Lakshmi appears in it, as Padma).

## 28 Oct 2026: subtitles, translated titles, covers, other languages
228. Subtitles in 12 languages: Hindi (the shot list), English (the English narration text; EP01 S137-S138 and EP02 S122 keep the verse's opening words in Roman letters with a short meaning) and ten translations made by Claude from the English with the Hindi beside it: Bengali, Marathi, Telugu, Tamil, Gujarati, Kannada, Malayalam, Spanish, Portuguese (Brazil), Indonesian (EPxx\subs\EPxx_xx.txt, one line per shot, " || " exactly where the English has it). Same facts as the Hindi; a मान्यता stays "it is believed" in every language; names in each language's usual form (Tamil ஆதிசேஷன், Malayalam പാലാഴി, Indonesian Rahwana and Wibisana); a number said in Hindi as अरब/करोड़ is said the local way (432 करोड़ = চারশো বত্রিশ কোটি, cuatro mil trescientos veinte millones). Not checked by native speakers: a line a viewer corrects is changed in its .txt file and the .srt made again.
229. Cue rules (make_subtitles.py): at most two lines of about 42 letters, cut at sentences, then commas, then words; time shared by letters inside each line's own seconds; a line much longer than its speech stays up into the pause after it; a translated chapter title is shown at most until the rest of the line needs its time (about 17 letters a second). Checked on EP01 and EP02 in all 12 languages: no overlaps, no subtitle under 1 s, at most 19 letters a second except one Spanish cue at 21. A verse with its meaning that cannot be read in its seconds is shortened (EP02 S122: 214 letters in 5.6 s became about 95).
230. Where each line sits. EP01/EP02: the exact timelines (every English file found sample for sample in the published English track, the weak ones confirmed by speech recognition). From EP03: make_subtitles.py finds every Hindi narration file inside EPxx_final.mp4 the same way (the first 0.8 s of each line, normalised cross-correlation), using the builder's new EPxx_timeline.csv only to know where to look. The builder's own clock runs up to 1.5 s late against its output (measured on EP01 and EP02), so its timeline is never used for the times themselves unless numpy is missing. Tested on an EP02 mix with music, clip noise and AAC: 123 of 123 lines exact.
231. Translated titles and descriptions go in Studio > Subtitles > the video > Add language > "Title and description" > Add (YouTube Help 6289575: "so your fans can find your videos in their own language"); the same row holds that language's Subtitles and Dub. The chapter times are copied unchanged into every language. YouTube does not say that subtitles or translated metadata raise ranking: treat the search benefit as unproven, the reach to non-Hindi viewers as the point.
232. Covers for Shorts and reels (EP02, 28 Oct): 1080x1920, the frame's middle 4:3 at full width (y 640-1450), the hook above it (y 262-612), "भाग N / 17" below for the Instagram parts; everything that matters inside the centred 1080x1440 that Instagram's grid shows. The picture is cropped so the channel's diya logo (bottom right of the episode, from x 1120 of 1280) never shows. YouTube's custom Shorts thumbnails (from 25 Jul 2026) reach Partner Program channels first, on a computer.
233. Other language tracks (narrate_dub.py --lang xx, builder --dub xx, make_language_track.bat). es, pt-BR, id and ta are spoken by Multilingual v2 like the Hindi; bn, mr, te, gu, kn and ml need Eleven v3, untested on this voice (stability rounded to 0, 0.5 or 1; no lines-around-it hint). One language costs about the characters of its text: 4,500-10,700 credits an episode (EP04-EP01). Decision (Claude's advice, 28 Oct): no extra dub until analytics show viewers from that language; subtitles and translated titles first, because they cost nothing.
234. The gods look like gods (29 Oct, your point with the old.is.vibe reel and the S036 takes). The clip keeps what the PICTURE shows: S036's motion prompt asked Vishnu to grow to the serpent's size and nothing happened (3 takes, Omni and Veo). So the divine look goes into the picture prompts: (1) the gods' world, never an earthly place: the ocean of milk glows from within under a sky that keeps faint stars, a violet-gold nebula and a huge pale moon by day; Kailasa above a sea of clouds under the same kind of sky; Amaravati on clouds; (2) each god's presence: Vishnu a head taller than those near him, skin glowing from within, a great halo of pure light, golden motes, the discus in a ring of white-gold fire; Shiva in a silver-blue radiance, the moon in his hair glowing; Lakshmi in a golden halo with petals of light; Dhanvantari's healing light; Mohini only a moonlit shimmer (she must enchant, not reveal); (3) in the clip the halo turns, motes drift, the sky lives, and divine acts get bigger beats. A size change or transformation needs an END picture that shows it. Story logic: the devas glow only faintly until Lakshmi's glance restores them (EP03 S078; Vishnu Purana 1.9); asuras and sages never glow. A god in an earthly form (Rama, Krishna as men, later episodes) looks human; the divine look only when a god appears AS god, before gods or before people. EP03 S037-S095: 56 shots; unchanged S054, S092, S093 (earthly).
~~~~


---
## FILE: EP07\captain_notes\30Nov_NOTES.md
~~~~
# Captain की voice note (30 Nov 19:24, 23 मिनट) → आदेश। पूरा text: 30Nov_1924_transcript.txt

## स्थायी (movie का तरीका)
1. Claude ही director, producer, camera, lighting, emotion: movie बनानी है, musical video नहीं। इसी पर महाभारत (10-11 घंटे की trilogy) टिकेगी।
2. संगीत पूरे समय नहीं: सिर्फ़ ज़रूरत वाले drama पल पर (जैसे राम-सीता का पहला आमना-सामना)। बाक़ी जगह माहौल की आवाज़। शहनाई/trumpet का ढेर नहीं।
3. आवाज़ उसी पल की जो दिख और सुनाया जा रहा है। पानी की आवाज़ सिर्फ़ सरोवर वाले पल पर; घंटी सिर्फ़ जब कोई बजाए; युद्ध में हर वक़्त शंख नहीं (तीर, चीख, close-up असली लगें)।
4. दृश्य = narration, हूबहू ("मुड़कर देखा" तो मुड़ना दिखे; दूर से/पास से देखा तो दोनों दिखें)।
5. निरंतरता: एक ही मंदिर, एक ही माला, एक ही जगह, सखियाँ हों तो रहें। ज़रूरी वस्तु की तस्वीर clip बनाते समय attach।
6. सब भव्य: महल/सभा/विवाह में भीड़, खाली hall नहीं। काल के अनुसार वेश (शेरवानी नहीं)। विवाह में मंत्र पढ़ते पंडित।
7. Camera position और emotion/drama पर ध्यान (परशुराम का पीछे से shot और G86 पसंद आए)। super ultra hyper realistic।

## आवाज़ें
- lock: जनक Taksh · विश्वामित्र Kabir · राम Arjun · सीता Aishwarya · कथावाचक वही।
- माँ गौरी: बदलो → विकल्प 1 **Vidya**।
- दशरथ: Sanjay बिल्कुल पसंद नहीं (hall की गूँज) → नई साफ़ आवाज़, दिखाकर पुष्टि।
- लक्ष्मण: Viraj और Kishan दोनों scene के साथ दिखाना (या पूरे एपिसोड में)।

## सुधार
- A4 sound नमूना: पानी 0:00-1:35 तक लगातार = हटाओ; संगीत बहुत ज़्यादा = हटाओ; पहला shot (मंदिर) 15 s+ लंबा; डूबा मंदिर narration से मेल नहीं (दोबारा बनाना ठीक); hook उसी मंदिर से, सीता दूर से आती दिखें; 0:40 पर पायल की पंक्ति में राम पहले आ गए; "मुड़कर देखा" पर मुड़ना।
- G46: माला मूर्ति पर पहले से टूटी, पूरी नहीं दिखती → पूरी माला, फिसलकर गिरे; G47 में सीता उसी जगह से (जहाँ हाथ जोड़े बैठी थीं) वही माला खुशी से उठाएँ; मंदिर वही (G45)।
- G62: राम पहले से माला पहने हैं, फिर पहनाई जा रही है; hall खाली → दोबारा।
- M069 वाला दृश्य: पीछे कोई नहीं → भरी सभा, दोबारा।
- G75: दूल्हों पर शेरवानी → युगानुसार वेश, भव्य मंडप, पंडित मंत्र।
- G40 (11:00 के आसपास), G06, G45, G46: बिना कारण घंटी → clip की अपनी आवाज़ बंद/बदलो।
- G20: हवन पर "गोली" जैसी आवाज़; देवता मुकुट पहनकर भाग रहे अजीब लगा → narration (M027) से मिलाकर देखो।
- M034: आवाज़ के पीछे गूँज/tone → साफ़ दोबारा। M053: "डंका बजा दिया" दो बार → काटो। M080: ~9-10 s पर हल्की रुकावट (जोड़ वाली जगह)। M088: आवाज़ बदलो।
- G86: रथ पर सारथी/अर्जुन narration से जाँचो।

## तुरंत
- Manoj और Divya के Flow credits reset से पहले इस्तेमाल; फिर दिखाओ। महाभारत की script (zip) वह अलग chat में देगा।
~~~~


---
## FILE: EP07\MOVIE_PLAN.md
~~~~
# EP07 as a movie (updated 29 Nov night; replaces the short-film plan)
- FULL script, all 111 lines (narration audio 13.5 min measured); movie will be that long or longer. No pilot film, no cutting (CLAUDE.md 35).
- Seen in Flow (Avi) 29 Nov: Characters -> New character -> Add from project -> "Select a voice": preset voices (male/female, pitch), Sample dialogue (120 chars), Customize performance, "Add to character". A test "Untitled character" (Rama image, no voice yet) is saved in project ca75b9f8.
- Official help: voice references work only in Ingredients mode (not Frames). To test: does a character with a voice work with our start frame, is the Hindi good, does the voice stay the same over 2 clips.
- Fallback if it fails: Frames clip with the Hindi line + ElevenLabs Voice Changer eleven_multilingual_sts_v2 (~1,000 cr/min).
- Flow Music (Pro; ledger used it on Avinash): instrumental score per adhyay, wedding mangal geet, series title theme. Sound effects/voiceover not verified.
- Credits: spend ALL Flow credits before 5 Dec (Omni 1.1 retires). Avi + Avinash in parallel; surplus after EP07 goes to EP08.
- Tools: faster-whisper (installed). Node 22 + HyperFrames only at build stage, if title/name cards need more than our headless-Chrome method; ffmpeg-skill likewise.
- 29 Nov: movie screenplay v1 OK by the Captain: EP07\movie\ (MOVIE_SCREENPLAY.md, MOVIE_SHOTLIST.csv 115 clips ~16:55, VOICES_MUSIC.md). Speakers: Janaka, Vishvamitra, Rama, Sita, Gauri (voice), Dasharatha + narrator. Added Manas lines still M (verify before final).
~~~~


---
## FILE: EP07\FRAMES_LOOP.md
~~~~
# EP07 frames (Avi Flow, free), 29 Nov
Project https://flow.google.com/project/[id] · Avi Chrome deviceId b423dbd4 (account [account] verified, 1,050 cr, resets 17 Dec).
- `python -I make_frames_pack.py` writes prompts\Gxx.txt + refs\Gxx.jpg (approved picks) from EP07_gens.csv. If he changes a portrait: replace portraits_pending\NAME_pick.png and rerun.
- Submit: with ref = `Tools\fr.ps1 -img refs\Gxx.jpg`, click prompt box, ctrl+v, wait 18 s; then `-txt prompts\Gxx.txt`, click text area, ctrl+v, send. No ref = text only. Free x4 sets queue fine.
- Window height changes click points: take one screenshot first (561 high: box y=501, text y=455; 505 high: box y=445, text y=398; send x=980).
- View: gear -> Batch + grid size S. "Download batch" (x=952, batch header) gives a zip of the 4. Wait 15 s per click. Do not click Dismiss.
- Downloads stop silently after ~5 in one tab sometimes: open a NEW tab on the project (works at once).
- Screenshots time out if the Flow window is hidden: `Tools\front_window.ps1 -like "New Tab"`.
- Unzip to frames_alt\Gxx\, compare `python sheet_alt.py out.jpg G01,G02` (also flags black bars), choose `python pick.py G01=3 ...`. Prefer star-watermark options over "AI" ones.
## State (29 Nov 17:45)
His portrait feedback done: Rama (ref = locked Vishnu face only), Lakshmana (EP02 S122/S084/S014), Sita x2 (ref = EP04 S049 close-up, brighter), Vasishtha (realistic), majestic bow: picks in portraits_pending\*_pick.png (old in v1_rejected). Locked: Vishvamitra Janaka Dasharatha Ahalya.
DONE 61/86 in frames\. MISSING 25: G04 11 12 15 16 17 21 23 25 37 38 41 51 52 57 65 66 67 68 70 71 72 73 78 83.
G25 exists in the Flow project (only the download is pending). Old-bow G21/23/25 moved to frames\old_bow.
**17:2x Flow refused G21 G23 G41 G83: "We noticed some unusual activity ... browser extensions". STOPPED. Do not retry or switch account to get round it; the Captain decides when/how to resume.**
Prompt reuse that worked: gear -> "Clear prompt on submit" off, one ref upload per group, triple_click + ctrl+v replaces the prompt (ctrl+a ctrl+v together appends = junk batches). Setting is back ON.
**He said (29 Nov): after the frames STOP; he will share some images in the chat and say what to do next. No clips before that.**
~~~~


---
## FILE: EP07\movie\VOICES_MUSIC.md
~~~~
# आवाज़ें (हर पात्र की एक ही आवाज़, पूरे एपिसोड और आगे की कथाओं में भी)
पहली कोशिश: Flow में Character -> "Select a voice" (preset, male/female, pitch) + Ingredients mode, हमारे frame के साथ। Fallback: Frames clip में पात्र हिंदी बोले, फिर ElevenLabs Voice Changer (eleven_multilingual_sts_v2) से उसी पात्र की तय आवाज़ में बदलें। OFF वाले clips (पात्र परदे पर नहीं) सीधे ElevenLabs TTS से बन सकते हैं, Flow की ज़रूरत नहीं।

| पात्र | आवाज़ का स्वभाव | Flow preset में क्या चुनें | trial की पंक्ति (120 अक्षर के अंदर) |
|---|---|---|---|
| **कथावाचक** | वही Aakash Aryan (ElevenLabs, speed 0.90, stab 35, sim 80, style 35) | Flow में नहीं; पहले जैसा | — |
| **जनक** | ~55 वर्ष, शांत, गहरी पर कोमल baritone, ठहराव वाला, विनम्र अधिकार | Male, pitch थोड़ा नीचे, calm/warm | मुनिवर, देवताओं जैसे तेजस्वी, ये दो राजकुमार कौन हैं? |
| **विश्वामित्र** | वृद्ध, भारी, खुरदुरी, आदेश देती आवाज़, थोड़ी तेज़ गति; दशरथ से साफ़ अलग | Male, सबसे नीचा pitch, older/gravelly | राम, लक्ष्मण, अब चलो, मिथिला। वहाँ एक अद्भुत धनुष रखा है। |
| **राम** | युवा, साफ़, मधुर, गर्म light-baritone, धीमी और विनम्र | Male, बीच का pitch, young/gentle | क्या मैं, इस श्रेष्ठ धनुष को, हाथ से छू सकता हूँ? |
| **सीता** | युवा, कोमल, मीठी, साफ़; प्रार्थना में भाव | Female, बीच-ऊँचा pitch, soft | जय जय गिरिराज किशोरी। हे माँ, मेरे मन की बात, आप जानती हैं। |
| **माँ गौरी** | परिपक्व, शांत, ममता भरी; mix में हल्की गूँज (reverb) | Female, नीचा pitch, serene | जिस पर तुम्हारा मन रीझा है, वही सहज, सुंदर, साँवला वर, तुम्हें मिलेगा। |
| **दशरथ** | वृद्ध राजा, गर्म, हल्का कंपन, राजसी, आनंद में | Male, नीचा pitch, older/warm (विश्वामित्र से नरम) | गुरुदेव, यह शुभ समाचार है। यदि आपको उचित लगे, तो कल ही, मिथिला चलें। |

- लक्ष्मण, वसिष्ठ इस एपिसोड में नहीं बोलते (script में उनकी कोई पंक्ति नहीं); उनकी आवाज़ EP08+ में तय होगी।
- Test (MOVIE_PLAN): (1) Ingredients mode में हमारा start frame + voice वाला character काम करता है? (2) हिंदी उच्चारण साफ़? (3) दो clips में आवाज़ एक जैसी? हर पात्र की trial पंक्ति ऊपर; पहले जनक और राम (सबसे ज़्यादा पंक्तियाँ)।
- Mix: कथावाचक और पात्र दोनों -14 LUFS master पर; संगीत आवाज़ से 18-22 dB नीचे, आवाज़ आते ही duck (rule 10)।

# संगीत (Flow Music, instrumental; हर adhyay एक cue, ज़रूरत पर दो हिस्से)
| Cue | कहाँ | Flow Music prompt (English) | लंबाई |
|---|---|---|---|
| **M1** | प्रस्तावना + title | Epic Indian devotional film score: tanpura drone, bansuri melody, slow rising strings and deep temple drums, ends on a bright shankh-like swell; series title theme, instrumental, no vocals | 70 s |
| **M2** | अ.1 यात्रा, अहल्या | Gentle morning forest journey, bansuri and soft santoor, birdsong; turns mysterious and still at an empty ashram, then a radiant swell with celestial drums and bells; instrumental | 100 s |
| **M3** | अ.2 शिव धनुष (flash-back) | Dark ancient flash-back: deep drone, rudra veena, slow damaru, ominous low brass, anger that softens into calm reverence; instrumental | 70 s |
| **M4** | अ.3 धरती की बेटी | Tender sarangi over a golden field (birth from the earth), warm lullaby feel; then war drums and tension for a year-long siege; resolves into hopeful strings; instrumental | 150 s |
| **M5** | अ.4 पुष्प वाटिका | Romantic Indian garden at sunrise: santoor, soft sitar, light tabla, birds; temple bells and a gentle devotional swell at the Gauri shrine; instrumental | 130 s |
| **M6** | अ.5 धनुष भंग | Royal assembly, slow building tension with pakhawaj and low strings, rising to a peak, cut to silence (thunder in sound design), then triumphant shehnai and nagara for the bride's garland; instrumental | 160 s |
| **M7** | अ.6 विवाह | Indian royal wedding: shehnai, dhol, nagara; slow sacred section for the fire ritual and circling (mangal geet feel, wordless female chorus humming allowed), joyful finale; instrumental | 170 s |
| **M8** | समापन | Reflective bansuri over tanpura, returns to the series theme, warm ending | 90 s |

- मंगल गीत के शब्द: अभी कोई नहीं (किसी गीत के बोल copy नहीं करेंगे)। चाहें तो Claude अपने दो पंक्ति के बोल लिख दे और Flow Music पर हिंदी गायन test हो (verified नहीं)।
- धनुष टूटने की "वज्र" ध्वनि और ढोल/नगाड़े sound design से (clip की अपनी आवाज़ + library), संगीत नहीं।

## बना (30 Nov)
- Score: movie\music\M1..M8 (Flow Music, [account], session 'Indian Mythological Score')। SFX/ambience: movie\sfx\ (ElevenLabs sound effects, make_sfx.py)। आवाज़ें: Tools\voice_cast.json।
~~~~


---
## FILE: Tools\voice_cast.json
~~~~
{
 "locked": "2026-11-30",
 "status": "Captain 30 Nov: Janaka, Vishvamitra, Rama, Sita, Gauri(Vidya) confirmed; Dasharatha rejected, pick pending; Lakshmana pending",
 "tts_model": "eleven_multilingual_v2",
 "sts_model": "eleven_multilingual_sts_v2",
 "cast": {
  "NARRATOR": {
   "voice_id": "[id]",
   "name": "Aakash Aryan - Calm and Professional",
   "hi": "कथावाचक",
   "stability": 0.35,
   "style": 0.35,
   "speed": 0.9,
   "similarity_boost": 0.8
  },
  "JANAKA": {
   "voice_id": "[id]",
   "name": "Taksh - Calm, Serious and Smooth",
   "hi": "जनक",
   "stability": 0.45,
   "style": 0.3,
   "speed": 0.92,
   "similarity_boost": 0.8
  },
  "VISHVAMITRA": {
   "voice_id": "[id]",
   "name": "Kabir - Serious, Calm and Raspy",
   "hi": "विश्वामित्र",
   "stability": 0.45,
   "style": 0.35,
   "speed": 0.95,
   "similarity_boost": 0.8
  },
  "DASHARATHA": {
   "voice_id": "[id]",
   "name": "Sanjay - Mature Hindi Storyteller",
   "hi": "दशरथ",
   "stability": 0.45,
   "style": 0.3,
   "speed": 0.9,
   "similarity_boost": 0.8
  },
  "RAMA": {
   "voice_id": "[id]",
   "name": "Arjun - Gentle Audiobook Narrator",
   "hi": "राम",
   "stability": 0.5,
   "style": 0.25,
   "speed": 0.9,
   "similarity_boost": 0.8
  },
  "LAKSHMANA": {
   "voice_id": "[id]",
   "name": "Viraj - Energetic, Clear Narrator",
   "hi": "लक्ष्मण",
   "stability": 0.45,
   "style": 0.3,
   "speed": 0.95,
   "similarity_boost": 0.8
  },
  "SITA": {
   "voice_id": "[id]",
   "name": "Aishwarya - Sweet and Natural",
   "hi": "सीता",
   "stability": 0.5,
   "style": 0.25,
   "speed": 0.92,
   "similarity_boost": 0.8
  },
  "GAURI": {
   "voice_id": "[id]",
   "name": "Vidya - Warm & Motherly Story Voice",
   "hi": "माँ गौरी",
   "stability": 0.5,
   "style": 0.25,
   "speed": 1.0,
   "similarity_boost": 0.8
  },
  "VASISHTHA": {
   "voice_id": "[id]",
   "name": "Guru - Deep, Calm and Breathy",
   "hi": "वसिष्ठ",
   "stability": 0.5,
   "style": 0.25,
   "speed": 0.9,
   "similarity_boost": 0.8
  }
 }
}
~~~~


---
## FILE: Tools\voice_search.py
~~~~
"""voice_search.py: list Hindi voices from the ElevenLabs voice library (no credits used).
Key stays in Tools\\elevenlabs_key.txt (never printed). Output: Tools\\voice_library_hi.json"""
import os, sys, json, urllib.request, urllib.parse
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__))
KEY = open(os.path.join(H, "elevenlabs_key.txt")).read().strip()


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"xi-api-key": KEY}), timeout=60))


seen = {}
for gender in ("male", "female"):
    for sort in ("usage_character_count_1y", "cloned_by_count", "trending"):
        for page in range(3):
            q = urllib.parse.urlencode({"page_size": 100, "page": page, "language": "hi", "gender": gender, "sort": sort})
            r = get("https://api.elevenlabs.io/v1/shared-voices?" + q)
            for v in r.get("voices", []):
                seen[v["voice_id"]] = v
            if not r.get("has_more"):
                break
keep = ("voice_id", "public_owner_id", "name", "gender", "age", "accent", "descriptive", "use_case", "category",
        "language", "description", "cloned_by_count", "usage_character_count_1y", "free_users_allowed",
        "notice_period", "rate", "live_moderation_enabled", "preview_url")
out = [{k: v.get(k) for k in keep} for v in seen.values()]
json.dump(out, open(os.path.join(H, "voice_library_hi.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("voices", len(out))
~~~~


---
## FILE: Tools\voice_audition.py
~~~~
"""voice_audition.py: say each character's trial line in several library voices, then measure
pitch, pace and how well speech-to-text reads it back. Output: EP07\\voice_cast\\audition\\ and results.json.
Key stays in Tools\\elevenlabs_key.txt (never printed)."""
import os, sys, json, subprocess, urllib.request, urllib.error, re, difflib
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
KEY = open(os.path.join(H, "elevenlabs_key.txt")).read().strip()
OUT = os.path.join(R, "EP07", "voice_cast", "audition"); os.makedirs(OUT, exist_ok=True)
LIB = {v["voice_id"]: v for v in json.load(open(os.path.join(H, "voice_library_hi.json"), encoding="utf-8"))}
SANJAY, DCALM = "[id]", "[id]"
CAST = {
 "JANAKA": ("मुनिवर, देवताओं जैसे तेजस्वी, ये दो राजकुमार कौन हैं?",
            [SANJAY, DCALM, "[id]", "[id]", "[id]"]),
 "VISHVAMITRA": ("राम, लक्ष्मण, अब चलो, मिथिला। वहाँ एक अद्भुत धनुष रखा है।",
            ["[id]", "[id]", "[id]", "[id]", "[id]"]),
 "DASHARATHA": ("गुरुदेव, यह शुभ समाचार है। यदि आपको उचित लगे, तो कल ही, मिथिला चलें।",
            [SANJAY, DCALM, "[id]", "[id]"]),
 "RAMA": ("क्या मैं, इस श्रेष्ठ धनुष को, हाथ से छू सकता हूँ?",
            ["[id]", "[id]", "[id]", "[id]", "[id]"]),
 "LAKSHMANA": ("भैया, आप आज्ञा दें, तो मैं अभी चलने को तैयार हूँ।",
            ["[id]", "[id]", "[id]"]),
 "SITA": ("जय जय गिरिराज किशोरी। हे माँ, मेरे मन की बात, आप जानती हैं।",
            ["[id]", "[id]", "[id]", "[id]", "[id]"]),
 "GAURI": ("जिस पर तुम्हारा मन रीझा है, वही सहज, सुंदर, साँवला वर, तुम्हें मिलेगा।",
            ["[id]", "[id]", "[id]", "xccfcojYYGnqTTxwZEDU", "[id]"]),
}


def api(url, body=None):
    rq = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None,
                                headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    return urllib.request.urlopen(rq, timeout=120).read()


def tts(vid, text, path):
    body = {"text": text, "model_id": "eleven_multilingual_v2",
            "voice_settings": {"stability": .45, "similarity_boost": .8, "style": .3, "use_speaker_boost": True, "speed": .92}}
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128"
    try:
        data = api(url, body)
    except urllib.error.HTTPError as e:
        msg = e.read()[:200]
        v = LIB.get(vid)
        if not v or e.code not in (400, 404):
            raise RuntimeError(f"HTTP {e.code} {msg}")
        api(f"https://api.elevenlabs.io/v1/voices/add/{v['public_owner_id']}/{vid}", {"new_name": v["name"][:90]})
        print("  added to My Voices:", v["name"])
        data = api(url, body)
    open(path, "wb").write(data)


def measure(path):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32); sr = 16000; n = 640; f0 = []
    peak = np.sqrt(np.mean(x ** 2))
    for i in range(0, len(x) - n, 320):
        w = x[i:i + n] - x[i:i + n].mean()
        if np.sqrt(np.mean(w ** 2)) < peak * .5:
            continue
        ac = np.correlate(w, w, "full")[n - 1:]
        lo, hi = sr // 420, sr // 60
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] > .35 * ac[0]:
            f0.append(sr / k)
    return round(float(np.median(f0))) if f0 else None, round(len(x) / sr, 2)


def norm(s):
    return re.sub(r"[^ऀ-ॿ]", "", s.replace("ँ", "ं").replace("़", ""))


if __name__ == "__main__":
    from faster_whisper import WhisperModel
    wm = WhisperModel("small", device="cpu", compute_type="int8")
    res = []
    for char, (line, ids) in CAST.items():
        for vid in ids:
            name = (LIB.get(vid) or {}).get("name") or {"[id]": "Devrath - Mature & Deep Mythology"}.get(vid, vid)
            p = os.path.join(OUT, f"{char}_{vid[:6]}.mp3")
            try:
                if not os.path.exists(p):
                    tts(vid, line, p)
                f0, dur = measure(p)
                heard = " ".join(s.text for s in wm.transcribe(p, language="hi")[0])
                score = round(difflib.SequenceMatcher(None, norm(line), norm(heard)).ratio(), 2)
                res.append(dict(char=char, voice_id=vid, name=name, file=os.path.basename(p), pitch_hz=f0, secs=dur, readback=score))
                print(char, "|", name[:45], "| pitch", f0, "| secs", dur, "| readback", score, flush=True)
            except Exception as e:
                print(char, "|", name[:45], "| FAILED", e, flush=True)
    json.dump(res, open(os.path.join(OUT, "results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
~~~~


---
## FILE: Tools\voice_lock.py
~~~~
"""voice_lock.py: write the locked character-voice table (Tools\\voice_cast.json) used by all episodes.
Run once; edit CAST here only when the Captain changes a voice."""
import os, json, sys
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__))
V = lambda i, n, **k: dict(voice_id=i, name=n, **k)
CAST = {
 "NARRATOR":    V("[id]", "Aakash Aryan - Calm and Professional", hi="कथावाचक", stability=.35, style=.35, speed=.90),
 "JANAKA":      V("[id]", "Taksh - Calm, Serious and Smooth", hi="जनक", stability=.45, style=.30, speed=.92),
 "VISHVAMITRA": V("[id]", "Kabir - Serious, Calm and Raspy", hi="विश्वामित्र", stability=.45, style=.35, speed=.95),
 "DASHARATHA":  V("[id]", "Sanjay - Mature Hindi Storyteller", hi="दशरथ", stability=.45, style=.30, speed=.90),
 "RAMA":        V("[id]", "Arjun - Gentle Audiobook Narrator", hi="राम", stability=.50, style=.25, speed=.90),
 "LAKSHMANA":   V("[id]", "Viraj - Energetic, Clear Narrator", hi="लक्ष्मण", stability=.45, style=.30, speed=.95),
 "SITA":        V("[id]", "Aishwarya - Sweet and Natural", hi="सीता", stability=.50, style=.25, speed=.92),
 "GAURI":       V("[id]", "Vidya - Warm & Motherly Story Voice", hi="माँ गौरी", stability=.50, style=.25, speed=1.0),
 "VASISHTHA":   V("[id]", "Guru - Deep, Calm and Breathy", hi="वसिष्ठ", stability=.50, style=.25, speed=.90),
}
for c in CAST.values():
    c.setdefault("similarity_boost", .8)
out = dict(locked="2026-11-30", status="Captain 30 Nov: Janaka, Vishvamitra, Rama, Sita, Gauri(Vidya) confirmed; Dasharatha rejected, pick pending; Lakshmana pending",
           tts_model="eleven_multilingual_v2", sts_model="eleven_multilingual_sts_v2", cast=CAST)
json.dump(out, open(os.path.join(H, "voice_cast.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("locked", len(CAST))
~~~~


---
## FILE: Tools\voice_apply.py
~~~~
"""voice_apply.py: put a locked character voice on a clip or a line.
  sts CHARACTER in.mp4 out.mp4          keep the picture and lip timing, replace the voice (speech-to-speech)
  tts CHARACTER "text" out.mp3          speak an off-screen line
Voices come from Tools\\voice_cast.json. Key stays in Tools\\elevenlabs_key.txt (never printed)."""
import os, sys, json, uuid, subprocess, urllib.request, urllib.error
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__))
KEY = open(os.path.join(H, "elevenlabs_key.txt")).read().strip()
CFG = json.load(open(os.path.join(H, "voice_cast.json"), encoding="utf-8"))


def send(url, data, ctype):
    rq = urllib.request.Request(url, data=data, headers={"xi-api-key": KEY, "Content-Type": ctype})
    try:
        return urllib.request.urlopen(rq, timeout=300).read()
    except urllib.error.HTTPError as e:
        raise SystemExit(f"ElevenLabs HTTP {e.code}: {e.read()[:300]}")


def settings(c, speed=True):
    s = dict(stability=c["stability"], similarity_boost=c["similarity_boost"], style=c["style"], use_speaker_boost=True)
    if speed:
        s["speed"] = c["speed"]
    return s


def tts(char, text, out):
    c = CFG["cast"][char]
    body = json.dumps(dict(text=text, model_id=CFG["tts_model"], voice_settings=settings(c))).encode()
    data = send(f"https://api.elevenlabs.io/v1/text-to-speech/{c['voice_id']}?output_format=mp3_44100_128", body, "application/json")
    open(out, "wb").write(data)


def sts(char, src, out):
    c = CFG["cast"][char]
    wav = out + ".src.wav"; mp3 = out + ".voice.mp3"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", src, "-vn", "-ac", "1", "-ar", "44100", wav], check=True)
    b = uuid.uuid4().hex; parts = []
    fields = dict(model_id=CFG["sts_model"], remove_background_noise="true",
                  voice_settings=json.dumps(settings(c, speed=False)))
    for k, v in fields.items():
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{b}\r\nContent-Disposition: form-data; name="audio"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'.encode()
                 + open(wav, "rb").read() + f"\r\n--{b}--\r\n".encode())
    data = send(f"https://api.elevenlabs.io/v1/speech-to-speech/{c['voice_id']}?output_format=mp3_44100_128",
                b"".join(parts), f"multipart/form-data; boundary={b}")
    open(mp3, "wb").write(data)
    # voice at the channel level; picture is copied untouched
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", src, "-i", mp3, "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,apad", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", out], check=True)
    os.remove(wav)


if __name__ == "__main__":
    mode, char = sys.argv[1], sys.argv[2]
    (sts if mode == "sts" else tts)(char, sys.argv[3], sys.argv[4])
    print(mode, char, "->", sys.argv[4])
~~~~


---
## FILE: Tools\transcribe_note_eleven.py
~~~~
"""transcribe_note_eleven.py audio out.txt : ElevenLabs speech-to-text for the Captain's voice note
(he approved sending this audio to his own ElevenLabs account on 30 Nov). Key never printed."""
import os, sys, json, uuid, urllib.request, urllib.error
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__))
KEY = open(os.path.join(H, "elevenlabs_key.txt")).read().strip()
src, out = sys.argv[1], sys.argv[2]
b = uuid.uuid4().hex
body = b""
for k, v in (("model_id", "scribe_v2"), ("language_code", "hi"), ("tag_audio_events", "false"), ("timestamps_granularity", "word")):
    body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
body += (f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="note.m4a"\r\nContent-Type: audio/mp4\r\n\r\n'.encode()
         + open(src, "rb").read() + f"\r\n--{b}--\r\n".encode())
rq = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=body,
                            headers={"xi-api-key": KEY, "Content-Type": f"multipart/form-data; boundary={b}"})
try:
    r = json.load(urllib.request.urlopen(rq, timeout=600))
except urllib.error.HTTPError as e:
    raise SystemExit(f"HTTP {e.code}: {e.read()[:300]}")
lines, cur, t0, last = [], "", None, 0.0
for w in r.get("words", []):
    if t0 is None:
        t0 = w.get("start", last)
    cur += w.get("text", ""); last = w.get("end", last)
    if w.get("type") == "word" and (cur.rstrip().endswith(("।", "?", "|", ".")) or len(cur) > 220 or last - t0 > 22):
        lines.append(f"[{int(t0)//60:02d}:{int(t0)%60:02d}] {cur.strip()}"); cur, t0 = "", None
if cur.strip():
    lines.append(f"[{int(t0)//60:02d}:{int(t0)%60:02d}] {cur.strip()}")
open(out, "w", encoding="utf-8").write("\n".join(lines) if lines else r.get("text", ""))
print("lines", len(lines), "chars", len(r.get("text", "")))
~~~~


---
## FILE: Tools\fr.ps1
~~~~
param($take,$img,$txt)
Add-Type -AssemblyName System.Windows.Forms,System.Drawing
if($take){ python -I D:\KathaDeep\Tools\take_download.py EP06 $take }
if($img){ $i=[System.Drawing.Image]::FromFile($img); [System.Windows.Forms.Clipboard]::SetImage($i); 'img clip ok' }
if($txt){ Set-Clipboard -Value ([IO.File]::ReadAllText($txt,[Text.Encoding]::UTF8)); 'txt clip ok' }
~~~~


---
## FILE: Tools\front_window.ps1
~~~~
param([string]$like)
# Brings the top-level window whose title contains $like to the front (Chrome renders only a visible window).
# Without -like it only lists the visible window titles.
Add-Type @"
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices;
public class Win {
  public delegate bool P(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(P p, IntPtr l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern void keybd_event(byte k, byte s, uint f, UIntPtr e);
  public static List<KeyValuePair<IntPtr,string>> List() { var r = new List<KeyValuePair<IntPtr,string>>();
    EnumWindows((h,l) => { if (IsWindowVisible(h)) { var s = new StringBuilder(512); GetWindowText(h, s, 512); if (s.Length > 0) r.Add(new KeyValuePair<IntPtr,string>(h, s.ToString())); } return true; }, IntPtr.Zero); return r; }
}
"@
$all = [Win]::List()
if (-not $like) { $all | ForEach-Object { $_.Value }; return }
$m = $all | Where-Object { $_.Value -like "*$like*" } | Select-Object -First 1
if (-not $m) { "no window like $like"; return }
if ([Win]::IsIconic($m.Key)) { [void][Win]::ShowWindow($m.Key, 9) }
[Win]::keybd_event(0x12, 0, 0, [UIntPtr]::Zero); [void][Win]::SetForegroundWindow($m.Key); [Win]::keybd_event(0x12, 0, 2, [UIntPtr]::Zero)
"front: $($m.Value)"
~~~~


---
## FILE: Tools\take_download.py
~~~~
# Move the newest Flow/Vids download into an episode folder with a clean name (one call instead of several).
# python Tools\take_download.py EP05 G01          -> EP05\frames\G01_start.jpg  (newest *.jpg/*.png)
# python Tools\take_download.py EP05 G01 clip     -> EP05\clips\gen\G01.mp4      (newest *.mp4)
# Waits up to 90 s for a file newer than 3 minutes; touches only new Flow/Vids-type files in Downloads (rule 5).
import os, sys, time, glob, shutil
ep, gid = sys.argv[1], sys.argv[2]; kind = sys.argv[3] if len(sys.argv) > 3 else "frame"
dl = os.path.join(os.path.expanduser("~"), "Downloads")
exts = ("*.mp4",) if kind == "clip" else ("*.jpg", "*.jpeg", "*.png")
dest_dir = os.path.join(r"D:\KathaDeep", ep, "clips" if kind == "clip" else "frames", *(["gen"] if kind == "clip" else []))
os.makedirs(dest_dir, exist_ok=True)
for _ in range(45):
    fs = [f for e in exts for f in glob.glob(os.path.join(dl, e))
          if time.time() - os.path.getmtime(f) < 180 and not f.endswith(".crdownload")]
    if fs:
        src = max(fs, key=os.path.getmtime); time.sleep(1)
        dest = os.path.join(dest_dir, f"{gid}.mp4" if kind == "clip" else f"{gid}_start{os.path.splitext(src)[1].lower()}")
        shutil.move(src, dest); print("saved", dest); break
    time.sleep(2)
else:
    print("no new download found in 90 s")
~~~~


---
## FILE: Tools\gens_lib.py
~~~~
"""Shared screenplay builder for EP06+ (Claude, 25 Nov 2026).
An episode file defines G = [(gen, first_line, last_line, adhyay, chars, picture, [beats]), ...] and ACC = {adhyay: account},
then calls build("EP07", G, ACC, platform, script_path). Output: EPxx_gens.csv + EPxx_Screenplay.md in the episode folder.
Seconds per line: real audio EPxx\\audio\\EPxx_Sxxx.mp3 when present, else a + b*letters fitted on EP05's final audio."""
import csv, math, os, re, subprocess, sys
ROOT = r"D:\KathaDeep"
LOOK = ("one single continuous shot showing one moment; photorealistic cinematic film still from a big-budget live-action "
        "Indian mythological epic: real skin with natural texture, real hair, real silk, cotton, gold and stone, natural "
        "light, subtle film grain, 16:9, no text or writing anywhere in the frame")
TAIL = (" Only the figures already in the picture appear. Sound: only natural ambient sound of this moment; "
        "no voices, no speech, no singing, no music.")

def letters(t):
    return len(re.sub(r"[\s,।?!.\-–—]", "", t))

def _dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())

def read_script(path):
    T = {}
    for l in open(path, encoding="utf-8"):
        if l[:3].isdigit() and l[3:5].strip() == "": T[int(l[:3])] = l[3:].strip()
    return T

def fit():
    T5 = read_script(os.path.join(ROOT, "EP05", "EP05_script_v3.md")); xs, ys = [], []
    for n, t in T5.items():
        p = os.path.join(ROOT, "EP05", "audio", f"EP05_S{n:03d}.mp3")
        if os.path.exists(p): xs.append(letters(t)); ys.append(_dur(p))
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return my - b * mx, b

def build(EP, G, ACC, platform, script, skip=None):
    sys.stdout.reconfigure(encoding="utf-8")
    here = os.path.dirname(script); T = read_script(script); N = max(T); a, b = fit()
    skip = skip or {8, N - 1, N}
    def sec(n):
        p = os.path.join(here, "audio", f"{EP}_S{n:03d}.mp3")
        return (_dur(p), 1) if os.path.exists(p) else (a + b * letters(T[n]), 0)
    rows, tot, cov, real = [], {}, set(), 0
    for gid, x, y, ad, chars, pic, beats in G:
        s = 0.0
        for n in range(x, y + 1):
            d, r = sec(n); s += d; real += r
        cov |= set(range(x, y + 1)); vids = max(4, math.ceil(s + 0.6)); step = vids / len(beats)
        bt = " ".join(f"[00:{round(i*step):02d}-00:{round((i+1)*step):02d}] {bb}." for i, bb in enumerate(beats))
        acc = ACC[ad]; tot[acc] = tot.get(acc, 0) + vids
        rows.append(dict(gen=gid, lines=f"S{x:03d}-S{y:03d}" if x != y else f"S{x:03d}", adhyay=ad, narr=round(s, 1),
                         vids_s=vids, account=acc, platform=platform, chars=chars, picture=pic + " " + LOOK + ".",
                         motion="Animate this exact picture. One continuous shot, no cuts. " + bt + TAIL,
                         text=" / ".join(T[n] for n in range(x, y + 1))))
    miss = sorted(set(range(1, N + 1)) - cov - skip)
    assert not miss, f"lines without a generation: {miss}"
    with open(os.path.join(here, f"{EP}_gens.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    with open(os.path.join(here, f"{EP}_Screenplay.md"), "w", encoding="utf-8") as f:
        f.write(f"# {EP} screenplay ({len(rows)} generations; seconds = {'real audio' if real else 'estimate'})\n\n")
        for r in rows:
            f.write(f"## {r['gen']} · {r['lines']} · {r['adhyay']} · {r['vids_s']} s · {r['account']} · chars {r['chars']}\n"
                    f"**Line:** {r['text']}\n\n**Picture:** {r['picture']}\n\n**Motion:** {r['motion']}\n\n")
    est = sum(sec(n)[0] for n in range(1, N + 1))
    print(f"{EP}: {len(rows)} generations, {N} lines, narration ~{est:.0f} s ({est/60:.1f} min); seconds per account {tot}, total {sum(tot.values())}")

def chapters(script):
    """estimated YouTube chapter times (EP05 calibration: final length = narration * 597/575.7)"""
    import re as _re
    a, b = fit(); cum = 0.0; out = []
    for l in open(script, encoding="utf-8"):
        h = _re.match(r"^— (.+?) —\s*$", l.strip())
        if h:
            s = cum * 597 / 575.7; out.append(f"{int(s//60):02d}:{int(s%60):02d} {h.group(1).replace(' · ', ': ')}")
        elif l[:3].isdigit() and l[3:5].strip() == "":
            cum += a + b * letters(l[3:].strip())
    out.append(f"(total about {int(cum*597/575.7//60)}:{int(cum*597/575.7%60):02d})")
    return out
~~~~


---
## FILE: Tools\make_chunks.py
~~~~
"""ElevenLabs chunk files from a numbered script (same format as EP05\\v4_chunks: one .txt per section, blank line between lines).
usage: python -I Tools\\make_chunks.py D:\\KathaDeep\\EP06\\EP06_script_v1.md   -> EP06\\chunks\\P.txt, A1.txt.. S.txt + counts
Credits: ElevenLabs Multilingual v2 = 1 credit per character (spaces and punctuation included)."""
import os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
src = sys.argv[1]; out = os.path.join(os.path.dirname(src), "chunks"); os.makedirs(out, exist_ok=True)
sec, cur, order = {}, None, []
for l in open(src, encoding="utf-8"):
    h = re.match(r"^— (.+?) —\s*$", l.strip())
    if h:
        name = h.group(1)
        if "प्रस्तावना" in name: cur = "P"
        elif "समापन" in name: cur = "S"
        else: cur = "A" + str(sum(1 for o in order if o.startswith("A")) + 1)
        order.append(cur); sec[cur] = []
    elif cur and l[:3].isdigit() and l[3:5].strip() == "":
        sec[cur].append(l[3:].strip())
tot = 0
for k in order:
    txt = "\n\n".join(sec[k]) + "\n"
    open(os.path.join(out, f"{k}.txt"), "w", encoding="utf-8").write(txt)
    tot += len(txt); print(f"{k}.txt  {len(sec[k]):3d} lines  {len(txt):5d} chars")
print(f"TOTAL {tot} chars = about {tot} ElevenLabs credits (one take, no retakes)")
~~~~


---
## FILE: Tools\7_tighten_audio.py
~~~~
"""
7_tighten_audio.py  —  removes dead air from ElevenLabs narration, never touches speech

ElevenLabs leaves up to a second of silence before some lines and pauses of more than a
second at every full stop. This trims only the silence:
    silence before the first word   -> 0.15 s
    pauses inside the line           -> at most 0.70 s
    silence after the last word      -> at most 0.45 s  (this is the gap between lines)
    a stray scrap of sound at the very end -> removed (22 Oct 2026). With the lines-around-it setting (C_drama,
        B_warm) ElevenLabs sometimes starts the NEXT line's first sound after a pause and cuts it off: 38 of the
        97 EP03 lines ended with a 10-100 ms blip, 0.25-0.7 s after the last word. A last sound shorter than
        0.16 s that follows at least 0.25 s of silence is that scrap, never a word.
    a line that stops in the middle of a sound -> (22 Oct, second fix) the same scrap with little or no pause
        before it, cut off by the end of the file: 8 more EP03 lines. A short burst (under 0.16 s) that rises
        15 dB or more out of a dip at the very end is cut at the dip. Either way the end is faded over 20 ms and
        the 0.45 s pause before the next line is put back (the builder plays each line straight after the last).
    (22 Oct) The pause rule kept the wrong part until now: a pause longer than 0.70 s kept (length - 0.70) s, so
        0.75 s became 0.05 s and 1.2 s became 0.5 s. It now keeps 0.70 s, as it always said.
Spoken sound is never cut. The originals are left untouched in audio\\; the tightened
copies go to audio_tight\\.

Run:  python 7_tighten_audio.py "D:\\KathaDeep\\EP01"
Then rename audio\\ to audio_original\\ and audio_tight\\ to audio\\ before building.

AGAIN FROM THE RAW FILES (22 Oct; no credits):
  python 7_tighten_audio.py "D:\\KathaDeep\\EP03" --from-raw
  Trims every audio_raw\\EP03_Sxxx.mp3 again into a fresh audio\\ with these rules. The old audio\\ is kept in
  audio_before_<date>. Then run the narration check again, because the lengths change.
"""
import array, math, os, re, subprocess, sys, tempfile

LEAD, INNER, TAIL = 0.15, 0.70, 0.45
SCRAP, SCRAP_GAP, FLOOR = 0.16, 0.25, -45.0     # a last sound this short, after this much silence, is a scrap


def levels(p, sr=16000, hop=0.01):
    """The level of every 10 ms of the file, in dB."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True).stdout
    a = array.array("h")
    a.frombytes(raw[:len(raw) - len(raw) % 2])
    h = int(sr * hop)
    return [10 * math.log10(sum(v * v for v in a[i:i + h]) / h / 32768.0 ** 2 + 1e-12)
            for i in range(0, len(a) - h + 1, h)]


def stray_end(p, hop=0.01):
    """(end of the last word, start of the scrap) in seconds when the file ends on a stray scrap, else None."""
    on = [v > FLOOR for v in levels(p)]
    segs, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]:
                j += 1
            if segs and i * hop - segs[-1][1] < 0.20:
                segs[-1][1] = j * hop
            else:
                segs.append([i * hop, j * hop])
            i = j
        else:
            i += 1
    if len(segs) < 2:
        return None
    (_, prev_end), (last_start, last_end) = segs[-2], segs[-1]
    if last_end - last_start < SCRAP and last_start - prev_end >= SCRAP_GAP:
        return prev_end, last_start
    return None


def drop_scrap(src, dst):
    """Copies src to dst without a stray end scrap (a clean tail of up to 0.45 s). True if one was removed."""
    sc = stray_end(src)
    if not sc:
        return False
    end = sc[0] + min(TAIL, sc[1] - sc[0] - 0.03)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-t", f"{end:.3f}", "-c", "copy", dst], check=True)
    return True


ENDS_ON_SOUND, RISE = -50.0, 15.0             # a file still this loud at its very end stops mid-sound


def abrupt_end(p, hop=0.01):
    """(cut point in seconds, True) when the file stops in the middle of a short burst that rises out of a dip: the
    next line's first sound again, this time with little or no pause before it, cut off by the end of the file
    (8 of the 97 EP03 lines, 22 Oct). (end of file, False) when it stops mid-sound without such a burst.
    None when the file ends in silence, as it should."""
    lv = levels(p, hop=hop)
    if len(lv) < 40 or max(lv[-2:]) <= ENDS_ON_SOUND:
        return None
    win = int(round(SCRAP / hop))
    tail = lv[-win:]
    k = min(range(len(tail)), key=lambda i: (tail[i], -i))     # the dip before the burst (the latest if tied)
    if max(tail[k:]) - tail[k] >= RISE:
        return (len(lv) - win + k) * hop, True
    return len(lv) * hop, False


def drop_abrupt(src, dst):
    """Copies src to dst without an end burst, faded out over 20 ms and followed by silence (the usual trimming
    then leaves 0.45 s, the pause before the next line). Returns 'burst', 'faded' (a file that stops mid-sound
    without a burst: nothing removed, only the fade and the pause added) or None (the file ends in silence)."""
    ab = abrupt_end(src)
    if not ab:
        return None
    t, burst = ab
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-af",
                    f"atrim=end={t:.3f},afade=t=out:st={max(0.0, t - 0.02):.3f}:d=0.02,apad=pad_dur=0.6",
                    "-c:a", "libmp3lame", "-b:a", "320k", "-ar", "44100", dst], check=True)
    return "burst" if burst else "faded"


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "default=nk=1:nw=1", p], capture_output=True, text=True).stdout)


def silences(p):
    o = subprocess.run(["ffmpeg", "-i", p, "-af", "silencedetect=noise=-40dB:d=0.15", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
    d = dur(p)
    if len(en) < len(st):
        en.append(d)
    return list(zip(st, en)), d


def tighten(src, dst):
    tmp = None
    fd, cut = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    if drop_scrap(src, cut) or drop_abrupt(src, cut):   # the scrap goes first, then the usual trimming
        src = tmp = cut
    else:
        os.remove(cut)
    try:
        b, a = _tighten(src, dst)
        fd, again = tempfile.mkstemp(suffix=".mp3")      # 22 Oct: a faint burst can sit just under the -50 dB mark
        os.close(fd)                                       # in the raw file and just over it after trimming;
        try:                                               # check the finished file once more
            if drop_abrupt(dst, again):
                _tighten(again, dst)
                a = dur(dst)
        finally:
            os.remove(again)
        return b, a
    finally:
        if tmp and os.path.exists(tmp):
            os.remove(tmp)


def _tighten(src, dst):
    sil, d = silences(src)
    cuts = []                                   # (start, end) spans to remove
    for s, e in sil:
        length = e - s
        if s <= 0.02:
            keep = LEAD
            if length > keep:
                cuts.append((0.0, length - keep))
        elif e >= d - 0.06:                     # an mp3 can run up to 50 ms past the end of its last silence
            if length > TAIL:
                cuts.append((s + TAIL, d))
        elif length > INNER:
            # keep INNER of the pause, half on each side. Until 22 Oct this kept (length - INNER) instead, so a
            # 0.75 s pause became 0.05 s and a 1.2 s pause 0.5 s; it never kept the 0.70 s it was meant to.
            cuts.append((s + INNER / 2, e - INNER / 2))
    if not cuts:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-c", "copy", dst])
        return d, d
    keep, t = [], 0.0
    for a, b in cuts:
        if a > t:
            keep.append((t, a))
        t = b
    if t < d:
        keep.append((t, d))
    parts = "".join(f"[0:a]atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(keep))
    parts += "".join(f"[a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[out]"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-filter_complex", parts,
                    "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "128k", "-ar", "44100", dst], check=True)
    return d, dur(dst)


def main(ep_dir):
    src = os.path.join(ep_dir, "audio")
    dst = os.path.join(ep_dir, "audio_tight")
    os.makedirs(dst, exist_ok=True)
    before = after = 0.0
    files = sorted(f for f in os.listdir(src) if f.lower().endswith(".mp3"))
    for f in files:
        b, a = tighten(os.path.join(src, f), os.path.join(dst, f))
        before += b
        after += a
    print(f"{len(files)} files: {before/60:.2f} min -> {after/60:.2f} min "
          f"({before - after:.0f} seconds of dead air removed)")
    print("Listen to five of them. If they sound right, swap the folders and build.")


def end_kind(p):
    """Which end fix a file needs, for the report: 'scrap', 'burst', 'faded' or ''."""
    if stray_end(p):
        return "scrap"
    ab = abrupt_end(p)
    return ("burst" if ab[1] else "faded") if ab else ""


def from_raw(ep_dir):
    """Trims every line again from the untouched ElevenLabs files in audio_raw\\ into a fresh audio\\ (no credits).
    The audio\\ it replaces is kept in audio_before_<date>; a line with no raw file is copied over as it was."""
    import shutil, time
    raw, final = os.path.join(ep_dir, "audio_raw"), os.path.join(ep_dir, "audio")
    if not os.path.isdir(raw):
        raise SystemExit(f"No {raw}: nothing to trim again.")
    names = sorted(f for f in os.listdir(raw) if re.search(r"_S\d{3}\.mp3$", f, re.I))
    if not names:
        raise SystemExit(f"No line files (EPxx_Sxxx.mp3) in {raw}.")
    old = None
    if os.path.isdir(final) and os.listdir(final):
        old = os.path.join(ep_dir, "audio_before_" + time.strftime("%d%b_%H%M%S"))
        shutil.move(final, old)
    os.makedirs(final, exist_ok=True)
    was = now = 0.0
    ends = {"scrap": [], "burst": [], "faded": []}
    for i, f in enumerate(names, 1):
        src, dst = os.path.join(raw, f), os.path.join(final, f)
        kind = end_kind(src)
        if kind:
            ends[kind].append(f[-8:-4])
        tighten(src, dst)
        now += dur(dst)
        if old and os.path.exists(os.path.join(old, f)):
            was += dur(os.path.join(old, f))
        print(f"  [{i}/{len(names)}] {f}", flush=True)
    kept = []
    if old:
        for f in sorted(os.listdir(old)):
            if re.search(r"_S\d{3}\.mp3$", f, re.I) and not os.path.exists(os.path.join(final, f)):
                shutil.copy2(os.path.join(old, f), os.path.join(final, f))
                kept.append(f)
    print(f"\n{len(names)} lines trimmed again from audio_raw (pauses inside a line now at most {INNER:.2f} s, as meant).")
    if was:
        print(f"Narration: {was/60:.2f} min before -> {now/60:.2f} min now ({(now - was):+.0f} s).")
    if ends["scrap"] or ends["burst"]:
        print(f"Stray sound at the end removed: {len(ends['scrap']) + len(ends['burst'])} lines "
              f"({', '.join(sorted(ends['scrap'] + ends['burst']))}).")
    if ends["faded"]:
        print(f"Stopped mid-sound, end faded (listen to these): {', '.join(ends['faded'])}.")
    if kept:
        print(f"No raw file, kept as they were: {', '.join(kept)}.")
    if old:
        print(f"The previous audio folder is kept in {old}.")
    print("Next: run the check (EPxx_check_narration.bat): the lengths have changed.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    if "--from-raw" in sys.argv:
        from_raw([a for a in sys.argv[1:] if a != "--from-raw"][0])
    else:
        main(sys.argv[1])
~~~~


---
## FILE: EP07\vids_raw\cut_vids.py
~~~~
"""cut_vids.py raw.mp4 NAME:SECONDS ...  cut a Google Vids download back into clips (same order as the timeline).
Names starting with M are dialogue takes and go to clips\\dlg\\raw\\; the rest go to clips\\gen\\."""
import subprocess, sys, os
raw, t = sys.argv[1], 0.0
for item in sys.argv[2:]:
    name, s = item.split(":"); L = int(s) + 1 / 30
    d = "clips/dlg/raw" if name.startswith("M") else "clips/gen"
    os.makedirs(d, exist_ok=True)
    if name != "-":
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{t:.4f}", "-i", raw, "-t", f"{L-0.04:.4f}",
                        "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        f"{d}/{name}.mp4"], check=True)
        print(name, round(t, 3), round(L, 3), flush=True)
    t += max(L, 5)
print("end", round(t, 2))
~~~~


---
## FILE: EP07\vids_raw\qa_sheet.py
~~~~
"""qa_sheet.py out_prefix clip1.mp4 ...  : contact sheets, one row per clip (4 frames), 8 clips per sheet,
plus black-frame and freeze report."""
import sys, subprocess, os, re
from PIL import Image, ImageDraw
pre, clips = sys.argv[1], sys.argv[2:]
W, H = 384, 216
for s in range(0, len(clips), 8):
    part = clips[s:s + 8]
    sheet = Image.new("RGB", (W * 4, H * len(part)), "black")
    for r, c in enumerate(part):
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", c],
                                 capture_output=True, text=True).stdout)
        for k, t in enumerate((0.15, d * .35, d * .68, d - .2)):
            raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.2f}", "-i", c, "-frames:v", "1",
                                  "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            if len(raw) == W * H * 3:
                sheet.paste(Image.frombytes("RGB", (W, H), raw), (k * W, r * H))
        name = os.path.splitext(os.path.basename(c))[0]
        dr = ImageDraw.Draw(sheet); dr.rectangle([0, r * H, 78, r * H + 18], fill="black"); dr.text((4, r * H + 3), name, fill="yellow")
        log = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", c, "-vf", "blackdetect=d=0.08:pic_th=0.97,freezedetect=n=0.001:d=2",
                              "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
        bad = re.findall(r"(black_start:[\d.]+|freeze_start: [\d.]+)", log)
        if bad:
            print(name, bad)
    sheet.save(f"{pre}_{s // 8 + 1}.jpg", quality=82)
    print("sheet", s // 8 + 1)
~~~~


---
## FILE: EP07\vids_raw\check_dlg.py
~~~~
"""check_dlg.py: read every voiced dialogue take back with speech-to-text, compare with the script line,
and give the speech start/end (for trimming). Also lists words heard after the line has ended."""
import sys, csv, json, difflib, glob, os
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"D:\KathaDeep\Tools")
from voice_audition import norm
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
L = {r["shot"]: r["text"] for r in csv.DictReader(open("movie/MOVIE_SHOTLIST.csv", encoding="utf-8-sig"))}
out = {}
for p in sorted(glob.glob("clips/dlg/voiced/M???.mp4")):
    k = os.path.basename(p)[:4]
    words = [w for s in m.transcribe(p, language="hi", word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words]
    heard = "".join(w.word for w in words).strip()
    r = difflib.SequenceMatcher(None, norm(L[k]), norm(heard)).ratio()
    out[k] = dict(match=round(r, 2), start=round(words[0].start, 2), end=round(words[-1].end, 2), heard=heard,
                  words=[(w.word.strip(), round(w.start, 2), round(w.end, 2)) for w in words])
    print(k, "match", round(r, 2), "speech", out[k]["start"], "-", out[k]["end"])
    print("   script:", L[k]); print("   heard :", heard, flush=True)
json.dump(out, open("vids_raw/dlg_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
~~~~


---
## FILE: EP07\vids_raw\voice_fix_30Nov.py
~~~~
"""voice_fix_30Nov.py: the Captain's voice corrections.
M034: clean the take's speech first (ElevenLabs voice isolator) and put Janaka on again.
M053: cut the repeated tail of the last words.
M088: Dasharatha rejected -> three new old-king voices on the same take, for him to pick.
Plus quieter ambience beds with no water and no bells."""
import os, sys, json, uuid, subprocess, urllib.request, urllib.error
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"D:\KathaDeep\Tools")
import voice_apply as va
K = va.KEY
W = "clips/dlg/fix"; os.makedirs(W, exist_ok=True)


def ff(*a):
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *a], check=True)


def multipart(url, fields, path, key="audio"):
    b = uuid.uuid4().hex; body = b""
    for k, v in fields.items():
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    body += (f'--{b}\r\nContent-Disposition: form-data; name="{key}"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'.encode()
             + open(path, "rb").read() + f"\r\n--{b}--\r\n".encode())
    return va.send(url, body, f"multipart/form-data; boundary={b}")


# M034
ff("-i", "clips/dlg/raw/M034.mp4", "-vn", "-ac", "1", "-ar", "44100", f"{W}/M034_raw.wav")
open(f"{W}/M034_iso.mp3", "wb").write(multipart("https://api.elevenlabs.io/v1/audio-isolation", {}, f"{W}/M034_raw.wav"))
ff("-i", "clips/dlg/raw/M034.mp4", "-i", f"{W}/M034_iso.mp3", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
   "-shortest", f"{W}/M034_iso.mp4")
va.CFG["cast"]["JANAKA"].update(stability=.55, style=.15)
va.sts("JANAKA", f"{W}/M034_iso.mp4", "clips/dlg/final/M034.mp4")
print("M034 redone", flush=True)
# M053
if not os.path.exists(f"{W}/M053_old.mp4"):
    os.replace("clips/dlg/final/M053.mp4", f"{W}/M053_old.mp4")
ff("-i", f"{W}/M053_old.mp4", "-af", "afade=t=out:st=8.82:d=0.08,volume=enable='gt(t,8.9)':volume=0", "-c:v", "libx264", "-crf", "14",
   "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k", "clips/dlg/final/M053.mp4")
print("M053 tail silenced", flush=True)
# M088: three clean old-king candidates
CAND = {"A_DanishDeep": "[id]", "B_Devrath": "[id]", "C_Rudra": "[id]"}
for tag, vid in CAND.items():
    va.CFG["cast"]["DASHARATHA"].update(voice_id=vid, stability=.55, style=.15)
    va.sts("DASHARATHA", "clips/dlg/raw/M088.mp4", f"{W}/M088_{tag}.mp4")
    print("M088", tag, flush=True)
# quieter beds
BEDS = {"amb_garden_dry": "Royal palace garden at sunrise: gentle sweet songbirds only, a very soft breeze in leaves. Absolutely no water, no fountain, no bells.",
        "amb_temple_quiet": "Sacred calm of an open marble pavilion in a garden: soft air, a few distant birds. Absolutely no bells, no water, no chimes."}
for n, t in BEDS.items():
    body = json.dumps(dict(text=t + " High-end cinema ambience, wide stereo, no music, no voices.", duration_seconds=22, loop=True,
                           prompt_influence=0.6, model_id="eleven_text_to_sound_v2")).encode()
    open(f"movie/sfx/{n}.mp3", "wb").write(va.send("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", body, "application/json"))
    print(n, flush=True)
~~~~


---
## FILE: EP07\movie\make_sfx.py
~~~~
"""make_sfx.py: studio sound effects and ambience beds for EP07 with ElevenLabs sound generation.
Each cue = a file in movie\\sfx\\ ; SHOTS maps movie shots to cues for the mix. Skips files already made.
Key stays in Tools\\elevenlabs_key.txt (never printed)."""
import os, sys, json, urllib.request, urllib.error
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__))
KEY = open(os.path.join(H, "..", "..", "Tools", "elevenlabs_key.txt")).read().strip()
OUT = os.path.join(H, "sfx"); os.makedirs(OUT, exist_ok=True)
Q = " High-end cinema sound design, clean, wide stereo, no music, no voices."
# name: (seconds, loop, prompt)
BEDS = {
 "amb_forest_dawn": (22, True, "Ancient Indian forest at dawn: layered birdsong, a distant peacock, soft breeze in huge banyan leaves, faint insects." + Q),
 "amb_ashram_still": (20, True, "Hushed abandoned forest hermitage: very quiet air, a few distant birds, water drips into a lotus pond, mysterious stillness." + Q),
 "amb_garden": (22, True, "Royal palace garden at sunrise: sweet songbirds, bees, a small fountain, light breeze through flowering trees." + Q),
 "amb_temple": (18, True, "Open stone shrine in a garden: soft wind, a very faint hanging bell, birds far away, sacred calm." + Q),
 "amb_court": (20, True, "Huge stone royal court: low murmur of a large seated assembly without words, cloth rustle, airy stone reverb." + Q),
 "amb_field": (20, True, "Wide open farmland at golden sunrise: wind over ploughed earth, distant cattle bells, far birds." + Q),
 "amb_siege": (20, True, "Distant army besieging a walled city: far war drums, restless horses, clanking armour, dusty wind." + Q),
 "amb_dark_myth": (20, True, "Dark primordial sacrificial ground from an ancient flashback: low rumbling wind, crackling embers, deep sub drone texture." + Q),
 "amb_wedding": (22, True, "Grand Indian wedding pavilion: joyful crowd murmur without words, bangles, a crackling sacred fire, flower petals." + Q),
 "amb_festival": (20, True, "Large festive Indian street celebration at night: cheerful crowd without words, distant bells, lamps, firecracker pops far away." + Q),
}
HITS = {
 "bow_creak": (6, False, "A gigantic ancient wooden and metal bow bending under enormous strain: deep groaning creaks, tightening thick bowstring, rising tension." + Q),
 "bow_break": (7, False, "Colossal bow snapping in half: one earth-shattering thunderclap crack, deep sub boom, splintering heavy wood and metal, long cavernous echo like a lightning strike." + Q),
 "chest_drag": (8, False, "A massive iron chest on eight iron wheels dragged by many men across a stone floor: heavy grinding, metal rumble, rope creaks." + Q),
 "bow_lift": (4, False, "A very heavy ancient bow lifted from an iron box: deep metallic scrape, wood groan, low whoosh." + Q),
 "divine_swell": (6, False, "Soft divine shimmer rising: airy chimes, warm resonant bell bloom, gentle whoosh, celestial but natural." + Q),
 "flower_rain": (6, False, "Thousands of flower petals falling softly with delicate sparkle chimes and a distant celestial drum." + Q),
 "celestial_drums": (6, False, "Deep ceremonial kettle drums and large temple bells struck in a celebratory heavenly roll, huge reverb." + Q),
 "anklets": (5, False, "Delicate silver anklets and glass bangles chiming with a few light graceful footsteps on stone." + Q),
 "plough": (6, False, "Wooden plough cutting through damp soil, bullocks snorting, wooden yoke creaking, hooves on earth." + Q),
 "earth_glow": (5, False, "Soft magical hum rising from the earth: warm low resonance, tiny chimes, soil crumbling gently." + Q),
 "garland": (3, False, "A heavy fresh flower garland placed gently, soft petal rustle and a tiny bangle clink." + Q),
 "crowd_cheer": (7, False, "A vast royal assembly bursting into joyful cheering and applause without clear words, big stone hall." + Q),
 "conch": (5, False, "A single powerful sacred conch shell blown long and clear in a large hall, majestic reverb." + Q),
 "fire_ritual": (8, False, "Sacred wedding fire: rich crackle, ghee poured into flames with a soft whoosh, small brass bell." + Q),
 "chariots": (7, False, "Royal horse chariots racing on a dirt road: galloping hooves, wooden wheels, harness bells, passing by." + Q),
 "army_march": (7, False, "A grand royal procession marching: many feet, horses, elephant bells, wheels, distant drums." + Q),
 "axe_arrival": (5, False, "Ominous arrival: deep sub boom, sudden wind gust, a heavy battle axe ringing once, tense silence after." + Q),
 "impact_title": (4, False, "Cinematic title impact: deep taiko boom with a metallic bell tail and reverse swell." + Q),
 "whoosh_transition": (2, False, "Smooth soft cinematic air whoosh transition, subtle." + Q),
 "fainting_thud": (5, False, "Many people collapsing to a stone floor after a shockwave: soft heavy thuds, ornaments clatter, ringing silence." + Q),
}
total = 0
for name, (sec, loop, text) in {**BEDS, **HITS}.items():
    p = os.path.join(OUT, name + ".mp3")
    if os.path.exists(p):
        continue
    body = dict(text=text, duration_seconds=sec, prompt_influence=0.45, model_id="eleven_text_to_sound_v2")
    if loop:
        body["loop"] = True
    rq = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128",
                                data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    try:
        open(p, "wb").write(urllib.request.urlopen(rq, timeout=180).read()); total += sec
        print(name, sec, "s", flush=True)
    except urllib.error.HTTPError as e:
        print(name, "HTTP", e.code, e.read()[:300])
        if e.code in (401, 402, 403):
            sys.exit(1)
print("made seconds", total)
~~~~


---
## FILE: EP07\movie\make_off_voices.py
~~~~
"""make_off_voices.py: speak every OFF (voice-only) line of the movie shot list in its locked voice.
Output movie\\voice\\Mxxx_CHARACTER.mp3; skips files already made."""
import os, sys, csv
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "..", "Tools"))
from voice_apply import tts
WHO = {"J": "JANAKA", "VM": "VISHVAMITRA", "R": "RAMA", "SG": "SITA", "GAURI": "GAURI", "D": "DASHARATHA"}
out = os.path.join(H, "voice"); os.makedirs(out, exist_ok=True); chars = n = 0
for row in csv.DictReader(open(os.path.join(H, "MOVIE_SHOTLIST.csv"), encoding="utf-8-sig")):
    if row["kind"] != "OFF":
        continue
    who = WHO[row["speaker"]]
    p = os.path.join(out, f"{row['shot']}_{who}.mp3")
    if not os.path.exists(p):
        tts(who, row["text"], p); chars += len(row["text"]); n += 1
        print(row["shot"], who, flush=True)
print("made", n, "chars", chars)
~~~~


---
## FILE: EP07\movie\build_sample_A4_v2.py
~~~~
"""build_sample_A4_v2.py: adhyay 4 rebuilt to the Captain's 30 Nov notes.
Sound follows the picture: water only at the pond, no bells anywhere, music only at the first meeting of eyes and at the blessing.
Pictures follow the narration: opening on the same shrine with Sita coming from far, Rama turns at the anklets, one whole garland."""
import os, sys, subprocess
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__)); E = os.path.dirname(H)
os.chdir(E)
W = "movie/_a4v2"; os.makedirs(W, exist_ok=True)
OUT = "movie/EP07_A4_v2.mp4"
X, FPS = 0.6, 24
N = lambda i: f"audio/EP07_S{i}.mp3"
D = lambda k: f"clips/dlg/final/{k}.mp4"
G = lambda k: f"clips/gen/{k}.mp4"
F = lambda k: f"clips/fix30/{k}.mp4"


def run(*a):
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *a], check=True)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True, check=True).stdout)


run("-i", "audio/EP07_S057.mp3", "-t", "1.75", "-af", "afade=t=out:st=1.65:d=0.1", f"{W}/S057a.mp3")
# picking flowers (G41 before he turns) followed by Rama with the basket, for the "went to pick flowers" line
run("-i", F("G41"), "-i", D("M053"), "-filter_complex",
    "[0:v]trim=0:3.0,setpts=2.0*(PTS-STARTPTS),fps=24,scale=1920:1080,setsar=1[a];"
    "[1:v]trim=9.2:13.9,setpts=1.35*(PTS-STARTPTS),fps=24,scale=1920:1080,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]",
    "-map", "[v]", "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", f"{W}/pick.mp4")

# (id, picture, voices or None for a lip-synced take, (in, out) range of the source)
SEG = [
 ("M048", F("G39H"), [N("046")], None),
 ("M049", f"{W}/pick.mp4", [N("047")], None),
 ("M050", F("G46"), [N("048")], (0.0, 2.8)),
 ("M051", G("G29"), [N("049")], None),
 ("M052", F("G41"), [N("050")], (2.8, 7.9)),
 ("M053", D("M053"), None, (0.4, 9.0)),
 ("M054", G("G42"), [N("051")], None),
 ("M055", G("G43"), [N("052")], None),
 ("M056", D("M056"), None, (0.3, 7.2)),
 ("M057", G("G44"), [N("053")], None),
 ("M058", G("G45"), [N("054")], None),
 ("M059", D("M059"), None, (0.0, 8.6)),
 ("M060", F("G46"), [N("056")], (1.2, 7.9)),
 ("M061", F("G47"), [f"{W}/S057a.mp3"], (0.0, 4.0)),
 ("M062", F("G47"), ["movie/voice/M062_GAURI.mp3", N("058")], (3.6, 9.9)),
]
for s in SEG:
    for p in [s[1], *(s[2] or [])]:
        if not os.path.exists(p):
            sys.exit("missing " + p)

starts, voices, vids, t = {}, [], [], 0.0
for sid, pic, vo, cut in SEG:
    starts[sid] = t
    if vo is None:
        a, b = cut; length = b - a
        wav = f"{W}/{sid}.wav"; run("-ss", str(a), "-i", pic, "-t", str(length), "-vn", "-ar", "48000", "-ac", "2", wav)
        voices.append((wav, t, "dlg")); ss, avail = a, dur(pic) - a - 0.05
    else:
        off = 0.45
        for v in vo:
            voices.append((v, t + off, "gauri" if "GAURI" in v else "nar")); off += dur(v) + 0.4
        length = off + 0.35
        ss = cut[0] if cut else 0.0
        avail = (min(cut[1], dur(pic)) - ss) if cut else dur(pic) - 0.05
    need = length + X
    k = max(1.0, need / avail)
    out = f"{W}/{sid}.mp4"
    chain = "scale=1920:1080:flags=lanczos,setsar=1"
    if k > 1.001:
        chain += f",setpts={k:.4f}*PTS" + (f",minterpolate=fps={FPS}:mi_mode=blend" if k > 1.15 else "")
    chain += f",fps={FPS},eq=contrast=1.04:saturation=1.05,vignette=PI/9,tpad=stop_mode=clone:stop_duration=1,format=yuv420p"
    run("-ss", f"{ss}", "-t", f"{avail:.3f}", "-i", pic, "-an", "-vf", chain, "-t", f"{need:.3f}", "-c:v", "libx264", "-crf", "15",
        "-preset", "veryfast", out)
    vids.append((out, length)); print(sid, round(t, 2), round(length, 2), "slow", round(k, 2), flush=True)
    t += length
total = t + X

inp, flt, last, acc = [], [], "[0:v]", 0.0
for i, (p, length) in enumerate(vids):
    inp += ["-i", p]
    if i:
        acc += vids[i - 1][1]
        flt.append(f"{last}[{i}:v]xfade=transition=fade:duration={X}:offset={acc:.3f}[x{i}]"); last = f"[x{i}]"
flt.append(f"{last}fade=t=in:d=0.8,fade=t=out:st={total-1.2:.3f}:d=1.2[v]")
run(*inp, "-filter_complex", ";".join(flt), "-map", "[v]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", f"{W}/picture.mp4")

S = lambda n: f"movie/sfx/{n}.mp3"
T = starts
# beds: (file, from, to, LUFS). Water only while the pond is on screen.
BEDS = [(S("amb_garden_dry"), 0.0, T["M058"] + 0.4, -30), (S("amb_ashram_still"), 0.0, T["M049"] + 0.6, -31),
        (S("amb_temple_quiet"), T["M058"] - 0.4, total, -31)]
# spot effects exactly when the thing is seen or told
HITS = [(S("anklets"), T["M051"] + 0.3, -24), (S("anklets"), T["M052"] + 0.2, -19), (S("anklets"), T["M052"] + 3.4, -17),
        (S("garland"), T["M060"] + 8.2, -18), (S("garland"), T["M061"] + 0.3, -22), (S("flower_rain"), T["M062"] + 8.0, -28)]
# music only at two moments: (file, start in the piece, from, to, LUFS)
MUS = [("movie/music/M1_The_Sacred_Bow.wav", 20.0, T["M054"] + 1.5, T["M056"] - 0.2, -25),
       ("movie/music/M5_Flower_Garden.wav", 96.0, T["M060"] + 7.0, total, -26)]


def lufs(p, ss=None, d=None):
    a = (["-ss", str(ss), "-t", str(d)] if ss is not None else []) + ["-i", p]
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", *a, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.rsplit("I:", 1)[1].split("LUFS")[0])


inp, flt, vt, ot = [], [], [], []
n = 0
STD = "aresample=48000,aformat=channel_layouts=stereo"
for p, at, kind in voices:
    inp += ["-i", p]
    g = -17 - max(-45.0, lufs(p))
    fx = ",aecho=0.85:0.6:90|170:0.14|0.08" if kind == "gauri" else ""
    flt.append(f"[{n}:a]{STD},volume={g:.2f}dB{fx},afade=t=in:d=0.03,adelay={int(at*1000)}:all=1[a{n}]"); vt.append(f"[a{n}]"); n += 1
for p, a, b, level in BEDS:
    inp += ["-stream_loop", "-1", "-i", p]
    g = level - lufs(p); a = max(0, a); L = b - a
    flt.append(f"[{n}:a]{STD},atrim=0:{L:.2f},volume={g:.2f}dB,afade=t=in:d=1.5,afade=t=out:st={max(0,L-1.8):.2f}:d=1.8,"
               f"adelay={int(a*1000)}:all=1[a{n}]"); ot.append(f"[a{n}]"); n += 1
for p, at, level in HITS:
    inp += ["-i", p]
    g = level - max(-45.0, lufs(p))
    flt.append(f"[{n}:a]{STD},volume={g:.2f}dB,afade=t=in:d=0.15,adelay={int(max(0,at)*1000)}:all=1[a{n}]"); ot.append(f"[a{n}]"); n += 1
for p, ss, a, b, level in MUS:
    L = b - a
    inp += ["-ss", str(ss), "-t", f"{L:.2f}", "-i", p]
    g = level - lufs(p, ss, L)
    flt.append(f"[{n}:a]{STD},volume={g:.2f}dB,afade=t=in:d=2.0,afade=t=out:st={max(0,L-2.5):.2f}:d=2.5,adelay={int(a*1000)}:all=1[a{n}]")
    ot.append(f"[a{n}]"); n += 1
flt.append("".join(vt) + f"amix=inputs={len(vt)}:normalize=0:dropout_transition=0,apad=whole_dur={total:.2f},asplit=2[vo][k]")
flt.append("".join(ot) + f"amix=inputs={len(ot)}:normalize=0:dropout_transition=0,apad=whole_dur={total:.2f}[o0]")
flt.append("[o0][k]sidechaincompress=threshold=0.025:ratio=3:attack=50:release=600[o]")
flt.append(f"[vo][o]amix=inputs=2:normalize=0:dropout_transition=0,atrim=0:{total:.2f},alimiter=limit=0.9[mix]")
run(*inp, "-filter_complex", ";".join(flt), "-map", "[mix]", "-ar", "48000", f"{W}/mix.wav")
run("-i", f"{W}/picture.mp4", "-i", f"{W}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
    "-af", "loudnorm=I=-14:TP=-1.2:LRA=14", "-ar", "48000", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", f"{total:.3f}", OUT)
print("done", OUT, round(dur(OUT), 2), "LUFS", lufs(OUT))
~~~~


---
## FILE: EP07\movie\build_movie_pack.py
~~~~
# Builds MOVIE_SHOTLIST.csv, MOVIE_SCREENPLAY.md and review page (review\index.html + thumbs) from shots_data.py
import csv, os, re, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from shots_data import SHOTS
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(HERE)
RATE = 0.1585          # s per character (measured: 808.9 s / 5103 chars, EP07 narration)
TAIL = 0.6             # rule 27 tails
ADH = {"P":"प्रस्तावना","A1":"अध्याय 1 · मिथिला की ओर","A2":"अध्याय 2 · शिव का धनुष","A3":"अध्याय 3 · धरती की बेटी",
       "A4":"अध्याय 4 · पुष्प वाटिका","A5":"अध्याय 5 · धनुष भंग","A6":"अध्याय 6 · विवाह","S":"समापन"}
WHO = {"NAR":"कथावाचक","J":"जनक","VM":"विश्वामित्र","R":"राम","SG":"सीता","GAURI":"माँ गौरी (आवाज़)","D":"दशरथ","—":"संगीत"}
MUSIC = {"P":"M1","A1":"M2","A2":"M3","A3":"M4","A4":"M5","A5":"M6","A6":"M7","S":"M8"}

def secs(kind, text):
    if kind == "MU":
        m = re.search(r'(\d+(?:\.\d+)?) s', text); return float(m.group(1)) if m else 4.0
    n = len(re.sub(r'[\s,।?]', '', text)) * RATE
    return round(n * (1.15 if kind in ("ON","OFF") else 1.0) + (0.8 if kind in ("ON","OFF") else 0) + TAIL, 1)

rows = []; t = 0.0
for i, (adh, ln, kind, who, text, src, frame, note) in enumerate(SHOTS, 1):
    s = secs(kind, text); src2 = src.replace("RCM ", "RCM ≈")
    fid = frame.rstrip("*")
    if frame.startswith("NEW:"): fstat = "NEW frame"
    elif frame.endswith("*"): fstat = "planned, not made"
    else: fstat = "ready" if os.path.exists(os.path.join(EP, "frames", fid + "_start.png")) else "missing"
    rows.append(dict(shot="M%03d" % i, adhyay=adh, script_lines=ln, kind=kind, speaker=who, speaker_hi=WHO.get(who, who),
                     text=text, source=src2, frame=fid, frame_status=fstat, est_s=s, start=round(t, 1),
                     music=MUSIC[adh], note=note))
    t += s

with open(os.path.join(HERE, "MOVIE_SHOTLIST.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

def mmss(x): return "%d:%04.1f" % (x // 60, x % 60)
tot = t
cnt = {k: sum(1 for r in rows if r["kind"] == k) for k in ("N","ON","OFF","MU")}
spk = {}
for r in rows:
    if r["kind"] in ("ON","OFF"): spk.setdefault(r["speaker"], [0, 0.0]); spk[r["speaker"]][0] += 1; spk[r["speaker"]][1] += r["est_s"]
fst = {}
for r in rows: fst.setdefault(r["frame_status"], set()).add(r["frame"])
print("total %.1f s = %s, clips %d" % (tot, mmss(tot), len(rows)), cnt, {k: (v[0], round(v[1])) for k, v in spk.items()})
print({k: sorted(v) for k, v in fst.items()})

# ---------- markdown ----------
md = ["# EP07 MOVIE screenplay v1 (Opus, 29 Nov 2026) — Captain की OK के लिए",
      "स्रोत: EP07_script_v1.md (111 पंक्तियाँ, कुछ नहीं कटा) · data: movie\\shots_data.py · shot list: movie\\MOVIE_SHOTLIST.csv",
      "अनुमानित लंबाई **%s** (%d clips: कथावाचक %d, पात्र on-camera %d, पात्र की आवाज़ दूसरे दृश्य पर %d, सिर्फ़ संगीत %d)." % (mmss(tot), len(rows), cnt["N"], cnt["ON"], cnt["OFF"], cnt["MU"]),
      "Kinds: N = कथावाचक; ON = पात्र परदे पर बोलता है (lip-sync); OFF = पात्र की आवाज़, तस्वीर कुछ और; MU = सिर्फ़ संगीत/ध्वनि.",
      "Source: V = पहले जाँचा; M = याद से, final से पहले जाँचना; NR = नाट्य रूपांतरण. RCM दोहा संख्या ≈ (अनुमानित).", ""]
cur = None
for r in rows:
    if r["adhyay"] != cur:
        cur = r["adhyay"]; md += ["", "## " + ADH[cur] + "  (music " + MUSIC[cur] + ")", ""]
    md.append("- **%s** [%s] `%s` %s · %s · %.1f s · frame %s (%s) · %s%s" % (r["shot"], r["script_lines"], r["kind"], r["speaker_hi"],
              r["text"], r["est_s"], r["frame"], r["frame_status"], r["source"], (" · " + r["note"]) if r["note"] else ""))
md += ["", open(os.path.join(HERE, "VOICES_MUSIC.md"), encoding="utf-8").read()]
open(os.path.join(HERE, "MOVIE_SCREENPLAY.md"), "w", encoding="utf-8").write("\n".join(md))

# ---------- review page ----------
rv = os.path.join(HERE, "review"); os.makedirs(os.path.join(rv, "t"), exist_ok=True)
for fid in sorted({r["frame"] for r in rows if r["frame_status"] == "ready"}):
    out = os.path.join(rv, "t", fid + ".jpg")
    if not os.path.exists(out):
        im = Image.open(os.path.join(EP, "frames", fid + "_start.png")).convert("RGB"); im.thumbnail((480, 270)); im.save(out, quality=72)
E = html.escape
body = []; cur = None
for r in rows:
    if r["adhyay"] != cur:
        if cur: body.append("</section>")
        cur = r["adhyay"]; body.append('<section id="%s"><h2>%s <small>संगीत %s</small></h2>' % (cur, E(ADH[cur]), MUSIC[cur]))
    img = ('<img loading="lazy" src="t/%s.jpg" alt="%s">' % (r["frame"], r["frame"])) if r["frame_status"] == "ready" else \
          '<div class="ph">%s<br><b>%s</b></div>' % (E(r["frame"].replace("NEW:", "नया: ")), E(r["frame_status"]))
    body.append('<article class="k-%s">%s<div class="tx"><div class="meta"><b>%s</b> · पंक्ति %s · <span class="kd">%s</span> · <b class="who">%s</b> · %.1f s</div><p>%s</p><div class="src">%s%s</div></div></article>' % (
        r["kind"], img, r["shot"], E(r["script_lines"]), r["kind"], E(r["speaker_hi"]), r["est_s"], E(r["text"]), E(r["source"]),
        (" · " + E(r["note"])) if r["note"] else ""))
body.append("</section>")
spk_rows = "".join("<tr><td>%s</td><td>%d</td><td>%.0f s</td></tr>" % (E(WHO[k]), v[0], v[1]) for k, v in spk.items())
newf = sorted(fst.get("NEW frame", [])); planned = sorted(fst.get("planned, not made", []))
vm = open(os.path.join(HERE, "VOICES_MUSIC.md"), encoding="utf-8").read()
def md2html(s):
    out = []; tbl = False
    for l in s.splitlines():
        if l.startswith("|"):
            cells = [c.strip() for c in l.strip("|").split("|")]
            if set("".join(cells)) <= set("-: "): continue
            if not tbl: out.append('<div class="scroll"><table>'); tbl = True
            out.append("<tr>" + "".join("<td>%s</td>" % re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", E(c)) for c in cells) + "</tr>"); continue
        if tbl: out.append("</table></div>"); tbl = False
        if l.startswith("## "): out.append("<h3>%s</h3>" % E(l[3:]))
        elif l.startswith("# "): out.append("<h2>%s</h2>" % E(l[2:]))
        elif l.startswith("- "): out.append("<p class='li'>%s</p>" % re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", E(l[2:])))
        elif l.strip(): out.append("<p>%s</p>" % re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", E(l)))
    if tbl: out.append("</table></div>")
    return "\n".join(out)
page = open(os.path.join(HERE, "page_template.html"), encoding="utf-8").read()
page = page.replace("{{DUR}}", mmss(tot).split(".")[0]).replace("{{N}}", str(len(rows))).replace("{{CN}}", str(cnt["N"])) \
    .replace("{{CON}}", str(cnt["ON"])).replace("{{COFF}}", str(cnt["OFF"])).replace("{{CMU}}", str(cnt["MU"])) \
    .replace("{{SPK}}", spk_rows).replace("{{NEWF}}", E(", ".join(x.replace("NEW:", "") for x in newf))) \
    .replace("{{PLANNED}}", E(", ".join(planned))).replace("{{NNEW}}", str(len(newf) + len(planned))) \
    .replace("{{SHOTS}}", "\n".join(body)).replace("{{VM}}", md2html(vm))
open(os.path.join(rv, "index.html"), "w", encoding="utf-8").write(page)
print("ok", len(os.listdir(os.path.join(rv, "t"))), "thumbs")
~~~~


---
## FILE: EP07\prompts\make_fix_prompts.py
~~~~
"""make_fix_prompts.py: frame prompts for the Captain's 30 Nov corrections (FIX_*.txt). Reference = the named existing frame."""
import os
H = os.path.dirname(os.path.abspath(__file__))
TAIL = (" One single continuous shot showing one moment; photorealistic cinematic film still from a colossal-budget live-action "
        "Indian mythological epic: real skin with natural texture, real hair, real silk, cotton, gold and carved stone, motivated "
        "natural light, deep atmosphere, subtle film grain, full-bleed 16:9, NO black bars, no split screen, no text or writing anywhere. "
        "Ancient royal India: no stitched modern coats, no sherwani, no modern objects.")
HEAD = "Use the attached picture only for the faces, skin tones, hair and costumes of the same people; compose a NEW shot. "
HALL = (" Behind them an immense royal assembly hall of ancient Mithila, towering carved golden sandstone pillars, tiered galleries, "
        "silk banners and flower strings, PACKED with hundreds of seated kings in crowns, sages in saffron, courtiers and women watching, "
        "shafts of warm sunlight.")
P = {
 "FIX_G62": HEAD + "Side-on medium shot: the young prince (blue-grey skin, yellow silk) stands bare-necked with NO garland on him, head bowing "
            "slightly; facing him the princess in rose-pink silk holds one complete thick garland of white jasmine, red and orange flowers "
            "stretched open between both raised hands, just about to place it over his head. Only ONE garland exists in the picture." + HALL,
 "FIX_G61": HEAD + "Wide front shot: the princess in rose-pink silk walks slowly down a long red-carpeted aisle toward the camera, holding one "
            "complete thick garland of white jasmine, red and orange flowers in both hands, her women companions a few steps behind." + HALL,
 "FIX_M069": HEAD + "Medium shot: the young prince with hands folded stands beside the edge of a huge dark iron chest, asking permission with calm "
             "respectful eyes, looking slightly past the camera." + HALL,
 "FIX_G75": HEAD + "Wide ceremonial shot: the four royal couples of an ancient wedding walk in procession around a blazing square fire altar; the "
            "bridegrooms wear ancient royal silk dhotis, bare chests with silk upper cloths, gold armlets and crowns or hair knots; the brides "
            "wear red and gold silk with veils; first couple is the blue-grey prince and the princess; priests in white sit around the fire "
            "chanting with open palm-leaf manuscripts. A vast, magnificent flower-decked wedding pavilion with carved gilded pillars, hundreds "
            "of lamps and a large seated royal gathering.",
 "FIX_G46": HEAD + "The SAME small garden shrine as in the attached picture: same black stone goddess Gauri idol on the same white marble pedestal, "
            "same white marble pavilion and garden. Close shot of the idol, fully visible from head to base, wearing ONE complete unbroken thick "
            "garland of white jasmine, red and orange flowers hanging in a full loop from its neck; a small brass plate and lamp below. No people.",
 "FIX_G47": HEAD + "The SAME shrine, pavilion and garden as in the attached picture. The princess, still kneeling at the same spot before the same "
            "small black goddess idol, lifts in both hands ONE complete unbroken thick garland of white jasmine, red and orange flowers that has "
            "slipped down from the idol, holding it near her heart, eyes shining with astonished joy.",
}
for k, v in P.items():
    open(os.path.join(H, k + ".txt"), "w", encoding="utf-8").write(v + TAIL)
print(len(P))
~~~~


---
## FILE: EP07\prompts\make_fix_video_prompts.py
~~~~
"""make_fix_video_prompts.py: motion prompts for the 30 Nov correction shots (VID_*.txt)."""
import os, shutil, glob
H = os.path.dirname(os.path.abspath(__file__)); E = os.path.dirname(H)
PICK = dict(FIX_G47=1, FIX_G46=1, FIX_G75=1, FIX_M069=1, FIX_G62=0, FIX_G61=1, FIX_G41=1, FIX_G39H=2)
for k, i in PICK.items():
    f = sorted(glob.glob(os.path.join(E, "frames_alt", k, "*")))[i]
    shutil.copy(f, os.path.join(E, "frames", k + "_start.png"))
KEEP = " Start from this exact picture; faces, skin tones, costumes and objects stay exactly as in it. One continuous shot, no cuts."
NO = " No music, no narrator, no subtitles, no text on screen."
P = {
 "VID_G62": KEEP + " [00:00-00:04] The princess, her hands trembling a little with shyness, lowers the single flower garland over the bowed head of the prince. [00:04-00:08] The garland settles on his chest, he straightens and they look into each other's eyes; the packed court rises, joy on every face, petals fall. There is only one garland. Slow push-in. Sound: a swelling joyful murmur of a huge crowd and soft cloth rustle; no bells, no spoken words." + NO,
 "VID_G75": KEEP + " [00:00-00:05] The royal couples walk slowly in procession around the blazing sacred fire; the priests read from palm-leaf manuscripts and pour ghee into the flames with wooden ladles. [00:05-00:10] The camera arcs gently with the first couple as flower petals drift through shafts of light. Sound: priests chanting Vedic wedding mantras in unison and the crackle of the fire; no bells." + NO,
 "VID_M069": KEEP + " The young prince, hands folded, asks permission humbly, looking slightly past the camera, in natural clear Hindi, lips in sync, starting at once; behind him the huge assembly watches in tense silence with small natural movements. Very slow push-in. Voice: a gentle young man, clear sweet warm light baritone, soft and humble. He says exactly once: \"क्या मैं, इस श्रेष्ठ धनुष को, हाथ से छू सकता हूँ?\" Sound: only his voice in a great stone hall with a faint hushed crowd." + NO,
 "VID_G61": KEEP + " [00:00-00:08] The princess walks slowly and shyly down the red carpet toward the camera, holding the single garland in both hands, her companions following; hundreds of seated kings and sages turn their heads to watch her. The camera glides slowly backward. Sound: soft crowd murmur and delicate anklets; no bells." + NO,
 "VID_G47": KEEP + " [00:00-00:04] The kneeling princess gazes at the garland that has just slipped into her hands; her eyes widen in astonished joy. [00:04-00:10] She presses the garland to her heart, looks up gratefully at the small goddess idol, and bows her head, smiling with tears in her eyes. The idol stays completely still. Slow push-in. Sound: quiet garden birdsong and her soft breath; no bells, no spoken words." + NO,
 "VID_G46": KEEP + " [00:00-00:03] The flower garland rests complete on the small goddess idol, lamp flame flickering. [00:03-00:08] The whole garland slowly slides off the idol's shoulders and drops, unbroken, in front of it onto the marble pedestal. The idol itself does not move at all. Very slow push-in. Sound: hushed temple garden air, a soft rustle of petals as the garland falls; no bells." + NO,
 "VID_G41": KEEP + " [00:00-00:03] The two brothers quietly pick flowers. [00:03-00:05] The blue-skinned prince suddenly pauses, hearing faint anklets. [00:05-00:08] He slowly turns his head and shoulders right around toward the camera side, looking past it with wondering eyes; his brother keeps gathering flowers. Sound: morning birds, then the distant delicate chime of anklets and bangles growing a little nearer; no bells of a temple." + NO,
 "VID_G39H": KEEP + " [00:00-00:08] A slow majestic crane shot gliding forward over the lotus pond toward the white shrine as birds cross the golden sky; far away the princess and her companions walk along the path toward the shrine, coming nearer. The shrine stays on dry ground and never changes shape. Sound: morning birdsong and gentle breeze, very faint water near the pond; no bells." + NO,
}
for k, v in P.items():
    open(os.path.join(H, k + ".txt"), "w", encoding="utf-8").write(v.strip())
print(len(P))
~~~~


---
## FILE: EP07\movie\MOVIE_SCREENPLAY.md
~~~~
# EP07 MOVIE screenplay v1 (Opus, 29 Nov 2026) — Captain की OK के लिए
स्रोत: EP07_script_v1.md (111 पंक्तियाँ, कुछ नहीं कटा) · data: movie\shots_data.py · shot list: movie\MOVIE_SHOTLIST.csv
अनुमानित लंबाई **16:55.2** (115 clips: कथावाचक 68, पात्र on-camera 23, पात्र की आवाज़ दूसरे दृश्य पर 18, सिर्फ़ संगीत 6).
Kinds: N = कथावाचक; ON = पात्र परदे पर बोलता है (lip-sync); OFF = पात्र की आवाज़, तस्वीर कुछ और; MU = सिर्फ़ संगीत/ध्वनि.
Source: V = पहले जाँचा; M = याद से, final से पहले जाँचना; NR = नाट्य रूपांतरण. RCM दोहा संख्या ≈ (अनुमानित).


## प्रस्तावना  (music M1)

- **M001** [001] `N` कथावाचक · एक धनुष। इतना भारी, कि उसे लोहे की पेटी में रखकर, पाँच हज़ार बलवान पुरुष, खींचकर लाते थे। · 11.2 s · frame G01 (ready) · VR 1.67.4-5 V
- **M002** [002] `N` कथावाचक · बड़े-बड़े राजा आए। पर कोई, उसे उठा तक न सका। · 5.7 s · frame G02 (ready) · VR 1.66.18-19 V
- **M003** [003] `N` कथावाचक · और एक कन्या, जो किसी माँ की कोख से नहीं, धरती की गोद से प्रकट हुई थी। · 8.5 s · frame G03 (ready) · VR 1.66.13-14 V
- **M004** [004] `N` कथावाचक · उस धनुष और उस कन्या के बीच, एक पिता की प्रतिज्ञा थी। · 6.8 s · frame G04 (planned, not made) · VR 1.66.15 V
- **M005** [005] `ON` जनक · जो इस धनुष पर, डोरी चढ़ा देगा, वही मेरी बेटी का पति होगा। · 9.1 s · frame NEW:J_bow_close (NEW frame) · VR 1.66.26 V (NR wording) · Janaka alone, medium close, hand on the iron chest, looks into lens-side
- **M006** [006] `N` कथावाचक · और फिर एक दिन, मिथिला में, एक युवा राजकुमार ने, उस धनुष को छुआ। · 7.9 s · frame G05 (ready) · VR 1.67.16
- **M007** [007] `N` कथावाचक · विवाह पंचमी पर, आज की कथा, श्रीराम और सीता जी के विवाह की। · 7.4 s · frame G06 (ready) · —
- **M008** [—] `MU` संगीत · (title: कथा दीप · शिव धनुष और श्रीराम-सीता विवाह; series theme 6 s) · 6.0 s · frame G19 (ready) · — · title card over the bow
- **M009** [008] `N` कथावाचक · आप देख रहे हैं, कथा दीप। आइए, आज की कथा आरंभ करते हैं। · 6.6 s · frame G19 (ready) · —

## अध्याय 1 · मिथिला की ओर  (music M2)

- **M010** [009] `N` कथावाचक · अध्याय एक, मिथिला की ओर। महर्षि विश्वामित्र, अपने यज्ञ की रक्षा के लिए, राम और लक्ष्मण को, वन में ले गए थे। · 13.3 s · frame G07 (ready) · VR 1.29-30 M
- **M011** [010a] `N` कथावाचक · यज्ञ निर्विघ्न पूरा हुआ। तब महर्षि बोले, · 5.7 s · frame G07 (ready) · VR 1.30 M
- **M012** [010b-011] `ON` विश्वामित्र · राम, लक्ष्मण, अब चलो, मिथिला। वहाँ राजा जनक, एक महान यज्ञ कर रहे हैं। और वहाँ, एक अद्भुत धनुष रखा है। · 14.7 s · frame G08 (ready) · VR 1.31.6-8 M (NR wording) · Vishvamitra speaks; the princes only listen
- **M013** [012] `N` कथावाचक · रास्ते में, एक सूना आश्रम आया। गौतम ऋषि का आश्रम। · 6.5 s · frame G09 (ready) · VR 1.48 V
- **M014** [013] `N` कथावाचक · वहाँ, ऋषि के श्राप से, अहल्या, वर्षों से तप कर रही थीं। तीनों लोकों की आँखों से, ओझल। · 10.4 s · frame G10 (ready) · VR 1.48, 1.49.13 V
- **M015** [014] `N` कथावाचक · वाल्मीकि रामायण कहती है, राम के आते ही, वे दिखाई दीं। तप से दमकती हुई, सूर्य की प्रभा जैसी। · 11.4 s · frame G11 (planned, not made) · VR 1.49.13-16 V
- **M016** [015] `N` कथावाचक · और राम और लक्ष्मण, दोनों ने, आदर से, उनके चरण छुए। · 6.3 s · frame G12 (planned, not made) · VR 1.49.17 V
- **M017** [016] `N` कथावाचक · तुलसीदास जी ने, इसी प्रसंग को, शिला बनी अहल्या के उद्धार के रूप में, गाया है। · 9.8 s · frame G13 (ready) · RCM ≈1.210 V
- **M018** [017] `N` कथावाचक · वाल्मीकि कहते हैं, आकाश से फूल बरसे। दुंदुभियाँ बजीं। और गौतम ऋषि, अहल्या के साथ, फिर सुखी हुए। · 12.0 s · frame G14 (ready) · VR 1.49.19-21 V
- **M019** [—] `MU` संगीत · (flower rain + celestial drums, no voice, 4 s) · 4.0 s · frame G14 (ready) · VR 1.49.19 V · hold on the miracle
- **M020** [018] `N` कथावाचक · फिर वे पहुँचे, मिथिला। राजा जनक ने, विश्वामित्र का, आदर से स्वागत किया। · 9.2 s · frame G15 (planned, not made) · VR 1.50 V
- **M021** [019a] `N` कथावाचक · और पूछा, · 1.6 s · frame G15 (planned, not made) · VR 1.50.17 V
- **M022** [019b] `ON` जनक · मुनिवर, देवताओं जैसे तेजस्वी, ये दो राजकुमार कौन हैं? · 9.1 s · frame G18 (ready) · VR 1.50.17-22 V · Janaka alone (G18 = Janaka medium)
- **M023** [020-021] `ON` विश्वामित्र · राजन्, ये अयोध्या के राजा दशरथ के पुत्र हैं। राम और लक्ष्मण। और ये, उस श्रेष्ठ धनुष को, देखना चाहते हैं। · 15.6 s · frame G17 (planned, not made) · VR 1.50.23-24 M, 1.66.5-6 M (NR) · Vishvamitra medium close
- **M024** [022] `N` कथावाचक · राजा जनक ने, तब उस धनुष की, और अपनी बेटी की, कथा सुनाई। · 6.8 s · frame G16 (planned, not made) · VR 1.66.7 V

## अध्याय 2 · शिव का धनुष  (music M3)

- **M025** [023a] `N` कथावाचक · अध्याय दो, शिव का धनुष। · 3.3 s · frame G19 (ready) · —
- **M026** [023b] `OFF` जनक · यह धनुष, स्वयं भगवान शिव का है। · 5.6 s · frame G19 (ready) · VR 1.66.8-9 V · Janaka's voice over the bow
- **M027** [024] `OFF` जनक · बहुत पहले, दक्ष के यज्ञ में, देवताओं ने, शिव जी को, उनका भाग नहीं दिया था। · 11.2 s · frame G20 (ready) · VR 1.66.9-10 V · flash-back, Janaka's voice
- **M028** [025] `OFF` जनक · तब शिव जी ने, क्रोध में, यही धनुष उठाया। · 6.7 s · frame G21 (planned, not made) · VR 1.66.9 V · Shiva locked pictures; Shiva does not speak
- **M029** [026] `OFF` जनक · भयभीत देवताओं ने, उन्हें मनाया। और शिव जी प्रसन्न हुए। · 9.1 s · frame G22 (ready) · VR 1.66.11 V
- **M030** [027] `OFF` जनक · प्रसन्न होकर, उन्होंने यह धनुष, देवताओं को दे दिया। · 8.7 s · frame G23 (planned, not made) · VR 1.66.12 V
- **M031** [028-029] `OFF` जनक · और देवताओं ने, इसे हमारे पूर्वज, राजा देवरात के पास, धरोहर के रूप में रख दिया। देवरात, महाराज निमि से, छठी पीढ़ी में थे। · 17.8 s · frame G24 (ready) · VR 1.66.8 V, 1.66.12 M · 029 was 'वाल्मीकि कहते हैं'; now in Janaka's mouth, same fact
- **M032** [030] `OFF` जनक · तब से, यह धनुष, मिथिला में, पूजा जाता है। · 6.7 s · frame G25 (planned, not made) · VR 1.67.8 V

## अध्याय 3 · धरती की बेटी  (music M4)

- **M033** [031a] `N` कथावाचक · अध्याय तीन, धरती की बेटी। · 3.6 s · frame G26 (ready) · —
- **M034** [031b] `ON` जनक · मुनिवर, एक बार, यज्ञ भूमि तैयार करने के लिए, मैं खेत में हल चला रहा था। · 10.9 s · frame NEW:J_court_close (NEW frame) · VR 1.66.13 V · Janaka in court, telling; cut to field on next line
- **M035** [032] `OFF` जनक · तभी हल की नोक के पीछे, धरती में से, एक कन्या प्रकट हुई। · 8.7 s · frame G27 (ready) · VR 1.66.13 V
- **M036** [033] `OFF` जनक · हल से बनी रेखा को, सीता कहते हैं। इसीलिए, उसका नाम पड़ा, सीता। · 9.6 s · frame G27 (ready) · VR 1.66.13 M · second take of G27 (slow push-in)
- **M037** [034] `OFF` जनक · धरती से जन्मी, वह बेटी, मेरे घर में, पलकर बड़ी हुई। · 8.1 s · frame G28 (ready) · VR 1.66.14 V
- **M038** [035] `N` कथावाचक · विदेह के राजा की बेटी, इसलिए वैदेही। जनक की बेटी, इसलिए जानकी। · 8.0 s · frame G29 (ready) · common names · narrator explains the names
- **M039** [036] `OFF` जनक · जब वह बड़ी हुई, तो दूर-दूर से, राजा, उसका हाथ माँगने आए। · 8.9 s · frame G30 (ready) · VR 1.66.16 V
- **M040** [037-038] `ON` जनक · पर मेरी प्रतिज्ञा थी। मेरी बेटी, वीर्यशुल्का है। उसका विवाह, धन से नहीं, पराक्रम से होगा। · 13.8 s · frame G31 (ready) · VR 1.66.16, 1.67.23 V · 'यानी' dropped: Janaka says it plainly
- **M041** [039] `OFF` जनक · राजाओं की परीक्षा के लिए, यही धनुष लाया गया। पर उनका बल, बहुत छोटा निकला। · 11.4 s · frame G32 (ready) · VR 1.66.18-19 V
- **M042** [040] `OFF` जनक · अपमान से जलते राजाओं ने, एक साथ आकर, मिथिला को घेर लिया। · 9.1 s · frame G33 (ready) · VR 1.66.20-21 V
- **M043** [041] `OFF` जनक · पूरे एक वर्ष तक, मिथिला घिरी रही। सारे साधन, समाप्त होने लगे। · 9.8 s · frame G34 (ready) · VR 1.66.22 V
- **M044** [042] `OFF` जनक · तब मैंने, तप करके, देवताओं को प्रसन्न किया। · 7.4 s · frame G35 (ready) · VR 1.66.23 V
- **M045** [043] `OFF` जनक · देवताओं की दी हुई सेना के आगे, वे सारे राजा, हारकर, भाग गए। · 9.2 s · frame G36 (ready) · VR 1.66.23-24 V
- **M046** [—] `MU` संगीत · (battle swell settles into silence, 3 s) · 3.0 s · frame G36 (ready) · — · breath before Janaka's offer
- **M047** [044-045] `ON` जनक · मुनिवर, यदि राम, इस धनुष पर, डोरी चढ़ा दें, तो मैं अपनी अयोनिजा बेटी, सीता, राम को दे दूँगा। · 13.6 s · frame G37 (planned, not made) · VR 1.66.26 V; अयोनिजा 1.66.15 M · make G37 with Janaka alone in frame (one speaker)

## अध्याय 4 · पुष्प वाटिका  (music M5)

- **M048** [046] `N` कथावाचक · अध्याय चार, पुष्प वाटिका। यह प्रसंग, तुलसीदास जी के, रामचरितमानस में आता है। · 10.0 s · frame G39 (ready) · —
- **M049** [047] `N` कथावाचक · तुलसीदास जी लिखते हैं, अगली सुबह, राम और लक्ष्मण, गुरु की पूजा के लिए, फूल लेने, जनक की वाटिका में गए। · 12.6 s · frame G38 (planned, not made) · RCM ≈1.226-227 V
- **M050** [048] `N` कथावाचक · खिले हुए फूल, पक्षियों का कलरव, और सरोवर के किनारे, माँ गौरी का मंदिर। · 9.0 s · frame G39 (ready) · RCM ≈1.227 V
- **M051** [049] `N` कथावाचक · उसी समय, माता की आज्ञा से, सीता जी, सखियों के साथ, गौरी पूजन के लिए आईं। · 8.8 s · frame G40 (ready) · RCM ≈1.228 V
- **M052** [050] `N` कथावाचक · कंगन, करधनी और पायल की, मधुर ध्वनि सुनकर, राम ने मुड़कर देखा। · 7.9 s · frame G41 (planned, not made) · RCM ≈1.230 V
- **M053** [050+] `ON` राम · लक्ष्मण, यह कंगन और पायल की ध्वनि सुनो। जैसे कामदेव ने, विश्व-विजय का, डंका बजा दिया हो। · 13.6 s · frame NEW:R_garden_close (NEW frame) · RCM ≈1.230 M (NR Hindi of कंकन किंकिनि नूपुर धुनि सुनि) · ADDED line (Manas). Rama to Lakshmana, soft voice
- **M054** [051] `N` कथावाचक · और सीता जी ने भी, पहली बार, राम को देखा। · 5.0 s · frame G42 (ready) · RCM ≈1.232 V
- **M055** [052] `N` कथावाचक · तुलसीदास जी लिखते हैं, उस रूप को देखकर, पलकों ने भी, झपकना छोड़ दिया। · 8.8 s · frame G43 (ready) · RCM ≈1.232 V
- **M056** [052+] `ON` राम · भाई, यह वही जनक की बेटी हैं, जिनके लिए, धनुष यज्ञ हो रहा है। · 9.2 s · frame NEW:R_garden_close (NEW frame) · RCM ≈1.231 M (तात जनकतनया यह सोई) · ADDED line (Manas). same frame, second take
- **M057** [053] `N` कथावाचक · फिर सीता जी ने, राम को निहारा। और पिता की कठोर प्रतिज्ञा याद करके, उनका मन व्याकुल हो उठा। · 11.4 s · frame G44 (ready) · RCM ≈1.234 V
- **M058** [054] `N` कथावाचक · मंदिर में, सीता जी ने, माँ गौरी की स्तुति की। · 5.8 s · frame G45 (ready) · RCM ≈1.235 V
- **M059** [055] `ON` सीता · जय जय गिरिराज किशोरी। हे माँ, मेरे मन की बात, आप जानती हैं। · 9.2 s · frame G45 (ready) · RCM ≈1.235 M (जय जय गिरिबरराज किसोरी; मोर मनोरथु जानहु नीकें) · second take of G45, Sita alone at the idol, eyes closed then open
- **M060** [056] `N` कथावाचक · तुलसीदास जी लिखते हैं, भक्ति से प्रसन्न होकर, गौरी की मूर्ति मुस्कुराई। और उनकी माला, खिसककर गिर पड़ी। · 13.3 s · frame G46 (ready) · RCM ≈1.236 M (खसी माल मूरति मुसुकानी)
- **M061** [057a] `N` कथावाचक · और आशीर्वाद मिला। · 2.8 s · frame G46 (ready) · RCM ≈1.236 V
- **M062** [057b] `OFF` माँ गौरी (आवाज़) · जिस पर तुम्हारा मन रीझा है, वही सहज, सुंदर, साँवला वर, तुम्हें मिलेगा। · 11.1 s · frame G47 (ready) · RCM ≈1.236 chhand V (मनु जाहिं राचेउ...) · voice of the Goddess from the shrine; the idol does not move its lips
- **M063** [058] `N` कथावाचक · सीता जी का हृदय, आनंद से भर गया। · 4.2 s · frame G47 (ready) · RCM ≈1.236 V

## अध्याय 5 · धनुष भंग  (music M6)

- **M064** [059] `N` कथावाचक · अध्याय पाँच, धनुष भंग। वाल्मीकि रामायण कहती है, जनक की आज्ञा से, वह धनुष लाया गया। · 10.4 s · frame G48 (ready) · VR 1.67.1-3 V
- **M065** [060] `N` कथावाचक · लोहे की एक विशाल पेटी में, जिसे पाँच हज़ार बलवान पुरुष, बड़ी कठिनाई से, खींचकर ला रहे थे। · 11.4 s · frame G49 (ready) · VR 1.67.4-5 V
- **M066** [061] `ON` जनक · यही वह धनुष है, जिसे कोई राजा, झुका तक न सका। · 7.2 s · frame G50 (ready) · VR 1.67.8 V (जनकैरभिपूजितम् ... अशक्तैः पूरितुं)
- **M067** [062] `ON` विश्वामित्र · वत्स राम, इस धनुष को देखो। · 4.9 s · frame G51 (planned, not made) · VR 1.67.12 V · Vishvamitra alone
- **M068** [063a] `N` कथावाचक · राम ने पेटी खोली। और विनम्रता से पूछा, · 5.2 s · frame G52 (planned, not made) · VR 1.67.13 V
- **M069** [063b] `ON` राम · क्या मैं, इस श्रेष्ठ धनुष को, हाथ से छू सकता हूँ? · 8.0 s · frame NEW:R_hall_close (NEW frame) · VR 1.67.14 V (इदं धनुर्वरं दिव्यं संस्पृशामीह पाणिना) · Rama alone, hands folded
- **M070** [064a] `ON` जनक · अवश्य। · 2.3 s · frame G58 (ready) · VR 1.67.15 V · Janaka (reuse G58 framing, short take)
- **M071** [064b] `ON` विश्वामित्र · अवश्य, वत्स। · 3.0 s · frame G51 (planned, not made) · VR 1.67.15 V · Vishvamitra nods
- **M072** [065] `N` कथावाचक · वाल्मीकि कहते हैं, हज़ारों राजाओं के देखते-देखते, राम ने, वह धनुष, सहज ही उठा लिया। · 10.7 s · frame G53 (ready) · VR 1.67.16 V
- **M073** [066] `N` कथावाचक · उस पर डोरी चढ़ाई। और कान तक खींचा। · 4.6 s · frame G54 (ready) · VR 1.67.17 V
- **M074** [067] `N` कथावाचक · और तभी, बीच से, वह धनुष टूट गया। · 4.1 s · frame G55 (ready) · VR 1.67.17 M
- **M075** [—] `MU` संगीत · (thunder crack, then 1.5 s near-silence) · 1.5 s · frame G55 (ready) · VR 1.67.18 V · the break; no voice
- **M076** [068-069] `N` कथावाचक · उसकी आवाज़, जैसे आकाश से, वज्र गिरा हो। वहाँ खड़े सब लोग, उस ध्वनि से, मूर्छित होकर गिर पड़े। · 11.5 s · frame G56 (ready) · VR 1.67.18-19 V
- **M077** [070] `N` कथावाचक · केवल विश्वामित्र, जनक, और दोनों राजकुमार, खड़े रहे। · 6.9 s · frame G57 (planned, not made) · VR 1.67.19 M
- **M078** [071] `N` कथावाचक · जब सब होश में आए, तो जनक ने, हाथ जोड़कर कहा, · 5.5 s · frame G58 (ready) · VR 1.67.20 V
- **M079** [072] `ON` जनक · मुनिवर, मैंने दशरथ नंदन राम का, पराक्रम देख लिया। · 8.3 s · frame G58 (ready) · VR 1.67.21 V
- **M080** [073-074] `ON` जनक · मेरी बेटी सीता, राम को पति के रूप में पाकर, जनक कुल की कीर्ति बढ़ाएगी। मेरी प्रतिज्ञा, सत्य हुई। सीता, वीर्यशुल्का थी। · 17.8 s · frame G59 (ready) · VR 1.67.22-23 V
- **M081** [074+] `ON` जनक · मुनिवर, आपकी आज्ञा हो, तो मेरे मंत्री, तेज़ रथों पर, अयोध्या जाएँ, और राजा दशरथ को, आदर से यहाँ ले आएँ। · 15.3 s · frame G59 (ready) · VR 1.67.24-26 M (NR wording) · ADDED line (Valmiki). second take of G59
- **M082** [075] `N` कथावाचक · तुलसीदास जी लिखते हैं, धनुष टूटने की, उस घोर ध्वनि से, सारे लोक भर गए। · 8.8 s · frame G60 (ready) · RCM ≈1.261 V
- **M083** [076] `N` कथावाचक · और सीता जी, सखियों के साथ, जयमाला लेकर, धीरे-धीरे आगे बढ़ीं। · 7.9 s · frame G61 (ready) · RCM ≈1.263-264 M
- **M084** [077] `N` कथावाचक · संकोच से, हाथ काँप रहे थे। और उन्होंने वह माला, राम के गले में डाल दी। · 8.7 s · frame G62 (ready) · RCM ≈1.264 M
- **M085** [—] `MU` संगीत · (shehnai swell over the garland, 4 s) · 4.0 s · frame G62 (ready) · — · hold
- **M086** [078] `N` कथावाचक · आकाश से फूल बरसे। और पूरी मिथिला, जय-जयकार से, गूँज उठी। · 7.3 s · frame G63 (ready) · RCM ≈1.264-265 M

## अध्याय 6 · विवाह  (music M7)

- **M087** [079] `N` कथावाचक · अध्याय छह, विवाह। जनक के दूत, तेज़ रथों पर, अयोध्या पहुँचे। · 7.6 s · frame G64 (ready) · VR 1.68 V
- **M088** [079+] `ON` दशरथ · गुरुदेव, यह शुभ समाचार है। यदि आपको उचित लगे, तो कल ही, मिथिला चलें। · 10.5 s · frame NEW:D_throne_close (NEW frame) · VR 1.68.15-17 M (NR wording) · ADDED line (Valmiki). Dasharatha to Vasishtha
- **M089** [080] `N` कथावाचक · समाचार सुनकर, राजा दशरथ, गुरु वसिष्ठ और सेना के साथ, मिथिला चल पड़े। · 8.8 s · frame G65 (planned, not made) · VR 1.69.1-6 V
- **M090** [081] `N` कथावाचक · मिथिला में, दोनों राजाओं के कुलों की, पीढ़ियों का वर्णन हुआ। · 8.0 s · frame G66 (planned, not made) · VR 1.70-71 V
- **M091** [082] `ON` जनक · सीता, मैं राम को देता हूँ। और मेरी दूसरी बेटी, उर्मिला, लक्ष्मण को। · 10.5 s · frame G67 (planned, not made) · VR 1.71.21 V · make G67 with Janaka alone speaking
- **M092** [083] `N` कथावाचक · तब विश्वामित्र ने, एक और प्रस्ताव रखा। · 5.4 s · frame G68 (planned, not made) · VR 1.72.1 V
- **M093** [084-085a] `ON` विश्वामित्र · राजन्, आपके छोटे भाई कुशध्वज की बेटियाँ, मांडवी और श्रुतकीर्ति, भरत और शत्रुघ्न की, पत्नियाँ बनें। · 15.6 s · frame G68 (planned, not made) · VR 1.72.1-6 V; names M
- **M094** [085b] `N` कथावाचक · जनक ने, हाथ जोड़कर, स्वीकार कर लिया। · 4.9 s · frame G66 (planned, not made) · VR 1.72.14-16 V
- **M095** [086] `N` कथावाचक · वाल्मीकि कहते हैं, विवाह के लिए, फाल्गुनी नक्षत्र का, शुभ दिन चुना गया। · 9.3 s · frame G69 (ready) · VR 1.72.13 V
- **M096** [087] `N` कथावाचक · विवाह मंडप में, गुरु वसिष्ठ ने, विधि से, अग्नि में आहुतियाँ दीं। · 8.4 s · frame G70 (planned, not made) · VR 1.73.24-25 V
- **M097** [088-089] `N` कथावाचक · तब जनक ने, सीता को, अग्नि के सामने, राम के सम्मुख, खड़ा किया। और वे शब्द कहे, जो आज भी, कन्यादान में, याद किए जाते हैं। · 14.1 s · frame G71 (planned, not made) · VR 1.73.26 V
- **M098** [090] `ON` जनक · इयं सीता मम सुता, सहधर्मचरी तव। प्रतीच्छ चैनां भद्रं ते, पाणिं गृह्णीष्व पाणिना। · 13.1 s · frame G72 (planned, not made) · VR 1.73.27 V (second half M) · Sanskrit, slow, Janaka alone in frame
- **M099** [091] `ON` जनक · यह मेरी बेटी सीता है। आज से, यह धर्म के हर काम में, तुम्हारी सहचरी है। इसका हाथ, अपने हाथ में लो। · 14.2 s · frame G72 (planned, not made) · VR 1.73.27 V · second take
- **M100** [092] `OFF` जनक · यह पतिव्रता है, सौभाग्यवती है। और सदा, छाया की तरह, तुम्हारे साथ रहेगी। · 11.2 s · frame G73 (planned, not made) · VR 1.73.28 V · Janaka voice over Sita bride close-up
- **M101** [093] `N` कथावाचक · चारों भाइयों ने, अपनी-अपनी वधुओं का, हाथ थामा। · 6.3 s · frame G74 (ready) · VR 1.73.35 V
- **M102** [094] `N` कथावाचक · और अग्नि की, वेदी की, और राजा की, परिक्रमा की। · 5.8 s · frame G75 (ready) · VR 1.73.36 V
- **M103** [—] `MU` संगीत · (mangal geet / phere music, 8 s) · 8.0 s · frame G75 (ready) · VR 1.73.36 V · longer circling, Flow Music cue M7
- **M104** [095] `N` कथावाचक · वाल्मीकि कहते हैं, आकाश से, चमकते फूलों की, वर्षा हुई। · 7.1 s · frame G76 (ready) · VR 1.73.38 V
- **M105** [096] `N` कथावाचक · अप्सराएँ नाचीं, गंधर्वों ने गाया, और नगाड़े, बज उठे। · 6.9 s · frame G77 (ready) · VR 1.73.39-40 V
- **M106** [097] `N` कथावाचक · अयोध्या और मिथिला, दो कुल, एक हो गए। · 4.7 s · frame G78 (planned, not made) · —

## समापन  (music M8)

- **M107** [098] `N` कथावाचक · यह थी, श्रीराम और सीता जी के, विवाह की कथा। · 5.5 s · frame G79 (ready) · —
- **M108** [099] `N` कथावाचक · मान्यता है कि यह विवाह, मार्गशीर्ष मास के, शुक्ल पक्ष की पंचमी को हुआ। इसीलिए यह दिन, विवाह पंचमी कहलाता है। · 13.8 s · frame G80 (ready) · मान्यता
- **M109** [100] `N` कथावाचक · आज भी, अयोध्या में, और नेपाल के जनकपुर में, इस दिन, राम-सीता विवाह का उत्सव, धूमधाम से मनाया जाता है। · 12.6 s · frame G81 (ready) · general
- **M110** [101-103] `N` कथावाचक · पर इस कथा में, एक बात, बहुत ध्यान देने की है। जो धनुष, हज़ारों राजा, झुका तक न सके, उसे छूने से पहले भी, राम ने, अनुमति माँगी। · 14.9 s · frame G82 (ready) · VR 1.67.14 V
- **M111** [104] `N` कथावाचक · बल, जब विनम्रता के साथ आता है, तभी, वह पूजा जाता है। · 6.5 s · frame G83 (planned, not made) · —
- **M112** [105] `N` कथावाचक · और छाया की तरह साथ रहने का, जो वचन, उस दिन दिया गया, उसे सीता जी ने, वनवास में भी, निभाया। · 10.7 s · frame G84 (ready) · VR 1.73.28; Ayodhya Kanda
- **M113** [106-107] `N` कथावाचक · पर विवाह के बाद, अयोध्या लौटते हुए, रास्ते में, एक और परीक्षा खड़ी थी। हाथ में फरसा लिए, क्रोध से भरे, भगवान परशुराम। वह कथा, फिर कभी। · 16.3 s · frame G85 (ready) · VR 1.74-76 V
- **M114** [108-109] `N` कथावाचक · अगली कथा, गीता जयंती पर। कुरुक्षेत्र में, अर्जुन का मोह, और श्रीकृष्ण का उपदेश। जल्द ही, कथा दीप पर। · 12.5 s · frame G86 (ready) · —
- **M115** [110-111] `N` कथावाचक · यदि यह कथा आपके मन को छू गई हो, तो वीडियो को लाइक करें, कथा दीप को सब्सक्राइब करें, और कमेंट में लिखें, जय सिया राम। · 14.2 s · frame G63 (ready) · — · end card over the garland moment (reuse)

# आवाज़ें (हर पात्र की एक ही आवाज़, पूरे एपिसोड और आगे की कथाओं में भी)
पहली कोशिश: Flow में Character -> "Select a voice" (preset, male/female, pitch) + Ingredients mode, हमारे frame के साथ। Fallback: Frames clip में पात्र हिंदी बोले, फिर ElevenLabs Voice Changer (eleven_multilingual_sts_v2) से उसी पात्र की तय आवाज़ में बदलें। OFF वाले clips (पात्र परदे पर नहीं) सीधे ElevenLabs TTS से बन सकते हैं, Flow की ज़रूरत नहीं।

| पात्र | आवाज़ का स्वभाव | Flow preset में क्या चुनें | trial की पंक्ति (120 अक्षर के अंदर) |
|---|---|---|---|
| **कथावाचक** | वही Aakash Aryan (ElevenLabs, speed 0.90, stab 35, sim 80, style 35) | Flow में नहीं; पहले जैसा | — |
| **जनक** | ~55 वर्ष, शांत, गहरी पर कोमल baritone, ठहराव वाला, विनम्र अधिकार | Male, pitch थोड़ा नीचे, calm/warm | मुनिवर, देवताओं जैसे तेजस्वी, ये दो राजकुमार कौन हैं? |
| **विश्वामित्र** | वृद्ध, भारी, खुरदुरी, आदेश देती आवाज़, थोड़ी तेज़ गति; दशरथ से साफ़ अलग | Male, सबसे नीचा pitch, older/gravelly | राम, लक्ष्मण, अब चलो, मिथिला। वहाँ एक अद्भुत धनुष रखा है। |
| **राम** | युवा, साफ़, मधुर, गर्म light-baritone, धीमी और विनम्र | Male, बीच का pitch, young/gentle | क्या मैं, इस श्रेष्ठ धनुष को, हाथ से छू सकता हूँ? |
| **सीता** | युवा, कोमल, मीठी, साफ़; प्रार्थना में भाव | Female, बीच-ऊँचा pitch, soft | जय जय गिरिराज किशोरी। हे माँ, मेरे मन की बात, आप जानती हैं। |
| **माँ गौरी** | परिपक्व, शांत, ममता भरी; mix में हल्की गूँज (reverb) | Female, नीचा pitch, serene | जिस पर तुम्हारा मन रीझा है, वही सहज, सुंदर, साँवला वर, तुम्हें मिलेगा। |
| **दशरथ** | वृद्ध राजा, गर्म, हल्का कंपन, राजसी, आनंद में | Male, नीचा pitch, older/warm (विश्वामित्र से नरम) | गुरुदेव, यह शुभ समाचार है। यदि आपको उचित लगे, तो कल ही, मिथिला चलें। |

- लक्ष्मण, वसिष्ठ इस एपिसोड में नहीं बोलते (script में उनकी कोई पंक्ति नहीं); उनकी आवाज़ EP08+ में तय होगी।
- Test (MOVIE_PLAN): (1) Ingredients mode में हमारा start frame + voice वाला character काम करता है? (2) हिंदी उच्चारण साफ़? (3) दो clips में आवाज़ एक जैसी? हर पात्र की trial पंक्ति ऊपर; पहले जनक और राम (सबसे ज़्यादा पंक्तियाँ)।
- Mix: कथावाचक और पात्र दोनों -14 LUFS master पर; संगीत आवाज़ से 18-22 dB नीचे, आवाज़ आते ही duck (rule 10)।

# संगीत (Flow Music, instrumental; हर adhyay एक cue, ज़रूरत पर दो हिस्से)
| Cue | कहाँ | Flow Music prompt (English) | लंबाई |
|---|---|---|---|
| **M1** | प्रस्तावना + title | Epic Indian devotional film score: tanpura drone, bansuri melody, slow rising strings and deep temple drums, ends on a bright shankh-like swell; series title theme, instrumental, no vocals | 70 s |
| **M2** | अ.1 यात्रा, अहल्या | Gentle morning forest journey, bansuri and soft santoor, birdsong; turns mysterious and still at an empty ashram, then a radiant swell with celestial drums and bells; instrumental | 100 s |
| **M3** | अ.2 शिव धनुष (flash-back) | Dark ancient flash-back: deep drone, rudra veena, slow damaru, ominous low brass, anger that softens into calm reverence; instrumental | 70 s |
| **M4** | अ.3 धरती की बेटी | Tender sarangi over a golden field (birth from the earth), warm lullaby feel; then war drums and tension for a year-long siege; resolves into hopeful strings; instrumental | 150 s |
| **M5** | अ.4 पुष्प वाटिका | Romantic Indian garden at sunrise: santoor, soft sitar, light tabla, birds; temple bells and a gentle devotional swell at the Gauri shrine; instrumental | 130 s |
| **M6** | अ.5 धनुष भंग | Royal assembly, slow building tension with pakhawaj and low strings, rising to a peak, cut to silence (thunder in sound design), then triumphant shehnai and nagara for the bride's garland; instrumental | 160 s |
| **M7** | अ.6 विवाह | Indian royal wedding: shehnai, dhol, nagara; slow sacred section for the fire ritual and circling (mangal geet feel, wordless female chorus humming allowed), joyful finale; instrumental | 170 s |
| **M8** | समापन | Reflective bansuri over tanpura, returns to the series theme, warm ending | 90 s |

- मंगल गीत के शब्द: अभी कोई नहीं (किसी गीत के बोल copy नहीं करेंगे)। चाहें तो Claude अपने दो पंक्ति के बोल लिख दे और Flow Music पर हिंदी गायन test हो (verified नहीं)।
- धनुष टूटने की "वज्र" ध्वनि और ढोल/नगाड़े sound design से (clip की अपनी आवाज़ + library), संगीत नहीं।
~~~~
