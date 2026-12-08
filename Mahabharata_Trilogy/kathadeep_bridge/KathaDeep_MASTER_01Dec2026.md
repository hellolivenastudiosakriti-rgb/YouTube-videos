# कथा दीप: MASTER workflow (महाभारत वाले Claude के लिए)
तारीख़: 1 दिसंबर 2026। इस file में कोई password, API key, email, voice_id या device id नहीं है।

## पहले यह (Captain के लिए prompt)
नीचे का prompt copy करके महाभारत वाले Claude (VPS) में चिपकाइए, और साथ में यह MASTER file (और चाहें तो APPENDIX file) उसके महाभारत folder में रख दीजिए।

```
तुम मेरी महाभारत trilogy पर काम कर रहे हो। मेरी दूसरी production "कथा दीप" (Claude के साथ, मेरे Windows laptop पर) में किरदारों के बोलने वाला short-movie तरीका आज़माया जा चुका है और मुझे पसंद आया है।

1. महाभारत folder के अंदर "kathadeep_bridge" folder बनाओ। KathaDeep_MASTER file (और APPENDIX file, अगर दी है) वहीं सहेजो। MASTER पूरी पढ़ो; APPENDIX में ज़रूरत के हिसाब से खोजो।
2. अपना महाभारत वाला workflow और verified skeleton वैसा ही रखो। कथा दीप से वह जोड़ो जो काम आए। जहाँ दोनों टकराते हैं, वहाँ सूची बनाकर मुझसे पूछो; ख़ुद से मत बदलो।
3. काम का बँटवारा: तुम "दिमाग़" हो (research, script, character bible, shot list, prompts, आवाज़/संगीत/SFX की योजना, review)। laptop वाला Claude "हाथ" है (मेरे 4 Google खातों से Flow / Vids / Flow Music, ElevenLabs, ffmpeg build)। VPS से मेरे खातों में sign-in या generation की कोशिश मत करो।
4. MASTER के भाग "महाभारत job pack" के ढाँचे में एक file "MAHABHARAT_HANDOFF.md" बनाओ: पूरा skeleton, trailer की shot list, character bible, locked वस्तुएँ/स्थान, prompts, आवाज़ का प्रस्ताव, संगीत/SFX cue, स्रोत (पर्व.अध्याय.श्लोक), खाते-वार बजट। साथ की reference तस्वीरें अलग folder/zip में। मैं ये कथा दीप वाले Claude को दूँगा।
5. सबसे पहले सिर्फ़ trailer का pilot job pack बनाओ, पूरी film का नहीं।
6. कोई password, API key, email, voice_id या device id किसी file में मत लिखो।
7. मुझे हिंदी में, छोटे और सीधे जवाब दो। जो जाँचा है और जो अनुमान है, अलग-अलग लिखो। काम शुरू करने से पहले अपने सवाल एक बार में पूछो।
```

## ताज़ा फ़ैसले (1 दिसंबर 2026)
- Captain ने अध्याय 4 का v2 नमूना (picture + sound) मंज़ूर किया; पूरा episode इसी ढंग से। थोड़ा lip-sync का फ़र्क editing/cut से ठीक करो, जो बचे वह आख़िर में।
- सब आवाज़ें ठीक; दशरथ = Devrath (उनकी पंक्ति शुरू होते ही पीछे शोर आता है: जाँचकर साफ़ करो, scene का माहौल भी हो सकता है); लक्ष्मण = Viraj।
- किरदारों के बोलने वाला तरीका सफल माना गया; महाभारत इसी पर।

# भाग क: नियम और pipeline
## 0. पढ़ने वाले Claude के लिए
- यह एक चलती हुई production का workflow है। तुम्हारा अपना workflow हो तो उसे ऊपर रखो; यहाँ से वह लो जो काम आए।
- **[LAPTOP]** = सिर्फ़ Captain के Windows laptop पर चलता है (Chrome में Google खाते, local files)।
- **(verified)** = screen/file पर देखा हुआ। **(अनुमान)** = जाँचा नहीं।
- भाषा: Captain से हिंदी/Hinglish में, छोटे और सीधे जवाब। वह phone से काम देखता है।

