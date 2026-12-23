#!/usr/bin/env python3
"""Build the generated design-register tables for Part 1 (parvas 1-4).

Reads only the four scene spines in 01_Research/04_Scene_Spine_P01-04
(no BORI text). Writes markdown tables to ../generated/ and prints checks.

  python3 -I tools/build_registers.py

What it checks:
  * every one of the 716 cards is assigned to at least one set (SETS);
  * every set id used is defined;
  * every character / prop alias list finds at least one card.
Counts are "cards where the name occurs" (scene or mention), not screen time.
"""
import re, sys, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SPINE = os.path.join(ROOT, '01_Research', '04_Scene_Spine_P01-04')
OUT = os.path.join(HERE, '..', 'generated')
FILES = ['SCENE_SPINE_P01_Adi.md', 'SCENE_SPINE_P02_Sabha.md',
         'SCENE_SPINE_P03_Vana.md', 'SCENE_SPINE_P04_Virata.md']
CARD = re.compile(r'^\*\*([A-Z]{2}-\d\d-\d\d) · (.*?)\*\* · `([^`]*)`.*? · CE (.+)$')
SPK = re.compile(r'(?:Lines \(CE\): |\. |; |^- |\) )([A-ZĀĪŪṚŚṢṬḌṆ][^:"()\n]{1,45}?): ["“]')
NOTCE = re.compile(r'- ⚠ Not (?:CE|in the Mahābhārata)[^\n]*')

def load():
    cards = []
    for f in FILES:
        cur = None
        for line in open(os.path.join(SPINE, f), encoding='utf-8'):
            line = line.rstrip('\n')
            m = CARD.match(line)
            if m:
                cur = dict(id=m.group(1), title=m.group(2), tag=m.group(3), ref=m.group(4), body=[])
                cards.append(cur); continue
            if line.startswith('## ') or line.startswith('---'):
                cur = None; continue
            if cur is not None:
                cur['body'].append(line)
    for c in cards:
        body = '\n'.join(c['body'])
        c['ce'] = c['title'] + '\n' + NOTCE.sub('', body)      # text without Not-CE bullets
        c['spk'] = [m.group(1).strip() for m in SPK.finditer(c['ce'])]
        c['film'] = '1A' if c['id'][:2] in ('AD', 'SA') else '1B'
    return cards

CARDS = load()
IDX = {c['id']: i for i, c in enumerate(CARDS)}

def rng(spec):
    """'AD-15-19..AD-15-24, AD-16-01' -> list of ids (inclusive ranges in spine order)."""
    out = []
    for part in [p.strip() for p in spec.split(',') if p.strip()]:
        if '..' in part:
            a, b = part.split('..')
            out += [CARDS[i]['id'] for i in range(IDX[a], IDX[b] + 1)]
        else:
            if part not in IDX:
                raise SystemExit('unknown card id ' + part)
            out.append(part)
    return out

