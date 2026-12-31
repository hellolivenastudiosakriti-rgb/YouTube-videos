# TRL01 · महाभारत — घोषणा ट्रेलर "प्रश्न" (0:00 – 2:54)
**Logline:** Ek andha raja andhere mein poochhta hai — *"unhone kya kiya, Sañjaya?"* Trailer us prashn ka uttar nahi deta; sirf prashnon ki ek zanjeer dikhata hai — Draupadī ka, Arjuna ka — aur ant mein ek hi uttar: **"मैं काल हूँ"**.

**Trailer ke teen niyam (compiler har build par jaanchta hai — `tools/mbx.py compile`):**
1. **Har frame film ka apna clip hai** — `PULL` row = film ka asli clip (SOURCE). Trailer ke liye sirf **do** naye shot generate hote hain (title plate aur ek slow-motion paasa). Koi naya chehra, koi nayi jagah nahi — isliye trailer aur film mein drift = 0, aur trailer ka koi bhi shot film se "gayab" nahi hoga.
2. **Har shabd film ka apna VO take hai** — har line par `VO = <scene> <line>`; text us film-line ka hi ansh (excerpt) hona chahiye, warna build fail. Nayi TTS = 0 characters. On-camera line sirf usi film clip par chal sakti hai jisme wahi line boli gayi hai (lip-sync drift = 0).
3. **Koi spoiler nahi** — koi mṛtyu, koi parinaam, koi "kisne kise maara" nahi. Sirf pratigyaen, prashn, aamne-saamne. (Neeche "Spoiler guardrails".)

| Act | TC | Kya mehsoos ho | Music |
|---|---|---|---|
| 0 · प्रश्न | 0:00–0:24 | andhera, ek paasa, ek andha raja — jigyaasa | SIL → MUS_TRL_A |
| I · प्रतिज्ञा | 0:24–0:59 | vachan aur chehre — vismay | MUS_TRL_B |
| II · सभा | 0:59–1:34 | paase tez, phir sannata — krodh | MUS_TRL_C → SIL → MUS_TRL_D |
| IIb · वन से संधि तक | 1:34–1:56 | aashcharya, phir dil tootna | MUS_TRL_E |
| III · शंख | 1:56–2:19 | vishaalta, rakt-chaap | MUS_TRL_F |
| IIIb · काल | 2:19–2:36 | sannata → brahmaand | SIL → MUS_TRL_G |
| Title | 2:36–2:48 | "महाभारत" | MUS_P1C01_D (film ka chant) |
| Stinger | 2:48–2:54 | ek phusphusaahat | SIL |

Design, colour, title cards, mix, cut-downs, CE source table: **`TRAILER_BIBLE.md`**. Shot-wise EDL, pull list aur subtitles build se bante hain: `build/TRL01_EDL.md`, `build/TRL01_pull_list.csv`, `build/TRL01_subtitles_en.srt`, `build/TRL01_subtitles_hi.srt`.

Table columns: `SEC` `=` = film clip ki lambai · `MODE` `PULL` film clip / `GFX` edit mein bana card / `T2V` naya shot · `CAMERA` (PULL mein) = film clip ka kaunsa hissa · `TC` = trailer mein screen time · `SOURCE` = film clip ID.

---

## TRL01S01 · ACT 0 — प्रश्न — "KIM AKURVATA, SAÑJAYA?" · ⏱ 0:24
- **LOC:** = (film clips)
- **CAST:** = (film clips)
- **CE:** 6.23.1; 6.15.72; card 1.2.9
- **HOOK:** Andhere mein ek paasa ludhakta hai; ek andha raja poochhta hai — "unhone kya kiya?" Aur andhere mein khadi ek lau Kurukṣetra ka sooraj ban jaati hai.
- **MUSIC:** MUS_TRL_S1 → MUS_TRL_A (in at 0:06.5)
- **SFX:** SFX_TRL_DICE_SLOW, SFX_DICE_RATTLE, SFX_DICE_CLACK, SFX_CONCH_FAR, SFX_TRL_WHOOSH, SFX_TRL_BRAAM
- **AMB:** SFX_AMB_ROOM_TONE, SFX_AMB_PALACE_NIGHT

