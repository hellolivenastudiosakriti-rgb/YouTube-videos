# MAHABHARAT_HANDOFF — pilot: 60-second teaser (TEASER60)
Kathadeep wale Claude (laptop, "haath") ke liye. Kathadeep MASTER ke "महाभारत job pack" dhaanche mein. Is file mein koi password, API key, email, voice_id ya device id nahi.

## Faisle (Captain, 1 Dec 2026)
1. **Look:** har cheez 5000-crore level, ultra hyper-realistic, "saamne chal raha ho" jaisa. Itihaas ka yug (Iron Age) disclaimer mein likha jayega, picture mein bhavyata.
2. **Bhasha:** pehle Hindi; final ke baad baaki bhashayen.
3. **Awaaz:** Kṛṣṇa = Kathadeep ki Rāma wali awaaz. Kathadeep ki baaki awaazein bhi chalengi, bache hue pātron ki nayi.
4. **Platform:** **Google Vids**, 1080p. Omni 1.2 (5 Dec) aane ke baad hi video. Tab tak sirf frames, portraits, jagahen. **Ek jagah ek baar bani to har baar wahi** (sabha, chamber, maidan).
5. Trailer poora banega; **pehle yeh 60-s teaser** (Captain khud bana rahe hain).
6. Kathadeep ke locked chehre (Viṣṇu / Rāma = Kṛṣṇa, Sītā, Lakṣmaṇa…) wahi rahenge. Captain teaser ki character list Kathadeep se milayenge.

## Kram (Kathadeep niyam 9)
1. `jobs/TEASER60/character_bible.md`:
   * 15 pātra / samooh → portrait → Captain OK → LOCKED.
   * Draupadī (`DRP_C`) ke liye `DRP_A` ka chehra attach; vriddh Bhīṣma (`BHS_D`) ke liye `BHS_A` ka chehra attach (umar badle, chehra nahi).
2. `assets_bible.md`:
   * 7 jagahen × 3 plates (wide, reverse, detail).
   * 5 vastuen (paase, board, vedi, shankh, Gāṇḍīva) → LOCKED.
3. `prompts/frames/T02–T20.txt` → Flow image (Nano Banana, muft, x4):
   * Pehli line mein refs: portrait + jagah ka plate attach.
   * Best → `frames/<ID>_start.png`.
4. **5 Dec ke baad:** `prompts/video/T02–T20.txt` → Vids Omni 1.2 Animate, har file mein duration likhi hai.
5. Clips (shot ID naam se) Mahabharat-Claude ko → woh STS, SFX, music, build karega (`audio.md`).

## Files
| File | Kya |
|---|---|
| `jobs/TEASER60/shots.csv` | 24 rows (T00 disclaimer + T01–T22) — Kathadeep columns; start time, kind (N/ON/OFF/MU), text, CE source, music, refs |
| `jobs/TEASER60/character_bible.md` | pātra, portrait + full-body prompt |
| `jobs/TEASER60/assets_bible.md` | jagahen aur vastuen, plate prompts |
| `jobs/TEASER60/prompts/frames/*.txt` | 19 frame prompts (Kathadeep dhaancha) |
| `jobs/TEASER60/prompts/video/*.txt` | 19 Vids motion prompts (`[00:00-00:0x]`, ON = `says exactly`) |
| `jobs/TEASER60/audio.md` | lines (5 OFF bani hui), awaazon ka prastaav, SFX (43 bane), Flow Music prompt |
| `../04_Production/Trailer/` | poora 2:54 trailer: script, bible, EDL (yeh teaser usi ka CUT_60) |

## Budget (khaata-waar) — andaaza
* Frames: muft (Nano Banana). 19 shots × x4 + portraits + plates ≈ 150–200 images.
* Vids: 19 clips, Σ duration = **122 s**; retake 50% ke saath ≈ **180–200 s** = ek khaata (500 s / maah) mein poora. Kathadeep niyam 7: ek adhyaay = ek khaata. Kaunsa khaata — Captain tay karein.
* ElevenLabs: OFF lines ≈ 350 characters (bani); STS 7 clips — thoda sa.
* Flow Music: 1 cue (+ retry).

## Jaancha (V) / andaaza (A)
* (V) Har line ka CE shlok `shots.csv` mein. Har frame / clip prompt mein ON line film script se hubahu.
* (V) Teaser timing 60.0 s.
* (A) Vids Omni 1.2 Sanskrit (T06) theek bolega ya nahi; Omni 1.2 ki keemat / kota.