## 1. Project
- Faceless, AI से बनी हिंदी पौराणिक/इतिहास कथा। Look: "Ramanand Sagar serial" photoreal, असली कलाकार, असली वेश; चमकती CGI मूर्तियाँ नहीं; जीव असली जानवर जैसे; कई भुजाएँ सिर्फ़ जहाँ ज़रूरी।
- Episode 7 से: **short movie** (पात्र अपनी locked आवाज़ में बोलते हैं + कथावाचक)। महाभारत इसी तरीके पर बनेगी।
- हर लंबा episode 8 मिनट से ऊपर; मंज़ूर script पूरी बनती है, काटी नहीं जाती।
- Claude की भूमिका: **director, producer, camera, lighting, sound, QA**। Captain हर अध्याय/final देखता है।

## 2. अटल नियम
1. API key सिर्फ़ उसकी key file में; कभी print/zip नहीं।
2. कोई free/fake account नहीं। YouTube से कमाई तक project में पैसा नहीं (उसने ख़ुद ElevenLabs Creator लिया है)। Credits कभी ख़रीदने नहीं।
3. हर शास्त्र-तथ्य स्रोत से जाँचो (अध्याय.श्लोक)। लोक-मान्यता को **मान्यता** लिखो (narration और description दोनों में)।
4. Sign-in वह ख़ुद करता है। Password/OTP/CAPTCHA कभी नहीं।
5. Flow page पर JavaScript नहीं; video बनते समय उस page को मत छेड़ो।
6. Flow पर "unusual activity" warning: 30 seconds रुककर वही submit दोबारा करो (Captain का फ़ैसला, 8 Dec 2026); वही batch दूसरे खाते पर नहीं; page पर JavaScript नहीं (नियम 5); Captain को बताओ।
7. एक अध्याय = एक platform + एक खाता। किसी पात्र का platform बीच में न बदले।
8. हर रखा हुआ clip 1080p। Narration हमेशा clip की आवाज़ से ऊपर।
9. क्रम: screenplay/shot list → OK → पात्र portraits → OK → frames → clips → build। Portraits और screenplay OK के बाद बिना पूछे आख़िर तक बनाओ, फिर दिखाओ।
10. कम से कम ख़र्च: मुफ़्त काम पहले, paid seconds आख़िर में; हर ख़र्च ledger में; credits बेकार न जाएँ (जो खाता पहले reset हो, पहले वह)।

## 3. Direction के नियम (Captain, 30 नवंबर, सबसे ज़रूरी)
- **दृश्य = narration, हूबहू।** "मुड़कर देखा" तो मुड़ता दिखे। दूर से, पास से, सब पल दिखें।
- **निरंतरता:** वही मंदिर, वही माला (पूरी), वही बैठने की जगह, वही वेश; सखियाँ हैं तो रहें। ज़रूरी वस्तु की तस्वीर भी reference में attach।
- **भव्यता:** सभा/विवाह/युद्ध में भरी भीड़, विशाल महल; खाली hall नहीं। युग के अनुसार वेश (शेरवानी जैसे बाद के कपड़े नहीं)। विवाह में मंत्र पढ़ते पंडित।
- **संगीत पूरे समय नहीं।** सिर्फ़ drama वाले पल पर। "Movie है, musical video नहीं।" शहनाई/trumpet का ढेर नहीं।
- **आवाज़ उसी पल की:** पानी सिर्फ़ पानी के पास, घंटी तभी जब कोई बजाए, युद्ध में हर वक़्त शंख नहीं (तीर, चीख, close-up असली)।
- Camera position, emotion और expression पर ध्यान। "super ultra hyper realistic"।
- लक्ष्य: "1000 करोड़ की film" जैसा एहसास।

## 4. Pipeline

### 4.1 Research और script
- स्रोत: वाल्मीकि रामायण (sa.wikisource), भागवत (vedabase), मानस, महाभारत (अपना critical/गीता प्रेस स्रोत तय करो)। हर पंक्ति के आगे श्लोक-संदर्भ; V = जाँचा, M = पूरी तरह नहीं जाँचा।
- Shot list CSV के columns: `shot, adhyay, script_lines, kind(N=कथावाचक, ON=परदे पर पात्र, OFF=सिर्फ़ आवाज़, MU=संगीत/ठहराव), speaker, speaker_hi, text, source, frame, frame_status, est_s, start, music, note`।
- ON पंक्ति 15 सेकंड से छोटी रखो; frame में बोलने वाला एक ही प्रमुख हो।

