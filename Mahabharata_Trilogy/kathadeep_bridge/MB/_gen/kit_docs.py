# README texts for the shoot units (SEQ_*) and the two edits (EDIT_*). make_kit.py adds the numbers (shots, seconds, risks).
# spectacle: 1-5 (MB2 §6). look: what the owner checks on the phone page. order: production order inside Handoff 1.

SEQ_DOC = {
    'SQ_HALL': dict(title='The dice hall (द्यूत-सभा)', order=2, spectacle=4,
        purpose='The question at the heart of both cuts: the stake, "जितम्", Draupadī\'s question, Bhīṣma\'s silence, Bhīma\'s vow. '
                'Performance first, scale second (HALL-12 shows the whole sabhā).',
        look=['Draupadī in one plain cotton garment draped over both shoulders; no pulling of cloth anywhere (dignity rule)',
              'Shakuni silky and calm; Yudhiṣṭhira hollow; Bhīṣma ashamed, eyes lowered',
              'five Pāṇḍavas distinct (Bhīma biggest, Arjuna dark-skinned, Sahadeva\'s mole on the left cheekbone)',
              'screen direction: Pāṇḍavas screen-left facing right, Kauravas screen-right facing left',
              'one amber late-afternoon sunbeam, lamp smoke; same pillars in every shot']),
    'SQ_FIELD': dict(title='Kurukṣetra, first dawn', order=3, spectacle=5,
        purpose='Two armies, the conches, the bow slipping, Arjuna\'s "why fight", Kṛṣṇa\'s answer "कालोऽस्मि", the form of Time, a sky of fire swallowing the hosts, '
                'and Arjuna rising. The emotional and visual peak of the teaser.',
        look=['Kṛṣṇa = the locked KRISHNA images, two arms, one peacock feather',
              'four white horses, the orange ape banner, one tall dark bow (Gāṇḍīva plate attached)',
              'sun rising screen-right behind the Kauravas; Pāṇḍavas left facing right',
              'FLD-08: pure light in the sky, no figure and no face in it']),
    'SQ_NIGHT': dict(title='The blind king\'s chamber', order=1, spectacle=2,
        purpose='Dhṛtarāṣṭra and Sañjaya at night: the frame of the trailer (the lament "यदाश्रौषम्", CE 1.1.95-161) and the stinger of the teaser. '
                'Made first: two faces, one lamp, the cheapest place to prove identity, lips and STS.',
        look=['the king\'s eyes open and clouded, never closed', 'one clay lamp as the only key light; the dark ceiling plain',
              'Sañjaya calm in a white turban; tears only on the last words of NGT-03']),
    'SQ_RISE': dict(title='The rise of the Pāṇḍavas', order=4, spectacle=4,
        purpose='Act I of the trailer: the svayaṃvara arena, the bow, the target, the bride, (Khāṇḍava as ALT) and the empress in the hall of Maya. '
                'Bright, saturated, happy: the height before the fall.',
        look=['one bow, one target device with one aperture, one golden target', 'Draupadī glamorous with dignity, crimson and gold',
              'no one laughs at Duryodhana (CE guardrail 2.43)']),
    'SQ_EXILE': dict(title='Exile, the gods and the embassy', order=5, spectacle=4,
        purpose='Act II tail and Act III of the trailer: the exile walk, the hunter (Kirāta), the gift, the Yakṣa\'s lake, the embassy light '
                'and Duryodhana\'s refusal (the trailer stinger).',
        look=['Śiva as a real actor-hunter whose face is lost in light; no statue look', 'the Yakṣa is only a voice over the lake and the crane',
              'embassy: light from the envoy, two arms, four seers distinct; kings shield their eyes',
              'Duryodhana cold and quiet in the stinger, no shouting']),
    'SQ_WAR': dict(title='The war montage', order=6, spectacle=5,
        purpose='Act IV of the trailer: 19.5 s of music and sound only. Volley, arrow storm, the grandsire, elephants, the wheel formation, '
                'the boy, night battle, the giant, Karṇa and Arjuna drawing, the mace spark. Made after Day-0 decides the platform.',
        look=['no blood, no wounds, no falling bodies in close-up', 'counts: horses, wheels, tusks, trunks', 'readable action in every 1.5-2.5 s',
              'Pāṇḍava side left facing right, Kaurava side right facing left']),
    'SQ_GFX': dict(title='Ember plate for cards', order=0, spectacle=2,
        purpose='One looping plate of molten-gold embers behind every card and the title. Typography is added in post (BUILD_SPEC §4).',
        look=['no letters in the plate', 'centre of the frame empty', 'no stars']),
}

