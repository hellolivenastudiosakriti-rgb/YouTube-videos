"""TEASER60 look v2: Indian look (Captain's note: v1 came out "Roman").

Why v1 looked Roman: words like bronze-scaled armour, leather and bronze, wool shawl, composite bow, and no Indian
costume vocabulary. Image models fill that gap with Greco-Roman epics. v2 names every Indian garment, ornament,
weapon and building outright and bans the Roman / Greek ones by name.
Faces: Kathadeep's locked faces stay (Captain's decision 7). Only costume, ornament and setting change here.
Puranic / popular iconography is allowed where the CE is silent (Captain).
"""

INDIA = ("Unmistakably ancient Indian, from Indian temple sculpture and classical Indian painting: Indian faces and features "
         "of the Indian subcontinent, Indian skin tones from wheat to deep dusky brown; unstitched draped silk dhoti "
         "(antarīya) with pleats, uttarīya over the shoulder, sacred thread, tall jewelled gold mukuṭa crowns, kuṇḍala "
         "earrings, keyūra armlets, layered gold hāra necklaces, waist chains, sandal-paste tilaka, kohl-lined eyes, "
         "jasmine and marigold garlands; looks like the grandest Indian mythological film ever made, "
         "glamorous, larger than life, every person strikingly good-looking")
NOT_ROMAN = ("NOT Roman, NOT Greek, NOT European, NOT a Hollywood sword-and-sandal film: no toga, no tunic, no Roman cuirass "
             "or muscle armour, no plumed or crested helmet, no cape, no legionary shield, no Greek columns, no white marble "
             "temple; no sherwani, no Mughal or later-era dress or architecture, no modern objects, no halo")

ARMOUR = ("Indian kavaca armour: gold-plated and engraved with lotus, makara and kīrtimukha motifs over padded silk, "
          "gold arm and wrist guards; never a Roman cuirass")