# --------------------------------------------------------------------------
# CHARACTERS. (id, name, status, mode, aliases-or-cards, exclude-cards)
#   status: BIBLE = already in 04_Production/01_Cast_and_Look_Bible.md
#           NEW   = needs a new CHAR entry
#   mode:   auto  = find aliases in card text (CE part only)
#           cards = explicit on-screen card list (gods, and names that clash)
# --------------------------------------------------------------------------
A = 'auto'; L = 'cards'
CHARS = [
 ('CH_ARJUNA', 'Arjuna', 'BIBLE', A, 'Arjuna Pārtha Dhanaṃjaya Phalguna Phālguna Jiṣṇu Kirīṭin Bībhatsu Savyasācin Guḍākeśa Bṛhannaḍā Śvetavāhana', ''),
 ('CH_YUDHISHTHIRA', 'Yudhiṣṭhira', 'BIBLE', A, 'Yudhiṣṭhira Kaṅka Dharmarāja Ajātaśatru Dharmaputra', ''),
 ('CH_BHIMA', 'Bhīma', 'BIBLE', A, 'Bhīma Bhīmasena Vṛkodara Ballava', ''),
 ('CH_NAKULA', 'Nakula', 'BIBLE', A, 'Nakula Granthika Dāmagranthi', ''),
 ('CH_SAHADEVA', 'Sahadeva (Pāṇḍava)', 'BIBLE', A, 'Sahadeva Tantipāla', 'SA-02-08 SA-02-10 AD-17-19'),
 ('CH_DRAUPADI', 'Draupadī', 'BIBLE', A, 'Draupadī Kṛṣṇā Pāñcālī Yājñasenī Sairandhrī', ''),
 ('CH_KUNTI', 'Kuntī', 'BIBLE', A, 'Kuntī Pṛthā', ''),
 ('CH_KRISHNA', 'Kṛṣṇa Vāsudeva', 'BIBLE', A, 'Kṛṣṇa Vāsudeva Keśava Janārdana Govinda Hṛṣīkeśa Madhusūdana Mādhava Acyuta Śauri', 'VI-07-02 AD-09-06 AD-12-18 AD-12-19'),
 ('CH_KARNA', 'Karṇa', 'BIBLE', A, 'Karṇa Rādheya Vaikartana Vasuṣeṇa', ''),
 ('CH_BHISHMA', 'Bhīṣma (Devavrata)', 'BIBLE', A, 'Bhīṣma Devavrata Gāṅgeya Śāṃtanava', 'VA-05-02'),
 ('CH_DRONA', 'Droṇa', 'BIBLE', A, 'Droṇa', 'AD-21-15 AD-21-16 AD-21-17 AD-21-18'),
 ('CH_KRIPA', 'Kṛpa', 'BIBLE', A, 'Kṛpa Śāradvata', ''),
 ('CH_ASHVATTHAMA', 'Aśvatthāman', 'BIBLE', A, 'Aśvatthāman Drauṇi', ''),
 ('CH_DHRITARASHTRA', 'Dhṛtarāṣṭra', 'BIBLE', A, 'Dhṛtarāṣṭra', ''),
 ('CH_GANDHARI', 'Gāndhārī', 'BIBLE', A, 'Gāndhārī', ''),
 ('CH_VIDURA', 'Vidura', 'BIBLE', A, 'Vidura', ''),
 ('CH_SHAKUNI', 'Śakuni', 'BIBLE', A, 'Śakuni Saubala', ''),
 ('CH_DURYODHANA', 'Duryodhana', 'BIBLE', A, 'Duryodhana Suyodhana', ''),
 ('CH_DUHSHASANA', 'Duḥśāsana', 'BIBLE', A, 'Duḥśāsana', ''),
 ('CH_VIKARNA', 'Vikarṇa', 'BIBLE', A, 'Vikarṇa', ''),
 ('CH_YUYUTSU', 'Yuyutsu', 'BIBLE', A, 'Yuyutsu', ''),
 ('CH_VIVIMSHATI', 'Viviṃśati (Kaurava)', 'NEW', A, 'Viviṃśati', ''),
 ('CH_KAURAVA_CITRASENA', 'Citrasena (Kaurava brother)', 'NEW', L, 'AD-18-11, SA-05-10, VI-06-01, VI-08-06', ''),
 ('CH_SAMGRAMAJIT', "Saṃgrāmajit (Karṇa's brother)", 'NEW', A, 'Saṃgrāmajit', ''),
 ('CH_VYASA', 'Vyāsa', 'BIBLE', A, 'Vyāsa Dvaipāyana', ''),
 ('CH_SANJAYA', 'Saṃjaya', 'BIBLE', A, 'Saṃjaya Sañjaya', ''),
 ('CH_GANGA', 'Gaṅgā (goddess)', 'BIBLE', L, 'AD-12-01..AD-12-06, AD-12-08', ''),
 ('CH_SHANTANU', 'Śaṃtanu', 'BIBLE', L, 'AD-12-04..AD-12-11', ''),
 ('CH_PRATIPA', 'Pratīpa', 'BIBLE', L, 'AD-12-03', ''),
 ('CH_MAHABHISHA', 'Mahābhiṣa (Śaṃtanu in his former life)', 'BIBLE as MHB_A', L, 'AD-12-01', ''),
 ('GRP_VASUS', 'The eight Vasus', 'BIBLE as X_VASU', L, 'AD-12-02, AD-12-05, AD-12-06', ''),
 ('CH_SATYAVATI', 'Satyavatī', 'BIBLE', A, 'Satyavatī', 'VA-08-04 AD-17-14'),
 ('CH_PARASHARA', 'Parāśara', 'BIBLE as VOX_U61 (inlay)', L, 'AD-09-06', ''),
 ('CH_DASHARAJA', 'Dāśarāja (fisher-chief)', 'BIBLE', L, 'AD-12-09..AD-12-11', ''),
 ('CH_CHITRANGADA_KURU', 'Citrāṅgada (Kuru king)', 'BIBLE', L, 'AD-12-12', ''),
 ('CH_GANDHARVA_CHITRANGADA', 'Citrāṅgada (gandharva)', 'BIBLE', L, 'AD-12-12', ''),
 ('CH_VICHITRAVIRYA', 'Vicitravīrya', 'BIBLE', L, 'AD-12-12..AD-12-15', ''),
 ('CH_AMBA', 'Ambā', 'BIBLE', L, 'AD-12-13, AD-12-14', ''),
 ('CH_AMBIKA', 'Ambikā', 'BIBLE', L, 'AD-12-13, AD-12-15, AD-12-19, AD-15-01', ''),
 ('CH_AMBALIKA', 'Ambālikā', 'BIBLE', L, 'AD-12-13, AD-12-15, AD-12-19, AD-15-01', ''),
 ('CH_SHALVA', 'Śālva (Saubha king of Ādi 1.96)', 'BIBLE', L, 'AD-12-13', ''),
 ('CH_DASI', "The maid, Vidura's mother", 'BIBLE', L, 'AD-12-19', ''),
 ('CH_PANDU', 'Pāṇḍu', 'BIBLE', L, 'AD-12-19, AD-13-02, AD-13-06, AD-13-07, AD-13-11, AD-13-12, AD-14-01..AD-14-12, SA-01-07', ''),
 ('CH_MADRI', 'Mādrī', 'BIBLE', L, 'AD-13-06, AD-13-07, AD-14-10..AD-14-12', ''),
 ('CH_KUNTIBHOJA', 'Kuntibhoja', 'BIBLE', L, 'AD-13-04, AD-13-06, VA-32-04', ''),
 ('CH_DURVASAS', 'Durvāsas (Ādi; the Āraṇyaka leaves him unnamed)', 'BIBLE', L, 'AD-13-04, VA-32-04', ''),
 ('CH_SURYA', 'Sūrya', 'BIBLE', L, 'AD-13-04, VA-01-03, VA-32-01..VA-32-03, VA-32-05', ''),
 ('CH_ADHIRATHA', 'Adhiratha', 'BIBLE', A, 'Adhiratha', ''),
 ('CH_RADHA', 'Rādhā', 'BIBLE', L, 'VA-32-07', ''),
 ('CH_KINDAMA', 'Kiṃdama (sage in deer form) and his mate', 'BIBLE as CR_DEER_KINDAMA', L, 'AD-13-11', ''),
 ('CH_SHATASHRINGA_SAGES', 'The Śataśṛṅga sages', 'BIBLE', L, 'AD-13-12, AD-14-01, AD-14-13', ''),
 ('CH_DHARMA', 'Dharma (god; the Yakṣa)', 'BIBLE', L, 'AD-14-06, VA-33-03..VA-33-06', ''),
 ('CH_VAYU', 'Vāyu (at Bhīma\'s birth)', 'BIBLE as VOX_U60 (no body)', L, 'AD-14-07', ''),
 ('CH_INDRA', 'Indra', 'BIBLE', L, 'AD-08-05, AD-14-08, AD-21-07..AD-21-12, AD-21-19, VA-03-02, VA-03-06, VA-03-08..VA-03-10, VA-19-03, VA-20-02, VA-20-03, VA-20-05, VA-20-06, VA-32-08, VI-08-08', ''),
 ('GRP_ASHVINS', 'The Aśvins (at the twins\' birth)', 'BIBLE as X_ASHVINS', L, 'AD-14-10', ''),
 ('CH_KRIPI', 'Kṛpī', 'BIBLE', L, 'AD-15-07', ''),
 ('CH_BHARADVAJA', "Bharadvāja (Droṇa's father)", 'BIBLE as an inlay figure (STY_INLAY)', L, 'AD-15-07', ''),
 ('CH_PARASHURAMA', 'Rāma Jāmadagnya (Paraśurāma)', 'BIBLE', L, 'AD-15-08, VA-08-06', ''),
 ('CH_DRUPADA', 'Drupada (Yajñasena)', 'BIBLE', A, 'Drupada Yajñasena', ''),
 ('CH_EKALAVYA', 'Ekalavya', 'BIBLE', A, 'Ekalavya', ''),
 ('CH_DOG_OWNER', "The hunt servant with the dog", 'BIBLE as X_SERVANT', L, 'AD-15-15', ''),
 ('CH_PUROCHANA', 'Purocana', 'BIBLE', A, 'Purocana', ''),
 ('CH_MINER', "Vidura's digger", 'BIBLE', L, 'AD-16-10', ''),
 ('CH_NISHADI', 'The Niṣāda woman and her five sons', 'BIBLE', L, 'AD-16-11, AD-16-13', ''),
 ('CH_HIDIMBA', 'Hiḍimba', 'BIBLE', L, 'AD-16-16..AD-16-18', ''),
 ('CH_HIDIMBI', 'Hiḍimbā', 'BIBLE', L, 'AD-16-16..AD-16-20', ''),
 ('CH_GHATOTKACHA', 'Ghaṭotkaca', 'BIBLE', A, 'Ghaṭotkaca', ''),
 ('CH_EKACHAKRA_FAMILY', 'The Ekacakrā brāhmaṇa, wife, daughter, small boy', 'BIBLE (4 CH)', L, 'AD-16-22..AD-16-25, AD-16-27', ''),
 ('CH_BAKA', 'Baka', 'BIBLE', L, 'AD-16-26, AD-16-27', ''),
 ('CH_GUEST_BRAHMIN', 'The guest brāhmaṇa who tells of Pañcāla', 'BIBLE', L, 'AD-17-01', ''),
 ('CH_YAJA', 'Yāja', 'BIBLE', A, 'Yāja', ''),
 ('CH_UPAYAJA', 'Upayāja', 'BIBLE', A, 'Upayāja', ''),
 ('CH_PRISHATI', "Drupada's queen (Pṛṣatī)", 'BIBLE', L, 'AD-17-03, AD-17-05', ''),
 ('CH_DHRISHTADYUMNA', 'Dhṛṣṭadyumna', 'BIBLE', A, 'Dhṛṣṭadyumna', ''),
 ('CH_SHIKHANDI', 'Śikhaṇḍin', 'BIBLE', A, 'Śikhaṇḍin', ''),
 ('CH_ANGARAPARNA', 'Aṅgāraparṇa / Citraratha (gandharva)', 'BIBLE', L, 'AD-17-08..AD-17-15', ''),
 ('CH_KUMBHINASI', 'Kumbhīnasī', 'BIBLE', L, 'AD-17-08', ''),
 ('CH_DHAUMYA', 'Dhaumya', 'BIBLE', A, 'Dhaumya', 'AD-03-03..AD-03-05'),
 ('CH_BALARAMA', 'Balarāma', 'BIBLE', A, 'Balarāma Saṃkarṣaṇa Halāyudha', ''),
 ('CH_SHALYA', 'Śalya', 'BIBLE', A, 'Śalya', ''),
 ('CH_SVAYAMVARA_BRAHMINS', 'The old and young brāhmaṇas at the svayaṃvara', 'BIBLE', L, 'AD-17-21', ''),
 ('CH_DRUPADA_PUROHITA', "Drupada's purohita", 'NEW', L, 'AD-17-30', ''),
 ('CH_NARADA', 'Nārada', 'BIBLE', A, 'Nārada', 'AD-04-04 AD-19-06 VA-02-06 VA-05-02 VA-31-02 VA-31-06 VA-04-02'),
 ('CH_BRAHMIN_ROBBED', 'The robbed brāhmaṇa', 'BIBLE', L, 'AD-19-01', ''),
 ('CH_ULUPI', 'Ulūpī', 'BIBLE', L, 'AD-19-03', ''),
 ('CH_CHITRAVAHANA', 'Citravāhana', 'BIBLE', L, 'AD-19-05', ''),
 ('CH_CHITRANGADAA', 'Citrāṅgadā', 'BIBLE', L, 'AD-19-05', ''),
 ('CH_SUBHADRA', 'Subhadrā', 'BIBLE', A, 'Subhadrā', ''),
 ('CH_SATYAKI', 'Sātyaki (Yuyudhāna)', 'BIBLE', A, 'Sātyaki Yuyudhāna', ''),
 ('CH_KRITAVARMAN', 'Kṛtavarman', 'BIBLE', A, 'Kṛtavarman', ''),
 ('CH_PRADYUMNA', 'Pradyumna', 'NEW', A, 'Pradyumna', ''),
 ('CH_SAMBA', 'Sāmba', 'BIBLE', A, 'Sāmba', ''),
 ('CH_AKRURA', 'Akrūra', 'NEW', A, 'Akrūra', ''),
 ('CH_UGRASENA', 'Ugrasena (Vṛṣṇi elder)', 'NEW', L, 'AD-19-09', ''),
 ('CH_ABHIMANYU', 'Abhimanyu', 'BIBLE', A, 'Abhimanyu Saubhadra', ''),
 ('GRP_UPAPANDAVA', "Draupadī's five sons", 'BIBLE', A, 'Prativindhya Sutasoma Śrutakarman Śatānīka Śrutasena Draupadeyas', 'VI-05-08 VI-05-09 AD-03-01'),
 ('CH_AGNI', 'Agni (as the brāhmaṇa stranger)', 'BIBLE', L, 'AD-20-09, AD-21-01..AD-21-05, AD-21-13, AD-21-19, SA-03-04', ''),
 ('CH_VARUNA', 'Varuṇa', 'BIBLE', L, 'AD-21-03, VA-03-06', ''),
 ('CH_MAYA', 'Maya', 'BIBLE', A, 'Maya', ''),
 ('GRP_ARMED_GODS', 'The armed gods at Khāṇḍava', 'NEW', L, 'AD-21-10', ''),
 ('CH_DARUKA', "Dāruka (Kṛṣṇa's charioteer)", 'BIBLE', L, 'SA-01-02', ''),
 ('CH_JARASANDHA', 'Jarāsaṃdha', 'BIBLE', L, 'SA-02-07..SA-02-10', ''),
 ('CH_MAGADHA_PRINCE', "Sahadeva, Jarāsaṃdha's son", 'BIBLE', L, 'SA-02-10', ''),
 ('CH_BHAGADATTA', 'Bhagadatta', 'BIBLE', L, 'SA-03-01', ''),
 ('CH_NILA', 'King Nīla of Māhiṣmatī', 'NEW', L, 'SA-03-04', ''),
 ('CH_SHISHUPALA', 'Śiśupāla', 'BIBLE', L, 'SA-03-03, SA-04-05..SA-04-11', ''),
 ('CH_BAHLIKA', 'Bāhlika (Kuru elder)', 'BIBLE', A, 'Bāhlika Bāhlīka', 'SA-03-02'),
 ('CH_SOMADATTA', 'Somadatta', 'BIBLE', A, 'Somadatta', ''),
 ('CH_BHURISHRAVAS', 'Bhūriśravas', 'BIBLE', A, 'Bhūriśravas', ''),
 ('CH_PRATIKAMIN', 'Prātikāmin', 'BIBLE', A, 'Prātikāmin', ''),
 ('CH_MAITREYA', 'Maitreya', 'BIBLE', A, 'Maitreya', ''),
 ('CH_KIRMIRA', 'Kirmīra', 'BIBLE', L, 'VA-01-10', ''),
 ('CH_SHAUNAKA_VANA', 'Śaunaka (the Vana sage)', 'NEW', L, 'VA-01-02', ''),
 ('CH_DHRISHTAKETU', 'Dhṛṣṭaketu of Cedi', 'BIBLE', A, 'Dhṛṣṭaketu', ''),
 ('CH_MARKANDEYA', 'Mārkaṇḍeya', 'BIBLE', A, 'Mārkaṇḍeya', 'SA-01-04'),
 ('CH_SHIVA', 'Śiva (as the Kirāta)', 'BIBLE', L, 'VA-03-03..VA-03-05, VA-20-01, VA-29-09', ''),
 ('CH_UMA', 'Umā', 'BIBLE', L, 'VA-03-04, VA-20-01', ''),
 ('CH_YAMA', 'Yama', 'BIBLE', L, 'VA-03-06', ''),
 ('CH_KUBERA', 'Kubera', 'BIBLE', L, 'VA-03-06, VA-15-01, VA-18-05, VA-18-06', ''),
 ('CH_MATALI', 'Mātali', 'BIBLE', L, 'VA-03-07, VA-03-08, VA-19-02, VA-20-02..VA-20-05', ''),
 ('CH_SHACI', 'Śacī (Indrāṇī)', 'BIBLE', L, 'VA-03-06', ''),
 ('CH_CHITRASENA', 'Citrasena (gandharva king)', 'BIBLE', L, 'VA-03-09, VA-20-02, VA-27-04..VA-27-09, VI-10-02', ''),
 ('CH_URVASHI', 'Urvaśī', 'BIBLE', L, 'VA-03-08, VA-03-09, VA-20-02', ''),
 ('CH_LOMASHA', 'Lomaśa', 'BIBLE', A, 'Lomaśa', ''),
 ('CH_BRIHADASHVA', 'Bṛhadaśva', 'BIBLE', A, 'Bṛhadaśva', ''),
 ('CH_PARVATA', 'Parvata (sage)', 'NEW', L, 'VA-06-03', ''),
 ('CH_AKRITAVRANA', 'Akṛtavraṇa', 'NEW', A, 'Akṛtavraṇa', ''),
 ('CH_HANUMAN', 'Hanumān', 'BIBLE', L, 'VA-14-02..VA-14-05', ''),
 ('GRP_KUBERA_RAKSHASAS', "Kubera's rākṣasa guards (Krodhavaśas)", 'BIBLE (X_YAKSHA_GUARD)', L, 'VA-15-01', ''),
 ('CH_JATASURA', 'Jaṭāsura', 'BIBLE', A, 'Jaṭāsura', ''),
 ('CH_ARSHTISHENA', 'Ārṣṭiṣeṇa', 'NEW', A, 'Ārṣṭiṣeṇa', ''),
 ('CH_MANIMAT', 'Maṇimat', 'NEW', A, 'Maṇimat', ''),
 ('CH_NAHUSHA', 'Nahuṣa (the python)', 'BIBLE', L, 'VA-22-01..VA-22-03', ''),
 ('CH_SATYABHAMA', 'Satyabhāmā', 'NEW', A, 'Satyabhāmā', 'VI-02-07'),
 ('CH_ARJUNA_BRAHMIN_FRIEND', "Arjuna's brāhmaṇa friend (3.180)", 'NEW', L, 'VA-23-02', ''),
 ('CH_SAMANGA', 'Samaṅga the cowherd', 'NEW', A, 'Samaṅga', ''),
 ('GRP_RASATALA_DANAVAS', 'The Dānavas of Rasātala and the kṛtyā', 'BIBLE (X_DANAVA) + NEW', L, 'VA-27-11, VA-27-12', ''),
 ('CH_JAYADRATHA', 'Jayadratha', 'BIBLE', A, 'Jayadratha', 'AD-13-10'),
 ('CH_KOTIKASHYA', 'Koṭikāśya', 'NEW', A, 'Koṭikāśya', ''),
 ('CH_INDRASENA', "Indrasena (Yudhiṣṭhira's charioteer)", 'BIBLE', A, 'Indrasena', 'VA-04-06'),
 ('CH_DHATREYIKA', "Draupadī's foster-sister maid", 'NEW', L, 'VA-29-06', ''),
 ('CH_YAKSHA_CRANE', 'The crane on the lake', 'BIBLE as CR_CRANE', L, 'VA-33-02', ''),
 ('CH_VIRATA', 'Virāṭa', 'BIBLE', A, 'Virāṭa', 'VA-04-11'),
 ('CH_SUDESHNA', 'Sudeṣṇā (Kaikeyī)', 'BIBLE', A, 'Sudeṣṇā Kaikeyī', 'VA-30-03 AD-12-17'),
 ('CH_KICHAKA', 'Kīcaka', 'BIBLE', A, 'Kīcaka', 'AD-16-21'),
 ('CH_UPAKICHAKAS', 'The 105 Upakīcakas', 'BIBLE (X_UPAKICHAKA)', L, 'VI-04-07, VI-04-08', ''),
 ('CH_JIMUTA', 'Jīmūta the wrestler', 'NEW', A, 'Jīmūta', ''),
 ('CH_UTTARA', 'Uttara (Bhūmiṃjaya)', 'BIBLE', A, 'Uttara Bhūmiṃjaya Vairāṭi', 'SA-03-02 VA-13-06'),
 ('CH_UTTARAA', 'Uttarā', 'BIBLE', A, 'Uttarā', ''),
 ('CH_SUSHARMAN', 'Suśarman of Trigarta', 'BIBLE', A, 'Suśarman', 'AD-17-19'),
 ('CH_SHATANIKA_MATSYA', "Śatānīka (Virāṭa's brother)", 'NEW', L, 'VI-05-08, VI-05-09', ''),
 ('CH_MATSYA_WARRIORS', 'Madirāśva, Sūryadatta, Śaṅkha (Matsya warriors)', 'NEW (+CH_SHANKHA)', L, 'VI-05-08', ''),
 ('CH_DOORKEEPER', "Virāṭa's doorkeeper", 'NEW', L, 'VI-11-04', ''),
 ('GRP_UPAPLAVYA_ALLIES', 'Kāśi king, Śaibya and the allies at Upaplavya', 'NEW', L, 'VI-12-04, VI-12-05', ''),
]

