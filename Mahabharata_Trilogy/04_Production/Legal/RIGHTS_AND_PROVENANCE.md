# RIGHTS & PROVENANCE — har asset ka "janm-praman"
**Maqsad:** jab million views aayein aur koi claim aaye (copyright strike, Content ID, AI-voice shikayat, dharmik shikayat), aap 10 minute mein saabit kar sakein:
* yeh kisne, kab, kis tool se, kis paid plan par banaya;
* aur ismein aapka apna rachnatmak yogdaan kya hai.

> Yeh kanooni salah nahi hai. Release se pehle ek IP / media lawyer (India) se ek baar yeh pack dikha dein. Har tool ki shartein badalti rehti hain — **jis din generate karein, us din ki terms ka PDF save karein.**

## 1. Kya-kya sambhaal kar rakhna hai (ek folder: `MBH/00_rights/`)
| # | Cheez | Kaise | Kyun |
|---|---|---|---|
| 1 | **Har tool ka subscription saboot** — har mahine ka invoice / receipt (Google One / Google AI plan jisme Flow aur Flow Music aate hain, ElevenLabs plan) | Har mahine invoice PDF download → `00_rights/invoices/<tool>/<YYYY-MM>.pdf` | Commercial use ke adhikaar paid plan se aate hain; *kis din* kaun sa plan tha, yahi saboot hai |
| 2 | **Terms ka snapshot** (Google generative-AI terms, Flow / Flow Music terms, ElevenLabs Terms + Voice Library terms, YouTube policies) | Generation wale din browser se "Save as PDF" → `00_rights/terms/<tool>_<YYYY-MM-DD>.pdf` | Baad mein terms badal jaayein to bhi us din ki shartein aapke paas |
| 3 | **ElevenLabs ledger** (har VO / SFX file) | `tools/el_generate.py` apne-aap likhta hai: model, voice ID, voice ka naam, plan, prompt/text, request ID, **history item ID**, SHA-256 | History item ID se ElevenLabs khud us generation ko apne record mein dhoondh sakta hai |
| 4 | **Flow (Veo) aur Flow Music ledger** (browser se bane clips / music) | Download karte hi file ka naam uske ID se: `P1C07S02-03.3.mp4`, `MUS_TRL_B.wav`. Phir `python3 tools/provenance.py <folder> --tool "Google Flow (Veo 3.1)" --plan "<plan>"` | Exact prompt + uska hash + file ka hash + tareekh + plan — ek row mein |
| 5 | **Flow project ke screenshots** | Har Flow project ka ek screenshot jisme prompt aur output dikhe; plus account page jisme plan dikhe | Browser tool ka apna "server record" aapke paas nahi hota; screenshot + hash hi saboot |
| 6 | **Human authorship log** (sabse zaroori) | Yeh repo khud: git history (har script, har badlaav, tareekh), bibles, EDL, edit project files, mix sessions | Kai deshon mein (jaise US Copyright Office) sirf AI se bani cheez par copyright nahi milta; **aapki script, chayan, kram, edit aur mix par milta hai**. India mein abhi spasht kanoon nahi — isliye apna yogdaan dikhane wala record hi aapki taakat hai |
| 7 | **Voice Library voices ki suchi** | `Audio/VOICE_CASTING_LIBRARY.csv` (voice ID, naam) + har voice ke Library page ka screenshot (licence / notice period dikhe) | Voice ka maalik voice hata bhi de, to notice period tak aapka adhikaar; saboot aapke paas |
| 8 | **Fonts** | Font file ke saath uska licence (Tiro / Noto = OFL) `00_rights/fonts/` | Title cards par commercial use |
| 9 | **Source text** | `SOURCES.md` — BORI CE se Hindi anuvaad / roopantar aapka apna; BORI ka text project mein nahi | Text ka praman aur attribution |
| 10 | **Final masters ke hash** | `sha256sum TRL01_master.mov > TRL01_master.sha256` aur YouTube upload ki tareekh | Kisi re-upload / chori par "pehle kisne banaya" ka saboot |

