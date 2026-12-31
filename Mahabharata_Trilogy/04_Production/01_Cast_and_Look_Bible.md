# महाभारत त्रयी — CAST & LOOK BIBLE (LOCKED v1.0)
**Zero-drift rule:** har shot mein character ka **wahi reference sheet** aur **wahi DNA text, shabdash (word-for-word)** jayega. DNA kabhi "improvise" nahi hoga. Is file ki tables ko `tools/mbx.py` padhta hai. Census (kitne characters / looks / sheets) usi se auto-generate hota hai: `01b_Cast_Census_GENERATED.md`.

**Kaise padhein**
* `CHAR` = ek vyakti/praani (ek hi chehra, poori trilogy mein).
* `LOOK` = us chehre ki ek **umar + poshak** sthiti. Har LOOK = ek reference sheet (jab tak `SHEET` mein `group:` ya `vfx` na likha ho).
* **Final prompt DNA = FACE DNA (CHAR) + LOOK DNA.** NEVER column negative block mein jaata hai.
* `[CE x.y.z]` = BORI Critical Edition se pramaanit roop-varnan. Jahan CE chup hai, wahan design choice hai (CE ke virodh mein nahi).
* **State modifiers** (naya sheet NAHI chahiye, sirf prompt text): `+wet` bhiga, `+dust` dhool, `+blood` khoon ke chheente, `+wounded` ghaav, `+armour-off` kavach utra hua, `+spirit` (Gaṅgā-raatri/svarga: shuddh shwet vastra, shaant chehra, koi glow-effect nahi).

---

## 1. CHARACTERS — FACE DNA (locked)