| # | SEC | MODE | CAST | CAMERA | ACTION | LINES | SOUND | TC | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 01 | — | GFX | — | pure black, 2.39:1 bars | — | — | SFX_TRL_DICE_SLOW — the first bounce only, in total darkness | 0:00.0–0:02.0 | — |
| 02 | = | PULL | = | the dice turning between the long fingers; no face | — | L01 | SFX_DICE_RATTLE; L01 starts at 0:02.5, a whisper | 0:02.0–0:05.0 | P1C07S01-02 |
| 03 | = | PULL | = | the die lands and stops | — | L01 | SFX_DICE_CLACK, then the room holds its breath | 0:05.0–0:06.5 | P1C07S02-03 |
| 04 | = | PULL | = | black; far down in it one small flame, standing still | — | L01 | MUS_TRL_A: first sub pulse | 0:06.5–0:11.0 | P2C08S45-02 |
| 05 | = | PULL | = | the flame becomes the sun's edge over a dark line of men | — | L01 | L01 ends ~0:14 on "संजय"; SFX_CONCH_FAR at 0:14.5 | 0:11.0–0:16.0 | P2C08S45-03 |
| 06 | = | PULL | = | the same blind king by his one lamp, lost in thought | — | — | far rumble | 0:16.0–0:18.0 | P3C01S01-02 |
| 07 | = | PULL | = | the last three seconds of his line | — | L02 | — | 0:18.0–0:21.0 | P3C01S02-11 |
| 08 | — | GFX | — | molten-gold Devanagari over the title plate (see TRAILER_BIBLE §6) | CARD “कलि और द्वापर के संधिकाल में” ‖ EN “At the turn of two ages” | — | SFX_TRL_WHOOSH in, SFX_TRL_BRAAM on the full word | 0:21.0–0:24.0 | — |

**DIALOGUE**
- L01 · DHR_C (V.O.) · VOX_02 · [whispers, slowly] धर्मक्षेत्रे कुरुक्षेत्रे समवेता युयुत्सवः। मामकाः पाण्डवाश्चैव किमकुर्वत संजय॥ {CE 6.23.1 · VO = P2C08S45 L01}
- L02 · DHR_C · VOX_02 · [broken] संजय, वहाँ जो कुछ हुआ, सब मुझसे कहो। {CE 6.15.72 · VO = P3C01S02 L05}

**SUBTITLES**
- L01 · EN · On the field of dharma, on the field of the Kurus — my sons and the sons of Pandu, gathered and eager to fight: what did they do, Sanjaya?
- L01 · HI · धर्मक्षेत्र कुरुक्षेत्र में, युद्ध की इच्छा से इकट्ठे हुए मेरे और पांडु के पुत्रों ने क्या किया, संजय?
- L02 · EN · Sanjaya, tell me all that happened there.

---

## TRL01S02 · ACT I — प्रतिज्ञा — VOWS AND FACES · ⏱ 0:35
- **LOC:** = (film clips)
- **CAST:** = (film clips)
- **CE:** 1.94.88, 1.94.90; 1.103.13; 1.104.13 (the basket, image only); 1.126.9; 1.155.41–44; 1.216 (image only); 2.43 (image only)
- **HOOK:** Har chehra ek vachan ke saath aata hai — aur har vachan ke saath ek dhamaka.
- **MUSIC:** MUS_TRL_B
- **SFX:** SFX_PRESSURE_BOOM, SFX_FLOWER_FALL, SFX_SKY_VOICE_BED, SFX_KNOT_TIGHTEN, SFX_SACRIFICE_FIRE, SFX_GANDIVA_TWANG, SFX_FOREST_FIRE, SFX_DISCUS_ZING, SFX_POOL_SPLASH, SFX_TRL_SUBDROP, SFX_TRL_WHOOSH
- **AMB:** —

