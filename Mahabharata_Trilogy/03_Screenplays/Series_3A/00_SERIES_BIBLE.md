# Series 3A · the series bible

What is only in the 3A series (S50–S65), not in the films. Everything else comes from `04_Production` (looks, places, voices) and `07_Continuity_Bible`. A look, place or extra already fixed for an earlier series is in `../Series_1A/`, `../Series_1B/`, `../Series_2A/` or `../Series_2B/00_SERIES_BIBLE.md` and is used again as it is. The rule is the same: CE first; **[DESIGN]** where the CE is silent; once fixed, always the same.

## 1. The rules of the series

The seven rules of the 1A series bible hold (the CE sets the length; every verse is heard or seen; only CE lines are spoken; the CE's order; a finished film shot is shown again as the same shot; the frame has its own light; two picture styles), the four of 2A and the four of 2B. For 3A, four more:

1. **Three tales are weapons (S50, S51, S52).** They are told on the last day of Karṇa's life, by people who want something: a king who needs a driver, a driver who wants to wound, a friend who must stop a sword. The tale is never only a tale: once in each episode the camera goes back to the one it is told to, or to the one it wounds without knowing it. [DESIGN]
2. **S53–S64 are one river.** One traveller, Balarāma, walks up the Sarasvatī while others fight; one storyteller, Vaiśampāyana, tells it to Janamejaya; each episode is one bathing-place and begins with the same thing: a white-clad man takes off his sandals and puts one foot into cold water. [DESIGN] He never says what he thinks of the war. The motto is Arundhatī's: twelve years that were like one day (9.47.36–37).
3. **Long lists are not cut and not recited.** The companions and the Mothers (S59, S60) have hundreds of names. They are heard, sung softly by many voices; each name that has a picture gets one face, with dignity, never as a joke and never as a horror.
4. **Build:** `python3 -I ../Series_1A/tools/build_series.py --series 3A [S50 …]`. The hand-written sources are in `src/`; never edit the built files.

## 2. New characters and looks

Ages are for people whose age the story needs. Gods and seers are "ageless".

| LOOK | CHAR | LOOK NAME | AGE | LOOK DNA | IN |
|---|---|---|---|---|---|
| HRI_A | CH_HARI_TARAKAKSHA | Hari, son of Tārakākṣa (8.24.23–26) | ~20 | the face of the three brothers, younger and without their laughter; plain gold cloth torn at the sleeve, a friend's blood washed out of it; wet hands [DESIGN] | S50 |

## 3. New places

| ID | NAME | WHAT | IN |
|---|---|---|---|
| LOC_MRITA_VAPI | The pool that brings back the dead (8.24.24–27) | in the lowest court of the golden city: a round stepped well of dark stone, black water without a wave, no lamp; those who come out stand in line on the stairs, dripping [DESIGN] | S50 |
| LOC_LOKA_SHILPA | The empty field where the gods build the car (8.24.66–114) | a plain as wide as the sky, with nothing on it; later the earth rolled out on it like a carpet, sun and moon leaning against nothing, four white horses, evening light that does not end [DESIGN] | S50 |
| INL_KAKA_HAMSA | The shell-coloured sea of Śalya's tale (8.28.9–54; film F13) | a beach, a house whose every door opens to the sea, one island with three trees; colours of the inside of a shell: rose, green, milk; over the open sea the shell colours go and it is only blue [DESIGN, as in the film] | S51 |
| S52 | कौशिक की उँगली | 8.49.30–56 | 23:10 |
| INL_BALAKA_KAUSHIKA | The wall of the king's tent, opened (8.49.34–56; film F24) | in the film a shadow play of hands on cloth; here the cloth has depth: black figures without faces before one colour of light: red for the hunter, green for Kauśika, yellow for the wedding; a hut, a pool, a wood, two rivers that meet [DESIGN] | S52 |

## 4. New extras, creatures and props

| ID | WHAT | IN |
|---|---|---|
| CR_LOKAPALA_ASHVA | The four guardians of the world as horses (8.24.74; as the four Vedas, 24.103): four white horses; one strikes lightning from its heels, one has wet heels that never dry, one has no shadow, one leaves gold dust where it treads; in the wind one sees letters in their manes [DESIGN]. Their knees are the finished shot `P3C06S27-05` | S50 |
| CR_DASHA_NAGA | Ten lords of snakes, Dhṛtarāṣṭra first (8.24.72): they twist into one straight pole like a rope [DESIGN] | S50 |
| CR_KAKA | The crow of the leavings (8.28.11–54): glossy black, red-eyed (28.29), so fat that he must lean back to sit; walks with his toes out like a minister; wet and thin at the end [DESIGN] | S51 |
| S52 | कौशिक की उँगली | 8.49.30–56 | 23:10 |
| CR_HAMSA_MANASA | The one swan who does not laugh (8.28.27–54): white, long-necked, a little weed on one foot; listens with his head on one side [DESIGN] | S51 |
| S52 | कौशिक की उँगली | 8.49.30–56 | 23:10 |
| CR_HAMSA_GANA | The swans from Mānasa (8.28.14–21): splinters of frost on their wings; they laugh with their faces under water [DESIGN] | S51 |
| S52 | कौशिक की उँगली | 8.49.30–56 | 23:10 |
| CR_KAKA_GANA | The crows in the trees (8.28.30–38): the noisiest public in the world [DESIGN] | S51 |
| S52 | कौशिक की उँगली | 8.49.30–56 | 23:10 |
| X_VAISHYA_DANI | The merchant by the sea (8.28.9–10): round, clean, steps over ants [DESIGN] | S51 |
| S52 | कौशिक की उँगली | 8.49.30–56 | 23:10 |
| X_VAISHYA_PUTRA | His small sons (8.28.11–16): one smaller than the other; the youngest carries the dented brass bowl [DESIGN] | S51 |
| S52 | कौशिक की उँगली | 8.49.30–56 | 23:10 |
| X_BALAKA_GRIHA | Balāka and his house (8.49.34–40): shadows only; he with tired shoulders; two old blind ones side by side on the threshold, two sticks against the wall; they lift their faces and smell the air [DESIGN] | S52 |
| CR_GHRANACHAKSHU | The beast whose nose was its eye (8.49.36–40): a shadow, large and quiet; smooth where eyes should be; behind it a path on which nothing grows [DESIGN] | S52 |
| X_KAUSHIKA_SANGAMA | Kauśika where the rivers meet (8.49.41–46): a shadow, very straight, one finger. Not the Kauśika of S27 (look KSK_A) | S52 |
| X_VANA_CHHIPE | The people who hide in the wood (8.49.43–45): shadows; the last is a child with a clay horse on a string [DESIGN] | S52 |
| X_DASYU_CHHAYA | The robbers (8.49.43–45): three large shadows and more behind them; they never run [DESIGN] | S52 |

**The three tops [DESIGN], S50:** iron, silver, gilt, each with its own humming note; toys of the boy Duryodhana, from the chest of S44.

**In S50 the golden city is Tārakākṣa's and the iron one Vidyunmālin's (8.24.18); in S49 it is the other way round (7.173.53).** The extra `X_TRIPURA_LORDS` wears the metal of the episode.

## 5. The episodes

Built from `src/` by `tools/build_series.py --series 3A`. The verse range is every verse of the episode's cards.

| Ep | Title | CE | Length |
|---|---|---|---|
| S50 | तीन नगर, एक बाण | 8.24.1–156 | 61:30 |
| S51 | एक सौ एक, और एक | 8.28.9–54 | 23:55 |

The card ranges are in `06_Story_Design_P05-18/STORY_DESIGN_3A_Karna_Shalya_Sauptika.md`, series table.
