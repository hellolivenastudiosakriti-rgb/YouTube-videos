# कथा दीप × महाभारत — विश्लेषण (1 दिसंबर 2026)
MASTER पूरी पढ़ी, APPENDIX के ज़रूरी हिस्से (CLAUDE.md, नियम)। Screen recording (4:48) हर 5 सेकंड पर देखी, audio ElevenLabs speech-to-text (scribe_v2) से सुना।
**(V)** = जाँचा · **(A)** = अनुमान।

## 1. Screen recording — B.R. Chopra की महाभारत (1988), YouTube
**क्या देखा (V)**
* Title song: "अथ श्री महाभारत कथा…", "यदा यदा हि धर्मस्य…" श्लोक।
* "समय" कथावाचक: इतिहास मोड़ पर, भीष्म का ध्वज। फिर भीष्म का ध्वज और "केशव! रथ उनकी ओर ले चलिए" (दसवाँ दिन)।
* आग वाले अक्षरों में "महाभारत" title; भीड़ के shots; ब्रह्मांड में घूमती पृथ्वी (समय)।
* युद्ध के shots: हाथी, घोड़े, असली भीड़, आसमान में उड़ते तीर, धूल; अर्जुन और कृष्ण के close-up।
* **Credits:** *"मूल आधार: महाभारत, संपादन डॉ. वी. एस. सुकथनकर, एस. के. बेलवलकर, भांडारकर ओरिएंटल रिसर्च इंस्टीट्यूट, पुणे"* — यानी 1988 की महाभारत ने भी **BORI Critical Edition** को आधार माना था।

**क्या सीखें**
* भीड़ और धूल से भव्यता।
* आग वाले अक्षरों का title — हमारा "पिघला सोना" इसी परंपरा में है।
* "समय" जैसा एक स्थायी कथावाचक-स्वर।
* BORI credit की मिसाल पहले से है।

**क्या नहीं लेना (V — copyright)**
* उनका गीत, धुन, "मैं समय हूँ" वाली narration, चेहरे, वेश-design और कोई frame — यह सब उनका copyright है। Reference image या prompt में भी नहीं।
* हमारा narrator CE के अनुसार वैशंपायन / संजय है, "समय" नहीं।

## 2. कथा दीप से महाभारत में क्या जोड़ें (टकराव नहीं)
1. **Character portrait पहले, Captain की मंज़ूरी, फिर LOCKED।** हमारा "sheet → v1_LOCKED" नियम वही है; उनका portrait-approval कदम जोड़ना है।
2. **Frame prompt का ढाँचा** ("Use the attached picture only for faces…", "one moment", NO black bars) और **motion prompt** (`[00:00-00:04]`, `He says exactly:`) — हमारे compiled prompts के ऊपर एक adapter बनाना है।
3. **Speech-to-text से हर संवाद जाँचना**, पहले audio-isolation, फिर STS।
4. **Build के नियम:** shot की लंबाई = आवाज़ + 0.35–0.5 s; 0.6 s dissolve; blackdetect; contact sheet; `minterpolate`।
5. **Levels:** आवाज़ −17, माहौल −30, संगीत −25, master −14 LUFS। हमारा master भी −14 है।
6. **Ledger, खाते-वार बजट,** "unusual activity" नियम, "पहले reset होने वाला खाता पहले खर्च"।
7. **Phone review page** shot-ID के साथ ("G62 दोबारा")।
8. **Thumbnail:** एक चेहरा, 2–4 शब्द का hook; हिंदी text headless Chrome से।

