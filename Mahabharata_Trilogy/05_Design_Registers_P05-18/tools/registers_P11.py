"""Data for Parva 11 (Strī). Read by build_registers.py. Card prefix ST."""
A = 'auto'; L = 'cards'
SPINES = ['SCENE_SPINE_P11_Stri.md']
TITLE = 'Parva 11 (Strī), Film 3B'
FILM = {'ST': '3B'}

# (id, name, status, mode, aliases-or-cards, exclude-cards)
CHARS = [
 ('CH_DHRITARASHTRA', 'Dhṛtarāṣṭra', 'BIBLE', L, 'ST-01-01..ST-01-13, ST-02-01..ST-02-09, ST-04-01, ST-05-04, ST-05-05, ST-05-07', ''),
 ('CH_GANDHARI', 'Gāndhārī', 'BIBLE', L, 'ST-02-01..ST-02-03, ST-03-01..ST-03-08, ST-04-01..ST-04-21, ST-05-01..ST-05-03', ''),
 ('CH_KUNTI', 'Kuntī: silent until 27.7', 'BIBLE', L, 'ST-02-01..ST-02-03, ST-03-02, ST-03-07, ST-03-08, ST-04-01, ST-04-13, ST-05-08..ST-05-10', ''),
 ('CH_DRAUPADI', 'Draupadī', 'BIBLE', L, 'ST-02-05, ST-03-07, ST-03-08, ST-04-01, ST-05-05', ''),
 ('CH_VIDURA', 'Vidura', 'BIBLE', L, 'ST-01-04..ST-01-11, ST-02-01, ST-02-02, ST-02-08, ST-04-05, ST-04-21, ST-05-05, ST-05-07', ''),
 ('CH_VYASA', 'Vyāsa', 'BIBLE', L, 'ST-01-11..ST-01-13, ST-03-01, ST-04-01', ''),
 ('CH_SANJAYA', 'Sañjaya: no sight any more, only two arms', 'BIBLE', L, 'ST-01-01..ST-01-03, ST-01-11, ST-02-01, ST-02-06, ST-05-05', ''),
 ('CH_YUYUTSU', 'Yuyutsu, the hundred and first', 'BIBLE', L, 'ST-02-05, ST-03-05, ST-05-05', ''),
 ('CH_YUDHISHTHIRA', 'Yudhiṣṭhira', 'BIBLE', L, 'ST-02-05, ST-02-06, ST-02-09, ST-03-01, ST-03-06, ST-04-01, ST-05-04, ST-05-05, ST-05-07, ST-05-10, ST-05-11', ''),
 ('CH_BHIMA', 'Bhīma', 'BIBLE', L, 'ST-02-06, ST-02-07, ST-02-09, ST-03-02..ST-03-05', ''),
 ('CH_ARJUNA', 'Arjuna', 'BIBLE', L, 'ST-02-05, ST-02-09, ST-03-06, ST-04-14, ST-04-17, ST-04-18, ST-05-09, ST-05-10', ''),
 ('CH_NAKULA', 'Nakula', 'BIBLE', L, 'ST-02-05, ST-02-09, ST-05-10', ''),
 ('CH_SAHADEVA', 'Sahadeva', 'BIBLE', L, 'ST-02-05, ST-02-09, ST-05-10', ''),
 ('CH_SATYAKI', 'Sātyaki', 'BIBLE', L, 'ST-02-05, ST-04-18, ST-05-02', ''),
 ('CH_KRISHNA', 'Kṛṣṇa Vāsudeva', 'BIBLE', L, 'ST-02-05..ST-02-09, ST-03-06, ST-04-01..ST-04-21, ST-05-01..ST-05-03', ''),
 ('CH_ASHVATTHAMA', 'Aśvatthāman on the road', 'BIBLE', L, 'ST-02-03, ST-02-04', ''),
 ('CH_KRIPA', 'Kṛpa on the road', 'BIBLE', L, 'ST-02-03, ST-02-04', ''),
 ('CH_KRITAVARMAN', 'Kṛtavarman on the road', 'BIBLE', L, 'ST-02-03, ST-02-04', ''),
 ('CH_BHISHMA', 'Bhīṣma on his bed, seen from far', 'BIBLE', L, 'ST-04-16', ''),
 ('CH_UTTARAA', 'Uttarā', 'BIBLE', L, 'ST-04-10..ST-04-12', ''),
 ('CH_LAKSHMANA_MOTHER', 'Lakṣmaṇa’s mother (no name in the CE)', 'BIBLE', L, 'ST-04-06, ST-04-07', ''),
 ('CH_KARNA_WIFE', 'The mother of Vṛṣasena and Suṣeṇa (no name in the CE)', 'BIBLE', L, 'ST-04-13, ST-05-11', ''),
 ('CH_DUHSHALA', 'Duḥśalā', 'BIBLE', L, 'ST-04-14', ''),
 ('CH_BHURI_MOTHER', 'Bhūriśravas’s mother', 'BIBLE', L, 'ST-04-18', ''),
 ('CH_VIKARNA_WIFE', 'Vikarṇa’s young wife', 'BIBLE', L, 'ST-04-09', ''),
 ('CH_KRIPI', 'Kṛpī', 'BIBLE', L, 'ST-04-17', ''),
 ('CH_DHAUMYA', 'Dhaumya', 'BIBLE', L, 'ST-05-05', ''),
 ('CH_SUDHARMAN', 'Sudharman, the Kauravas’ priest', 'BIBLE', L, 'ST-05-05', ''),
 ('CH_INDRASENA', 'Indrasena', 'BIBLE', L, 'ST-05-05', ''),
 ('CH_SUBHADRA', 'Subhadrā (no word in the CE; in the row of women)', 'BIBLE', L, 'ST-04-10, ST-05-08', ''),
 ('CH_VAISHAMPAYANA', 'Vaiśampāyana: the voice of the film', 'BIBLE', A, 'Vaiśampāyana', ''),
 ('CH_JANAMEJAYA', 'Janamejaya', 'BIBLE', A, 'Janamejaya', ''),
 ('CH_GANGA', 'The river', 'BIBLE', L, 'ST-05-08', ''),
 ('X_WIDOW', 'The women of the Kurus', 'BIBLE', L, 'ST-02-02..ST-02-05, ST-04-01..ST-04-03, ST-04-07, ST-04-12, ST-05-08, ST-05-11', ''),
 ('X_PANCHALA_WOMEN', 'The women of the Pāñcālas', 'BIBLE', L, 'ST-02-05, ST-04-01, ST-04-20', ''),
 ('X_KARNA_WIVES', 'The women of Karṇa’s house', 'BIBLE', L, 'ST-04-13, ST-05-11', ''),
 ('X_DRONA_PUPILS', 'Droṇa’s pupils with matted hair', 'BIBLE', L, 'ST-04-17', ''),
 ('X_CITIZEN', 'The people of the city at the gate', 'BIBLE', L, 'ST-02-01, ST-02-02', ''),
 # ---- animals
 ('CR_CARRION_BIRDS', 'Birds, high up: only wings and shadows', 'BIBLE', L, 'ST-04-05, ST-04-09, ST-04-19', ''),
 # ---- only told
 ('CH_WELL_MAN', 'The man in the well (told)', 'NEW (told) sheet of series', L, 'ST-01-08, ST-01-09', ''),
 ('CH_PRITHVI', 'The Earth before the gods (told by Vyāsa)', 'NEW (told) sheet of series', L, 'ST-01-12', ''),
]