| # | SEC | MODE | CAST | CAMERA | ACTION | LINES | SOUND | TC | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 01 | = | PULL | = | the take with the Sanskrit vow (L07): from MCU into the ECU, granite stillness | — | L01 | MUS_TRL_B: heartbeat begins under the first word | 0:24.0–0:28.5 | P1C01S18-12 |
| 02 | = | PULL | = | every flame leans the same way; reeds flatten | — | — | SFX_PRESSURE_BOOM = hit 1 | 0:28.5–0:30.0 | P1C01S18-17 |
| 03 | = | PULL | = | white flowers falling on his shoulders and on the kings' upturned faces | — | L02 | SFX_FLOWER_FALL, SFX_SKY_VOICE_BED | 0:30.0–0:33.5 | P1C01S18-18 |
| 04 | = | PULL | = | her resolve, in her own mind (lips still), then she ties the band; cut on the knot | — | L03 | SFX_KNOT_TIGHTEN = hit 2 (music ducks to nothing for 0.5 s) | 0:33.5–0:36.0 | P1C02S33-04 |
| 05 | = | PULL | = | the basket on the sunrise river, from above | — | — | THM_KARNA bansuri phrase inside MUS_TRL_B | 0:36.0–0:38.0 | P1C02S38-01 |
| 06 | = | PULL | = | low angle, golden dust, the slow walk | — | — | the arena roar drops out | 0:38.0–0:39.5 | P1C03S45-05 |
| 07 | = | PULL | = | the push-in on "पार्थ!" to the end of "करूँगा" | — | L04 | hit 3 on "पार्थ" | 0:39.5–0:44.0 | P1C03S45-10 |
| 08 | — | GFX | — | molten-gold Devanagari over the title plate | CARD “एक वंश” ‖ EN “One bloodline” | — | SFX_TRL_WHOOSH, SFX_TRL_SUBDROP | 0:44.0–0:45.5 | — |
| 09 | = | PULL | = | 120 fps — she rises from the altar fire | — | L05 | SFX_SACRIFICE_FIRE, hit 4; the sky voice in many voices | 0:45.5–0:49.5 | P1C05S14-08 |
| 10 | = | PULL | = | the dark calm eyes finding five men "like fires under ash" | — | — | MUS_TRL_B: choir enters | 0:49.5–0:51.0 | P1C05S25-04 |
| 11 | = | PULL | = | he draws the new bow | — | — | SFX_GANDIVA_TWANG = hit 5 | 0:51.0–0:52.5 | P1C06S03-07 |
| 12 | = | PULL | = | the discus screams out of the burning forest and returns to his hand | — | — | SFX_DISCUS_ZING, SFX_FOREST_FIRE | 0:52.5–0:54.0 | P1C06S10-02 |
| 13 | = | PULL | = | the empty crystal hall, wide | — | — | MUS_TRL_B peak | 0:54.0–0:55.5 | P1C06S45-01 |
| 14 | = | PULL | = | he steps where there is water | — | — | SFX_POOL_SPLASH; music stops dead | 0:55.5–0:56.5 | P1C06S45-03 |
| 15 | = | PULL | = | the brothers laughing | — | — | laughter echoing in the empty hall | 0:56.5–0:57.5 | P1C06S45-05 |
| 16 | = | PULL | = | ECU — water dripping from his face; the laughter cuts out | — | — | silence | 0:57.5–0:59.0 | P1C06S45-06 |

**DIALOGUE**
- L01 · BHS_A · VOX_01A · [slowly, each word a stone] अद्य प्रभृति मे दाश ब्रह्मचर्यं भविष्यति। {CE 1.94.88 · VO = P1C01S18 L07}
- L02 · VO (sky) · VOX_24 · [whispers, many voices, from above] भीष्म… यह भीष्म है… भीष्म… {CE 1.94.90 · VO = P1C01S18 L10}
- L03 · GAN_A (V.O.) · VOX_17A · [very quiet, final] मैं अपने पति से आगे नहीं बढ़ूँगी। {CE 1.103.13 · VO = P1C02S33 L03}
- L04 · KRN_B · VOX_09 · [thunder, unhurried] पार्थ! जो कुछ तुमने किया है — वह सब मैं इन सबके सामने उससे बढ़कर करूँगा। {CE 1.126.9 · VO = P1C03S45 L05}
- L05 · VO (sky) · VOX_24 · [many voices, dark] सब स्त्रियों में श्रेष्ठ यह कृष्णा — क्षत्रियों का क्षय करेगी। {CE 1.155.44 · VO = P1C05S14 L08}

**SUBTITLES**
- L01 · EN · From this day on, fisher-chief, I shall live a celibate.
- L01 · HI · आज से, दाश, मेरा जीवन ब्रह्मचर्य में बीतेगा।
- L02 · EN · Bhishma… He is Bhishma — the Terrible… Bhishma…
- L03 · EN · I will not rise above my husband.
- L04 · EN · Partha! All that you have done — I will do better, before them all.
- L05 · EN · Best of all women, this dark one will bring the kshatriyas to their end.

---

## TRL01S03 · ACT II — सभा — "जितम्" · ⏱ 0:35
- **LOC:** = (film clips)
- **CAST:** = (film clips)
- **CE:** 2.51.3; 2.53.25; 2.58.27, 2.58.31, 2.58.37, 2.58.43; 2.60.7; 2.60.9 (image only); 2.61.40–41, 2.61.48 (image only); 2.61.46
- **HOOK:** Paase ki taal tez hoti jaati hai — "jitam… jitam… jitam!" — aur phir ek aurat ka sawaal poori sabha ko chup kara deta hai.
- **MUSIC:** MUS_TRL_C → MUS_TRL_S2 (1:18–1:25.5) → MUS_TRL_D
- **SFX:** SFX_DICE_RATTLE, SFX_DICE_CLACK, SFX_CROWD_GASP, SFX_CLOTH_DRAG, SFX_CLOTH_PILE, SFX_TRL_BRAAM, SFX_TRL_SUBDROP, SFX_TRL_WHOOSH
- **AMB:** SFX_AMB_COURT, SFX_AMB_ROOM_TONE