EDIT_DOC = {
    'TEASER': dict(title='Teaser "प्रश्न" (the question)', spectacle=5,
        concept='One question breaks a family and calls eighteen armies to a field. Every act ends on a question that is not answered: '
                'Draupadī asks, Bhīṣma cannot answer; Arjuna asks, Kṛṣṇa answers with Time; the blind king asks what they did, and we cut to black.',
        beats=[('OPEN', 'hear first: two dice rattle in a hand on black'), ('the hand', 'slow motion: the hand opens, the dice fly at the lens; "जितम्।"; the whole hall; the stake'),
               ('won', '"जितम्!" after the pillar wipe (music stops dead)'), ('the question', 'Draupadī\'s question: on her, on the five, back on her for "स्वयं को, या मुझे?"'),
               ('no answer', 'Bhīṣma: "धर्म सूक्ष्म है…" over her standing alone; card 1; Bhīma\'s vow (hold); card 2'),
               ('armies', 'Kurukṣetra: the dive into dust, the conch in slow motion, the conches, card 3, the bow slips'), ('why fight', '"राज्य से हमें क्या, गोविंद?" lands on Kṛṣṇa\'s face'),
               ('light', '"कालोऽस्मि…", a flash into the form of Time and the meaning; he rises; the draw; a flash; the arrow'), ('title', 'title, release card, the king\'s whisper, black'),
               ('disclaimer', 'disclaimer card (5 s, not counted in the runtime)')],
        look=['every word exact (STT)', 'the music drop and the stop land on the frame', 'cards readable on a phone in 1.5 s']),
    'TRAILER': dict(title='Trailer "यदाश्रौषम्" (when I heard)', spectacle=5,
        concept='The CE\'s own opening device: the blind king recites what he heard, and after each blow says that he lost all hope of victory. '
                'The refrain comes three times: quiet (rise), heavy (exile), broken and on screen (after the war). The audience sees what he only heard.',
        beats=[('OPEN', 'prologue: "मैं अंधा हूँ, संजय।"'), ('arena', 'Act I rise: arena, bow, target, bride, empress (R1)'),
               ('the hall', 'Act II dice: the hall, "जितम्!", Draupadī alone, her question, the vow, exile (R2)'),
               ('the boar', 'Act III gods: the boar, the hunter, the gift, the Yakṣa\'s riddle, the embassy light'),
               ('card A', 'Act IV Kurukṣetra: card, the dive into dust, the conch in slow motion, "कालोऽस्मि", a flash into the form of Time swallowing the hosts'),
               ('the draw', 'Gita to war: he rises, the draw, a flash into the arrow-cam'),
               ('arrow', 'war montage (19 s): arrow, whips and ramps, wheel to wheel, to the slow-motion mace spark, stopping dead into silence'),
               ('ten', 'finale: "केवल दस बचे", "काल प्राणियों को पकाता है" running on over the sunset chariot, R3 broken, lamp out, title, Duryodhana\'s needle, one conch on black'),
               ('disclaimer', 'disclaimer card (5 s, not counted in the runtime)')],
        look=['the lament reads as one voice, one performance', 'the montage stops dead on the spark', 'nothing gory; nothing mocking']),
}
