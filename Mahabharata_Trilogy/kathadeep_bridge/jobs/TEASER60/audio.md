# TEASER60 — audio plan
**Levels (Kathadeep):** awaaz −17 LUFS · maahaul −30 · sangeet −25 (awaaz ke neeche duck) · master −14 LUFS, true-peak ≤ −1 dBTP.
**Model:** Multilingual v2 (Kathadeep ka locked; Beta nahi). Voice Changer: `eleven_multilingual_sts_v2`, pehle audio-isolation.

## 1. Lines
| Shot | Kind | Kaun | Line | Status |
|---|---|---|---|---|
| T02–T05 | OFF | Dhṛtarāṣṭra | धर्मक्षेत्रे कुरुक्षेत्रे… किमकुर्वत संजय॥ (6.23.1) | ✅ bani (`P3C01S03_L01_…v2.mp3`) |
| T06 | ON | Devavrata | अद्य प्रभृति मे दाश ब्रह्मचर्यं भविष्यति। (1.94.88) | ⏳ aapka clip → STS. Vids ne Sanskrit bigaada to TTS splice |
| T07 | OFF | ākāśavāṇī (3 awaazein) | भीष्म… यह भीष्म है… भीष्म… (1.94.90) | ✅ bani (mix + 3 layers) |
| T08 | ON | Karṇa | पार्थ! जो कुछ तुमने किया है — … उससे बढ़कर करूँगा। (1.126.9) | ⏳ clip → STS |
| T09 | OFF | ākāśavāṇī | सब स्त्रियों में श्रेष्ठ यह कृष्णा — क्षत्रियों का क्षय करेगी। (1.155.44) | ✅ bani |
| T10 | ON | Śakuni | जितम्। (2.54.3) | ⏳ clip → STS |
| T11 | ON | Yudhiṣṭhira | ऐसी पांचाली से — मैं यह दाँव खेलता हूँ, सौबल। (2.58.37) | ⏳ clip → STS |
| T12 | ON | Śakuni | जितम्! (2.58.43) | ⏳ clip → STS |
| T13 | ON | Draupadī | सभा में उस जुआरी से पूछो — पहले तुमने किसे हारा था — स्वयं को, या मुझे? (2.60.7) | ⏳ clip → STS |
| T14 | ON | Bhīma | यदि युद्ध में इस पापी, कुलकलंक भारत की छाती बलपूर्वक चीरकर मैं इसका रक्त न पीऊँ! (2.61.45–46) | ⏳ clip → STS |
| T19 | OFF | Kṛṣṇa | कालोऽस्मि लोकक्षयकृत् प्रवृद्धः — (6.33.32) | ✅ bani — awaaz = Kathadeep ke Rāma wali (Arjun) |
| T22 | OFF | Vaiśampāyana | जो यहाँ है, वही अन्यत्र है; जो यहाँ नहीं, वह कहीं नहीं। (1.56.33) | ✅ bani |

Har ON clip ke baad: STS → speech-to-text se shabd milana → galat shabd par TTS ka tukda.

## 2. Awaazon ka prastaav (sirf naam; ID kisi file mein nahi)
| Pātra | Abhi (bani hui) | Kathadeep se vikalp — aap kaan se tay karein |
|---|---|---|
| Kṛṣṇa | Arjun — Gentle Audiobook Narrator | ✅ wahi (Kathadeep ka Rāma) |
| Vaiśampāyana (kathavaachak) | Sanjay — Mature Hindi Storyteller | Aakash Aryan (Kathadeep kathavaachak)? |
| Dhṛtarāṣṭra | Grandpa Danish — Rasped | Devrath (Kathadeep ke Daśaratha)? |
| Devavrata (yuva Bhīṣma) | Rudra — Warm, Calm | Taksh (Kathadeep ke Janaka)? |
| Bhīṣma (vriddh, trailer) | — | Guru — Deep, Calm and Breathy? |
| Karṇa | Neel — Dramatic Ancient Storyteller | naya |
| Śakuni | Anil — Calm horror narration | naya |
| Yudhiṣṭhira | Viraj — Calm Devotional (Kathadeep wala Viraj nahi) | naya |
| Bhīma | Ranga — Powerful | naya |
| Draupadī | Kanika — Confident | naya — Voice Design behtar |
| ākāśavāṇī | Roohi + Saanu + Anil (layer) | — |

## 3. Sound effects (✅ sab 43 bane hue, `TRL01_Audio_VO_SFX.zip` → `sfx/`)
| Shot | SFX |
|---|---|
| T01–T03 | SFX_TRL_DICE_SLOW, SFX_DICE_RATTLE, SFX_DICE_CLACK, SFX_AMB_ROOM_TONE |
| T04–T05 | SFX_CONCH_FAR (0:10.5), SFX_AMB_KURU_DAWN |
| T06–T07 | SFX_PRESSURE_BOOM, SFX_FLOWER_FALL, SFX_SKY_VOICE_BED |
| T09 | SFX_SACRIFICE_FIRE |
| T10–T14 | SFX_DICE_CLACK, SFX_AMB_COURT, SFX_TRL_SUBDROP (0:30.5) |
| T15 | SFX_CONCH_BHISHMA, SFX_CONCH_TUMULT_KURU |
| T16–T17 | SFX_CHARIOT_ROLL, SFX_TORCH |
| T18 | SFX_HEARTBEAT (+ thud) |
| T19 | SFX_SUN_BLAZE, SFX_VISHVARUPA |
| T20 | SFX_GANDIVA_TWANG |
| T21–T22 | SFX_TRL_GOLD_FORM, SFX_TRL_WHOOSH, SFX_TRL_BRAAM |

## 4. Sangeet — Flow Music (Avinash profile), ek cue
**Prompt** (sangeet sirf jahan zaroorat — sannate khaali):
```text
Epic Indian cinematic teaser score, instrumental, no vocals, no lyrics, wordless choir only where written, about 62 seconds.
[0:00-0:05] silence, then one deep sub pulse.
[0:05-0:11] low tanpura drone, distant breathy wordless male choir, dry wooden clicks.
[0:11-0:25] pakhawaj heartbeat at 72 BPM, low strings rising, deep drum hits at 0:11, 0:17 and 0:22.
[0:25-0:30] rattling wooden percussion accelerating, a creeping santoor chromatic motif; hard stop at 0:30.
[0:30-0:36] silence.
[0:36-0:42] a raw sarangi cry over a full orchestral swell, ending on one gigantic drum hit at 0:42.
[0:42-0:46] massed dhol, nagara and chenda war rhythm at 138 BPM, low brass stabs.
[0:46-0:48] silence.
[0:48-0:52] vast wordless choir and sub-bass bloom.
[0:52-0:53] silence.
[0:53-1:02] deep wordless male choir in five separated hammer-blow syllables over earth drums, one orchestral hit, long tail.
```
WAV download → `music/M01_teaser.wav` → speech-to-text se jaanchiye ki koi shabd / gaana na ghusa ho. Time pe theek na baithe to "replace section" se.