| # | SEC | MODE | CAST | CAMERA | ACTION | LINES | SOUND | TC | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 01 | = | PULL | = | the take with L02, the dice in his palm — only its first half | — | L01 | SFX_DICE_RATTLE under his voice; MUS_TRL_C starts on "बाण" | 0:59.0–1:02.0 | P1C06S50-03 |
| 02 | — | GFX | — | molten-gold Devanagari over the title plate | CARD “दो पक्ष” ‖ EN “Two sides” | — | SFX_TRL_WHOOSH, SFX_TRL_BRAAM | 1:02.0–1:03.0 | — |
| 03 | = | PULL | = | the hall of a thousand pillars, gold and beryl, packed | — | — | SFX_AMB_COURT | 1:03.0–1:05.5 | P1C07S01-01 |
| 04 | = | PULL | = | the first soft "जितम्", only its last word | — | L02 | SFX_DICE_CLACK on the beat | 1:05.5–1:06.5 | P1C07S02-02 |
| 05 | = | PULL | = | the king's own face, on the last word of L08 | — | L03 | SFX_DICE_CLACK | 1:06.5–1:08.5 | P1C07S05-12 |
| 06 | = | PULL | = | the slow push-in, first words of L01 | — | L04 | the groove thins under him | 1:08.5–1:11.5 | P1C07S06-01 |
| 07 | = | PULL | = | the first and last words of L03 only | — | L05 | MUS_TRL_C at 132 BPM | 1:11.5–1:15.0 | P1C07S06-08 |
| 08 | = | PULL | = | the elders, aghast | — | — | SFX_CROWD_GASP | 1:15.0–1:16.0 | P1C07S07-02 |
| 09 | = | PULL | = | the die, last bounce | — | — | SFX_DICE_CLACK | 1:16.0–1:16.5 | P1C07S07-06 |
| 10 | = | PULL | = | "जितम्!" — then hard cut | — | L06 | SFX_TRL_SUBDROP; MUS_TRL_C hard stop | 1:16.5–1:18.0 | P1C07S07-07 |
| 11 | = | PULL | = | absolutely still; L06, from "सभा में" to "या मुझे?" | — | L07 | MUS_TRL_S2 — silence, room tone only | 1:18.0–1:24.0 | P1C07S09-06 |
| 12 | = | PULL | = | motionless, as if lifeless | — | — | silence | 1:24.0–1:25.5 | P1C07S09-08 |
| 13 | = | PULL | = | the cloth pulled, faster and faster | — | — | SFX_CLOTH_DRAG; MUS_TRL_D sarangi cry | 1:25.5–1:27.0 | P1C07S15-02 |
| 14 | = | PULL | = | the mountain of cloth; he sits down, exhausted | — | — | SFX_CLOTH_PILE | 1:27.0–1:28.5 | P1C07S15-08 |
| 15 | = | PULL | = | the vow (L04), from "यदि" to the end | — | L08 | MUS_TRL_D builds; one gigantic drum hit on "पीऊँ" | 1:28.5–1:34.0 | P1C07S15-06 |

**DIALOGUE**
- L01 · SHK_B · VOX_11 · [soft, amused] दाँवों को मेरे धनुष जानो, पासों को मेरे बाण। {CE 2.51.3 · VO = P1C06S50 L02}
- L02 · SHK_B · VOX_11 · [soft] जितम्। {CE 2.53.25c · VO = P1C07S02 L03}
- L03 · YUD_S · VOX_05 · [hollow] …स्वयं। {CE 2.58.27 · VO = P1C07S05 L08}
- L04 · SHK_B · VOX_11 · [silk] तुम्हारी प्रिय देवी अभी बची है… {CE 2.58.31 · VO = P1C07S06 L01}
- L05 · YUD_S · VOX_05 · ऐसी ही पांचाली से… लो, सौबल, मैं दाँव खेलता हूँ। {CE 2.58.37 · VO = P1C07S06 L03}
- L06 · SHK_B · VOX_11 · [almost a whisper] जितम्! {CE 2.58.43c · VO = P1C07S07 L05}
- L07 · DRP_J · VOX_12 · [blade] सभा में उस जुआरी से पूछो: …पहले तुमने किसे हारा, अपने को या मुझे? {CE 2.60.7 · VO = P1C07S09 L06}
- L08 · BHM_T · VOX_06 · [each word a hammer] यदि युद्ध में इस पापी… की छाती बलपूर्वक चीरकर उसका रक्त न पीऊँ! {CE 2.61.46 · VO = P1C07S15 L04}

**SUBTITLES**
- L01 · EN · Without a war, all his fortune is yours.
- L02 · EN · Won.
- L03 · EN · …myself.
- L04 · EN · One stake is left — your beloved queen.
- L05 · EN · Such is Panchali — and her I stake, Saubala.
- L06 · EN · Won!
- L07 · EN · Ask that gambler in the hall: whom did you lose first — yourself, or me?
- L08 · EN · …if in battle I do not tear open the chest of this sinner by force, and drink his blood!