| CHAR | नाम | TIER | FACE DNA (locked, English for Flow/Veo) | NEVER | CE anchor | VOX |
|---|---|---|---|---|---|---|
| CH_BHISHMA | भीष्म (देवव्रत) | T1 | very tall, long-limbed, broad-shouldered man; long oval face, high cheekbones, deep-set steady eyes, strong straight nose, thin firm lips; wheat-brown skin; perfectly upright posture at every age | bronze conch, fantasy armour, crown of gems | white turban, white armour, white horses 6.16.40, 6.20.9; golden palm banner with five stars 6.16.41 | VOX_01 |
| CH_BAHLIKA | बाह्लीक | T3 | the oldest of the Kurus, Śaṃtanu's brother (1.89.52; 1.90.46): very tall, stooped, long white beard to the waist, Śaṃtanu's straight nose, clouded kind eyes [face: DESIGN] | — | 1.89.52; 1.117.13; 1.124.2; 1.131.12 | — |
| CH_SOMADATTA | सोमदत्त | T3 | a Kaurava elder (1.131.12; 1.177.14), father of great chariot-warriors: heavy, broad, square white beard, thick brows [face: DESIGN] | — | 1.117.13; 1.124.2; 1.131.12; 1.177.14 | — |
| CH_KRISHNA | कृष्ण वासुदेव | T1 | lean medium-tall man with sapphire-dark skin, long almond eyes with a faint permanent half-smile, fine straight nose, full lips, smooth calm brow, black curling shoulder-length hair | peacock feather, blue body paint, halo, glowing aura, flute in battle | "pītakauśeyasaṁvīto maṇiśyāmo" 6.102.57; "pītavāsā" 5.92.52 | VOX_13 |
| CH_ARJUNA | अर्जुन | T1 | dark-skinned (śyāma) lean man with high lion-like shoulders and long arms, long lotus-shaped eyes with intense focus, sharp straight nose, firm jaw; hard bowstring calluses and thin scars on both forearms | fair skin, bulky bodybuilder physique | "śyāmo yuvā… siṁhonnatāṁso… padmāyatākṣo" 15.32.7; bowstring scars 4.2.21 | VOX_07 |
| CH_KARNA | कर्ण (वसुषेण, वैकर्तन) | T1 | very tall lion-built man (broad chest, narrow waist), warm golden-bronze skin with a natural sheen, large wide eyes, straight heavy brows, strong square jaw, calm proud mouth, long wavy dark hair | metal plate armour on the infant, modern gold jewellery | tall, "like a golden palm", lion-built, large-eyed 1.126.2–5 | VOX_09 |
| CH_DRAUPADI | द्रौपदी (कृष्णा, याज्ञसेनी) | T1 | dark-skinned woman with a blue-lotus hue (śyāmā), very large long eyes shaped like lotus petals, strong dark brows, full lips, high forehead, extremely long black curling hair reaching the knees | fair skin, straight hair, sindoor, modern sari drape | "śyāmā padmapalāśākṣī nīlakuñcitamūrdhajā" 1.155.42; 15.32.9 | VOX_12 |
| CH_YUDHISHTHIRA | युधिष्ठिर | T1 | tall man with golden-fair skin like pure gold, large lion-like frame, prominent strong nose, large long eyes, long face of coppery undertone, gentle steady gaze, head slightly inclined as if listening | dark skin, weak or timid posture | "jāmbūnadaśuddhagaura… pracaṇḍaghoṇaḥ pr̥thudīrghanetraḥ" 15.32.5 | VOX_05 |
| CH_BHIMA | भीम (वृकोदर) | T1 | giant man with warm sun-browned golden skin, enormously broad shoulders, very thick long arms, barrel chest, thick neck, wide open face with laughing eyes that turn terrifying in rage, broad nose, thick curly hair; heavy rolling gait like a rutting elephant | fat belly, cartoon muscles, pale skin | CE gives both: "prataptacāmīkaraśuddhagauraḥ" (fair like heated gold) 15.32.6 and "śyāmo mahābāhuḥ siṁhaskandhaḥ" (Hiḍimbā's view) 1.139.14 → design: sun-browned gold | VOX_06 |
| CH_NAKULA | नकुल | T1 | the most handsome of the brothers: fair, perfectly proportioned, fine-boned oval face, bright open smile, elegant arched brows, wavy hair worn longer than his twin | identical face to Sahadeva | twins "viṣṇumahendrakalpau", matchless in beauty 15.32.8; pride of beauty 17.2 | VOX_08N |
| CH_SAHADEVA | सहदेव | T1 | fair, handsome, a little slighter than his twin: squarer face, narrow thoughtful eyes, straight level brows, small mole on the left cheekbone, straight hair kept in a tight knot, watchful unsmiling mouth | identical face to Nakula | 15.32.8; pride of wisdom 17.2 | VOX_08S |
| CH_DURYODHANA | दुर्योधन (सुयोधन) | T1 | tall, massively built mace-fighter with heavy shoulders and very thick powerful thighs, handsome hard face, thick black moustache, proud raised chin, hooded intense eyes, a sneer that turns into a laugh | cartoon villain makeup, horns, black eyeliner | thigh "like a plantain stem, elephant's trunk" 2.63.11; jewelled serpent banner 7.80.26 | VOX_10 |
| CH_KUNTI | कुंती (पृथा) | T1 | fair woman of medium height, delicate but resolute face, large expressive dark eyes, fine nose, small firm mouth; silent endurance in the eyes | heavy makeup | daughter of Śūra, adopted by Kuntibhoja 1.104.1–3 | VOX_04 |
| CH_KUNTIBHOJA | कुंतिभोज | T3 | a kindly, broad-faced Bhoja king of about fifty, full greying moustache and beard, the look of a man who loves guests [DESIGN: the CE gives no look] | — | 1.104.2–4 (Śūra's childless cousin and friend) | VOX_U94 |
| CH_KUNTI_DHATRI | कुंती की धाय | T3 | a small, strong elderly nurse, square face, quick worried eyes, grey hair under a dark cloth [DESIGN: the CE gives no look] | — | 3.292.4, 7, 23 (1.104.13) | — |
| CH_DHRITARASHTRA | धृतराष्ट्र | T1 | huge immensely strong man, broad heavy face, eyes open but unseeing (pale, unfocused, drifting), heavy brows, deep lines around the mouth, head always tilted to listen | dark glasses, closed sewn eyes | crushes the iron Bhīma 11.12 | VOX_02 |
| CH_GANDHARI | गांधारी | T1 | tall regal woman with sharp high cheekbones, fine straight nose, composed lips, pale north-western complexion; eyes always covered by a dark cloth band folded many times | thin or transparent blindfold, visible eyes | blindfold "paṭṭa folded many times" 1.103.13 | VOX_17 |
| CH_DUHSHALA | दुःशला | T3 | a tall woman with the family's wide brow, Gāndhārī's sharp cheekbones and Duryodhana's heavy eyebrows, a quick way of turning her head, pale north-western skin gone brown by the Sindhu sun [DESIGN: face] | — | 1.107.37; 1.108.18; 11.22.12–16; 14.77.22 | — |
| CH_LAKSHMANA_MOTHER | लक्ष्मण की माता (नाम CE में नहीं) | T2 | a proud, straight woman of about forty-five, long eyes, a face of pale gold, a very still mouth [CE 11.17.23, 27–29: "like an altar of gold", "the proud one", "of the long eyes"] | any name for her | 11.17.23–29; 11.18.6 | — |
| CH_KARNA_WIFE | वृषसेन की माता (नाम CE में नहीं) | T2 | a broad-shouldered, warm-brown woman of about fifty-five from the charioteers' streets, strong forearms, thick grey-streaked hair, eyes that were always ready to laugh [DESIGN: face; CE 11.21.10–14] | any name for her | 11.21.10–14; 11.27.23 | — |
| CH_VIKARNA_WIFE | विकर्ण की युवा पत्नी (नाम CE में नहीं) | T3 | a slight girl of about twenty with a round chin and thin wrists [DESIGN: face; CE 11.19.4: young] | — | 11.19.4 | — |
| CH_BHURI_MOTHER | भूरिश्रवा की माता (नाम CE में नहीं) | T3 | a small old woman of about eighty, dark, neat, a face full of fine lines, a voice made for singing children to sleep [DESIGN: face; CE 11.24.3] | — | 11.24.3–10 | — |
| CH_SUDHARMAN | सुधर्मा, कौरवों के पुरोहित | T4 | a stout brāhmaṇa of about seventy, shaven head with a white tuft, tired eyelids, careful hands [DESIGN: face] | — | 11.26.24, 27; 12.40.5; 12.44.14 | — |
| CH_SUBALA | सुबल | T3 | an elderly mountain king of the north-west: tall, thin, hooked nose, pale weathered skin, deep doubtful eyes, short grey beard, a heavy ring he turns when he thinks; Gāndhārī's cheekbones, Śakuni's eyes [DESIGN: the CE gives no look] | — | 1.103.9–12 (his doubt, "eyeless", 1.103.11) | — |
| CH_SHAKUNI | शकुनि (सौबल) | T1 | lean sharp-featured man from Gandhāra: pale skin, narrow clever light-brown eyes, hooked nose, thin lips with a habitual slight smile, thin pointed beard, long fingers; walks normally | limp, walking stick, bone dice, cartoon villain | portion of Dvāpara 1.61.72; dice-master 2.44 | VOX_11 |
| CH_VIDURA | विदुर | T1 | slender man of medium height, calm intelligent face, deep-set kind eyes, prominent cheekbones, thin beard; always dressed simply | royal crown | son of a maidservant 1.100.23 | VOX_03 |
| CH_DEVAKA_DAUGHTER | देवक की पुत्री (विदुर की पत्नी) | T3 | king Devaka's pāraśavī daughter, young and beautiful (1.106.12), brown skin, level calm eyes, a quiet smile [face: DESIGN] | — | 1.106.12–14 | — |
| CH_DRONA | द्रोण | T1 | dark-skinned (śyāma) wiry brahmin-warrior, gaunt cheeks, piercing eyes under heavy brows, long nose, tight thin mouth; moves with the speed of a sixteen-year-old even in old age | fat, slow, white skin | "ākarṇapalitaḥ śyāmo vayasāśītipañcakaḥ … ṣoḍaśavarṣavat" 7.165.49 | VOX_14 |
| CH_VYASA | व्यास (कृष्ण द्वैपायन) | T1 | very dark-skinned tall ascetic with tawny-brown matted hair and a tawny-brown beard, blazing deep-set eyes, gaunt powerful frame, the stillness of a mountain | white skin, neat white beard | "kr̥ṣṇasya kapilā jaṭā dīpte ca locane babhrūṇi … śmaśrūṇi" 1.100.5 | VOX_18 |
| CH_SANJAYA | संजय | T1 | lean sūta in his fifties, clear watchful eyes, close-cropped grey beard, composed reporter's face | — | divine sight from Vyāsa 6.2 | VOX_20 |
| CH_JANAMEJAYA | जनमेजय | T2 | young king in his twenties, gaunt intense face, eyes bright with grief and hatred, unshaven dark stubble, long unbound hair, wheat-brown skin | crown during the rite | consecrated at the snake-sacrifice 1.47 | VOX_19 |
| CH_VAISHAMPAYANA | वैशंपायन | T2 | lean brahmin storyteller in his late fifties, weathered warm-brown face, short grey beard, kind deep-set eyes, expressive hands | — | Vyāsa's disciple 1.54.22 | VOX_00 |
| CH_ASTIKA | आस्तीक | T3 | serene brahmin boy of twelve, shaved head with a small tuft, unafraid eyes, slight build | — | 1.51–53; 18.5 | — |
| CH_GANGA | गंगा | T2 | woman of impossible calm and timeless beauty, river-pale luminous skin with a wet sheen, long black hair always damp, large still eyes | glowing skin, fish tail, crown of lotuses | 1.92; 13.154 | VOX_23 |
| CH_SHANTANU | शंतनु | T2 | tall handsome king, broad noble face, gentle eyes, strong nose, full beard | — | 1.92–1.94 | VOX_22 |
| CH_PRATIPA | प्रतीप | T3 | a tall, heavy-limbed old king with thighs like śāla trunks (1.92.3), a wide calm face, the strong straight nose his son will have, long grey hair and beard | — | 1.92.1–23 | VOX_U58 |
| CH_BRAHMA | ब्रह्मा (पितामह) | T3 | the ageless Grandsire: broad calm face, long still eyes, deep golden-brown skin, a long white beard [DESIGN: the CE gives no look in 1.91] | halo, glow, four heads as a cartoon | 1.91.3–6 | VOX_U56 |
| CH_SATYAVATI | सत्यवती (काली) | T2 | dark-skinned woman of striking beauty, strong cheekbones, long almond eyes, a knowing mouth | fair skin | called "Kālī" 1.54.2, 1.99.21 | VOX_21 |
| CH_DASHARAJA | दाशराज | T3 | hard intelligent fisher-chief, sun-blackened skin, deep-set calculating eyes, grizzled short beard | — | 1.94.47–89 | VOX_U03 |
| CH_MINISTER_OLD | वृद्ध अमात्य | T3 | old courtier with a white beard and downcast eyes | — | 1.94.65 | — |
| CH_CHITRANGADA_KURU | चित्रांगद (कुरु-राजा) | T3 | arrogant young king, handsome, sharp chin, proud eyes | — | 1.95 | — |
| CH_GANDHARVA_CHITRANGADA | चित्रांगद (गंधर्व) | T3 | otherworldly warrior with pale golden skin, long silver-black hair, cold eyes | wings, glow | 1.95 | — |
| CH_AMBA | अंबा | T2 | princess with fierce eyes, strong jaw, wheat skin | — | 1.96; 5.170–193 | VOX_25 |
| CH_AMBIKA | अंबिका | T3 | young princess, tall, dusky skin, blue-black curling hair, red nails, delicate face, frightened eyes | pale or very fair skin as her own colour | 1.96.54; 1.100 | VOX_U66 |
| CH_AMBALIKA | अंबालिका | T3 | younger princess, tall, dusky skin, blue-black curling hair, red nails, soft face | pale or very fair skin as her own colour (she turns pale only from fear, 1.100.15–18) | 1.96.54; 1.100 | VOX_U64 |
| CH_SHALVA | शाल्व | T3 | proud king with a thick moustache and a cruel mouth | — | 1.96; 5.172 | VOX_U05 |
| CH_VICHITRAVIRYA | विचित्रवीर्य | T3 | slender young king, handsome but sickly, hollow cheeks | — | 1.96 | — |
| CH_DASI | दासी (विदुर-माता) | T3 | young maidservant with a calm dignified face, dark skin | — | 1.100.23 | — |
| CH_PANDU | पांडु | T2 | tall king with very pale skin (pāṇḍu, 1.100.17–18); lion-chested, elephant-shouldered, bull-eyed, mighty (1.105.2, 6) | — | 1.100.17–18; 1.105.2, 6 | VOX_U65 |
| CH_DURVASAS | दुर्वासा | T3 | very tall, handsome brāhmaṇa blazing with tapas: honey-tawny (madhupiṅga), bearded, matted hair, a staff; fierce (ugra, ghora) yet sweet-spoken | white hair, an old man | 1.104.4–6; 3.287.4–5 | VOX_U06 |
| CH_SURYA | सूर्य | T2 | a human-shaped blaze: tall man of golden-white light whose features show only at the edges, heat-shimmer around him | cartoon sun-god, chariot of seven horses | 1.104.8–12; 3.4.1; 5.144.1 | VOX_42 |
| CH_RADHA | राधा | T3 | a sūta's wife of rare beauty (rūpeṇāsadṛśī, 3.293.2), childless and longing for a son, warm eyes | — | 1.104.14; 3.293.2 | — |
| CH_ADHIRATHA | अधिरथ | T2 | sturdy charioteer, honest weathered face, big hands | — | 1.104.14–15; 1.127.1–4 | VOX_27 |
| CH_MADRI | माद्री | T2 | fair beautiful young queen of Madra, bright eyes, gentle face | — | 1.105; 1.116 | VOX_28 |
| CH_RISHI_SHATASHRINGA | शतशृंग ऋषि-प्रमुख | T3 | tall serene elder ascetic with a long white beard | — | 1.117 | VOX_U08 |
| CH_DUHSHASANA | दुःशासन | T2 | thick-set coarse-featured man, low brow, wet grin, small hot eyes | — | 2.60.20–27; 8.61 | VOX_16 |
| CH_VIKARNA | विकर्ण | T2 | slender young Kaurava with an earnest, frightened, brave face | — | 2.61.11–24 | VOX_15V |
| CH_YUYUTSU | युयुत्सु | T2 | son of a vaiśya maid: calm, worried, honest face | — | 1.107.35; 1.119.40; 6.41 | VOX_29 |
| CH_KRIPA | कृप | T2 | lean brahmin-warrior with an ascetic's face, long beard (grey, later white) | — | 1.120; bull banner 7.80.14 | VOX_30 |
| CH_KRIPI | कृपी | T3 | thin dignified brahmin woman | — | 1.121 | — |
| CH_ASHVATTHAMA | अश्वत्थामा | T2 | fierce handsome warrior with a natural jewel set in the centre of his forehead (a living gem in the skin), wild eyes | glowing jewel, sci-fi stone | jewel 10.15–16; lion's-tail banner 6.17.21 | VOX_31 |
| CH_EKALAVYA | एकलव्य | T2 | dark-skinned forest youth, matted hair, mud-smeared limbs, open radiant face | — | "kr̥ṣṇaṁ malāvadigdhāṅgaṁ kr̥ṣṇājinadharaṁ jaṭilam" 1.123.18 | VOX_15E |
| CH_DRUPADA | द्रुपद | T2 | proud king with a hawk nose and a grudge in his eyes | — | 1.122; 1.128; 1.154.25 (he grows thin); 1.155.1–3 (wrathful, *amarṣī*; sighing) | VOX_32 |
| CH_DHRISHTADYUMNA | धृष्टद्युम्न | T2 | tall fire-born warrior, flame-coloured and terrible in form (*jvālāvarṇo ghorarūpaḥ*, 1.155.38), like a god (1.155.37); fierce bright eyes, high cheekbones [DESIGN] | — | 1.155.37–40, 49, 51 | VOX_33 |
| CH_DHD_DRIVER | धृष्टद्युम्न का सारथि (नाम CE में नहीं) | T3 | a lean charioteer of about fifty with singed eyebrows and a short grey beard, rein scars on both thumbs, very wide eyes that do not blink [DESIGN: face] | — | 10.10.1–6 | — |
| CH_SHIKHANDI | शिखंडी | T2 | a fine-boned face that holds Ambā's eyes; quiet, exact, never looked at straight by the old men [DESIGN]; born a daughter, a man since Sthūṇa's gift [CE 5.189–193] | — | 5.189–193 | — |
| CH_YAJA | याज | T3 | lean, calm elder brahmarṣi of the Kāśyapa line (*śāmyantau … kāśyapau*, 1.155.7; the elder, 1.155.15) [lean: DESIGN] | — | 1.155.7–8, 15–20, 29–37, 47–48 | VOX_U50 |
| CH_UPAYAJA | उपयाज | T3 | the younger brahmarṣi, of firm vows (*kanīyāṁsam … dhṛtavratam*, 1.155.9), who speaks sweetly (1.155.14) | — | 1.155.7–19, 30–32 | VOX_U51 |
| CH_PRISHATI | पृषती (द्रुपद की रानी) | T3 | Drupada's queen (*rājñi pṛṣati*, 1.155.34), dignified, proud [DESIGN] | — | 1.155.34–35, 47 | VOX_U49 |
| CH_DHAUMYA | धौम्य | T2 | calm family priest, round face, grey beard | — | 1.174; 2.71.20 | VOX_35 |
| CH_ANGARAPARNA | अंगारपर्ण (गंधर्व) | T3 | proud and jealous gandharva king (*mānī cerṣyuḥ*, 1.158.12), Kubera's dear friend; handsome [DESIGN] | — | 1.158.4–55; 1.159; 1.174.2–5 | VOX_U09 |
| CH_KUMBHINASI | कुम्भीनसी | T3 | gandharva wife, pleading eyes [DESIGN] | — | 1.158.31–32 | VOX_U52 |
| CH_BALARAMA | बलराम | T2 | giant man with white-radiant fair skin, huge shoulders, broad face, quick temper | — | "nīlavāsāḥ sitaprabhaḥ" 9.54.42; 1.212.20 | VOX_71 |
| CH_SHALYA | शल्य | T2 | big proud king of Madra, fair, thick moustache, sardonic mouth | — | 1.181; 5.8; golden ploughshare banner 7.80.18 | VOX_36 |
| CH_BRAHMIN_OLD | वृद्ध ब्राह्मण (स्वयंवर) | T3 | anxious old brahmin, white tuft | — | 1.179.4–6 | VOX_U10 |
| CH_BRAHMIN_YOUNG | युवा ब्राह्मण (स्वयंवर) | T3 | eager young brahmin | — | 1.179.9–10 | VOX_U11 |
| CH_NARADA | नारद | T2 | radiant ageless sage, fair skin, white beard, playful knowing eyes | halo | 1.200; 2.5; 2.71.29 | VOX_37 |
| CH_BRAHMIN_ROBBED | लुटा हुआ ब्राह्मण | T3 | wailing old brahmin | — | 1.205 | VOX_U12 |
| CH_ULUPI | उलूपी | T2 | Nāga princess: dusky luminous skin with a faint scale-like sheen at the shoulders, dark wet hair, serpentine grace | snake tail, green skin | 1.206 | VOX_38 |
| CH_KAURAVYA | कौरव्य (नागराज) | T3 | old Nāga king, heavy-lidded eyes | — | 1.206 | — |
| CH_CHITRAVAHANA | चित्रवाहन | T3 | dignified eastern king | — | 1.207 | VOX_U13 |
| CH_CHITRANGADAA | चित्रांगदा | T2 | warrior-princess of Maṇalūra, dark, strong-limbed, frank eyes | — | 1.207; 14.78–82 | — |
| CH_VARGA | वर्गा (अप्सरा) | T3 | apsaras freed from a crocodile's form | — | 1.208–209 | — |
| CH_SUBHADRA | सुभद्रा | T2 | golden-fair young woman with a golden radiance, bright fearless eyes | — | "kanakottamābhā … mūrtimatīva gaurī" 15.32.10 | — |
| CH_ABHIMANYU | अभिमन्यु | T2 | fair sixteen-year-old warrior with his father's long eyes and his uncle Kṛṣṇa's half-smile, fearless | — | 7.33–7.48 | VOX_41 |
| CH_PRATIVINDHYA | प्रतिविंध्य | T2 | Draupadī's eldest son: dark like his mother, Yudhiṣṭhira's calm brow | — | 1.213; 10.8 | — |
| CH_SUTASOMA | सुतसोम | T3 | Bhīma's son by Draupadī: fair, broad, cheerful | — | 1.213; 10.8 | — |
| CH_SHRUTAKARMAN | श्रुतकर्मा | T3 | Arjuna's son by Draupadī: dark, lean, intense | — | 1.213.76; 10.8.55–56 | — |
| CH_SHATANIKA | शतानीक | T3 | Nakula's son: fair, handsome, wavy hair | — | 1.213; 10.8 | — |
| CH_SHRUTASENA | श्रुतसेन (10.8.57 में "श्रुतकीर्ति") | T3 | Sahadeva's son: fair, serious, straight hair | — | 1.213.78; in 10.8.57 the fifth son is called Śrutakīrti (1.90.82 even lists Śrutakīrti as Arjuna's son and Śrutakarman as Sahadeva's — the CE is not consistent; we follow 1.213 for the faces and use the name each passage uses) | — |
| CH_AGNI | अग्नि | T2 | huge tawny-bearded brahmin whose skin shimmers like heat-haze, eyes like embers | flames for hair, red skin | 1.214–216; 17.1 | VOX_43 |
| CH_MAYA | मय (असुर-शिल्पी) | T2 | small wiry asura architect, soot-dark skin, brilliant restless eyes | horns, fangs | 1.219; 2.1–3 | VOX_57 |
| CH_JARASANDHA | जरासंध | T2 | massive king of Magadha, grown great in size and strength (2.17.7), broad-chested and long-armed (2.21.16), the body whole and one (*ekamūrtikṛte*, 2.16.40) [DESIGN: the face] | split body | "jarayā saṁdhito" 2.17.6 | VOX_58 |
| CH_JARA_RAKSHASI | जरा (राक्षसी) | T3 | a rākṣasī who takes any form (2.16.38; 2.17.1); in human form bright as new gold, glowing like the heart of a lotus, like a goddess (2.16.47, 50–51) [DESIGN: the face] | — | 2.16–2.17 | — |
| CH_MAGADHA_PRINCE | सहदेव (जरासंध-पुत्र) | T3 | young prince of Magadha, frightened | — | 2.22 | — |
| CH_SHISHUPALA | शिशुपाल | T2 | handsome arrogant king with a sneering mouth | three eyes or four arms on the adult | 2.37–42 | VOX_59 |
| CH_PRATIKAMIN | प्रातिकामी | T3 | anxious sūta messenger | — | 2.60; 2.67 | VOX_60 |
| CH_PUROCHANA | पुरोचन | T3 | smiling minister-builder with oily charm | — | 1.132–136 | VOX_U46 |
| CH_MINER | खनक | T3 | dirt-caked miner, quick eyes | — | 1.135 | VOX_U17 |
| CH_NISHADI | निषादी | T3 | hungry Niṣāda woman | — | 1.136.7 | — |
| CH_EKACHAKRA_BRAHMIN | एकचक्रा का ब्राह्मण | T3 | a learned brahmin (*vaidya*, 1.146.1), his face distorted with grief (*vikṛtānana*, 1.145.19); later calm, guarding the Pāṇḍavas' secret (1.152.13) | — | 1.145.19–40; 1.148.2–16; 1.149.4–12; 1.152.12–17 | VOX_U18 |
| CH_EKACHAKRA_WIFE | ब्राह्मणी | T3 | steady, self-controlled (*dāntā*, 1.145.31); she has borne children and calls herself old (*vṛddhā*, 1.146.32) | — | 1.146.1–36 | VOX_U19 |
| CH_EKACHAKRA_DAUGHTER | ब्राह्मण-कन्या | T3 | a girl not yet of age (*bālām aprāptavayasam ajātavyañjanākṛtim*, 1.145.34), unwed (1.146.14), the elder sister | — | 1.145.34–37; 1.147.1–19 | VOX_U20 |
| CH_EKACHAKRA_SON | ब्राह्मण का बालक | T3 | a small child (*bāla*, 1.147.20; 1.149.2), wide-eyed (*utphullanayana*), speaking sweetly and unclearly; he picks up a blade of grass (1.147.20–22) | — | 1.147.20–23; 1.149.2 | VOX_U47 |
| CH_GUEST_BRAHMIN | अतिथि ब्राह्मण (एकचक्रा) | T3 | a travelling brāhmaṇa of strict vows (*saṁśitavrata*, 1.153.3), a storyteller of lands, tīrthas, the ways of kings and cities (1.153.6); wiry and sun-browned, bright watchful eyes [DESIGN] | — | 1.153.3–12; tells all of 1.154–1.155 | VOX_U48 |
| CH_HIDIMBA | हिडिंब | T2 | huge misshapen man-eater: tawny eyes, red when enraged, gaping jaws, a huge mouth with eight sharp teeth, rough hair standing up, a body like a mass of clouds | horns, demon wings | "virūparūpaḥ piṅgākṣaḥ karālo" 1.139.2; rough hair 1.139.3; eight teeth 1.139.6; "lohitākṣo … ūrdhvakeśo … meghasaṃghātavarṣmā" 1.140.2 | VOX_52 |
| CH_HIDIMBI | हिडिंबा | T2 | in her assumed human form, the finest: a face like the full moon, fine brows, nose and eyes, a fine hairline, delicate nails and skin; shy, smiling first [her own rākṣasī form the CE does not describe] | fangs in human form | "kṛtvā mānuṣam uttamam" 1.139.17; "samagrendunibhānanam … sukumāranakhatvacam" 1.140.13–14. "Tall and dark" is Kuntī (1.139.20); the dark, full-breasted Hiḍimbā is *1522 | VOX_53 |
| CH_GHATOTKACHA | घटोत्कच | T2 | giant rākṣasa: bald pot-shaped shining head, misshapen fierce eyes, huge mouth, spike-like pointed ears; terrifying but loving | horns, hair | "virūpākṣaṁ mahāvaktraṁ śaṅkukarṇaṁ" 1.143.28; pot-head bald 1.143.34 | VOX_54 |
| CH_BAKA | बक | T3 | huge of body, great of speed, as if splitting the earth as he comes; his brow knit in three furrows; biting his lip (1.151.4); in death like a mountain peak (1.152.9) | red eyes, red beard and hair, a mouth split to the ears, spike ears (*1648) | "mahākāyo mahāvego dārayann iva medinīm" 1.151.4; "adrikūṭasadṛśam" 1.152.9 | VOX_55 |
| CH_KIRMIRA | किर्मीर | T3 | Baka's brother: eyes like coals, arms like tree trunks | — | 3.11–12 | VOX_56 |
| CH_MAITREYA | मैत्रेय | T3 | stern elder sage | — | 3.10–11 | VOX_U21 |
| CH_MARKANDEYA | मार्कंडेय | T3 | an ancient ṛṣi (*ṛṣiḥ purāṇaḥ*), of fierce, abundant splendour (*tīvrasamṛddhatejāḥ*, 3.26.4); old, of many thousands of years (*vṛddhaṁ bahuvarṣasahasriṇam*, 3.180.40) | — | 3.26.4–18; 3.32.10; 3.180.39– | VOX_U55 |
| CH_INDRASENA | इंद्रसेन | T3 | Yudhiṣṭhira's man, who follows by chariot with Draupadī's clothes, nurses and maids (3.24.4) [DESIGN: face] | — | 3.24.4 | VOX_U86 |
| CH_INDRA | इंद्र | T2 | regal powerful god-king, golden-fair skin, curled black beard, calm ancient eyes | thousand eyes on body, glow | 3.38; 3.42; 3.294; 17.3 | VOX_44 |
| CH_SHIVA | शिव | T2 | immense ageless being: as hunter, radiant like a golden tree; revealed, a calm ancient face, ash-pale skin, matted locks piled high | blue skin, glowing third eye, neon | "kairātaṁ veṣam āsthāya kāñcanadrumasaṁnibham" 3.40.2 | VOX_45 |
| CH_UMA | उमा | T3 | goddess in hunter-woman guise, golden, serene | — | "devyā sahomayā … samānavrataveṣayā" 3.40.4 | — |
| CH_YAMA | यम | T3 | dark stern lord with a noose | — | 3.42 | VOX_U41 |
| CH_VARUNA | वरुण | T3 | sea-dark lord with a noose of rope and pearls | — | 3.42 | — |
| CH_KUBERA | कुबेर | T3 | stout golden lord with a heavy necklace | — | 3.42; 3.152.23–24; 3.158–3.159 | VOX_U75 |
| CH_MATALI | मातलि | T2 | Indra's charioteer, lean ageless man, quick eyes | — | 3.43 | VOX_46 |
| CH_SHACI | शची (इंद्राणी) | T3 | Indra's queen, regal and serene [DESIGN] | — | "sahendrāṇyā" 3.42.13 | — |
| CH_CHITRASENA | चित्रसेन (गंधर्व) | T2 | beautiful gandharva king with musician's hands and playful eyes | wings | 3.45; 3.235 | VOX_47 |
| CH_URVASHI | उर्वशी | T3 | apsaras dancer of unearthly grace | — | 3.44.29 | — |
| CH_BRIHADASHVA | बृहदश्व | T3 | gentle storyteller-sage; knows the whole heart of dice (3.78.15) | — | 3.49.29 – 3.78.17 | VOX_U22 |
| CH_LOMASHA | लोमश | T3 | hairy cheerful pilgrim-sage | — | 3.80+ | VOX_U23 |
| CH_AKRITAVRANA | अकृतव्रण | T3 | a straight-backed old fighter turned ascetic, lean and weathered, no scar anywhere on him (his name means "unwounded") [face: DESIGN], clear far-seeing eyes | — | 3.115.3–3.117.15 (Rāma's "heroic follower", 3.115.3; eyewitness of all his deeds, 3.115.7) | VOX_U72 |
| CH_SUBAHU_KUNINDA | सुबाहु, कुणिंद-राज | T3 | the lord of the Kuṇindas in the Himavat: a broad, weathered hill king of about fifty with a kind, creased face [face: DESIGN] | — | 3.141.24–29; 3.174.12–15 | — |
| CH_HANUMAN | हनुमान | T2 | huge old monkey: lightning-tawny fur, broad shoulders, slender waist, short thick neck, red lips, copper-red tongue and mouth, red ears, mobile brows, rounded sharp fangs, face shining like the moon; tail raised like a banner | human face, gada, crown, cartoon | 3.146.59–68; old age 3.147.16 | VOX_49 |
| CH_JATASURA | जटासुर | T3 | rākṣasa disguised as a brahmin, sly smile | — | 3.154 | VOX_U74 |
| CH_VRSHAPARVAN | वृषपर्वा (राजर्षि) | T3 | the royal seer of the Himavat (3.155.18), about seventy: a king's straight back in bark cloth, white beard, a father's hands (3.155.19, 23) [face: DESIGN]. Not the asura Vṛṣaparvan of 1.75 | — | 3.155.17–25; 3.174.6–8 | — |
| CH_ARSHTISHENA | आर्ष्टिषेण (राजर्षि) | T3 | the royal seer below Kubera's peak: thin from fierce tapas, a body that is only a net of veins (3.155.90), eyes that see what is far (3.156.4), a dry half smile [DESIGN] | — | 3.155.89–3.156.31; 3.160.1; 3.173.22 | VOX_U76 |
| CH_MANIMAT | मणिमान | T3 | Kubera's friend, lord of his rākṣasas (3.157.52; 3.158.54): a broad chest, great arms, handsome and vain, almost always a small smile (3.157.53) [face: DESIGN] | — | 3.157.52–68; 3.158.54 | VOX_U77 |
| CH_SATYABHAMA | सत्यभामा | T3 | Kṛṣṇa's beloved queen (3.180.11; 3.222.3), daughter of Satrājit (*sātrājitī*), slender-waisted (3.222.3): a handsome dark woman with a wide laughing mouth and quick, bright eyes [face: DESIGN] | jealous scowl | 3.180.7, 11; 3.222–3.224; 4.8.17; 5.58.4 | VOX_U78 |
| CH_NARAYANA_CHILD | बरगद पर बालक (नारायण) | T3 | a small boy: a face like the full moon, eyes wide as open lotuses (3.186.83), skin the blue of the flax flower, the Śrīvatsa curl on the chest (3.186.86), copper-red soles (3.186.119); the same faint half-smile as CH_KRISHNA [DESIGN] | banyan leaf under him, toe in the mouth, peacock feather, flute, halo, glowing aura | 3.186.82–129; 3.187.1–48 | VOX_13 |
| CH_KRITYA | कृत्या | T3 | a being made by an Atharvan rite, very wondrous, yawning as she rises (3.239.22): a tall ash-grey woman with a calm, sleepy, ageless face and slow heavy eyelids [face: DESIGN] | fangs, blazing hair, claws, tongue out | 3.239.21–26; 3.240.27–28 | VOX_U79 |
| CH_KOTIKASHYA | कोटिकाश्य | T3 | prince Koṭikāśya, son of Suratha (3.249.6): a smooth court face, thin moustache, quick eyes, a pleased mouth [face: DESIGN]; earrings (3.248.17) | — | 3.248.16–3.251.6; 3.255.24–26 | VOX_U84 |
| CH_JIMUTA | जीमूत | T3 | a wrestler famous in the world (4.12.24), huge (4.12.15), like Vṛtra (4.12.19): a head taller than all others, lion's shoulders and neck (4.12.14), shaved head with a short topknot, broken nose, small merry eyes [face: DESIGN] | — | 4.12.15–24 | — |
| CH_DHATREYIKA | धात्रेयिका | T3 | the daughter of Draupadī's nurse, a young maid with a lovely face now muddy and drawn from crying (3.253.9, 15) [features: DESIGN] | — | 3.253.9–21 | VOX_U85 |
| CH_AGASTYA | अगस्त्य | T3 | the best of seers (3.158.52): small, very upright, dark and lean, a short grey beard, a gaze like fire when he is angry (3.158.55) [face: DESIGN] | — | 3.158.52–57; tales of 3.94–3.103 and 3.176–3.178 | — |
| CH_NAHUSHA | नहुष | T3 | the ancestor of the Kurus, son of Āyu, fifth from Soma (3.177.6): a radiant old king, proud on his litter, humble when freed [DESIGN: face] | — | 3.175–178 | VOX_50 |
| CH_JAYADRATHA | जयद्रथ | T2 | handsome vain king of Sindhu, oiled curls, weak chin hidden in a beard | — | 3.248–256; silver boar banner 7.80.20 | VOX_61 |
| CH_DHARMA | धर्म | T2 | as Yakṣa: palm-tree-tall, misshapen-eyed, blazing like fire and sun; revealed: dignified elder, calm stern kind eyes | — | "virūpākṣaṁ mahākāyaṁ yakṣaṁ tālasamucchrayam jvalanārkapratīkāśam" 3.297.20 | VOX_48 |
| CH_BRAHMIN_ARANI | अरणी वाला ब्राह्मण | T3 | worried forest brahmin | — | 3.295 | VOX_U24 |
| CH_VIRATA | विराट | T2 | old king of Matsya: florid, boastful, kind at heart | — | 4.1–4.67; 7.161 | VOX_62 |
| CH_SUDESHNA | सुदेष्णा | T2 | queen of Matsya, handsome, nervous | — | 4.8; 4.14 | VOX_63 |
| CH_KICHAKA | कीचक | T2 | huge perfumed brutal commander, heavy jaw | — | 4.13–4.21 | VOX_64 |
| CH_UTTARA | उत्तर (भूमिंजय) | T2 | boastful teenage prince, soft face | — | 4.34–4.62; 6.43 | VOX_65 |
| CH_UTTARAA | उत्तरा | T2 | golden-fair girl, bright shy eyes | — | "niṣṭaptasuvarṇagaurī" 15.32.14 | VOX_66 |
| CH_SUSHARMAN | सुशर्मा (त्रिगर्त) | T3 | grim Trigarta king | — | 4.29–33; 7.17 | VOX_U25 |
| CH_SATYAKI | सात्यकि (युयुधान) | T2 | fierce Vṛṣṇi warrior, hot-tempered, devoted to Kṛṣṇa | — | 5.3; 7.117–118; 16.4 | VOX_67 |
| CH_KRITAVARMAN | कृतवर्मा | T2 | hard Bhoja-Vṛṣṇi warrior with a cold face | — | 10.8; 16.4 | VOX_68 |
| CH_ULUKA | उलूक | T3 | Śakuni's son, sharp-tongued envoy | — | 5.157–161; killed by Sahadeva 9.27.29 | VOX_U26 |
| CH_PARASHURAMA | परशुराम | T2 | ancient massive warrior-ascetic, white matted hair, fierce eyes, axe | — | 5.176–186; Karṇa's curse 8.29 | VOX_51 |
| CH_STHUNAKARNA | स्थूणाकर्ण (यक्ष) | T3 | kindly forest yakṣa | — | 5.193 | — |
| CH_SANATSUJATA | सनत्सुजात | T3 | eternal boy-sage with an old man's eyes | — | 5.41–45 | VOX_U28 |
| CH_SHANKHA | शंख (विराट-पुत्र) | T3 | tall young Matsya prince | — | 6.45.43–52 (Śveta's duel is App. I No. 4 — NOT CE) | — |
| CH_BHURISHRAVAS | भूरिश्रवा | T2 | dignified elder Kuru warrior, grey beard | — | 7.117–118; sacrificial-post banner 7.80.22 | VOX_69 |
| CH_IRAVAT | इरावान | T3 | laughing young Nāga-born son of Arjuna | — | handsome, strong, full of good qualities 6.86.10; a face bright as lotus and moon 6.86.70 | — |
| CH_ALAMBUSHA | अलंबुष | T3 | rākṣasa warrior in black armour, red eyes | — | 6.86 | — |
| CH_BHAGADATTA | भगदत्त | T2 | ancient king of Prāgjyotiṣa, deeply wrinkled, fierce | eyelids tied with a band (NOT CE) | 7.25–28 | VOX_70 |
| CH_LAKSHMANA_K | लक्ष्मण (दुर्योधन-पुत्र) | T3 | handsome teenage prince, his father's face softened | — | 7.45 | — |
| CH_DAUSHASANI | दौःशासनि | T3 | young brute with his father's face | — | 7.48 | VOX_U45 |
| CH_VRIDDHAKSHATRA | वृद्धक्षत्र | T3 | old king praying with closed eyes | — | 7.121 | VOX_U108 |
| CH_UTTAMAUJAS | उत्तमौजा | T3 | Pāñcāla prince, wheel-guard | — | 10.8 | — |
| CH_YUDHAMANYU | युधामन्यु | T3 | Pāñcāla prince, wheel-guard | — | 10.8 | — |
| CH_CHARVAKA | चार्वाक (राक्षस) | T3 | rākṣasa disguised as a brahmin, shrieking | — | 12.39 | VOX_U30 |
| CH_PARIKSHIT | परीक्षित | T3 | young king of 36, grave face | — | 10.16; 17.1 | — |
| CH_BABHRUVAHANA | बभ्रुवाहन | T3 | young king of Maṇalūra, his mother's dark strong face | — | 14.78–82 | — |
| CH_SAMBA | साम्ब | T3 | handsome mischievous young Yādava | — | 16.2 | — |
| CH_PRADYUMNA | प्रद्युम्न | T3 | Kṛṣṇa's son by Rukmiṇī: tall and dark like his father, long eyes, a quick proud smile [face: DESIGN] | — | 3.17–3.20; 3.118.20; 3.120.11 | — |
| CH_VRISHNI_ELDER | वृष्णियों का मान्य वृद्ध | T3 | a very old, very small Vṛṣṇi nobleman, dark, deep laughter lines, Kṛṣṇa's half-smile without teeth, eyes that miss nothing [DESIGN: face] [the CE gives no name: "the grandfather of Rāma and Janārdana", an honoured old man, 5.1.3; do not name him on screen] | — | 5.1.3 | — |
| CH_RUKMIN | रुक्मी | T3 | king of Bhojakaṭa, a handsome broad man of about fifty with a heavy jaw and a trimmed grey-black beard; he smiles before he speaks and not after [DESIGN: face] | — | son of Bhīṣmaka, pupil of Druma, defeated by Kṛṣṇa 5.155.1–17 | — |
| CH_DRUPADA_PUROHITA | द्रुपद का पुरोहित | T3 | an old, thin, straight-backed brāhmaṇa, brown, white stubble, a sharp chin, eyes that do not ask for leave [DESIGN: face] | — | eminent in family, age and learning 5.6.3; "your words are too sharp; because you are a brāhmaṇa, I think" 5.21.4 | — |
| CH_VISHOKA | विशोक | T3 | Bhīma's charioteer, about fifty: thick wrists, a flat nose broken long ago, small patient eyes, short grey stubble [DESIGN: face] | — | 2.30.30; 6.60.8; 6.73.18–22; 6.91.71 | — |
| CH_CEKITANA | चेकितान | T3 | a Vṛṣṇi warrior of about forty-five, dark, quick, a short beard, a scar through one eyebrow [DESIGN: face] | — | a Vārṣṇeya 6.80.20; fights Kṛpa until both fall senseless 6.80.20–32 | — |
| CH_NILA_ANUPA | नील (अनूप के राजा) | T3 | king of Anūpa, about sixty, very dark and heavy, a loud laugh, a white moustache [DESIGN: face; CE: "like a dark rain-cloud"] | — | Bhīma's dear friend 6.90.27; not the Nīla of Māhiṣmatī of 5.163.4 | — |
| CH_VISHVAMITRA | विश्वामित्र | T3 | fierce old sage | — | 16.2 | VOX_U33 |
| CH_KANVA | कण्व | T3 | grave old sage | — | 16.2 | — |
| CH_JARA_HUNTER | जरा (व्याध) | T3 | lean forest hunter, frightened eyes | — | 16.5.20–21 | — |
| CH_VAJRA | वज्र | T3 | young Yādava prince, Kṛṣṇa's great-grandson | — | 17.1.8–9 | — |
| CH_DEVADUTA | देवदूत | T3 | messenger of the gods, plain grey-robed guide | — | 18.2 | — |
| CH_DARUKA | दारुक | T3 | Kṛṣṇa's charioteer: lean, weathered, quiet, utterly steady hands, short Yādava beard | — | 3.23.20–27; 9.61.38; 9.62.29–30, 9.62.70; 16.4.4; 16.5.1–3 | VOX_U54 |
| CH_DHRISHTAKETU | धृष्टकेतु | T3 | the king of Cedi (*cedipa*, 3.13.2; *cedirāṭ*, 3.23.47), a mighty kṣatriya [DESIGN: face] | — | 3.13.2; 3.23.47 | — |
| CH_KARENUVATI | करेणुवती | T3 | Nakula's wife, a Cedi princess (*caidyāṁ kareṇuvatīṁ nāma*, 1.90.86), Dhṛṣṭaketu's sister (3.23.47) [DESIGN: face] | — | 1.90.86; 3.23.47 | — |
| CH_VASUDEVA | वसुदेव | T3 | Kṛṣṇa's father, Śūra's son (*śūrasuta*, 3.22.13), old (*vṛddhaṁ pitaram*, 3.22.29) | — | 3.22.13–29 | — |
| CH_SHALVA_SAUBHA | शाल्व, सौभपति | T3 | a hard, broad face, a short black beard, eyes that do not blink [DESIGN: face] [Śālva, lord of Saubha (*saubhapati*, 3.17.1), who attacked Dvārakā over Śiśupāla's death (3.15); not the same man as Ambā's Śālva (CH_SHALVA) in the CE's words] | — | 3.15–3.23 | — |
| CH_KALARATRI | कालरात्रि | T3 | the Night of Death seen in dreams: a black-skinned woman, alone, red mouth and red eyes, hair in a single tuft, a faint smile | many arms, protruding tongue, skull garland, blue skin, any weapon but the noose, glow | 10.8.64–67 | — |
| CH_VRISHASENA | वृषसेन | T3 | Karṇa's son, about thirty: his father's height and straight brow, a narrower, quieter mouth, a short black beard [DESIGN: face] | — | 7.15.1–3; 7.80.16–17; his father's darling 7.132.17 | — |
| CH_SUSHENA | सुषेण (कर्ण का पुत्र) | T3 | Karṇa's son, about twenty-seven: the same straight brow as his brothers, his father's large eyes, thick wrists, a round quiet face, a short beard [DESIGN: face] | — | 8.32.40, 46–61; 8.53.10–11 | — |
| CH_SATYASENA | सत्यसेन (कर्ण का पुत्र) | T3 | Karṇa's son, about twenty-four: the same straight brow, lean, quick, a first thin beard, the smile their father has when he gives; a face round and clear like the moon (8.32.50) [the rest DESIGN] | — | 8.32.40, 49–50 (a face like the moon, "good to look at, like a lotus off its stalk") | — |
| CH_PANDYA_KING | पांड्यराज (मलय के स्वामी) | T3 | the king of the far south, about forty-five: tall, long-armed, dark, a face round and bright as the full moon, long coppery eyes, a high nose [CE 8.15.42: the face; the age is DESIGN] | — | 8.15 | — |
| CH_CALF_BRAHMIN | होम की गाय वाला ब्राह्मण (नाम CE में नहीं) | T3 | a poor brāhmaṇa of about sixty: thin, sun-dark, ash on the forehead, a voice that never rises [DESIGN: face] | — | 8.29.31–39 | — |
| CH_SATYAJIT | सत्यजित् | T3 | a Pāñcāla lord of about sixty: broad, grey, short-necked, a quiet heavy face that one does not notice until he does not move [DESIGN: face] | — | 7.16.44; 7.20.4–16 | — |
| CH_SUMITRA | सुमित्र (अभिमन्यु का सारथि) | T3 | a thin charioteer of about fifty, deep lines round the mouth, thumbs scarred by reins, worried eyes [DESIGN: face] | — | 7.35.2–9 | VOX_U106 |
| CH_SATYAKI_DRIVER | दारुक का छोटा भाई (नाम CE में नहीं) | T3 | Dāruka's face ten years younger: lean, weathered, quicker to smile, one small gold ring in the left ear [DESIGN: face] | — | 7.87.53, 59; 7.95.17 | — |
| CH_SHALA | शल | T3 | Bhūriśravas's younger brother: the same long nose and heavy eyelids, clean-shaven, a little stout [DESIGN: face] | — | 7.80.24–25; 7.83.1–11 | — |
| CH_SHRUTAYUDHA | श्रुतायुध | T3 | a king of about forty, son of the river Parṇāśā and Varuṇa: sea-grey eyes, wet-looking dark hair, a proud easy face [DESIGN: face] | — | 7.67.43–58 | — |
| CH_DURJAYA | दुर्जय | T3 | one of the hundred, the joker of the family: Duryodhana's brow, a broken front tooth, laughter lines [DESIGN: face] | — | 7.108.34–39 | — |
| CH_DURMUKHA | दुर्मुख | T3 | one of the hundred: a big square face that looks angry and is not, very gentle eyes [DESIGN: face] | — | 7.109.16–23 | — |
| CH_ANJANAPARVAN | अञ्जनपर्वा | T3 | Ghaṭotkaca's son: a giant boy, dark as a heap of broken collyrium, his father's ears, the first shadow of a tawny beard [CE 7.131.44; the face is DESIGN] | — | 7.131.44–53 | — |
| CH_ALAYUDHA | अलायुध | T3 | a rākṣasa as huge as Ghaṭotkaca, earth-brown, one white eyebrow, a mouth that is always chewing [DESIGN: face] | — | 7.151.1–19; 7.153.1–36 | — |


---

## 2. LOOKS — age + costume (each = one reference sheet unless marked)

| LOOK | CHAR | LOOK NAME | AGE | PARTS | SHEET | USED IN | LOOK DNA (locked) |
|---|---|---|---|---|---|---|---|
| BHS_A | CH_BHISHMA | Devavrata (Gaṅgā dam → vow) | appears 36–45 | P1 | full | P1C01–P1C02 | age 38, black hair in a high topknot, short black beard, bare muscular torso, white cotton lower garment, a white upper cloth over one shoulder, plain gold armlets |
| BHS_B | CH_BHISHMA | Regent | appears 60 | P1 | full | P1C02 | age 60, black hair and beard heavily streaked with grey, topknot, white cotton garments with a plain gold neck-band |
| BHS_F | CH_BHISHMA | Regent, armed (the road from Kāśī) | appears 60 | P1,P2 | full | P1C02, P2C08 | age 60, black hair and beard heavily streaked with grey, white turban, a white quilted cotton cuirass with bronze scales over white cotton, a great composite bow, a full quiver [CE: he goes armoured, 1.96.4; the rest DESIGN] |
| BHS_W | CH_BHISHMA | All in white (the duel with Rāma) | appears 60 | P2 | full | P2C08 | age 60, black hair and beard heavily streaked with grey, white turban, a white coat of mail over white cotton, a white bow, every ornament white [CE 5.179.12–14; the cut is DESIGN] |
| BHS_C | CH_BHISHMA | Pitāmaha (court) | appears 85–90 | P1,P2,P3 | full | P1C02–P1C07, P2C04, P2C06–P2C08, P3C02 | very old but iron-strong, long white hair in a topknot, long white beard, deep lines, clear eyes; all-white cotton and wild-silk garments, white upper cloth, a plain gold ring |
| BAH_A | CH_BAHLIKA | Kuru elder | appears 90 | P1,P2 | single | P1C02–P1C03, P2C07 | white wool and white cotton, a walking staff, an old-fashioned heavy gold torque [DESIGN] |
| BAH_B | CH_BAHLIKA | Armed (the night) | appears 90 | P3 | single | P3C04–P3C05 | white hair and beard, a very old plain coat of iron-grey scales over white wool, the same old-fashioned heavy gold torque lying over the mail, a spear [CE 7.132.11–15: the spear; the rest is DESIGN] |
| SMD_A | CH_SOMADATTA | Kuru elder | appears 75 | P1 | single | P1C02–P1C03 | white-and-maroon silk, gold armlets, a sheathed sword [DESIGN: worn out of habit] |
| SMD_B | CH_SOMADATTA | Armed (the night) | appears 80 | P3 | single | P3C05 | white-grey beard, eyes red from weeping, a dull bronze cuirass over white-and-maroon silk, a great bow [DESIGN; CE 7.131.1–23; 7.132; 7.137.28–33] |
| BHS_D | CH_BHISHMA | Kurukṣetra (war) | appears 85–90 | P2,P3 | full | P2C08, P3C01–P3C03, P3C10 | white turban, white armour of quilted cotton with silvered bronze scales, white upper cloth; white horses; on a silver car a very tall palm-tree banner, silver edged with gold, bearing five gold stars [CE: golden 6.16.41; silver decked with gold 6.44.48, 6.45.25; five stars 6.17.18]; white seashell conch with a copper rim |
| BHS_N | CH_BHISHMA | At night in his house of the camp | appears 85–90 | P3 | full | P3C02 | very old but iron-strong, long white hair loose on the shoulders, long white beard, a plain white cotton lower cloth and a white shawl, no turban, no ornament, no weapon [DESIGN; CE only: his house 6.93.33, his bed 6.64.17] |
| BHS_V | CH_BHISHMA | Virāṭa's plain | appears 85–90 | P2 | full | P2C06 | white beard, golden helmet, golden armour over white cloth, a great bow; a white umbrella over his chariot, a blue banner with a golden palm tree and five stars (4.50.17–20; 4.56.1) |
| BHS_E | CH_BHISHMA | Śaraśayyā | appears 85–90 | P3 | full | P3C03–P3C04, P3C06–P3C07, P3C09 | lying flat, held a forearm above the ground on hundreds of thin upright arrow shafts that stand under him like a bed, no wound visible, armour removed, a white lower cloth grey with dust, long white hair and white beard spread on the chest, serene open eyes [the three arrows under the head belong to the SHOT: only from 6.115.42 on] |
| KRS_A | CH_KRISHNA | Yuvā (Svayaṁvara → Rājasūya) | 20–39 | P1 | full | P1C05–P1C06 | clean-shaven, black curls tied with a narrow yellow cloth band, yellow silk lower garment and yellow upper cloth, simple gold earrings, a garland of wildflowers |
| KRS_B | CH_KRISHNA | Mādhava (forest visits, envoy) | 39–55 | P2,P3 | full | P2C01, P2C03–P2C04, P2C07–P2C08, P3C02–P3C03, P3C05, P3C07–P3C10 | thin moustache, close beard shadow, black curls with one gold pin, royal yellow silk with a dark-blue border, gold armlets, a single pearl string |
| KRS_H | CH_KRISHNA | Vanamālī (the wedding) | ~52 | P2 | full | P2C06 | thin moustache, close beard shadow, black curls with one gold pin, royal yellow silk with a dark-blue border, gold armlets, a long garland of forest flowers down to the knees (4.67.20) |
| KRS_S | CH_KRISHNA | Asleep (Dvārakā) | ~52 | P2 | single | Film 2A | thin moustache, close beard shadow, black curls loose on the pillow, one plain yellow cloth, bare chest and arms, no ornament [CE: only that he sleeps, 5.7.5; the dress is DESIGN] |
| KRS_I | CH_KRISHNA | The inner room | ~52 | P2 | single | Film 2A | thin moustache, close beard shadow, black curls loose, fine yellow silk, sandal paste on the arms, a flower garland, rich gold and pearl ornaments, bare feet [CE 5.58.5, 15; the shapes are DESIGN] |
| KRS_K | CH_KRISHNA | The day in the Kuru hall | ~52 | P2 | full | P2C07–P2C08 | thin moustache, close beard shadow, black curls with one gold pin, plain royal yellow silk, gold armlets, on a thin chain on the breastbone one deep red-gold gem [CE: yellow dress 5.92.52, the Kaustubha 5.92.13; the colour of the gem is DESIGN] |
| KRS_C | CH_KRISHNA | Pārthasārathi (charioteer) | ~53 | P2,P3 | full | P2C08, P3C01–P3C07 | black curls tied back, dust on cheekbones, yellow silk girded tight for driving, light leather-and-bronze cuirass, leather wrist guards, white leather reins, braided whip; Pāñcajanya (white seashell conch) at the belt |
| KRS_D | CH_KRISHNA | Elder Vāsudeva (Mausala) | ~89 | P3 | full | P3C10 | lean and still upright, white hair and short white beard, skin still sapphire-dark, faded yellow silk, simple gold earrings, serene tired eyes |
| KRS_E | CH_KRISHNA | Snātaka (in Girivraja) | ~38 | P1 | full | P1C06 | clean-shaven, garments of bright colours, a garland, polished earrings, arms bright with sandal and aguru, no weapon (2.19.21, 24, 26) [DESIGN beyond that] |
| KRS_F | CH_KRISHNA | Armed (Khāṇḍava) | ~34 | P1 | full | P1C06 | clean-shaven, black curls tied with a narrow yellow cloth band, yellow silk girded tight, simple gold earrings, a garland of wildflowers; in his right hand a thin razor-edged discus with a hub of vajra, a heavy mace at his side (1.216.21–25) |
| KRS_G | CH_KRISHNA | Snātaka on the road east | ~38 | P1 | single | P1C06 | clean-shaven, black curls tied plainly, the fine clean pale garments of a brāhmaṇa snātaka, bare arms, no gold, no weapon (2.18.22–23) [the colour is DESIGN] |
| ARJ_A | CH_ARJUNA | Bālaka | 1–13 | P1,P3 | full | P1C02–P1C03, P3C02 | slim dark boy, hair in a side knot, white cotton lower garment |
| ARJ_B | CH_ARJUNA | Śiṣya (Droṇa's pupil) | 13–19 | P1 | full | P1C03–P1C05 | beardless youth, hair in a high knot with a white band, white cotton lower garment, leather guards on both forearms |
| ARJ_C | CH_ARJUNA | Vipra disguise | 19–20 | P1 | full | P1C05 | wispy young beard, matted locks tied up, black deerskin upper wrap, bark-cloth lower garment [CE 1.144.3: *jaṭā*, bark and skins]; sacred thread [DESIGN] |
| ARJ_D | CH_ARJUNA | Rājakumāra (Indraprastha) | 20–39 | P1 | full | P1C05–P1C07 | short trimmed black beard, hair tied high with a gold-threaded band, white and saffron cotton garments, gold armlets and earrings |
| ARJ_E | CH_ARJUNA | Vanavāsī | 39–51 | P2 | full | P2C01–P2C02, P2C04–P2C06 | beard left to grow, matted locks tied up, black deerskin and bark-cloth garments, no jewellery |
| ARJ_F | CH_ARJUNA | Come back from Indra's world | ~45 | P2 | full | P2C04 | groomed beard, matted locks (3.162.10) bound high under a gold diadem, the kirīṭa (3.161.19), a garland of gold (3.171.4), new bright ornaments (3.161.19), white-and-gold heavenly garments (3.171.6) [cut and colour: DESIGN] |
| ARJ_Y | CH_ARJUNA | Armed by Indra | ~45 | P2 | full | P2C04 | groomed beard, matted locks under the gold diadem (3.165.13); Indra's armour, uncuttable, bright, close as skin (3.165.14; 3.172.5) [DESIGN: fine gold scales], ornaments that match his own beauty (3.165.13), Gāṇḍīva with its new string, two great quivers, a white conch at the hip (3.165.22) |
| ARJ_Z | CH_ARJUNA | Armed in the forest | 50–51 | P2 | full | P2C04–P2C05 | beard, matted locks tied up; bark cloth and deerskin, and over them uncuttable armour worked with bright river-gold [CE 3.233.2] [DESIGN: dark scales with a gold-wire edge, forest dust on it]; a leather arm-guard, two great quivers, Gāṇḍīva |
| ARJ_G | CH_ARJUNA | Bṛhannaḍā | 51–52 | P2 | full | P2C05–P2C06 | in a woman's guise: very long hair, one braid in it and the rest spread loose over the shoulders, large earrings, long conch bangles set with gold, two red garments of a woman (4.2.21–22; 4.10.1–2, 5; 4.36.27), kohl-lined eyes [clean-shaven and the kohl are DESIGN] |
| ARJ_Q | CH_ARJUNA | Bṛhannaḍā in the prince's spare armour | ~52 | P2 | single | P2C06 | very long loose hair with one braid in it, large earrings, long conch bangles set with gold, a woman's two red garments, and over them a costly coat of gilded armour buckled on by somebody else, a little too narrow (4.35.19; 4.36.27) [the gilding and the fit are DESIGN] |
| ARJ_H | CH_ARJUNA | Kirīṭī (war) | ~53 | P2,P3 | full | P2C08, P3C01–P3C04, P3C06 | short beard with first grey at the temples, white cloth tied over the hair under the gold diadem, bronze-scaled armour over quilted cotton, two great quivers, Gāṇḍīva; Devadatta conch |
| ARJ_HW | CH_ARJUNA | The fourteenth day (gold over white) | ~53 | P3 | full | P3C05 | short beard with first grey at the temples, a gold diadem over a white cloth, a fine bright coat of gold scales over spotless white clothes, fine armlets, beautiful earrings, a sword at the side, two great quivers, Gāṇḍīva; Devadatta conch [CE 7.60.13–17; 7.64.17] |
| ARJ_WC | CH_ARJUNA | Without the diadem | ~53 | P3 | full | P3C06–P3C08 | short beard with first grey at the temples, no diadem; the hair bound up tight in one plain white cloth that takes the light like the first sun on a mountain; the same bronze-scaled armour, scarred now, red sandal paste on the arms, two great quivers, Gāṇḍīva [CE 8.66.16–19; 8.63.15] |
| ARJ_NM | CH_ARJUNA | War, the mail laid off | ~53 | P3 | full | P3C02–P3C03, P3C05–P3C06 | short beard with first grey at the temples, a white cloth tied over the hair, no diadem, a sleeveless quilted white tunic, a saffron-edged lower cloth, bare forearms with the two great marks of the bowstring (4.2.21), no weapon [CE 6.103.53; the dress is DESIGN] |
| ARJ_I | CH_ARJUNA | Rāja (Upaplavya / Hastinapura) | 52–70 | P2,P3 | full | P2C06–P2C08, P3C09–P3C10 | trimmed beard with grey at the temples, gold diadem, white wild-silk garments with a gold border, gold armlets |
| ARJ_J | CH_ARJUNA | Vṛddha | ~89 | P3 | full | P3C10 | white beard and hair, lean, slightly stooped, bark-cloth garments |
| ARJ_K | CH_ARJUNA | Snātaka (in Girivraja) | ~38 | P1 | full | P1C06 | garments of bright colours, a garland, polished earrings, arms bright with sandal and aguru and marked by the bowstring, no weapon (2.19.21, 24, 26, 39) [DESIGN beyond that] |
| ARJ_L | CH_ARJUNA | Uttara-yātrī (armed muni) | ~40 | P2 | full | P2C02 | ARJ_E's matted locks and bark cloth, with a coat of mail, a leather arm-guard and iguana-skin finger-guards bound on, a sword, Gāṇḍīva and two inexhaustible great quivers (3.38.11, 15–16, 32) |
| ARJ_M | CH_ARJUNA | Tapasvī (Himavat) | 40–45 | P2,P3 | full | P2C02–P2C04, P3C02 | a garment of kuśa grass, a staff and a deerskin (3.39.21); wasted by his tapas; matted locks gleaming like lightning and lotus from constant bathing (3.39.24) |
| ARJ_N | CH_ARJUNA | Gāṇḍīvadhanvā (Khāṇḍava → the north) | 34–38 | P1 | full | P1C06 | short trimmed black beard, hair tied high with a gold-threaded band, a leather-and-bronze cuirass over white and saffron cotton, a sword at his side, lizard-skin finger-guards; in his hand Gāṇḍīva, a great smooth unscarred bow of many colours; two great quivers on his back (1.216.5–6, 15–19) [the make of the cuirass is DESIGN] |
| ARJ_O | CH_ARJUNA | Raṅgabhūmi (the arena) | 16–17 | P1 | full | P1C03–P1C04 | beardless youth, hair in a high knot with a white band, golden body-armour over white cotton, lizard-skin finger-guards, a full quiver (1.125.8–9) |
| ARJ_R | CH_ARJUNA | The day of the going-out | ~39 | P1,P2 | single | P1C07, P2C01 | short trimmed black beard, hair tied high with a plain cord, no ornament of any kind, a spotted ruru deerskin over the shoulders as his upper garment (2.68.1; 2.70.10–11), a plain white lower cloth [DESIGN] |
| ARJ_S | CH_ARJUNA | The hall, his ornaments staked | ~39 | P1 | single | P1C07 | short trimmed black beard, hair tied high with a plain cord, white and saffron cotton garments, bare ears, bare neck, bare arms, no ornament of any kind (2.58.9) |
| ARJ_T | CH_ARJUNA | The hall, the upper garment thrown off | ~39 | P1 | single | P1C07 | short trimmed black beard, hair tied high with a plain cord, bare chest, only a white-and-saffron lower garment, no ornament of any kind (2.61.39) |
| ARJ_U | CH_ARJUNA | Armed, before Gāṇḍīva | 22–33 | P1 | single | P1C05 | short trimmed black beard, hair tied high with a gold-threaded band, a leather-and-bronze cuirass over white and saffron cotton, a sword at his side, lizard-skin finger-guards, a plain dark horn bow, one quiver (1.205.21; 1.212.5) [the make of the bow and the cuirass is DESIGN] |
| ARJ_V | CH_ARJUNA | Snātaka on the road east | ~38 | P1 | single | P1C06 | short trimmed black beard, hair tied plainly, the fine clean pale garments of a brāhmaṇa snātaka, bare arms marked by the bowstring, no gold, no weapon (2.18.22–23; 2.19.39) [the colour is DESIGN] |
| ARJ_W | CH_ARJUNA | Tīrtha pilgrim (the twelve years) | 22–33 | P1 | single | P1C05 | short trimmed black beard, hair tied high with a plain white band, plain white cotton lower garment and upper cloth, no gold, barefoot [DESIGN: the CE says only that he is consecrated for brahmacarya, 1.205.30] |
| ARJ_X | CH_ARJUNA | On Virāṭa's plain | ~52 | P2 | full | P2C06 | clean-shaven, curly black hair tied up in a white cloth (4.40.24), large earrings, a costly coat of gilded armour a little too narrow (4.35.19; 4.41.6), a woman's two red garments girded tight under it (4.36.27), a gold-worked sword at the side (4.40.4; 4.41.6), bright leather hand-guards (4.40.23), no bangles, Gāṇḍīva in hand [the gilding is DESIGN]; the quivers are tied to the chariot, not to him (4.40.4) |
| ARJ_P | CH_ARJUNA | The third day | ~52 | P2 | full | P2C06 | freshly bathed; curly black hair tied up in a high knot, white at the temples; almost smooth face with three days' shadow of a beard; a thin dark healed line across the brow; plain bright white silk, upper cloth and lower cloth (4.65.1), gold earrings and armlets (4.65.2), a strip of clean white cloth round one palm; no diadem [all but the white cloth and the ornaments is DESIGN] |
| KRN_A | CH_KARNA | Śiśu (newborn) | newborn | P1,P2 | creature | P1C02, P2C05 | newborn boy with living golden armour grown on his chest like fine skin-scales and two small gold earrings whose shine lights his face (1.104.11) — organic, not metal plates |
| KRN_Y | CH_KARNA | Vasuṣeṇa, a youth | 17–21 | P1 | single | P1C02–P1C03 | a lean, tall youth, hair loose to the shoulders; the born golden armour lies on his chest and back like living gold scales (1.104.11), two earrings that light his face; plain white lower cloth, bare feet [the age is DESIGN; the same face as KRN_B, younger] |
| KRN_R | CH_KARNA | The pupil on Mahendra | ~21 | P3 | full | P3C06 | first light beard, long hair tied up in a brāhmaṇa pupil's knot; a black antelope skin tied across the breast and one shoulder, so that of the born golden armour only a thin warm edge is seen at the neck; the two earrings half hidden in loose strands; plain bark-brown lower cloth, bare feet [DESIGN; CE 8.29.4: "in the disguise of a brāhmaṇa I lived with Rāma"; the CE does not say how his teacher did not see the armour] |
| KRN_B | CH_KARNA | Kavacadhārī yuvā (the arena) | ~22 | P1 | full | P1C03–P1C04 | light stubble, hair loose to the shoulders, born-with golden armour covering chest and back like living gold scales that move with breath, two gold earrings whose shine lights his face (1.104.11), plain white lower garment [the garment is DESIGN; crown and ornaments are star *1425, not shown] |
| KRN_C | CH_KARNA | Aṅgarāja (mature, armoured) | 28–57 | P1,P2,P3 | full | P1C06–P1C07, P2C01, P2C04, P3C05 | short beard, hair tied back, the same living golden armour and earrings, crimson-and-gold Aṅga royal garments, gold armlets |
| KRN_N | CH_KARNA | At prayer and asleep | ~57 | P2 | single | P2C05 | short beard, long wavy hair loose on the shoulders, the same born golden armour over chest and back like living gold scales, two gold earrings whose shine lights his face, a plain white lower cloth with a thin crimson border, bare arms, no royal ornament [the cloth is DESIGN; the hour is CE: asleep 3.284.7, in the river at noon 3.293.21] |
| KRN_D | CH_KARNA | Vaikartana (after the cutting) | 57–59 | P2,P3 | full | P2C05–P2C08, P3C01–P3C04, P3C10 | short beard, bare unscarred chest with a faint sunlit radiance, simple white and saffron garments, no armour, bare whole earlobes |
| KRN_U | CH_KARNA | At prayer on the Gaṅgā (after the cutting) | ~58 | P2 | single | P2C08 | short beard, long wavy hair loose and wet, bare unscarred chest with a faint sunlit radiance, a plain white lower cloth wet to the knee, a very wide white upper cloth hanging from the shoulders, bare arms, bare whole earlobes, no ornament [CE: the upper cloth 5.142.29; the rest DESIGN] |
| KRN_E | CH_KARNA | Virāṭa's plain | ~58 | P2,P3 | full | P2C06, P3C09–P3C10 | beard, hair bound under a bronze helmet-band, ordinary bronze-scaled armour, quiver, a great bow; banner of a golden elephant-girth rope |
| KRW_A | CH_KARNA_WIFE | The mother of Vṛṣasena | ~55 | P3 | single | P3C09 | one plain white cotton cloth, thick grey-streaked hair loose, dust on brow and forearms, no ornament [CE 11.21.10–14] |
| KRN_W | CH_KARNA | Vaikartana armed (the war) | ~59 | P3 | full | P3C04–P3C06 | short beard, a polished gold helmet bright as the sun, a bright gold coat of mail set with jewels, its laces and edges clearly visible, over white cloth, plain round earrings of refined gold, a garland of fresh flowers over the mail, two quivers at the back and many more on the car, a great bow; white horses in gold harness, a banner dark as a blue lotus with a golden elephant-girth rope [CE 7.2.23–29; 7.80.12–13; 7.114.4] |
| KRN_S | CH_KARNA | The water of the command | ~59 | P3 | single | P3C06 | short beard, long wavy hair wet and loose on the shoulders, plain round earrings of refined gold, bare unscarred chest with a faint sunlit radiance, nothing on him but one new white linen cloth; dusty unwashed feet on a seat of udumbara wood [CE 8.6.36–43: the seat, the linen on it, the jars; the feet 8.5.76; the cloth is DESIGN] |
| KRN_NM | CH_KARNA | War, the mail laid off | ~59 | P3 | full | P3C06 | short beard, long wavy hair tied back, plain round earrings of refined gold, a sleeveless quilted tunic of undyed cotton over the unscarred chest, a white lower cloth with a thin saffron edge, no weapon, dusty unwashed feet [DESIGN; CE 8.1.4–8: only that he sits awake] |
| KRN_X | CH_KARNA | The last hour | ~59 | P3 | full | P3C06–P3C07 | short beard, long wavy hair fallen loose, no helmet, no earrings, bare whole earlobes, the gold mail gone, white cloth torn and stained, red sandal paste on chest and arms, gold armlets still bright; the great bow in one hand [CE 8.66.32–33; 8.63.15; 8.68.42] |
| KRN_F | CH_KARNA | Aṅgarāja, the first years | 23–28 | P1 | full | P1C05 | light stubble, hair tied back, the same born golden armour over chest and back like living gold scales, two gold earrings whose shine lights his face (1.104.11), crimson-and-gold royal lower garment and upper cloth, gold armlets [the garments are DESIGN] |
| DRP_A | CH_DRAUPADI | Yājñasenī (fire-born) | ~15 | P1 | full | P1C05 | dark-blue curling hair loose, a single unbleached cotton garment, ash on the shoulders, no jewellery [hair 1.155.41–42; the garment is DESIGN] |
| DRP_B | CH_DRAUPADI | Samrājñī (Indraprastha) | 19–37 | P1 | full | P1C05–P1C07 | hair in a heavy coiled braid with flowers, indigo-and-gold wild silk, gold ornaments, gold hair ornament at the parting |
| DRP_C | CH_DRAUPADI | Ekavastrā, dragged into the hall | ~37 | P1 | full | P1C07 | one plain white cotton garment, long dark hair pulled loose and tangled by a hand, no ornaments, red-rimmed furious eyes (2.60.22–28) |
| DRP_D | CH_DRAUPADI | Vanavāsinī | 37–49 | P2 | full | P2C01–P2C06 | long hair unbound, bark-cloth and deerskin garments, one bead string, sun-darkened face, burning eyes |
| DRP_M | CH_DRAUPADI | The day of Jayadratha | 48–49 | P2 | full | P2C04 | long hair unbound, bark-cloth and deerskin garments, one bead string, and over her shoulders an old upper cloth of silk [CE 3.250.1] [DESIGN: faded dawn-red, mended at one edge]; sun-darkened face, burning eyes |
| DRP_E | CH_DRAUPADI | Sairandhrī | 49–50 | P2 | full | P2C05–P2C06 | palace maid: one large black garment, very dirty, her long dark hair gathered to the right side and hidden (4.8.1–2), sandal-paste stains and calluses on the palms, no gold |
| DRP_F | CH_DRAUPADI | Udyoga | 50–51 | P2,P3 | full | P2C06–P2C08, P3C05 | royal again: dark-blue silk with a gold border, gold ornaments, but her long dark hair loose down her back |
| DRP_N | CH_DRAUPADI | The morning of the news | ~51 | P3 | full | P3C08 | dark-blue silk with a gold border put on in haste and creased from the car, long dark hair loose down her back, bare arms, bare ears, dust of the ground on one shoulder, a grey still face with dry burning eyes [CE 10.11.4–9: she trembles like a plantain; her face is like the sun in darkness; the dress is DESIGN] |
| DRP_G | CH_DRAUPADI | Putrahīnā (mourning) | 51–68 | P3 | full | P3C09–P3C10 | white mourning cotton, hair loose and dusted with ash, hollow eyes, no ornaments |
| DRP_H | CH_DRAUPADI | Mahāprasthāna | ~87 | P3 | full | P3C10 | white hair still long, bark-cloth garments, frail but upright |
| DRP_I | CH_DRAUPADI | Śrī (svarga) | ageless | P3 | single | P3C10 | young again and ageless, garlands of lotus and blue water-lily, a radiance made only of sunlight on skin and silk (18.4.7, 18.4.9) |
| DRP_J | CH_DRAUPADI | Ekavastrā, before the dragging | ~37 | P1 | full | P1C07 | one plain white cotton garment tied low, no ornaments, long dark rippling hair loose and combed, a still, calm face (2.60.15, 22, 25) |
| DRP_K | CH_DRAUPADI | The bride (svayaṃvara, weddings) | 18–19 | P1 | full | P1C05 | bathed and adorned, dark-blue curling hair dressed with white flowers, fine white linen with a red border, every ornament of gold (1.176.29; linen 1.191.3) [the border and the flowers are DESIGN] |
| DRP_L | CH_DRAUPADI | The day of the going-out | ~37 | P1,P2 | full | P1C07, P2C01, P2C06 | one plain white cotton garment, wet and marked with blood, long dark hair loose over the shoulders, no ornaments, a tear-wet face (2.70.9; 2.71.18) |
| YUD_A | CH_YUDHISHTHIRA | Bālaka | 3–15 | P1 | full | P1C02–P1C03 | serious golden-fair boy, hair in a knot, white cotton |
| YUD_B | CH_YUDHISHTHIRA | Yuvā | 15–21 | P1 | full | P1C03–P1C05 | first beard, hair tied with a white band, white cotton with a thin gold border |
| YUD_C | CH_YUDHISHTHIRA | Vipra disguise | 21–22 | P1 | full | P1C05 | short beard, matted locks tied up, black deerskin upper wrap, bark-cloth lower garment [CE 1.144.3]; sacred thread [DESIGN] |
| YUD_D | CH_YUDHISHTHIRA | Dharmarāja (Indraprastha) | 22–41 | P1 | full | P1C05–P1C07 | full neat beard, gold diadem, white wild-silk garments with a gold border, a string of pearls, calm hands |
| YUD_E | CH_YUDHISHTHIRA | Vanavāsī | 41–53 | P2 | full | P2C01–P2C06 | beard left to grow, matted hair tied up, black deerskin and bark, no jewellery |
| YUD_P | CH_YUDHISHTHIRA | Tīrthayātrī (the armed pilgrim) | 43–47 | P2 | full | P2C03 | beard left to grow, matted hair tied up; bark cloth and black deerskin, and over them a plain close-fitting scale cuirass; finger-guards of lizard hide [CE 3.143.1], a sword at the belt, a full quiver and a bow on the back [CE 3.91.26–28]; no jewellery |
| YUD_Z | CH_YUDHISHTHIRA | Armed in the forest | 52–53 | P2 | full | P2C04–P2C05 | long beard, matted hair tied up; bark cloth and black deerskin, and over them uncuttable armour worked with bright river-gold [CE 3.253.17: great and fine armour; as in 3.233.2] [DESIGN: dark scales with a gold-wire edge, forest dust on it]; a full quiver, a great bow; no jewellery |
| YUD_F | CH_YUDHISHTHIRA | Kaṅka | 53–54 | P2 | full | P2C05–P2C06 | brahmin dice-companion: hair in a brahmin's knot, white cotton lower garment and upper cloth, sacred thread, golden beryl-like dice wrapped in cloth under his arm |
| YUD_K | CH_YUDHISHTHIRA | Kaṅka in borrowed armour | ~54 | P2 | single | P2C06 | hair in a brahmin's knot, sacred thread, white cotton, and over them a supple borrowed Matsya coat of small bronze scales with a painted leather collar (4.30.24) [DESIGN] |
| YUD_G | CH_YUDHISHTHIRA | Rāja (Upaplavya / Hastinapura) | 54–72 | P2,P3 | full | P2C06–P2C08, P3C09–P3C10 | grey-flecked beard, gold diadem, white silk with a gold border |
| YUD_H | CH_YUDHISHTHIRA | War | ~55 | P2,P3 | full | P2C08, P3C02–P3C07 | grey-flecked beard, bronze-scaled armour, spear, gold diadem |
| YUD_W | CH_YUDHISHTHIRA | The king's morning | ~55 | P3 | single | P3C05 | grey-flecked beard, freshly bathed, yellow sandal paste on the arms and chest, a garland, clean unworn white cloth, gold diadem and all his ornaments [CE 7.58.9–25] |
| YUD_BD | CH_YUDHISHTHIRA | On the golden bed | ~55 | P3 | full | P3C06 | grey-flecked beard, hair undone, head bare, his jewels still on, nothing of iron on him, white cloth, clean bandages on arms, forehead and breast, lying on a bed of gold in his own tent [CE 8.33.28–31; 8.45.70; 8.58.21; 8.69.10; the bandages are DESIGN] |
| YUD_NM | CH_YUDHISHTHIRA | War, the mail laid off | ~55 | P3 | full | P3C02–P3C04, P3C07–P3C08 | grey-flecked beard, hair in a plain knot, no diadem, a plain quilted white cotton tunic with the marks of straps on it, a white lower cloth, a plain belt, bare forearms, plain sandals, no weapon [CE: mail and arms put off, 6.41.7; 6.103.53; the dress is DESIGN] |
| YUD_MN | CH_YUDHISHTHIRA | The mountain with the moon | ~55 | P3 | full | P3C08 | grey-flecked beard, a plain quilted white cotton tunic with the marks of straps and grey dust on it, a white lower cloth, hair in a plain knot, and over the brow, tied with a strip of white cloth, one large clear jewel with a cool light in it [CE 10.16.33–35; the strip is DESIGN] |
| YUD_I | CH_YUDHISHTHIRA | Mahāprasthāna | ~91 | P3 | full | P3C10 | long white beard and hair, bark-cloth garments, walking staff, serene |
| YUD_J | CH_YUDHISHTHIRA | Consecrated for the Rājasūya | ~40 | P1 | full | P1C06 | full neat beard, head bare, a black antelope skin over the shoulders, white linen lower garment, a girdle of muñja grass, no gold [DESIGN from 2.30.43–44 and 2.68.9: the consecrated wear skins] |
| YUD_O | CH_YUDHISHTHIRA | Raṅgabhūmi (the arena) | 18–19 | P1 | single | P1C03–P1C04 | first beard, hair tied with a white band, a bronze-scaled cuirass over white cotton with a thin gold border, tight belt, a full quiver (1.124.21) [the metal is DESIGN] |
| YUD_R | CH_YUDHISHTHIRA | The day of the going-out | ~41 | P1,P2 | single | P1C07, P2C01 | full neat beard, hair in a plain knot, no diadem, no ornament of any kind, a spotted ruru deerskin over the shoulders as his upper garment (2.68.1; 2.70.10–11), a plain white lower cloth [DESIGN] |
| YUD_S | CH_YUDHISHTHIRA | The hall, his ornaments staked | ~41 | P1 | single | P1C07 | full neat beard, hair in a plain knot, white wild-silk garments with a gold border, no diadem, bare ears, bare neck, no ornament of any kind (2.58.9) |
| YUD_T | CH_YUDHISHTHIRA | The hall, the upper garment thrown off | ~41 | P1 | single | P1C07 | full neat beard, hair in a plain knot, bare chest, only a white wild-silk lower garment with a gold border, no diadem, no ornament of any kind (2.61.39) |
| BHM_A | CH_BHIMA | Bālaka | 2–14 | P1 | full | P1C02–P1C03 | boy already as big as a man, golden-fair, laughing, white cotton, mud on the knees |
| BHM_B | CH_BHIMA | Yuvā | 14–20 | P1 | full | P1C03–P1C05 | huge youth, beard coming in, white cotton lower garment, leather belt |
| BHM_C | CH_BHIMA | Vipra disguise | 20–21 | P1 | full | P1C05 | huge, beard, matted locks tied up, black deerskin, bark-cloth lower garment [CE 1.144.3]; sacred thread, a tree-branch staff [DESIGN] |
| BHM_D | CH_BHIMA | Rājakumāra | 21–40 | P1 | full | P1C05–P1C07 | thick curly beard, hair tied back with a red band, red-and-white cotton, gold armlets on huge arms |
| BHM_E | CH_BHIMA | Vanavāsī | 40–52 | P2 | full | P2C01–P2C06 | wild beard and long matted hair, black deerskin and bark |
| BHM_P | CH_BHIMA | Tīrthayātrī (the armed pilgrim) | 42–46 | P2 | full | P2C03 | wild beard and long matted hair; black deerskin and bark, and over them a huge plain scale cuirass; finger-guards of lizard hide [CE 3.143.1], a sword at the belt, a full quiver and a bow on the back [CE 3.91.26–28] |
| BHM_Q | CH_BHIMA | On the quest for the lotus | ~46 | P2 | full | P2C03 | wild beard and long matted hair; black deerskin and bark, and on it gold armlets [CE 3.151.11], a sword girt at the waist [CE 3.151.12], a gold-backed bow and a quiver [CE 3.146.15], and on the back the great gold-dotted mace of Maya, bound with gold plates [CE 3.152.15] |
| BHM_U | CH_BHIMA | The climb to Kubera's peak | ~46 | P2 | full | P2C03 | wild beard and long matted hair with a garland of gold wound round it [CE 3.158.38]; black deerskin and bark, no other ornament; a sword girt at the waist, a gold-backed bow, quivers [CE 3.157.28], and the great gold-dotted mace of Maya [CE 3.157.31] |
| BHM_V | CH_BHIMA | On the peak, wounded | ~46 | P2 | full | P2C03 | exactly as BHM_U: the garland of gold on matted hair, deerskin and bark, sword, gold-backed bow, quivers, the great mace; and the right upper arm pierced by a spear [CE 3.157.62], a line of dried blood to the wrist |
| BHM_Z | CH_BHIMA | Armed in the forest | 51–52 | P2 | full | P2C04–P2C05 | wild beard and long matted hair; bark and black deerskin, and over them a huge uncuttable armour worked with bright river-gold [CE 3.233.2] [DESIGN: dark scales with a gold-wire edge, forest dust on it]; a quiver, a great bow |
| BHM_F | CH_BHIMA | Ballava (cook) | 52–53 | P2 | full | P2C05–P2C06 | palace cook: very dark clothes, soot on the forearms, hair tied in a rag, a churning-stick and a ladle in hand and a bare black sword without a scratch (4.7.1–2) |
| BHM_Y | CH_BHIMA | The third day | ~53 | P2 | full | P2C06 | freshly bathed, no trace of soot; hair and beard combed and oiled; plain bright white silk, upper cloth and lower cloth (4.65.1), heavy gold armlets, gold earrings (4.65.2) |
| BHM_W | CH_BHIMA | "The gandharva" (one night) | ~53 | P2 | single | P2C06 | thick curly hair loose over the face so that only the eyes show, huge bare arms and chest rubbed with earth and ash, one dark cloth tied tight round the hips, no ornament, nothing of a cook on him [CE 4.22.17: he changed his dress; into what is DESIGN] |
| BHM_L | CH_BHIMA | Ballava in borrowed armour | ~53 | P2 | single | P2C06 | hair tied in a rag, soot on the forearms, very dark clothes, and over them a borrowed Matsya coat of broad iron scales too narrow for the shoulders; small gold earrings (4.30.24; 4.32.32) [DESIGN] |
| BHM_G | CH_BHIMA | Rāja | 53–71 | P2,P3 | full | P2C06–P2C08, P3C09–P3C10 | beard, red-and-gold silk, gold armlets |
| BHM_H | CH_BHIMA | War | ~54 | P2,P3 | full | P2C08, P3C02–P3C08 | beard, bronze-scaled armour on a colossal frame, iron mace, golden lion banner [CE 6.45.33; 6.91.70] |
| BHM_NM | CH_BHIMA | War, the mail laid off | ~54 | P3 | full | P3C02–P3C04 | beard, a sleeveless quilted tunic of undyed cotton stretched over a colossal frame, dark lower cloth, a leather belt, bare arms, no weapon [CE 6.103.53; the dress is DESIGN] |
| BHM_I | CH_BHIMA | Mahāprasthāna | ~90 | P3 | full | P3C10 | still huge but slowed, white beard, bark garments |
| BHM_J | CH_BHIMA | Snātaka (in Girivraja) | ~39 | P1 | full | P1C06 | garments of bright colours, a garland, polished earrings, huge arms bright with sandal and aguru, no weapon (2.19.21, 24, 26) [DESIGN beyond that] |
| BHM_K | CH_BHIMA | Snātaka on the road east | ~39 | P1 | single | P1C06 | thick curly beard, hair tied back plainly, the fine clean pale garments of a brāhmaṇa snātaka, huge bare arms, no gold, no weapon (2.18.22–23) [the colour is DESIGN] |
| BHM_N | CH_BHIMA | Armed (the march east) | ~39 | P1 | full | P1C06 | thick curly beard, hair tied back with a red band, a broad leather-and-bronze cuirass over red-and-white cotton, gold armlets on huge arms [DESIGN: the CE does not describe his armour on this march] |
| BHM_O | CH_BHIMA | Raṅgabhūmi (the arena) | 17–18 | P1 | single | P1C03–P1C04 | huge youth, beard coming in, a broad bronze-scaled cuirass over white cotton, a tight leather belt, a full quiver (1.124.21) [the metal is DESIGN] |
| BHM_R | CH_BHIMA | The day of the going-out | ~40 | P1,P2 | single | P1C07, P2C01 | thick curly beard, hair tied back with a plain cord, no ornament of any kind, a spotted ruru deerskin over huge shoulders as his upper garment (2.68.1; 2.70.10–11), a plain red-and-white lower cloth [DESIGN] |
| BHM_S | CH_BHIMA | The hall, his ornaments staked | ~40 | P1 | single | P1C07 | thick curly beard, hair tied back with a plain cord, red-and-white cotton, bare ears, bare neck, huge bare arms without armlets, no ornament of any kind (2.58.9) |
| BHM_T | CH_BHIMA | The hall, the upper garment thrown off | ~40 | P1 | single | P1C07 | thick curly beard, hair tied back with a plain cord, huge bare chest and arms, only a red-and-white lower garment, no ornament of any kind (2.61.39) |
| NAK_A | CH_NAKULA | Bālaka | 0–12 | P1 | full | P1C02–P1C03 | beautiful fair boy, wavy hair, white cotton |
| NAK_B | CH_NAKULA | Yuvā | 12–18 | P1 | full | P1C03–P1C05 | beardless, wavy hair tied loosely, white cotton |
| NAK_C | CH_NAKULA | Vipra disguise | 18–19 | P1 | full | P1C05 | light beard, matted locks tied up, black deerskin, bark-cloth lower garment [CE 1.144.3]; sacred thread [DESIGN] |
| NAK_D | CH_NAKULA | Rājakumāra | 19–38 | P1 | full | P1C05–P1C07 | elegant trimmed beard, blue-and-white silk, gold ornaments |
| NAK_E | CH_NAKULA | Vanavāsī | 38–50 | P2 | full | P2C01–P2C06 | bark and deerskin, hair tied up, beard |
| NAK_P | CH_NAKULA | Tīrthayātrī (the armed pilgrim) | 40–44 | P2 | full | P2C03 | beard, hair tied up; bark and deerskin, and over them a plain light scale cuirass; finger-guards of lizard hide [CE 3.143.1], a sword at the belt, a full quiver and a bow on the back [CE 3.91.26–28] |
| NAK_Z | CH_NAKULA | Armed in the forest | 49–50 | P2 | full | P2C04–P2C05 | beard, hair tied up; bark and deerskin, and over them uncuttable armour worked with bright river-gold [CE 3.233.2] [DESIGN: dark scales with a gold-wire edge, forest dust on it]; a quiver, a bow, a sword at the belt |
| NAK_F | CH_NAKULA | Granthika (horse-master) | 50–51 | P2 | full | P2C05–P2C06 | stable-master's leather apron and cotton wrap, horse-whip, hair tied in a cloth |
| NAK_W | CH_NAKULA | The third day | ~51 | P2 | full | P2C06 | freshly bathed; wavy hair loose to the shoulders, elegant trimmed beard; plain bright white silk, upper cloth and lower cloth (4.65.1), gold earrings, a fine gold chain (4.65.2) |
| NAK_J | CH_NAKULA | Granthika in borrowed armour | ~51 | P2 | single | P2C06 | hair tied in a cloth, a stable-master's leather apron, and over it a supple borrowed Matsya coat of bronze scales (4.30.24) [DESIGN] |
| NAK_G | CH_NAKULA | Rāja | 51–69 | P2,P3 | full | P2C06–P2C08, P3C09–P3C10 | blue-and-gold silk, trimmed beard |
| NAK_H | CH_NAKULA | War | ~52 | P2,P3 | full | P2C08, P3C02, P3C04–P3C08 | bronze armour, sword and shield, bow |
| NAK_NM | CH_NAKULA | War, the mail laid off | ~52 | P3 | full | P3C02–P3C04 | beard, a fine sleeveless quilted white tunic with a green edge, white lower cloth, no weapon [CE 6.103.53; the dress is DESIGN] |
| NAK_I | CH_NAKULA | Mahāprasthāna | ~88 | P3 | full | P3C10 | white hair and beard, still handsome, bark garments |
| NAK_N | CH_NAKULA | Armed (the march west) | ~37 | P1 | full | P1C06 | elegant trimmed beard, a light leather-and-bronze cuirass over blue-and-white silk, a sword at his side [DESIGN: the CE does not describe his armour on this march] |
| NAK_O | CH_NAKULA | Raṅgabhūmi (the arena) | 15–16 | P1 | single | P1C03–P1C04 | beardless, wavy hair tied loosely, a light bronze-scaled cuirass over white cotton, tight belt, a full quiver (1.124.21) [the metal is DESIGN] |
| NAK_R | CH_NAKULA | The day of the going-out | ~38 | P1,P2 | single | P1C07, P2C01 | elegant trimmed beard, wavy hair tied with a plain cord, no ornament of any kind, a spotted ruru deerskin over the shoulders as his upper garment (2.68.1; 2.70.10–11), a plain white lower cloth [DESIGN] |
| NAK_S | CH_NAKULA | The hall, his ornaments staked | ~38 | P1 | single | P1C07 | elegant trimmed beard, blue-and-white silk, bare ears, bare neck, bare arms, no ornament of any kind (2.58.9) |
| NAK_T | CH_NAKULA | The hall, the upper garment thrown off | ~38 | P1 | single | P1C07 | elegant trimmed beard, bare chest, only a blue-and-white silk lower garment, no ornament of any kind (2.61.39) |
| SAH_A | CH_SAHADEVA | Bālaka | 0–12 | P1 | full | P1C02–P1C03 | fair boy with a serious face, straight hair in a knot, white cotton |
| SAH_B | CH_SAHADEVA | Yuvā | 12–18 | P1 | full | P1C03–P1C05 | beardless, tight hair-knot, white cotton |
| SAH_C | CH_SAHADEVA | Vipra disguise | 18–19 | P1 | full | P1C05 | light beard, matted locks tied up, black deerskin, bark-cloth lower garment [CE 1.144.3]; sacred thread [DESIGN] |
| SAH_D | CH_SAHADEVA | Rājakumāra | 19–38 | P1 | full | P1C05–P1C07 | close-cropped beard, white-and-ochre silk, a single gold earring |
| SAH_E | CH_SAHADEVA | Vanavāsī | 38–50 | P2 | full | P2C01–P2C06 | bark and deerskin, tight knot, beard |
| SAH_P | CH_SAHADEVA | Tīrthayātrī (the armed pilgrim) | 40–44 | P2 | full | P2C03 | beard, tight knot; bark and deerskin, and over them a plain light scale cuirass; finger-guards of lizard hide [CE 3.143.1], a sword at the belt, a full quiver and a bow on the back [CE 3.91.26–28] |
| SAH_Z | CH_SAHADEVA | Armed in the forest | 49–50 | P2 | full | P2C04–P2C05 | beard, tight knot; bark and deerskin, and over them uncuttable armour worked with bright river-gold [CE 3.233.2] [DESIGN: dark scales with a gold-wire edge, forest dust on it]; a quiver, a bow, a sword at the belt |
| SAH_F | CH_SAHADEVA | Tantipāla (cowherd) | 50–51 | P2 | full | P2C05–P2C06 | a cowherd's coarse wrap, dyed red (4.18.27), staff, rope coil on the shoulder |
| SAH_W | CH_SAHADEVA | The third day | ~51 | P2 | full | P2C06 | freshly bathed; tight knot of hair, close beard; plain bright white silk, upper cloth and lower cloth (4.65.1), one gold earring, plain gold armlets (4.65.2) |
| SAH_J | CH_SAHADEVA | Tantipāla in borrowed armour | ~51 | P2 | single | P2C06 | a cowherd's coarse red wrap, a rope coil on the shoulder, and over them a supple borrowed Matsya coat of bronze scales (4.18.27; 4.30.24) [DESIGN] |
| SAH_G | CH_SAHADEVA | Rāja | 51–69 | P2,P3 | full | P2C06–P2C08, P3C09–P3C10 | white-and-ochre silk, close beard |
| SAH_H | CH_SAHADEVA | War | ~52 | P2,P3 | full | P2C08, P3C02, P3C04–P3C08 | bronze armour, sword, bow |
| SAH_NM | CH_SAHADEVA | War, the mail laid off | ~52 | P3 | full | P3C02–P3C04 | close beard, a plain sleeveless quilted white tunic with a dark edge, white lower cloth, no weapon [CE 6.103.53; the dress is DESIGN] |
| SAH_I | CH_SAHADEVA | Mahāprasthāna | ~88 | P3 | full | P3C10 | white hair, bark garments |
| SAH_N | CH_SAHADEVA | Armed (the march south) | ~37 | P1 | full | P1C06 | close-cropped beard, a light leather-and-bronze cuirass over white-and-ochre silk, a sword at his side [DESIGN: the CE does not describe his armour on this march] |
| SAH_O | CH_SAHADEVA | Raṅgabhūmi (the arena) | 15–16 | P1 | single | P1C03–P1C04 | beardless, tight hair-knot, a light bronze-scaled cuirass over white cotton, tight belt, a full quiver (1.124.21) [the metal is DESIGN] |
| SAH_R | CH_SAHADEVA | The day of the going-out | ~38 | P1,P2 | single | P1C07, P2C01 | close-cropped beard, tight hair-knot, no ornament of any kind, a spotted ruru deerskin over the shoulders as his upper garment (2.68.1; 2.70.10–11), a plain white lower cloth [DESIGN] |
| SAH_S | CH_SAHADEVA | The hall, his ornaments staked | ~38 | P1 | single | P1C07 | close-cropped beard, white-and-ochre silk, bare ears, bare neck, no ornament of any kind (2.58.9) |
| SAH_T | CH_SAHADEVA | The hall, the upper garment thrown off | ~38 | P1 | single | P1C07 | close-cropped beard, bare chest, only a white-and-ochre silk lower garment, no ornament of any kind (2.61.39) |
| DUR_A | CH_DURYODHANA | Bālaka | 0–14 | P1 | full | P1C02–P1C03 | sturdy watchful boy, black hair, fine cotton with gold edges, varied gold ornaments (1.117.15; added 20 Dec) |
| DUR_B | CH_DURYODHANA | Yuvā | 14–20 | P1 | full | P1C03–P1C04 | beard coming in, red-and-black silk, gold armlets |
| DUR_C | CH_DURYODHANA | Yuvarāja (Sabhā era) | 21–40 | P1,P2 | full | P1C05–P1C07, P2C01 | thick moustache and short beard, jewelled diadem, crimson-and-black silk, heavy gold ornaments |
| DUR_D | CH_DURYODHANA | Rājā (forest years, Udyoga) | 51–53 | P2,P3 | full | P2C04–P2C08, P3C10 | moustache with grey, jewelled diadem, black-and-gold silk, a gold elephant ornament on the armlet |
| DUR_Z | CH_DURYODHANA | Armed at the lake | ~51 | P2 | single | P2C04 | moustache with grey, jewelled diadem; a gold-washed scale cuirass buckled over black-and-gold silk [CE 3.230.4: all armoured; the shape is DESIGN], a full quiver, a great bow |
| DUR_V | CH_DURYODHANA | On Virāṭa's plain | ~53 | P2 | single | P2C06 | moustache with grey, a jewelled crown, a full coat of golden armour over black-and-gold silk (4.50.11; 4.61.27) |
| DUR_K | CH_DURYODHANA | On the kuśa grass | ~51 | P2 | single | P2C04 | moustache with grey, hair loose, no diadem, no ornament; a rough skirt and shoulder-cloth of kuśa fibre and bark [CE 3.239.17], bare feet, lips closed |
| DUR_E | CH_DURYODHANA | War | ~54 | P2,P3 | full | P2C08, P3C01–P3C07, P3C09–P3C10 | bronze-scaled armour, huge iron mace on the shoulder, jewelled elephant banner with hundreds of bells |
| DUR_L | CH_DURYODHANA | Out of the lake | ~54 | P3 | full | P3C07 | moustache with grey, hair loose and dripping, bare chest and arms marked with thin red lines, one wet black cloth girded high, no ornament; on his shoulder a heavy mace of dark mountain-iron with gold rings; three upright lines on the brow [CE 9.31.35–50: the mace, the brow, blood and water; "his mail laid off", 31.50; the black cloth is DESIGN] |
| DUR_G | CH_DURYODHANA | In his enemy's gold | ~54 | P3 | full | P3C07 | moustache with grey, wet hair tied up tight under a fine helmet worked with gold, a bright many-patterned coat of gold mail a hand too narrow for him, one black cloth, the mace of dark mountain-iron with gold rings; "like the golden king of mountains" [CE 9.31.52–55; 9.54.15; the narrow fit is DESIGN] |
| DUR_X | CH_DURYODHANA | In the dust | ~54 | P3 | full | P3C07–P3C08 | moustache with grey, grey with dust all over, long hair fallen loose, the coat of gold mail dull and dented, a dark cloth over the legs, low on the ground, both arms under him; brows knitted, wet eyes; the mace beside him [CE 9.60.24–25; 9.63.4–6; 9.64.4–8; the cloth over the legs is DESIGN: the wound is not shown] |
| DUR_M | CH_DURYODHANA | War, the tied mail | ~54 | P3 | full | P3C05 | moustache with grey, jewelled diadem, a shining golden coat of mail, close as a skin and without any joint, tied on the breastbone with one white hand-spun cord in a small knot, black silk under it, huge iron mace, jewelled elephant banner with hundreds of bells [CE 7.69.35–40; the cord's colour and place are DESIGN] |
| DUR_NM | CH_DURYODHANA | War, the mail laid off | ~54 | P3 | full | P3C02–P3C07 | moustache with grey, hair loose from the helmet, no diadem, a quilted black tunic edged with gold, dark lower cloth, no weapon [DESIGN; CE only: he goes to Bhīṣma at night, 6.61.25; blood on his limbs, 6.76.3; the kings come without mail, 6.115.27] |
| DUR_N | CH_DURYODHANA | The ride of golden lamps | ~54 | P3 | single | P3C02 | moustache with grey, a bound crown, gold armlets, gold ornaments on the hands, costly sandal paste the colour of bhāṇḍī flowers and of refined gold on chest and arms, a spotless fine cloth without one grain of dust, no weapon [CE 6.93.20–22; the cut is DESIGN] |
| DUR_F | CH_DURYODHANA | In the clothes given at Indraprastha | ~39 | P1 | single | P1C06 | thick moustache and short beard, wet hair, no diadem, plain fine white garments that are not his own, his jaw set (2.43.6) [the colour is DESIGN] |
| DUR_O | CH_DURYODHANA | Raṅgabhūmi (the arena) | 17–18 | P1 | single | P1C03–P1C04 | beard coming in, a black-and-gold scaled cuirass over red silk, gold armlets, tight belt, a full quiver (1.124.21) [the metal is DESIGN] |
| KUN_A | CH_KUNTI | Kanyā | ~15 | P1,P2 | full | P1C02, P2C05 | slender girl, hair in a long braid, plain palace cotton |
| KUN_B | CH_KUNTI | Rānī | 16–18 | P1 | full | P1C02 | queen in red-and-gold cotton, gold ornaments, hair in a coiled braid |
| KUN_C | CH_KUNTI | Vidhavā | 33–60 | P1 | full | P1C02–P1C06 | widow's plain white cotton, no ornaments, hair pulled back |
| KBJ_A | CH_KUNTIBHOJA | Bhoja king | ~50 | P1,P2 | single | P1C02, P2C05 | saffron cotton and white silk, a gold diadem, garland; no arms, he receives guests [DESIGN] |
| KDH_A | CH_KUNTI_DHATRI | At the river, midnight | ~60 | P1,P2 | single | P1C02, P2C05 | dark plain cotton, a shawl over her head, no ornaments; only ever seen in the dark in 1A (the full scene is in 1B, VA-32-06) [DESIGN] |
| KUN_D | CH_KUNTI | Rājamātā | 60–89 | P1,P2,P3 | full | P1C07, P2C05–P2C08, P3C09–P3C10 | grey streaks, plain white widow's cotton, a fine shawl, upright |
| KUN_E | CH_KUNTI | Vanavāsinī | 89–92 | P3 | full | P3C10 | white hair, bark cloth, frail, luminous calm |
| KUN_F | CH_KUNTI | In the hills with Pāṇḍu | 18–33 | P1 | full | P1C02 | a hermit's wife: bark cloth and a deerskin wrap, hair in a plain coil, no ornaments, sun-browned [the CE gives bark and skins to Pāṇḍu, 1.110.30–31, and says the queens' ornaments were given away, 1.110.36; the wives' dress is DESIGN] |
| KUN_G | CH_KUNTI | Disguised as an ascetic | 40–41 | P1 | full | P1C05 | hair matted and tied up, bark-cloth garment and a black deerskin upper wrap, no ornaments (1.144.3) |
| DHR_A | CH_DHRITARASHTRA | Yuvā | 14–26 | P1 | full | P1C02 | huge young prince, black beard, white-and-gold silk, unseeing eyes |
| DHR_B | CH_DHRITARASHTRA | Rājā | 37–70 | P1,P2 | full | P1C02–P1C07, P2C01, P2C03 | greying beard, gold diadem, heavy gold ornaments, crimson silk |
| DHR_C | CH_DHRITARASHTRA | Vṛddha | 75–93 | P2,P3 | full | P2C04, P2C07–P2C08, P3C01–P3C10 | white beard, gaunt but still huge, plain white silk, unseeing eyes |
| DHR_D | CH_DHRITARASHTRA | In the forest | 93–96 | P3 | full | P3C10 | white beard, gaunt but still huge, bark cloth and a deerskin, unseeing eyes |
| GAN_A | CH_GANDHARI | Vadhū | ~16 | P1 | full | P1C02 | bride in Gandhāra wool-and-silk, silver ornaments, the folded dark blindfold just tied |
| GAN_B | CH_GANDHARI | Rājñī | 17–73 | P1,P2,P3 | full | P1C02–P1C04, P1C06–P1C07, P2C07, P3C04, P3C06–P3C07 | dark wine-red silk, gold ornaments, the folded dark blindfold |
| SBL_A | CH_SUBALA | King of Gāndhāra | ~55 | P1 | single | P1C02 | thick Gandhāra wool robe over silk, silver-and-lapis ornaments, a plain gold diadem [DESIGN] |
| GAN_C | CH_GANDHARI | Mother of the dead | 73–91 | P3 | full | P3C09–P3C10 | plain white mourning cotton with no ornaments, the folded dark blindfold, faded with age, grey hair [she is never a widow: she dies together with Dhṛtarāṣṭra in the forest fire] |
| DSL_W | CH_DUHSHALA | The widow of Sindhu | ~54 | P3 | single | P3C09 | one plain white cotton cloth like all the others, grey hair come loose, no ornament, the marks of heavy ankle rings on both feet, eyes on the ground [CE 11.22.14–16] |
| LKW_A | CH_LAKSHMANA_MOTHER | Between husband and son | ~45 | P3 | single | P3C09 | one plain white cotton cloth, long black hair loose to the knees, no ornament, both hands stained to the wrist, dry eyes [CE 11.17.23–29] |
| VKW_A | CH_VIKARNA_WIFE | She waves her cloth | ~20 | P3 | single | P3C09 | one plain white cotton cloth, its loose end torn and held in the fist like a flag, short hair fallen over the face [CE 11.19.4; the cloth is DESIGN] |
| BMO_A | CH_BHURI_MOTHER | "Luckily you do not see this" | ~80 | P3 | single | P3C09 | an old widow's plain white cotton, shawl over the head, thin silver hair, dry folded hands [CE 11.24.3–10] |
| SHK_A | CH_SHAKUNI | Yuvā | ~18 | P1 | full | P1C02 | Gandhāra wool cloak over a silk tunic, silver earrings, clean-shaven |
| SHK_B | CH_SHAKUNI | Saubala | 43–75 | P1,P2,P3 | full | P1C05–P1C07, P2C01, P2C04, P2C06–P2C08, P3C02, P3C04–P3C07, P3C10 | grey pointed beard, dark wool shawl over black silk, silver rings, dice pouch at the belt |
| VID_A | CH_VIDURA | Yuvā | 12–24 | P1 | full | P1C02 | plain white cotton, short beard, a minister's simple shawl |
| VID_B | CH_VIDURA | Kṣattā (minister) | 35–91 | P1,P2,P3 | full | P1C02–P1C07, P2C01, P2C07–P2C08, P3C04–P3C07 | greying beard, plain white cotton, brown shawl |
| DVK_A | CH_DEVAKA_DAUGHTER | Vadhū | ~19 | P1 | single | P1C02 | plain red-bordered white cotton, a few gold ornaments, flowers in the braid [DESIGN: Vidura's house is simple] |
| VID_C | CH_VIDURA | Mahātmā (forest) | ~92 | P3 | full | P3C10 | skeleton-thin, matted white hair, a pebble in his mouth, smeared with forest dust, leaning on a tree, a strip of bark cloth [the CE says *digvāsā*, 15.33.17; framed with restraint] |
| DRO_A | CH_DRONA | Young (flashback) | ~16 | P1 | single | P1C03 | dark young brahmacārin with matted hair (*jaṭila*, 1.122.25), āśrama cotton, sacred thread [changed 21 Dec: CE words; the age is DESIGN] |
| DRO_B | CH_DRONA | Poor brahmin | 39–45 | P1 | full | P1C03 | dark, poor (*dhanacyuta*, 1.122.3), threadbare white cloth, sacred thread [changed 21 Dec to CE words] |
| DRO_C | CH_DRONA | Ācārya | 45–85 | P1,P2,P3 | full | P1C03–P1C07, P2C04, P2C06–P2C08, P3C03–P3C05, P3C08 | white hair and white beard, white cotton, white sacred thread (1.124.17), dark skin, a deerskin over the shoulder [skin and deerskin are DESIGN] |
| DRO_D | CH_DRONA | War (85) | 84–85 | P2,P3 | full | P2C06, P2C08, P3C01–P3C05, P3C10 | grey-white hair down to the ears, dark skin, armour over white cotton; banner of a golden altar with a black deerskin; red horses |
| DRO_W | CH_DRONA | War, all in white | ~85 | P3 | full | P3C05 | grey-white hair down to the ears under a white turban, dark skin, a white coat of polished scales thinly edged with gold over white clothes, a bow; red horses; banner of a golden altar with a black deerskin [CE 7.63.29–30; 7.138.16; the gold edge is DESIGN] |
| DRO_E | CH_DRONA | Raṅgabhūmi (the arena) | ~48 | P1 | full | P1C03–P1C04 | white hair and white beard, white garments, white sacred thread, white garlands, white sandal paste (1.124.17); dark skin [the skin is DESIGN] |
| VYA_A | CH_VYASA | Niyoga | appears 40 | P1 | full | P1C02 | matted tawny hair piled high, rough tawny beard, bark-cloth lower garment, dark skin (kṛṣṇa, 1.99.14; 1.100.5) |
| VYA_B | CH_VYASA | Maharṣi | appears ageless | P1,P2,P3 | full | P1C01–P1C03, P1C05–P1C06, P2C01–P2C04, P2C07–P2C08, P3C05, P3C07–P3C10 | tawny matted locks streaked with white, long tawny-white beard, bark cloth and black deerskin, wooden water-pot, barefoot |
| MRK_A | CH_MARKANDEYA | — | ancient | P2 | full | P2C01, P2C04–P2C05 | a very old ṛṣi of great splendour (3.26.4; 3.180.40); white matted hair and beard, bark cloth, a staff [DESIGN] |
| SNJ_A | CH_SANJAYA | Sūta (court) | 51–65 | P1,P2 | full | P1C07, P2C01, P2C03, P2C07–P2C08 | white cotton, upper cloth, small plain gold earrings (5.46.14), no weapon |
| SNJ_B | CH_SANJAYA | Divya-dṛṣṭi narrator | 65–83 | P3 | full | P3C01–P3C06, P3C09–P3C10 | same garments, battlefield dust on face and shoulders, eyes that have seen too much |
| SNJ_W | CH_SANJAYA | The day he fought | ~65 | P3 | single | P3C07 | an old mail-coat a size too large over white cotton, small plain gold earrings, a sword held like a man who has never held one, dust on face and shoulders [CE 9.24.46–51: he fights beside Kṛpa's men and is taken; the coat is DESIGN] |
| SNJ_X | CH_SANJAYA | Set free | ~65 | P3 | single | P3C07–P3C08 | white cotton torn and spotted with red, small plain gold earrings, nothing of iron on him, a rope mark on both wrists, dust, eyes that have seen too much [CE 9.28.39; the rope mark is DESIGN] |
| JAN_A | CH_JANAMEJAYA | Dīkṣita | ~25 | P1,P2,P3 | full | P1C01, P2C06–P2C07, P3C10 | black antelope-skin upper wrap, plain white lower cloth, sacred thread, ash on the forehead |
| VAI_A | CH_VAISHAMPAYANA | Kathāvācaka | ~58 | P1,P2,P3 | full | P1C01, P2C07–P2C08, P3C10 | plain ochre cotton, sacred thread, a string of dark wooden beads, clay ladle |
| AST_A | CH_ASTIKA | Bāla-muni | ~12 | P3 | single | P3C10 | white cotton, sacred thread, small staff |
| GNG_A | CH_GANGA | Devī | ageless | P1,P2,P3 | full | P1C01, P2C08, P3C09 | wet unbleached silk, river-pearl ornaments, water dripping, never fully dry |
| SHN_A | CH_SHANTANU | Rājā | 28–36 | P1 | full | P1C01 | black beard, gold diadem, white-and-red silk |
| SHN_B | CH_SHANTANU | Vṛddha rājā | 72–85 | P1 | full | P1C01–P1C02 | grey hair and beard, still a vigorous hunter, faded royal cotton, gold armlet |
| SHN_Y | CH_SHANTANU | Yauvanastha (before his crown) | ~20 | P1 | single | P1C01 | short black beard just grown, plain white cotton, bare head [*yauvanastha*, 1.92.20; the age is DESIGN] |
| MHB_A | CH_SHANTANU | Mahābhiṣa, his former life in heaven | ~40 | P1 | single | P1C01 | Śaṃtanu's own face, clean and fearless; white heavenly silk, a king's gold diadem, a garland (1.91.1–7; the same king is born as Śaṃtanu, 1.92.18) [the dress is DESIGN] |
| PRT_A | CH_PRATIPA | Rājarṣi at japa | ~70 | P1 | single | P1C01 | plain white cotton on a spread deerskin, no ornaments [DESIGN] |
| BRM_A | CH_BRAHMA | Pitāmaha | ageless | P1,P2,P3 | single | P1C01, P2C04, P3C06 | white cloth and a deerskin over one shoulder, on a broad plain seat of pale stone [DESIGN] |
| SVT_A | CH_SATYAVATI | Dāśeyī (ferry-girl) | ~18 | P1 | full | P1C01, P1C03 | thick braid, coarse indigo cotton tied for work, shell bangles, wet ankles, a punting pole |
| SVT_B | CH_SATYAVATI | Rājamātā | 25–55 | P1 | full | P1C02 | white-and-gold royal silk, gold ornaments, coiled braid, hard grief in the eyes |
| SVT_C | CH_SATYAVATI | Vanagāminī | ~89 | P1 | full | P1C02–P1C03 | white hair, plain white widow's cotton, walking staff |
| DAS_A | CH_DASHARAJA | — | ~55 | P1 | single | P1C01 | coarse brown cotton, shell-and-bone necklace, fish-oil sheen on the forearms |
| MIN_A | CH_MINISTER_OLD | — | ~70 | P1 | single | P1C01 | white court cotton, staff of office |
| CKR_A | CH_CHITRANGADA_KURU | — | ~19 | P1 | single | P1C02 | gold diadem, red silk, a richly worked bow and bright arrows (1.95.10) |
| GCH_A | CH_GANDHARVA_CHITRANGADA | — | ageless | P1 | single | P1C02 | pale misty garments, curved sword |
| AMB_A | CH_AMBA | Kāśī princess | ~17 | P1,P2 | full | P1C02, P2C08 | red-and-gold bridal silk, gold ornaments, jasmine in the braid |
| AMB_B | CH_AMBA | Tapasvinī | 18–30 | P2 | full | P2C08 | emaciated, matted hair, bark cloth, ash, burning eyes |
| AMK_A | CH_AMBIKA | The bride | ~16 | P1,P2 | group:GRP_KASHI | P1C02, P2C08 | a princess and a bride: red-and-gold silk, gold ornaments, flowers in dark curling hair, red nails (1.96.54) [the dress is DESIGN] |
| AMK_B | CH_AMBIKA | Rājamātā | ~61 | P1 | single | P1C03 | an old queen: dusky skin (1.96.54), white widow's silk, grey in the braid, no ornaments [DESIGN; she says "so be it" and goes to the forest, 1.119.11] |
| AMK_C | CH_AMBIKA | The young widow (niyoga) | ~23 | P1 | group:GRP_KASHI | P1C02 | a young widow: white unbleached silk, no ornaments, dark curling hair drawn back [DESIGN] |
| AML_A | CH_AMBALIKA | The bride | ~15 | P1,P2 | group:GRP_KASHI | P1C02, P2C08 | a princess and a bride: red-and-gold silk, gold ornaments, flowers in dark curling hair, red nails (1.96.54) [the dress is DESIGN] |
| AML_B | CH_AMBALIKA | Kausalyā, Rājamātā | 43–60 | P1 | single | P1C02–P1C03 | an old queen: white widow's silk, grey in the braid, no ornaments [DESIGN; named Kausalyā at Pāṇḍu's funeral, 1.117.14; 1.118.23] |
| AML_C | CH_AMBALIKA | The young widow (niyoga) | 22–23 | P1 | group:GRP_KASHI | P1C02 | a young widow: white unbleached silk, no ornaments, dark curling hair in a plain braid [DESIGN] |
| SLV_A | CH_SHALVA | — | ~30 | P1,P2 | single | P1C02, P2C08 | bronze armour, red cloak |
| VCV_A | CH_VICHITRAVIRYA | The young king | 16–23 | P1 | single | P1C02 | fine white silk, gold diadem |
| VCV_B | CH_VICHITRAVIRYA | The sick king | ~23 | P1 | single | P1C02 | hollow-cheeked and pale, no diadem, hair loose on the pillow, plain white cotton, a white linen cloth in his hand (*yakṣman*, 1.96.57) [DESIGN beyond the illness] |
| VCV_Y | CH_VICHITRAVIRYA | Bālarāja (at his crowning) | ~10 | P1 | single | P1C02 | a boy not yet grown (*bālam aprāptayauvanam*, 1.95.12): slender, large eyes, a full-size gold diadem a little too big for him, white silk [the age and dress are DESIGN; the same face as VCV_A] |
| DSI_A | CH_DASI | — | ~20 | P1 | single | P1C02 | Ambikā's jewels over a plain cotton garment |
| PAN_A | CH_PANDU | Rājā | 13–21 | P1 | full | P1C02 | gold diadem, white silk, gold armlets and earrings |
| PAN_B | CH_PANDU | Vanavāsī | 21–36 | P1 | full | P1C02 | lean from tapas (*kṛśa*), matted hair, bark cloth and a hide (1.110.30–31), no crown and no ornaments, a beard [the beard is DESIGN; no bow: Pāṇḍu armed at Śataśṛṅga is star *1209–*1210] |
| PAN_C | CH_PANDU | Armed (conquest, hunt) | 20–21 | P1 | full | P1C02 | a many-coloured coat of mail over white silk, gold diadem, a sword at his side, bow and arrows (1.106.10) |
| DVS_A | CH_DURVASAS | — | ageless | P1,P2 | single | P1C02, P2C05 | bark cloth, beard and matted hair, staff (3.287.4) |
| SUR_A | CH_SURYA | — | ageless | P1,P2 | vfx | P1C02, P2C01, P2C08 | golden-white radiance, gold ornaments glimpsed inside the light |
| SUR_B | CH_SURYA | The brāhmaṇa in the dream | ageless | P2 | single | P2C05 | a tall, handsome brāhmaṇa in plain white cloth (3.284.8–9), a strong light behind him so that his features show only at the edges; once, when the light falls on his face, it is Karṇa's own brow, jaw and eyes, very old [the likeness is DESIGN from 3.292.5 and 3.294.32] |
| SUR_C | CH_SURYA | As divine sight shows him | ageless | P2 | single | P2C05 | a great-armed man of honey-tawny light, conch-like neck, crown and armlets, as if laughing (3.290.8); the same golden armour and the same two earrings as the newborn Karṇa (3.290.5) |
| RDH_A | CH_RADHA | — | ~25 | P1,P2 | single | P1C02, P2C05 | simple ochre cotton, on a quiet bank of the Gaṅgā (3.293.1–3) |
| ADH_A | CH_ADHIRATHA | Young sārathi | ~30 | P1,P2 | single | P1C02, P2C05 | cotton wrap, leather belt, whip |
| ADH_B | CH_ADHIRATHA | Vṛddha | ~52 | P1 | single | P1C04 | upper cloth slipping, sweating, walking stick, grey beard |
| MDR_A | CH_MADRI | Princess of Madra, queen | 13–14 | P1 | full | P1C02 | silk of the Madra court, gold ornaments, flowers in a long braid |
| MDR_B | CH_MADRI | In the hills with Pāṇḍu | 14–20 | P1 | full | P1C02 | a hermit's wife: bark cloth and a deerskin wrap, hair in a long plain braid, no ornaments [the CE is silent on the wives' dress: DESIGN] |
| MDR_C | CH_MADRI | The spring day | ~29 | P1 | full | P1C02 | one fine, thin, light-coloured garment (1.116.5–6), flowers in the long braid [DESIGN], no gold |
| RSS_A | CH_RISHI_SHATASHRINGA | — | ~80 | P1 | single | P1C02 | the eldest of the sages (vṛddhatama), matted hair and a deerskin (jaṭājinī, 1.117.19; changed 20 Dec); a staff [DESIGN] |
| DUH_A | CH_DUHSHASANA | Bālaka | 0–14 | P1 | single | P1C03 | white cotton, mud |
| DUH_B | CH_DUHSHASANA | Yuvā / Sabhā | 14–53 | P1,P2,P3 | full | P1C04–P1C05, P1C07, P2C01, P2C04–P2C08, P3C02–P3C03, P3C05–P3C06 | red-and-black silk, gold ornaments |
| DUH_Z | CH_DUHSHASANA | Armed at the lake | 51–53 | P2 | single | P2C04, P2C06 | a bronze-scaled cuirass over red-and-black silk [CE 3.230.4: all armoured; the shape is DESIGN], gold ornaments, a full quiver, a bow |
| DUH_C | CH_DUHSHASANA | War | ~54 | P2,P3 | full | P2C08, P3C02–P3C06, P3C10 | bronze armour, sword, mace |
| DUH_O | CH_DUHSHASANA | Raṅgabhūmi (the arena) | 17–18 | P1 | single | P1C03–P1C04 | a bronze-scaled cuirass over red silk, gold ornaments, tight belt, a full quiver (1.124.21) [the metal is DESIGN] |
| VIK_A | CH_VIKARNA | — | appears 28–40 | P1,P2 | single | P1C05, P1C07, P2C07 | white-and-saffron silk |
| VIK_Z | CH_VIKARNA | Armed at the lake | appears 28–40 | P2,P3 | single | P2C04, P2C06, P3C03 | a plain bronze cuirass over white-and-saffron silk [CE 3.230.4: all armoured; the shape is DESIGN], a quiver, a bow |
| YUY_A | CH_YUYUTSU | Bālaka | 13–14 | P1 | single | P1C03 | plain cotton |
| YUY_C | CH_YUYUTSU | On the steps | ~53 | P2 | single | P2C07 | white court cloth, no armour, bare hands |
| YUY_B | CH_YUYUTSU | War | 54–90 | P3 | single | P3C02, P3C04, P3C06–P3C07, P3C09 | bronze armour, spear |
| KRP_A | CH_KRIPA | Ācārya | appears 60 | P1,P2,P3 | full | P1C03–P1C07, P2C04, P2C06–P2C07, P3C03 | grey beard, white cotton, sacred thread |
| KRP_B | CH_KRIPA | War | appears 80 | P2,P3 | full | P2C06, P2C08, P3C02–P3C08 | white beard, armour; bull banner |
| KRP_X | CH_KRIPA | In white cotton | appears 80 | P2 | single | P2C06 | white beard, a straight lean old body in plain white cotton, sacred thread, unhurt, almost shining in the clear light (4.52.13–14) [the cotton is DESIGN] |
| KPI_A | CH_KRIPI | — | ~23 | P1 | single | P1C03 | coarse white cotton |
| KPI_B | CH_KRIPI | In front of everybody | appears 75 | P3 | single | P3C09 | coarse white cotton, thin white hair matted with ash and loose, head bowed, very straight back, bare feet [CE 11.23.34–42] |
| ASW_A | CH_ASHVATTHAMA | Yuvā | appears 18–35 | P1,P2,P3 | single | P1C03–P1C05, P2C07, P3C03, P3C08 | white cotton, the forehead jewel |
| ASW_B | CH_ASHVATTHAMA | War | 54–55 | P2,P3 | full | P2C06, P2C08, P3C02–P3C08 | bronze armour, the jewel on the forehead catching light, lion's-tail banner |
| ASW_S | CH_ASHVATTHAMA | The guest by the sea | ~48 | P3 | single | P3C08 | a handsome man in fine white cotton girded for a walk on wet sand, the jewel in his forehead bright in the morning sun, wind in his long black hair, a laugh that stays too long [CE 10.12.11–23, 39: Kṛṣṇa calls him "boy"; the dress is DESIGN] |
| ASW_C | CH_ASHVATTHAMA | Gaṅgā bank (the curse) | ~55 | P3 | full | P3C08 | no armour, body smeared with ghee, a rough garment of kuśa grass, hair grey with dust (10.13.14), the jewel still in his forehead |
| ASW_D | CH_ASHVATTHAMA | After he has given the jewel | ~55 | P3 | single | P3C08 | bare chest smeared with ghee, a rough garment of kuśa grass, hair grey with dust, the forehead smooth, whole and bare, like anybody's forehead [CE 10.15.31; 10.16.19: he gives it himself; that nothing is left to see is DESIGN] |
| EKL_A | CH_EKALAVYA | — | ~17 | P1 | full | P1C03 | dark-skinned, limbs smeared with dirt, black deerskin (1.123.18); matted hair, bark rags (1.123.30); forest-wood bow [changed 21 Dec to CE words; the bow is DESIGN] |
| EKL_B | CH_EKALAVYA | Niṣāda rājā (Rājasūya) | ~41 | P1 | single | P1C06 | only the right hand is seen: dark-skinned, the thumb gone (1.123.35); setting down a pair of sandals (2.49.8). [added 22 Dec with A31; age and the rest are DESIGN] |
| DRU_A | CH_DRUPADA | Young (flashback) | ~16 | P1 | single | P1C03 | a prince studying in an āśrama (1.121.9; 1.122.26): āśrama white cotton |
| DRU_B | CH_DRUPADA | Rājā | 39–53 | P1 | full | P1C03–P1C05 | gold diadem, red-gold silk |
| DRU_C | CH_DRUPADA | Vṛddha (war) | 84–85 | P2,P3 | full | P2C06–P2C08, P3C03–P3C05 | white beard, armour |
| DHD_A | CH_DHRISHTADYUMNA | Agnija (out of the fire) | ~17 | P1 | full | P1C05 | a diadem, the finest armour, a sword, arrows and a bow (1.155.38), ash on the skin [the ash is DESIGN] |
| DHD_B | CH_DHRISHTADYUMNA | Senāpati | ~53 | P2,P3 | full | P2C08, P3C01–P3C07 | bronze armour, sword, broad shining shield with a hundred moons; on his gold-covered car a banner with a kovidāra tree [CE 6.49.30; 6.50.89] |
| DHD_N | CH_DHRISHTADYUMNA | Asleep in his house | ~53 | P3 | single | P3C08 | flame-coloured skin, reddish hair loose on a white linen spread, a fresh garland on the pillow, bare chest and arms, one white cloth, a deep, trusting face [CE 10.8.11–13] |
| DSU_A | CH_DHD_DRIVER | The one who came out | ~50 | P3 | single | P3C08 | a charioteer's short cotton black with smoke, bare feet, ash in the beard, one leather wrist guard, both hands open [CE 10.10.1–6; the ash is DESIGN] |
| DHD_C | CH_DHRISHTADYUMNA | The prince of Pañcāla | 17–52 | P1,P2 | full | P1C05–P1C06, P2C01, P2C06–P2C08 | a prince in red-and-gold silk, a slim gold diadem, gold armlets [DESIGN] |
| SKH_A | CH_SHIKHANDI | Śikhaṇḍinī | ~18 | P2 | single | P2C08 | a girl brought up as a king's son: a young prince's silk lower garment and tight tunic, hair tied up like a boy's, a slim gold band, no girl's ornament [CE 5.189.13–17; 5.190.1; the cut is DESIGN] |
| SKH_B | CH_SHIKHANDI | War | 49–50 | P2,P3 | full | P2C06–P2C08, P3C02–P3C06 | bronze armour, bow; his banner a plain dark cloth without any figure [CE 6.103.74, 78: "inauspicious", nothing more; the plain cloth is DESIGN] |
| SKH_N | CH_SHIKHANDI | Roused by night | ~50 | P3 | single | P3C08 | a quilted white tunic open at the neck, hair half loose, bare feet, a strung bow and one quiver, a very calm face [CE 10.8.46, 59; the dress is DESIGN] |
| YAJ_A | CH_YAJA | — | ~60 | P1 | group:GRP_YAJA | P1C05 | bark and white cotton, ash |
| UPY_A | CH_UPAYAJA | — | ~50 | P1 | group:GRP_YAJA | P1C05 | bark and white cotton, ash |
| PRS_A | CH_PRISHATI | Rājñī | ~39 | P1 | single | P1C05 | her face anointed with fragrant paste [CE 1.155.35: *avaliptaṁ me mukham … puṇyān gandhān*]; a queen's silk and gold ornaments [DESIGN] |
| DHM_A | CH_DHAUMYA | — | appears 50–60 | P1,P2,P3 | full | P1C05–P1C07, P2C01–P2C05, P3C09 | white cotton, sacred thread, kuśa grass in hand |
| SDM_A | CH_SUDHARMAN | — | ~70 | P3 | single | P3C09 | white cotton with a black border, sacred thread, kuśa grass in hand, ash on the forearms [CE 11.26.24–30] |
| ANG_A | CH_ANGARAPARNA | — | ageless | P1 | group:GRP_GANDHARVA | P1C05 | garlands in his hair [CE 1.158.30], a great bow [CE 1.158.6]; silver-edged silks [DESIGN] |
| KMB_A | CH_KUMBHINASI | — | ageless | P1 | group:GRP_GANDHARVA | P1C05 | pale silks |
| BAL_A | CH_BALARAMA | Yuvā | 22–47 | P1,P2 | full | P1C05, P2C03 | dark-blue garments (*nīlavāsā*, 1.212.20), a forest-flower garland (*vanamālī*, 1.212.20), plough-weapon (hala), gold armlets |
| BAL_B | CH_BALARAMA | Mature | 54–55 | P2,P3 | full | P2C06–P2C08, P3C07 | dark-blue garments, plough-weapon, white streaks in the hair |
| BAL_C | CH_BALARAMA | Vṛddha (Prabhāsa) | ~91 | P3 | single | P3C10 | white hair, dark-blue garment, sitting under a tree |
| SHL_A | CH_SHALYA | — | appears 40–50 | P1 | single | P1C05–P1C06 | a king's maroon silk, gold diadem, heavy gold armlets, a thick dark moustache [DESIGN] |
| SHL_B | CH_SHALYA | — | 72–73 | P2,P3 | full | P2C07–P2C08, P3C02–P3C07 | grey moustache, armour, a banner with a golden furrow at the top, like a flame [CE 7.80.18] |
| SHL_S | CH_SHALYA | The water of the command | ~73 | P3 | single | P3C07 | grey moustache, grey hair wet on the shoulders, broad white chest, one white cloth, no weapon, sitting on a plain seat under an open evening sky without trees [CE 9.6.5: "by the rule"; 9.4.49 the place; 9.16.49 the white broad breast; the seat is DESIGN] |
| BRO_A | CH_BRAHMIN_OLD | — | ~70 | P1 | group:GRP_SVAYAMVARA_BRAHMINS | P1C05 | deerskin, white tuft |
| BRY_A | CH_BRAHMIN_YOUNG | — | ~25 | P1 | group:GRP_SVAYAMVARA_BRAHMINS | P1C05 | deerskin, eager |
| NRD_A | CH_NARADA | — | ageless | P1,P2,P3 | full | P1C05–P1C07, P2C03–P2C04, P2C07, P3C07–P3C10 | white garments, a simple arched vīṇā, sacred thread |
| BRB_A | CH_BRAHMIN_ROBBED | — | ~65 | P1 | single | P1C05 | torn white cotton |
| ULP_A | CH_ULUPI | Yuvatī | ~20 | P1,P3 | full | P1C05, P3C02 | river-green silk, pearl and shell ornaments, wet hair |
| ULP_B | CH_ULUPI | Mātā | ~52 | P3 | single | P3C09 | same palette, matronly |
| CTV_A | CH_CHITRAVAHANA | — | ~55 | P1 | single | P1C05 | eastern-coast silk |
| CTR_A | CH_CHITRANGADAA | Yuvatī | 20–23 | P1 | single | P1C05 | eastern-coast silk, shell ornaments |
| CTR_B | CH_CHITRANGADAA | Mātā | ~51 | P3 | single | P3C09 | matronly, same palette |
| VRG_A | CH_VARGA | — | ageless | P1 | single | P1C05 | water-soaked pale silks |
| SUB_A | CH_SUBHADRA | Kanyā | 18–24 | P1 | full | P1C05–P1C06 | festival silk in saffron-red, flower garlands |
| SUB_B | CH_SUBHADRA | Mātā | 38–40 | P3 | full | P3C09 | white mourning cotton |
| SUB_D | CH_SUBHADRA | Rājavadhū | ~24 | P2 | full | P2C01 | royal travelling silk, gold ornaments; she leaves Kāmyaka with Kṛṣṇa (3.23.44) [DESIGN: dress] |
| SUB_E | CH_SUBHADRA | Mother of the bridegroom | 37–38 | P2 | full | P2C06 | royal silk in saffron and dark blue, gold ornaments, flowers in the hair, the first grey hairs at the temples [DESIGN] |
| SUB_F | CH_SUBHADRA | The night of the thirteenth day | ~38 | P3 | single | P3C05 | good soft silk in faded saffron, put on for a son's return, half of the gold ornaments already taken off, hair coming loose, the first grey hairs at the temples, a tear-wet face [DESIGN; CE 7.54.11–26; 7.55.1–40] |
| SUB_C | CH_SUBHADRA | Gopālikā | ~19 | P1 | full | P1C05 | red silk (*raktakauśeya*, 1.213.17) in a cowherd girl's form (*gopālikāvapuḥ*, 1.213.17): the silk tied short and plain as a cowherd girl wears it, flowers in the hair, no crown [DESIGN] |
| ABH_B | CH_ABHIMANYU | Bāla | ~3 | P2 | full | P2C01 | a small boy in royal silk, his father's long eyes; lifted into Kṛṣṇa's golden chariot (3.23.44) [DESIGN: the CE gives no age here] |
| ABH_C | CH_ABHIMANYU | The wedding | ~16 | P2 | full | P2C06–P2C08 | a bridegroom in white silk, gold earrings, a garland |
| ABH_A | CH_ABHIMANYU | War | ~17 | P2,P3 | full | P2C08, P3C01–P3C04, P3C09–P3C10 | first down on the lip, dark side-locks over the eyes, a coat of gold mail, bow, gold earrings [CE 7.35.12; 7.48.17] |
| ABH_D | CH_ABHIMANYU | On foot | ~17 | P3 | full | P3C04–P3C05 | first down on the lip, dark side-locks falling loose over the eyes, a gold coat of mail torn at one shoulder, dust shining on every limb, gold earrings [CE 7.47.33–40; 7.48.1–17] |
| UPB_PRA | CH_PRATIVINDHYA | Bāla | ~6 | P2 | group:GRP_UPAPANDAVA_BALA | P2C01 | the eldest of five small boys, royal silk [DESIGN: the CE gives no age here] |
| UPB_SUT | CH_SUTASOMA | Bāla | ~5 | P2 | group:GRP_UPAPANDAVA_BALA | P2C01 | a small boy, royal silk [DESIGN] |
| UPB_SKR | CH_SHRUTAKARMAN | Bāla | ~4 | P2 | group:GRP_UPAPANDAVA_BALA | P2C01 | a small boy, royal silk [DESIGN] |
| UPB_STN | CH_SHATANIKA | Bāla | ~3 | P2 | group:GRP_UPAPANDAVA_BALA | P2C01 | a small boy, royal silk [DESIGN] |
| UPB_SSN | CH_SHRUTASENA | Bāla | ~2 | P2 | group:GRP_UPAPANDAVA_BALA | P2C01 | the youngest, a small boy, royal silk [DESIGN] |
| UPP_PRA | CH_PRATIVINDHYA | — | 19–20 | P2,P3 | group:GRP_UPAPANDAVA | P2C06–P2C08, P3C02, P3C04–P3C07, P3C10 | armour, bow |
| UPP_SUT | CH_SUTASOMA | — | 18–19 | P2,P3 | group:GRP_UPAPANDAVA | P2C06–P2C08, P3C02, P3C04–P3C07, P3C10 | armour, mace |
| UPP_SKR | CH_SHRUTAKARMAN | — | 17–18 | P2,P3 | group:GRP_UPAPANDAVA | P2C06–P2C08, P3C02, P3C04–P3C07, P3C10 | armour, bow |
| UPP_STN | CH_SHATANIKA | — | 16–17 | P2,P3 | group:GRP_UPAPANDAVA | P2C06–P2C08, P3C02, P3C04–P3C07, P3C10 | armour, sword |
| UPP_SSN | CH_SHRUTASENA | — | 15–16 | P2,P3 | group:GRP_UPAPANDAVA | P2C06–P2C08, P3C02, P3C04–P3C07, P3C10 | armour, sword |
| UPN_PRA | CH_PRATIVINDHYA | Roused by night | ~20 | P3 | group:GRP_UPAPANDAVA | P3C08 | a white sleeping cloth girded high, bare chest, loose hair, bare feet, a bow in hand [CE 10.8.45, 50; the dress is DESIGN] |
| UPN_SUT | CH_SUTASOMA | Roused by night | ~19 | P3 | group:GRP_UPAPANDAVA | P3C08 | a white sleeping cloth girded high, bare broad chest, loose hair, bare feet, a lance in hand, a sword at the hip [CE 10.8.51; the dress is DESIGN] |
| UPN_SKR | CH_SHRUTAKARMAN | Roused by night | ~18 | P3 | group:GRP_UPAPANDAVA | P3C08 | a white sleeping cloth girded high, bare chest, curls loose, bare feet, an iron club in both hands [CE 10.8.55; the dress is DESIGN] |
| UPN_STN | CH_SHATANIKA | Roused by night | ~17 | P3 | group:GRP_UPAPANDAVA | P3C08 | a white sleeping cloth girded high, bare chest, wavy hair loose, bare feet, a chariot wheel lifted in both arms [CE 10.8.53; the dress is DESIGN] |
| UPN_SSN | CH_SHRUTASENA | Roused by night | ~16 | P3 | group:GRP_UPAPANDAVA | P3C08 | a white sleeping cloth girded high, thin bare chest, hair loose, bare feet, a great bow almost as tall as he [CE 10.8.57–58, where he is called Śrutakīrti; the dress is DESIGN] |
| AGN_A | CH_AGNI | — | ageless | P1,P3 | full | P1C05–P1C06, P3C10 | as a brāhmaṇa: tall as a great śāla tree, bright as molten gold, tawny, with a tawny beard, like the young sun, dark clothes (*kṛṣṇavāsā*), matted hair, a face like a lotus petal, blazing with energy [CE 1.214.30–31]; a faint heat-shimmer [DESIGN] |
| MAY_A | CH_MAYA | — | ageless | P1 | full | P1C06 | soot-stained leather apron, measuring rods, bronze tools [DESIGN: the CE gives Maya no look] |
| JRS_A | CH_JARASANDHA | The king | ~55 | P1 | full | P1C06 | king of Magadha in dark silk, a heavy gold crown, gold armlets [DESIGN] |
| JRS_B | CH_JARASANDHA | The wrestler | ~55 | P1 | full | P1C06 | hair smoothed back, crown put aside (2.21.6), bare-armed and bare-chested, a girded lower cloth, no weapon (2.21.10) [the cloth is DESIGN] |
| JRK_A | CH_JARA_RAKSHASI | — | ageless | P1 | single | P1C06 | in human form, bright as new gold (2.16.47, 50) [DESIGN beyond that; the reference for her shadow puppet] |
| MGP_A | CH_MAGADHA_PRINCE | — | ~20 | P1 | single | P1C06 | Magadha silk |
| SHP_A | CH_SHISHUPALA | — | 31–33 | P1 | full | P1C06 | royal Cedi silk, jewelled diadem |
| PRK_A | CH_PRATIKAMIN | — | ~40 | P1 | single | P1C07 | messenger's plain cotton |
| PUR_A | CH_PUROCHANA | — | ~45 | P1 | single | P1C04 | fine cotton, rings |
| MIN2_A | CH_MINER | — | ~35 | P1 | single | P1C04 | earth-caked loincloth, digging tools |
| NSD_A | CH_NISHADI | — | ~40 | P1 | single | P1C04 | forest cloth |
| EKB_A | CH_EKACHAKRA_BRAHMIN | — | ~45 | P1 | group:GRP_EKACHAKRA | P1C05 | threadbare white cotton [DESIGN] |
| EKW_A | CH_EKACHAKRA_WIFE | — | ~40 | P1 | group:GRP_EKACHAKRA | P1C05 | threadbare cotton [DESIGN] |
| EKD_A | CH_EKACHAKRA_DAUGHTER | — | ~11 | P1 | group:GRP_EKACHAKRA | P1C05 | threadbare cotton [DESIGN] |
| EKS_A | CH_EKACHAKRA_SON | — | ~4 | P1 | group:GRP_EKACHAKRA | P1C05 | a small loincloth [DESIGN] |
| GBR_A | CH_GUEST_BRAHMIN | — | ~50 | P1 | single | P1C05 | a traveller's worn white cotton, dust of the road, a sacred thread and a walking staff [DESIGN] |
| HDM_A | CH_HIDIMBA | — | ageless | P1 | full | P1C05 | rough hair standing up [CE 1.139.3; 1.140.2]; hide loincloth and bones [DESIGN] |
| HDB_A | CH_HIDIMBI | — | ageless | P1 | full | P1C05 | divine ornaments, every ornament, garlands filling her crest, very fine cloth [CE 1.139.18; 1.140.13–14] |
| GHT_A | CH_GHATOTKACHA | Born of Hiḍimbā | ageless | P1,P2,P3 | full | P1C05, P2C03–P2C04, P3C10 | black leather and bronze, a huge bow |
| GHT_B | CH_GHATOTKACHA | War | ageless | P3 | full | P3C02–P3C05 | iron armour hung with bells over black leather, a huge bow |
| GHT_C | CH_GHATOTKACHA | The last night | ageless | P3 | full | P3C05 | huge as a hill, dark blue skin, a red neck, a coppery face, red eyes, a bald head under a gleaming gold crown like a gateway, tawny beard, ears like pegs, long red tongue and lips, gold ornaments on hands and arms, a gold plate on the breast like fire on a mountain, earrings like the young sun, a gold garland, a great shining coat of bronze, a bow of twelve cubits [CE 7.150.4–16] |
| BAK_A | CH_BAKA | — | ageless | P1 | single | P1C05 | a cloth at the waist [CE 1.151.23] |
| KRM_A | CH_KIRMIRA | — | ageless | P2 | single | P2C01 | glowing copper-red eyes, lip bitten under fangs, hair blazing upward, huge arms spread, a firebrand in hand (3.12.6–8); garments and ornaments (3.12.67) |
| MTY_A | CH_MAITREYA | — | ~70 | P2 | single | P2C01 | bark cloth |
| IND_A | CH_INDRA | Tapasvī (disguise, Indrakīla) | ageless | P2 | single | P2C02 | an ascetic at the root of a tree, glowing with a brāhmaṇa's splendour, tawny, matted-haired, lean (3.38.31) [the CE gives no age; he names himself Śakra, 3.38.36, with no change of form, then vanishes, 3.38.45] |
| IND_B | CH_INDRA | Devarāja | ageless | P1,P2,P3 | full | P1C02, P1C06, P2C02–P2C06, P3C10 | gold diadem, white-and-gold garments, short golden vajra |
| IND_C | CH_INDRA | Brāhmaṇa (kavaca) | old | P2 | single | P2C05 | old brahmin, white beard, begging bowl, sly eyes |
| SHV_A | CH_SHIVA | Kirāta | ageless | P2 | full | P2C02, P2C04 | immense hunter radiant like a golden tree, blazing like a second Meru (3.40.2–3), wild hair bound with vines, hunter's garb, great bow, serpent-like arrows |
| SHV_B | CH_SHIVA | Mahādeva | ageless | P2,P3 | full | P2C02, P2C04, P2C08, P3C04–P3C06, P3C08 | calm ancient face, ash-pale skin, matted locks piled high, bow Pināka, a dark throat, a faint vertical mark on the brow (CE: *pinākin, śitikaṇṭha* 3.39.25; *tryakṣa, śūladhara* 3.38.43) |
| SHV_C | CH_SHIVA | The man who walks before | ageless | P3 | single | P3C05 | a tall man bright as fire, seen from behind, matted locks, a strip of bark cloth, a burning spear lifted in the right hand; his feet do not touch the ground [CE 7.173.4–11] |
| UMA_A | CH_UMA | — | ageless | P2 | single | P2C02, P2C04 | hunter-woman's garb matching the Kirāta |
| UMA_B | CH_UMA | Pārvatī, seen from behind | ageless | P3 | single | P3C05 | only seen from behind: a woman in plain white cloth, a long dark plait down her back, one silver toe-ring; no crown, no halo, never her face [CE 7.57.35, 7.173.59: she is there; clothes are DESIGN] |
| YAM_A | CH_YAMA | — | ageless | P2 | group:GRP_LOKAPALA | P2C02 | the staff (daṇḍa) in hand, on a shining vimāna, with the Pitṛs, "like a second sun" (3.42.9–11); [DESIGN] dark robes |
| VRN_A | CH_VARUNA | — | ageless | P1,P2,P3 | group:GRP_LOKAPALA | P1C06, P2C02, P3C05 | dark as a rain-cloud, with a vaidūrya sheen, among water creatures, nāgas and rivers (3.42.5–6, 25); his nooses (3.42.27) |
| KUB_A | CH_KUBERA | — | ageless | P2 | group:GRP_LOKAPALA | P2C02–P2C03 | a body like jāmbūnada gold, on a blazing vimāna, with yakṣas (3.42.7–8); [DESIGN] a heavy necklace |
| MTL_A | CH_MATALI | — | ageless | P2 | full | P2C02–P2C04 | adorned with burnished gold (*taptahemavibhūṣita*, 3.43.9); bows low, courteous (3.43.10); [DESIGN] white-and-gold charioteer's garments |
| SHC_A | CH_SHACI | — | ageless | P2 | single | P2C02 | beside Indra on Airāvata's head, under the white parasol (3.42.13–14); [DESIGN] white-and-gold garments, gold ornaments |
| CTS_A | CH_CHITRASENA | Musician of heaven | ageless | P2 | full | P2C03–P2C04, P2C06 | flowing pale silks, vīṇā |
| CTS_B | CH_CHITRASENA | Armed | ageless | P2 | full | P2C04 | silver armour over pale silks, a gandharva's great bow |
| URV_A | CH_URVASHI | — | ageless | P2 | single | P2C03 | dancer's silks |
| BRH_A | CH_BRIHADASHVA | — | ~70 | P2 | single | P2C03 | bark cloth |
| LMS_A | CH_LOMASHA | — | ~70 | P2 | single | P2C03–P2C04 | bark cloth, hairy arms, staff |
| AKR_A | CH_AKRITAVRANA | — | ~70 | P2 | single | P2C03 | black deerskin and bark, matted white hair, a single iron-tipped staff [DESIGN] |
| SBK_A | CH_SUBAHU_KUNINDA | — | ~50 | P2 | single | P2C03–P2C04 | thick undyed wool with red bands, a fur-edged cloak, heavy silver and turquoise, a plain gold band on the brow [DESIGN] |
| HAN_A | CH_HANUMAN | Vṛddha vānara | ancient | P2 | full | P2C03 | very old, thin at the waist and heavy at the shoulders; long fur yellow as lightning, dulled with age [DESIGN]; short thick neck, red lips, copper-red tongue, red ears, honey-yellow eyes half shut, a long tail with a small bend at the tip (3.146.65–73) |
| HAN_B | CH_HANUMAN | The form that leapt the ocean | ancient | P2 | full | P2C03 | the same monkey grown to the height of the mountain: a second mountain of golden fur with the sun behind it, copper-red eyes, sharp fangs, knitted brows, the long tail swung round the whole sky (3.149.3–7); no added glow |
| JTS_A | CH_JATASURA | The brāhmaṇa | ageless | P2 | single | P2C03 | a clean, smiling ascetic of about forty: neat matted topknot, white thread, bark cloth, a water-jar; nothing of the rākṣasa shows but the length of the arms [DESIGN] |
| JTS_B | CH_JATASURA | The rākṣasa | ageless | P2 | single | P2C03 | huge, misshapen, frightful (3.154.5): the same face pulled out of shape, the topknot burst into a mane, arms like tree trunks, rags of the bark cloth still on him [DESIGN] |
| VRP_A | CH_VRSHAPARVAN | — | ~70 | P2 | single | P2C03 | bark cloth, white beard, a rosary; a bundle of silk and gold laid in his hands |
| ARS_A | CH_ARSHTISHENA | — | ageless | P2 | single | P2C03–P2C04 | a strip of bark cloth on a body that is all veins (3.155.90), white hair in one thin knot, a deerskin to sit on [DESIGN] |
| MNM_A | CH_MANIMAT | — | ageless | P2 | single | P2C03 | huge; painted leather and jewels at the neck, heavy gold ear-rings, long oiled hair [DESIGN: dress] |
| STB_A | CH_SATYABHAMA | Rānī, on a visit | ~42 | P2 | single | P2C04 | sea-green wild silk with a gold border, conch-shell and gold bangles, a rope of small pearls wound in a coiled black braid, rings on the fingers, no crown [DESIGN] |
| STB_B | CH_SATYABHAMA | Rānī, at home in the inner room | ~44 | P2 | single | P2C07 | deep-green silk with a gold border, a garland, sandal paste, gold bangles, pearls, hair in one long loose braid, bare feet [DESIGN; the CE only places her there, 5.58.4, 7] |
| NRB_A | CH_NARAYANA_CHILD | On the banyan | ageless | P2 | single | P2C04 | a small blue-skinned boy sitting on a couch with heavenly covers, one length of yellow silk (3.186.116), black curls, bare feet; quite dry in a world of water |
| KTY_A | CH_KRITYA | Out of the fire | ageless | P2 | single | P2C04 | a tall ash-grey woman wrapped in smoke-coloured cloth from neck to foot, long straight black hair, no ornament, bare feet that leave no mark; her mouth in a slow yawn |
| AGT_A | CH_AGASTYA | At tapas by the Yamunā | ageless | P2 | single | P2C03 | both arms raised, face to the sun, like a fed fire (3.158.53); bark cloth, matted hair in a high knot [DESIGN] |
| NAH_A | CH_NAHUSHA | King of heaven; freed | ageless | P2 | single | P2C04, P2C06 | a radiant king in white heavenly dress and heavy gold ornaments (they fall from him, 3.178.38), silver hair, a proud lifted chin [DESIGN: face and dress]; as a freed king the same face without a single ornament |
| JYD_A | CH_JAYADRATHA | Sindhu-rāja | ~50 | P2 | full | P2C04 | royal Sindhu silks, oiled curls, gold armlets |
| JYD_B | CH_JAYADRATHA | War | ~53 | P2,P3 | full | P2C08, P3C01–P3C05 | armour, silver boar banner |
| JYD_C | CH_JAYADRATHA | After Bhīma's razor-arrow | 50–51 | P2 | single | P2C04 | head shaved but for five tufts (3.256.9), torn Sindhu silks, dust |
| JYD_D | CH_JAYADRATHA | At Gaṅgādvāra | ~51 | P2,P3 | single | P2C04, P3C04 | very thin, the veins showing [CE 7.41.12], five long tufts standing in short new stubble [DESIGN], a strip of bark cloth, no ornament, lips cracked |
| JYD_E | CH_JAYADRATHA | The night of the oath | ~53 | P3 | single | P3C04–P3C05 | oiled curls out of order, a rich dark-red travelling cloak thrown over a plain quilted tunic, sweat on the lip [DESIGN; CE 7.52.1–12] |
| DHA_A | CH_DHARMA | Yakṣa | ageless | P2 | vfx | P2C05 | palm-tree-tall figure, misshapen eyes, body blazing like fire and sun, standing against a dam of stones |
| DHA_B | CH_DHARMA | Dharmadeva | ageless | P2,P3 | full | P2C05, P3C10 | calm elder in dark-blue robes, white beard, staff |
| DHA_C | CH_DHARMA | Yoga-form (at Yudhiṣṭhira's birth) | ageless | P1 | vfx | P1C02 | "bearing a yoga-form" (1.114.3): a still seated figure, a shape inside white noon light, no face, no colour, no ornament [DESIGN beyond the yoga-form] |
| BRA_A | CH_BRAHMIN_ARANI | — | ~50 | P2 | single | P2C05 | white cotton |
| VRT_A | CH_VIRATA | Rājā | 70–71 | P2 | full | P2C05–P2C08 | Matsya royal silk, gold ornaments |
| VRT_C | CH_VIRATA | In the armour of a hundred suns | ~71 | P2 | single | P2C06 | a broad old man with a full white beard, in a heavy gold-faced coat of armour covered with a hundred engraved suns, a hundred whorls, a hundred dots and a hundred eyes (4.30.12), white cloth under it, a plain gold band on the forehead [beard and band DESIGN] |
| VRT_B | CH_VIRATA | War | ~72 | P2,P3 | single | P2C08, P3C02–P3C05 | the same armour of a hundred suns, whorls, dots and eyes as VRT_C (4.30.12) |
| SDS_A | CH_SUDESHNA | — | 45–46 | P2 | full | P2C05–P2C06 | Matsya royal silk |
| KCK_A | CH_KICHAKA | — | ~41 | P2 | full | P2C06 | perfumed silks, garlands, gold |
| UTR_A | CH_UTTARA | The young prince | 16–17 | P2 | full | P2C05–P2C07 | young prince's silks |
| UTR_C | CH_UTTARA | In armour bright as the sun | ~17 | P2 | single | P2C06 | a slim good-looking boy, large earrings, a very new, very bright coat of golden armour like sunbeams over a young prince's silks (4.35.20; 4.36.25) [the gold is DESIGN] |
| UTR_B | CH_UTTARA | Kurukṣetra | ~18 | P3 | single | P3C02 | bronze-scaled armour over a young prince's silks, an elephant-goad and a lance in his hands [CE 6.45.35–39: he rides an elephant] |
| UTA_A | CH_UTTARAA | Rājakumārī | 14–15 | P2 | full | P2C05–P2C06 | golden-fair princess, Matsya silk, dolls |
| UTA_C | CH_UTTARAA | Vadhū (the bride) | ~15 | P2 | full | P2C06 | a very young bride, golden-fair, straight-backed and serious; red silk with a broad gold border, covered from neck to foot, a veil over the hair, every ornament (4.67.31) [the colours are DESIGN] |
| UTA_D | CH_UTTARAA | The night of the thirteenth day | ~16 | P3 | single | P3C05 | golden-fair, a bride's red silk with a broad gold border a few months old, the veil fallen back, one bangle missing, dry wide eyes [DESIGN; CE 7.55.32–33] |
| UTA_B | CH_UTTARAA | Vidhavā-mātā | ~16 | P3 | full | P3C09 | white mourning cotton, pregnant |
| SSM_A | CH_SUSHARMAN | — | 50–51 | P2,P3 | single | P2C06, P3C02, P3C04, P3C06–P3C07 | a broad man with an iron-grey beard and an old white scar from the left ear to the chin, dark bronze-scaled Trigarta armour over hill-wool [DESIGN] |
| SSM_B | CH_SUSHARMAN | Guest in the Kuru hall | ~50 | P2 | single | P2C06 | a broad man with an iron-grey beard and an old white scar from the left ear to the chin, a dark hill-wool cloak over undyed cotton, a heavy plain silver torque [DESIGN] |
| SYK_A | CH_SATYAKI | — | 35–52 | P2,P3 | full | P2C03, P2C06–P2C08, P3C02–P3C09 | Vṛṣṇi armour |
| SYK_B | CH_SATYAKI | Vṛddha | ~86 | P3 | single | P3C10 | drunk, old |
| KTV_A | CH_KRITAVARMAN | — | 51–54 | P2,P3 | full | P2C06–P2C08, P3C02–P3C08 | Bhoja armour |
| KTV_B | CH_KRITAVARMAN | Vṛddha | ~88 | P3 | single | P3C10 | drunk, old |
| ULK_A | CH_ULUKA | — | ~35 | P2 | single | P2C08 | envoy's silks |
| ULK_B | CH_ULUKA | War | ~36 | P3 | single | P3C05–P3C07 | Gāndhāra armour of quilted cotton and bronze scales, bow; his father's narrow sharp features |
| PRM_A | CH_PARASHURAMA | — | ancient | P1,P2,P3 | full | P1C03, P2C03, P2C07–P2C08, P3C06 | bark cloth and black deerskin, axe, bow, a sword at the side, ash [CE 5.176.16–17: matted hair, bark, bow, sword, axe] |
| STK_A | CH_STHUNAKARNA | — | ageless | P2 | single | P2C08 | forest-yakṣa garb |
| SNT_A | CH_SANATSUJATA | — | ageless | P2 | single | P2C07 | a boy's body, an old man's eyes, bark cloth |
| SNK_A | CH_SHANKHA | — | 25–26 | P2,P3 | single | P2C06, P3C02 | a tall young Matsya prince in a strong white coat of armour with an iron core, set all over with a hundred small eyes (4.30.14) |
| BHU_A | CH_BHURISHRAVAS | — | ~54 | P3 | full | P3C02–P3C05 | long, very dark hair and eyes red as a dove's (7.118.51); bronze mail; banner of a golden sacrificial post |
| BHU_B | CH_BHURISHRAVAS | Sitting on the arrows | ~54 | P3 | single | P3C05 | long, very dark hair (7.118.51), bronze mail, one shoulder covered by a cloth, sitting on a seat of strewn arrows, eyes turned to the low sun, a face quite at peace [CE 7.118.16–18, 34; the cloth is DESIGN] |
| IRV_A | CH_IRAVAT | — | ~30 | P3 | single | P3C02 | handsome, a slim gold crown and earrings (6.86.10, 70), light river-green armour, a sword and an axe (6.86.61) [the colour and the cut are DESIGN] |
| ALM_A | CH_ALAMBUSHA | — | ageless | P3 | single | P3C02, P3C04–P3C05 | black armour |
| BGD_A | CH_BHAGADATTA | — | ancient | P3 | full | P3C02–P3C04 | armour, goad, on the elephant Supratīka |
| BGD_B | CH_BHAGADATTA | Prāgjyotiṣa (Rājasūya era) | old | P1 | full | P1C06 | a great king of the eastern mountains, laughing, unwearied (2.23.20), grey-streaked beard, heavy gold and ivory ornaments, furs and silk [DESIGN; he is a friend of Indra and of Pāṇḍu, 2.23.22, 25; less old than in the war] |
| LKM_A | CH_LAKSHMANA_K | — | ~19 | P3 | single | P3C02, P3C04 | gold armour |
| DSN_A | CH_DAUSHASANI | — | ~20 | P3 | single | P3C04 | bronze armour, mace |
| VDK_A | CH_VRIDDHAKSHATRA | — | ~91 | P3 | single | P3C05 | white robes, praying |
| UTM_A | CH_UTTAMAUJAS | — | ~30 | P3 | group:GRP_PANCHALA | P3C05–P3C06 | armour |
| UTM_N | CH_UTTAMAUJAS | Asleep | ~30 | P3 | single | P3C08 | asleep on a low bed, one arm hanging to the ground, a white cloth, his garland of yesterday on the bedpost [CE 10.8.32; the garland is DESIGN] |
| YDM_A | CH_YUDHAMANYU | — | ~30 | P3 | group:GRP_PANCHALA | P3C05–P3C06 | armour |
| YDM_N | CH_YUDHAMANYU | Roused by night | ~30 | P3 | single | P3C08 | a white sleeping cloth girded high, bare chest, loose hair, a mace lifted in one hand, lamplight on half his face [CE 10.8.34; the dress is DESIGN] |
| CRV_A | CH_CHARVAKA | — | ageless | P3 | single | P3C09 | a wandering mendicant's form (12.39.23): ochre rags, a single tuft of hair (śikhī), a triple staff (tridaṇḍa), bold unafraid eyes |
| PKT_A | CH_PARIKSHIT | Yuvā rājā | ~36 | P3 | single | P3C10 | gold diadem, white silk |
| BBV_A | CH_BABHRUVAHANA | — | ~29 | P3 | single | P3C09 | Maṇalūra armour |
| SMB_A | CH_SAMBA | — | appears 45–50 | P3 | single | P3C10 | disguised as a pregnant woman (state); Yādava silks |
| SMB_B | CH_SAMBA | Vṛṣṇi warrior | ~27 | P2 | single | P2C03, P2C07–P2C08 | thickset young warrior with rounded thighs and very long stout arms [CE 3.120.13], Vṛṣṇi armour, blue-and-yellow Yādava silks [DESIGN] |
| PDY_A | CH_PRADYUMNA | Vṛṣṇi archer | ~28 | P2 | single | P2C03 | Vṛṣṇi armour over yellow silk, a tall bow, a full quiver, gold armlets [DESIGN] |
| PDY_B | CH_PRADYUMNA | At court | ~35 | P2 | single | P2C07–P2C08 | yellow court silk with a dark-blue border, gold armlets, a gold band in the hair, no weapon [DESIGN] |
| VRE_A | CH_VRISHNI_ELDER | — | ~92 | P2 | single | P2C07 | dark-blue and white Yādava silk too large for him, a string of old pearls, a staff laid across the knees [DESIGN] |
| RKM_A | CH_RUKMIN | — | ~51 | P2 | single | P2C08 | a coat of mail, a sword, a full quiver, finger-guards of hide, a great dark bow with gold along its back [CE 5.155.18; the bow Vijaya 5.155.5–10; colours are DESIGN], a heavy gold collar |
| DPR_A | CH_DRUPADA_PUROHITA | Envoy | ~74 | P2 | single | P2C07 | clean worn white cotton, a white shawl, sacred thread, a wooden staff, dust to the knee [DESIGN] |
| VSK_A | CH_VISHOKA | — | ~50 | P3 | single | P3C02, P3C05–P3C06 | a short leather jerkin over undyed cotton, a red headcloth, leather wrist straps, a whip in the belt [DESIGN] |
| CKT_A | CH_CEKITANA | — | ~45 | P3 | single | P3C05 | bronze armour over blue-and-yellow Vṛṣṇi cotton, a mace and a sword [CE 6.80.23, 27; colours are DESIGN] |
| NIL_A | CH_NILA_ANUPA | — | ~60 | P3 | single | P3C04 | dark-blue lacquered armour, a dark cloak, a great bow, a banner with a wave [CE 6.90.27–32: a bow and a banner; colour and figure are DESIGN] |
| VSM_A | CH_VISHVAMITRA | — | ancient | P3 | group:GRP_MAUSALA_SAGES | P3C10 | bark cloth |
| KNV_A | CH_KANVA | — | ancient | P3 | group:GRP_MAUSALA_SAGES | P3C10 | bark cloth |
| JRH_A | CH_JARA_HUNTER | — | ~35 | P3 | single | P3C10 | hunter's loincloth, bow |
| VJR_A | CH_VAJRA | — | ~20 | P3 | single | P3C10 | Yādava prince's silks |
| DVD_A | CH_DEVADUTA | — | ageless | P3 | single | P3C10 | plain grey robes |
| DKT_A | CH_DHRISHTAKETU | — | 16–17 | P2 | single | P2C01 | a king's armour and silk [DESIGN] |
| KRV_A | CH_KARENUVATI | — | ~16 | P2 | single | P2C01 | a princess's travelling silk [DESIGN] |
| VSD_A | CH_VASUDEVA | Māyā | old | P2 | single | P2C01 | an old king falling through the sky: turban loosened and slipping, garment and hair scattered (3.22.24), arms and legs spread like a falling bird (3.22.27) |
| SBP_A | CH_SHALVA_SAUBHA | — | ~40 | P2 | single | P2C01 | a king in armour on his flying city, a heavy mace (3.23.36) [DESIGN: armour] |
| DRK_A | CH_DARUKA | — | 44–61 | P1,P2,P3 | single | P1C06, P2C01, P2C07–P2C08, P3C05–P3C06, P3C10 | Yādava charioteer's short cotton tunic, leather wrist-guards, a whip |
| IDS_A | CH_INDRASENA | — | 28–42 | P2 | single | P2C01, P2C03–P2C06 | a royal servant on a chariot, short cotton tunic [DESIGN] |
| KTK_A | CH_KOTIKASHYA | — | 30–31 | P2 | single | P2C04 | a prince's travelling silk, dark green and silver [DESIGN], bright earrings [CE 3.248.17], a wedding garland |
| JMT_A | CH_JIMUTA | The wrestler | ~32 | P2 | single | P2C05 | bare-armed and bare-chested, scrubbed clean (4.12.14), a tight dark-red wrestler's cloth, a cord with one silver bead on the arm [DESIGN] |
| DTR_A | CH_DHATREYIKA | — | 22–23 | P2 | single | P2C04 | a maid's plain undyed cotton, hair fallen loose, dust and tears on her face |
| KLR_A | CH_KALARATRI | — | ageless | P3 | full | P3C08 | red garlands and red unguent, red garments, a noose in one hand; men, horses and elephants bound in her nooses, the dead led behind her with loosened hair |
| VRS_A | CH_VRISHASENA | — | ~30 | P3 | single | P3C04–P3C06 | a gold coat of mail over peacock-blue cloth, a bow, a full quiver; banner of a golden peacock set with jewels [CE 7.80.16–17; the blue is DESIGN] |
| SHN_K | CH_SUSHENA | — | ~27 | P3 | single | P3C06 | a gold coat of mail over dark-green cloth, his father's earring shape in plain bronze, a strong bow [DESIGN] |
| STS_K | CH_SATYASENA | — | ~24 | P3 | single | P3C06 | a light gold coat of mail over saffron cloth, a slim bow, a sword [DESIGN] |
| PNY_A | CH_PANDYA_KING | — | ~45 | P3 | single | P3C06 | very long rounded arms rubbed with fine sandal paste and hung with gold, pearls, gems and diamonds, earrings, bright mail, a bow, a lance like a ray of the sun; in his last minutes he sits on an elephant whose rider is dead [CE 8.15.33–42] |
| CBR_A | CH_CALF_BRAHMIN | — | ~60 | P3 | single | P3C06 | one coarse cotton cloth, a sacred thread, a coil of rope and a small bronze bell in the hand, bare feet [DESIGN; CE 8.29.31–39] |
| STJ_A | CH_SATYAJIT | — | ~60 | P3 | single | P3C04 | plain good bronze mail over undyed cotton, a bow, a second and a third bow on the car [CE 7.20.4–16; dress DESIGN] |
| SMT_A | CH_SUMITRA | — | ~50 | P3 | single | P3C04 | a charioteer's short undyed tunic, leather wrist guards, a whip, a small clay amulet at the neck [DESIGN] |
| DRB_A | CH_SATYAKI_DRIVER | — | ~51 | P3 | single | P3C05 | Yādava charioteer's short blue cotton tunic, leather wrist-guards, a whip [DESIGN] |
| SLA_A | CH_SHALA | — | ~52 | P3 | single | P3C05 | silvered bronze mail over maroon silk, a bow; banner of a silver elephant with golden peacocks [CE 7.80.24–25; dress DESIGN] |
| SRY_A | CH_SHRUTAYUDHA | — | ~40 | P3 | single | P3C05 | bronze mail over sea-green cloth, strings of river pearls, a great sea-green bronze mace that looks wet [CE 7.67.43–58: the mace; the colours are DESIGN] |
| DJY_A | CH_DURJAYA | — | ~54 | P3 | single | P3C05 | bronze mail over yellow silk, many gold ornaments, a garland, a bow [CE 7.108.39: he falls with all his ornaments; dress DESIGN] |
| DMK_A | CH_DURMUKHA | — | ~54 | P3 | single | P3C05 | dark iron mail over brown silk, one gold neck-ring, a bow [DESIGN] |
| AJP_A | CH_ANJANAPARVAN | — | ageless | P3 | single | P3C05 | iron mail over black hide, a sword dotted with gold, a mace with gold bands [CE 7.131.48–53] |
| ALY_A | CH_ALAYUDHA | — | ageless | P3 | single | P3C05 | a crown, black hide and bronze mail, a long sword, a mace, a plough-shaped weapon; a banner guarded by jackals and carrion birds [CE 7.151.14–19] |

---

## 3. GROUP SHEETS (ek image mein kai chehre — census mein 1 sheet)
| GROUP | Members | PARTS | Composition |
|---|---|---|---|
| GRP_KASHI | AMK_A, AML_A, AMK_C, AML_C | P1 | the two Kāśī princesses side by side, front and 3/4 views, bridal and widow costume variants |
| GRP_YAJA | YAJ_A, UPY_A | P1 | the two ritual priests at a fire altar, front and 3/4 |
| GRP_GANDHARVA | ANG_A, KMB_A | P1 | gandharva husband and wife beside a painted chariot |
| GRP_SVAYAMVARA_BRAHMINS | BRO_A, BRY_A | P1 | old and young brahmin in deerskins, front and 3/4 |
| GRP_EKACHAKRA | EKB_A, EKW_A, EKD_A, EKS_A | P1 | the brahmin family of four: father, mother, daughter and a small son (1.145.19) |
| GRP_UPAPANDAVA_BALA | UPB_PRA, UPB_SUT, UPB_SKR, UPB_STN, UPB_SSN | P2 | Draupadī's five sons as small boys in a row, each labelled; they leave Kāmyaka with Dhṛṣṭadyumna (3.23.46) [DESIGN: ages] |
| GRP_UPAPANDAVA | UPP_PRA, UPP_SUT, UPP_SKR, UPP_STN, UPP_SSN | P2,P3 | Draupadī's five sons in a row, each labelled, each resembling his father |
| GRP_LOKAPALA | YAM_A, VRN_A, KUB_A | P2 | three world-guardians on mountain peaks |
| GRP_PANCHALA | UTM_A, YDM_A | P3 | two Pāñcāla wheel-guards |
| GRP_MAUSALA_SAGES | VSM_A, KNV_A | P3 | two old sages (with Nārada NRD_A) |

---

## 4. EXTRAS — crowd type sheets (ek type = ek sheet; chehre generic)
| EXTRA | Type | PARTS | DNA |
|---|---|---|---|
| X_PRIEST_BLACK | Sarpasattra priests | P1,P3 | ritual priests in black robes, eyes red from smoke, shaved heads with tufts, holding ladles |
| X_BRAHMIN | Brahmins | P1,P2,P3 | brahmins of all ages in white cotton and deerskin, sacred threads, tufts |
| X_RISHI | Forest ascetics | P1,P2,P3 | gaunt ascetics with matted hair, bark cloth, water-pots |
| X_KING | Assembly kings | P1,P2,P3 | kings of many regions: varied turbans, silk, gold, armour |
| X_KSHATRIYA_ELDERS | Aged kṣatriyas | P1 | aged kṣatriyas (*vṛddhaiḥ kṣatriyaiḥ*, 1.94.67): white-bearded warriors in white cotton and old bronze, on chariots [DESIGN: dress] |
| X_COURTIER | Hastinapura court | P1,P2 | courtiers and ministers in white and saffron cotton |
| X_CITIZEN | Townsfolk | P1,P2,P3 | men, women and children of an Iron-Age town, hand-loom cotton, bare feet |
| X_FISHERFOLK | Dāśa settlement | P1 | fishermen and women, nets, shell ornaments |
| X_MAID | Palace maids | P1,P2,P3 | maids in plain coloured cotton, braided hair |
| X_SERVANT | Male servants | P1,P2,P3 | servants with water-pots, fans, torches |
| X_SOLDIER_KURU | Kaurava infantry | P1,P2,P3 | foot soldiers in red-and-black cloth, leather and bronze, spears and shields |
| X_SANGRAMAJIT | Karṇa's younger brother (4.49.7, 18) | P2 | a man of about fifty with an old charioteer's kind mouth and greying beard, plain bronze armour, a chariot with red horses and one simple umbrella [the red horses are CE; face and dress are DESIGN] |
| X_DUHSAHA | Duḥsaha, a brother of Duryodhana (4.56.19, 25–27) | P2 | a heavy man of about fifty with a short grey beard, a bronze cuirass over green silk, a bright garland and jewels, a bow [garland and jewels are CE, 4.56.18; the rest is DESIGN] |
| X_VIVIMSHATI | Viviṃśati, a brother of Duryodhana (4.56.19, 25–27; 4.58.1) | P2,P3 | a thin quick man of about fifty with a pointed beard, a bronze cuirass over blue-grey silk, a bright garland and jewels, a bow [garland and jewels are CE, 4.56.18; the rest is DESIGN] |
| X_SOLDIER_PANDAVA | Pāṇḍava infantry | P1,P2,P3 | foot soldiers in white-and-ochre cloth, leather and bronze, spears and bows |
| X_CHARIOTEER | Sūtas | P1,P3 | charioteers in short cotton, leather wrist guards, whips |
| X_CHARIOT_WARRIOR | Generic mahārathas | P1,P3 | armoured chariot archers with banners |
| X_YADAVA | Dvārakā folk | P1,P2,P3 | Yādava men and women in bright coastal silks |
| X_SOLDIER_VRISHNI | Vṛṣṇi army | P2 | foot soldiers and chariot-men of Dvārakā in blue-and-yellow cloth, leather and bronze, spears and bows [DESIGN: colours] |
| X_KUNINDA | Hill people of the Himavat | P2,P3 | Kirātas, Taṅgaṇas and Kuṇindas of Subāhu's country (3.141.25): undyed wool and hides, silver and turquoise, mountain horses and elephants [DESIGN: dress] |
| X_KRODHAVASHA | The Krodhavaśa rākṣasas | P2 | Kubera's guards of the lotus lake, a hundred thousand of them (3.151.10): big, broad, wide-eyed (3.152.14), in bright many-coloured gear with bright weapons: lances and spears (3.152.16), rocks (3.153.29) [DESIGN: painted leather, brass, beryl beads] |
| X_GANDHARVA_WARRIOR | Gandharva host | P2 | beautiful warriors in silver armour and pale silks |
| X_RAKSHASA | Rākṣasa host | P1,P2,P3 | huge rākṣasas, bald or wild-haired, hide and iron |
| X_NAGA | Nāga court | P2 | Nāga men and women with a faint scaled sheen, pearl ornaments |
| X_BHUTA | Śiva's followers | P2 | strange beings of many guises (bhūtas) and hunter-women |
| X_APSARA | Amarāvatī dancers | P2 | apsaras dancers in sheer silks |
| X_YAKSHA_GUARD | Kubera's guards | P2 | yakṣas of huge body, gold-coloured, red-eyed (3.158.27), with ears like spikes (3.158.36), swords girt (3.158.28), clubs, spears and axes (3.157.42); terrible to see when angry, quite still when their lord is pleased (3.158.32) |
| X_PITR | The Pitṛs with Yama | P2 | the ancestors, some embodied, some formless (3.42.9); [DESIGN] figures of light and shadow |
| X_DANAVA | The Nivātakavacas; the Dānavas | P2 | armoured Dānavas, all alike in shape, strength and shine (3.165.11), in many kinds of mail (3.166.13), with iron spikes, maces, pestles, axes, swords (3.166.14–15) [DESIGN: dull black iron, one same face] |
| X_KALAKEYA | The Paulomas and Kālakeyas of Hiraṇyapura | P2 | tall handsome asuras, always glad (3.170.2, 12): garlands (3.170.4), bright clothes and ornaments (3.170.16), crowns, mail and banners of every colour (3.170.35) |
| X_DANAVA_WOMEN | The women of the two cities | P2 | women in rich dress, running or sitting on the ground, hair loosened, garlands and ornaments slipping (3.169.23–25; 3.170.55–57); always from far away or from behind |
| X_DANAVA_PATALA | The Daityas and Dānavas of Pātāla | P2 | terrible beings who were beaten by the gods long ago and live under the earth (3.239.18): huge, dark as basalt, old gold on their arms, eyes wide open with joy (3.239.26), proud and tender with the man they made [DESIGN: seen only by fire, never whole] |
| X_MATSYA_COURT | Virāṭa's court | P2 | Matsya courtiers, guards, door-keepers |
| X_MATSYA_KIN | Śatānīka, Madirāśva, Sūryadatta, Viśālākṣa | P2 | fighting men of the king's own house, forty to sixty; Śatānīka, the king's younger brother, in dark iron faced with molten gold; Madirāśva all in iron plates; Sūryadatta in sun-bright gold with a hundred raised lotuses (4.30.10–13; 4.31.15) |
| X_SOLDIER_MATSYA | The army of the Matsyas | P2 | foot-soldiers, chariot-men, riders and elephant-men of a cattle country, green-and-ochre cotton, leather, bronze, round hide shields (4.30.28) [DESIGN: colours] |
| X_UPAKICHAKA | Kīcaka's brothers (105) | P2 | big perfumed brutal men resembling Kīcaka |
| X_SAMSHAPTAKA | Trigarta warriors, before the oath (Virāṭa Parva) | P2 | grim warriors with ash-marked foreheads |
| X_KALINGA | Kaliṅga host | P3 | Kaliṅga soldiers with elephants |
| X_WIDOW | The women of the Kurus | P3 | women of every age, sixteen to eighty, each in one single white cloth, hair loose, no ornaments, bare feet, faces burnt by one day's sun; they were never seen in the street before [CE 11.9.9–10; 11.18.2–3, 15]; the same faces as X_KURU_RANI |
| X_PANCHALA_WOMEN | The women of the Pāñcālas | P3 | twenty women of the south Pāñcāla houses in single white cloths with a thin red border, taller and browner than the Kuru women, copper in their hair; they come with Draupadī [CE 11.11.5; 11.16.15] |
| X_KARNA_WIVES | The women of Karṇa's house | P3 | seven or eight women between twenty and sixty in single white cloths, among them two old women of the charioteers' streets; they stand apart until somebody comes to fetch them [CE 11.21.6; 11.27.23] |
| X_DRONA_PUPILS | Droṇa's last pupils | P3 | young brāhmaṇas with matted hair and singed eyebrows, short white cotton girded high; they carry broken wheels, bows and lances on their shoulders and sing [CE 11.23.38–42] |
| X_ABHIRA | Cowherd robbers | P3 | rough cowherd raiders with staffs and slings |
| X_KAURAVA_BOYS | The hundred boys | P1 | many boys of 10–13 in fine cotton, adorned with varied ornaments (bhūṣitā bhūṣaṇaiś citraiḥ, 1.117.15; added 20 Dec) |
| X_KAURAVA_YOUTHS | The hundred, grown | P1 | many young men of about 16–20, Duryodhana's brothers, in fine cotton with gold ornaments, bows in hand (from the school montage of 1.123.7–8 on; added 21 Dec) |
| X_NEWBORN | Newborns | P1,P3 | swaddled newborns (generic) |
| X_NISHADA | Forest people | P1 | Niṣāda men and boys |
| X_CRAFTSMAN | Builders | P1 | masons, carpenters, lapidaries |
| X_KIMKARA | The Kiṃkaras of Maya's hall | P1 | the eight thousand rākṣasas who guard and carry Maya's hall (2.3.25): sky-going, terrible, huge-bodied, very strong, red- and tawny-eyed, with ears like shells, ready to strike (2.3.26) [DESIGN beyond that] |
| X_UTTARAKURU_GUARD | Gatekeepers of northern Harivarṣa | P1 | huge, very strong gatekeepers, glad and calm (2.25.8–13); beyond their gate only bright mist, for "with a human body nothing here can be seen" (2.25.12) [DESIGN: their dress] |
| X_ENVOY | Envoys (dūtas) | P1 | riders and runners carrying the king's word and bringing back tribute (2.28.47–53; 2.30.40–42) |
| X_MUSICIAN | Bards and drummers | P1,P2,P3 | bards, drummers, conch-blowers |
| X_PRISONER_KING | Jarāsaṁdha's captives | P1 | 86 captive kings in chains |
| X_KURU_BRIDE | Dhṛtarāṣṭra's daughters-in-law | P1 | young royal wives in silk and gold, gathered around Gāndhārī (2.52.27, 32) |
| X_KURU_RANI | The Kaurava princes' wives, years later | P2,P3 | queens of about thirty-five to fifty in heavy silk and gold (3.226.20; 3.227.23; 3.228.24; 3.231.8): the same women as X_KURU_BRIDE [DESIGN: the colours of Dhṛtarāṣṭra's house, black, crimson and gold] |
| X_GOPA | The king's cowherds, Samaṅga among them | P2 | herdsmen in short undyed cotton, staffs, flutes, brass bells, garlands on festival days; they sing, dance and play well (3.228.2; 3.229.7–8) |
| X_NARAYANA | The Nārāyaṇas, Kṛṣṇa's cowherd army | P2,P3 | tall well-made cowherds, all of Kṛṣṇa's build ("my equals in build", 5.7.16), dark-blue cloth, plain bronze helmets, long spears held upright; from behind any one of them could be he [DESIGN: dress] |
| X_GAVADHYAKSHA | The overseer of Virāṭa's cattle | P2 | a stout man of fifty-five in good cotton with a green border, a knotted tally-cord at the belt, a carved staff (4.33.7) [dress DESIGN] |
| X_MALLA | Wrestlers from every quarter | P2 | hundreds of huge wrestlers with lions' shoulders, waists and necks, scrubbed clean, proud (4.12.13–14); tight cloths in many colours, dust on the hands [DESIGN] |
| X_WEDDING_KINGS | The kings on their way to the wedding | P2 | eight or ten kings and hill princes in travelling silk and garlands, umbrellas over them (3.248.7; 3.249.6–8): a great bow, a golden chariot, a dark young man, a wide-eyed hill prince [DESIGN: no names on screen] |
| X_SAUVIRA_PRINCES | The twelve princes of the Sauvīras | P2 | twelve young princes who stand behind Jayadratha's chariot with banners in their hands; bright red horses (3.249.9–10); six of them go in with him (3.251.8) [DESIGN: ochre and silver] |
| X_SOLDIER_SINDHU | The army of Sindhu and Sauvīra | P2 | foot-soldiers, hillmen with big bows, riders, elephant-men with goads (3.249.11; 3.255.7–11) [DESIGN: ochre cotton, leather, round shields] |
| X_MINISTER | Duryodhana's old ministers | P2 | old men in good court silk, grey-haired, torn and dusty, their voices breaking (3.231.14) |
| X_GAMBLER | Gamblers of the dice hall | P1 | the gamblers (*kitava*) who fill the new hall at dawn (2.52.37); men of the court crowding round the dice [DESIGN beyond that] |
| X_SPY | Duryodhana's spies | P2 | lean sunburnt men got up as an ascetic, a salt-seller and a bangle-man, dust to the knees, sandals worn through, soldiers' eyes (4.24.5–6; the dress is DESIGN) |
| X_DEVA_HOST | The gods in arms | P1,P3 | the gods in the sky [1.218.30–37], each with his own weapon (Yama's staff, Kubera's śibikā, Varuṇa's noose, Śiva's vicakra, the Aśvins' blazing herbs, Tvaṣṭṛ's mountain, Mitra's razor-edged discus, bows and swords); gandharvas and yakṣas with them; the Maruts round Indra (1.225.7); faces kept in glare and smoke |
| X_DEVA_SABHA | The gods in Brahmā's hall | P1,P2 | gods and royal seers in attendance on Brahmā (1.91.3): calm faces, white and gold cloth, fresh garlands, no weapons [DESIGN: dress] |
| X_VASU | The eight Vasus | P1,P3 | eight gods of one family, their forms wasted and their lustre struck down (1.91.9): tall, hollow-cheeked, in faded pale silk and dull gold [DESIGN: dress] |
| X_VASU_VIPRA | The eight Vasus as brāhmaṇas | P2 | eight tall radiant brāhmaṇas exactly alike, in plain white, warm light on their skin like sunrise and firelight (5.183.12; 5.184.18) [DESIGN: dress] |
| X_TEN_COMMANDERS | The ten lords of the Kuru armies | P2 | ten great lords in mail, black deerskins bound on over it, garlands of muñja grass, each beside his banner [6.16.33–38]; the faces of the kings who have a sheet |
| X_SATYAKI_SONS | Sātyaki's ten sons | P3 | ten brothers of one face, sixteen to twenty-five, bright mail and banners of many colours [6.70.11; ages are DESIGN] |
| X_NAGA_RIDERS | Irāvat's horsemen | P2 | slim riders with a faint sheen on the skin, pearls at the ear, on many-coloured horses with gold crests [6.86.3–16; the riders' look is DESIGN] |
| X_KIRATA | Two mountain hunters (kirāta) | P2 | in Vidura's true story of the honey (5.62.20–26): hides and rough undyed wool, bows of cane, bare feet on rock; seen only from behind or from far off; they climb down for the honey and do not come back up (never shown falling) [dress is DESIGN] |
| X_SUBALA_BROTHERS | Six sons of Subala | P2,P3 | six Gāndhāra riders with Śakuni's nose, wool cloaks over leather mail, on fine young horses [6.86.22–24, 37; the look is DESIGN] |
| X_LAMP_BEARERS | The ride by night | P2 | men with golden lamps of scented oil, bards, men in tunics and turbans with canes who softly part the crowd [6.93.29–32] |
| X_PHYSICIANS | Army surgeons | P3 | seven old men in clean undyed cotton with covered trays of bronze tools [6.115.51; number and dress are DESIGN] |
| X_SWORN_MEN | The sworn men (saṁśaptakas) | P3 | five brothers and their thousands, each beside his own fire: clothes of kuśa grass, bright mail, limbs rubbed with ghee, girdles made of bowstring [CE 7.16.17–24]; glad, quiet faces; the same men as X_SAMSHAPTAKA, a year older, without ash (VOX_U113) |
| X_SOUTH_FOOT | The foot-soldiers of the south | P3 | Pāṇḍyas, Coḍas and Keralas, tall and good to look at, broad chests, long arms, wreaths on the head, reddened teeth, cloths of many dyes, dusted with fragrant powder, a sword at the belt and a noose in the hand; beside them Āndhras with quivers and bows and long hair [CE 8.8.14–18] |
| X_MEAT_HUNTERS | The hunters who feed Bhīma | P3 | four men of the forest, tired under loads of meat on long poles: an old one who frowns, a father, his son of about fifteen, a talker; leaf-brown cotton, bare feet, knives, no malice in any face [CE 9.29.22–40; the four are DESIGN] |
| X_GANDHARA_RIDERS | Śakuni's horsemen | P3 | lean riders of the north-west in wool cloaks over quilted cotton, on lean fast horses, each with a long bright lance; the same faces every time, fewer and fewer [CE 9.22.29, 55; 9.23.1; the look is DESIGN] |
| X_LAST_FOOT | The twenty-one thousand | P3 | foot-soldiers of many lands in one long line, cloths of every dye, wreaths, hill wool, leather, red teeth, long hair, everything the war has shown side by side; no elephant, no horse, no car behind them; calm [CE 9.18.37–38] |
| X_CAMP_ELDERS | The old men who guard the women | P3 | thin grey court elders and door-keepers with long canes, dirty ochre cloths, hands joined; some carry white beds with costly covers on their heads [CE 9.28.63–70; 9.61.5–6] |
| X_CAMP_SLEEPERS | The Pāñcālas and Somakas asleep | P3 | tired young and old fighters on mats and low beds in white cloths, mail and yokes laid in neat heaps, happy faces, open mouths, hands on the shoulders of brothers; never shown again after they wake: only heard [CE 10.3.25; 10.5.11; 10.8.11] |
| X_CAMP_GUARDS | The men of the gate and the middle post | P3 | guards of the great camp asleep on their feet or beside a low fire, spears leaning together [CE 10.8.22, 38, 95] |
| X_DHD_WOMEN | The women of Dhṛṣṭadyumna's house | P3 | six or seven women of Pāñcāla in night linen with loose shawls, a small lamp between them, hands pressed on their own mouths, wide eyes [CE 10.8.22–23, 26, 29–30] |
| X_PARISHADA | Śiva's companions by night | P3 | a glad crowd with golden light on it, never twice the same: people with the heads of birds, lions, horses, deer; faces like conches and garlands of conches; matted, shaven, crowned, turbaned; dusty, muddy, all in white cloths and white garlands; drums, bells, banners; they dance, leap and laugh; every one has a name and a dignity of its own [CE 10.7.15–48]; the crowd of the camp's unseen people (S49) come to its own |
| X_SHALYA_BROTHER | Śalya's younger brother | P3 | a warrior of about fifty with Śalya's nose and broad pale chest, clean-shaven, Madra armour, a bow [CE 9.16.59–63: young, his brother's equal in all virtues; the face is DESIGN] |
| X_SHALVA_LORD | The last king of Śālva | P3 | a king of about forty-five, sun-browned, gold on the brow, bow in hand, high on a great elephant like the sun on the eastern hill [CE 9.19.1–5; the face is DESIGN] |
| X_KARNA_BROTHERS | Three brothers of Karṇa | P3 | charioteer's sons of forty-five to fifty-five, one with greying curls, one bald, one with a boy's face, Adhiratha's broad nose on all three, plain good bronze mail, no crowns [CE 7.31.58–60: they fall before his eyes; the look is DESIGN] |
| X_RED_PRINCES | The princes of the wheel | P3 | very many princes of sixteen to twenty, all in red clothes with red ornaments and red flags, garlands of gold, sandal and aloe paste on the limbs, gold-worked banners [CE 7.33.13–16; the ages are DESIGN]; Rukmaratha, who speaks (7.44.10): VOX_U107 |
| X_AVANTI_TWO | Vinda and Anuvinda of Avanti | P3 | two brothers of about fifty-five, glad in battle, golden banners, the younger one with a mace [CE 7.74.17–29; faces DESIGN] |
| X_AYUS_TWO | Śrutāyus and Acyutāyus | P3 | two brothers of about sixty, one long lance, one spear, dark bronze mail, never more than an arm's length apart [CE 7.68.7–24; the look is DESIGN] |
| X_KAURAVA_BROTHERS | The hundred, in the war | P3 | the men of X_KAURAVA_YOUTHS at about fifty-four: heavy good-looking princes in many kinds of mail, garlands and gold, all with one family brow |
| X_DOOR_YOUTH | The young door-keeper | P3 | a youth of eighteen with earrings, a sword at the belt and mail; he goes down on both knees and bows his head to the ground [CE 7.58.30–31] |
| X_BATHERS | The king's bath-men | P3 | one hundred and eight young men, freshly bathed, in white cloth, golden jars full of water on their shoulders [CE 7.58.8] |
| X_SEERS_DRONA | The seers who come for Droṇa | P3 | the Fire in front as a lean red-haired man; behind him seven very old men in bark, Bhāradvāja with Droṇa's own nose and brow; at their feet a crowd of tiny ascetics no bigger than a thumb who drink sunbeams; no glow: they stand between burning cars and nobody runs into them [CE 7.164.86–88; the look is DESIGN] (VOX_U110) |
| X_UMA_CHILD | The child in Umā's lap | P3 | a small boy of about two with five little tufts of hair [CE 7.173.59: *pañcaśikhaṁ bālam*], bare arms, one hand lifted; seen past his mother's shoulder, his face turned away; he is a child like any child [DESIGN] |
| X_BOODHA_SAINIK | The old soldier, his son and his grandson | P3 | three foot-soldiers of the eastern army with the same crooked eyebrow: a bent man of about seventy in mail too big for him over an old cloth, his son of forty-five, a boy with no beard yet; on the fourteenth night all three carry lamps and no weapon [DESIGN; first in series S42] |
| X_DO_SAKHA | The two friends with one red thread | P3 | two men of about thirty-five who grew up in one courtyard, one in the eastern army, one in the western; plain leather, the same faded red thread on the right wrist [DESIGN; first in series S42] |
| X_NAGADA_WALA | The drummer of the western line | P3 | a broad man of about fifty with thick forearms, behind a war-drum wider than a man, lashed to a cart [DESIGN; first in series S42] |
| X_MOURNERS | The people at the bed of arrows | P2 | girls with sandal powder, parched grain and garlands, women, children, old men, watchers; musicians, actors, dancers, common people [6.116.3–4] |
| X_ASHVINS | The Aśvins | P1 | the twin gods who come when Mādrī thinks of them (1.115.16): two identical radiant youths, seen only as two equal dawn lights with the outline of two young men side by side [DESIGN] |
| X_PRATIPA_QUEEN | Pratīpa's queen | P1 | one old queen in plain white, at tapas beside her husband (1.92.17) |

---

## 5. CREATURES, ANIMALS & DIVINE-VFX ELEMENTS
| CRE | Being | PARTS | DNA |
|---|---|---|---|
| CR_HORSE_WHITE_ARJUNA | Arjuna's white gandharva horses | P1,P2,P3 | four silver-white horses with golden garlands, like white clouds, swift |
| CR_HORSE_UTTARA | Uttara's horses | P2 | four white horses like silver, garlands of gold on the neck (4.33.17; 4.36.3); from 4.41 on they draw Arjuna |
| CR_HORSE_SAINYA_SUGRIVA | Kṛṣṇa's horses | P1,P2,P3 | Kṛṣṇa's four chariot horses: in front Sainya, dappled grey, and Sugrīva, pale bay; behind them Meghapuṣpa and Balāhaka, both dark grey; gold harness [all four and their places: 10.13.2; Sainya and Sugrīva alone are named in 2.2.13 and 3.23.45; the same four in every part; the colours are DESIGN] |
| CR_HORSE_WAR | Generic war horses | P1,P2,P3 | Iron-Age war horses, lean, leather tack |
| CR_HORSE_KARNA | Karṇa's horses | P3 | four horses white like pale clouds, well fed, freshly bathed, in harness of bright gold [CE 7.2.26]; killed on the fourteenth day (7.108.33) |
| CR_HORSE_DRONA | Droṇa's red horses | P3 | four blood-bay horses, long black manes, plain old harness [CE 7.63.30; 7.165: the red horses] |
| CR_HORSE_ABHIMANYU | Abhimanyu's horses | P3 | four tawny horses, three years old, lean and quick, gold harness [CE 7.22.26; 7.35.9] |
| CR_HORSE_SATYAKI | Sātyaki's horses | P3 | four silver-white Saindhava horses, on the fourteenth day bathed and hung with garlands of gold [CE 7.22.2; 7.87.54–56, 65] |
| CR_HORSE_YUDHISHTHIRA | Yudhiṣṭhira's horses | P3 | four horses white as ivory with black tails, gold nets on the breast, very gentle; he drives them himself on the last day; they fall at noon, not shown close [CE 7.22; 8.69.26; 9.15.46; 9.16.24] |
| CR_HORSES_722 | The horses of all the kings | P3 | one long row of chariot teams, each in its own colour: antelope-brown, parrot-green cloth, cloud-black, cochineal red, copper, dappled, smoke of straw, white with black necks, peacock-neck, jay-blue, dove-grey, rainbow, starry, pied with white feet [CE 7.22.2–60] |
| CR_ELEPHANT_WAR | War elephants | P1,P2,P3 | Indian elephants with rope-and-leather howdahs, bells |
| CR_ELEPHANT_BHIMA | The elephant Bhīma rides on the sixteenth day | P3 | a huge fierce bull elephant harnessed by the rules, in a coat of iron set with splendid jewels: it looks like the night sky of autumn with its stars; from far like a hill with the sun just up behind it [CE 8.8.21–24] |
| CR_ELEPHANT_SHALVA | The elephant of the king of Śālva | P3 | the last great war elephant: a huge old bull of the Bhadra breed, like Airāvata, one tusk short, a net of gold, harnessed by men who know the books [CE 9.19.2–4; the tusk and the net are DESIGN] |
| CR_SUPRATIKA | Bhagadatta's elephant | P3 | colossal old bull elephant, painted tusks, chain armour |
| CR_DEER_KINDAMA | Kindama and his mate | P1 | a stag and a doe in a spring forest |
| CR_TIGER | Tiger at Śataśṛṅga | P1,P2 | Himalayan tiger prowling at a cave mouth |
| CR_LION | The lion of the inner court | P2 | a big maned lion, seen only as a shadow on a torch-lit wall (4.12.27–28) [the shadow: DESIGN] |
| CR_COBRA | Black cobras | P1 | black snakes (*kṛṣṇasarpa*, 1.55.12), angry, sharp-fanged and very venomous (1.119.36) |
| CR_CROCODILE | Crocodiles | P1 | mugger crocodiles in shallow water |
| CR_DOG_HUNT | The servant's dog | P1 | lean village hunting dog |
| CR_DOG_DHARMA | The dog at Mahāprasthāna | P3 | lean patient dog, tawny, intelligent eyes |
| CR_ASHVASENA | Takṣaka's son | P1,P3 | large dark serpent with a hooded head and gold-flecked eyes |
| CR_ASHVASENA_MOTHER | Aśvasena's mother | P1 | a great dark she-serpent, rising into the air with her young son half-swallowed, tail last (1.218.6–7) |
| CR_SERPENT_BOW | The two serpents of the lake | P3 | two great serpents under clear water in a round lake bright as the sun's disc, one dark and terrible, one with a thousand hoods breathing flame; they stretch and tighten into a great bow and one arrow [CE 7.57.64–73] |
| CR_SNAKES_SATTRA | Falling serpents | P1,P3 | white, black and blue snakes of all sizes |
| CR_SHARNGAKA | Jaritā's four chicks | P1 | four unfledged chicks in a hollow tree |
| CR_BOAR_MUKA | Giant boar (Mūka, son of Diti) | P2 | a wondrous boar, dark as a rain-cloud, its body vast and hard as rock (3.40.7, 12, 14); dying, it takes again a terrifying rākṣasa form (3.40.16) |
| CR_AIRAVATA | Airāvata, Indra's elephant | P2 | a huge white elephant with four tusks, like Kailāsa with its peaks, at the gate of Amarāvatī (*sitaṁ … caturdantaṁ kailāsam iva*, 3.43.36); Indra rides on its head (3.42.13) |
| CR_DEVARATHA | Indra's chariot, driven by Mātali | P2 | a divine chariot made of māyā, "that steals the eye", drawn by ten thousand bay (*hari*) horses swift as wind (3.43.7); swords, spears, maces, darts, lightning, thunderbolts on wheels; huge fiery-mouthed nāgas like white cloud-peaks (3.43.4–6); the banner Vaijayanta, deep blue like a blue lotus, on a bamboo staff adorned with gold (3.43.8); it thunders like a great cloud and tears the clouds (3.43.3); in the wars of Arjuna's tale the hair of the same *hari* horses (3.170.15) shines like a peacock's (3.165.12; 3.169.23) |
| CR_KUBERA_RATHA | Kubera's chariot | P2 | like a mass of dark cloud, tall as a mountain peak (3.158.23), yoked with gāndharva horses, clear-eyed, covered with many jewels, that seem to swim ahead like arrows (3.158.24–25), dragging the clouds and drinking the wind (3.159.32) |
| CR_SUPARNA | Suparṇa taking a great nāga | P2 | seen only in parts and never whole: one wing as wide as a valley, a claw, a hooded serpent as long as a river lifted out of a lake (3.157.14) [DESIGN: gold-brown feathers] |
| CR_RAUDRA_PURUSHA | The being of the Raudra weapon | P2 | a man of light and heat: three heads, three mouths, nine eyes, six arms, hair like the sun and fire, great serpents with flickering tongues about the heads (3.170.39); the same tall dark figure that stood beside Arjuna at P2C02S11 (3.41.20–22); seen only through heat [DESIGN] |
| CR_NARAYANA_LIGHTS | The lights of Nārāyaṇa's weapon | P3 | a second sky of burning things: thousands of arrows with fire at the point like serpents with flaming mouths, lights like stars in a clean sky, balls of black iron, discs with razor edges like small suns [CE 7.170.16–19] |
| CR_PYTHON | Nahuṣa as python | P2 | mountain-sized python with turmeric-yellow skin and patterned markings, coils like the discs of sun and moon, a cave-like mouth with four fangs, copper-red blazing eyes, a tongue that licks the corners of the mouth, a hissing breath like a threat [CE 3.175.12–15] |
| CR_CRANE | The Yakṣa's crane | P2 | a white heron-like crane (*baka*) standing on one leg in clear shallow water among lotuses, perfectly still, a dark calm eye with a bright point in it |
| CR_DEER_ARANI | Deer with fire-sticks | P2 | a very large, noble deer (*mahāmṛga*, 3.295.9), two pieces of fire-wood and a churning-stick caught in one antler, a dark calm eye with a bright point in it, no fear |
| CR_DVAITAVANA_DEER | The last deer of Dvaitavana | P2 | a few thin spotted deer and one old stag with a broken tine, trembling, wet-eyed (3.244.2–4); in the dream they stand like people, close together; their mouths do not move when they speak [DESIGN] |
| CR_MONGOOSE | Half-golden mongoose | P3 | mongoose whose head and half its body are golden |
| CR_OWL_CROWS | Owl and crows | P3 | thousands of crows asleep in a banyan with a thousand branches, each on its own perch; one great owl, tawny brown, yellow-green eyes, long beak and claws, that makes itself soft like a bird about to settle; at the end only feathers coming down [CE 10.1.34–42] |
| CR_JACKAL | Jackals | P1,P2,P3 | jackals (omen) |
| CR_VULTURE | Vultures and crows | P2,P3 | vultures and crows (omen and battlefield) |
| CR_CARRION_BIRDS | Birds over the field | P3 | only wings: shadows that go over white cloth, a slow beating of air above a face, a far ring in a grey sky; never on the ground, never near a body [CE 11.17.13; 11.24.22: "fans of wings"] |
| CR_COW | Cattle | P1,P2,P3 | humped zebu cattle |
| CR_HOMA_CALF | The calf of the sacrificial cow | P3 | a small white calf with a string and a bronze bell round the neck, grazing alone at the edge of grass; never shown hit, never shown lying [CE 8.29.33; the colour and the bell are DESIGN] |
| CR_WHITE_SERPENT | Serpent leaving Balarāma | P3 | great white serpent sliding into the sea |
| CR_IRON_BHIMA | The iron Bhīma | P3 | a life-size statue of dark hammered iron in Bhīma's exact likeness and build, made long ago for Duryodhana's mace practice (9.32.4, 11.11.27) |
| CR_GATE_BEING | The being at the camp gate | P3 | a colossal figure blocking the camp gate, lit as if by sun and moon at once; a tiger skin dripping blood, a black antelope skin over one shoulder, a living serpent for a sacred thread, great snakes coiled as armlets on long thick arms holding many weapons; a fanged gaping mouth, the face ringed by tongues of real fire, countless eyes over the body; out of the rays of its fire come Hṛṣīkeśas by hundreds and by thousands, with conch, discus and mace, each with the calm face of KRS_B in light, until the sky is no sky any more (10.6.3–17); nobody says a name for it |
| CR_STAR_DEER | The deer among the stars | P3 | the sacrifice become a deer, an arrow in its heart, running across the night sky as a figure of stars, and behind it, bow in hand, a tall figure of stars that never comes up with it [CE 10.18.13–14] |
| CR_TWO_FIRES | The two Brahmaśiras over the river | P3 | two suns of white-gold flame low over a grey river at noon, one born from a reed, one from an arrow, leaning towards each other, meteors falling round them, the whole sky full of garlands of flame; between them two old men with empty hands [CE 10.13.20; 10.14.7–15] |
| CR_APE_BANNER | Ape on Arjuna's banner | P1,P2,P3 | a divine monkey with the marks of a lion and a tiger, at the top of a golden flagstaff, as if roaring (1.216.12–13); great bhūtas on the banner (1.216.14) |
| CR_GARUDA_BANNER | Kṛṣṇa's Garuḍa banner | P1,P2 | golden Garuḍa emblem on Kṛṣṇa's own chariot |
| CR_FISH_TURTLE | Boiling lake life | P1 | dead fish and turtles floating |
| CR_GARUDA_BIRDS | Garuḍa-birds at Khāṇḍava | P1 | great birds of Garuḍa's kind with vajra-like wings, beaks and claws, diving from the sky (1.218.19–20) |
| CR_INDRA_CHARIOT | Jarāsaṃdha's chariot, once Indra's | P1 | the chariot Indra gave to Vasu, Vasu to Bṛhadratha, and so to Jarāsaṃdha (2.22.27); Indra and Viṣṇu rode it in the Tārakāmaya war (2.22.16); bright as molten gold, hung with nets of small bells, sounding like a thundercloud (2.22.17); divine horses fast as the wind (2.22.20); a god-made banner that never catches on trees, seen from a yojana, bright as a rainbow (2.22.21, 25) |
| CR_GARUDA | Garuḍa on the banner | P1 | Garuḍa himself, eater of snakes, come when Kṛṣṇa thinks of him; he sits on the chariot's banner with the open-mouthed, loud-voiced beings of the banner; hard to look at, blazing like the midday sun (2.22.22–24) [DESIGN: his form] |
| CR_ELEPHANT_INDRA | Indra's white elephant | P1 | a huge white elephant, Indra's mount at Khāṇḍava (*pāṇḍuraṁ gajam*, 1.218.28) |
| CR_CAMEL | Nakula's treasure camels | P1 | ten thousand young camels carrying the treasure of the west, hardly (2.29.17) |

---

## 6. AAPKE 12 BANE HUE CHARACTERS — MAPPING PROTOCOL
1. Har image ka naam bataiye (kaun hai, kis umar/scene ke liye banaya).
2. Main use **ek LOOK ID** se map karunga (jaise "Bhishma old" → `BHS_C`).
3. Agar aapki image is DNA se alag hai (rang, daadhi, kapde) — **image jeetegi**, main DNA text ko image ke hisaab se badal dunga. Bas ek shart: CE ke virodh mein nahi (jaise Kṛṣṇa ka mor-pankh, Bhīma ka saanwla rang, Śakuni ka langdaana — ye CE ke saath nahi chalte).
4. Har LOOK ki sheet = **turnaround (front · 3/4 · profile · back) + 3 expressions (neutral · rage · grief) + 1 full-body costume**, plain mid-grey background, same lighting. Prompt templates `01b_Cast_Census_GENERATED.md` mein hain.
