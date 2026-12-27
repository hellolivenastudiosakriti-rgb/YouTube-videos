# TRAILER ABHI BANAO — step-by-step runbook (laptop ka Claude agent ya aap khud)
**Har step ka input ek file hai, output ek naam wali file.** Agent ko bas yeh file aur project folder do: "RUN_TRAILER_NOW.md ke steps 1–9 chalao, har step ke baad mujhe QC dikhao."

## Ab tak kya ho chuka hai (30 Nov 2026, cloud session)
| Cheez | Status | Kahan |
|---|---|---|
| Script, EDL, cards, subtitles, cut-downs | ✅ taiyaar | `Trailer/`, `build/TRL01_*` |
| **25 dialogue lines (ElevenLabs v4, 14 Voice Library voices)** | ✅ **bani hui** | audio zip `vo/` + `Audio/ledgers/TRL01_vo_ledger.csv` |
| **43 sound effects** (6 trailer hits + 37 film SFX) | ✅ **bane hue** | audio zip `sfx/` + `Audio/ledgers/TRL01_sfx_ledger.csv` |
| 70 reference images (41 character/group · 4 extras · 3 creatures · 22 locations) | ⏳ browser — step 2 | `build/TRL01_sheets_needed.md` |
| 64 film clips + 4 naye clips | ⏳ browser (Flow) — step 3–4 | `build/TRL01_pull_list.csv`, `build/<chapter>_prompts.md`, `build/TRL01_prompts.md` |
| 8 theme masters + 7 trailer cues | ⏳ browser (Flow Music) — step 6 | `03_Audio_Bible.md` §1, §2b |

Flow aur Flow Music ka koi public API nahi hai — yeh dono **aapke logged-in browser** mein hi chalenge. Isliye yahan se nahi ho sakte; laptop par chalenge.

## Step 0 — laptop agent ka token khatam: 3 raaste
1. **Sabse tez:** laptop par Claude Desktop app ya terminal mein project folder ke andar `claude` chalaiye — naya session isi repo ke saath. Agar aapka agent apne usage-limit par ruka hai, to reset ka samay app mein dikhta hai; tab tak step 2 ki images aap haath se bhi bana sakte hain (prompts copy-paste).
2. Agar aapka agent kisi **API key ke credit** par chalta hai (Anthropic / OpenRouter jaisa), to us account mein credit top-up karein — wahi token khatam hua hai.
3. **Haath se, abhi:** neeche ke steps khud browser mein. Prompts taiyaar hain, sirf copy-paste aur download.

## Step 1 — project laptop par
Zip kholiye, ya repo branch `ccr-43a322cd-rcdqbs` clone kijiye. Audio zip ko `MBH/TRL/TRL01/` mein kholiye.

## Step 2 — 70 reference images (sabse pehle; inke bina clips mein chehra badlega)
* File: `build/TRL01_sheets_needed.md`. Order wahi rakhein jo file mein hai (trailer mein pehle aane wala pehle).
* Tool: Flow ka image mode / Gemini image (Nano Banana). Har prompt bina badle paste karein.
* **Face rule:** kisi character ki doosri look banate samay us character ki **pehli approved sheet** attach karein (jaise `BHS_C` ke liye `BHS_A`).
* Save: `MBH/01_sheets/<ID>_v1_LOCKED.png`; location: `MBH/02_plates/<LOC_ID>_v1_LOCKED.png`.
* QC: `00_PRODUCTION_WORKFLOW.md` §6 (QC-A) — chehra, umar, kapde, koi text / halo nahi.

## Step 3 — 64 film clips (Flow / Veo 3.1)
* File: `build/TRL01_pull_list.csv` — har row ek film clip ID (jaise `P1C07S09-06.1`) aur uski prompt file.
* Us prompt file mein `**P1C07S09-06.1**` dhoondhiye → block copy → Flow mein:
  * **MODE `F2V`:** pehle sheet + plate se ek still keyframe banaiye (image), approve, phir Frames-to-Video.
  * **MODE `ING`:** "refs" mein likhi sheets + location plate Ingredients mein attach.
  * **MODE `T2V`:** sirf prompt.
* Har clip ke **2–3 takes** banaiye (TRAILER_BIBLE §8 ke 12 niyam se QC); sabse achha rakhiye.
* Download ka naam **clip ID hi**: `P1C07S09-06.1.mp4`. Phir:
  `python3 tools/provenance.py MBH/TRL/TRL01/pulls --tool "Google Flow (Veo 3.1)" --plan "<aapka plan>"`

## Step 4 — 4 naye clips
* `build/TRL01_prompts.md` mein `TRL01S07-04` (title plate) aur `TRL01S08-02` (slow-motion paasa), 2–2 takes.
* Naam `TRL01S07-04.1.mp4` …, phir `provenance.py` wahi command.