---

## TRL01S04 · ACT IIb — वन से संधि तक — "SUĪ KĪ NOK" · ⏱ 0:22
- **LOC:** = (film clips)
- **CAST:** = (film clips)
- **CE:** 3.40 (image only); 3.149 (image only); 5.80.36; 5.125.26; 5.142 (image only); 5.144.22
- **HOOK:** Devta se bhidant, pahaad jitna Hanumān — aur phir teen vaakya jo yuddh ko tay kar dete hain: ek kesh, ek suī, ek maa.
- **MUSIC:** MUS_TRL_E
- **SFX:** SFX_ARROW_VOLLEY, SFX_EARTH_TREMOR, SFX_TRL_SUBDROP
- **AMB:** SFX_AMB_HIMALAYA

| # | SEC | MODE | CAST | CAMERA | ACTION | LINES | SOUND | TC | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 01 | = | PULL | = | the immense radiant hunter stepping out of the trees | — | — | SFX_AMB_HIMAVAT_FOREST; MUS_TRL_E strings | 1:34.0–1:35.5 | P2C02S08-01 |
| 02 | = | PULL | = | arrows vanishing into him | — | — | SFX_ARROW_VOLLEY | 1:35.5–1:36.5 | P2C02S09-05 |
| 03 | = | PULL | = | the cloud shadow sweeping the valley — the form that leapt the ocean | — | — | SFX_EARTH_TREMOR | 1:36.5–1:38.5 | P2C03S37-06 |
| 04 | = | PULL | = | her left hand gathers the hair: blue-black, bright as a great snake | — | — | — | 1:38.5–1:39.5 | P2C07S53-01 |
| 05 | = | PULL | = | the take with L01: the hair held out between them; cut out "कमलनयन" and "जब-जब… चाहो" | — | L01 | MUS_TRL_E drops to a single bansuri | 1:39.5–1:43.5 | P2C07S53-02 |
| 06 | = | PULL | = | very calm, the two fingers beside his eye; L04 without "माधव" | — | L02 | SFX_TRL_SUBDROP after "जाएगी" | 1:43.5–1:48.0 | P2C07S68-08 |
| 07 | = | PULL | = | an old woman in the shade of his upper cloth, waiting behind him | — | — | noon heat shimmer | 1:48.0–1:49.0 | P2C08S09-04 |
| 08 | = | PULL | = | the whole take (L05) | — | L03 | MUS_TRL_E: THM_KARNA brass chord held under the last word | 1:49.0–1:56.0 | P2C08S11-06 |

**DIALOGUE**
- L01 · DRP_F · VOX_12 · [holding out the hair] इन्हें दुःशासन के हाथ ने खींचा था। … इन्हें याद रखना। {CE 5.80.36 · VO = P2C07S53 L01}
- L02 · DUR_D · VOX_10 · [very calm] तीखी सुई की नोक जितनी भूमि को बेध सके, हमारी उतनी भी भूमि पांडवों के लिए नहीं छोड़ी जाएगी। {CE 5.125.26 · VO = P2C07S68 L04}
- L03 · KRN_U · VOX_09 · [very quiet] यशस्विनी, आपके पाँच पुत्र कभी नष्ट नहीं होंगे: अर्जुन के बिना, पर कर्ण समेत; या अर्जुन समेत, और मैं मारा गया। {CE 5.144.22 · VO = P2C08S11 L05}

**SUBTITLES**
- L01 · EN · Duhshasana's hand dragged this hair… Remember it.
- L02 · EN · As much earth as the point of a sharp needle can pierce — not even that much will we give up to the Pandavas.
- L03 · EN · Glorious one, your five sons will never be lost: without Arjuna, but with Karna; or with Arjuna, and I am slain.

---

## TRL01S05 · ACT III — शंख — KURUKṢETRA · ⏱ 0:23
- **LOC:** = (film clips)
- **CAST:** = (film clips)
- **CE:** cards 1.2.10, 11.13.8 / 15.16.3; 6.23.12–15 (image only); 7.34.19; 7.28 (image only); 7.138.26–29 (image only); 7.150.59 (image only); 8.63.3–8, 30–38, 72 (image only); 9.56.1–5 (image only)
- **HOOK:** Shankh. Aur phir woh sab jo is dharti ne kabhi ek saath nahi dekha — chakravyūha upar se, parvat jaisa haathi, raat mein hazaaron deepak, aakaash mein ek rākṣasa, do rath aamne-saamne.
- **MUSIC:** MUS_TRL_F
- **SFX:** SFX_CONCH_BHISHMA, SFX_CONCH_TUMULT_KURU, SFX_CONCH_PANCAJANYA, SFX_CONCH_DEVADATTA, SFX_CONCH_PAUNDRA, SFX_CHARIOT_ROLL, SFX_ELEPHANT_TRUMPET, SFX_TORCH, SFX_RAKSHASA_ROAR, SFX_THUNDER_CLEAR, SFX_MACE_CLASH, SFX_TRL_BRAAM, SFX_TRL_SUBDROP, SFX_TRL_WHOOSH, SFX_TRL_RISER
- **AMB:** SFX_AMB_KURU_DAWN