CHAR = {
 'SHK_B': ("lean sharp-featured prince of Gāndhāra in north-west India, about 65: fair wheat skin, narrow clever kohl-lined "
           "light-brown eyes, hooked nose, thin lips with a habitual slight smile, grey pointed beard, long fingers with "
           "ruby and silver rings; black-and-maroon silk dhoti, a black pashmina shawl heavy with gold zari embroidery, "
           "a small jewelled silk turban, a ruby kuṇḍala in each ear, a silk dice pouch at the waist sash"),
 'SNJ_B': ("lean sūta bard and charioteer, about 63: warm brown skin, clear watchful eyes, close-cropped grey beard, white "
           "sandal tilaka, white cotton dhoti and uttarīya with a thin red border, sacred thread, rudrākṣa beads, a little "
           "battlefield dust on the face, eyes that have seen too much"),
 'X_SOLDIER_KURU': ("foot soldiers of ancient India, Kaurava side: brown Indian faces, thick moustaches, red-and-black cotton "
                    "dhotis tucked up for battle, padded cotton battle jackets set with small iron plates, red cloth turbans, "
                    "tall bamboo longbows, spears with red pennants, round hide shields with brass bosses"),
 'X_SOLDIER_PANDAVA': ("foot soldiers of ancient India, Pāṇḍava side: brown Indian faces, thick moustaches, white-and-saffron "
                       "cotton dhotis tucked up for battle, padded cotton battle jackets set with small iron plates, white "
                       "cloth turbans, tall bamboo longbows, spears with saffron pennants, round hide shields with brass bosses"),
 'BHS_A': ("Devavrata, age 38, the handsomest prince of Hastināpura: very tall, long-limbed, broad-shouldered; long oval face, "
           "high cheekbones, deep-set steady eyes, strong straight nose, thin firm lips; wheat-brown skin; perfectly upright; "
           "long black hair in a high topknot bound with a gold band, short black beard, bare muscular chest with a gold hāra "
           "and the sacred thread, gold kuṇḍala and keyūra armlets, white silk dhoti with a broad gold border, sandal tilaka; "
           "for the vow a white uttarīya over one shoulder; a great bamboo longbow"),
 'X_KING': ("kings of the many kingdoms of ancient India: tall jewelled gold mukuṭa crowns and silk turbans, silk dhotis and "
            "uttarīyas in saffron, crimson, emerald and indigo, heavy gold necklaces and pearl strings, kuṇḍala, armlets, "
            "tilaka, Indian faces with moustaches and beards"),
 'KRN_B': ("Karṇa, about 26: very tall lion-built man, broad chest, narrow waist, warm golden-bronze skin with a natural sheen, "
           "large wide eyes, straight heavy brows, strong square jaw, calm proud mouth, long wavy dark hair loose to the "
           "shoulders, light stubble; the god-given golden kavaca grown on his chest and back like living gold scales shaped "
           "like temple ornament, two radiant gold kuṇḍala earrings glowing softly; red-and-gold silk dhoti, gold keyūra, "
           "sun-disk tilaka on the forehead"),
 'DRP_A': ("Draupadī, about 18, the most beautiful woman in the world: dusky śyāmā skin with a blue-lotus glow, very large "
           "lotus-petal eyes lined with kohl, strong arched brows, full lips, a small red bindī, extremely long blue-black "
           "curling hair to the knees woven with jasmine; glamorous royal Indian heroine in a deep-crimson and gold silk "
           "saree-style drape (antarīya and uttarīya), heavy antique temple gold jewellery: maang-ṭīkā, layered necklaces, "
           "large kuṇḍala, armlets, stacks of gold bangles, a jewelled gold waist belt, anklets; divine radiance, a regal, "
           "fearless gaze; glamorous yet dignified"),
 'YUD_D': ("King Yudhiṣṭhira, about 37: tall, golden-fair skin like pure gold, lion-like frame, prominent strong nose, large "
           "long eyes, gentle steady gaze, head slightly inclined as if listening; full neat beard; tall gold mukuṭa crown "
           "set with pearls, white silk dhoti and uttarīya with a gold border, many strings of pearls, sacred thread, sandal "
           "tilaka, gold kuṇḍala, calm hands"),
 'DRP_C': ("Queen Draupadī, about 35, still breathtakingly beautiful: dusky śyāmā skin, huge lotus-petal eyes with smudged "
           "kohl, strong arched brows, full lips, the red sindūra in her parting, extremely long blue-black curling hair loose "
           "and wild; a single deep-crimson silk garment wrapped as one cloth (ekavastrā), her jewellery torn away, faint red "
           "marks where the bangles were; a queen on fire: magnificent, furious, regal, unbroken"),
 'BHM_D': ("Bhīma, about 36: a giant, warm sun-browned golden skin, enormously broad shoulders, very thick long arms, barrel "
           "chest, thick neck, wide open face with laughing eyes that turn terrifying in rage, broad nose, thick curly beard; "
           "hair in a topknot tied with a red silk band; red-and-gold silk dhoti, massive gold keyūra on huge arms, gold "
           "wrist cuffs, a heavy gold hāra, sacred thread; a giant gold-banded iron gadā mace"),
 'BHS_D': ("Bhīṣma the grandsire, very old but upright: very tall, long oval face, deep-set steady eyes, strong straight nose; "
           "wheat-brown weathered skin, long white hair and long white beard; white silk turban with a silver jewel, white "
           "silver-plated Indian kavaca engraved with lotus motifs over white silk, white uttarīya, sacred thread, sandal "
           "tilaka; white horses; a tall pole with a golden palm-tree banner with five stars; a white seashell conch"),
 'ARJ_H': ("Arjuna, about 48: dusky śyāma skin, lean, high lion-like shoulders and long arms, long lotus-shaped eyes with "
           "intense focus, sharp straight nose, firm jaw, bowstring calluses and thin scars on the forearms, short beard with "
           "first grey at the temples; tall jewelled gold kirīṭa crown, " + ARMOUR + ", two great quivers, the bow Gāṇḍīva, "
           "the Devadatta conch"),
 'CR_HORSE_WHITE_ARJUNA': ("four silver-white horses, like white clouds, with gold-embroidered Indian caparisons, gold bells, "
                           "plumes and marigold garlands"),
 'CR_APE_BANNER': ("the kapidhvaja: a fierce vānara figure like Hanumān, with a long tail, crouching atop Arjuna's banner pole"),
}