## Step 5 — on-camera lines ki awaaz (Method A, lip-sync drift 0)
* 18 lines screen par boli jaati hain: Veo clip mein hothon ke saath Hindi bolti hai. Us clip ki awaaz ko character ki locked voice mein badlein:
  `python3 tools/el_generate.py sts MBH/TRL/TRL01/dx VOX_12 MBH/TRL/TRL01/pulls/P1C07S09-06.1.mp4`
  (VOX ID har line ke saath `build/TRL01_vo_pull.csv` mein hai).
* 7 V.O. lines (aakaashvaani, Dhṛtarāṣṭra ka shlok, Kṛṣṇa ki do lines "मैं काल हूँ, …" (nayi record karni hain), Vaiśampāyana, Śakuni ki phusphusaahat) **seedhe audio zip ki `vo/` files** se.
* Zip ki 25 TTS files on-camera lines ke liye **guide track** bhi hain. Kisi clip ki STS kharab ho to TTS ko hothon par fit karke bhi chala sakte hain.
* Koi voice pasand na aaye: `Audio/VOICE_CASTING_LIBRARY.csv` mein `ALT_1` / `ALT_2` voice ID daaliye, us line ki file delete kijiye, `python3 tools/el_generate.py vo <dir>` dobara.

## Step 6 — music (Flow Music, browser)
1. Pehle **8 theme masters** (Audio Bible §1): THM_KALA, THM_FRAME, THM_MAIN, THM_SHAKUNI, THM_DRAUPADI, THM_VAN, THM_KARNA, THM_WAR. Har ek ka 2:30–3:00 master; ek approve.
2. Phir **7 trailer cues** (§2b, MUS_TRL_A…G): master upload → cue prompt → tempo → generate → extend / replace section → **stem split**.
3. Naam cue ID se (`MUS_TRL_B.wav`) → `provenance.py --tool "Google Flow Music (Lyria 3.5)"`.
4. **Title chant `MUS_P1C01_D`** ElevenLabs Music cue hai (film/TV use ke liye ElevenLabs Enterprise terms chahiye). Licence na ho to Flow Music mein "deep male choir singing five separated syllables, Ma… ha… bhaa… ra… ta" se banaiye.

## Step 7 — edit (DaVinci Resolve / Premiere)
* Timeline 24 fps, 3840×2160, 2.39 mask.
* `build/TRL01_EDL.md` ki har row TC par: clip, uska "use:" hissa.
* GFX cards (TRAILER_BIBLE §6) title plate par.
* 0:00 se pehle 5-second **disclaimer card** (`Legal/DISCLAIMERS.md` §1).

## Step 8 — "duniya ki sabse badi film" wala audio (mix)
* **Layer karein:**
  * har hit = `SFX_TRL_BRAAM` + music ka drum stem + sub (40–60 Hz)
  * shankh = clip ka shankh + zip ka shankh SFX
  * aakaashvaani = 3 layers (zip mein mix bhi hai)
* **Space:** dialogue par chhota hall reverb (sabha), bada reverb (Kurukṣetra), dry (Draupadī ka prashn — sannata ko paas lao).
* **Teen sannate sach mein khaali:** sirf room tone. Unke theek pehle music ka sabse ooncha pal.
* **Loudness:** –14 LUFS integrated, ≤ –1 dBTP; dialogue –20 LUFS short-term. Stems: DX · MX · FX · AMB · HITS.
* Details: TRAILER_BIBLE §4 (hit map) aur §9.

## Step 9 — upload se pehle
* `build/TRL01_subtitles_en.srt` aur `_hi.srt` attach.
* YouTube Studio mein **Altered or synthetic content: Yes**; description mein `Legal/DISCLAIMERS.md` §3.
* `Legal/RIGHTS_AND_PROVENANCE.md` §4 ki checklist: invoices, terms PDF, ledgers, master ka SHA-256, music ka unlisted Content-ID test.

## Ek nazar mein (trailer ke liye kya-kya)
| Cheez | Kitna | Status |
|---|---|---|
| Reference images | 70 | browser |
| Video clips | 64 film + 4 naye (2–3 takes har ek) | browser |
| VO | 25 lines (19 on-camera = STS + 6 V.O.) | ✅ TTS bani; STS clips ke baad |
| SFX | 43 | ✅ bane |
| Music | 8 masters + 7 cues (+ title chant) | browser |
| Cards | 8 + disclaimer | edit |
| ElevenLabs credits ab tak | ~5,900 (plan mein ~2.1 lakh baaki, reset 29 Dec) | — |