# --------------------------------------------------------------------------
# SETS. Each card gets at least one set. Ids ending in _NEW are not yet in
# 04_Production/02_Location_Bible.md. INL_* = told tale (shadow-puppet inlay
# style, STY_INLAY) for the extended version.
# --------------------------------------------------------------------------
SETS = [
 ('LOC_NAIMISHA_NEW', 'Naimiṣa forest: Sauti and the sages (outer frame)', 'AD-01-01..AD-01-07, AD-02-02..AD-02-04, AD-04-01'),
 ('LOC_SARPASATTRA', 'Janamejaya\'s snake sacrifice (inner frame)', 'AD-08-03..AD-08-08, AD-09-01..AD-09-03, AD-09-07, AD-09-09, AD-09-10, AD-10-08, AD-11-13, AD-11-14'),
 ('LOC_HASTINAPURA_COURT', 'Hāstinapura royal hall', 'AD-03-11, AD-08-02, AD-12-14, AD-13-02, AD-13-09, AD-15-11, AD-16-06, AD-16-13, AD-18-01..AD-18-08, AD-18-12, SA-07-15..SA-07-17, VA-01-08, VA-01-09, VA-27-13, VA-27-15, VI-05-02..VI-05-07'),
 ('LOC_HASTINAPURA_CHAMBERS', 'Hāstinapura palace rooms (Dhṛtarāṣṭra\'s, Satyavatī\'s)', 'AD-12-10, AD-12-15, AD-12-16, AD-12-18, AD-15-01, AD-15-05, AD-16-04, AD-16-05, AD-16-07, SA-05-03..SA-05-05, SA-05-08, SA-05-09, VA-01-04, VA-01-06, VA-01-07, VA-03-11, VA-03-13, VA-27-01..VA-27-03'),
 ('LOC_HASTINAPURA_CITY', 'Hāstinapura city, gates and streets', 'AD-12-07, AD-13-03, AD-13-07, AD-13-10, AD-14-13, AD-18-11, SA-07-12, SA-07-14, VA-01-01'),
 ('LOC_HASTINAPURA_OUTSKIRTS', 'Outside Hāstinapura: the well where the ball falls', 'AD-15-10'),
 ('LOC_WOMENS_QUARTERS', 'Antaḥpura, Hāstinapura (Gāndhārī; Draupadī\'s room on the dice day)', 'AD-13-08, SA-06-09, SA-06-10, SA-07-13'),
 ('LOC_STOREROOM', 'The ghee-pot store (the 101 pots)', 'AD-13-08'),
 ('LOC_PALACE_GROUNDS', 'Palace grounds where the boys play', 'AD-15-02'),
 ('LOC_PALACE_KITCHEN', 'The dining room (eating in the dark)', 'AD-15-14'),
 ('LOC_GANGA_HASTINAPURA', 'Gaṅgā bank near Hāstinapura (Pratīpa, Gaṅgā, Pāṇḍu\'s funeral)', 'AD-12-03..AD-12-05, AD-14-14'),
 ('LOC_BRAHMA_SABHA', 'Brahmā\'s hall (Mahābhiṣa sees Gaṅgā; the Vasus)', 'AD-12-01, AD-12-02'),
 ('LOC_VASISHTHA_HERMITAGE', 'Vasiṣṭha\'s hermitage on Meru\'s flank and his wish-cow (Gaṅgā\'s telling; the CE does not name her Nandinī here)', 'AD-12-06'),
 ('LOC_GANGA_ARROWDAM', 'Gaṅgā held by arrows', 'AD-12-08'),
 ('LOC_YAMUNA_FERRY', 'Yamunā ferry (Parāśara; Śaṃtanu smells the fragrance)', 'AD-09-06, AD-12-09'),
 ('LOC_DASA_SETTLEMENT', 'Fisher settlement: the vow', 'AD-12-11'),
 ('LOC_KURU_PLAIN', 'Kurukṣetra and the Hiraṇvatī (Citrāṅgada\'s duel; the gate of Kurukṣetra)', 'AD-12-12, VA-10-03'),
 ('LOC_KASHI', 'Kāśi svayaṃvara', 'AD-12-13'),
 ('LOC_NIYOGA_CHAMBER', 'Niyoga bedchamber', 'AD-12-19'),
 ('LOC_GANDHARA', 'Gāndhāra palace (the blindfold)', 'AD-13-03'),
 ('LOC_KUNTIBHOJA', 'Kuntibhoja\'s palace (Durvāsas, the Sun, the svayaṃvara)', 'AD-13-04, AD-13-06, VA-32-04, VA-32-05'),
 ('LOC_MADRA', 'Madra court (Mādrī bought from Śalya)', 'AD-13-06'),
 ('LOC_ASHVA_RIVER', 'Aśvanadī: the basket', 'AD-13-04, VA-32-06'),
 ('LOC_CAMPA_GHAT', 'Campā / the Gaṅgā where Adhiratha finds the basket', 'VA-32-07'),
 ('LOC_SHATASHRINGA', 'Himālaya slopes and Śataśṛṅga (Pāṇḍu\'s forest years)', 'AD-13-07, AD-13-11, AD-13-12, AD-14-01, AD-14-02, AD-14-04..AD-14-12'),
 ('LOC_PRAMANAKOTI', 'Pramāṇakoṭi on the Gaṅgā (the poisoning)', 'AD-15-03, AD-15-04'),
 ('LOC_TAPOVANA', 'Forest hermitages (Bharadvāja; Rāma Jāmadagnya; Dhaumya\'s Utkocaka)', 'AD-15-07, AD-15-08, AD-17-15'),
 ('LOC_YAJA_ASHRAMA', 'Yāja and Upayāja\'s holy dwelling of brāhmaṇas near the Kalmāṣī, on the Gaṅgā bank (1.155.5)', 'AD-17-02'),
 ('LOC_AHICCHATRA', 'Ahicchatrā: Drupada\'s city and hall as king of the northern Pañcālas (1.121.10; the insult, 1.122, where the CE does not name the city); the city the pupils crush and Pārtha wins, given to Droṇa (1.128.4, 17–18)', 'AD-15-09, AD-16-03'),
 ('LOC_KAMPILYA', 'Kāmpilya: Drupada\'s court and palace', 'AD-16-03, AD-17-17, AD-17-29..AD-17-36, AD-18-09, AD-18-10'),
 ('LOC_DRONA_ASHRAMA', 'Droṇa\'s school at Hāstinapura', 'AD-15-12, AD-15-13, AD-15-16, AD-15-17, AD-17-06'),
 ('LOC_SAL_FOREST', 'Forest by day (Ekalavya; the dawn walk with Hiḍimbā, and her days with Bhīma: "great śāla forests", 1.143.24; the CE gives no length of time; the road from forest to forest, and Vyāsa, 1.144.1–11; a halt on the road north, where Vyāsa tells of the five husbands, 1.157: the CE does not say where; the road south to Pañcāla, forests and lakes, 1.176.4)', 'AD-15-15, AD-16-19, AD-16-20, AD-16-21, AD-17-07, AD-17-16'),
 ('LOC_GANGA_SHALLOWS', 'Gaṅgā shallows: the crocodile', 'AD-15-18'),
 ('LOC_RANGABHUMI', 'The tournament arena', 'AD-15-19..AD-15-24, AD-16-01, AD-16-02'),
 ('LOC_HASTINAPURA_ROAD', 'Road out of Hāstinapura (send-offs)', 'AD-16-08, SA-01-02'),
 ('LOC_VARANAVATA_TOWN', 'Vāraṇāvata town: the welcome, the homes, the lodging (1.134.1–10)', 'AD-16-09'),
 ('LOC_VARANAVATA', 'Vāraṇāvata and the lac house', 'AD-16-09..AD-16-11, AD-16-13'),
 ('LOC_FOREST_NIGHT', 'Deep forest at night (the escape; the banyan; Hiḍimba)', 'AD-16-12, AD-16-14..AD-16-18'),
 ('LOC_GANGA_NIGHT', 'The Gaṅgā by night (Aṅgāraparṇa; the CE has no Gaṅgā crossing after the lac house: that is *1494 and App. 85)', 'AD-17-08..AD-17-10, AD-19-03'),
 ('LOC_EKACHAKRA', 'Ekacakrā town and the brāhmaṇa\'s house', 'AD-16-21..AD-16-25, AD-16-27, AD-17-01, AD-17-07'),
 ('LOC_BAKA_FOREST', 'Baka\'s forest near Ekacakrā (*bakavana*, 1.152.17: the food, 1.151.1–2; the tree-fight, 1.151.16; the compact, 1.152.1–5)', 'AD-16-26, AD-16-27'),
 ('LOC_DRUPADA_ALTAR', 'Drupada\'s fire altar (the twins rise)', 'AD-17-03..AD-17-05'),
 ('LOC_POTTER_HUT', 'The potter\'s workshop at Kāmpilya (*kumbhakārasya śālā*, 1.176.6)', 'AD-17-16, AD-17-25..AD-17-28, AD-17-30'),
 ('LOC_SVAYAMVARA_ARENA', 'The svayaṃvara enclosure northeast of the city (1.176.16)', 'AD-17-17..AD-17-25'),
 ('LOC_KHANDAVAPRASTHA', 'Khāṇḍavaprastha → Indraprastha city', 'AD-18-13, AD-20-04'),
 ('LOC_INDRAPRASTHA_HALL', 'Indraprastha palace and first hall', 'AD-18-14, AD-18-16, AD-19-01, AD-19-02, AD-20-03, AD-20-05..AD-20-07, SA-01-01'),
 ('LOC_TIRTHA_FORDS', 'Tīrthas and river fords (montage plates); the five tīrthas on the southern sea (1.208.1–4)', 'AD-19-03, AD-19-04, AD-19-06, AD-20-02, VA-05-05, VA-06-05, VA-08-01, VA-09-04, VA-09-08, VA-10-04'),
 ('LOC_NAGA_PALACE', 'Kauravya\'s nāga palace under the Gaṅgā', 'AD-19-03'),
 ('LOC_MANALURA', 'Maṇalūra', 'AD-19-05, AD-19-07'),
 ('LOC_PRABHASA', 'Prabhāsa', 'AD-19-08, VA-08-07, VA-09-01..VA-09-03'),
 ('LOC_RAIVATAKA', 'Raivataka hill festival', 'AD-19-08..AD-19-11'),
 ('LOC_DVARAKA_SUDHARMA', 'Sudharmā hall, Dvārakā', 'AD-19-12, AD-19-13, AD-20-01'),
 ('LOC_DVARAKA_CITY', 'Dvārakā city: decorated for Arjuna (1.210.16–18); the wedding (1.213.12)', 'AD-19-08, AD-20-02'),
 ('LOC_YAMUNA_GROVE', 'Yamunā picnic grove', 'AD-20-08, AD-20-09, AD-21-01..AD-21-04'),
 ('LOC_KHANDAVA', 'Khāṇḍava forest (burning)', 'AD-21-05..AD-21-14, AD-21-19, AD-21-20'),
 ('LOC_BINDUSARAS_NEW', 'Bindusaras, north of Kailāsa (Maya fetches the mace, conch and crystal)', 'SA-01-03'),
 ('LOC_MAYA_SABHA', 'Maya\'s hall at Indraprastha', 'SA-01-03..SA-01-05, SA-01-07, SA-02-01..SA-02-04, SA-05-01, SA-05-02, SA-05-10'),
 ('LOC_GIRIVRAJA', 'Girivraja (Magadha)', 'SA-02-06..SA-02-10'),
 ('LOC_DIGVIJAYA_MONTAGE_NEW', 'The four conquests (montage plates)', 'SA-03-01..SA-03-06'),
 ('LOC_RAJASUYA_NEW', 'The Rājasūya sacrificial enclosure at Indraprastha', 'SA-04-01..SA-04-08, SA-04-10..SA-04-12, SA-05-06, SA-05-07'),
 ('LOC_DYUTA_SABHA', 'The dice hall at Hāstinapura', 'SA-05-10, SA-06-01..SA-06-08, SA-06-11..SA-06-16, SA-06-18, SA-06-19, SA-07-01..SA-07-11'),
 ('LOC_VIDURA_HOUSE', 'Vidura\'s house (Kuntī stays)', 'SA-07-12'),
 ('LOC_GANGA_EXILE', 'Gaṅgā bank, the Pramāṇa banyan (first night of exile)', 'VA-01-02, VA-01-03'),
 ('LOC_KAMYAKA', 'Kāmyaka forest camp', 'VA-01-05, VA-01-06, VA-01-10, VA-02-01..VA-02-04, VA-02-08, VA-03-01, VA-03-12, VA-03-14, VA-04-21, VA-04-22, VA-05-01, VA-05-03, VA-05-04, VA-06-01..VA-06-04, VA-23-01..VA-23-04, VA-23-11, VA-26-01..VA-26-03, VA-28-01, VA-29-01..VA-29-09, VA-30-01, VA-30-13, VA-31-07'),
 ('LOC_DVAITAVANA', 'Dvaitavana lake and forest', 'VA-02-09..VA-02-21, VA-21-02, VA-27-04..VA-27-09, VA-27-16, VA-33-01, VA-33-07, VI-01-01..VI-01-09'),
 ('LOC_HIMALAYA', 'Himālaya: Indrakīla and the high passes', 'VA-03-02..VA-03-07, VA-06-11, VA-12-01, VA-13-01..VA-13-05, VA-20-01'),
 ('LOC_AMARAVATI', 'Amarāvatī, Indra\'s city', 'VA-03-08..VA-03-10, VA-20-02, VA-20-03, VA-20-06'),
 ('LOC_VAITARANI_ALTAR_NEW', 'Vaitaraṇī and the earth-altar', 'VA-08-02'),
 ('LOC_MAHENDRA_NEW', 'Mount Mahendra (Akṛtavraṇa; Rāma Jāmadagnya appears)', 'VA-08-03, VA-08-06'),
 ('LOC_BADARI_NEW', 'Badarī, Nara-Nārāyaṇa hermitage', 'VA-13-06, VA-14-01, VA-16-01, VA-16-02'),
 ('LOC_KADALI_GROVE_NEW', 'The plantain grove where Hanumān lies', 'VA-14-02..VA-14-05'),
 ('LOC_KUBERA_LAKE_NEW', 'Kubera\'s saugandhika lake', 'VA-15-01, VA-15-02'),
 ('LOC_GANDHAMADANA', 'Gandhamādana', 'VA-17-01, VA-21-01'),
 ('LOC_ARSHTISHENA_ASHRAMA_NEW', 'Ārṣṭiṣeṇa\'s hermitage (and Kubera\'s peak above it)', 'VA-17-02, VA-18-01..VA-18-06, VA-19-01..VA-19-03, VA-20-07'),
 ('LOC_NIVATAKAVACHA', 'The sea-fort and Hiraṇyapura', 'VA-20-04, VA-20-05'),
 ('LOC_PYTHON_CAVE', 'The python\'s cave', 'VA-22-01..VA-22-03'),
 ('LOC_ROADSIDE_CAMP', 'Duryodhana\'s camp on the way home (the fast)', 'VA-27-10, VA-27-11'),
 ('LOC_UNDERWORLD', 'Rasātala (the Dānavas)', 'VA-27-12'),
 ('LOC_VAISHNAVA_YAJNA_NEW', 'Duryodhana\'s Vaiṣṇava sacrifice at Hāstinapura', 'VA-27-14'),
 ('LOC_KARNA_HOUSE_NEW', 'Karṇa\'s house; his midday worship', 'AD-13-05, VA-32-01..VA-32-03, VA-32-08'),
 ('LOC_YAKSHA_LAKE', 'The Yakṣa\'s lake', 'VA-33-02..VA-33-06'),
 ('LOC_MATSYA_ROAD_NEW', 'Road to Matsya along the Yamunā', 'VI-02-01'),
 ('LOC_SHAMI_CREMATION', 'Cremation ground and the śamī tree', 'VI-02-02..VI-02-04, VI-04-07, VI-04-08, VI-06-10, VI-06-11, VI-07-01..VI-07-07, VI-10-09'),
 ('LOC_VIRATA_COURT', 'Virāṭa\'s hall', 'VI-02-05, VI-02-06, VI-02-08, VI-03-01, VI-03-02, VI-03-07, VI-03-08, VI-04-09, VI-05-01, VI-05-08, VI-11-01..VI-11-08, VI-12-01..VI-12-03'),
 ('LOC_VIRATA_PALACE', 'Virāṭa\'s palace: Sudeṣṇā\'s rooms, kitchen, dance hall, women\'s quarters', 'VI-02-07, VI-03-03, VI-03-05, VI-03-06, VI-03-09, VI-04-01..VI-04-06, VI-04-10, VI-06-02..VI-06-05'),
 ('LOC_MATSYA_ARENA_NEW', 'The wrestling ground at Brahmā\'s festival', 'VI-03-04'),
 ('LOC_VIRATA_PLAINS', 'Matsya plains: the southern raid and the northern raid', 'VI-05-09..VI-05-13, VI-06-01, VI-06-06..VI-06-09, VI-07-08..VI-10-08'),
 ('LOC_UPAPLAVYA', 'Upaplavya: the allies and the wedding', 'VI-12-04, VI-12-05'),
]
# Told tales (EXT cards, plus the few MAIN cards that are told in a frame)
INLAY = [
 ('INL_PARASHURAMA', 'Rāma Jāmadagnya: Samantapañcaka, Ṛcīka, Reṇukā, Kārtavīrya', 'AD-02-01, AD-12-17, VA-08-04..VA-08-06'),
 ('INL_PAUSHYA', 'Pauṣya: Āruṇi, Upamanyu, Veda, Uttaṅka', 'AD-03-01..AD-03-10'),
 ('INL_PAULOMA', 'Pauloma: Pulomā, Cyavana\'s birth, Ruru', 'AD-04-02..AD-04-05'),
 ('INL_JARATKARU', 'Jaratkāru and Āstīka\'s birth', 'AD-05-01, AD-07-08, AD-08-01'),
 ('INL_GARUDA', 'Kadrū, Vinatā, the churning, Garuḍa and the amṛta', 'AD-05-02..AD-07-03'),
 ('INL_PARIKSHIT', 'Parikṣit, Śṛṅgin\'s curse, Takṣaka', 'AD-07-04..AD-07-07'),
 ('INL_UPARICARA', 'Uparicara Vasu; the fish-born twins', 'AD-09-04, AD-09-05'),
 ('INL_EARTH_BURDEN', 'The Earth\'s burden; the gods descend', 'AD-09-08'),
 ('INL_SHAKUNTALA', 'Duḥṣanta and Śakuntalā', 'AD-10-01..AD-10-07'),
 ('INL_YAYATI', 'Kaca, Devayānī, Śarmiṣṭhā, Yayāti', 'AD-11-01..AD-11-12'),
 ('INL_MANDAVYA', 'Aṇī-Māṇḍavya on the stake', 'AD-13-01'),
 ('INL_VYUSHITASHVA', 'Vyuṣitāśva and Bhadrā', 'AD-14-03'),
 ('INL_KRIPA', 'Kṛpa and Kṛpī in the reeds', 'AD-15-06'),
 ('INL_TAPATI_VASISHTHA', 'Tapatī; Vasiṣṭha and Viśvāmitra; Kalmāṣapāda; Parāśara and Aurva', 'AD-17-11..AD-17-14'),
 ('INL_FIVE_INDRAS', 'The five Indras', 'AD-17-34'),
 ('INL_SUNDA_UPASUNDA', 'Sunda, Upasunda and Tilottamā', 'AD-18-15'),
 ('INL_VARGA', 'Vargā and the five crocodiles', 'AD-19-06'),
 ('INL_SHARNGAKA', 'Mandapāla, Jaritā and the four chicks', 'AD-21-15..AD-21-18'),
 ('INL_DIVINE_HALLS', 'The halls of the gods', 'SA-01-06'),
 ('INL_JARASANDHA_BIRTH', 'Jarāsaṃdha\'s birth from two halves', 'SA-02-05'),
 ('INL_SHISHUPALA_BIRTH', 'Śiśupāla\'s birth', 'SA-04-09'),
 ('INL_PRAHLADA_SUDHANVAN', 'Prahlāda and Sudhanvan', 'SA-06-17'),
 ('INL_SAUBHA', 'Saubha: Śālva\'s flying city attacks Dvārakā', 'VA-02-05..VA-02-07'),
 ('INL_PRAHLADA_BALI', 'Prahlāda\'s teaching to Bali (Draupadī quotes it)', 'VA-02-13'),
 ('INL_NALA', 'Nala and Damayantī', 'VA-04-01..VA-04-20'),
 ('INL_TIRTHAS', 'Pulastya\'s tīrthas', 'VA-05-02'),
 ('INL_AGASTYA_VRITRA_SAGARA', 'Agastya and Vātāpi; Vṛtra; the Vindhya; Sagara; Bhagīratha', 'VA-06-06..VA-06-10'),
 ('INL_RISHYASHRINGA', 'Ṛśyaśṛṅga', 'VA-07-01..VA-07-05'),
 ('INL_CYAVANA', 'Cyavana and Sukanyā', 'VA-09-05..VA-09-07'),
 ('INL_MANDHATR_JANTU_USHINARA', 'Māndhātṛ; Somaka and Jantu; Uśīnara, the hawk and the dove', 'VA-10-01, VA-10-02, VA-10-05'),
 ('INL_ASHTAVAKRA', 'Aṣṭāvakra', 'VA-11-01..VA-11-03'),
 ('INL_YAVAKRITA', 'Yavakrīta, Raibhya, Arvāvasu', 'VA-12-02..VA-12-06'),
 ('INL_MARKANDEYA', 'Mārkaṇḍeya\'s tales (Matsya, the banyan child, Kali, Dhundhumāra, the hunter of Mithilā)', 'VA-23-05..VA-23-10, VA-23-12, VA-24-01..VA-24-05'),
 ('INL_SKANDA', 'Agni, Aṅgiras and the birth of Skanda', 'VA-25-01..VA-25-08'),
 ('INL_MUDGALA', 'Mudgala', 'VA-28-02, VA-28-03'),
 ('INL_RAMA', 'The story of Rāma', 'VA-30-02..VA-30-12'),
 ('INL_SAVITRI', 'Sāvitrī and Satyavān', 'VA-31-01..VA-31-06'),
]