## 2. Tool-dar-tool — kya dhyaan rakhein
### Google Flow (Veo 3.1) — video
* Sirf paid plan wale account se generate karein. Usi account mein Flow projects ka naam chapter ID se rakhein (`P1C07`, `TRL01`).
* Google ki generative-AI terms ka us din ka PDF rakhein. Ownership aur commercial use wali line highlight karein.
* Veo ke outputs par Google ka SynthID watermark hota hai (dikhta nahi). Isse "AI-generated" saabit hona aasaan hai, isliye neeche wala YouTube disclosure hamesha ON rakhein.
* Kisi asli insaan ki shakal ya kisi dusri film / serial ke frame ko reference image mat banaiye. Hamare sheets apne bane LOOK hain — yahi suraksha hai.

### Google Flow Music — music
* Commercial use ki shart (plan tier) launch se pehle confirm karein. Yeh `03_Audio_Bible.md` §0 mein pehle se pending hai.
* Har cue ke saath ledger (tool #4) rakhein. Theme master ka bhi rakhein, kyunki har cue usi se bana hai.
* **Content ID:** AI music kabhi kisi maujooda gaane se milta-julta nikal sakta hai. Upload se pehle trailer ka music **unlisted** upload karke dekhein ki koi claim aata hai ya nahi.

### ElevenLabs — voices (TTS), SFX, Music
* Account abhi **Creator (paid) plan** par hai — 30 Nov 2026 ko API se jaancha. Plan ka screenshot aur invoice rakhein.
* **Voice Library voices:**
  * Paid plan par commercial use ki anumati hai; voice ka maalik voice hata sakta hai, par hamari chuni hui sab voices mein **notice period 730 din** hai (API se jaancha).
  * Film poore hone mein zyada samay lage, ya kisi voice par poora brand bane, to us character ki voice **Voice Design se apni** bana lein — woh aapki library mein rehti hai, kisi aur ki marzi par nahi.
* **Kisi jeevit vyakti (actor / neta) jaisi awaaz** na banaiye, na kisi ki copy maangiye.
* **ElevenLabs Music:** film / TV ke liye self-serve terms ke bahar hai, isliye project mein sirf 4 chant cues hain. Enterprise licence ke bina inhe Flow Music se badalne ka vikalp rakhein.
* **SFX:** paid plan par commercial use. Har file ledger mein hai.

### YouTube
* Upload karte samay **"Altered or synthetic content" = Yes** (YouTube Studio ka AI disclosure). Asli dikhne wale AI video par yeh disclosure zaroori hai.
* Description mein disclaimer (`DISCLAIMERS.md` §3) aur source line.
* Thumbnail par bhi wahi chehre jo film mein hain — koi asli vyakti nahi.

## 3. Is session mein jo bana — uska record (repo mein)
| Cheez | Ledger | Kitna |
|---|---|---|
| Trailer ki 25 film lines (ElevenLabs v4, 14 Voice Library voices; aakaashvaani = 3 voices ka layer) | `Audio/ledgers/TRL01_vo_ledger.csv` | 30 files (25 lines + 5 layers), ~1,250 credits |
| Trailer ke 43 sound effects (ElevenLabs Sound Effects) | `Audio/ledgers/TRL01_sfx_ledger.csv` | 43 files, ~4,650 credits |
| Account plan us samay | ledger ka `ACCOUNT_PLAN` column | creator (active) |

Audio files khud is repo mein nahi (bade binary). Woh alag zip mein diye gaye hain, aur ElevenLabs account ki **History** mein bhi hain — `HISTORY_ITEM_ID` se dhoondhein.

## 4. Release se pehle checklist
- [ ] Har tool ka invoice us mahine ka, `00_rights/invoices/`
- [ ] Terms PDF (generation ke din ke)
- [ ] `Audio/ledgers/*.csv` + Flow / Flow Music ka `ledger.csv` (provenance.py)
- [ ] Final master ka SHA-256
- [ ] Trailer aur har episode ke pehle disclaimer card (`DISCLAIMERS.md`)
- [ ] YouTube: altered-content disclosure ON, description disclaimer
- [ ] Music ka unlisted Content-ID test
- [ ] BORI attribution wording confirm (`00_PRODUCTION_WORKFLOW.md` pending #5)
- [ ] Lawyer ka ek review