### 4.2 पात्र
- नया पात्र: portrait → Captain की मंज़ूरी → `characters\LOCKED\` में पक्का। चेहरा हमेशा के लिए। विष्णु का चेहरा = राम/कृष्ण।
- हर frame में locked reference attach। हर clip में जाँचो: चेहरा, रंग, वेश, भुजाएँ, हाथ की वस्तु, मुकुट। बीच clip में drift (जैसे अचानक मुकुट) = retake या splice।

### 4.3 Frames (Flow image, Nano Banana 2.1, मुफ़्त, 0 credits, x4) [LAPTOP]
- Reference तस्वीर clipboard से paste → prompt paste → submit। दो reference भी चलते हैं (prompt में "first attached picture…, second…")।
- Prompt ढाँचा: `Use the attached picture only for the faces, skin tones, hair and costumes; compose a NEW shot. <shot type, who, doing what, objects, counts> <background और भीड़> <light> One single continuous shot showing one moment; photorealistic cinematic film still from a colossal-budget live-action Indian mythological epic: real skin, hair, silk, cotton, gold and carved stone, motivated natural light, subtle film grain, full-bleed 16:9, NO black bars, no split screen, no text. Ancient royal India: no sherwani, no modern objects.`
- 4 में से चुनो (contact sheet बनाकर); काली पट्टी, लिखावट, ग़लत हाथ वाले हटाओ।

### 4.4 Clips [LAPTOP]
**Google Vids (Omni, 1080p):** हर खाते पर महीने के 500 s, हर 1 तारीख़ reset। Panel: AI Video → **Animate** → Add image → duration 3-15 s → motion prompt → Generate (5 तक कतार) → हर clip Insert → नया scene → File > Download > MP4 → scene-क्रम से ffmpeg से काटो। बचा कोटा कम हो तो duration slider की सीमा घट जाती है; ख़त्म = 3 s पर बंद।
**Google Flow (Frames mode, 16:9, x1):** Omni 1.1 Flash 720p: 6 s=10, 8 s=12, 10 s=15 credits (verified); Omni 1.1 **5 दिसंबर** को हटेगा; Omni 1.2 महँगा (8 s=24)। Download → "1080p Upscaled" (कभी fail होता है, दोबारा करो)। तस्वीरें मुफ़्त।
**Motion prompt ढाँचा:** `Start from this exact picture; faces, costumes and objects stay exactly as in it. One continuous shot, no cuts. [00:00-00:04] ... [00:04-00:08] ... Sound: <सिर्फ़ जो इस पल में हो>; no bells, no music, no narrator, no subtitles.`
**पकड़ी हुई बातें:** "tripod/locked-off" न लिखो; भुजाओं की गिनती लिखो; सिर्फ़ पीठ दिखाकर "मुड़ो" कहने पर चेहरा गढ़ सकता है (reference दो, लिखो किधर मुड़े); prompt में किसी वस्तु का नाम लोगे तो वह गढ़ी जाएगी (अलग डिज़ाइन का धनुष आ गया था); बच्चे वाले shot पर refuse हो तो "white cloth bundle" जैसा नरम लिखो; refuse होने पर शब्द बदलना ठीक है।

### 4.5 आवाज़ें (ElevenLabs)
Model: Multilingual v2 (बोलना), `eleven_multilingual_sts_v2` (speech-to-speech)।
| पात्र | Library voice का नाम | stab / style / speed | स्थिति |
|---|---|---|---|
| कथावाचक | Aakash Aryan - Calm and Professional | .35/.35/.90 | locked |
| जनक | Taksh - Calm, Serious and Smooth | .45/.30/.92 | locked |
| विश्वामित्र | Kabir - Serious, Calm and Raspy | .45/.35/.95 | locked |
| राम | Arjun - Gentle Audiobook Narrator | .50/.25/.90 | locked |
| सीता | Aishwarya - Sweet and Natural | .50/.25/.92 | locked |
| माँ गौरी | Vidya - Warm & Motherly Story Voice | .50/.25/1.0 | locked |
| दशरथ | Devrath - Smooth Gentle Narrator | .55/.15/.90 | locked 1 Dec; शोर पहले audio-isolation से साफ़ करो |
| लक्ष्मण | Viraj | .45/.30/.95 | locked 1 Dec (आख़िर में फिर सुनेंगे) |
| वसिष्ठ | Guru - Deep, Calm and Breathy | .50/.25/.90 | अभी सुनी नहीं गई |
(similarity .80, speaker boost on।)
**परदे पर संवाद:** video prompt में लिखो: कौन बोलता है, आवाज़ का वर्णन, `He says exactly: "<हिंदी>"`, बाकी चुप, no music। फिर clip की आवाज़ speech-to-speech से locked आवाज़ में बदलो (होंठ का समय वही रहता है)। **सिर्फ़ आवाज़ वाली पंक्ति:** सीधे text-to-speech।
**हमेशा जाँचो (speech-to-text से):** model शब्द छोड़ता/बदलता है, या आख़िर में फ़ालतू बोलता है। काटो, या उतना वाक्य TTS से बनाकर जोड़ो। गूँज आए तो पहले audio-isolation, फिर बदलो।
चुनाव: library खोजो → हर पात्र 4-5 आवाज़ों में उसकी पंक्ति → pitch/स्पष्टता नापो → Captain कान से तय करे।

### 4.6 Sound design
- हर दृश्य का अपना माहौल (ElevenLabs sound generation; लगभग 8 credits/सेकंड, अनुमान 30 Nov के ख़र्च से) और ठीक समय पर spot effects।
- Clip की अपनी आवाज़ mix में मत लो जब तक जाँची न हो (बेवजह घंटी, गोली जैसी आवाज़ आई थी)।
- संगीत: **Flow Music** (instrumental, समय-खंड वाला brief: `[0:00-0:20] …`), सिर्फ़ चुने हुए पलों पर, fade in/out, आवाज़ से नीचे (sidechain ducking)। शुरू में लिखो "no vocals, no lyrics"; बनने पर speech-to-text से जाँचो।
- Levels: हर आवाज़ ~-17 LUFS, माहौल ~-30, संगीत ~-25, master -14 LUFS। देव-वाणी पर हल्की echo।

### 4.7 Build (ffmpeg)
- हर shot की लंबाई = उसकी आवाज़ + 0.35-0.5 s; छोटा clip धीमा करो (1.15x से ऊपर `minterpolate mi_mode=blend`), freeze नहीं। 2x से ज़्यादा धीमा = नया shot बनाओ।
- Dissolve 0.6 s; काला झपकना नहीं (हर build पर blackdetect)।
- हल्का grade: `eq=contrast=1.04:saturation=1.05, vignette`।
- जाँच: contact sheet (हर clip के 4 frames), freeze/black detect, पूरा audio speech-to-text से, LUFS।
- Watermark: Google का AI निशान रहने दो।

### 4.8 Review
- हर file phone पर दिखे: private claude.ai artifact page (video/audio के साथ), shot-ID सहित, ताकि वह लिख सके "G62 दोबारा"।
- साफ़ बताओ क्या अधूरा/कमज़ोर है। वह लंबी voice note भेजता है: उसे लिखो, हर बात सूची बनाओ, फिर काम। (बाहरी transcription service पर audio भेजने से पहले पूछो।)

### 4.9 Publish
- हर दिन YouTube और Instagram दोनों पर कम से कम एक upload। YouTube: पूरे episode + hook Shorts + specials; भाग वाले reels सिर्फ़ Instagram।
- Thumbnail: एक बड़ा चेहरा, 2-4 शब्द का hook, नीचे-दाएँ खाली; हिंदी text headless Chrome से (PIL मात्राएँ तोड़ता है)। AI/altered content = Yes, not for kids।

## 5. खाते और कोटा (30 Nov)
- चार काम के Google खाते (नाम से): Avinash, Avi, Manoj, Divya। हर खाते पर: Flow credits (मासिक + ~50 रोज़), Vids 500 s/माह।
- 30 Nov रात: Manoj के Flow credits 0, Divya के 1 (Manoj का page "reset 1 Dec 00:32" दिखा रहा था)। Avinash 1,050 (30 Nov को पढ़ा); Avi लगभग 954 (29 Nov के खर्च से हिसाब, दोबारा पढ़ा नहीं)। इन दोनों को 5 Dec से पहले Omni 1.1 पर खर्चने का आदेश है। Vids: 1 Dec से ताज़ा।
- ElevenLabs Creator: 222,669 characters/माह, 8,024 लगे (verified 30 Nov), renew 29 Dec।
- हर submit से पहले page पर खाते का email पढ़ो।

## 6. Tools (laptop पर, `D:\KathaDeep`) [LAPTOP]
| file | काम |
|---|---|
| `CLAUDE.md`, `NOW.md`, `ACCOUNTS_LEDGER.md` | नियम, task queue, ख़र्च |
| `Tools\voice_cast.json`, `voice_lock.py`, `voice_search.py`, `voice_audition.py`, `voice_apply.py` | आवाज़ खोज, audition, lock, sts/tts |
| `Tools\transcribe_note_eleven.py` | voice note → text (पूछकर) |
| `Tools\fr.ps1`, `Tools\front_window.ps1` | Flow में तस्वीर/prompt clipboard; Chrome window आगे |
| `EP07\vids_raw\cut_vids.py`, `qa_sheet.py`, `check_dlg.py`, `fix_clips.py` | काटना, QA, संवाद जाँच, सुधार |
| `EP07\movie\make_sfx.py`, `make_off_voices.py`, `build_sample_A4_v2.py` | SFX, off-screen आवाज़, sound+picture build का साँचा |

## 7. Browser की सीख [LAPTOP]
- Claude in Chrome: हर खाता अलग Chrome profile। Flow में paste तभी चलता है जब वह window सामने हो; screenshot अटके तो window आगे लाओ।
- Window की ऊँचाई बदलने पर click की जगह बदलती है: पहले screenshot।
- Vids tab अटके तो नया tab खोलकर बंद करो; बिना Insert किए clips tab बंद होने पर चले जाते हैं।
- Laptop 2-core है: भारी encode/speech-to-text के समय browser धीमा।

## 8. महाभारत के लिए सुझाव (अनुमान, तय नहीं)
- पहले **character bible**: हर पात्र का locked चेहरा, उम्र के रूप, वेश, शस्त्र, आवाज़; दर्जनों पात्र हैं।
- **वस्तु और स्थान bible**: गांडीव, रथ, सभा-भवन, कुरुक्षेत्र; हर एक की locked तस्वीर।
- हर scene का "blocking" पहले लिखो (कौन कहाँ, camera कहाँ), फिर frames।
- 10-11 घंटे ≈ 36,000-40,000 s video। 4 खातों का Vids = 2,000 s/माह; इसलिए अवधि, मासिक क्षमता और क्रम पहले गणित से तय करो, नहीं तो साल से ज़्यादा लगेगा।
- छोटा pilot (trailer) पहले, पूरा नियम-सेट उस पर जाँचो।

## 9. VPS वाले Claude से generation
Generation Google खाते से होता है, Claude खाते से नहीं। जिस Chrome में Google sign-in है, काम वहीं होगा।
1. **सुझाया तरीका:** VPS Claude = दिमाग़ (research, script, shot list, prompts, character bible, ElevenLabs, ffmpeg build, review)। Laptop वाला Claude = हाथ (Flow/Vids)। बीच में **job pack**: `jobs\<नाम>\shots.csv, prompts\*.txt, refs\*.jpg, README (खाता, platform, seconds)` → private GitHub repo या Google Drive से भेजो; laptop Claude बनाकर `out\` में लौटाए। Phone से laptop की session **Remote Control** से चलती है (laptop जागा और Claude चालू रहना चाहिए)।
2. VPS से सीधे laptop का Chrome चलाना: official docs local browser मानकर चलते हैं; remote के लिए पक्का समर्थन मुझे नहीं मिला (अनुमान: भरोसा न करें)।
3. VPS पर ही desktop Chrome + ख़ुद sign-in: तकनीकी रूप से संभव, पर datacenter IP पर Google सुरक्षा-जाँच और Flow की "unusual activity" का जोखिम (अनुमान)। सुझाव नहीं।
4. Gemini/Veo API: पैसे लगते हैं, नियम 2 के ख़िलाफ़।

# भाग ख: बारीक तरीका (हाथ वाला काम)

## ख1. चारों खाते एक साथ कैसे चलते हैं [LAPTOP]
| खाता | Chrome profile / काम | Flow मासिक reset (ledger से) |
|---|---|---|
| Avinash | Profile 5; ElevenLabs website और Flow Music भी इसी में | लगभग 23 तारीख़ |
| Avi | अलग profile | 17 तारीख़ |
| Manoj | अलग profile | लगभग 30/1 तारीख़ |
| Divya | Default profile | लगभग 30 तारीख़ |
- हर Chrome profile में Claude in Chrome extension; `list_connected_browsers` → `select_browser` → `tabs_context_mcp`। "Browser N" नाम बदलते रहते हैं, इसलिए **page पर खाते की पहचान पढ़कर** ही submit।
- हर खाते की अपनी window, एक ही काम वाली tab। screenshot/paste के लिए वही window आगे (`Tools\front_window.ps1 -like "<title>"`)। छिपी या ढकी window render नहीं होती।
- समानांतर तरीका: खाता A में generation लगाओ → उसके बनने तक खाता B में frames/prompts → फिर C। जिस page पर video बन रहा हो उसे मत छेड़ो। धीमी, इंसानी रफ़्तार; "unusual activity" पर नियम 6।
- बँटवारा अध्याय-वार (plan में पहले लिखो: कौन-सा अध्याय, किस खाते/platform पर, कितने seconds)। reset सबसे पास वाले खाते का कोटा पहले।
- हर खर्च `ACCOUNTS_LEDGER.md` में: तारीख़, खाता, clip ID, seconds/credits, पढ़ा हुआ balance।
- Browser का पूरा काम Claude करता है; sign-in, password, CAPTCHA, file-permission की मंज़ूरी Captain।

## ख2. Flow: एक shot शुरू से अंत तक
1. उस अध्याय का project (नया project = एक खाता)।
2. **Frame:** Image mode (Nano Banana, 0 credits), 16:9, x4। `fr.ps1 -img <locked portrait>` → prompt box click → ctrl+v (दूसरा reference भी ऐसे ही) → `fr.ps1 -txt <prompt.txt>` → click → ctrl+v → send। 35-45 s बाद चारों देखो, सबसे अच्छा zoom करके जाँचो, 2K download → `take_download.py` से `frames\<ID>_start.png`।
3. **Video:** options chip में Video → Frames → Omni 1.1 Flash → 16:9 → x1 → duration। Start frame paste (end frame नहीं) → motion prompt paste → credit वाली पंक्ति पढ़ो → send।
4. बनने पर video खोलो → download → **1080p Upscaled** (एक खाते पर एक बार में एक)। "Upscaling failed" आए तो दोबारा; फिर भी न हो तो 720p लेकर ffmpeg से 1080p और report में बताओ।
5. Refuse/fail: credits आम तौर पर लौटते हैं; शब्द नरम करके दोबारा (बच्चे, हिंसा वाले शब्द)।
6. Flow page पर कभी JavaScript नहीं। ग़लती से कुछ और खुल जाए तो attachment हटाकर Done, फिर से paste।
- click की जगह window की ऊँचाई पर निर्भर है; हर session में पहले screenshot।

## ख3. Google Vids: एक batch [LAPTOP]
1. Vids doc → AI video clip panel → **Animate** → Add image: popup का छिपा file-input `find` करके `file_upload` (तीसरा file-input काम का था)।
2. Duration slider (3-15 s, Vids page पर JavaScript से set करना चला), 1080p, motion prompt, Generate; 5 तक कतार। किसी clip के बनने पर Add-image popup बंद होता है, दोबारा खोलो।
3. हर clip Insert → नया scene → File → Download → MP4 (पूरा video एक file)।
4. काटना: `python cut_vids.py raw.mp4 G01:8 G02:6 -:4 G03:10` (`-:s` = वह हिस्सा छोड़ो) → `qa_sheet.py` से हर clip के frames देखो → संवाद वालों पर `check_dlg.py`।
5. कोटा ख़त्म होने पर slider 3 s पर बंद।

## ख4. Google Flow Music
- flowmusic.app (Avinash profile, Plus)। Episode का एक session; हर cue एक prompt।
- Prompt ढाँचा: शैली + वाद्य + भाव का उतार-चढ़ाव समय के साथ + लंबाई + `instrumental, no vocals, no lyrics`। उदाहरण: `Romantic Indian garden at sunrise: santoor, soft sitar, light tabla, birds; temple bells and a gentle devotional swell at the shrine; instrumental, no vocals, about 130 s`।
- WAV download → `movie\music\M<n>_<नाम>.wav` → `check_vocals.py` से जाँचो कि गायन नहीं घुसा।
- 30 Nov: 8 cues बने, Flow credit balance पहले और बाद 1,050 ही रहा (verified)।
- Mix में पूरा cue नहीं: सिर्फ़ चुने हुए पल का टुकड़ा (`-ss` से सही हिस्सा), 2 s fade in, 2.5 s fade out, ~-25 LUFS, आवाज़ के नीचे duck।

## ख5. ElevenLabs (key सिर्फ़ `Tools\elevenlabs_key.txt`)
| काम | endpoint (`api.elevenlabs.io/v1/...`) | model / खास |
|---|---|---|
| लाइब्रेरी खोज | `shared-voices` (भाषा hi) → `voices/add/...` | `voice_search.py`, `voice_audition.py` |
| आवाज़ lock | local `voice_cast.json` | `voice_lock.py`; पात्र → voice, stability, similarity, style, speed |
| Off-screen पंक्ति | `text-to-speech/{voice}` | `eleven_multilingual_v2`, mp3_44100_128 |
| होंठ वाली पंक्ति | `speech-to-speech/{voice}` | `eleven_multilingual_sts_v2`, `remove_background_noise=true`; picture copy, आवाज़ -16 LUFS |
| गूँज/शोर हटाना | `audio-isolation` | पहले isolation, फिर STS |
| SFX / ambience | `sound-generation` | `eleven_text_to_sound_v2`, `duration_seconds`, `prompt_influence` 0.45, beds पर `loop` |
| जाँच / voice note | `speech-to-text` | `scribe_v2`; local में faster-whisper (medium भरोसेमंद, small कभी पंक्ति दोहराता दिखाता है) |
- लंबी कथा-narration: website से 10-12 पंक्तियों के टुकड़े (`<break time="3s" />`), या `narrate_api_lines.py`; फिर silence से काटो और `7_tighten_audio.py`। उच्चारण सुधार `say_as.txt`।
- SFX prompt हर बार इस पूँछ के साथ: `High-end cinema sound design, clean, wide stereo, no music, no voices.` "घंटी" जैसा शब्द माहौल के prompt में मत लिखो जब तक चाहिए न हो।
- खर्च: 30 Nov तक 222,669 में से 8,024 characters (उस दिन page पर देखा)।

## ख6. Prompt के असली नमूने
**Frame (पुराने पात्र को नए shot में):**
> Use the attached picture only for the face, blue-grey skin, hair knot, tilak, yellow silk and golden bow of the same young prince; compose a NEW shot. Medium wide shot in a flowering royal garden at sunrise: the young prince seen from behind and slightly side-on, picking a flower with a small basket in one hand, his younger brother beside him ...; far behind in soft focus a white marble shrine pavilion. One single continuous shot showing one moment; photorealistic cinematic film still from a colossal-budget live-action Indian mythological epic: real skin with natural texture, real hair, real silk, cotton, gold and carved stone, motivated natural light, deep atmosphere, subtle film grain, full-bleed 16:9, NO black bars, no split screen, no text or writing anywhere. Ancient royal India, no modern objects.

**संवाद वाला video:**
> Start from this exact picture; faces, skin tones, costumes and objects stay exactly as in it. One continuous shot, no cuts. In a great royal hall filled with people, the prince in yellow silk stands with folded hands and speaks gently and respectfully in Hindi, lips in sync. He says once: "क्या मैं, इस श्रेष्ठ धनुष को, हाथ से छू सकता हूँ?" The seated assembly watches quietly with small natural movements. Slow gentle push-in toward him. Sound: his soft warm voice and a hushed hall. No music, no narrator, no subtitles, no text on screen.

**Prompt के पक्के सबक:** हर picture में "one moment"; timed beats `[00:00-00:04]`; भुजाओं और हाथ की वस्तुओं की गिनती; जो नहीं चाहिए उसे नाम लेकर गढ़वाओ मत; "tripod" नहीं; clip की आख़िरी frame से अगली मत बनाओ; भीड़ और महल साफ़ लिखो; युग का वेश साफ़ लिखो। पूरे 136+ सबक APPENDIX के `PROMPT_RULES.md` में।

## ख7. संवाद clip का पूरा चक्र
shot list की पंक्ति (<15 s, एक बोलने वाला) → locked portrait से frame → `He says exactly:` वाला prompt → generate → STS से locked आवाज़ → speech-to-text से शब्द मिलाओ → ग़लत शब्द: TTS का टुकड़ा splice; फ़ालतू पूँछ: trim; गूँज: isolation → mix में शुरू का शोर कान से जाँचो → lip-sync की छोटी कमी editing/cut से ढको, जो बचे वह आख़िर में retake।

## ख8. Build और QA (हर बार)
- shot की लंबाई आवाज़ से; 0.6 s xfade; 1.15x से ज़्यादा धीमा = `minterpolate` blend; 2x से ज़्यादा = नया shot।
- परतें: आवाज़ (~-17 LUFS) / माहौल bed (~-30, दृश्य के साथ बदलता) / spot effects ठीक पल पर / संगीत चुने पल पर, sidechain duck / master -14 LUFS। साँचा: APPENDIX में `build_sample_A4_v2.py`।
- जाँच: blackdetect, silencedetect, contact sheet, पूरे audio का transcript, पात्र-निरंतरता, भीड़, वेश, ग़लत आवाज़ें। फिर phone review page, कमियाँ साफ़ लिखकर।

# भाग ग: महाभारत job pack (VPS वाला Claude यह बनाए)
```
jobs/<trailer या अध्याय>/
  README.md            लक्ष्य, कुल लंबाई, अध्याय → खाता/platform → seconds/credits का अनुमान, खुले सवाल
  character_bible.md   पात्र, उम्र-रूप, चेहरा, रंग, वेश, शस्त्र, आवाज़ का स्वभाव, portrait prompt
  assets_bible.md      गांडीव, रथ, सभा-भवन आदि: एक-एक locked वर्णन + prompt
  shots.csv            shot, adhyay, script_lines, kind(N/ON/OFF/MU), speaker, speaker_hi, text, source,
                       frame, frame_status, est_s, start, music, note
  prompts/frames/<id>.txt     एक file = एक prompt; पहली पंक्ति में "refs: file1, file2" अलग README में
  prompts/video/<id>.txt      motion prompt (ऊपर के ढाँचे में)
  audio.md             आवाज़ प्रस्ताव, संगीत cues (Flow Music prompt), SFX/ambience सूची shot-ID के साथ
  refs/                reference तस्वीरें
  out/                 (laptop भरेगा: frames, clips, build, notes)
