# A1_DECISIONS: independent decisions of the Production Brain
id: MB-A1 · version: 1.1 · date: 2026-12-05 · status: READY
Each item gives the decision, why, what was rejected, and what a veto costs. The owner's 1 Dec decisions [O] are kept unchanged.

## Owner updates, 5 Dec (these override the items below)
- **U1. Translate first (replaces D14).**
  - Every CE unit is translated into Hindi, in parva order, in `01_Research/anuvad_hi/`.
  - Each parva's script is strengthened only after that parva is translated.
  - Q1 (moments outside the CE) is decided after the translation.
- **U2. "Almost the whole Mahābhārata" (extends D2).**
  - The trilogy carries every important event of the main story, and the war books grow most.
  - Brain's recommendation:
    - Embedded stories: the ones that mirror the main story are told inside the films. Examples are Nala after the dice, Sāvitrī and Rāma during the exile, and Śakuntalā and Yayāti in the lineage.
    - The other embedded stories become companion films.
    - The Śānti and Anuśāsana teachings become a "शरशय्या" series framed by Bhīṣma on the arrow-bed.
  - Runtimes are fixed only after the translation.
- **U3. Only Kṛṣṇa's look is locked (narrows D5 and A0 §4).**
  - There is no size limit on the cast: a full register is built from the CE (370 speaker names [V]), plus named non-speakers, functional roles and animals.
- **U4. Teaser and trailer first, with full effort (extends D9, D12 and D13).**
  - Their reach decides the pace. The owner may buy a Google AI Ultra plan after the trailer; this replaces MB2 rule 11 for that one purchase only.
- **U5. Sanskrit always with its meaning (extends D10).**
  - For a key verse, the same voice speaks the Hindi meaning right after the Sanskrit.
  - A single ritual word gets a subtitle.
  - In every dub the Sanskrit stays and the meaning is spoken in that language.
- **U6 (new). Dubbing.**
  - Hindi is the original.
  - Dub order:
    1. English, Telugu, Tamil.
    2. Bengali, Marathi, Kannada, Malayalam.
    3. Indonesian.
  - Dubs are added as audio tracks on the same YouTube video where the channel has that feature [?].
  - The teaser and trailer are dubbed first, because they are cheap. Their reach per language decides the film dubs.
- **U7 (new). Agent access.**
  - SOUND and QC_INSPECTOR call ElevenLabs through a local wrapper with a character cap per task and a ledger. The key stays in its key file.
  - No agent gets the browser. Flow, Vids and Flow Music stay with the DIRECTOR.

**D1 Canon and adaptation.**
- The CE constituted text is the only source of story fact.
- Each line carries an id, one speaker, a CE reference and a flag:
  - V: meaning checked line by line;
  - NR: dramatised meaning;
  - M: unchecked, never shipped;
  - मान्यता: anything outside the constituted text (star passages, App. I, later tradition). It is spoken once, labelled ("परंपरा के अनुसार…"), and never staged as fact.
- The Hindi is our own. Recited Sanskrit uses the CE reading, as short quotations.
- *Why:* one auditable text; famous beliefs are named honestly.
- *Rejected:* a vulgate base.
- *Veto cost:* about 15 scenes change, and the disclaimer softens.

**D2 Split and runtimes.**
- Keep the three films as written:
  - भाग १: प्रतिज्ञा और सभा (Ādi-Sabhā), 3:01, 7 chapters;
  - भाग २: वन और शंख (Āraṇyaka-Udyoga), 3:05, 8 chapters;
  - भाग ३: कुरुक्षेत्र और स्वर्गारोहण (Bhīṣma-Svargārohaṇa), 3:58, 10 chapters.
- The full read (D14) may add at most 45 min, mainly the arrow-bed teachings.
- *Why:* the war books carry the payoff and the action.
- *Rejected:* three 3-hour films (cuts about 1 h); 18 parva films (no shape).
- *Veto cost:* STRUCTURE is rewritten (2 sessions).

**D3 Spine: प्रश्न, the question.**
- The questions:
  - Draupadī's question in the hall (2.60.7);
  - the Yakṣa's questions (3.297);
  - Arjuna's questions in the Gītā (6.23-40);
  - Yudhiṣṭhira refusing to leave the dog (17.3.7).
- Frame: Vaiśampāyana tells Janamejaya at the snake sacrifice. It opens Film 1 and closes Film 3.
- Themes: dharma under pressure, binding vows, the price of victory.
- *Why:* every film peaks on a moral question, not only a fight.
- *Rejected:* a revenge spine.
- *Veto cost:* low.

**D4 Tone.**
- Reverent, grounded, restrained.
- Gods are real actors and stay calm. Violence is implied. Humour only where the CE has it (Virāṭa).
- *Rejected:* stylised hyper-violence.
- *Veto cost:* low.

**D5 Cast.**
- Locked assets win (A0 §4); our 144-character spec fills the rest.
- Tiers: about 12 hero, 30 major, 50 minor, and crowd.
- Age and costume phases are approved variants of one locked face.
- Portraits are made in production order, starting with the P1C01 cast: Śantanu, Gaṅgā, Devavrata, Satyavatī, the fisher chief, Vaiśampāyana, Janamejaya.
- Draupadī is regal and glamorous (crimson-gold silk, temple jewellery), always dignified.
- *Why:* identity is rule 1, and portraits are free.
- *Veto cost:* only order and tiers change.