# --------------------------------------------------------------------------
# NAMED PROPS found by alias (reuse lists). Plain props are in the hand file.
# --------------------------------------------------------------------------
PROPS = [
 ('PR_GANDIVA', 'Gāṇḍīva', 'Gāṇḍīva'),
 ('PR_DEVADATTA', 'Devadatta conch', 'Devadatta'),
 ('PR_KAUMODAKI', 'Kaumodakī mace', 'Kaumodakī'),
 ('PR_KRISHNA_DISCUS', 'Kṛṣṇa\'s discus', 'discus'),
 ('PR_SHARNGA', 'Śārṅga bow', 'Śārṅga'),
 ('PR_DICE', 'Dice (any game)', 'dice die game'),
 ('PR_KIRITA', 'Arjuna\'s diadem (kirīṭa)', 'diadem kirīṭa crown'),
 ('PR_KARNA_ARMOUR', 'Karṇa\'s armour and earrings', 'earrings earring armour'),
 ('PR_INDRA_SPEAR', 'Indra\'s spear (śakti) for Karṇa', 'spear'),
 ('PR_BANNERS', 'Banners and flags', 'banner banners flag'),
 ('PR_CHARIOTS', 'Chariots (any)', 'chariot chariots'),
 ('PR_MACE', 'Maces (any)', 'mace maces'),
 ('PR_BOW_ARROWS', 'Bows, arrows, quivers (any)', 'bow bows arrow arrows quiver quivers'),
 ('PR_SWORD', 'Swords (any)', 'sword swords'),
 ('PR_CONCH', 'Conches (any)', 'conch conches'),
 ('PR_GARLAND', 'Garlands', 'garland garlands'),
 ('PR_UMBRELLA', 'Royal umbrella and chowries', 'umbrella chowrie fans'),
 ('PR_THRONE_SEATS', 'Thrones and royal seats', 'throne thrones seat seats'),
 ('PR_FIRE_ALTAR', 'Fire altars and sacrificial fires', 'altar sacrifice sacrificial'),
 ('PR_DEERSKIN_BARK', 'Deerskins and bark cloth', 'deerskin deerskins bark'),
 ('PR_VESSEL_POT', 'Vessels and pots', 'vessel pot pots jar'),
 ('PR_TORCH_LAMP', 'Torches and lamps', 'torch torches lamp lamps'),
]

