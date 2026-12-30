"""Data for Parva 10 (Sauptika). Read by build_registers.py. Card prefix SP."""
A = 'auto'; L = 'cards'
SPINES = ['SCENE_SPINE_P10_Sauptika.md']
TITLE = 'Parva 10 (Sauptika), Film 3A'
FILM = {'SP': '3A'}

# (id, name, status, mode, aliases-or-cards, exclude-cards)
CHARS = [
 ('CH_ASHVATTHAMA', 'Aśvatthāman', 'BIBLE', L, 'SP-01-01, SP-01-03..SP-01-28, SP-01-30..SP-01-37, SP-02-08, SP-02-10, SP-02-11, SP-02-13..SP-02-21', ''),
 ('CH_KRIPA', 'Kṛpa', 'BIBLE', L, 'SP-01-01, SP-01-03, SP-01-06..SP-01-15, SP-01-20, SP-01-27, SP-01-30..SP-01-37', ''),
 ('CH_KRITAVARMAN', 'Kṛtavarman', 'BIBLE', L, 'SP-01-01, SP-01-03, SP-01-06, SP-01-09, SP-01-15, SP-01-20, SP-01-27, SP-01-30..SP-01-32, SP-01-34, SP-01-37, SP-02-01', ''),
 ('CH_DURYODHANA', 'Duryodhana (his last hour, 10.9)', 'BIBLE', L, 'SP-01-32..SP-01-37', ''),
 ('CH_DHRISHTADYUMNA', 'Dhṛṣṭadyumna (dies 10.8.21)', 'BIBLE', L, 'SP-01-21', ''),
 ('GRP_UPAPANDAVA', 'Draupadī’s five sons (die 10.8.50–58)', 'BIBLE', L, 'SP-01-23, SP-02-04', ''),
 ('CH_SHIKHANDI', 'Śikhaṇḍin (dies 10.8.60)', 'BIBLE', L, 'SP-01-23, SP-01-24', ''),
 ('CH_UTTAMAUJAS', 'Uttamaujas (dies 10.8.33)', 'BIBLE', L, 'SP-01-22', ''),
 ('CH_YUDHAMANYU', 'Yudhāmanyu (dies 10.8.36)', 'BIBLE', L, 'SP-01-22', ''),
 ('CH_SHIVA', 'The god at the altar, who enters the man', 'BIBLE', L, 'SP-01-19, SP-03-02, SP-03-03', ''),
 ('CR_GATE_BEING', 'The being at the gate; the Hṛṣīkeśas', 'BIBLE', L, 'SP-01-16, SP-01-17', ''),
 ('X_PARISHADA', 'Śiva’s companions by night', 'BIBLE', L, 'SP-01-18, SP-01-19', ''),
 ('CH_KALARATRI', 'The Night of Time', 'BIBLE', L, 'SP-01-25, SP-01-26', ''),
 ('X_CAMP_SLEEPERS', 'The Pāñcālas and Somakas asleep; their voices', 'BIBLE', L, 'SP-01-22, SP-01-26..SP-01-28', ''),
 ('X_CAMP_GUARDS', 'The men of the gate and the middle post', 'BIBLE', L, 'SP-01-21, SP-01-22, SP-01-26', ''),
 ('X_DHD_WOMEN', 'The women of Dhṛṣṭadyumna’s house', 'BIBLE', L, 'SP-01-21', ''),
 ('CH_DHD_DRIVER', 'Dhṛṣṭadyumna’s charioteer, the one who came out', 'BIBLE', L, 'SP-02-01', ''),
 ('CH_DHRITARASHTRA', 'Dhṛtarāṣṭra', 'BIBLE', L, 'SP-01-02, SP-01-16, SP-01-20, SP-01-31, SP-01-38', ''),
 ('CH_SANJAYA', 'Sañjaya: his last hour with the sight', 'BIBLE', A, 'Sañjaya Saṁjaya Gavalgaṇi', ''),
 ('CH_VAISHAMPAYANA', 'Vaiśampāyana: the voice from 10.10 on', 'BIBLE', A, 'Vaiśampāyana', ''),
 ('CH_JANAMEJAYA', 'Janamejaya', 'BIBLE', A, 'Janamejaya', ''),
 ('CH_YUDHISHTHIRA', 'Yudhiṣṭhira', 'BIBLE', L, 'SP-02-01..SP-02-07, SP-02-09, SP-02-12, SP-02-13, SP-02-21..SP-02-23, SP-03-01, SP-03-04', ''),
 ('CH_BHIMA', 'Bhīma', 'BIBLE', L, 'SP-02-01, SP-02-05, SP-02-06, SP-02-08, SP-02-12, SP-02-13, SP-02-22, SP-02-23', ''),
 ('CH_ARJUNA', 'Arjuna', 'BIBLE', L, 'SP-02-01, SP-02-04, SP-02-11..SP-02-16, SP-02-21..SP-02-23, SP-03-04', ''),
 ('CH_NAKULA', 'Nakula: he fetches Draupadī, he drives Bhīma', 'BIBLE', L, 'SP-02-01, SP-02-04, SP-02-05, SP-02-08, SP-02-22', ''),
 ('CH_SAHADEVA', 'Sahadeva', 'BIBLE', L, 'SP-02-01, SP-02-04, SP-02-22', ''),
 ('CH_SATYAKI', 'Sātyaki: he catches the king', 'BIBLE', L, 'SP-02-01, SP-02-04', ''),
 ('CH_DRAUPADI', 'Draupadī', 'BIBLE', L, 'SP-02-05..SP-02-08, SP-02-22, SP-02-23, SP-03-04', ''),
 ('CH_KRISHNA', 'Kṛṣṇa Vāsudeva', 'BIBLE', L, 'SP-02-01, SP-02-04, SP-02-09..SP-02-14, SP-02-20..SP-02-23, SP-03-01, SP-03-04', ''),
 ('CH_VYASA', 'Vyāsa', 'BIBLE', L, 'SP-02-13, SP-02-15..SP-02-19, SP-02-21, SP-02-22', ''),
 ('CH_NARADA', 'Nārada', 'BIBLE', L, 'SP-02-15, SP-02-16, SP-02-22', ''),
 ('CH_DRONA', 'Droṇa (only told: a father’s last word on his son)', 'BIBLE', L, 'SP-02-09', ''),
 ('CH_UTTARAA', 'Uttarā (only named; never in the shot)', 'BIBLE', L, 'SP-02-20', ''),
 # ---- beings and animals of the film
 ('CR_OWL_CROWS', 'The owl and the crows', 'BIBLE', L, 'SP-01-04', ''),
 ('CR_HORSE_SAINYA_SUGRIVA', 'Kṛṣṇa’s own four horses (10.13.2)', 'BIBLE', L, 'SP-02-12', ''),
 ('CR_GARUDA_BANNER', 'Garuḍa on Kṛṣṇa’s own car (10.13.4)', 'BIBLE', L, 'SP-02-12', ''),
 ('CR_JACKAL', 'Eyes in the dark round the king', 'BIBLE', L, 'SP-01-32', ''),
 ('CR_TWO_FIRES', 'The two Brahmaśiras', 'BIBLE', L, 'SP-02-13..SP-02-19', ''),
 ('CR_STAR_DEER', 'The deer among the stars', 'BIBLE', L, 'SP-03-03, SP-03-04', ''),
 # ---- only told: series 3A
 ('CH_BRAHMA', 'Brahmā (told)', 'BIBLE', L, 'SP-03-02', ''),
 ('CH_DAKSHA', 'Dakṣa and the first creatures (told)', 'NEW (told) sheet of series', L, 'SP-03-02', ''),
 ('X_DEVA_HOST', 'The gods who forgot a share (told)', 'BIBLE', L, 'SP-03-03', ''),
]