```
- भेजने का रास्ता: zip/Google Drive/private GitHub repo से laptop पर; या file कथा दीप chat में attach। Public link से पढ़ पाना जाँचा नहीं है, file attach सबसे पक्का।
- Laptop को phone से **Remote Control** से चलाया जा सकता है (laptop चालू, जागा, Claude खुला)।

# भाग घ: क्षमता का गणित (योजना से पहले)
- Verified दरें: Omni 1.1 Flash 8 s = 12 credits (5 Dec को हटेगा); Veo 3.1 Lite 8 s = 10 (19 Nov की जानकारी); Omni 1.2 8 s = 24; Vids 500 s/खाता/माह (Captain का आँकड़ा, Vids counter नहीं दिखाता)।
- अनुमान: Vids 2,000 s + अगर चारों खातों पर रोज़ ~50 credits सच में मिलें तो ~6,000 credits/माह ≈ 4,800 s (Veo Lite पर)। मासिक plan credits इससे अलग हैं, हर खाते के page से पढ़ो। Veo Lite पर संवाद/चेहरे की गुणवत्ता इस movie तरीके में जाँची नहीं गई।
- 10-11 घंटे ≈ 36,000-40,000 s, ऊपर से retake 30-50% (अनुमान)। यानी महीनों का काम; पहले trailer, फिर उसकी असली खपत से हिसाब।

# भाग ङ: आम गड़बड़ियाँ (दोहराओ मत)
मुकुट/वस्तु बीच clip में आ जाना · अलग डिज़ाइन का धनुष · खाली सभा · बाद के युग का वेश · बेवजह घंटी/पानी/संगीत · model का शब्द बदलना या दोहराना · hall की गूँज वाली आवाज़ चुनना · धीमे किए गए लंबे shots · पुराना download split कर देना · window पीछे होने से paste न होना · 2-core laptop पर भारी encode के साथ browser काम · D: drive भरना (temp files C: पर) · Vids में बिना Insert tab बंद करना।
