# TEASER60 — build status (Mahabharat-Claude)
Tool: `_build/teaser.py` (`fetch` · `regen` · `sts` · `check` · `build`). Media: `04_Production/deliverables/TEASER60/` (git-ignored). Is file mein koi voice_id, key ya email nahi.

## Captain ke liye: clips kaise bhejein
* Naam = shot ID: `T06.mp4`, `T08.mp4` … (ON: T06 T08 T10 T11 T12 T13 T14). Baaki MU shots bhi isi naam se.
* Frames (clip se pehle): `T02_start.png` …, build mein halka zoom karke lagte hain.
* SFX zip (`TRL01_Audio_VO_SFX.zip`) chahiye, kyunki SFX ElevenLabs history mein nahi hote. Music: `M01_teaser.wav`.

## Har ON clip par kya hota hai
1. Clip ki audio → Voice Isolator (Vids ka music / shor hatana).
2. `tools/el_generate.py sts` → locked voice (`VOICE_CASTING_LIBRARY.csv`), ledger row ke saath.
3. Speech-to-text (Scribe, Hindi) → line se shabd-dar-shabd milaan → `sts_report.csv`: OK / CHECK (ear) / SPLICE TTS.
4. Build mein STS audio clip ke in-point ke saath sync rehti hai. Override: `edit.csv` (`shot,in_s,vo`).

## v01 (animatic) — kya jaancha (V), kya andaaza (A)
* (V) 60.00 s, 1920×1080, 24 fps; master −14.0 LUFS, true peak −1.5 dBTP.
* (V) Saari 12 lines ElevenLabs history ki v2 takes se kaati gayi. Har cut ko dobara STT se jaancha: 10 lines ka milaan ≥ 0.96.
* (V) **v2 ki har take mein shuru mein English tag bola gaya hai** ("Whispers, slowly…", "Thunder, unhurried…"). Kaatne mein woh hata diya gaya. T12 ki take mein sirf tag + shabd tha, isliye T10 / T12 "जितम्" ki nayi take bani, bina tag ke (6 chars).
  * `el_generate.py vo` ab v2 ko tags nahi bhejta.
* (V) STS ki poori chain ek nakli clip par chalakar jaanchi. STS ne "यह" ko "यही" bola, aur word-diff ne pakad liya.
* (A) T06 "दाश" ko STT "दास" sunta hai, T12 "जितम्" ko "जितन". Sanskrit hai, isliye kaan se pakka karna hoga.
* (A) T08 "पार्थ" ko STT "पाठ/part" likhta hai, aur T19 ka Sanskrit Latin mein aata hai. Ear check zaroori.
* Picture: sab slates hain (clip abhi nahi). SFX aur music abhi nahi hain.

## ⚠ Timing: lines shot se lambi (V — maapa hua, temp TTS par)
| Shot | Kind | Start | Slot s | Line s | Khatm | Agli line | |
|---|---|---|---|---|---|---|---|
| T02 | OFF | 1.0 | 10.0 | 14.5 | 15.5 | 11.0 | TAKRAAV |
| T07 | OFF | 15.0 | 2.0 | 4.3 | 19.3 | 17.0 | TAKRAAV |
| T08 | ON | 17.0 | 5.0 | 6.4 | 23.4 | 22.0 | TAKRAAV |
| T09 | OFF | 22.0 | 3.0 | 4.7 | 26.7 | 25.0 | TAKRAAV |
| T11 | ON | 26.0 | 3.0 | 5.1 | 31.1 | 29.0 | TAKRAAV |
| T14 | ON | 36.5 | 5.5 | 7.2 | 43.7 | (T15 shankh 42.0) | lamba |
| T22 | OFF | 57.5 | 2.5 | 4.5 | 62.0 | 60.0 | 60 s ke baad kat-ta hai |

T06, T10, T12, T13, T19 fit hain. ON lines ki asli lambai Vids ke clip se aayegi (A). OFF lines (T02, T07, T09, T22) ko fit karne ke liye 1.45–2.1× tez karna padega, jo bahut zyada hai.
**Captain tay karein:** shots.csv ka timing badlein, lines chhoti karein, ya OFF lines ko agle MU shots ke upar chalne dein. `shots.csv` maine nahi badla.