| # | SEC | MODE | CAST | CAMERA | ACTION | LINES | SOUND | TC | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 01 | — | GFX | — | molten-gold Devanagari over the title plate | CARD “अठारह अक्षौहिणी” ‖ EN “Eighteen armies” | — | SFX_TRL_WHOOSH, SFX_TRL_BRAAM | 1:56.0–1:57.5 | — |
| 02 | = | PULL | = | two oceans of men in grey light, waiting for one and the same sun | — | — | SFX_AMB_KURU_DAWN | 1:57.5–1:59.5 | P2C08S43-03 |
| 03 | = | PULL | = | the old man roars like a lion, and lifts the conch | — | — | SFX_CONCH_BHISHMA, then SFX_CONCH_TUMULT_KURU; MUS_TRL_F slams in | 1:59.5–2:01.5 | P2C08S46-01 |
| 04 | = | PULL | = | the great car with white horses; Kṛṣṇa's conch, Arjuna's behind it | — | — | SFX_CONCH_PANCAJANYA, SFX_CONCH_DEVADATTA | 2:01.5–2:03.0 | P2C08S46-03 |
| 05 | = | PULL | = | Pauṇḍra | — | — | SFX_CONCH_PAUNDRA | 2:03.0–2:04.0 | P2C08S46-05 |
| 06 | — | GFX | — | molten-gold Devanagari over the title plate | CARD “अठारह दिन” ‖ EN “Eighteen days” | — | SFX_TRL_SUBDROP | 2:04.0–2:05.0 | — |
| 07 | = | PULL | = | from above it is plain: a red wheel, a golden hub, a thousand spokes | — | — | SFX_CHARIOT_ROLL; J-cut: the voice of L01 begins here, its first four words lie over the wheel | 2:05.0–2:07.0 | P3C04S50-07 |
| 08 | = | PULL | = | the whole take (L01); on camera from "मेरे पिता ने" to the end | — | L01 | MUS_TRL_F dips to a low pulse under him | 2:07.0–2:12.0 | P3C04S52-02 |
| 09 | = | PULL | = | the colossal painted elephant scattering the host | — | — | SFX_ELEPHANT_TRUMPET; MUS_TRL_F slams back | 2:12.0–2:13.5 | P3C02S39-05 |
| 10 | = | PULL | = | lamps on elephants, cars and horses; two lights spread towards each other, and meet; one sees the edge of the earth | — | — | SFX_TORCH | 2:13.5–2:15.0 | P3C05S80-08 |
| 11 | = | PULL | = | a giant in the night, up like a wave of the sea | — | — | SFX_RAKSHASA_ROAR | 2:15.0–2:16.0 | P3C05S87-04 |
| 12 | = | PULL | = | the sky takes sides: a flock of birds turns one way, the grass bends the other way, toward white horses | — | — | SFX_THUNDER_CLEAR | 2:16.0–2:17.0 | P3C06S90-01 |
| 13 | = | PULL | = | two chariots like suns, at both white horses | — | — | SFX_TRL_RISER starts | 2:17.0–2:17.5 | P3C06S88-05 |
| 14 | = | PULL | = | the two men look at each other | — | — | riser | 2:17.5–2:18.0 | P3C06S90-10 |
| 15 | = | PULL | = | two maces meeting, sparks — cut on the spark | — | — | SFX_MACE_CLASH; riser peaks → HARD CUT | 2:18.0–2:19.0 | P3C07S37-01 |

**DIALOGUE**
- L01 · ABH_A · VOX_41 · [quite simply; he does not hide it, he does not dwell on it] व्यूह तोड़ने का उपाय मेरे पिता ने मुझे सिखाया है। पर किसी आपत्ति में मैं बाहर नहीं निकल सकता। {CE 7.34.19 · VO = P3C04S52 L01}

**SUBTITLES**
- L01 · EN · My father taught me how to break into the formation. But if danger comes, I cannot get out.

---

## TRL01S06 · ACT IIIb — काल — "KĀLO 'SMI" · ⏱ 0:17
- **LOC:** = (film clips)
- **CAST:** = (film clips)
- **CE:** 6.23.30 (image only); 6.23.32; 6.33.12 (image only); 6.33.32; 6.40.73 (image only — Gāṇḍīva lifted)
- **HOOK:** Duniya ka sabse bada dhanurdhar dhanush gira deta hai. Ek prashn. Phir aakaash mein hazaar sooraj — aur uttar.
- **MUSIC:** MUS_TRL_S3 (2:19–2:27) → MUS_TRL_G
- **SFX:** SFX_HEARTBEAT, SFX_SUN_BLAZE, SFX_VISHVARUPA, SFX_BOW_DRAW, SFX_GANDIVA_TWANG
- **AMB:** SFX_AMB_KURU_DAWN