def words_re(words):
    ws = sorted(set(words.split()), key=len, reverse=True)
    return re.compile(r'(?<![\wāīūṛṝḷṅñṭḍṇśṣḥṃ])(' + '|'.join(re.escape(w) for w in ws) + r')(?![\wāīūṛṝḷṅñṭḍṇśṣḥṃ])')

def excl(spec):
    out = set()
    for p in spec.split():
        out |= set(rng(p)) if '..' in p else {p}
    return out

def main():
    os.makedirs(OUT, exist_ok=True)
    problems = []
    # ---------------- characters
    rows = []
    for cid, name, status, mode, spec, ex in CHARS:
        exset = excl(ex) if ex else set()
        if mode == A:
            rx = words_re(spec)
            hit = [c['id'] for c in CARDS if c['id'] not in exset and rx.search(c['ce'].replace('Kṛṣṇa Dvaipāyana', 'Dvaipāyana'))]
            spk = [c['id'] for c in CARDS if c['id'] in hit and any(rx.search(s) for s in c['spk'])]
        else:
            hit = [x for x in rng(spec) if x not in exset]
            spk = []
        if not hit:
            problems.append('no card for ' + cid)
            continue
        tags = collections.Counter(CARDS[IDX[h]]['tag'] for h in hit)
        films = sorted({CARDS[IDX[h]]['film'] for h in hit})
        rows.append((cid, name, status, len(hit), tags.get('MAIN', 0), tags.get('EXT', 0) + tags.get('FRAME', 0),
                     len(spk), '+'.join(films), hit[0], hit[-1], hit))
    with open(os.path.join(OUT, 'G1_CHARACTER_APPEARANCES.md'), 'w', encoding='utf-8') as f:
        f.write('# G1 · Character appearances in the Part 1 scene spines (generated)\n\n')
        f.write('Generated by `tools/build_registers.py` from the four scene spines. Do not edit by hand.\n\n')
        f.write('- **Cards** = spine cards where the character is named in CE text (scene or mention). For gods and clashing names the list is the on-screen cards, chosen by hand.\n')
        f.write('- **Speaks** = cards with a CE line attributed to the character (auto-detected; 0 for hand lists).\n')
        f.write('- **Status** BIBLE = already has a CHAR entry in `04_Production/01_Cast_and_Look_Bible.md`; NEW = needs one.\n\n')
        f.write('| CHAR | Name | Status | Cards | MAIN | EXT/FRAME | Speaks | Film | First | Last |\n|---|---|---|---|---|---|---|---|---|---|\n')
        for r in sorted(rows, key=lambda r: -r[3]):
            f.write('| `%s` | %s | %s | %d | %d | %d | %d | %s | %s | %s |\n' % r[:10])
        f.write('\n## Card lists\n\n')
        for r in rows:
            f.write('- `%s` (%d): %s\n' % (r[0], len(r[10]), ', '.join(r[10])))
    # ---------------- sets
    assigned = collections.defaultdict(list)
    setrows = []
    for sid, name, spec in SETS + INLAY:
        ids = rng(spec)
        for i in ids:
            assigned[i].append(sid)
        films = sorted({CARDS[IDX[i]]['film'] for i in ids})
        setrows.append((sid, name, len(ids), '+'.join(films), ids))
    missing = [c['id'] for c in CARDS if c['id'] not in assigned]
    if missing:
        problems.append('cards with no set: ' + ', '.join(missing))
    with open(os.path.join(OUT, 'G2_SET_REUSE.md'), 'w', encoding='utf-8') as f:
        f.write('# G2 · Set reuse register (generated)\n\n')
        f.write('Every one of the %d cards is assigned to at least one set (checked by the script). ' % len(CARDS))
        f.write('A set used by several cards is built once, at full detail, and its master plate is the reference image every time it returns.\n\n')
        f.write('`_NEW` = not yet in `04_Production/02_Location_Bible.md`. `INL_` = a told tale, staged in the inlay style (STY_INLAY) for the extended cut.\n\n')
        f.write('| SET | Set | Cards | Film | Card IDs |\n|---|---|---|---|---|\n')
        for sid, name, n, films, ids in sorted(setrows, key=lambda r: (r[0].startswith('INL_'), -r[2])):
            f.write('| `%s` | %s | %d | %s | %s |\n' % (sid, name, n, films, ', '.join(ids)))
    # ---------------- props
    prow = []
    for pid, name, words in PROPS:
        rx = words_re(words)
        hit = [c['id'] for c in CARDS if rx.search(c['ce'])]
        if not hit:
            problems.append('no card for ' + pid)
        prow.append((pid, name, hit))
    with open(os.path.join(OUT, 'G3_PROP_REUSE.md'), 'w', encoding='utf-8') as f:
        f.write('# G3 · Prop reuse (generated)\n\n')
        f.write('Cards whose CE text names the prop (by keyword). Use this list to pull the locked prop sheet for every scene it is in. ')
        f.write('Keyword search over-collects (a "die" may be a verb, "seat" may be any seat); the hand register `02_PROPS_WEAPONS_CHARIOTS.md` is the authority for what each prop looks like.\n\n')
        f.write('| PROP | Prop | Cards | Card IDs |\n|---|---|---|---|\n')
        for pid, name, hit in prow:
            f.write('| `%s` | %s | %d | %s |\n' % (pid, name, len(hit), ', '.join(hit)))
    # ---------------- report
    print('cards', len(CARDS), '| characters', len(rows), '| sets', len(SETS), '| inlay tales', len(INLAY), '| props', len(PROPS))
    print('NEW characters:', sum(1 for r in rows if r[2].startswith('NEW')))
    print('NEW sets:', sum(1 for s in SETS if s[0].endswith('_NEW')))
    print('problems:', problems or 'none')
    return 1 if problems else 0

if __name__ == '__main__':
    sys.exit(main())
