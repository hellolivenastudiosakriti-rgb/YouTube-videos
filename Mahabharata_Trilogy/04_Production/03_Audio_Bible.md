# महाभारत त्रयी — AUDIO BIBLE (LOCKED v1.0)
Music · Sound effects · Voices · Mix — **Google Flow Music pehle, ElevenLabs sirf wahan jahan Flow nahi kar sakta.**
IDs yahin define hote hain; shooting scripts (`Part*/P*C*.md`) inhi IDs ko use karte hain; `tools/mbx.py compile` har ID check karta hai aur `build/cue_sheet.csv`, `build/sfx_usage.csv`, `build/vo_all.csv` banata hai.

---
## 0. TOOL REALITY CHECK (23 Nov 2026 — launch ke pehle khud verify karein)
| Tool | Kya karega | Abhi ki limits / shartein |
|---|---|---|
| **Google Flow Music** (pehle ProducerAI; Apr 2026 se Flow Music; Lyria 3 → **Lyria 3.5**, 29 Jul 2026) | Saara background score: themes, action, ambient, gaane | Track length + tempo control, **~3 min per generation**, *extend* aur *replace section*, apna audio upload karke remix/cover, **stem split**. Free tier mein daily credits; commercial use paid tiers (Starter / Plus / Member) par listed — monetize se pehle terms padhein. |
| **ElevenLabs Eleven v4** (28 Sep 2026; v3 fallback) | Saare dialogue aur narration (TTS), audio tags se acting | 90+ languages bataye gaye; Hindi ki quality **pehle 10 lines par test karein**. Tags jaise `[whispers]`, `[angry]` — SSML break tags v4 mein band hain, pause tags se hota hai. |
| **ElevenLabs Voice Design + Voice Remix + Voice Changer (STS)** | Har character ki locked voice; umar ke variants; Veo ki boli ko character ki awaaz mein badalna | Ek baar design karke "My Voices" mein VOX ID ke naam se save. Variant (jawaan/boodha) = usi voice ka Remix, nayi voice nahi. |
| **ElevenLabs Sound Effects v2** | Saare designed SFX + loopable ambience | **Max 30 s per generation**, seamless loop option, non-loop WAV 48 kHz. |
| **ElevenLabs Eleven Music** | Sirf exact-text Sanskrit chant cues (fallback) | Commercial use paid plan par, **lekin film/TV/radio self-serve terms se bahar** (Enterprise chahiye) — isliye isko **minimum** rakha hai. |
| **Veo 3.1 (Google Flow) native audio** | Clip ke andar ka Foley + lip-sync wali "temporary" boli | Final mix mein ambience/voice ElevenLabs se replace hogi (har clip ki native awaaz alag hoti hai = drift). |

---
## 1. LEITMOTIF MASTERS — Flow Music mein SABSE PEHLE yeh 17 banaiye
Har theme ka **ek approved master (2:30–3:00)** banega. Har scene-cue usi master ko **upload → remix/cover/extend** karke banega, taaki dhun poori trilogy mein ek rahe (music drift = 0).

| THEME | Name | TOOL | PROMPT (Flow Music / Lyria 3.5) | DUR |
|---|---|---|---|---|
| THM_MAIN | महाभारत — मुख्य थीम | FLOW | epic Indian orchestral main theme in a dark Bhairav-like mode, 72 BPM rising to 96, massive earth drums and pakhawaj ensemble, low brass, string ostinato, sixty-voice male chorus on long open vowels, a sustained conch-like horn call; heroic, tragic, ancient; no Western pop drums | 3:00 |
| THM_BHISHMA | भीष्म — प्रतिज्ञा | FLOW | solo cello lament in slow descending Darbari-like phrases, joined by low strings and soft distant drums, 60 BPM; the loneliness of an unbreakable vow | 3:00 |
| THM_KARNA | कर्ण — सूर्यपुत्र | FLOW | solo bansuri in sunset Marwa-like phrases, wounded and proud, slowly rising into a radiant brass 'sunrise' chord with strings, then collapsing back to the single flute | 3:00 |
| THM_DRAUPADI | द्रौपदी — अग्नि | FLOW | raw solo sarangi in Bhairavi, almost a human voice crying, low tanpura drone; second half a full orchestral swell with frame drums; fire and dignity | 3:00 |
| THM_SHAKUNI | शकुनि — पासे | FLOW | sly unsettling cue, dry pizzicato strings, wooden clicks and rattling dice-like percussion, low drone, a creeping descending chromatic motif on santoor, 84 BPM | 2:30 |
| THM_KRISHNA | कृष्ण — शांत केंद्र | FLOW | rudra veena drone and slow plucks, warm low strings, distant hummed male chorus, gentle mridangam, unhurried and knowing; the calm eye of a storm | 3:00 |
| THM_WAR | युद्ध | FLOW | relentless war ostinato at 138 BPM, massed dhol and nagara kettledrums, pakhawaj rolls, huge low hits, brass stabs, horn calls, a dissonant male choir underneath; brutal, no melody hero | 3:00 |
| THM_DHARMA | युधिष्ठिर — धर्म | FLOW | tanpura drone, solo male ālāp without words, sparse strings; steadfast and sorrowful | 2:30 |
| THM_BHIMA | भीम — वायुपुत्र | FLOW | heavy mridangam and dhol groove, low brass growls, roaring horns, joyful brute strength that can turn terrifying | 2:30 |
| THM_ARJUNA | अर्जुन — गांडीव | FLOW | rising string arpeggios over a metallic bowstring-like pluck motif, noble horns, focused and graceful, 90 BPM | 2:30 |
| THM_DURYODHANA | दुर्योधन — अभिमान | FLOW | proud slow march on nagara and low brass with a nasal shehnai-like reed, wounded royal pride | 2:30 |
| THM_KUNTI | कुंती — छिपा प्रेम | FLOW | a lullaby fragment hummed by a soft female voice over swarmandal plucks and low strings; secret love and guilt | 2:30 |
| THM_FRAME | सर्पसत्र — कथा-मंडप | FLOW | ritual dread: low drone, crackling fire, hissing textures, distant murmured male chant without clear words, slow frame drum | 2:30 |
| THM_KALA | काल — नियति | FLOW | cosmic inhuman cue: overtone throat-singing drone, sub-bass pulses, slow cymbal swells, a choir that sounds like wind; time devouring everything | 3:00 |
| THM_VAN | वनवास | FLOW | longing forest theme: bansuri and soft strings, monsoon textures, distant birds, slow 66 BPM | 2:30 |
| THM_ABHIMANYU | अभिमन्यु — बालवीर | FLOW | bright youthful heroic theme: fast strings, ringing horns, war drums, 120 BPM, ends broken on a single note | 2:30 |
| THM_GANGA | गंगा — माँ | FLOW | flowing harp and jal-tarang arpeggios, wordless female choir, water textures; a river who is also a mother | 2:30 |
| THM_BHUMI | भूमि — सबकी माँ | FLOW | one bowed low string that moves like slow water, very few notes, answered far away by a second; no drums; the earth who outlasts every king (6.5–6.13) | 2:00 |