## 3. जहाँ दोनों टकराते हैं — आपसे फ़ैसला चाहिए (मैंने कुछ नहीं बदला)
| # | महाभारत (अभी) | कथा दीप | मेरी सलाह |
|---|---|---|---|
| 1 | **Look:** Iron-Age c.1000 BCE — मिट्टी, साल की लकड़ी, "no marble palaces" | "Ramanand Sagar serial photoreal", संगमरमर के मंदिर / महल ठीक | CE-आधारित Iron-Age रखें, पर भव्यता उनके नियमों से (भरी सभा, विशाल महल) |
| 2 | **TTS model:** Eleven **v4** (trailer की 25 lines इसी से बनीं) | Multilingual **v2** locked | v2 पर दोबारा बनाएँ (~2,100 characters) — v4 Beta निकला तो commercial licence नहीं (§4) |
| 3 | **आवाज़ें:** trailer की 14 library voices; कृष्ण = Arjun, युधिष्ठिर / अभिमन्यु = Viraj नाम की दूसरी voices | कथा दीप में राम = Arjun, लक्ष्मण = Viraj | नियम "विष्णु का चेहरा = राम / कृष्ण" आवाज़ पर भी? हाँ तो कृष्ण = Arjun ठीक; बाकी पात्रों को कथा दीप से अलग voices |
| 4 | **Video model:** prompts Veo 3.1 (F2V / ING / T2V) के लिए | Vids Omni + Flow Omni 1.1 Flash (5 दिसंबर को हटेगा), frames Nano Banana 2.1 मुफ़्त | trailer आपके चलते तरीके पर: frames Nano Banana, clips Vids / Flow |
| 5 | **Trailer frame:** 2.39:1 letterbox, बीच-बीच में 1.90 | "full-bleed 16:9, NO black bars" | Generate पूरा 16:9; letterbox सिर्फ़ edit में (trailer) — या बिल्कुल नहीं? |
| 6 | **Film में संगीत:** 235 cues, 384 मिनट (लगभग लगातार) | "संगीत सिर्फ़ drama वाले पल" | फ़िल्म के cues छाँटकर आधे से कम करें; trailer में लगातार संगीत ठीक (trailer है) |
| 7 | **Title chant:** 4 ElevenLabs Music cues | — | film / TV ElevenLabs Creator पर मना (§4) → Flow Music से |
| 8 | **ON पंक्ति:** कई film lines 15 s से लंबी (कर्ण 19.5 s) | ON < 15 s, एक बोलने वाला | film की लंबी lines तोड़ूँगा; trailer की कटी lines पहले से छोटी |
| 9 | **voice_id:** repo में `Audio/VOICE_CASTING_LIBRARY.csv` और ledgers में voice_id हैं | "कोई voice_id किसी file में नहीं" | repo से हटाकर सिर्फ़ laptop की `voice_cast.json` में; ledger में voice का नाम रहे, ID नहीं |
| 10 | **बजट:** film = 6,014 clips (~10 घंटे) | 4 खाते × Vids 500 s / माह + Flow credits | पहले trailer pilot (~68 clips ≈ 550 s + retakes ≈ 800–900 s) से असली खपत नापें |
| 11 | **Narrator:** CE से (वैशंपायन / संजय / सूत) | एक "कथावाचक" (Aakash Aryan) | महाभारत में CE वाले narrators ही — उनकी voices अलग |

## 4. Licence — क्या जाँचा (1 Dec, आधिकारिक page)
* **ElevenLabs (V):** "All paid plans include a commercial license, provided you're not using Beta Services."
  * Free plan पर commercial use नहीं; Creator paid है → TTS / STS / SFX commercial ठीक।
  * (A) Eleven v4 Beta है या नहीं, जाँचना बाकी — इसीलिए कथा दीप वाला Multilingual v2 सुरक्षित है।
* **ElevenLabs Music Terms (V, last updated 9 Oct 2026):** Creator पर "All online and offline commercial use permitted, **except film, TV, radio, and Studio Games**"; Creator "For Individual Use Only"।
  * (A) YouTube पर AI film series "film" में गिनी जा सकती है → ElevenLabs Music इस project में नहीं।
* **Google Flow / Flow Music (A):** Google का page इस session में नहीं खुला।
  * Google की घोषणा: Flow Music के output पर Google ownership का दावा नहीं करता।
  * Commercial use paid tiers (Starter / Plus / Ultra) पर बताया गया है — तीसरे पक्ष के लेखों से।
  * Avinash का Flow Music "Plus" है (MASTER) → (A) ठीक होना चाहिए; terms का PDF उसी खाते से save करें।
* **(V) Ownership ≠ copyright:** सिर्फ़ AI वाले हिस्से पर copyright कमज़ोर है। Script, edit और mix पर आपका दावा — इसीलिए git history और ledger।

## 5. सवाल (एक बार में)
1. **Look:** #1 — Iron-Age (CE) या Ramanand-Sagar जैसा संगमरमर?
2. **TTS:** #2 — trailer की 25 lines Multilingual v2 पर दोबारा बनाऊँ?
3. **आवाज़ें:** #3 — कृष्ण की आवाज़ = कथा दीप के राम (Arjun)? और क्या कोई कथा दीप वाली voice महाभारत में दोबारा न आए?
4. **Video:** #4 — trailer किस खाते / platform पर (Vids Omni या Flow)? कितने seconds इस महीने trailer को दें?
5. **Frame:** #5 — trailer में letterbox रखें या पूरा 16:9?
6. **voice_id:** #9 — repo से हटा दूँ?
7. **Trailer pilot:** पहले पूरा 2:54, या पहले CUT_60 (60 s) बनाकर नियम जाँचें? (CUT_60 = 22 shots, कम खर्च.)
8. **Characters:** कथा दीप के locked चेहरे (विष्णु / राम = कृष्ण का चेहरा?) महाभारत में इस्तेमाल हों, या सब नए?

जवाब आते ही `MAHABHARAT_HANDOFF.md` (भाग ग के ढाँचे में, सिर्फ़ trailer pilot) बनाऊँगा: shots.csv, frame / motion prompts (कथा दीप ढाँचे में), character / assets bible, audio.md, खाते-वार बजट।