| # | SEC | MODE | CAST | CAMERA | ACTION | LINES | SOUND | TC | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 01 | = | PULL | = | Gāṇḍīva slips from his fingers and slides along the wood | — | — | silence; wood, one string by itself; SFX_HEARTBEAT | 2:19.0–2:21.0 | P2C08S48-10 |
| 02 | = | PULL | = | the take with L03: from "राज्य से हमें क्या" to the end | — | L01 | silence under him | 2:21.0–2:25.0 | P2C08S48-06 |
| 03 | = | PULL | = | Kṛṣṇa listens, the reins in his hands; he does not turn round | — | — | silence — the longest held frame of the trailer | 2:25.0–2:27.0 | P2C08S48-07 |
| 04 | = | PULL | = | the edges of the horizon rise round one man: plain, armies, river, sky | — | L02 | SFX_SUN_BLAZE, SFX_VISHVARUPA; MUS_TRL_G bloom on "मैं काल हूँ" | 2:27.0–2:30.5 | P3C01S09-06 |
| 05 | = | PULL | = | one man's face in that light; the voice comes from no side | — | L03 | MUS_TRL_G choir at full | 2:30.5–2:32.5 | P3C01S10-08 |
| 06 | = | PULL | = | the bow is where it fell; he picks it up | — | — | SFX_BOW_DRAW; MUS_TRL_G cuts | 2:32.5–2:34.0 | P3C01S14-07 |
| 07 | = | PULL | = | the twang rolling over both armies — SMASH TO BLACK on the echo | — | — | SFX_GANDIVA_TWANG alone | 2:34.0–2:36.0 | P3C01S14-09 |

**DIALOGUE**
- L01 · ARJ_H · VOX_07 · [broken] राज्य से हमें क्या, गोविंद? भोगों से क्या, या जीवन से? {CE 6.23.32 · VO = P2C08S48 L03}
- L02 · KRS_C (V.O.) · VOX_13 · [from no direction; not loud; like a fact] मैं काल हूँ, {CE 6.33.32 · VO = P3C01S10 L04}
- L03 · KRS_C (V.O.) · VOX_13 · [the same breath, going on] लोकों का नाश करने वाला, बढ़ा हुआ; {CE 6.33.32 · VO = P3C01S10 L04}

**SUBTITLES**
- L01 · EN · What is a kingdom to us, Govinda? What are pleasures, or life?
- L02 · EN · I am Time,
- L03 · EN · destroyer of worlds, grown…

---