SETS = [
 ('LOC_HASTINAPURA_CHAMBERS', 'The blind king’s room: dark, one lamp out', 'ST-01-01..ST-01-13'),
 ('LOC_HASTINAPURA_CITY', 'The city: a door, a lane, the gate', 'ST-02-01, ST-02-02'),
 ('LOC_HASTINAPURA_ROAD', 'The road before sunrise; three ways; the meeting', 'ST-02-03..ST-02-09, ST-03-01..ST-03-08'),
 ('LOC_STRI_FIELD', 'The field, as the women see it and as she sees it', 'ST-04-01..ST-04-21, ST-05-01..ST-05-07'),
 ('LOC_GANGA_TIRTHA', 'The bank of the Gaṅgā', 'ST-05-08..ST-05-11'),
]

INLAY = [
 ('INL_WELL', 'The man in the well', 'ST-01-08, ST-01-09'),
 ('INL_POTS', 'Pots', 'ST-01-06'),
 ('INL_LIFE_ROAD', 'The road of one man; the car with three horses', 'ST-01-07, ST-01-10'),
 ('INL_EARTH_ASKS', 'What the Earth asked for in the gods’ hall', 'ST-01-12'),
 ('INL_MORNINGS', 'Eighteen mornings in one doorway', 'ST-03-01, ST-04-04'),
]

PROPS = [
 ('PR_BLINDFOLD', 'Her cloth', 'cloth blindfold'),
 ('PR_IRON_BHIMA', 'The man of iron', 'iron'),
 ('PR_HONEY', 'Honey', 'honey'),
 ('PR_POTS', 'Pots', 'pot pots Pots'),
 ('PR_WELL', 'The well, the creeper, the tree', 'well creeper creepers'),
 ('PR_FIRE_CLOTH', 'Fire: in a cloth, in rows, in mist', 'fire fires pyre pyres'),
 ('PR_STICK', 'The one stick', 'stick'),
 ('PR_FINGERTIPS', 'Finger-tips, nails', 'nail nails finger-tips'),
 ('PR_HAIR', 'Hair', 'hair'),
 ('PR_HANDS', 'Hands', 'hand hands arms arm palm'),
 ('PR_FEET', 'Feet, ankle rings', 'foot feet'),
 ('PR_ARROWS', 'Arrows, bows', 'arrow arrows bow bows'),
 ('PR_MACE', 'The mace', 'mace maces'),
 ('PR_PARASOL', 'Parasols on the ground', 'parasol'),
 ('PR_CHARIOTS', 'Chariots, whole and broken', 'car cars wheels'),
 ('PR_WHITE_CLOTH', 'White cloth, one cloth each', 'white cloths'),
 ('PR_ORNAMENTS', 'Gold: worn, scattered, taken off', 'gold golden ornaments coins'),
 ('PR_WATER', 'Water', 'water'),
 ('PR_BIRDS_FANS', 'Fans, and wings for fans', 'fan fans fanned wings'),
]