**D6 Voices.**
- The locked narrator voice is Vaiśampāyana and carries all narration.
- Sañjaya speaks as a character, opening and closing each war day.
- Kṛṣṇa takes the Arjun voice [O].
- Every other role gets three candidates within voice families.
- *Why:* one narrator for 10 hours.
- *Rejected:* Sañjaya narrating the war.
- *Veto cost:* about 200 voice-over lines change voice.

**D7 Look.**
- Indian epic realism [O]: real skin, silk, gold, sandstone. The Iron Age only in the disclaimer.
- One prompt tail and one grade per film, frozen with the model version.
- Colour script:
  - Film 1: ivory-gold courts, ending in the firelit crimson dice hall.
  - Film 2: monsoon greens, Virāṭa's festival colours, steel-blue Udyoga.
  - Film 3: dust ochre, blood-orange sunsets, night teal, ash-white after the war, Himalayan white at the end.
- Positive words only, so `look_india.py` will be rewritten.
- *Rejected:* one flat grade.
- *Veto cost:* cheap now, expensive after portraits.

**D8 Action.**
- Violence is built through editing and sound: volleys, charges, dust, banners, reactions, slow-motion impacts.
- Contact between two bodies only in partial shots of 3 s or less. Lethality only by implication.
- Action picture: Film 3 about 70 min; Films 1 and 2 about 15 min each.
- Ranked set-pieces (minutes, spectacle level 1-5):
  1. Karṇa against Arjuna and the wheel: 9, 5.
  2. Cakravyūha: 10, 5.
  3. Bhīṣma's fall: 8, 5.
  4. Jayadratha against the real sunset (7.121.16): 8, 5. Kṛṣṇa hiding the sun is App. I only.
  5. Ghaṭotkaca's night: 8, 5.
  6. Gītā with the one Viśvarūpa: 6, 5.
  7. Bhīma against Duryodhana: 7, 4.
  8. Aśvatthāmā's raid: 8, 4.
  9. Bhīṣma's days 1-9: 10, 4.
- Film 1 tentpoles: the house of lac, the svayaṃvara, the Khāṇḍava fire.
- Film 2 tentpoles: the Kirāta, the Virāṭa cattle raid.
- *Rejected:* long weapon exchanges (model weakness, gore risk).
- *Veto cost:* less action saves about 2 months.

**D9 Teaser.**
- **90 s "प्रश्न"**: the 19 TEASER60 shots plus 4 new ones, because the 12 lines need 64.5 s of voice [V].
- Sequence: the question, the vow, the dice, the conch, Kṛṣṇa's calm, महाभारत, a 5 s disclaimer.
- Cut-downs: 60 s, 30 s, 15 s, and a 45 s vertical.
- TRL01 (2:54) follows before chapter 1 [O].
- *Rejected:* cutting lines to fit 60 s.
- *Veto cost:* drop 3 lines.

**D10 Language.**
- Hindi first [O], spoken in the old register: Sanskrit-derived words, no modern loanwords.
- Sanskrit only for key Gītā verses, vows, "जितम्" and chants. Always off-screen or a TTS splice.
- Hindi and English subtitles on every release.
- *Why:* the video model mispronounces Sanskrit [V].
- *Veto cost:* low.

**D11 Music.**
- Music on at most 30% of runtime (today: 285 of 298 scenes).
- War motifs: silence, one conch, drums. Leitmotifs by instrument.
- *Why:* MB2 rule 6.
- *Veto cost:* low.

**D12 Order and platform.**
- Order:
  1. Teaser.
  2. Day-0 tests.
  3. Film 1 from P1C01 S03. The Kurukṣetra cold open comes after the combat tests pass.
  4. The rest in story order.
- Omni 1.2 for everything after 7 Dec, with one frozen look per film.
- Platform per sequence: hero sequences on Vids (1080p), the bulk on Flow. This keeps the 1 Dec Vids decision where the eye looks.
- *Rejected:* Vids only (about 32 months).
- *Veto cost:* the calendar grows about 2.5 times.

**D13 Release.**
- Teaser, then trailer, then chapters.
- Each chapter (20-32 min) is a standalone YouTube film, about every 12-17 days. Each full film becomes a special when its last chapter is out.
- Daily uploads come from by-products: Shorts, Instagram reels, character reveals.
- *Why:* the channel needs long-form; early chapters give feedback.
- *Rejected:* releasing only complete films (first one about April 2027).
- *Veto cost:* no long-form for about 4 months.

**D14 Full read and translation.**
- I read the whole CE and build COVERAGE_MAP.csv: 1,995 adhyāya rows, each marked used / narrated / omitted with a reason.
- Hindi is written for every spoken line and summary. There is no verse-by-verse translation.
- *Why:* the map proves nothing is missed, at a fraction of the effort.
- *Veto cost:* a full translation takes about 25-35 extra sessions [E], in parallel with production.