## TRL01S07 · TITLE — "महाभारत" · ⏱ 0:12
- **LOC:** —
- **CAST:** —
- **CE:** 1.56.33; title cards CREATIVE
- **HOOK:** Paanch akshar, paanch hathode — "म… हा… भा… र… त".
- **MUSIC:** MUS_P1C01_D (the film's own chant stem — reuse, no new generation)
- **SFX:** SFX_TRL_GOLD_FORM, SFX_TRL_WHOOSH

| # | SEC | MODE | CAST | CAMERA | ACTION | LINES | SOUND | TC | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 01 | — | GFX | — | the title forms out of molten gold, syllable by syllable with the chant | CARD “महाभारत” ‖ EN “MAHABHARATA” | — | MUS_P1C01_D chant: five hammer-blow syllables; SFX_TRL_GOLD_FORM | 2:36.0–2:42.0 | — |
| 02 | — | GFX | — | smaller card, same gold | CARD “तीन भाग। एक महाकाव्य।” ‖ EN “Three parts. One epic.” | L01 | orchestral tail of the chant | 2:42.0–2:45.0 | — |
| 03 | — | GFX | — | release card; source line small at the bottom | CARD “भाग १ — प्रतिज्ञा और सभा · जल्द · महाभारत के समीक्षित संस्करण (Critical Edition) पर आधारित” ‖ EN “Part I: The Vow and the Assembly · Coming soon · Based on the Critical Edition of the Mahabharata” | L01 | SFX_TRL_WHOOSH out | 2:45.0–2:48.0 | — |
| 04 | 8×2 | T2V | — | locked-off, 2.39:1, black void; slow molten-gold embers and thin smoke drifting upward through faint heat shimmer; one horizontal amber anamorphic flare crossing once, very slowly | title plate for every card in the trailer — keep the frame empty in the centre: no text, no letters, no symbols, no faces | — | — | layer | NEW |

**DIALOGUE**
- L01 · VAI_A (V.O.) · VOX_00 · जो यहाँ है, वही अन्यत्र है; जो यहाँ नहीं, वह कहीं नहीं। {CE 1.56.33 · VO = P1C01S02 L10}

**SUBTITLES**
- L01 · EN · Whatever is here may be found elsewhere. What is not here is nowhere.

---

## TRL01S08 · STINGER — "क्या जीता?" · ⏱ 0:06
- **LOC:** LOC_DYUTA_SABHA (day, packed; the board in lamplight)
- **CAST:** =
- **CE:** 2.58.41; 2.58.8
- **HOOK:** Title ke baad — andha raja aage jhukta hai: "kya jeeta?" Paasa ghoomta hai… aur ruknne se pehle andhera.
- **MUSIC:** MUS_TRL_S4
- **SFX:** SFX_TRL_DICE_SLOW
- **AMB:** SFX_AMB_ROOM_TONE

| # | SEC | MODE | CAST | CAMERA | ACTION | LINES | SOUND | TC | SOURCE |
|---|---|---|---|---|---|---|---|---|---|
| 01 | = | PULL | = | the blind king leaning forward, unable to hide his glee | — | L01 | room tone only | 2:48.0–2:50.5 | P1C07S07-04 |
| 02 | 8×2 | T2V | — | macro 100 mm, 120 fps, very shallow focus — one dark vibhītaka nut-die tumbling across the dark wooden gaming board; lamplight glinting on its ridges | the die bounces, slows, tips toward its last face — the clip must end before it settles; no hands, no faces | — | SFX_TRL_DICE_SLOW | 2:50.5–2:52.5 | NEW |
| 03 | — | GFX | — | pure black | — | L02 | the whisper, then nothing | 2:52.5–2:54.0 | — |

**DIALOGUE**
- L01 · DHR_B · VOX_02 · [eager, unable to hide it] क्या जीता? क्या जीता? {CE 2.58.41c · VO = P1C07S07 L03}
- L02 · SHK_B (V.O.) · VOX_11 · [softer] जितम्। {CE 2.58.8c · VO = P1C07S04 L03}

**SUBTITLES**
- L01 · EN · Has he won? …Has he won?
- L02 · EN · Won.

---
### TRL01 — Spoiler guardrails (kya trailer mein KABHI nahi aayega)
* Koi mṛtyu nahi: Bhīṣma ki śaraśayyā, Abhimanyu ka ant, Ghaṭotkaca ka girna (P3C05S89-09 se -13), Karṇa ka pahiya, Duryodhana ki jaangh, Sauptika raat — sab trailer se bahar. Shot P3C05S87-04 sirf khel mein bada hota Ghaṭotkaca hai; P3C07S37-01 sirf gadaon ki takkar.
* Koi "kisne kise" nahi: P3C01S10 L06 (*"द्रोण, भीष्म, जयद्रथ, कर्ण… मेरे मारे हुए हैं"*) jaan-boojh kar bahar; L04 ka sirf pehla aadha.
* P2C08S11 L04 (*"…मार सकने पर भी मैं संग्राम में आपके बेटों को नहीं मारूँगा…"*, 5.144.20) nahi — sirf L05 "आपके पाँच पुत्र…" (5.144.22): daav dikhta hai, parinaam nahi.
* Bhīma ki pratigya aur Duryodhana ki suī = vachan, parinaam nahi.

### TRL01 — NOT-CE guardrails
* Cheer-haran mein **Kṛṣṇa ka prakat hona ya pukaar CE mein nahi** — trailer mein sirf kapde ka pahaad (2.61.40–41); koi neela prakaash, koi haath nahi.
* Maya Sabhā ke drishya (2.43) mein **Draupadī nahi hansti** — sevak, Bhīma, Arjuna aur yamaj hanste hain (2.43.6–7). Draupadī ki hansi sirf Duryodhana ka baad ka bayaan hai (2.46.30 — film mein, trailer mein nahi); **"andhe ka putra andha" CE mein hai hi nahi**.
* Gītā ke samay **samay ka ruk jaana CE mein nahi** — shot 04 mein senaayein saans leti hain; Viśvarūpa sirf Arjuna dekhte hain.
* Card "कलि और द्वापर के संधिकाल में" = 1.2.9 (*antare caiva saṁprāpte kalidvāparayor abhūt*); "अठारह अक्षौहिणी" = 1.2.10; "अठारह दिन" = 11.13.8 aur 15.16.3. "एक वंश", "दो पक्ष", "तीन भाग। एक महाकाव्य।" = marketing line, tathya ke viruddh nahi.
* Draupadī ke janm par aakaashvaani (1.155.44) mein "Kauravon" nahi, "kshatriyon ka kshay" — subtitle bhi wahi kehta hai.