---
## 2. SCENE CUES — chapter-wise (MUS_*). TOOL: FLOW = Flow Music · ELM = ElevenLabs Music · SIL = jaan-boojh kar silence (no cue generation)
| CUE | Moment | TOOL | PROMPT (base theme + scene change) | DUR |
|---|---|---|---|---|
| MUS_P1C01_A | The first line (1.1.0): earth drums out of silence | FLOW | earth drums only, 72 BPM, starting from near silence, slowly building, no melody | 0:20 |
| MUS_P1C01_C | Sarpasattra | FLOW | THM_FRAME with screaming-serpent textures underneath | 2:30 |
| MUS_P1C01_D | TITLE — म…हा…भा…र…त (the chapter-end title after the vow, A04.6) | ELM | THM_MAIN chorus: deep male choir sings five separated hammer-blow syllables "Ma… ha… bhaa… ra… ta" over earth drums and conch horn, 7-second stretch, then orchestral hit | 0:45 |
| MUS_P1C01_E | Gaṅgā's seven sons | FLOW | THM_GANGA turned uneasy, a repeated splash-like harp figure | 2:30 |
| MUS_P1C01_F | The arrow dam (only heroic Bhīṣma) | FLOW | THM_BHISHMA made heroic: cello + low brass + pit drums, building to a burst | 2:00 |
| MUS_P1C01_G | Four golden years | FLOW | warm pastoral strings and bansuri, father and son | 0:50 |
| MUS_P1C01_H | Fragrance on the wind | FLOW | mysterious romantic cue, santoor and strings, river at dusk | 2:00 |
| MUS_P1C01_I | The vow | FLOW | THM_BHISHMA: one solitary cello note growing; at the vow a choir rises as flowers fall; ends in awe | 3:00 |
| MUS_P1C01_J | The boon | FLOW | THM_BHISHMA resolving into the loneliest chord of the film | 1:30 |
| MUS_P1C01_K | Brahmā\'s hall, the Vasus, Pratīpa, the puppet tale (added 23 Dec) | FLOW | weightless drone of conch overtones and a low bansuri, THM_GANGA hidden far beneath, no beat | 3:10 |
| MUS_P1C02_A | The breaking line (montage) | FLOW | THM_KALA with strings, a heartbeat-like drum, montage pace | 3:00 |
| MUS_P1C02_B | Niyoga | FLOW | dark lamp-lit texture, low reeds, unease | 1:30 |
| MUS_P1C02_C | The blindfold | FLOW | one low drone that stops dead when the knot tightens | 1:00 |
| MUS_P1C02_D | Sūrya's mantra | FLOW | rising heat drone, shimmering strings, blinding crescendo | 2:00 |
| MUS_P1C02_E | The basket on the river | FLOW | THM_KARNA first statement (bansuri alone) answered by THM_KUNTI hum | 2:00 |
| MUS_P1C02_F | Kindama | FLOW | tense forest cue, sudden stop on the arrow | 1:00 |
| MUS_P1C02_G | Births and the split rock | FLOW | wonder cue with a sub-boom on the rock splitting | 1:30 |
| MUS_P1C02_H | The hundred pots and the jackals | FLOW | dread; THM_DURYODHANA first faint statement; lids like a funeral drum | 2:00 |
| MUS_P1C02_I | Mādrī's pyre | FLOW | grief, wordless female vocalise, fire crackle | 1:30 |
| MUS_P1C02_J | The ṛṣis vanish | FLOW | eerie suspended chord, then nothing | 1:00 |
| MUS_P1C02_K | Satyavatī walks into the forest | FLOW | THM_GANGA as an elegy, strings only | 1:30 |
| MUS_P1C02_L | Kāśi — one against all (screenplay A05, added 19 Dec) | FLOW | THM_BHISHMA at war: pit drums and low brass under fast strings, a taut bowstring motif; at the volley of ten thousand arrows it holds one note, then bursts; it fades out on wheels and wind | 2:00 |
| MUS_P1C03_A | Bhīma the bully | FLOW | THM_BHIMA as playful percussion | 1:00 |
| MUS_P1C03_B | Pramāṇakoṭi — feast to drowning | FLOW | festive to sinister; underwater section slows to a heartbeat | 2:30 |
| MUS_P1C03_C | Cobras and kālakūṭa | FLOW | creeping strings; a held silence while Bhīma eats and nothing happens (1.119.40–41) | 1:30 |
| MUS_P1C03_D | Droṇa and the reeds | FLOW | austere cue, single plucked string, reeds clicking | 1:30 |
| MUS_P1C03_E | Ekalavya's devotion | FLOW | THM_VAN forest bansuri, devotional | 1:30 |
| MUS_P1C03_F | Seven arrows | FLOW | sudden held breath, string tremolo | 1:00 |
| MUS_P1C03_G | The thumb | SIL | NO MUSIC — only birds stopping and breathing | 0:00 |
| MUS_P1C03_H | The bird test | FLOW | THM_ARJUNA first statement, narrowing focus | 1:30 |
| MUS_P1C03_I | Crocodile and brahmaśiras | FLOW | short action cue then an ominous hush | 0:50 |
| MUS_P1C03_J | Arena display | FLOW | festive drums, THM_ARJUNA bright | 2:00 |
| MUS_P1C03_K | Karṇa walks in | FLOW | THM_KARNA brass sunrise over the bansuri; hard cut | 1:30 |
| MUS_P1C04_A | The challenge — the sky chooses | FLOW | THM_KARNA against THM_ARJUNA in counterpoint, storm drums vs radiant brass | 2:30 |
| MUS_P1C04_B | Kuntī faints | SIL | NO MUSIC | 0:00 |
| MUS_P1C04_C | Coronation of Aṅga | FLOW | regal processional, conches, drums | 1:30 |
| MUS_P1C04_D | The father | FLOW | tender strings, THM_KARNA fragment | 1:00 |
| MUS_P1C04_E | Duryodhana's roar | FLOW | THM_DURYODHANA bursting into full march | 1:00 |
| MUS_P1C04_F | Torches | FLOW | THM_KUNTI secret smile woven with THM_KARNA | 1:30 |
| MUS_P1C04_G | Drupada humbled | FLOW | military cue, then bitter quiet | 1:30 |
| MUS_P1C04_H | Vidura's riddle | FLOW | suspense drones, whispered textures | 1:30 |
| MUS_P1C04_I | A year in the lac house | FLOW | ticking suspense, low pulses | 2:00 |
| MUS_P1C04_J | Windy night — six living beings (screenplay A16; "a fierce wind", not a storm, 1.136.9) | FLOW | dread to dead silence before ignition | 1:05 |
| MUS_P1C04_K | Inferno and the run | FLOW | THM_BHIMA heroic run, massive percussion | 2:30 |
| MUS_P1C04_L | Hāstinapura mourns ("Today Pāṇḍu has died", 1.137.11); Vidura grieves little | FLOW | THM_DHARMA with an elegy for Hastinapura | 1:35 |
| MUS_P1C05_A | The banyan; Bhīma's watch; Hiḍimba and his sister; the fight away from the sleepers | FLOW | a low, quiet drone under the sārasa cries for the watch, a tender line for Hiḍimbā, then raw forest-fight percussion (THM_BHIMA) | 3:40 |
| MUS_P1C05_B | By day only; the flight; Ghaṭotkaca | FLOW | wild tender cue for the plea and the flight, huge drums for the giant child, a low close for Indra's purpose | 1:20 |
| MUS_P1C05_C | Vyāsa and Ekacakrā; the wailing house; Kuntī's choice; Baka; the festival | FLOW | a calm ascetic line for the road and Vyāsa; a bare, aching cue for the family, lifted by the boy's blade of grass; Kuntī's resolve; a comic march for the meal turning horrific for the fight (THM_BHIMA); a festive close | 5:00 |
| MUS_P1C05_D | Born of fire | FLOW | the guest's tale, Drupada's search, the fire, Droṇa's pupil (S12–S15); THM_DRAUPADI first statement — sarangi rising out of fire roar at Kṛṣṇā (S14) | 4:00 |
| MUS_P1C05_E | The road north; Gandharva on the Gaṅgā | FLOW | the road and Vyāsa (S16–S17); night action cue with eerie strings for the torch on the Gaṅgā (S18); quiet for the gandharva's word and Dhaumya (S19–S20) | 3:00 |
| MUS_P1C05_F | Svayaṁvara pageant | FLOW | the road with the brāhmaṇas, the potter's workshop, Drupada's bow (S21–S23); royal pageant and the purohita's silence (S24); the kings who fail, THM_KRISHNA almost subliminal at the five (S25) | 3:55 |
| MUS_P1C05_G | The bow | FLOW | THM_ARJUNA payoff, five beats for five arrows (S26); the white garland (S27) | 1:50 |
| MUS_P1C05_H | Kings' brawl | FLOW | the kings' anger, Bhīma's tree, Kṛṣṇa's recognition (S28); light THM_WAR, Karṇa–Arjuna exchange, Bhīma–Śalya (S29) | 2:50 |
| MUS_P1C05_I | "Sab milkar bhogo" | FLOW | Kuntī's held worry (S30); then a comic sting, a held question and the silent look of the five (S31) | 1:25 |
| MUS_P1C05_J | Five weddings | FLOW | joyful shehnai wedding music, folk drums (S39); soft, with a THM_KUNTI phrase, for Kuntī's blessing (S40) | 0:35 |
| MUS_P1C05_K | Indraprastha rises | FLOW | warm, the road back and the welcome (S46–S48); a building montage for the CE's moats, wall and gates, rising to a full swell (S49) | 1:05 |
| MUS_P1C05_L | Sunda–Upasunda (shadow play) | FLOW | shadow-puppet theatre ensemble: harmonium-free, mukhavina reed, chenda drum; Nārada, the tale, the compact (S50) | 0:35 |
| MUS_P1C05_M | Twelve years (Ulūpī, Citrāṅgadā, crocodiles) | FLOW | the river at Gaṅgādvāra, one held note under the water (S53); travel montage, sea and river colours (S54); THM_KRISHNA, warm, at Prabhāsa and the Dvārakā welcome (S55) | 1:20 |
| MUS_P1C05_N | Raivataka festival | FLOW | festive Yādava song with joyful wordless chorus, clapping, drums (S56); the song breaking into drums for the abduction (S57); the song again, slow, at the wedding (S60) | 1:15 |
| MUS_P1C05_O | Five husbands | FLOW | THM_KRISHNA, warm, at the first meeting (S32); a quiet night line for the foot-pillow (S33); unease turning to hope for Drupada (S34); a calm, dignified line for the purohita, the weapons and the debate (S35–S36); Vyāsa (S37); a held, shimmering chord for the five Indras (S38) | 3:25 |
| MUS_P1C05_P | Hāstinapura reacts | FLOW | low and sour for the kings and Duryodhana (S41); a bright false phrase for "by luck", then a held note (S42); the phrase turned dark for the mask (S43); drums rising under Karṇa (S44); steady and grave for the council (S45) | 3:20 |
| MUS_P1C05_Q | A breath of joy | FLOW | one quiet sarangi-like line under Draupadī's words (S61); warmth on the embrace (S62); the Yādava festive song again for the gifts (S63); a first soft hint of THM_ABHIMANYU at the birth (S64); lullaby-warm for Draupadī's sons (S65); the picnic's own flutes, vīṇās and mṛdaṅga (S66) | 1:47 |
| MUS_P1C06_A | "I am Pāvaka" | FLOW | heat drone, crackling, under the brāhmaṇa's request (S01) and Arjuna's needs (S02) | 1:40 |
| MUS_P1C06_B | Varuṇa's gifts | FLOW | THM_ARJUNA with THM_MAIN horns; awe at the bow and the chariot (S03); the discus and the mace (S04) | 1:30 |
| MUS_P1C06_C | Khāṇḍava burns | FLOW | THM_WAR 138 BPM with a dissonant choir that makes the audience uneasy; from the seven flames (S04) to Maya (S11), dropping out under the sky-voice (S10) and to zero on the four chicks (S11) | 5:00 |
| MUS_P1C06_D | The fire ends | FLOW | one held low string under Indra's boons and the six days (S12); THM_KRISHNA very quiet on the riverbank (S13) | 1:06 |
| MUS_P1C06_E | Maya's hall | FLOW | THM_KRISHNA, quiet, under Maya's offer and the farewell (S14–S15); glassy textures of struck stone and bronze for the mace and the hall, a held note on the pond (S16–S18); THM_MAIN low under Pāṇḍu's message (S19). The Jarāsaṃdha council (S20–S21) plays dry | 3:00 |
| MUS_P1C06_F | Jarāsaṃdha | FLOW | puppet-theatre strings under Kṛṣṇa's telling (S22); a road pulse east (S23); at Girivraja only the bull-hide drums, heard in the scene (S24); no music under the challenge (S25) or the fight (S26); one roaring brass-and-drum sting at the kill (S27); THM_KRISHNA in brass for the chariot and Garuḍa, then quiet strings for the freed kings and the return (S28–S29) | 2:30 |
| MUS_P1C06_G | The four quarters; the Rājasūya begins | FLOW | a march in four voices, one for each quarter (S30–S33); it falls away at the gate of the Northern Kurus (S32); full drums at Karṇa (S33); held breath under the fire (S34); THM_KRISHNA as he enters Indraprastha, then the Rājasūya, regal (S35) | 2:00 |
| MUS_P1C06_H | The first honour and Śiśupāla | FLOW | regal at the altar (S36); tense, rising under the insults (S37–S40); puppet-theatre strings under the two told tales, the haṃsa (S40) and the birth (S41); iron under Bhīṣma (S42); cuts dead at the discus mid-word (S43); rain; regal and quiet as Kṛṣṇa leaves; one held note in the empty hall (S44) | 5:00 |
| MUS_P1C06_I | The pool | FLOW | light cue under the crystal floor; it sours at the laughter and stops on his still face (2.43.7–8) | 0:35 |
| MUS_P1C06_J | Śakuni's way | FLOW | THM_SHAKUNI full statement on the road (2.44.18–19); low under the chamber and Kali's door; warped under Duryodhana's memory of the laughter, the tribute and the consecration; the theme returns on "the dice are my arrows" (2.51.3) | 3:47 |
| MUS_P1C06_K | The invitation | FLOW | almost nothing under the vow (2.52.16); a slow pulse under the journey; one deep bheri as the five walk into the hall at dawn | 0:38 |
| MUS_P1C07_A | The game | FLOW | THM_SHAKUNI over the bheri pulse, one beat per stake; it thins to a drone under Vidura (S03), stops for the description of Draupadī (S06) and ends on one bheri at the last "won" (S07) | 7:00 |
| MUS_P1C07_B | "Let her sweep the house"; the usher (S08–S09) | FLOW | a tight tension drone under Vidura's warning; it follows the usher to her rooms and stops dead in the hall at her question | 2:10 |
| MUS_P1C07_C | By the hair (S10) | FLOW | low strings only; one bar of chant under the Rājasūya insert; it thins under her words to the elders | 1:30 |
| MUS_P1C07_D | "Dharma is subtle"; Vidura; "slave or not slave" (S11, S16–S17) | FLOW | near-silence; puppet-theatre strings under Prahlāda's tale (S16) | 2:30 |
| MUS_P1C07_E | Bhīma, Arjuna, Vikarṇa, Karṇa (S12–S14) | FLOW | taut strings, a rising pulse; it stops on Karṇa's last word | 2:30 |
| MUS_P1C07_F | The garment (S15) | SIL | ABSOLUTE SILENCE — room tone and the cloth only | 0:00 |
| MUS_P1C07_G | Bhīma's vows (S15, S19) | FLOW | a sub-bass swell under his voice, then cut; the same under the thigh vow | 0:45 |
| MUS_P1C07_H | The boons; "the boat"; the return (S22–S24) | FLOW | THM_DRAUPADI full payoff, orchestra rises once under "लोभ धर्म के नाश के लिए है"; low under Karṇa and Bhīma; resolves as they leave (a false relief) | 2:15 |
| MUS_P1C07_I | Anudyūta (S25–S27, S29) | FLOW | the bheri pulse returns, colder; it stops dead for "जितम्!"; low again under Bhīma's blood vow | 2:30 |
| MUS_P1C07_J | The four vows (S30) | FLOW | THM_MAIN rises from Bhīma's first word — then cut dead on Nakula's last | 1:00 |
| MUS_P1C07_K | Departure — Dhaumya sings the Sāmans of Yama (S32) | ELM | slow solemn Sāmavedic-style chant by one priestly male voice over a low drone, ancient and funereal; **wordless** (vowels only: the only Sanskrit spoken in 1A is 1.94.88ab and "जितम्!") (if ELM refuses, layer VOX_35 humming) | 1:00 |
| MUS_P1C07_L | Droṇa; Dhṛtarāṣṭra and Saṃjaya (S34–S35) | FLOW | almost nothing: a low drone and a few strings; silence under the last line (no conch: not CE) | 2:30 |
| MUS_P1C07_Z | End credits — Part I | FLOW | THM_MAIN full concert suite with all leitmotifs | 3:00 |
| MUS_P2C01_A | Cold open — the śamī (S01–S03) | FLOW | low earth drums and wind; one bowstring note as each bow is unstrung; no choir, no conch (not CE); hands into THM_MAIN's first phrase under the title "अज्ञातवास" | 3:00 |
| MUS_P2C01_B | Kirmīra, told by Vidura (S13–S17) | FLOW | low night dread under the telling; wind and percussion fight cue; resolves, then nothing under the king's sigh | 2:45 |
| MUS_P2C01_C | Out of the gate; the first night; the Sun's food (S04–S06) | FLOW | the gate: a wail rising under the crowd; the night: wordless Vedic voices (no words: the 108 names too are music); THM_DHARMA into the sunrise swell | 3:00 |
| MUS_P2C01_D | Vidura sent away and recalled (S07–S09) | FLOW | anxious strings resolving warm | 1:40 |
| MUS_P2C01_E | Karṇa's plot; Vyāsa and the weeping cow; Maitreya's curse (S10–S12) | FLOW | low dread under the plot; tender for Surabhi, then rain; dread again on the thigh-slap | 2:20 |
| MUS_P2C01_F | Kṛṣṇa and Draupadī; "had I been in Dvārakā" (S18–S22) | FLOW | THM_KRISHNA with full orchestra under THM_DRAUPADI | 4:00 |
| MUS_P2C01_G | Saubha, the city in the sky (S23) | FLOW | aerial battle over the sea: the false message, the falling father, the discus; no "iron" (3.16.3; 3.23.39) | 0:30 |
| MUS_P2C02_A | Dvaitavana argument (S01–S03) | SIL | NO MUSIC — the evening, the fire, the voices | 0:00 |
| MUS_P2C02_B | Bhīma falls silent; Vyāsa (S03–S04) | FLOW | a single drone as Bhīma falls silent (3.37.19), opening out as Vyāsa comes | 0:30 |
| MUS_P2C02_C | Arjuna leaves (S05) | FLOW | THM_VAN farewell; Draupadī's blessing | 1:00 |
| MUS_P2C02_D | Indrakīla; the ascetic is Śakra (S06) | FLOW | high strings and wind; one warm chord on "I am Śakra" | 1:00 |
| MUS_P2C02_E | Four months of tapas; the seers go to Śiva (S07) | FLOW | THM_KALA slowed, one phrase a month; a vast low drone under Śiva | 1:00 |
| MUS_P2C02_F | Kirāta fight (S08–S10) | SIL | NO MUSIC — the forest falls silent (3.40.6); breath, bowstrings, blows, laughter | 0:00 |
| MUS_P2C02_G | Śiva revealed, Pāśupata (S11) | FLOW | THM_KALA with a vast choir, then stillness | 1:15 |
| MUS_P2C02_H | The world-guardians; Mātali's chariot (S12–S13) | FLOW | THM_MAIN on horns | 1:30 |
| MUS_P2C03_A | The road of stars; Amarāvatī; Indra's throne (S01) | FLOW | soaring cue through cloud and stars, settling warm at the throne | 0:30 |
| MUS_P2C03_B | Gandharva music; Lomaśa (S02) | FLOW | diegetic gandharva chamber music: vīṇā, drums, a voice singing sargam | 0:30 |
| MUS_P2C03_C | Apsaras dance; five years (S01) | FLOW | celestial dance music, anklet rhythm | 0:15 |
| MUS_P2C03_D | Nala–Damayantī (shadow play, S08–S13) | FLOW | one unbroken shadow-puppet ensemble: small drum, reed, bells; courtly at the svayaṃvara, thinning to one reed in the forest, a galloping drum for the drive, back to the first dance tune at the single stake | 3:50 |
| MUS_P2C03_E | The road and the map (S19–S20) | FLOW | a walking pulse on a frame drum with one folk reed; under the map it becomes the puppet ensemble, small and quick; it stops dead at Hemakūṭa | 1:00 |
| MUS_P2C03_F | Gandhamādana storm (S27) | FLOW | storm cue: low strings and skins, no cymbal and no thunder-like hit; it stops dead for eight seconds of silence and slams back | 0:32 |
| MUS_P2C03_G | The saugandhika lotus (S31); the same tune under Draupadī's second wish (S48) | FLOW | delicate wonder: one bansuri and a few plucked notes, like something turning in the air; in S48 it stops on his first step | 1:03 |
| MUS_P2C03_H | "Who is this Hanumān?"; the tail (S34–S35) | FLOW | THM_BHIMA as a comic swagger, very light under the talk; it stumbles at the left hand, strains at both arms, and stops on his shame | 1:20 |
| MUS_P2C03_I | Hanumān's form; the embrace; the promise (S37–S38) | FLOW | a small tender line; THM_KALA swells to its full size for the form; tender again in the embrace; one deep brass phrase at "on Vijaya's banner" | 1:32 |
| MUS_P2C03_J | The fight in the lake; the fight in the wood (S40, S45) | FLOW | short brutal action: skins and low brass, no melody; cut dead by Kubera's laugh, and in the wood by the fruit | 0:58 |
| MUS_P2C03_K | Hāstinapura's fear; Kāmyaka; "so be it" (S03–S05) | FLOW | low THM_KALA pulse under the blind king; THM_VAN for Kāmyaka; one phrase of THM_KRISHNA at "so be it" | 1:00 |
| MUS_P2C03_L | The low flight to Badarī (S30) | FLOW | Ghaṭotkaca's deep even drums, like big slow wings, under an opening string line; it widens at Kailāsa and ends on one small bell | 0:34 |
| MUS_P2C03_M | The gandharvas' song of Rāma, far off (S36) | FLOW | high voices and one vīṇā from far across a valley, wordless, very old and very happy | 0:26 |
| MUS_P2C03_N | Sahadeva against the sunset (S44) | FLOW | one low string held like a drawn bow, slowly tightening; it stops when Bhīma appears | 0:20 |
| MUS_P2C03_O | Four years; the road to the path that is not for men (S46) | FLOW | THM_VAN walking: bansuri and soft strings, rising with the mountain and thinning as the air thins | 0:30 |
| MUS_P2C03_P | Kubera's peak: the conch; Maṇimat (S49–S50) | FLOW | small wind-bells alone, broken by the conch; then skins, low brass and iron; everything out for the leap | 0:43 |
| MUS_P2C03_Q | Kubera's train; "Time had killed them already"; the curse (S52–S54) | FLOW | heavy, slow gold: deep horns and a hum of many voices that comes like anger and turns kind; one bare drone in the flashback; it goes off west with the horses | 1:20 |
| MUS_P2C04_A | Arjuna returns; Indra on the mountain (S02–S03) | FLOW | THM_ARJUNA radiant; it holds its breath while he speaks to Draupadī | 0:50 |
| MUS_P2C04_B | The Nivātakavacas; Hiraṇyapura (S06–S07) | FLOW | sea-swell and iron, a festival tune far off for the flying city; everything out at "प्राणियों का कल्याण हो"; not a note of triumph after it | 1:21 |
| MUS_P2C04_C | The python (S12) | FLOW | a low coil of a pulse that gets slower as it gets tighter; out at Bhīma's "न तुम पर क्रोध करता हूँ" | 0:34 |
| MUS_P2C04_D | The honey; the plan; the march (S24–S26) | FLOW | THM_SHAKUNI with THM_DURYODHANA, sweet and a hair out of tune; it swells to a whole city on the road | 1:17 |
| MUS_P2C04_E | The gandharvas; Karṇa runs; taken alive (S28–S29) | FLOW | cold silver action: harp-like plucks turned into arrows; it stops dead at "दंड दो", and again when a hand closes on a wrist | 0:47 |
| MUS_P2C04_F | Four against thousands; the unseen archer (S32–S33) | FLOW | THM_ARJUNA at full strength; it stops when he shuts his eyes; one vīṇā note when he knows his friend | 0:40 |
| MUS_P2C04_G | The fast; Rasātala; told to nobody (S37–S39) | FLOW | a dark turn of THM_FRAME, lower and lower; a red, breathing cavern; at the oath THM_KARNA with a wrong note under it | 1:39 |
| MUS_P2C04_H | The golden plough; the oblation of wrath (S41) | FLOW | ritual drums that never become joyful; far away under Bhīma's words | 0:26 |
| MUS_P2C04_I | The chase and the fight (S51–S53, S55, S57) | FLOW | horse-drums without a tune, starting under Yudhiṣṭhira's second line; THM_DRAUPADI cut into them; it stops when he says "मारना नहीं" | 1:34 |
| MUS_P2C04_J | Five tufts; the boon (S58, S60) | FLOW | one dry plucked note for each tuft; silence; then a single very low pulse by the river, the seed of THM_KALA for Abhimanyu's day | 0:49 |
| MUS_P2C04_K | The wheel of the sun; a day like a year (S01) | FLOW | THM_KALA as a slow turning wheel, one soft drum per turn | 0:24 |
| MUS_P2C04_L | Arjuna's tale (S04–S05) | FLOW | a low tale-drone by the fire; it opens into strings when he remembers | 1:08 |
| MUS_P2C04_M | The weapons shown; Nārada (S09) | FLOW | one rising note that takes away the sounds of the world one by one: leaves, water, wind, breath; it stops at Nārada's first word | 0:43 |
| MUS_P2C04_N | Four years like one night; the way down (S10–S11) | FLOW | THM_KALA, its wheel weightless and quick, high strings; the low notes come back one by one on the way down | 0:44 |
| MUS_P2C04_O | The litter; Nahuṣa freed; the twelfth year (S16) | FLOW | a hymn-like rise that breaks into falling bells, silence under his words, one clear chord when he stands up | 0:24 |
| MUS_P2C04_P | Rains, autumn; Kṛṣṇa comes (S17) | FLOW | THM_VAN under rain, then clear and high under the stars; THM_KRISHNA arrives with the wheels | 0:21 |
| MUS_P2C04_Q | The one ocean; "this Janārdana" (S20–S21) | FLOW | one low tone without a pulse; it stops dead when the child speaks; it turns into THM_KRISHNA when the camera finds him on the ground | 0:37 |
| MUS_P2C04_R | The two friends; five names (S22–S23) | FLOW | light plucks and a little frame drum, laughing; under the names THM_DRAUPADI on five single sarangi notes | 1:01 |
| MUS_P2C04_S | The deer; eleven years (S43) | FLOW | THM_VAN very old and thin, one flute; a little warmth under Vyāsa's hand | 0:31 |
| MUS_P2C04_T | A morning; a wedding drum in the wood (S44–S48) | FLOW | THM_VAN with birds; a merry wedding drum coming nearer, a little too loud; it stops when he talks past the pot | 1:46 |
| MUS_P2C04_U | She names them (S54) | FLOW | THM_DRAUPADI, broad and sure, and in it for a moment each brother's own colour: two drums, low brass, one plucked string, a flute, a held high note; it stops before "जीते जी" | 1:06 |
| MUS_P2C05_A | Sūrya's warning | FLOW | THM_KARNA in a dream key | 1:30 |
| MUS_P2C05_B | Cutting the armour | SIL | NO MUSIC during the cut — breath, blade, river | 0:00 |
| MUS_P2C05_C | Vaikartana | FLOW | THM_KARNA after the cut, brass rising like the sun | 1:30 |
| MUS_P2C05_D | The deer and the thirst | FLOW | chase into exhaustion | 1:00 |
| MUS_P2C05_E | The beautiful lake (S24–S28) | FLOW | one long, lovely, motionless chord (glass, tanpura, a distant female hum) that never resolves; it returns a little shorter for each brother; in S28 it opens to its full width and breaks off in the middle when he looks down | 2:00 |
| MUS_P2C05_F | The questions (S30–S31) | FLOW | one tanpura string that begins with the first question; a new string joins every few answers; all of them stop together at "what is a man?" | 2:04 |
| MUS_P2C05_G | "I am your father" (S32–S33) | FLOW | one voice, then THM_DHARMA in full, warm for the first time; the phrase that has hung open since the dice game is resolved on the last word | 1:20 |
| MUS_P2C05_H | "Carry her"; the śamī (S40–S41) | FLOW | low, tired walking strings and wind; opens warm once, when he lifts her; then one falling bowstring note for each of five bows, the last like far thunder, and after it nothing | 1:40 |
| MUS_P2C05_I | Five disguises (S36–S39) | FLOW | one small sound for each name (a rattle, a ladle on a pot, an ankle-bell, a hoof, a cow-bell, a comb), joining one after another into a light rhythm; it stops dead on Arjuna's wrists and on the word "hair". Never comic on Bṛhannaḍā | 2:20 |
| MUS_P2C05_J | The Rāma shadow play (S02–S07) | FLOW | the leather-puppet band: small drum, one reed, a plucked string, always walking; war drums in S06 that stop when the five lights go out; silence from Rāma's first word to Sītā until Vāyu's wind | 3:06 |
| MUS_P2C05_K | Sāvitrī walks behind Death (S09) | FLOW | a few cold plucked notes and a walking step; at each boon one more string joins; it stops before "जीवित हो" | 0:40 |
| MUS_P2C05_L | The girl who called the Sun (S14–S17) | FLOW | the heat drone of MUS_P1C02_D, but nearer and lower; it holds its breath in S15; then THM_KUNTI, a hum, over black water; THM_KARNA on a bansuri alone when the basket reaches the great river | 1:46 |
| MUS_P2C05_M | Virāṭa's hall (S42, S43, S45) | FLOW | a warm, rustic court tune, small drums, a nasal reed and a plucked string; it stumbles on the same wrong note each time the king guesses right, and goes on | 1:20 |
| MUS_P2C05_N | Bṛhannaḍā (S45) | FLOW | begins as footsteps, a slow great drum with bangles on the off-beat; thins to one veena string under his voice; ends as a veena and mṛdaṅga lesson with girls' voices. Majestic, never comic | 1:00 |
| MUS_P2C05_O | The string; the back lane (S47) | FLOW | one plucked string that is pulled and let go, a soft hand-drum walking under it, sly in the hall, tender in the lane; ends on the string let go | 0:55 |
| MUS_P2C05_P | Brahmā's festival (S48) | FLOW | a hundred festival drums, reeds and conches, broad and joyful; thins out when the king points; returns for the walk into the ring; stops dead at the whirl and does not come back | 0:50 |
| MUS_P2C06_A | Kīcaka (S01–S03) | FLOW | a low, slow pulse of threat, one bowed string and a skin drum; never sensual, never a love theme; thins to one string when she answers | 1:50 |
| MUS_P2C06_B | The kick, the words, the queen (S04–S06) | SIL | NO MUSIC | 0:00 |
| MUS_P2C06_C | The kitchen at night (S07–S11) | FLOW | THM_DRAUPADI on one sarangi, very near, no drone; it stops in the middle of a note when her hands come into the light (S11-03) | 3:30 |
| MUS_P2C06_D | The dance hall (S16–S17) | SIL | NO MUSIC: two breaths, and a wall of ankle-bells | 0:00 |
| MUS_P2C06_E | The tree; a hundred and five (S18-11, S19) | FLOW | begins as one low stroke on her last word; then low drums, running, no brass and no victory theme; it stops dead when he touches the knot (S19-08) | 0:45 |
| MUS_P2C06_F | The spies; little of the time (S22–S23) | FLOW | THM_DURYODHANA very low, one drum and one reed, only in the gaps of the water-clock's drip | 1:50 |
| MUS_P2C06_G | The prince without a charioteer (S33, S35, S36-01) | FLOW | one cheeky reed and a small hand-drum, strutting; it trips over its own feet on the name "Arjuna" (S33-04); in S35 it dances round the armour; in S36 it is cut off by the sight of the army, in the middle of a flourish | 2:30 |
| MUS_P2C06_H | The ten names; the tenth name (S42-06, S43) | FLOW | ten single strokes on one great drum, each a little nearer, the eighth almost only a breath; under the ninth and the tenth the first whole phrase of THM_ARJUNA for a year; in S43 only its shadow on low strings, and one flute for his father's name (S43-04) | 1:00 |
| MUS_P2C06_I | One chariot against six | FLOW | THM_WAR with THM_ARJUNA on top | 3:00 |
| MUS_P2C06_J | Sammohana and the cloths (S75-05 to S76) | FLOW | eerie, tender hush: one held glass note under wind; on S76-01 a doll's bell and four notes of the dancing-hall rhythm; for each cloth one plucked note, five in all; it stops when Bhīṣma's arrows come | 0:59 |
| MUS_P2C06_K | Even on Indra's seat (S88) | FLOW | THM_MAIN: nothing in S87; it begins on the name "Yudhiṣṭhira", with the sun, on low horns; earth drums at the pace of walking elephants under the shadows; full choir for four bars; it stops dead before the answer to the last question | 0:46 |
| MUS_P2C06_L | The oath before the Sun (S03) | FLOW | one held high note, warm, almost nothing; it follows her out of the frame | 0:20 |
| MUS_P2C06_M | Bhīma goes to Kīcaka in his mind (S12) | FLOW | one skin drum, very slow, like the pulse of a large animal; it goes on over black into B30 | 0:20 |
| MUS_P2C06_N | The lamp before it goes out (S15) | FLOW | one bowed string that climbs and climbs, bright, almost beautiful; cut off with the lamp | 0:16 |
| MUS_P2C06_O | Free of debt; thirteen days (S20–S21) | FLOW | THM_DRAUPADI on one sarangi, for the first time light; it stops while Bṛhannaḍā speaks (S21-04) and ends on one small bell | 1:00 |
| MUS_P2C06_P | Where King Yudhiṣṭhira is (S24) | FLOW | THM_DHARMA: tanpura and one male voice without words, opening into soft strings over the fields; cut to nothing for four seconds at the word "fear" (S24-05), and on again | 0:55 |
| MUS_P2C06_Q | Two lines in the sand, two lines of dust (S25-08 onward) | FLOW | a low frame-drum pulse, then a second one against it, a little faster; cut to silence on the last dot | 0:22 |
| MUS_P2C06_R | The thirteenth year is over; the army arms (S26) | FLOW | silence on the wall; then low war-drums that build one layer with each armour; no THM_MAIN: nobody knows yet who is riding | 0:45 |
| MUS_P2C06_S | Fireflies (S27) | FLOW | one long string tone and a slow frame drum heard as if through dust; a single glassy shimmer when the arrows light up (S27-04); breaks off in the dark | 0:40 |
| MUS_P2C06_T | The tree; the old man with the mace (S29-04 to S30) | FLOW | THM_BHIMA hinted on low drums and one happy double-reed; in S30-04 it turns into a stamping folk dance for an old man; ends on the lion's one bar | 0:55 |
| MUS_P2C06_U | By the fire (S31) | FLOW | one plucked string, warm, unhurried; THM_DHARMA only in the last three notes of S31-06; it stops dead with the bangles (S31-09) | 0:40 |
| MUS_P2C06_V | The raid at sunrise; the bow-vīṇā (S32) | FLOW | THM_DURYODHANA very low in mist, axles as its rhythm; it gives way to one plucked vīṇā string that is being tuned up, and up (S32-08) | 0:45 |
| MUS_P2C06_W | The little elephant (S34) | FLOW | a vīṇā and two small bells; a big slow step and three quick ones | 0:20 |
| MUS_P2C06_X | The run; a hundred paces (S37 to S38) | FLOW | dry frame-drum, running, half comic; under it, from S37-06 on, two notes of THM_ARJUNA that nobody has heard for a year; stops dead on the hand (S38-01); one low note at the end, towards the tree | 0:50 |
| MUS_P2C06_Y | The ash sky (S39) | FLOW | no tune: one low bowed note that is slightly out of tune with itself, and a dry shaker like sand; stops with the wind on S39-08 | 0:50 |
| MUS_P2C06_Z | Planets rising; whose? (S40-08 to S41-07) | FLOW | five notes, one for each bow, going up: the five string-notes of `MUS_P2C05_H` in reverse order, on glass and one deep string; the lowest, Gāṇḍīva's, stays and hums under S41-04 | 1:10 |
| MUS_P2C06_AA | The golden banner (S46-01, 02) | FLOW | wheels as rhythm, one horn far off, then a wordless choir that opens like fire on the banner; cut off in full flight by the conch | 0:09 |
| MUS_P2C06_AB | The dot in the dust (S47 to S51) | FLOW | one low heartbeat on a skin drum, nothing else; a hair faster in each scene; it stops dead on the shot from above (S49-05) and goes on; in S51 only every second beat | 3:00 |
| MUS_P2C06_AC | "I will stay behind the whole army" (S52-06) | FLOW | THM_BHISHMA on low strings, one phrase, while the army opens; over it the first two notes of THM_ARJUNA from far away | 0:14 |
| MUS_P2C06_AD | The pupil's greeting (S53, S54) | FLOW | the heartbeat of _AB becomes hooves; on the two arrows it stops; one soft plucked note, then a second, like a bow of the head; the hooves come back with S54-04 | 1:20 |
| MUS_P2C06_AE | The herd goes home (S55-06, 07) | FLOW | only here, for ten seconds: THM_MAIN on high strings over thousands of bells, wide and happy | 0:12 |
| MUS_P2C06_AF | The first fight (S56-01 to 05, 08 to 10) | FLOW | THM_WAR without brass, dry drums; cut to nothing on the young men (S56-06, 07); after it only the drums, and at the end four broken notes of THM_KARNA | 0:40 |
| MUS_P2C06_AG | Six banners (S57) | FLOW | six bars, one colour for each banner: an old low string, a temple-like bell-metal bowl, a tight high string, a slow nagara, a bansuri, and for the sixth nothing but a held breath and one cello note of THM_BHISHMA | 1:10 |
| MUS_P2C06_AH | Sudarśana (S58) | FLOW | wordless choir very high and far, like light; no drums; it closes like a door when the wheels begin | 0:22 |
| MUS_P2C06_AI | The old master (S59) | FLOW | a dry, quick duet of two damaru-like drums, an old one and a young one; everything stops on S59-04, one breath of a bansuri; then thirteen counted strokes on S59-09 and -10 | 1:00 |
| MUS_P2C06_AJ | You first (S60, S62) | FLOW | THM_ARJUNA very soft on one bansuri over a held low string; no drums; a single plucked note on "you first"; its last eight bars come back in S62 when he opens the way | 1:10 |
| MUS_P2C06_AK | The string (S63) | FLOW | two frame-drum patterns that chase each other; cut dead on S63-04; six seconds of nothing; after the laugh THM_WAR comes back in a major colour | 0:46 |
| MUS_P2C06_AL | Its hour is here (S64) | FLOW | one sarangi, far down, and a heartbeat; four notes of the dice-hall music from P1C07 without its drums; it stops before "your younger brother"; at the end one note of THM_KARNA | 1:05 |
| MUS_P2C06_AM | Right, or left? (S66, S67) | FLOW | one plucked phrase that is played by the right hand, then the same phrase by the left, until nobody can say which is which; for the four brothers only its drums stay; they stop for one breath on S67-03 | 1:15 |
| MUS_P2C06_AN | Ten years and three (S68) | FLOW | the dancing-hall rhythm of Bṛhannaḍā, first hardly heard, then as the beat of the whole field; under S68-05 it burns down to one low tone; over the river only wind and the deepest string | 0:46 |
| MUS_P2C06_AO | Two fingers (S69) | FLOW | seven lines of strings that close in, one semitone at a time, until they are one; black silence for the laugh; then one glassy note that opens into THM_ARJUNA in full light | 0:32 |
| MUS_P2C06_AP | Each one the greater (S70) | FLOW | THM_BHISHMA and THM_ARJUNA as question and answer, playful, never at the same time; in S70-11 for the first time both in one phrase; in the vimāna a vīṇā that laughs | 1:28 |
| MUS_P2C06_AQ | The pole of the chariot (S71) | FLOW | nothing at all until S71-07; then one cello note of THM_BHISHMA over the white umbrella; it does not resolve, the roar cuts it off | 0:06 |
| MUS_P2C06_AR | A garland of golden flowers (S72) | FLOW | one gong stroke that does not stop; over it a very slow golden phrase, like petals; from S72-04 the drums come in under it, and break off in the middle of a bar | 0:32 |
| MUS_P2C06_AS | The goad (S74) | FLOW | one drum, then four, then the whole army's drums that lock into one rhythm round it | 0:20 |
| MUS_P2C06_AT | The farewell (S78) | FLOW | THM_ARJUNA warm and light, no drums; a rest of one beat for the crown; at the end only a tiny bell | 0:26 |
| MUS_P2C06_AU | The road home (S79) | FLOW | a herdsman's flute, two notes, over cattle bells; when the bangle goes on, for one second the ankle-bells of the dance hall | 0:30 |
| MUS_P2C06_AV | The flags (S81) | FLOW | street feast: drums, conches, a bell on an elephant, too many tunes at once; it is still heard, small, through the walls in S82 and S83 | 0:26 |
| MUS_P2C06_AW | Some son of a god (S85) | FLOW | THM_ARJUNA on one plucked string, playful, hiding: it stops each time the king turns round | 0:26 |
| MUS_P2C06_AX | For the dolls (S86) | FLOW | the doll's bell from MUS_P2C06_J and five plucked notes, one for each cloth; under the last shot one low drum: tomorrow | 0:12 |
| MUS_P2C06_AY | Like a child in the womb (S90 to S92) | FLOW | one warm string line, a new small phrase for each name; for Draupadī the sarangi of the kitchen, for the first time in major; two notes of THM_ARJUNA on "I am Arjuna"; opens wide when the old king embraces them; holds its breath at the end | 1:16 |
| MUS_P2C06_AZ | One look (S93) | FLOW | silence, one plucked string, the doll's bell from MUS_P2C06_AX | 0:14 |
| MUS_P2C06_BA | As a father (S94) | FLOW | almost nothing: a tanpura and one low string; on "a dancer" one ankle-bell; warm strings come in on "daughter-in-law"; on the boy's name four notes of THM_ABHIMANYU on a flute | 1:22 |
| MUS_P2C06_BB | Ten thousand elephants (S95, S96) | FLOW | dawn: one drum at a walk; with every banner one more voice; it stops for a mother and five sons; four bars of THM_KRISHNA; under the shadows the soft bells of MUS_P2C06_K; when they turn round, THM_MAIN, full orchestra and choir | 1:10 |
| MUS_P2C06_BC | The wedding (S97, S98) | FLOW | joyous wedding song, wordless women's chorus, wooden reed pipes, big drums; one bar of THM_DRAUPADI in major; for the two children everything goes far away, as if under water, and one low string remains | 1:02 |
| MUS_P2C06_BD | End of Film 1B (S99) | FLOW | the song seen from above, smaller and smaller; it stops for one face; then a single horn begins THM_ABHIMANYU, softly, and breaks off on its last note; silence; one far conch | 0:26 |
| MUS_P2C07_A | An empty earth | FLOW | wind over an empty plain, one child's wordless hum far away, one low open string; no melody; later the last bar of the wedding song (MUS_P2C06_BC) from very far away | 1:00 |
| MUS_P2C07_A2 | The first council | FLOW | one low drone, room for speech; a small hand drum enters with Sātyaki (5.3) and stops with Drupada | 3:00 |
| MUS_P2C07_B | Kṛṣṇa's choice | FLOW | THM_KRISHNA on one bamboo flute, a small smile in music | 1:30 |
| MUS_P2C07_C | Śalya's feast | FLOW | feast music, a shade too sweet; one wrong note under the promise | 1:00 |
| MUS_P2C07_C2 | Eleven and seven | FLOW | one more drum for every army that comes in, each of another country; it stops at eleven, and the seventh is only a flute | 1:20 |
| MUS_P2C07_D | Five villages; the peace that never was | FLOW | THM_DHARMA, small and plain under 5.31.19; once, whole and warm, under 5.124.12–17, cut in the middle of a note | 1:30 |
| MUS_P2C07_E | A sleepless king | FLOW | one low string, a lamp's length of sound, long rests | 1:30 |
| MUS_P2C07_F | The sacrifice of battle | FLOW | ritual drum and a dry male hum, no words, under 5.57.12–17 | 0:50 |
| MUS_P2C07_F2 | A flute that should not be there | FLOW | one warm low flute under a sworn threat; it knows something the hall does not | 0:50 |
| MUS_P2C07_G | Draupadī's hair | FLOW | THM_DRAUPADI as one held note, then silence | 1:20 |
| MUS_P2C07_H | The road and the city | FLOW | travelling rhythm of small bells and hand drum; festive city cue, cut off at a closed door | 1:30 |
| MUS_P2C07_I | The embassy | FLOW | a single drone, minimal, until everybody sits; one string for Kuntī's room | 2:00 |
| MUS_P2C07_J | The plot and the form | FLOW | low strings; from the laugh (5.129.4) drums that come out of the sky, not out of the orchestra, THM_KALA, wordless men's voices | 2:30 |
| MUS_P2C07_K | "The time has come" | FLOW | THM_KUNTI on solo flute over a low THM_KARNA pulse; ends unresolved | 1:00 |
| MUS_P2C08_A | The two marches | FLOW | begins on the two conches of 5.149.64 and does not stop: marching drums of two armies in two metres, slowly falling into one; wide, like a sea at moonrise | 1:10 |
| MUS_P2C08_B | The oath of the old man | FLOW | a single low drum under Bhīṣma's terms; breaks off at the first red drop; dry variants: a slow Vṛṣṇi drum for Balarāma, a brass call one note too long for Rukmin | 1:00 |
| MUS_P2C08_C | "First, Bhīṣma" | FLOW | war drums that begin on Arjuna's vow (5.160.8), grow under the conches (6.23.12–19) and break in the middle of a bar when the wheels stop; later the same broken bar, slower (6.41; day ten) | 2:30 |
| MUS_P2C08_D | The eldest | FLOW | one plucked string: the figure heard under Ambā in P1C02; warmer for Śikhaṇḍinī; stops at the river | 2:30 |
| MUS_P2C08_E | The feast before | FLOW | real joy, drums and conches, major and wide, no warning in it; cut in the middle of a beat | 1:10 |
| MUS_P2C08_F | Before the friend (the form of Time) | FLOW | thirty voices without a word, no language, no melody, a slowly widening chord; from 6.33.12 to 6.33.31, then cut dead: "मैं काल हूँ" is spoken in silence | 1:00 |
| MUS_P2C08_Z | End credits — Part II | FLOW | THM_KARNA and THM_DRAUPADI suite | 3:00 |
| MUS_P3C02_A | Painted on a cloth | FLOW | one long held chord on strings, for four sounds of the field that are no sound any more; Bhīma's roar breaks it | 0:30 |
| MUS_P3C02_B | Eight strokes | FLOW | a hand drum and a spoken count, light as a game; stops on each empty seat; the second time slower and without the voice | 2:00 |
| MUS_P3C02_C | Ten steps | FLOW | low strings and one great drum climbing one step for each step of his feet; it stops the moment he lets go the reins; on day nine only the drum comes back | 2:00 |
| MUS_P3C02_D | One lamp | FLOW | one low string for the tent, the same note on four nights; on the ninth night a second string beside it | 4:00 |
| MUS_P3C02_E | Joy to our father | FLOW | ten small bells, one for each son of Sātyaki; they stop one after the other | 0:50 |
| MUS_P3C02_F | Not one word of the war | FLOW | a small tune begun by one flute in the western camp and answered from the eastern one, played and hummed by those who are there; no orchestra | 1:20 |
| MUS_P3C02_G | I am your son | FLOW | four clear notes and an answer; the second time no answer; the third time they break off in the middle | 1:30 |
| MUS_P3C02_H | The golden lamps | FLOW | slow drums, conches far away, a humming crowd: the most beautiful cue of the film and the falsest; cut off at the flap of the tent | 1:10 |
| MUS_P3C02_I | Dust | FLOW | five notes that a child could play, on one string; heard only in the memory | 0:40 |
| MUS_P3C03_A | The tenth day | FLOW | one held low note on bowed gut under everything, that no scene resolves; it stops for the two men who talk between the cars (C44.4) and comes back; gives way to THM_GANGA, very far, when the Vasus stand in the sky (C45.4); ends with the empty car | 6:00 |
| MUS_P3C03_B | Three arrows | FLOW | three low notes on one string, one for each arrow of the pillow; the shortest cue of the film; silence before and after | 0:12 |
| MUS_P3C03_C | As before, by age | FLOW | one plucked string, a far echo of MUS_P1C03_D (Droṇa's school); stops when he asks for water | 0:50 |
| MUS_P3C03_D | The road between two camps | FLOW | comes in with the turning wheel: four notes, unfinished; they are the first four notes of Film 2B | 0:20 |
| MUS_P3C04_A | Four notes | FLOW | four unfinished notes, once, over the title in the strip of air under the silent wheel; one note of them hummed under Arjuna's question (E57.2); at the end of the film three of the four are played | 0:40 |
| MUS_P3C04_B | Karṇa's laces | FLOW | one low string while his mail is laced; from 7.2.29 only drums | 1:20 |
| MUS_P3C04_C | A command | FLOW | the only glad music Droṇa has: his consecration; it is cut in the middle of a bar | 1:00 |
| MUS_P3C04_D | The boy | FLOW | THM_ABHIMANYU made small: quick, light, three beats; at his first duel it is cut by a sword; it comes back on the thirteenth morning, and once more, on one old low string, the next day in Yudhiṣṭhira's mind (E36.4) | 2:30 |
| MUS_P3C04_E | The oath | FLOW | the hum of thousands of men round their fires, no words; thinner each time fewer of them hum it; a woman hums its rhythm in the camp the next night | 1:40 |
| MUS_P3C04_F | The elephant | FLOW | no tune: weight in the ground, a skin drum so large that one feels it before one hears it | 2:00 |
| MUS_P3C04_G | The garland | FLOW | one wordless voice that holds one note while a weapon becomes a wreath of flowers on Kṛṣṇa's breast | 0:30 |
| MUS_P3C04_H | The red wheel | FLOW | one low drum at the pace of a turning axle; it stops before the wheel does | 1:00 |
| MUS_P3C04_I | The one glad battle | FLOW | hand-drums and a young wordless voice; from E15.4 one low instrument is out of step; every ten seconds a little softer, until only the low one is left; at the boy's fall there is nothing | 8:00 |
| MUS_P3C04_J | The word of the sky | FLOW | one low string after the voice from heaven (7.48.21–22); it goes over into the evening wind | 1:10 |
| MUS_P3C04_K | Two conchs | FLOW | Pāñcajanya and Devadatta after the vow: the first music since the word of the sky; cut to the interval | 0:30 |
| MUS_P3C05_A | The palm | FLOW | one low string from the moment Arjuna's finger draws the sun in his palm | 1:30 |
| MUS_P3C05_B | A woman hums | FLOW | one woman's voice, humming, no words, in the rhythm of the oath of the sworn men | 0:40 |
| MUS_P3C05_C | The flight | FLOW | one long line that never comes back to its first note; high voices without words; it stops at last night's flowers | 2:40 |
| MUS_P3C05_D | A court at dawn | FLOW | a full court with drums, cymbals and singers, for the last time in this film (7.58.2–5); softer from room to room; cut off by the first empty room | 3:00 |
| MUS_P3C05_E | The ṛṣabha | FLOW | one note, the ṛṣabha (7.56.36; 7.122.42), as Kṛṣṇa promised it to Dāruka: at midnight almost not heard; the next evening aloud on the conch; two days later hummed, very low | 0:40 |
| MUS_P3C05_F | The drum that counts | FLOW | one drum: one at the gate, two after Droṇa, three at the horses, four at the arrow | 0:40 |
| MUS_P3C05_G | The lesson field | FLOW | the melody of the arrow lessons of film 1A, on low strings; one step faster for the second pupil at the same gate; on the last morning four notes on one string, then on two that answer each other; in the afternoon three notes, and the fourth does not come | 4:00 |
| MUS_P3C05_H | The knot | FLOW | one low voice, the breath of morning prayers, no words; once more when the arrows slide down from that mail | 1:20 |
| MUS_P3C05_I | The gate drums | FLOW | drums without a tune; they stop at the yoke, both times | 2:30 |
| MUS_P3C05_J | Water | FLOW | the first instrument after five minutes without: it comes in with the first white hoof that touches water | 0:50 |
| MUS_P3C05_K | Two dice | FLOW | two bone dice on a wooden board, once | 0:05 |
| MUS_P3C05_L | One breath | FLOW | Pāñcajanya alone: one breath, one note; later the same recording, far away and thin, with wind in it | 0:40 |
| MUS_P3C05_M | The hand-drum | FLOW | one flat hand-drum, light, three beats, and a girl's laugh, once: Sātyaki | 2:30 |
| MUS_P3C05_N | A late note | FLOW | one low note from the first morning's song, a second after the word *nimitta* | 0:10 |
| MUS_P3C05_O | Hooves | FLOW | low drums, cut four times by the hooves of a man who runs away; at the end one second without any sound | 2:20 |
| MUS_P3C05_P | A held note | FLOW | one held note for a man who sits down on arrows; it stops when the sword goes up | 1:00 |
| MUS_P3C05_Q | The sinking sun | FLOW | one drum, faster each time the sun is shown; at the arrow it stops: that is the fourth beat | 4:00 |
| MUS_P3C05_R | Down the field | FLOW | low strings at walking pace: a ride home through the day's dead | 1:20 |
| MUS_P3C05_S | Put away | FLOW | one low string, like an instrument that is laid into its box | 0:30 |
| MUS_P3C05_T | Tomorrow | FLOW | one beat of a big drum, far off, late, after the word *kal* | 0:05 |
| MUS_P3C05_U | As wide as the plain | FLOW | one held chord of men's voices when the last lamp is lit; it stops when the first man falls | 0:40 |
| MUS_P3C05_V | His own tune | FLOW | Ghaṭotkaca's small wooden tune from the mountain of film 1B, never grand; one phrase while a father ties a strap; three notes of it in Yudhiṣṭhira's memory, and never again | 1:30 |
| MUS_P3C05_W | Almost merry | FLOW | quick drums, almost a dance: a giant plays | 1:20 |
| MUS_P3C05_X | A thousand drums | FLOW | drums without a tune, a thousand; when the spear leaves the hand, nothing; then, far off, only the Kurus' drums | 1:20 |
| MUS_P3C05_Y | No sleep, no joy | FLOW | one low held string under Kṛṣṇa's words to Sātyaki | 0:30 |
| MUS_P3C05_Z | The golden moon | FLOW | one note, a night-bird or a string: nobody will be sure which | 0:15 |
| MUS_P3C05_AA | Copper | FLOW | a single conch at dawn that does not call to war; its last breath under the prayer to the sun | 0:40 |
| MUS_P3C05_AB | The wrong drum | FLOW | the wedding drum of the end of film 1B, far off, and out of tune with the picture; it stops when the son drives in | 0:15 |
| MUS_P3C05_AC | Until he touches water | FLOW | one low note that grows while an uncle speaks; it stops at the water | 1:20 |
| MUS_P3C05_AD | A light, a voice | FLOW | a hum that takes on one more voice with every light in the sky; held, far away; it stops when the first sword touches the ground | 2:30 |
| MUS_P3C05_AE | The air itself | FLOW | a low roar without a tune, as if the air were a drum; then, cut, nothing | 0:20 |
| MUS_P3C05_AF | A step | FLOW | one deep drum, slow, like a step, under three old shots | 0:40 |
| MUS_P3C06_A | The strip | FLOW | one low string under the title that does not resolve; it is heard again only in the last black of the film | 0:20 |
| MUS_P3C06_B | Three notes | FLOW | three low notes, one for each guess of a blind king: a bow, a wheel, a weapon; they come true the next day, and then there is no music | 0:20 |
| MUS_P3C06_C | The praisers | FLOW | two notes and the voices of praisers at a consecration at night; no music before the water | 0:30 |
| MUS_P3C06_D | A rough conch | FLOW | Karṇa's conch in its net of gold, one rough note; the next night only breathed into, not blown | 0:20 |
| MUS_P3C06_E | Men of the south | FLOW | a southern drum and men who laugh as they go into battle | 0:40 |
| MUS_P3C06_F | Four notes | FLOW | the four notes of the arena of film 1A: two boys, one crown; nobody but they two hears them | 0:20 |
| MUS_P3C06_G | I am afraid too | FLOW | one held string, very low; nothing that asks for pity | 1:00 |
| MUS_P3C06_H | Who shows me Arjuna? | FLOW | a marching song on three notes, one more drum with every gift he promises; it stops where nobody answers | 1:20 |
| MUS_P3C06_I | A hundred ways to fly | FLOW | one small comic drum, faster and faster; over the sea it is gone | 0:40 |
| MUS_P3C06_J | The array | FLOW | drums of an army drawn up; at each name one beat | 1:30 |
| MUS_P3C06_K | The unseen cars | FLOW | bells of cars and high voices without words, thin, beautiful, terrible: they come for the dead, and those below run faster | 0:40 |
| MUS_P3C06_L | He is too calm | FLOW | Bhīma's low drum; it does not stop until the arrow leaves the string | 1:30 |
| MUS_P3C06_M | Wheels | FLOW | no instrument: the turning of a wheel is the rhythm | 1:20 |
| MUS_P3C06_N | Four to the bar | FLOW | low skins, four to the bar; they stop when he sees that his own hand is wet, and come back with the string | 2:00 |
| MUS_P3C06_O | Two sticks | FLOW | two sticks on the rail of a car, between a man and his driver; when white horses are seen the whole brass | 2:10 |
| MUS_P3C06_P | Praise | FLOW | one low string under a praise of an enemy; it stops at the last word | 0:45 |
| MUS_P3C06_Q | The sea of Karṇa | FLOW | drums like surf; five small cars in the waves; it stops when a mace flies | 1:30 |
| MUS_P3C06_R | Mānuṣya | FLOW | a single low voice without words, from the word "मनुष्य का भाव" on; it breaks off when a young tree falls | 1:20 |
| MUS_P3C06_S | A draw | FLOW | one very high held note under two voices in a cloud | 0:40 |
| MUS_P3C06_T | Two mountains | FLOW | drums of both sides; they stop when a bowstring breaks, and until the light leaves him there is no music any more | 1:00 |
| MUS_P3C06_U | Whose name? | FLOW | one long note that belongs to nobody, while a king looks at two feet | 0:30 |
| MUS_P3C07_A | Gently | FLOW | one low string after the third arrow: he has been spared | 0:20 |
| MUS_P3C07_B | Two stones | FLOW | a pebble falls on a stone: the two notes of the throw of film 1A; no instrument | 0:05 |
| MUS_P3C07_C | The glass breaks | FLOW | one note of the lowest drum, the only one between the red river and the ring | 0:08 |
| MUS_P3C07_D | A river song | FLOW | one string of a vīṇā and a man who sings two lines to a river, not for anybody | 0:50 |
| MUS_P3C07_E | Six men walk | FLOW | conchs and drums far behind; in front only feet in grass | 0:30 |
| MUS_P3C07_F | The sky says yes | FLOW | a far chord of voices without words and one vīṇā, after "whose end is better than mine?" | 0:30 |
| MUS_P3C07_G | Too loud | FLOW | hundreds of conchs, hard and near, over a man who still lives; cut off by black | 0:12 |
| MUS_P3C08_A | Again the first note | FLOW | the long low note of the first scene of the film, once, after a breath has stopped | 0:15 |
| MUS_P3C08_B | The wheels go | FLOW | the lowest drum, once, and wheels on ash | 0:10 |
| MUS_P3C08_C | By the sea | FLOW | one high voice of a child, far, without words, over wet sand; it stops when a hand closes on a discus | 1:10 |
| MUS_P3C08_D | His own car | FLOW | the theme of the Yādavas, full, for the first and only time in this film; cut | 0:20 |
| MUS_P3C08_E | The seers | FLOW | a recitation as a wordless hum; it breaks off in the middle of a bar | 0:20 |
| MUS_P3C08_F | Two suns | FLOW | one single high tone from two sides, not quite in tune with itself; when one light goes it is one voice; it ends when a reed falls | 3:20 |
| MUS_P3C08_G | A name | FLOW | three notes of the birth theme of film 1A, at the name of an unborn child | 0:08 |
| MUS_P3C08_H | From the ash | FLOW | the theme of the birth from the altar (film 1A), one voice, without words, eight bars: she gets up alone | 0:20 |
| MUS_P3C08_I | The first note of the last film | FLOW | in black: one breath, and a woman's voice, very far; film 3B begins with it | 0:07 |
| MUS_P3C09_A | The iron Bhīma | FLOW | short dread cue | 0:40 |
| MUS_P3C09_B | Field of women | FLOW | wordless female choir lament | 3:00 |
| MUS_P3C09_C | "Karṇa ko bhī jal do" | FLOW | THM_KUNTI into THM_KARNA | 1:30 |
| MUS_P3C09_D | Coronation, Cārvāka | FLOW | hollow regal cue | 1:00 |
| MUS_P3C09_E | Teachings on the arrow-bed | FLOW | THM_DHARMA through seasons | 2:30 |
| MUS_P3C09_F | The 58th night | FLOW | THM_BHISHMA final statement into THM_GANGA | 2:30 |
| MUS_P3C09_G | The mongoose | FLOW | parable cue | 1:30 |
| MUS_P3C09_H | Gāndhārī's curse | FLOW | THM_KALA very low under a single female voice; Kṛṣṇa's faint smile answered by one THM_KRISHNA pluck | 0:50 |
| MUS_P3C09_I | Parikṣit breathes | FLOW | THM_KRISHNA warm and slow, a newborn hush, one rising phrase as the child stirs | 1:00 |
| MUS_P3C09_J | A son's arrow; Ulūpī's jewel | FLOW | THM_ARJUNA broken off mid-phrase, silence, then a shimmering low nāga drone resolving upward | 1:00 |
| MUS_P3C10_A | Elders to the forest, Vidura | FLOW | THM_VAN | 1:30 |
| MUS_P3C10_B | Night of the dead | FLOW | THM_MAIN on a single soft bansuri | 3:00 |
| MUS_P3C10_C | Forest fire | FLOW | calm acceptance cue | 0:40 |
| MUS_P3C10_D | Mausala | FLOW | drunken revelry into chaos | 2:00 |
| MUS_P3C10_E | Kṛṣṇa's foot | FLOW | THM_KRISHNA final, almost silent | 2:00 |
| MUS_P3C10_F | Dvārakā sinks, the robbers | FLOW | loss cue | 1:30 |
| MUS_P3C10_G | Mahāprasthāna | FLOW | THM_VAN with THM_DHARMA, wind | 2:30 |
| MUS_P3C10_H | Heaven and hell | FLOW | THM_KALA | 2:00 |
| MUS_P3C10_I | "Ūrdhvabāhur virauṁy eṣa" | ELM | ancient solo male chant of the Sanskrit verse over a low drone, then a vast choir echo | 1:00 |
| MUS_P3C10_Z | End credits — the trilogy | FLOW | THM_MAIN grand suite with every leitmotif, ending on the soft chorus syllables | 4:00 |

### 2b. TRAILER CUES — `Trailer/TRL01_Trailer.md` (2:54). Sab FLOW; har cue apne theme master ko upload → remix/extend karke (film jaisi hi dhun). Title par film ka apna chant `MUS_P1C01_D` (koi nayi ELM generation nahi).
| CUE | Moment | TOOL | PROMPT (base theme + trailer shape) | DUR |
|---|---|---|---|---|
| MUS_TRL_S1 | 0:00–0:06.5 — black, only a die rolling | SIL | NO MUSIC — dice and room tone only | 0:00 |
| MUS_TRL_A | 0:06.5–0:24 — "प्रश्न": the blind king's question | FLOW | THM_KALA and THM_FRAME masters reduced to almost nothing: a sub-bass pulse every four seconds, a low tanpura drone, dry wooden clicks as sparse percussion, a distant male choir breathing without words; no melody; at the end one long conch-like low-brass swell that cuts dead | 0:20 |
| MUS_TRL_B | 0:24–0:59 — "प्रतिज्ञा": vows and faces | FLOW | THM_MAIN as a trailer build in three steps: pakhawaj heartbeat at 72 BPM with one deep hit (earth drum and a short choir stab) on every new face; at 0:12 a string ostinato; at 0:22 chenda rolls and low brass; sixty-voice male chorus on open vowels at the peak; stops dead on one dry hit at 0:31 | 0:40 |
| MUS_TRL_C | 0:59–1:18 — "सभा": the dice engine | FLOW | THM_SHAKUNI turned into a trailer engine: rattling dice-like wooden percussion is the groove, 84 BPM accelerating to 132 BPM across the cue, dry pizzicato strings, the creeping santoor chromatic motif, a sub-hit on every accent; ends on a hard stop with no tail | 0:25 |
| MUS_TRL_S2 | 1:18–1:25.5 — Draupadī's question | SIL | MUSIC TO ZERO — only her voice and the hall's room tone | 0:00 |
| MUS_TRL_D | 1:25.5–1:34 — the cloth, Bhīma's vow | FLOW | THM_DRAUPADI: a raw sarangi cry over a full orchestral swell with frame drums, building for eight seconds and ending on one gigantic drum hit | 0:15 |
| MUS_TRL_E | 1:34–1:56 — forest, the needle, Karṇa | FLOW | THM_VAN strings with mountain wind into THM_KARNA: the solo bansuri in Marwa-like phrases over a slow low pulse, rising into a held radiant brass chord, noon heat | 0:25 |
| MUS_TRL_F | 1:56–2:19 — "शंख": the war | FLOW | THM_WAR at 138 BPM as the trailer climax: massed dhol, nagara, chenda and pakhawaj rolls, low brass stabs, horn calls, a dissonant male choir, a hit on every bar; dips to a low pulse for four seconds in the middle, then slams back; ends on a rising riser and a hard cut | 0:25 |
| MUS_TRL_S3 | 2:19–2:27 — Gāṇḍīva slips, Arjuna's question | SIL | MUSIC TO ZERO — only the thud, a heartbeat, his voice | 0:00 |
| MUS_TRL_G | 2:27–2:36 — "काल": the form of Time | FLOW | THM_KALA at its largest: overtone throat-singing drone, a vast wordless choir and a sub-bass bloom, slow cymbal swells, the biggest sound of the trailer; ends abruptly where a bowstring twang takes over | 0:15 |
| MUS_TRL_S4 | 2:48–2:54 — stinger | SIL | NO MUSIC — room tone, one die, one whisper | 0:00 |

---
## 3. SOUND EFFECTS LIBRARY (ElevenLabs SFX v2 — max 30 s; LOOP = seamless-loop option)
| SFX | Sound | TOOL | PROMPT (ElevenLabs SFX v2) | LEN |
|---|---|---|---|---|
| SFX_BREATH_GIANT | Enormous slow inhale (cold open) | EL | one enormous slow human inhale, extremely close, as if inside the listener's skull, dry room | 4s |
| SFX_CONCH_BHISHMA | Bhīṣma's conch | EL | a lion-like human roar followed by one huge seashell conch blast, long sustain, four-second valley echo across a plain | 9s |
| SFX_CONCH_PANCAJANYA | Pāñcajanya (Kṛṣṇa) | EL | deep round unhurried seashell conch blast with a warm low fundamental, outdoor plain | 6s |
| SFX_CONCH_DEVADATTA | Devadatta (Arjuna) | EL | bright piercing seashell conch blast like a falcon's cry, outdoor | 6s |
| SFX_CONCH_PAUNDRA | Pauṇḍra (Bhīma) | EL | gigantic booming seashell conch with chest-shaking low end | 7s |
| SFX_CONCH_ANANTAVIJAYA | Anantavijaya (Yudhiṣṭhira) | EL | a steady sorrowful seashell conch note | 6s |
| SFX_CONCH_TWINS | Sughoṣa + Maṇipuṣpaka | EL | two seashell conches sounding together in harmony, sweet and bright | 6s |
| SFX_CONCH_TUMULT_KURU | Kaurava tumult | EL | thousands of conches, kettledrums, cymbals and cow-horns erupting at once across a vast plain | 12s |
| SFX_CONCH_TUMULT_PANDAVA | Pāṇḍava answer | EL | massed conches answering in a rolling wave across a plain, ground rumble | 12s |
| SFX_CONCH_FAR | One far conch | EL | a single seashell conch heard very far away across a valley, faint | 6s |
| SFX_GANDIVA_TWANG | Gāṇḍīva twang (signature) | EL | deep metallic bell-like twang of a giant bowstring being strung, rolling echo, heart-lurching | 4s |
| SFX_BOW_DRAW | Bow draw creak | EL | heavy composite bow drawn to full, wood and horn creaking, leather grip | 3s |
| SFX_BOW_RELEASE | Bowstring release | EL | bowstring released with a sharp thrum | 1s |
| SFX_ARROW_WHISTLE | Arrow flyby | EL | single arrow whistling past close, left to right | 2s |
| SFX_ARROW_VOLLEY | Thousand arrows | EL | thousands of arrows released at once, a rushing hiss overhead | 6s |
| SFX_ARROW_RAZOR | Razor-head arrow | EL | a heavy razor-headed arrow, deep whoosh and a chop into wood | 2s |
| SFX_ARROW_FIRE | Flaming arrow | EL | a flaming arrow in slow motion, fire flutter and whoosh | 3s |
| SFX_ARROW_SERPENT | Serpent arrow | EL | an arrow flying with a living hiss inside it, rising scream | 3s |
| SFX_ARROW_ANJALIKA | Añjalika — the last arrow | EL | a single great arrow released with a deep low tone that rises to a blade-like ring | 3s |
| SFX_ARROW_HIT_FLESH | Arrow into body | EL | arrow striking flesh and armour padding, dull thud | 1s |
| SFX_ARROW_HIT_BRONZE | Arrow on bronze | EL | iron arrowhead sparking off a hammered bronze shield | 1s |
| SFX_ARROW_DAM | Arrows into riverbed | EL | rhythmic thock thock thock of arrows driving into wet riverbed and wood | 8s LOOP |
| SFX_ARROW_ROOF_RAIN | Rain on the arrow-roof | EL | torrential rain hitting a canopy of thousands of arrows over a fire, hissing into steam | 10s LOOP |
| SFX_QUIVER_EMPTY | Empty quiver | EL | a hand reaching into an empty leather quiver, hollow scrape | 2s |
| SFX_DISCUS_ZING | Discus | EL | a spinning razor-edged iron discus whirring past then a metallic zing and a cut | 3s |
| SFX_MACE_SWING | Mace swing | EL | heavy iron mace swung, deep whoosh | 1s |
| SFX_MACE_CLASH | Mace on mace | EL | two iron maces colliding with a heavy ringing clang and sparks | 2s |
| SFX_MACE_BONE | Mace on bone | EL | an iron mace smashing into a thigh, heavy wet crack | 2s |
| SFX_SWORD_DRAW | Sword draw | EL | iron sword drawn from a leather scabbard | 1s |
| SFX_SWORD_CLASH | Sword clash | EL | iron swords clashing twice | 2s |
| SFX_SWORD_SHATTER | Sword shatters on a skull | EL | an iron sword shattering against something harder than stone, ringing fragments | 2s |
| SFX_FIST_THUNDER | Fists like thunderbolts (3.40.43–45) | EL | two giants trading bare-fist blows, each landing like a thunderclap, with a sharp crackling "chat-chat" | 4s |
| SFX_LIMB_FIRE | Fire from straining limbs (3.40.48) | EL | two bodies grinding chest to chest, a sudden hiss and crackle of embers and smoke | 3s |
| SFX_SPEAR_THROW | Spear | EL | a heavy spear thrown, whoosh and impact into armour | 2s |
| SFX_SHIELD_BLOCK | Shield | EL | hide-and-bronze shield blocking a blow | 1s |
| SFX_CHARIOT_ROLL | Chariot rolling | EL | a wooden spoked-wheel war chariot rolling fast over packed earth, axle creak, hoof beats | 15s LOOP |
| SFX_CHARIOT_CRASH | Head-on chariots | EL | two wooden war chariots colliding head-on, timber exploding into splinters, horses screaming | 4s |
| SFX_WHEEL_ROLL_AWAY | Loose wheel | EL | a broken spoked wheel rolling away across mud and falling | 3s |
| SFX_WHEEL_SINK | Wheel swallowed by earth | EL | a chariot wheel grinding and sinking into soft earth, sucking mud | 4s |
| SFX_CHARIOT_BURN | Chariot bursts into flame | EL | a wooden chariot suddenly igniting with a roar and collapsing into ash | 6s |
| SFX_WHIP_CRACK | Whip | EL | leather chariot whip cracking | 1s |
| SFX_HORSE_NEIGH | Horse neigh | EL | war horse neighing, snorting | 2s |
| SFX_HORSE_SCREAM | Horse scream | EL | horse screaming in panic | 2s |
| SFX_HORSES_BLOW | Horses breathing | EL | several horses blowing through their nostrils in cold morning air | 8s LOOP |
| SFX_ELEPHANT_TRUMPET | Elephant trumpet | EL | war elephant trumpeting close, the ground shaking | 3s |
| SFX_ELEPHANT_FALL | Colossal elephant falls | EL | a colossal elephant collapsing, earth-shaking thud, armour clatter | 4s |
| SFX_LEATHER_ARMY | A million straps | EL | the creak of countless leather straps and armour plates of a waiting army, wind | 20s LOOP |
| SFX_ARMOUR_FOLEY | Armour movement | EL | bronze-scale armour and leather moving with a walking warrior | 6s LOOP |
| SFX_DICE_CLACK | The dice (signature) | EL | dice thrown onto a wooden board, a single sharp clack like a gunshot in a silent hall, short reverb | 2s |
| SFX_DICE_RATTLE | Dice in a palm | EL | dice rattled softly in a cupped hand | 2s |
| SFX_DICE_BIRDS | The dice as golden birds (3.58.11–15) | EL | a small flock of birds bursting up out of dry grass, their wingbeats clicking like wooden dice in a hand, a cloth snapping in the wind | 4s |
| SFX_CLOTH_DRAG | Endless cloth | EL | coarse hand-loomed cotton being pulled continuously off a body, long dragging rasp, a man's breathing | 20s LOOP |
| SFX_CLOTH_PILE | Mountain of cloth | EL | heavy cloth falling and piling softly on a wooden floor | 4s |
| SFX_BHERI | Funeral bheri | EL | one deep bheri drum hit, dry, long decay | 3s |
| SFX_KNOT_TIGHTEN | The blindfold knot | EL | a folded cloth band pulled tight into a knot, close | 1s |
| SFX_PRESSURE_BOOM | Air-pressure drop | EL | low 38 Hz pressure boom from above, flames leaning, reeds flattening in a downdraft | 4s |
| SFX_FLOWER_FALL | Flower-rain | EL | soft rain of petals falling on cloth and water, very gentle | 10s LOOP |
| SFX_SKY_VOICE_BED | Sky-voice bed | EL | airy layered whispers of many voices like wind high above | 10s LOOP |
| SFX_DIVINE_DRUMS | Divine drums | EL | distant celestial kettledrums rolling across the sky | 6s |
| SFX_SUN_BLAZE | Sun intensifies | EL | rising roar of heat and light, crackling air, shimmering hiss crescendo | 6s |
| SFX_EARTH_TREMOR | Earthquake | EL | deep rumbling earth tremor, dust and pebbles shaking | 5s |
| SFX_THUNDER_CLEAR | Thunder, clear sky | EL | dry thunderclap in a cloudless sky, no rain | 4s |
| SFX_RAIN_CLEAR_SKY | Rain from a clear sky | EL | sudden heavy rain falling from a cloudless sky, a blazing thunderbolt crack, the earth trembling under it (2.42.25) | 6s |
| SFX_MOUNTAIN_SHATTER | A mountain peak shatters | EL | a huge rock mass splitting into a thousand pieces in the sky, crack and roar, then a long rain of falling stone and trees | 6s |
| SFX_ECLIPSE_HUSH | Eclipse hush | EL | birds suddenly silent, wind drops, a low hum as light fades | 8s |
| SFX_METEOR | Meteor | EL | a meteor streaking low overhead, tearing whoosh | 4s |
| SFX_VISHVARUPA | Cosmic form | EL | roaring flames bursting from a standing figure, rushing wind, a deep choir-like drone | 8s |
| SFX_KALA_MAW | The maw of Time | EL | immense low cosmic roar, grinding like mountains, distant screams sucked inward | 10s |
| SFX_NARAYANA_ASTRA | Nārāyaṇa weapon | EL | sky filling with thousands of hissing fire-darts, roaring descent | 10s |
| SFX_BRAHMASHIRAS | Brahmaśiras | EL | two colossal fire-roars rising over a river like two suns, air tearing | 10s |
| SFX_SAMMOHANA | Sound-weapon | EL | a deep throbbing hypnotic tone that swells until bodies collapse, weapons dropping | 8s |
| SFX_SHAKTI | Indra's Śakti | EL | a spear leaving a hand like a meteor, rising scream then impact | 4s |
| SFX_VAIJAYANTI | Weapon becomes garland | EL | a roaring weapon impact that softens instantly into a whisper of flowers | 3s |
| SFX_BRAHMIN_HUM | Brahmins' hum | EL | hundreds of men humming one furious low note, then a burst of fire | 6s |
| SFX_RIVER_GANGA | Gaṅgā | EL | broad river flowing over stones, gentle wash | 30s LOOP |
| SFX_RIVER_STOP | River goes silent | EL | river sound sucked into total silence for one second | 2s |
| SFX_SPLASH_INFANT | The seven splashes | EL | a small body-weight splash into a river, ripple | 2s |
| SFX_DAM_BURST | Arrow-dam bursts | EL | a lattice of wood cracking and a river bursting through with a roar | 6s |
| SFX_UNDERWATER_HEART | Underwater heartbeat | EL | muffled underwater, slowing heartbeat, bubbles | 10s LOOP |
| SFX_VINES_SNAP | Vines snapping | EL | wet vines snapping one by one underwater | 3s |
| SFX_POOL_SPLASH | Duryodhana falls in | EL | a man falling fully clothed into an indoor pool, big splash, echo | 3s |
| SFX_LAC_IGNITE | Lac house ignites | EL | resin, ghee and lac igniting with a huge whoomph and roaring spread | 6s |
| SFX_FIRE_INFERNO | Inferno | EL | a timber building fully on fire, roaring, crackling, beams falling | 30s LOOP |
| SFX_FOREST_FIRE | Khāṇḍava | EL | an entire forest burning with a howling roar, animals far within | 30s LOOP |
| SFX_LAKE_BOIL | Lakes boiling | EL | a lake boiling, bubbling and hissing | 8s LOOP |
| SFX_SACRIFICE_FIRE | Sacrificial fire | EL | a great sacrificial fire roaring, ghee spitting, crackling | 30s LOOP |
| SFX_TORCH | Torch | EL | burning torch flutter | 10s LOOP |
| SFX_LAMP_GUTTER | Lamp goes out | EL | an oil lamp flame guttering and dying | 2s |
| SFX_SNAKES_SCREAM | Serpents into the fire | EL | a terrible chorus of hissing turning to shrieks, things falling into fire | 10s |
| SFX_COBRA | Cobra | EL | a cobra hissing and striking | 2s |
| SFX_PYTHON | Python | EL | a giant serpent's heavy breathing hiss and scales grinding on rock | 6s |
| SFX_CROCODILE | Crocodile | EL | a crocodile lunging from shallow water, jaws snapping | 2s |
| SFX_TIGER | Tiger | EL | a tiger's low growl at a cave mouth | 3s |
| SFX_LION | Lion | EL | a male lion's full roar in a walled stone court, very near, with the echo | 4s |
| SFX_JACKAL | Jackal | EL | a jackal howling at night, answered by others | 5s |
| SFX_DONKEY | Donkeys | EL | many donkeys braying from all sides | 4s |
| SFX_CROWS_VULTURES | Carrion birds | EL | crows and vultures screaming over a battlefield | 10s LOOP |
| SFX_DOG_ARROWS | The dog | EL | a dog's whimper muffled by something filling its mouth, running back | 3s |
| SFX_CHICKS | Four chicks | EL | four tiny chicks chirping in a burning forest | 6s |
| SFX_BOAR | Giant boar | EL | a huge boar charging through a mountain forest, crashing undergrowth, a deep grunt and squeal | 3s |
| SFX_CRANE | The crane | EL | a crane's single harsh cry over still water | 2s |
| SFX_SARUS | The sārasas | EL | a pair of sarus cranes calling together over open water, a loud ringing trumpet duet echoing off trees, then silence | 5s |
| SFX_TAIL_THUMP | Hanumān's tail | EL | a huge tail slapping the ground like thunder, echo in mountains | 3s |
| SFX_RAKSHASA_ROAR | Rākṣasa roar | EL | a giant man-eater's roar in a forest, trees shaking | 3s |
| SFX_BONE_CRACK | Bones breaking | EL | a heavy body being broken, deep bone crack | 2s |
| SFX_BACK_BREAK | Back broken, folded double under a knee | EL | a spine snapping as a huge body is folded double, a knee pressing the back (1.151.22–24), a final exhale | 2s |
| SFX_CROWD_ROAR | Arena roar | EL | thousands of people roaring in a timber arena | 8s LOOP |
| SFX_CROWD_GASP | Crowd gasp | EL | a huge crowd gasping at once then silence | 3s |
| SFX_HAHAKARA | Cry of horror | EL | a crowd crying out in horror and shouting | 4s |
| SFX_ARMY_SHOUT | Army war-cry | EL | an army roaring a war-cry | 4s |
| SFX_WOMEN_WAIL | Women wailing | EL | many women wailing in grief, distant and near | 15s LOOP |
| SFX_HEARTBEAT | Heartbeat | EL | slow human heartbeat, close | 10s LOOP |
| SFX_THIGH_SLAP | Thigh slap | EL | a palm slapping a thigh hard | 1s |
| SFX_KNIFE_CUT | Ekalavya's knife | EL | a quick iron knife cut, restrained, no gore | 1s |
| SFX_ARMOUR_PEEL | Karṇa cuts his armour | EL | a blade slowly sliding under living metal skin, wet, restrained, water around | 6s |
| SFX_TIMBER_GROAN | Structure groans | EL | timber lattice groaning under pressure | 3s |
| SFX_GHUNGROO_WALL | A wall of ankle-bells (4.21.53) | EL | hundreds of small brass ankle-bells hanging on wooden pegs, all shaken at once by a heavy blow to the building, then settling one by one | 6s |
| SFX_TREE_UPROOT | A great tree torn out (4.22.18) | EL | a huge old tree torn out of the ground, roots snapping like ropes, earth raining down | 4s |
| SFX_WATER_CLOCK | A sinking-bowl clock [DESIGN] | EL | slow water drops into a small copper bowl floating in a basin, the bowl filling, a soft gulp as it sinks, then one stroke of a small bronze gong | 8s |
| SFX_ARMY_MARCH_FAR | An army, very far below (4.29.27–28) | EL | thousands of feet, hooves and wooden wheels heard from very far away and high above, like surf | 10s |
| SFX_CATTLE_DRIVEN | A herd driven off (4.30.3, 7) | EL | hundreds of humped cattle running, hooves on dry earth, frightened lowing, small brass bells, men whistling and shouting without words | 8s |
| SFX_VINA_STRING | A vīṇā string tightened (S32-08) | EL | one gut string on a gourd vīṇā, plucked and tuned slowly upward by a wooden peg, close, a dry room | 4s |
| SFX_BANGLES_OFF | The conch bangles come off (4.40.23) | EL | thick shell bangles slid over a hand one after another, a soft knock on wood as they are laid down, then silence | 5s |
| SFX_ROPE_UNTIED | Old ropes and cloths untied (4.38.16) | EL | dry stiff old rope pulled through a knot, heavy cloth unrolled, leaves, close | 4s |
| SFX_WATER_SKIN | A water-skin drips on a shield (S52) [DESIGN] | EL | single slow drops from a leather water-skin onto a bronze shield lying on the ground, a little water in it, open plain; the same interval as SFX_WATER_CLOCK | 10s LOOP |
| SFX_BANNER_BEINGS | The beings on the ape banner roar (4.48.4, 21–22) | EL | an enormous inhuman monkey roar with many strange voices under it, high above the listener, like wind in a huge sail; no lion sample | 5s |
| SFX_HERD_HOME | Sixty thousand cows turn home (4.48.23) | EL | a vast herd of humped cattle bellowing and trotting home together, tens of thousands of hooves on dry grassland, hundreds of small brass bells, seen from high above; joyful, not frightened | 12s |
| SFX_GANDIVA_SNAP | The string of Gāṇḍīva is cut (4.54.6) | EL | a huge taut bowstring cut by a blade, one dry crack and a short falling whip of the loose cord, then complete silence; close | 2s |
| SFX_ARMOUR_RINGS | Kṛpa's armour comes off piece by piece (4.52.13) | EL | small bronze scales and plates springing loose one after another and ringing on dry ground, clear, almost musical, no impact on flesh | 4s |
| SFX_LAUGH_ARJUNA | Arjuna laughs aloud (4.54.8) | EL | one deep, open, delighted laugh of a man of fifty outdoors, after a long silence; no mockery | 3s |
| SFX_RIVER_FAR_DEEP | The river that Time makes, from very high up (4.57.17–18) | EL | a very deep slow river heard from a great height, more pressure than water, under a thin wind, far conch and drum inside it | 8s |
| SFX_UMBRELLA_FALL | Bhīṣma's white umbrella falls (4.59.8) | EL | a tall silk umbrella pole cut through, a soft whoosh of silk, the rim rolling once round in dry grass and settling | 3s |
| SFX_POLE_GRIP | He takes hold of the pole of the chariot (4.59.43) | EL | two old hands closing slowly on a wooden chariot pole, leather and rings, one held breath, no voice | 4s |
| SFX_BOWS_DROP | An army lets its bows fall (4.61.11) | EL | thousands of wooden bows dropping on dry earth in a wave that runs away from the listener, then nothing but wind | 7s |
| SFX_SILK_LIFT | A cloth is lifted from a sleeping man's shoulder (4.61.15) | EL | light silk sliding slowly over metal scales, very close, one careful breath | 2s |
| SFX_CROWN_FALL | Duryodhana's crown falls (4.61.27) | EL | a sharp metal ping, a jewelled crown spinning in air, a soft landing in grass, one jewel rolling | 3s |
| SFX_BANGLES_ON | The bangle goes on again (4.62.11–4.63.50) | EL | one thick shell bangle sliding over a bandaged hand, a soft knock against a second one | 2s |
| SFX_BLOOD_IN_BOWL | The blood that does not reach the ground (4.63.45–47) | EL | a single heavy drop falling into cupped hands, then slow drops into a bronze bowl full of water, very close, in a silent hall | 6s |
| SFX_SHADOW_ELEPHANTS | The shadows on the wall (S88) | EL | many elephants walking past outside a hall: slow soft steps, a chain, one low bell to each animal; never a trumpet; the wood of the hall hums | 12s |
| SFX_WEDDING_DRUMS | Wedding music in a king's court (S97) | EL | many conches, kettledrums, cow-horns and big barrel drums starting together in a stone courtyard, joyful, people cheering | 10s |
| SFX_LAUGH_GIRLS | The girls laugh (4.35.18) | EL | a dozen girls of twelve to fifteen laughing until they cannot stand, friendly, anklets and bangles, a stone court | 5s |
| SFX_LAUGH_SOLDIERS | Some soldiers laugh (4.36.28) | EL | rough laughter of a few dozen men outdoors, that thins out man by man into silence, wind | 5s |
| SFX_HOOVES_GROUND | Chariot touches the earth | EL | a sound like a bone breaking under the earth, then hooves hitting ground | 3s |
| SFX_WATER_RISE | Duryodhana rises from the lake | EL | a big armoured man rising slowly out of a still lake, water pouring off bronze and a heavy iron mace, a long angry breath | 5s |
| SFX_CONCH_KARNA | Karṇa's conch (8.7.10–12) | EL | one rough, low seashell conch note from a conch netted with gold wire, a slight rattle on it, outdoors at dawn | 5s |
| SFX_BARE_HANDS_TRACK | The bare-handed fight in eight steps (8.42.38–47; the same recording in 10.8.18–21) | EL | a bow dropped in dust, four running steps, two hands gripping cloth and hair, a turn, a body going down, a knee, three dragging steps on earth, then an arrow; no cries, no blows on flesh; deliver the eighth sound, the arrow, as a separate file | 8s |
| SFX_APE_ROAR_WOOD | The carved ape on the banner roars (8.37.8–9) | EL | dry carved wood cracking open, then a colossal animal roar with a wooden, hollow body, echo over a plain | 6s |
| SFX_WING_BEAT | Great wings (8.37.27–28) | EL | slow beats of enormous wings overhead, air pushed down on dry grass | 4s |
| SFX_ARROW_NET_HUM | A roof of arrows (8.39.1–8) | EL | thousands of feathered arrows in the air at once, a steady soft hum like bees in shade | 10s LOOP |
| SFX_WHITE_SOUND | The hour without colour (8.45.37–48) | EL | a flat, white, hollow air tone, all battle sounds very far and dull, thousands of voices calling two names from a great distance | 20s LOOP |
| SFX_SWORD_DRAW_SLOW | A sword drawn inside a tent (8.49.1) | EL | an iron sword drawn very slowly from a leather scabbard in a quiet cloth tent, long, no ring at the end | 5s |
| SFX_SWORD_SHEATHE | A sword put away | EL | an iron sword slid back into a leather scabbard, a soft stop | 2s |
| SFX_DICE_STOP | Dice that stop rolling | EL | two bone dice rolling on wood and coming to rest, far away, dry | 2s |
| SFX_BRAHMASTRA_SOFT | A great weapon, met by another (8.66.49–51; 8.67.8) | EL | two rushes of bright air that meet and take each other away, no explosion, then ordinary wind | 4s |
| SFX_FIRE_WALL | A wall of fire (8.67.9; 10.8.99) | EL | a wide sheet of fire catching in dry grass and rope, close, steady | 10s LOOP |
| SFX_RIVER_KARNA | The river of his morning prayer (5.142.27–30; 8.68.38) | EL | a broad slow river at sunrise, small waves on sand, no birds, one man's hands pouring water back | 30s LOOP |
| SFX_HORN_MADRA | The horn of the Madras (9.16.68 ff.) | EL | one curved cow-horn call, three rising notes, repeated; deliver near, far and farther | 6s |
| SFX_ANKLET_HUNDRED | The hundred bells of a mace (9.10.43) | EL | a hundred small bronze bells on an iron shaft, moving slowly, heavy step by step | 5s |
| SFX_ARMOUR_BREAK | A mail that has never broken (9.56.64) | EL | a thick bronze scale mail cracking open under a blow, plates sliding, leather tearing | 3s |
| SFX_ARROW_SKIM | An arrow slides on water as on ice (9.30.2) | EL | an arrow striking a lake surface and sliding across it with a long thin glassy whistle, never a splash | 4s |
| SFX_CLAPPING_ARMY | Enemies clap (9.32.50–51) | EL | thousands of soldiers clapping, slowly at first, on an open lake shore, no shouting | 8s |
| SFX_COINS_BAG | A bag of gold (9.29.42) | EL | a heavy leather bag of gold pieces put into two small hands and slipping | 2s |
| SFX_CRICKETS_NIGHT18 | The crickets of the eighteenth night (one recording for P3C07S55, S56 and P3C08S01–S14) | EL | a wide warm plain at night, crickets near and far, no wind, no dogs; keep one file: it stops and returns | 30s LOOP |
| SFX_DANCE_FEET | The steps of a dance of insult (film 1A, P1C07S29; 9.58.5) | EL | a heavy barefoot dance step on earth: one step on, half a turn, a stamp of the heel, four times, no voice | 6s |
| SFX_DRUMSKIN_WIND | A torn war drum in the wind (9.28.15) | EL | wind over a plain moving the loose skin of a big torn kettledrum, one accidental low beat | 6s |
| SFX_EARTH_VOICE | A voice inside the earth (9.57.49) | EL | an extremely low rumble from deep under the ground, felt more than heard, dust trembling | 8s |
| SFX_EAR_RING | The ears ring | EL | a long thin ringing in the ears after a scream, all other sound dull | 6s |
| SFX_FAR_LAUGH | People who have won, far away | EL | a few tired soldiers laughing beside fires, far away at night, friendly | 10s LOOP |
| SFX_FEET_GRASS | Six men walk (9.54.8–13) | EL | six barefoot and sandalled men walking through long dry grass, falling into one slow step | 20s LOOP |
| SFX_GLASS_WATER_BREAK | The lake breaks from below (9.31.35–37) | EL | a sheet of water breaking upward like thick glass, a big man rising, then water falling in streams | 5s |
| SFX_WATER_CRACK | A crack in still water (9.31.6–8) | EL | a single crack running through thin ice, though it is a warm evening | 2s |
| SFX_WATER_GLASS_CLOSE | The water closes (9.28.52) | EL | a lake closing over a man without a splash; one small wave; then all outside sound goes dull as behind glass; one sleeping breath | 6s |
| SFX_WHEELS_UNDERWATER | An army heard from under the water (9.29.56–59) | EL | hundreds of chariot wheels and conches heard from deep under a lake, like slow clouds coming nearer | 8s |
| SFX_HALL_1A_FAR | The hall of film 1A, very far (9.27.31–32) | EL | the hum of a large full hall and one old man explaining something, words not to be made out, as in memory | 10s |
| SFX_HAND_ON_CLOTH | One hand on a thigh (9.57.18) | EL | one open hand striking a cloth-covered thigh once, plain, dry, near; no reverb, no accent | 1s |
| SFX_IRON_MAN_BLOWS | Thirteen years of mornings (9.32.4) | EL | a mace striking a standing man of iron in an empty courtyard, no echo; thirteen blows, each softer than the last | 10s |
| SFX_MACE_HUM | A whirling mace (9.55–9.57) | EL | an iron mace as long as a man whirled in slow circles, a very low hum that rises and falls with the turn | 8s LOOP |
| SFX_PALMS_STRUCK | Palms struck together in joy | EL | men striking each other's open palms and laughing, a dozen, outdoors | 3s |
| SFX_PLOUGH_EARTH | A plough torn out of the ground (9.59.7) | EL | a heavy ploughshare pulled out of dry earth with one heave, clods falling | 2s |
| SFX_RIVER_BACK | A river turns round (9.57.55) | EL | a river falling silent for one breath and then flowing the other way, first a trickle, then the whole width | 8s |
| SFX_SANDALS_DUST | Women on a road (9.28.62–74) | EL | many women walking in thin sandals and bare feet on a dusty road, unused to it, no talk | 20s LOOP |
| SFX_VINA_ONE | Nārada's vīṇā (9.53.19) | EL | one gut string of a gourd vīṇā plucked beside a mountain spring, sweet, left to ring | 4s |
| SFX_VO_HUM_SANJAYA | The hum under Sañjaya's voice (films 2A–3A) | EL | an almost inaudible warm low hum, the air of a room at night; lay it under every Sañjaya voice-over from film 2A on; it stops with him in P3C07S17 | 30s LOOP |
| SFX_WATER_POUR | Water poured | EL | water poured slowly from a clay jar, close, into hands or onto earth | 4s |
| SFX_WELL_RISING | A well fills by itself (9.55.12) | EL | water climbing in a deep stone well, gurgling, and standing at the rim | 4s |
| SFX_ASH_FALL | Ash | EL | the almost inaudible sound of ash settling on cloth and ground, close | 4s |
| SFX_BIRDS_DAWN | First birds | EL | a few small birds at first light on an open plain near a river | 20s LOOP |
| SFX_DISCUS_HUM | The discus stands (10.12.21) | EL | a thin metal ring standing in wet sand, a barely audible steady tone, like a glass rim | 6s |
| SFX_DRY_EARTH | Earth runs through fingers (10.2.1–4) | EL | a handful of dry earth running out between fingers onto leaves | 4s |
| SFX_FEATHERS_FALL | Feathers (10.1.40–42) | EL | hundreds of feathers falling through leaves at night, soft, for a long time, no cries | 8s |
| SFX_FEET_ASH | Seven pairs of feet on ash (10.10.28) | EL | seven people walking slowly over cold ash and burnt wood in the morning, nobody speaks | 10s LOOP |
| SFX_FEET_REEDS | Feet in wet reeds (10.16.19) | EL | one man walking away barefoot through high wet reeds and shallow water, for a very long time, slowly fainter | 30s |
| SFX_LEATHER_YOKE | Leather and a yoke | EL | a leather strap pulled through a wooden yoke and knotted, a horse breathing | 4s |
| SFX_LIGHT_GROWS | A grain of light (10.13.19) | EL | a tiny steady tone like a lamp wick catching, growing slowly wider without getting louder | 8s |
| SFX_NAMES_ELEVEN | Eleven seconds of names (10.8.96–98) | EL | NOT generated: edited from the finished mixes of films 1A to 2B: every name once called, each in its own voice, once, overlapping, dry, then going away | 11s |
| SFX_OWL_SOFT | The owl (10.1.38; the same sound at the fence, 10.8.10) | EL | one large bird landing almost without sound, like cloth laid on wood | 2s |
| SFX_PARISHADA_FEAST | The glad crowd before the gate (10.7.15–49) | EL | drums, conches, small bells, clapping and laughter of a strange, friendly crowd, coming out of nowhere, far then all round | 10s |
| SFX_REED_FALL | A reed falls on sand (10.15.33) | EL | one dry reed dropped on wet sand; then a river | 2s |
| SFX_REED_PLUCK | One reed is plucked (10.13.17) | EL | one reed torn out of a wet bank with one short pull | 1s |
| SFX_THOUSAND_BIRDS | A car starts (10.13.9) | EL | four horses going from standing into a gallop, the wheels like a thousand birds flying up together | 4s |
| SFX_WEAPON_SWALLOWED | A weapon arrives, and the sound stops (10.6.10–16) | EL | a rushing weapon whose sound is cut off cleanly in the air, as if a mouth had closed; then nothing | 2s |
| SFX_WHEEL_SPIN_DOWN | A wheel that still turns (10.8.52–54) | EL | a chariot wheel lying on its hub, turning slower and slower, a dry tick at each spoke, until it stands | 10s |
| SFX_AMB_KURU_DAWN | Kurukṣetra waiting | EL | endless plain at pre-dawn, wind, distant horses, armour creak of a huge army | 30s LOOP |
| SFX_AMB_BATTLE_NEAR | Battle — close | EL | close battle: clashing bronze, screams, hooves, chariots | 30s LOOP |
| SFX_AMB_BATTLE_FAR | Battle — distant | EL | a huge battle heard from far away, rumble | 30s LOOP |
| SFX_AMB_NIGHT_BATTLE | Night battle | EL | battle at night with torches crackling, elephants, shouting | 30s LOOP |
| SFX_AMB_PALACE_DAY | Palace day | EL | Iron-Age palace by day, distant voices, birds, wind through timber | 30s LOOP |
| SFX_AMB_PALACE_NIGHT | Palace night | EL | quiet palace at night, crickets, a lamp's faint hiss | 30s LOOP |
| SFX_AMB_COURT | Packed assembly | EL | a packed assembly hall murmuring, shuffling | 30s LOOP |
| SFX_AMB_FOREST_DAY | Forest day | EL | Indian forest by day, birds, insects, leaves | 30s LOOP |
| SFX_AMB_FOREST_NIGHT | Forest night | EL | Indian forest at night, insects, owls, distant animals | 30s LOOP |
| SFX_AMB_RAIN_FOREST | Monsoon forest | EL | heavy rain on a forest canopy, dripping | 30s LOOP |
| SFX_AMB_HIMALAYA | High mountains | EL | high Himalayan wind, snow hiss, vast silence | 30s LOOP |
| SFX_AMB_HIMAVAT_FOREST | Himavat's back (3.39.17–18) | EL | a mountain forest by day: a fast river with many eddies, swans and cranes calling, a cuckoo, peacocks, cool wind in flowering trees | 30s LOOP |
| SFX_AMB_SEA | Sea shore | EL | ocean waves on a wide shore, wind in reeds | 30s LOOP |
| SFX_VAIKHANASA_CHANT | The Vaikhānasas, 300,000 yojanas away (3.114.15–16) | EL | many male voices reciting at an immense distance, wordless, no syllable can be made out, more breath than voice, over total silence | 15s LOOP |
| SFX_STONES_FALL | Hemakūṭa answers a voice (3.109.3, 8) | EL | loose stones starting to roll high on a bare mountainside in wind and rain, clattering closer, then stopping | 6s |
| SFX_TORRENT_TREES | A torrent pulls down trees (3.143.18–19) | EL | muddy foaming flood water roaring down a gully, big trees cracking and being dragged along with it | 8s |
| SFX_AMB_CITY | City street | EL | Iron-Age town street, voices, carts, animals, no modern sounds | 30s LOOP |
| SFX_AMB_PASTURE | Cattle country | EL | wide grassland, many cows grazing, small brass cow-bells, a flute far away, wind, no modern sounds | 30s LOOP |
| SFX_AMB_FISHER | Fisher village | EL | river village at night, nets creaking, water lapping, fire | 30s LOOP |
| SFX_AMB_SATTRA | Snake-sacrifice pavilion | EL | great fire roaring, many priests murmuring, hissing far off | 30s LOOP |
| SFX_AMB_STORM | Storm | EL | violent wind and rain storm | 30s LOOP |
| SFX_AMB_GALE_NIGHT | Fierce wind at night (the lac house, 1.136.9; Kirmīra's forest, 3.12.13) | EL | a fierce dry wind gusting at night, around a timber house or through a forest, dust and leaves torn, no rain, no thunder | 30s LOOP |
| SFX_AMB_KITCHEN | Royal kitchen | EL | big kitchen, fires, pots, ladles | 30s LOOP |
| SFX_AMB_UNDERWATER | Underwater | EL | deep underwater ambience | 30s LOOP |
| SFX_AMB_HEAVEN | Heaven | EL | high, soft, airy ambience with faint distant music | 30s LOOP |
| SFX_DEVARATHA | Indra's chariot (3.43.3) | EL | a divine chariot coming down through cloud: rolling thunder like a great rain-cloud, wind tearing the clouds, thousands of hooves like heavy rain, a deep resonant hum | 6s |
| SFX_AMB_HELL | Hell road | EL | low groans, boiling liquid, flies, wind in razor leaves | 30s LOOP |
| SFX_AMB_CAMP_NIGHT | Army camp night | EL | army camp at night, fires, horses, low voices | 30s LOOP |
| SFX_AMB_TENT_DAY | Inside a war tent by day (8.45.70) | EL | inside a large cloth tent at noon: cloth moving, a lamp, a battle very far and dull | 30s LOOP |
| SFX_AMB_NIGHT_OPEN | Open plain at night | EL | a wide plain at night without wind or insects, only distance | 30s LOOP |
| SFX_AMB_VEDA_BOW | Veda and bowstrings at Dvaitavana (3.27.3–4) | EL | many voices reciting in a wordless, chant-like murmur by a lake, and under it bowstrings drawn and thrumming, birds at dusk | 20s LOOP |
| SFX_AMB_LAKE_STILL | Dead-still lake | EL | unnatural silence by a lake, a faint wind, no birds | 30s LOOP |
| SFX_AMB_CREMATION | Cremation ground | EL | cremation ground at dusk, pyre crackle, jackals far off | 30s LOOP |
| SFX_AMB_STRI_FIELD | Field of the dead | EL | wind over a battlefield of the dead, crows, distant wailing | 30s LOOP |
| SFX_AMB_ROOM_TONE | Silent hall | EL | room tone of a large timber hall with hundreds of people holding their breath | 30s LOOP |

### Trailer hits (TRL01) — film ke apne vaadya (shankh, earth drum, shehnai) se bane, koi generic "Hollywood braam" nahi
| SFX | Sound | TOOL | PROMPT (ElevenLabs SFX v2) | LEN |
|---|---|---|---|---|
| SFX_TRL_BRAAM | Card hit — conch braam | EL | a colossal cinematic low hit: a seashell conch blast and low brass layered on a single earth-drum strike, six-second decay into a sub rumble | 6s |
| SFX_TRL_RISER | Riser into the hard cut | EL | a rising tension riser: a shehnai-like reed and strings sliding upward over a reversed cymbal swell, accelerating, ending abruptly at the peak | 6s |
| SFX_TRL_SUBDROP | Sub drop | EL | a deep sub-bass drop with a dry wooden knock on top, chest-shaking, then silence | 3s |
| SFX_TRL_WHOOSH | Fire whoosh (cards) | EL | a burst of fire passing close to the listener from left to right, ember crackle tail | 2s |
| SFX_TRL_DICE_SLOW | One die, slow motion | EL | a single wooden die tumbling across a hard wooden board in extreme slow motion, every bounce a huge resonant knock with a long room tail, then dead stillness | 5s |
| SFX_TRL_GOLD_FORM | Title forms | EL | molten metal hiss and ember crackle as glowing metal letters form, a low resonant shimmer underneath | 4s |

---
## 4. VOICE CASTING — locked voices (ElevenLabs Voice Design → save as "VOX_xx Name")
**Sab voices ke liye common:** native Hindi speaker, clear Sanskritised Hindi (शुद्ध), North-Indian accent, no English accent, no radio-announcer gloss. Model **Eleven v4** (Hindi test pass hone par), warna **Eleven v3**. Default settings: stability **Natural**, similarity **0.85–0.90**, style **0.25**, speaker boost **on**. Narrators: stability **Robust**. Emotional peaks: **Creative**. Umar ke variants (`A`/`K`/`Y`/`B`) = base voice ka **Voice Remix (age)**, nayi voice NAHI.
| VOX | Who | Voice design (ElevenLabs prompt) | Settings |
|---|---|---|---|
| VOX_00 | Vaiśaṁpāyana (narrator) | man in his late fifties, gravelly warm storyteller baritone, intimate, unhurried, like a voice by a fire | Robust · sim 0.9 · style 0.2 |
| VOX_01A | Devavrata (36–40) | man of 38, granite-firm resonant baritone, controlled power, few words, no tremor | Natural · 0.9 · 0.2 |
| VOX_01 | Bhīṣma (60+) | very old man, deep slow dignified bass-baritone with a slight rasp, absolute authority, rarely raised | Natural · 0.9 · 0.2 |
| VOX_02A | Dhṛtarāṣṭra (young) | man of 30, heavy deep voice, a little petulant | Natural · 0.85 · 0.25 |
| VOX_02 | Dhṛtarāṣṭra | old heavy bass trembling with need and fear, listening pauses of a blind man | Natural · 0.85 · 0.3 |
| VOX_03 | Vidura | razor-sharp calm mid-baritone, crystalline diction, warm | Natural · 0.9 · 0.2 |
| VOX_04A | Kuntī (15) | girl of fifteen, soft, curious, frightened | Natural · 0.85 · 0.3 |
| VOX_04 | Kuntī | woman 35–70, soft-spoken alto with steel underneath, restrained grief | Natural · 0.9 · 0.3 |
| VOX_05 | Yudhiṣṭhira | mild warm baritone, measured and truthful, can turn flat and stone-cold | Natural · 0.9 · 0.2 |
| VOX_06 | Bhīma | giant man, booming chesty bass, laughs loudly, roars in rage | Creative · 0.85 · 0.4 |
| VOX_07Y | Arjuna (16–19) | proud youth, clear light baritone, hurt easily | Natural · 0.85 · 0.3 |
| VOX_07 | Arjuna | focused baritone, quiet intensity, can break | Natural · 0.9 · 0.3 |
| VOX_08N | Nakula | smooth aristocratic tenor, warm | Natural · 0.85 · 0.3 |
| VOX_08S | Sahadeva | sharp intense tenor, clipped, can hiss | Natural · 0.85 · 0.35 |
| VOX_09 | Karṇa | deep resonant baritone like distant thunder, proud and wounded, slows when hurt | Natural · 0.9 · 0.3 |
| VOX_10K | Duryodhana (boy) | sullen intense boy of twelve | Natural · 0.85 · 0.3 |
| VOX_10 | Duryodhana | rich commanding baritone, mocking laugh, aristocratic menace, never shrill | Natural · 0.9 · 0.35 |
| VOX_11 | Śakuni | silky ice-cold tenor, soft, amused, every word deliberate | Natural · 0.9 · 0.3 |
| VOX_12 | Draupadī | low clear mezzo, razor-sharp royal fire, dignity that breaks but never bends | Natural · 0.9 · 0.35 |
| VOX_13 | Kṛṣṇa | warm velvety baritone with a smile in it, playful, then bottomlessly still | Natural · 0.9 · 0.3 |
| VOX_14 | Droṇa | dry steel-edged elder baritone, military precision | Natural · 0.9 · 0.25 |
| VOX_15E | Ekalavya | pure serene youthful tenor | Natural · 0.85 · 0.3 |
| VOX_15V | Vikarṇa | young baritone trembling with courage | Natural · 0.85 · 0.35 |
| VOX_16 | Duḥśāsana | coarse wet raspy voice, manic laughter | Creative · 0.8 · 0.5 |
| VOX_17A | Gāndhārī (16) | girl of sixteen, low and quiet, decisive | Natural · 0.85 · 0.2 |
| VOX_17 | Gāndhārī | low controlled contralto, never shrill, terrifying calm | Natural · 0.9 · 0.25 |
| VOX_18 | Vyāsa | dry ancient unhurried bass, like a mountain speaking | Robust · 0.9 · 0.15 |
| VOX_19 | Janamejaya | young intense baritone, raw grief and anger | Natural · 0.85 · 0.35 |
| VOX_20 | Sañjaya (Part III narrator) | clear reportorial tenor-baritone, precise, haunted | Robust · 0.9 · 0.2 |
| VOX_21 | Satyavatī (young) | young woman of eighteen, husky confident alto | Natural · 0.85 · 0.3 |
| VOX_21B | Satyavatī (old) | old queen, cracked, dignified | Natural · 0.85 · 0.25 |
| VOX_22 | Śaṁtanu | noble warm baritone | Natural · 0.9 · 0.25 |
| VOX_22B | Śaṁtanu (76) | the same voice grey and tired | Natural · 0.9 · 0.25 |
| VOX_23 | Gaṅgā | timeless calm woman, voice echoing like a cave under water | Robust · 0.9 · 0.2 |
| VOX_24 | Ākāśavāṇī (sky-voice) | soft layered chorus of male and female whispers in perfect unison | Robust · 0.85 · 0.1 |
| VOX_25 | Ambā | young woman, fierce and proud | Natural · 0.85 · 0.35 |
| VOX_27 | Adhiratha | simple warm charioteer, older | Natural · 0.85 · 0.25 |
| VOX_28 | Mādrī | sweet young woman, resolute | Natural · 0.85 · 0.3 |
| VOX_29 | Yuyutsu | calm honest voice | Natural · 0.85 · 0.2 |
| VOX_30 | Kṛpa | lean dry elder voice | Natural · 0.85 · 0.2 |
| VOX_31 | Aśvatthāman | fierce wild baritone that becomes grief-mad | Creative · 0.85 · 0.45 |
| VOX_32 | Drupada | proud king, bitter | Natural · 0.85 · 0.3 |
| VOX_33 | Dhṛṣṭadyumna | commanding young warrior baritone | Natural · 0.85 · 0.3 |
| VOX_35 | Dhaumya | calm priestly baritone, able to chant | Robust · 0.9 · 0.2 |
| VOX_36 | Śalya | big proud sardonic voice | Natural · 0.85 · 0.35 |
| VOX_37 | Nārada | bright melodious ageless voice, knowing | Natural · 0.85 · 0.3 |
| VOX_38 | Ulūpī | low silky female voice with a slight breathy hiss | Natural · 0.85 · 0.3 |
| VOX_41 | Abhimanyu | bright fearless boy-warrior of sixteen | Natural · 0.85 · 0.35 |
| VOX_42 | Sūrya | radiant deep male voice with fatherly warmth | Robust · 0.9 · 0.2 |
| VOX_43 | Agni | huge crackling deep voice | Natural · 0.85 · 0.35 |
| VOX_44 | Indra | regal smooth voice, a little sly | Natural · 0.85 · 0.3 |
| VOX_45 | Śiva | vast calm bass; as the hunter rough and amused | Robust · 0.9 · 0.25 |
| VOX_46 | Mātali | quick crisp voice | Natural · 0.85 · 0.25 |
| VOX_47 | Citrasena | musical laughing tenor | Natural · 0.85 · 0.35 |
| VOX_48 | Dharma / Yakṣa | booming stern voice from everywhere; revealed, warm and fatherly | Robust · 0.9 · 0.25 |
| VOX_49 | Hanumān | old gravelly amused voice, enormous resonance when revealed | Natural · 0.85 · 0.35 |
| VOX_50 | Nahuṣa | hollow serpent-like old king's voice | Natural · 0.85 · 0.3 |
| VOX_51 | Paraśurāma | thunderous ancient voice | Natural · 0.85 · 0.35 |
| VOX_52 | Hiḍimba | guttural roaring man-eater | Creative · 0.8 · 0.5 |
| VOX_53 | Hiḍimbā | wild husky woman | Natural · 0.85 · 0.35 |
| VOX_54 | Ghaṭotkaca | huge booming young giant, affectionate | Natural · 0.85 · 0.35 |
| VOX_55 | Baka | guttural, gluttonous | Creative · 0.8 · 0.45 |
| VOX_56 | Kirmīra | guttural, hateful | Creative · 0.8 · 0.45 |
| VOX_57 | Maya | quick clever nasal voice | Natural · 0.85 · 0.3 |
| VOX_58 | Jarāsaṁdha | massive gravel bass | Natural · 0.85 · 0.35 |
| VOX_59 | Śiśupāla | sneering baritone | Natural · 0.85 · 0.4 |
| VOX_60 | Prātikāmin | nervous servant | Natural · 0.85 · 0.3 |
| VOX_61 | Jayadratha | vain oily voice | Natural · 0.85 · 0.35 |
| VOX_62 | Virāṭa | florid old boastful king | Natural · 0.85 · 0.35 |
| VOX_63 | Sudeṣṇā | nervous queen | Natural · 0.85 · 0.3 |
| VOX_64 | Kīcaka | heavy lustful voice | Natural · 0.85 · 0.4 |
| VOX_65 | Uttara | boastful teenager whose voice cracks when scared | Creative · 0.8 · 0.45 |
| VOX_66 | Uttarā | sweet girl | Natural · 0.85 · 0.3 |
| VOX_67 | Sātyaki | hot-tempered strong voice | Natural · 0.85 · 0.35 |
| VOX_68 | Kṛtavarman | cold hard voice | Natural · 0.85 · 0.3 |
| VOX_69 | Bhūriśravas | dignified elder | Natural · 0.85 · 0.25 |
| VOX_70 | Bhagadatta | ancient fierce voice | Natural · 0.85 · 0.3 |
| VOX_71 | Balarāma | loud big voice, quick to anger | Natural · 0.85 · 0.4 |
| VOX_72 | Subhadrā | young woman, warm and bright, quick and gentle | Natural · 0.85 · 0.3 |
| VOX_73 | Varuṇa | deep, calm, watery male voice, unhurried | Natural · 0.85 · 0.25 |
| VOX_U01 | Sūtradhāra | nervous old man | Natural · 0.85 · 0.3 |
| VOX_U03 | Dāśarāja | hard shrewd middle-aged man | Natural · 0.85 · 0.3 |
| VOX_U05 | Śālva | proud cruel king | Natural · 0.85 · 0.35 |
| VOX_U06 | Durvāsas | thunderous irritable ascetic | Natural · 0.85 · 0.4 |
| VOX_U08 | Elder ṛṣi | serene old man | Natural · 0.85 · 0.2 |
| VOX_U09 | Aṅgāraparṇa | arrogant gandharva | Natural · 0.85 · 0.35 |
| VOX_U10 | Old brahmin | anxious old man | Natural · 0.85 · 0.3 |
| VOX_U11 | Young brahmin | eager young man | Natural · 0.85 · 0.3 |
| VOX_U12 | Robbed brahmin | wailing old man | Creative · 0.8 · 0.4 |
| VOX_U13 | Citravāhana | dignified king | Natural · 0.85 · 0.25 |
| VOX_U17 | Miner | gruff whisper | Natural · 0.85 · 0.3 |
| VOX_U18 | Ekacakrā brahmin | frightened man | Natural · 0.85 · 0.35 |
| VOX_U19 | Brahmin wife | brave weeping woman | Natural · 0.85 · 0.35 |
| VOX_U20 | Brahmin daughter | brave young girl | Natural · 0.85 · 0.3 |
| VOX_U21 | Maitreya | stern old sage | Natural · 0.85 · 0.3 |
| VOX_U22 | Bṛhadaśva | gentle storyteller sage | Natural · 0.85 · 0.25 |
| VOX_U23 | Lomaśa | cheerful old sage | Natural · 0.85 · 0.3 |
| VOX_U24 | Araṇī brahmin | worried man | Natural · 0.85 · 0.3 |
| VOX_U25 | Suśarman | grim warrior | Natural · 0.85 · 0.3 |
| VOX_U26 | Ulūka | sharp-tongued young man | Natural · 0.85 · 0.4 |
| VOX_U28 | Sanatsujāta | boy's voice with an old soul | Natural · 0.85 · 0.2 |
| VOX_U30 | Cārvāka | shrieking false brahmin | Creative · 0.8 · 0.5 |
| VOX_U33 | Viśvāmitra | fierce old sage | Natural · 0.85 · 0.35 |
| VOX_U37 | The four chicks | four tiny high child voices in unison, trembling | Creative · 0.8 · 0.4 |
| VOX_U38 | Kindama (dying deer) | a dying man's voice coming from an animal, breathy | Creative · 0.8 · 0.4 |
| VOX_U40 | Kaurava soldier / messenger | panicked soldier | Creative · 0.8 · 0.4 |
| VOX_U41 | Yama | deep stern unhurried bass, cold as stone | Robust · 0.85 · 0.15 |
| VOX_U45 | Dauśāsani | young, brutal, breathless from the fight | Natural · 0.85 · 0.4 |
| VOX_U43 | The half-golden mongoose | a small, dry, precise voice with a human ring, a faint echo | Creative · 0.8 · 0.35 |
| VOX_U44 | Ugraśravas Sauti (the Sūta) | the oldest storyteller of all: warm, unhurried, a smile in the voice — heard only in the last scene | Natural · 0.85 · 0.2 |
| VOX_U46 | Purocana | soft, smiling, quick minister's voice; says little (1.132.18) | Natural · 0.85 · 0.3 |
| VOX_U47 | Ekacakrā boy | a small child's sweet, unclear voice (*kalam avyaktam*, 1.147.20), delighted | Natural · 0.85 · 0.3 |
| VOX_U48 | The guest brāhmaṇa (Ekacakrā) | a warm, travelled storyteller's voice, unhurried; he narrates all of 1.154–1.155 (*brāhmaṇa uvāca*) | Natural · 0.85 · 0.3 |
| VOX_U49 | Pṛṣatī, Drupada's queen | a queen's composed, proud voice; quiet and claiming at 1.155.47 | Natural · 0.85 · 0.3 |
| VOX_U50 | Yāja | an elder priest's even, unmoved voice (1.155.36) | Natural · 0.85 · 0.3 |
| VOX_U51 | Upayāja | a younger priest's gentle, sweet voice (*madhuraṁ vākyam*, 1.155.14), firm in refusal | Natural · 0.85 · 0.3 |
| VOX_U52 | Kumbhīnasī | a gandharvī's frightened, pleading voice (1.158.32) | Natural · 0.85 · 0.4 |
| VOX_U53 | Drupada's purohita | a courteous, measured court priest's voice, giving the king's message in order (1.185.15) | Natural · 0.85 · 0.3 |
| VOX_U54 | Dāruka | a charioteer's low, steady voice, urgent, hands folded (3.23.20–25) | Natural · 0.85 · 0.3 |
| VOX_U55 | Mārkaṇḍeya | an ancient, unhurried voice, warm and gently smiling, great age without frailty (3.26.5–17) | Natural · 0.85 · 0.3 |
| VOX_U56 | Brahmā | an ageless, even bass, no anger in it even when displeased (1.91.6) | Robust · 0.9 · 0.15 |
| VOX_U57 | The eight Vasus | eight young male voices speaking as one, spent and low (1.91.11–21) | Robust · 0.85 · 0.2 |
| VOX_U58 | Pratīpa | an old king's gentle, exact voice (1.92.4–22) | Natural · 0.85 · 0.25 |
| VOX_U59 | Vasiṣṭha (puppet inlay) | an old seer's quiet voice, terrible because it does not rise (1.93.31–39) | Natural · 0.85 · 0.25 |
| VOX_U60 | Vāyu (the sky at Arjuna's birth) | a vast wind-deep male voice filling the whole sky (*mahāgambhīranirghoṣā*, 1.114.28; the speaker is Vāyu, 1.114.36) | Robust · 0.85 · 0.15 |
| VOX_U61 | Parāśara (puppet inlay) | a wandering seer's low, sure voice (1.57.58–64) | Natural · 0.85 · 0.25 |
| VOX_U62 | Vyāsa newborn on the island (puppet inlay) | a small child's voice, already ancient and calm (1.57.70) | Natural · 0.85 · 0.2 |
| VOX_U63 | Māṇḍavya (puppet inlay) | a voice unused for years, dry and final (1.101.23–26) | Natural · 0.85 · 0.25 |
| VOX_U64 | Kausalyā (Ambālikā, old) | an old queen's cracked cry (1.118.23) | Natural · 0.85 · 0.35 |
| VOX_U65 | Pāṇḍu | a young king's warm, open baritone; after the curse quieter, lower, never bitter (1.109–1.114) | Natural · 0.85 · 0.3 |
| VOX_U66 | Ambikā (old) | an old queen's low, tired, steady voice; only "so be it" (1.119.11) | Natural · 0.85 · 0.25 |
| VOX_U67 | Nala (puppet inlay) | a young king's clear, noble voice, broken in the forest, calm at the last stake (3.59.19; 3.77.5–23) | Natural · 0.85 · 0.3 |
| VOX_U68 | Damayantī (puppet inlay) | a young queen's warm, brave voice; trembling at the svayaṃvara, proud in rags (3.54.17; 3.62.38; 3.67.9; 3.74.10) | Natural · 0.85 · 0.3 |
| VOX_U69 | Puṣkara (puppet inlay) | a younger brother's easy, laughing voice with an edge (3.58.2–3) | Natural · 0.85 · 0.35 |
| VOX_U70 | The dice as golden birds (puppet inlay) | several small bright voices speaking as one, mocking (3.58.15) | Creative · 0.85 · 0.4 |
| VOX_U71 | Karkoṭaka (puppet inlay) | an old nāga's deep, dry, friendly voice (3.63.13–20) | Natural · 0.85 · 0.25 |
| VOX_U72 | Akṛtavraṇa | an old fighter's dry, level voice; he says terrible numbers without raising it (3.117.9) | Natural · 0.85 · 0.25 |
| VOX_U73 | The Krodhavaśa rākṣasas | broad, rough, slow voices; one speaks, the rest growl under him (3.151.14; 3.152.4–7, 14) | Creative · 0.85 · 0.35 |
| VOX_U74 | Jaṭāsura as a brāhmaṇa | a smooth, modest, well-taught voice, a shade too pleased with itself (3.154.3) | Natural · 0.85 · 0.25 |
| VOX_U75 | Kubera | a rich, round, unhurried voice with laughter in it (3.152.24) | Natural · 0.85 · 0.3 |
| VOX_U76 | Ārṣṭiṣeṇa | very old, thin and dry, quite clear, with a smile somewhere in it (3.156.12–13) | Natural · 0.8 · 0.25 |
| VOX_U77 | Maṇimat | a big, well-kept, amused voice that does not need to be loud (3.157.53–54) | Creative · 0.85 · 0.3 |
| VOX_U78 | Satyabhāmā | a quick, warm, laughing voice that can drop and become quite serious (3.222.1; 3.224.8–9) | Creative · 0.9 · 0.35 |
| VOX_U79 | The kṛtyā | a low, drowsy, beautiful woman's voice with a yawn still in it (3.239.22) | Creative · 0.8 · 0.4 |
| VOX_U80 | The Dānavas of Pātāla | many deep voices speaking as one, close, tender and proud, no growling (3.239.26; 3.240.25) | Creative · 0.85 · 0.35 |
| VOX_U81 | Duryodhana's old ministers | an old courtier's voice breaking with fear (3.231.10, 14) | Natural · 0.85 · 0.3 |
| VOX_U82 | The gandharva guards | clear, light, musical, amused by human beings (3.229.25–28; 3.233.14–16) | Creative · 0.85 · 0.35 |
| VOX_U83 | The deer of Dvaitavana | a soft whisper of many throats, choked with tears (3.244.3–8) | Creative · 0.8 · 0.4 |
| VOX_U84 | Koṭikāśya | a smooth young courtier's tenor, pleased with its own words (3.249) | Natural · 0.9 · 0.35 |
| VOX_U85 | The nurse's daughter, Draupadī's maid | a young woman's voice raw from crying, fast and clear (3.253.15–16) | Natural · 0.9 · 0.3 |
| VOX_U86 | Indrasena | a warm, rough charioteer's voice, out of breath (3.253.11–14) | Natural · 0.85 · 0.35 |
| VOX_U87 | Rāma (puppet inlay); also Mārīca, who cries out in Rāma's own voice | a deep young king's voice, tired, very controlled (3.275.10–13); for Mārīca the same voice, breaking (3.262.22) | Natural · 0.9 · 0.25 |
| VOX_U88 | Sītā (puppet inlay) | a clear, level woman's voice that never pleads (3.262.36; 3.265.20–25; 3.275.22–24) | Natural · 0.9 · 0.3 |
| VOX_U89 | Rāvaṇa (puppet inlay) | huge, sweet and proud; "मेरी पत्नी बन जाओ" (3.262.34) on exactly the tune of Jayadratha's (3.251.18) | Creative · 0.85 · 0.4 |
| VOX_U90 | Jaṭāyu (puppet inlay) | an old, cracked, enormous voice (3.263.3) | Natural · 0.85 · 0.35 |
| VOX_U91 | The Ocean (puppet inlay) | deep, courteous, with surf under it (3.267.35–42) | Natural · 0.85 · 0.25 |
| VOX_U92 | Vibhīṣaṇa (puppet inlay) | a quick, sure, modest voice (3.273.8–11; 3.274.16) | Natural · 0.9 · 0.3 |
| VOX_U93 | Sāvitrī (puppet inlay) | a young princess's voice, even and exact; warmth only in her last line (3.278.26; 3.281.53) | Natural · 0.9 · 0.3 |
| VOX_U94 | Kuntibhoja | a kindly man of fifty, warm, a little breathless; he is ashamed of being afraid (3.287.12–29) | Natural · 0.9 · 0.3 |
| VOX_U95 | An Upakīcaka | a big man of thirty-five, Kīcaka's voice but rougher; hoarse with real tears, then cold; thin with fear at the end (4.22.5–7; 4.22.23) | Creative · 0.85 · 0.4 |
| VOX_U96 | A spy of Duryodhana | a man of forty; dry, tired, exact, used to speaking low; a little proud at the end (4.24.9–21) | Natural · 0.85 · 0.3 |
| VOX_U97 | The head cowherd of Virāṭa | a man of forty-five, countryman; out of breath, ashamed that he was beaten (4.30.4–7) | Natural · 0.95 · 0.35 |
| VOX_U98 | The overseer of Virāṭa's cattle | a stout man of fifty-five, half steward, half poet; panic first, then a flourish he has polished for years (4.33.7–20) | Natural · 1.0 · 0.4 |
| VOX_U99 | Agastya (in Śalya's story) | an old ṛṣi, dry and unhurried; a curse in the voice of a man closing a book (5.17.14–15) | Natural · 0.85 · 0.25 |
| VOX_U100 | Rukmin | a prince of forty with a great bow and a great opinion of himself; loud, generous, then stiff with hurt (5.155.20–22) | Natural · 0.9 · 0.35 |
| VOX_U101 | Śikhaṇḍin (and Śikhaṇḍinī) | a light, firm warrior's voice, neither high nor low, never comic; young and frightened as Śikhaṇḍinī (5.192), steady and hot in the war (6.104.42–46) | Natural · 0.9 · 0.3 |
| VOX_U102 | Sātyaki's sons | ten young men, one voice after another, bright and respectful (6.70.8–12) | Natural · 0.95 · 0.3 |
| VOX_U103 | Viśoka, Bhīma's charioteer | a man of forty-five, short of breath from reins and dust, devoted (6.73.21–24) | Natural · 0.95 · 0.3 |
| VOX_U104 | Irāvat | a very young warrior, courteous, with a faint river-softness; proud of one sentence only: whose son he is (6.86.12–14) | Natural · 0.9 · 0.3 |
| VOX_U105 | The seers in the form of swans | many old voices as one, high in the air, with no bird sounds (6.114.90–93) | Robust · 0.85 · 0.2 |
| VOX_U106 | Sumitra, Abhimanyu's charioteer | a man of fifty, hoarse from reins and dust, careful, afraid for another man's child (7.35.2–4) | Natural · 0.95 · 0.3 |
| VOX_U107 | Rukmaratha | a prince of eighteen, bright and loud: he boasts to the others because they are afraid (7.44.10) | Natural · 0.95 · 0.35 |
| VOX_U108 | Vṛddhakṣatra, Jayadratha's father | a dry old voice in the middle of a prayer; he curses as other men bless (7.121.18–24) | Robust · 0.85 · 0.2 |
| VOX_U109 | Sātyaki's charioteer | a man of fifty, dry; he asks terrible things politely and does not laugh himself (7.95.17–19) | Natural · 1.0 · 0.35 |
| VOX_U110 | The seers who come for Droṇa | seven very old voices as one, close by, without echo; no scolding (7.164.89–92) | Robust · 0.8 · 0.2 |
| VOX_U111 | An old soldier | low, in the dark, to nobody; he has seen many oaths (7.56.15) | Natural · 0.9 · 0.25 |
| VOX_U112 | Durmarṣaṇa | a Kaurava brother of fifty, broad and sure of himself (7.64.11) | Natural · 0.95 · 0.3 |
| VOX_U113 | The sworn men | thousands of men's voices, one sentence, not shouted; glad and quiet (7.16.29–36) | Robust · 0.85 · 0.25 |
| VOX_U114 | Aśvasena, the snake | young, dry and quick, hardly more than a hiss with words in it; he has waited since a fire in his childhood (8.66.21) | Creative · 0.9 · 0.35 |
| VOX_U115 | The old hunter | a man of the forest of sixty, whispering, tired of dry meat; he reckons, and means no harm (9.29.30–33) | Natural · 0.9 · 0.3 |
| VOX_U116 | Dhṛṣṭadyumna's charioteer | a man of fifty, hoarse with smoke, flat; he gives a message and does not weep until it is given (10.10.2–6) | Natural · 0.85 · 0.25 |
| VOX_U117 | The women of Dhṛṣṭadyumna's house | six or seven women as one, without voice, out of breath (10.8.30) | Natural · 0.9 · 0.3 |
| VOX_CROWD | Crowd lines ("धिक्!", "भीष्म!", "अर्जुन!") | build from 12 different utility voices, each line generated 3× with slight variation, layered and panned | — |

---
## 5. DIALOGUE PIPELINE (lip-sync + zero voice drift)
1. **On-camera line (default — Method A, "Veo bolta hai, Eleven awaaz deta hai")**: Flow prompt mein line likhi hoti hai → Veo natural lip-sync ke saath clip banata hai → clip ki audio nikaal kar **ElevenLabs Voice Changer** mein character ki VOX voice par convert → timing aur hoth 100% match, awaaz har baar same.
2. **Narration / V.O. / off-screen (Method B)**: `build/<chapter>_vo.csv` se seedha **Eleven v4 TTS** (tags ke saath). Lip-sync ki zaroorat nahi.
3. **Hero close-ups / emotional peaks (Method C)**: aap khud (ya voice artist) line perform karein → Voice Changer → character voice. Sabse achhi acting control. (Peaks: Devavrata ki pratigya, Draupadī ka prashn, "लोभ धर्म का नाश करता है", Karṇa–Kuntī, Gītā ke mukhya shlok, "ये शिखंडी के बाण नहीं", Duryodhana ke antim shabd, Vyāsa ka ūrdhvabāhu.)
4. **Tag rule:** audio tags hamesha English mein `[whispers]`, `[angry]`, `[sighs]`, `[crying]`, `[laughs]`, `[shouting]`, `[slowly]`, `[trembling]`. Har line max ~250 characters; lambi speech ko lines mein toda gaya hai.
5. **Sanskrit lines:** pehle Devanagari Sanskrit, phir Hindi. Saṁhitā-pāṭha ke liye `[slowly] [reverent]` tag; galat uchchāraṇ ho to shabd ko hyphen se todein (उदा. "ऊर्ध्व-बाहुर्-विरौम्य्-एष").

## 6. MIX & DELIVERY
* **YouTube master:** stereo, **–14 LUFS integrated**, true-peak **≤ –1 dBTP**, LRA 10–14 LU (cinematic). Dialogue anchor ~–20 LUFS short-term; music bed –18 to –24 dB under dialogue.
* **Stems (M&E for future dubs):** DX (dialogue) · MX (music) · FX (sfx) · AMB — har chapter ke alag. Future OTT/theatre ke liye 5.1 / Atmos re-mix inhi stems se.
* **Silence rule:** SIL cues = jaan-boojh kar khaamoshi; mix engineer inhe "bharne" ki koshish na kare.
* **Spatial notes** (`height`, `rear`, `LFE`) screenplays mein hain: stereo mein = reverb-width aur low-end se; 5.1 mein = actual channels.

## 7. QUANTITY SUMMARY (auto-check: `tools/mbx.py compile` → cue_sheet.csv, sfx_usage.csv, vo_all.csv)
Final totals (minutes per tool, SFX count, VO characters) are written by the compiler into `05_Scene_Index_GENERATED.md` → section "Audio totals".