LOC = {
 'LOC_DYUTA_SABHA': ("the dice hall of Hastināpura, a vast Indian royal sabhā of carved sandstone and sandalwood: rows of "
                     "richly carved pillars with lotus capitals and dancing-figure brackets like a Chola or Hoysala temple "
                     "maṇḍapa, silk canopies, hanging brass oil lamps, garlands, jewelled thrones on tiers packed with kings, "
                     "the blind king's raised throne, a sunken central floor with the dice board, lamp smoke in the air"),
 'LOC_HASTINAPURA_CHAMBERS': ("an inner chamber of the palace of Hastināpura: carved sandalwood pillars, walls painted with "
                              "Ajanta-style murals, silk cushions on a low carved seat, one brass oil lamp, carved wooden "
                              "lattice screens"),
 'LOC_KURU_PLAIN': ("the endless flat plain of Kurukṣetra, red-brown earth beside the small Hiraṇvatī river, scattered thorn "
                    "trees; two vast ancient Indian armies facing each other across an empty strip: gilded wooden chariots "
                    "with tall flagpoles, war elephants in painted caparisons with howdahs, cavalry, infantry with bamboo "
                    "longbows, forests of coloured banners, dust"),
 'LOC_DASA_SETTLEMENT': ("a fishers' village on the bank of the Yamunā at dusk: thatched mud huts, wooden boats and nets on the "
                         "sand, earthen oil lamps, a banyan tree, the wide dusky river"),
 'LOC_RANGABHUMI': ("the royal tournament arena of Hastināpura: a great oval of packed earth surrounded by tiered carved wooden "
                    "pavilions with silk awnings, carved toraṇa gateways, flags and garlands, thousands of spectators in "
                    "colourful Indian dress"),
 'LOC_DRUPADA_ALTAR': ("King Drupada's Vedic yajñaśālā at night: a great square brick fire altar, carved wooden pillars hung "
                       "with mango leaves and marigolds, priests in white with sacred threads, ghee ladles and kuśa grass, "
                       "smoke and sparks"),
 'LOC_WOMENS_QUARTERS': ("the queens' quarters of the palace of Hastināpura: carved sandalwood pillars, silk curtains, painted "
                         "walls with lotus murals, brass lamps, a carved wooden lattice window throwing patterned daylight"),
}

OBJ = {
 'OBJ_GANDIVA': ('गांडीव', 'a very large Indian longbow of dark seasoned wood and horn with engraved gold bands and a gold grip, '
                 'a thick twisted string; always this exact design', 'CE 1.216; 4.38'),
}

# shot frame text: v1 phrases that pulled the look toward Rome -> Indian wording
FRAME_FIX = [
 ('the dark wool cuff', 'the black pashmina shawl edge with gold zari'),
 ('a vast timber assembly hall with oil lamps', 'a vast carved sandstone Indian sabhā with brass oil lamps and silk canopies'),
 ('a vast lamp-lit timber hall', 'the vast lamp-lit carved Indian sabhā'),
 ('dark wool shawl over black silk, silver rings', 'black pashmina shawl with gold zari over maroon silk, ruby and silver rings, a small jewelled turban'),
 ('white quilted-cotton armour with silvered bronze scales', 'white silver-plated Indian kavaca engraved with lotus motifs'),
 ('a bearded warrior in bronze-scaled armour', 'a bearded warrior in a gold Indian kavaca with gold wrist guards'),
 ('single unbleached cotton garment, ash on her shoulders, untouched by the fire',
  'wrapped in a deep-crimson and gold silk drape, gold temple jewellery glowing in the firelight, utterly beautiful and untouched by the fire'),
 ('one plain cotton garment, hair loose, no ornaments,',
  'a single deep-crimson silk garment, hair loose and wild, jewellery torn away, still breathtakingly beautiful,'),
 ('rises a dark-skinned young woman of about eighteen', 'rises a breathtakingly beautiful dusky young woman of about eighteen'),
 ('richly dressed kings and fisherfolk', 'Indian kings in jewelled gold crowns and silk, and fisherfolk'),
 ('golden armour grown on his chest like living gold scales', 'the god-given golden kavaca grown on his chest like living gold scales'),
 ('two radiant earrings', 'two radiant gold kuṇḍala earrings'),
 ('red-and-white cotton, gold armlets', 'red-and-gold silk dhoti, massive gold keyūra armlets'),
 ('a fierce ape figure', 'a fierce Hanumān-like vānara figure'),
]