SETS = [
 ('LOC_BANYAN_NIGHT', 'The banyan with a thousand branches', 'SP-01-01, SP-01-03..SP-01-15'),
 ('LOC_HASTINAPURA_CHAMBERS', 'The blind king’s room: the last night of the telling', 'SP-01-02, SP-01-16, SP-01-20, SP-01-31, SP-01-38'),
 ('LOC_PANDAVA_CAMP_NIGHT', 'The camp: the gate, the lanes, the black dust, the grey dawn, the ash', 'SP-01-15..SP-01-31, SP-02-04..SP-02-12, SP-02-22, SP-02-23, SP-03-01, SP-03-04'),
 ('LOC_DHD_HOUSE', 'Dhṛṣṭadyumna’s house in the camp', 'SP-01-21'),
 ('LOC_SAMANTAPANCHAKA', 'The place where the king lies', 'SP-01-32..SP-01-37'),
 ('LOC_OGHAVATI', 'The river bank of the seven', 'SP-02-01..SP-02-04'),
 ('LOC_UPAPLAVYA', 'The house where the news came first (one picture)', 'SP-02-04, SP-02-05'),
 ('LOC_DVARAKA_SHORE', 'The sea below Dvārakā', 'SP-02-10, SP-02-11'),
 ('LOC_GANGA_VYASA', 'The marsh of the Bhāgīrathī', 'SP-02-12..SP-02-21'),
]

INLAY = [
 ('INL_DISCUS', 'The young man who wanted the discus', 'SP-02-10, SP-02-11'),
 ('INL_WATER_ELDEST', 'The Eldest under the water', 'SP-03-02'),
 ('INL_FORGOTTEN_SHARE', 'The share that was forgotten', 'SP-03-03'),
]

PROPS = [
 ('PR_JEWEL', 'The jewel', 'jewel jewels'),
 ('PR_REED', 'The reed', 'reed reeds'),
 ('PR_BRAHMASHIRAS', 'The weapon Brahmaśiras', 'Brahmaśiras'),
 ('PR_SKY_SWORD', 'The sword the god gives', 'sword hilt'),
 ('PR_DISCUS', 'The discus', 'discus'),
 ('PR_WHEEL', 'The car wheel', 'wheel'),
 ('PR_MACES', 'Maces', 'mace'),
 ('PR_ARROWS', 'Bows, strings, arrows', 'arrow arrows bow bows string'),
 ('PR_GANDIVA', 'Gāṇḍīva', 'Gāṇḍīva'),
 ('PR_NOOSE', 'The noose of the Night', 'noose nooses'),
 ('PR_ARMOUR', 'Mail and armour', 'mail armour'),
 ('PR_CHARIOTS', 'Chariots', 'car cars'),
 ('PR_HORSES', 'Horses', 'horse horses'),
 ('PR_WHITE_CLOTH', 'White cloths, linen, garlands', 'white linen garland garlands'),
 ('PR_HAIR', 'Hair', 'hair'),
 ('PR_FEET', 'Feet', 'foot feet heels'),
 ('PR_HANDS_JOINED', 'Hands: joined, stuck, wiping', 'hands hand palms'),
 ('PR_LAMP_FIRE', 'Fires: the altar, the camp', 'fire fires altar lamp'),
 ('PR_WATER', 'Water', 'water'),
]
