# Asset register for Handoff 1 (teaser + trailer). Positive wording only.
# Each entry: id, type, name_en, name_hi, spec (<=80 words), body (description used in prompts),
# props (for the full-length plate), variants, status, notes (CE refs, conflicts).
# status: LOCKED (exists, never change) | CANDIDATE (existing image may be reused if the owner approves) | TO_MAKE

PHOTO = ("Photorealistic: a real Indian actor photographed on a large-format cinema camera, true-to-life skin with visible "
         "pores, fine lines and natural unevenness (no smoothing, no retouching), real hair with loose strands, real hand-woven "
         "silk and cotton, hammered gold and bronze with wear, authentic ancient Indian royal costume; full-bleed 16:9, no text or "
         "writing anywhere.")

def portrait(body, mood='calm neutral expression'):
    # "beard" only where a beard is wanted: the word alone pulls one onto a clean-shaven face (B54)
    hair = 'hair and ornaments' if ('clean-shaven' in body or 'woman' in body) else 'hair, beard and ornaments'
    return ("Waist-up character reference portrait of " + body + ", standing straight and facing the camera with "
            "the head turned slightly to the left, " + mood + ", arms relaxed and visible, on a plain "
            "mid-grey studio background, soft even key light from the front-left with gentle fill, every detail of "
            "the face, skin, eyes, " + hair + " sharp. " + PHOTO)

def fullbody(body, props):
    return ("Full-length character reference of the same person as the attached portrait: " + body + ", standing "
            "straight and facing the camera, feet visible, " + props + ", on a plain mid-grey studio background, soft "
            "even light, every detail of costume, ornaments and weapons sharp. " + PHOTO)

def variant(base_ref, body, props, mood='calm expression'):
    return ("Waist-up character reference portrait of the same person as the attached " + base_ref + " reference, "
            "with exactly the same face and features: " + body + ", " + props + ", standing straight and facing the "
            "camera, " + mood + ", on a plain mid-grey studio background, soft even light, every detail sharp. "
            + PHOTO)

def plate(body, angle="three-quarter front view"):
    return ("Product-style reference plate, " + angle + ", of " + body + ", standing alone on a plain mid-grey studio "
            "background, soft even studio light, every detail of shape, material and ornament sharp. Photorealistic, "
            "real materials: carved wood, bronze, gold, horn, hide and natural shell as stated; full-bleed 16:9, "
            "no text or writing anywhere.")

def place(body, angle, grand=True, nature=False):
    # grand=True: the Grand Look (B59, 6 Dec): monumental scale and limitless craft, still photoreal.
    # grand=False keeps the first wording for the crowd references (kings, citizens) whose locked images were made with it.
    # nature=True: open land, forest, water, snow and the hosts on the plain: grand without carving or gilding the landscape.
    if grand and nature:
        return ("Establishing plate, " + angle + ", of " + body + ". No principal characters in the foreground. "
                "Photorealistic, for the grandest live-action Indian epic ever filmed: monumental in scale and overwhelming "
                "in beauty, every face, weapon, banner, rock, tree, cloud and grain of dust in fine detail; motivated natural "
                "light with volumetric shafts through haze; three planes of depth; subtle film grain; full-bleed 16:9, no "
                "black bars, no text or writing anywhere. Ancient India, larger than life but real.")
    if not grand:
        return ("Establishing plate, " + angle + ", of " + body + ". No principal characters in the foreground. "
                "Photorealistic production design of a colossal-budget live-action Indian epic: real carved stone, "
                "sal and sandal wood, lime plaster, bronze, gold and silk; motivated natural light; three planes of depth; "
                "subtle film grain; full-bleed 16:9, no black bars, no text or writing anywhere. Ancient royal India.")
    return ("Establishing plate, " + angle + ", of " + body + ". No principal characters in the foreground. "
            "Photorealistic production design for the grandest live-action Indian epic ever filmed: monumental in scale "
            "and limitless in craft, every surface carved, inlaid, gilded or painted in fine detail; real carved stone, "
            "polished marble, sandalwood, rock crystal, beaten gold, lapis lazuli, gems, bronze and silk, with true wear "
            "and dust; motivated natural light with volumetric shafts through haze; three planes of depth; subtle film "
            "grain; full-bleed 16:9, no black bars, no text or writing anywhere. Ancient royal India, larger than life "
            "but real.")

A = []
def add(id_, typ, en, hi, spec, prompt, prompt_full, variants, status, notes):
    A.append(dict(id=id_, type=typ, name_en=en, name_hi=hi, visual_spec=spec, prompt=prompt,
                  prompt_full=prompt_full, variants=variants, status=status, notes=notes))

# ---------------- CHARACTERS ----------------
# B64 (6 Dec, night): the mood of a reference portrait where the default reads wrong. Arjuna's aura lives in the face:
# serene, radiant and fearless, never the grim stare of a soldier.
MOOD = {'ARJ_D': 'a serene, radiant, noble expression with the faintest trace of a smile and fearless eyes',
        'ARJ_H': 'a calm, resolute, radiant expression with fearless, luminous eyes'}

def char(id_, en, hi, spec, body, props, variants, status, notes, base=None):
    if status == 'LOCKED':
        add(id_, 'char', en, hi, spec, 'LOCKED: use the existing locked images; never regenerate.',
            'LOCKED: use the existing locked images.', variants, status, notes)
    elif base:
        add(id_, 'char', en, hi, spec, variant(base, body, props, MOOD.get(id_, 'calm expression')), fullbody(body, props), variants, status, notes)
    else:
        add(id_, 'char', en, hi, spec, portrait(body, MOOD.get(id_, 'calm neutral expression')), fullbody(body, props), variants, status, notes)

char('KRISHNA', 'Krishna, charioteer (locked look, B86)', 'कृष्ण (पार्थसारथि)',
     "Locked look KRISHNA (B86, the owner's image of 9 Dec, KRISHNA_SHYAMA on Flow): a man of about thirty-five with natural dark (shyama) warm brown skin, never blue; "
     "a calm oval face, clean-shaven, gentle half-smile, steady brown eyes; long wavy black hair to the shoulders; a hammered gold headband with one peacock feather at his right temple; "
     "a white U-shaped tilak with a red centre line; crescent gold earrings, several strands of gold bead necklaces; a saffron-yellow raw-silk upper cloth over the left shoulder; "
     "engraved gold armlets, dark leather wrist guards; two arms; as charioteer holds braided leather reins in both hands.",
     '', '', 'KRS_A, KRS_B (variants of this face)', 'LOCKED',
     'B86 (owner, 9 Dec): the old blue look of 1 Dec is retired; the CE calls him dark (krishna, shyama). Attach the KRISHNA_SHYAMA image to every shot with him. ✦ mark untouched (B46).')
add('FAV_COSMIC', 'object', 'Owner favourite: the cosmic form over Kurukshetra (B86)', 'विश्वरूप (स्वामी की पसंद)',
    'The owner\'s image of 9 Dec, v2 (B89): a starry sky with galaxies and a vast black hole ringed by glowing gold light at screen-left; a colossal luminous many-armed, many-headed crowned form of white-gold light at screen-right holding golden weapons (discus, mace, conch, trident, axe, sword, spears, noose, bow); Arjuna kneeling with joined palms on his carved chariot below; dusty plain and both hosts. (v1 had a solar eclipse and empty hands.)',
    'LOCKED: use the owner\'s image; never regenerate.', 'LOCKED: use the owner\'s image.', '-', 'LOCKED',
    'B86: the base of TT-FLD-08; B89: v2 (the black hole and the weapons are the owner\'s own touches) replaces v1. Edited only as the B86 orders say (white horses standing still, the locked chariot and banner, Arjuna in bronze, the hosts still). ✦ and the AI badge untouched (B46).')
add('FAV_ARROW', 'object', 'Owner favourite: the blazing arrow (B86)', 'दिव्यास्त्र बाण (स्वामी की पसंद)',
    'The owner\'s image of 9 Dec (HERO_ARROW on Flow): one long iron-headed arrow with a burning head, cord bindings and grey feathers, wrapped in white shock rings, sparks and black smoke, flying low over the dusty plain above chariots, horsemen and elephants, warm late-afternoon light.',
    'LOCKED: use the owner\'s image; never regenerate.', 'LOCKED: use the owner\'s image.', '-', 'LOCKED',
    'B86: the base of TT-WAR-14. Fix before use: no letters on the shaft (no text anywhere), and it must fly toward screen-right (Pandavas shoot screen-right). ✦ untouched (B46).')
char('KRS_A', 'Krishna, young prince (Khandava)', 'कृष्ण (युवा)',
     'Same locked face and dark (shyama) warm brown skin as KRISHNA, about thirty, beardless; yellow silk lower garment and upper cloth, forest-flower garland, gold headband with one peacock feather, gold earrings; a thin-rimmed iron discus in the right hand; two arms.',
     'a man of about thirty, beardless, natural dark warm brown skin, gentle smile, gold headband with one peacock feather, vertical tilak, yellow silk lower garment and upper cloth, a long garland of forest flowers, gold earrings, two arms',
     'holding a thin-rimmed gleaming iron discus with a heavy hub in his right hand', 'variant of KRISHNA', 'TO_MAKE',
     'Attach the locked KRISHNA images when making it; owner approves as a variant. CE 1.216 (discus given at Khandava).', base='KRISHNA')
char('KRS_B', 'Krishna, envoy (Udyoga)', 'कृष्ण (दूत)',
     'Same locked face and dark (shyama) warm brown skin as KRISHNA, about forty-eight; royal yellow silk with a dark-blue border, gold armlets, a single string of pearls, forest-flower garland, gold headband with one peacock feather; two arms.',
     'a man of about forty-eight, natural dark warm brown skin, gentle smile, gold headband with one peacock feather, vertical tilak, royal yellow silk with a dark-blue border, gold armlets, a single string of pearls, a long garland of forest flowers, two arms',
     'hands relaxed at his sides', 'variant of KRISHNA', 'TO_MAKE', 'Seen mostly from behind inside light (EXL-12). Attach locked KRISHNA images.', base='KRISHNA')
char('ARJ_D', 'Arjuna, prince (dice hall, Khandava)', 'अर्जुन (राजकुमार)',
     'The radiant prince, about 32: tall, slim-waisted, broad-shouldered, long-armed; a youthful face of rare beauty that seems lit from within (CE 4.39.18, 4.39.20: a complexion rare on earth, dark yet bright); large calm, fearless lotus eyes; a short, neat black beard and moustache; long glossy wavy black hair flowing free, bare-headed; white silk with a gold border; no jewellery: in the dice hall his ornaments are already lost (CE 2.58.9-10, B69). Never a grim soldier.',
     'a tall, slim-waisted, broad-shouldered Indian prince of about thirty-two with long arms and a youthful face of rare, striking beauty that seems lit from within: smooth warm medium-brown skin with a soft luminous sheen, large long-lidded lotus-shaped eyes that are calm, deep and fearless, finely drawn black brows, a straight noble nose and a refined, firm jaw, a short, neat black beard and moustache; long, thick, glossy, wavy black hair flowing freely past his shoulders, bare-headed; a white silk lower garment with a gold border and a fine white silk upper cloth over his left shoulder; no crown, no earrings, no necklace, no armlets and no jewellery of any kind',
     'holding a very tall dark bow upright in his left hand', 'ARJ_C (22), ARJ_E (41), ARJ_G (48 disguise), ARJ_H (war, ageless)', 'TO_MAKE',
     'Aura redesign (owner, 6 Dec night: "looks like some army\'s commander; give Arjuna his aura"; B64). CE cues: 4.39.18 and 4.39.20 (a complexion rare on earth; named Krishna as a dark-bright boy), 3.161.19 (blazing with splendour, with the majesty of Indra). A short, neat black beard and moustache (the owner\'s portrait, 8 Dec, B80; clean-shaven before, B54). Skin warm medium-brown with a sheen; the CE says dark, the owner may ask for darker. B69: bare-headed, no jewellery: every shot of his in the dice hall comes after the ornaments were lost (CE 2.58.9-10); his gold and the tall kirīṭa belong to the war look ARJ_H.')
char('ARJ_C', 'Arjuna as young brahmin (svayamvara)', 'अर्जुन (ब्राह्मण वेश)',
     'Same face as ARJ_D at about 22: wispy young beard, brahmin hair-knot, black deerskin upper wrap, plain white lower cloth, sacred thread, ash marks on forehead and arms.',
     'the same man at about twenty-two with a wispy young beard, hair in a brahmin topknot, a black deerskin upper wrap, a plain white lower cloth, a sacred thread across the chest, ash marks on forehead and arms',
     'hands empty and relaxed', 'variant of ARJ_D', 'TO_MAKE', 'CE 1.179 (disguised as a brahmin).', base='ARJ_D')
char('ARJ_E', 'Arjuna in the forest (Kirata, Yaksha lake)', 'अर्जुन (वनवासी)',
     'Same face as ARJ_D at about 41: longer black beard, matted locks tied up, black deerskin and bark-cloth garments, no jewellery; the great bow and two quivers.',
     'the same man at about forty-one with a longer black beard, matted locks tied up on the head, black deerskin and bark-cloth garments, no jewellery',
     'the very tall dark bow in his left hand and two quivers on his back', 'variant of ARJ_D', 'TO_MAKE', 'CE 3.40.', base='ARJ_D')
char('ARJ_G', 'Arjuna at the Virata cattle raid', 'अर्जुन (बृहन्नडा, युद्ध-सज्ज)',
     'Same face as ARJ_D at 48, clean-shaven, kohl-lined eyes, long single braid, large earrings, many white conch-shell bangles on both forearms, red-bordered garment tied up for battle under a bronze-scaled cuirass; dignified, never mocking.',
     'the same man at forty-eight, clean-shaven, kohl-lined eyes, a long single braid down his back, large gold earrings, many white conch-shell bangles on both forearms, a red-bordered garment tied up for battle under a bronze-scaled cuirass, a warrior\'s proud bearing',
     'the very tall dark bow in his left hand', 'variant of ARJ_D', 'TO_MAKE', 'CE 4.36-4.61; respectful portrayal (MB2 rule 5). Battle dress over the disguise is a design choice (flag M).', base='ARJ_D')
char('ARJ_H', 'Arjuna at war (Kirīṭī)', 'अर्जुन (किरीटी)',
     'Same face as ARJ_D, ageless (looks about 35): Indra\'s sun-bright diadem as a tall conical dark-bronze kirita crown with a gold sunburst round a large ruby (CE 3.165.13, 4.39.15); Indra\'s divine armour as burnished bronze plates with gold trims, engraved with lotuses and thunderbolts, over white silk (3.165.14, 3.171.4; bronze by the owner\'s lock, 8 Dec, B80); a slim gold garland (3.171.4); long wavy black hair flowing from under the crown; gold armguards; two quivers; the conch Devadatta with a silver band.',
     'the same man, ageless and still youthful, looking about thirty-five, with the same short, neat black beard and moustache, wearing a tall conical dark-bronze kirita crown in the classical Indian style with gold rays that blaze like the sun, its front set with a gold sunburst of rays around a large ruby and ringed with pearls, his long, thick, glossy, wavy black hair flowing down his back from beneath it; a fitted cuirass of burnished bronze plates with gold trims, finely engraved with lotuses and thunderbolts over white silk, gold shoulder guards shaped like lotus petals, gold armguards, a slim garland of small gold lotus flowers across his chest, gold earrings, a white silk lower garment with a gold border and a long white silk upper cloth; two great quivers on his back and a white seashell conch with a silver band at his belt',
     'the very tall dark bow studded with small gold bosses in his left hand', 'variant of ARJ_D', 'TO_MAKE',
     'Kiriti: Indra bound the sun-bright diadem on his head (CE 3.165.13, 3.171.5, 4.39.15, 4.18.13); the divine unpierceable armour, a golden garland, divine garments and ornaments, all from Indra (3.165.13-14, 3.171.4-6). Aura redesign B64: gold and white in place of the bronze scales, ageless in place of 48 (B54); the heroes of the epic do not age on screen (design). Conch Devadatta (6.23.15).', base='ARJ_D')
char('DRP_C', 'Draupadi, single garment (dice hall)', 'द्रौपदी (एकवस्त्रा)',
     'Tall woman about 35 with the face of the owner\'s new reference (photo 11, B53): warm golden-brown skin, a soft oval face, high cheekbones, very large long lotus-petal eyes, finely arched dark brows, full lips; extremely long blue-black curling hair to the knees (in the dice-hall frames bound in one long thick braid, B65); a small red dot on the forehead; one plain unbleached cotton garment draped fully over both shoulders to the ankles; no ornaments; regal upright bearing, red-rimmed burning eyes.',
     'a tall Indian woman of about thirty-five with warm golden-brown skin, a soft oval face with high cheekbones, very large long eyes shaped like lotus petals, finely arched dark brows, full lips, and extremely long blue-black curling hair reaching her knees worn loose, a small red dot on her forehead, one plain unbleached cotton garment draped fully over both shoulders and wrapped down to the ankles, no ornaments, a regal upright bearing',
     'hands at her sides', 'DRP_A (18 bride), DRP_B (30 empress)', 'TO_MAKE',
     'CE 1.155.42 (dark, lotus-petal eyes, dark curly hair), 1.155.50 (named Krishnaa for her dark colour); 2.60.15 (single garment); 2.60.22 (seized by her long, blue-black, wavy hair), 2.60.28 (hair scattered once dragged). B65: in her chamber the hair is one long braid (the owner, 6 Dec); in the hall the braid stays, a few strands torn loose. Her locked portrait (loose hair) is not made again: the frames say the braid. Face and skin from the owner\'s new reference (owner, 6 Dec: not too dark; canon flag C4; B53). Dignified always; the disrobing is never shown.')
char('DRP_A', 'Draupadi, bride (svayamvara)', 'द्रौपदी (स्वयंवर)',
     'Same face as DRP_C at about 18, radiant: knee-length curling hair woven with fresh flowers, red-bordered fine white silk, delicate gold ornaments; holds a long white flower garland.',
     'the same woman at about eighteen, radiant and regal, knee-length black curling hair woven with fresh white flowers, red-bordered fine white silk, delicate gold ornaments at ears, neck and wrists',
     'holding a long white flower garland in both hands', 'variant of DRP_C', 'TO_MAKE', 'CE 1.179.22 (white garland, smiling).', base='DRP_C')
char('DRP_B', 'Draupadi, empress of Indraprastha', 'द्रौपदी (साम्राज्ञी)',
     'Same face as DRP_C at about 30, glamorous empress: heavy coiled braid woven with jasmine, gold ornament at the parting, deep crimson-and-gold wild silk with a heavy gold border, temple jewellery of gold and rubies, gold earrings, regal half-smile.',
     'the same woman at about thirty as a glamorous empress, her knee-length hair in a heavy coiled braid woven with jasmine and a gold ornament at the parting, deep crimson-and-gold wild silk with a heavy gold border, temple jewellery of gold and rubies at neck, arms and waist, gold earrings, a regal half-smile',
     'hands holding the end of her silk upper cloth', 'variant of DRP_C', 'TO_MAKE', 'Owner wish: glamorous Draupadi (A1 D5). Rajasuya era, CE 2.30-33.', base='DRP_C')
char('YUD_D', 'Yudhishthira, king (dice hall)', 'युधिष्ठिर (धर्मराज)',
     'Tall, large-framed man about 36, golden-fair skin, long face, prominent strong nose, large long calm eyes, full neat black beard, head slightly inclined as if listening; gold diadem, white wild silk with a gold border, a string of pearls.',
     'a tall large-framed Indian man of about thirty-six with golden-fair skin, a long face, a prominent strong nose, large long calm eyes, a full neat black beard, head slightly inclined as if listening, a gold diadem, white wild-silk garments with a gold border, a string of pearls',
     'hands folded calmly in front', 'YUD_E (48 forest)', 'TO_MAKE', 'Cast DNA from cast_looks.csv YUD_D.')
char('YUD_E', 'Yudhishthira in the forest (Yaksha lake)', 'युधिष्ठिर (वनवासी)',
     'Same face as YUD_D at about 48: long beard, matted hair tied up, black deerskin and bark cloth, no jewellery.',
     'the same man at about forty-eight with a long beard, matted hair tied up on the head, black deerskin and bark-cloth garments, no jewellery',
     'hands relaxed', 'variant of YUD_D', 'TO_MAKE', 'CE 3.297.', base='YUD_D')
char('BHM_D', 'Bhima, prince (dice hall)', 'भीम',
     'Giant man about 35, warm sun-browned golden skin, enormously broad shoulders, very thick long arms, barrel chest, thick neck, wide open face, laughing eyes that turn terrifying, broad nose, thick curly black hair tied back with a red band, thick curly beard; red-and-white cotton, gold armlets.',
     'a giant Indian man of about thirty-five with warm sun-browned golden skin, enormously broad shoulders, very thick long arms, a barrel chest and thick neck, a wide open face with fierce eyes, a broad nose, thick curly black hair tied back with a red band and a thick curly black beard, red-and-white cotton garments, gold armlets on his huge arms',
     'resting a giant iron mace with a ribbed round head on his shoulder', 'exile: same costume rule as EXL shots (black deerskin)', 'TO_MAKE', 'Tallest and broadest of the five.')
char('NAK_D', 'Nakula (dice hall)', 'नकुल',
     'Most handsome brother, about 33: fair, perfectly proportioned, fine-boned oval face, elegant arched brows, wavy hair worn long, elegant trimmed beard; blue-and-white silk, gold ornaments, sword.',
     'a fair, strikingly handsome Indian man of about thirty-three with a fine-boned oval face, elegant arched brows, wavy hair worn long, an elegant trimmed beard, blue-and-white silk garments and gold ornaments',
     'a sword in a scabbard at his side', '-', 'TO_MAKE', 'Must look different from Sahadeva.')
char('SAH_D', 'Sahadeva (dice hall)', 'सहदेव',
     'Fair, handsome, slighter than his twin, about 33: squarer face, narrow thoughtful eyes, straight level brows, small mole on the left cheekbone, straight hair in a tight knot, close-cropped beard; white-and-ochre silk, one gold earring, sword.',
     'a fair handsome Indian man of about thirty-three, slighter than his twin, with a squarer face, narrow thoughtful eyes, straight level brows, a small mole on the left cheekbone, straight hair in a tight knot, a close-cropped beard, white-and-ochre silk garments and a single gold earring',
     'a sword in a scabbard at his side', '-', 'TO_MAKE', 'Mole on LEFT cheekbone is his identity key. The LOCKED portrait decides the side: every later picture matches it (B48). In it the mole is on the right side of the picture, near the ear (DIRECTOR, 6 Dec). His sheet is not used; his full-length takes its place (B50).')
char('SHK_B', 'Shakuni (dice hall)', 'शकुनि (सौबल)',
     'Lean, sharp-featured Gandhara prince about 60: pale skin, narrow clever light-brown eyes, hooked nose, thin lips with a slight habitual smile, thin pointed grey beard, long fingers with silver rings; dark wool shawl over black silk; dice pouch at the belt; walks normally.',
     'a lean sharp-featured man of about sixty from Gandhara with pale skin, narrow clever light-brown eyes, a hooked nose, thin lips with a slight habitual smile, a thin pointed grey beard, long slender fingers with silver rings, a dark wool shawl over black silk',
     'a small leather dice pouch at his belt', '-', 'TO_MAKE', 'No limp, no stick (not in CE).')
char('DUR_C', 'Duryodhana (dice hall)', 'दुर्योधन',
     'Tall, massively built mace-fighter about 35, heavy shoulders, very thick powerful thighs, handsome hard face, thick black moustache, short beard, proud raised chin, hooded intense eyes; jewelled diadem, crimson-and-black silk, heavy gold ornaments.',
     'a tall massively built Indian man of about thirty-five with heavy shoulders and very thick powerful thighs, a handsome hard face, a thick black moustache and short beard, a proud raised chin, hooded intense eyes, a jewelled diadem, crimson-and-black silk garments and heavy gold ornaments',
     'a huge iron mace with a gold-chased head resting on his shoulder', 'DUR_D (48 Udyoga)', 'TO_MAKE', 'Handsome, regal; no villain make-up.')
char('DSH_C', 'Duhshasana (dice hall)', 'दुःशासन',
     'B87 new look (owner: remake him). Heavy-set, bull-necked Kaurava prince about 33, the younger brother of Duryodhana with the same family face: broad hard handsome face, strong hooked nose, heavy jaw, sun-darkened wheat-brown skin, small hot restless eyes under heavy brows, a thin old scar through the left eyebrow, thick curled black moustache, short coarse black beard, thick wavy black hair in a rough knot; hammered gold diadem with one uncut emerald; dark bottle-green raw-silk upper cloth with a tarnished gold border over a dark maroon lower garment; broad ruby-set gold armlets; heavy gold rings.',
     'a heavy-set, bull-necked Indian prince of about thirty-three, the younger brother of a great king, with a broad, hard, handsome face, a strong hooked nose, a heavy square jaw, sun-darkened wheat-brown skin with visible pores and a little sweat at the temples, small hot restless dark eyes under heavy black brows, a thin pale old scar running through his left eyebrow, a thick curled black moustache and a short coarse black beard, thick wavy black hair pulled back into a rough knot with loose strands at the temples, a hammered antique-gold diadem set with one large uncut emerald, a dark bottle-green raw-silk upper cloth over one shoulder with a broad tarnished gold border, a dark maroon hand-woven silk lower garment, a broad hammered gold armlet set with rubies on each upper arm, a thick gold chain on his bare chest and heavy gold rings on thick fingers',
     'empty ringed hands, thick wrists, a short dagger in a bronze sheath at his waist sash', '-', 'TO_MAKE',
     'B87 (owner, 9 Dec): remake his look with new prompts; the B82 pair-plate face (lean, thin moustache, green silk) is retired. Design: heavy-set enforcer, same family face as Duryodhana (DUR_C), green and maroon so he never reads as his brother in crimson and black; the scar through the LEFT eyebrow is his identity key, and the LOCKED portrait decides its side for every later picture (as SAH_D, B48). The CE gives no detail of his looks: a creative choice; the owner locks it in the teaser lock review (TEASER_LOCK_B87.md). He drags her by the garment (CE 2.61.40); Bhima vows to drink his blood (2.61.44-45).')
char('DUR_D', 'Duryodhana, king (Udyoga)', 'दुर्योधन (राजा)',
     'Same face as DUR_C at about 48: grey in the moustache, jewelled diadem, black-and-gold silk, gold serpent ornament on the armlet.',
     'the same man at about forty-eight with grey in his thick moustache, a jewelled diadem, black-and-gold silk garments, a gold serpent ornament on his armlet',
     'hands resting on the arms of a throne', 'variant of DUR_C', 'TO_MAKE', 'CE 5.57.18 line.', base='DUR_C')
char('KRN_C', 'Karna, king of Anga (dice hall)', 'कर्ण (अंगराज)',
     'Very tall, lion-built man about 45, broad chest, narrow waist, warm golden-bronze skin with a natural sheen, large wide eyes, straight heavy brows, strong square jaw, calm proud mouth, long wavy dark hair tied back, short beard; a seamless golden breastplate that looks grown from his skin and gold earrings; crimson-and-gold royal silk, gold armlets.',
     'a very tall lion-built Indian man of about forty-five with a broad chest and narrow waist, warm golden-bronze skin with a natural sheen, large wide eyes, straight heavy brows, a strong square jaw, a calm proud mouth, long wavy dark hair tied back and a short beard, a seamless golden breastplate that looks grown from his own skin, gold earrings, crimson-and-gold royal silk and gold armlets',
     'a great bow in his left hand', 'KRN_E (55 war)', 'TO_MAKE', 'Born with armour and earrings (kavaca-kundala) until 3.294.')
char('KRN_E', 'Karna at war', 'कर्ण (सेनापति)',
     'Same face as KRN_C at 55: beard, bare earlobes, hair bound under a bronze helmet-band, ordinary bronze-scaled armour, great bow and quiver.',
     'the same man at fifty-five with a beard, bare earlobes, hair bound under a bronze helmet-band, ordinary bronze-scaled armour over quilted cotton, a quiver on his back',
     'a great bow in his left hand', 'variant of KRN_C', 'TO_MAKE', 'Armour and earrings given away in 3.294.', base='KRN_C')
char('BHS_C', 'Bhishma at court (dice hall, embassy)', 'भीष्म (पितामह)',
     'Very tall, long-limbed, broad-shouldered old man appearing about 85, wheat-brown skin, long oval face, high cheekbones, deep-set steady clear eyes, strong straight nose, thin firm lips, long white hair in a topknot, long white beard, perfectly upright; all-white cotton and wild silk, white upper cloth, one plain gold ring.',
     'a very tall, long-limbed, broad-shouldered Indian man appearing about eighty-five, wheat-brown skin, a long oval face with high cheekbones, deep-set steady clear eyes, a strong straight nose, thin firm lips, long white hair in a topknot and a long white beard, perfectly upright, all-white cotton and wild-silk garments with a white upper cloth over one shoulder, one plain gold ring',
     'hands resting calmly in front', 'BHS_D (war)', 'TO_MAKE', 'MB2 BHISHMA image is a candidate only.')
char('BHS_D', 'Bhishma at war', 'भीष्म (रणभूमि)',
     'Same face as BHS_C: white turban, white armour of quilted cotton with silvered bronze scales, white upper cloth; great bow; white seashell conch with a copper rim.',
     'the same old man in a white turban, white armour of quilted cotton with silvered bronze scales, a white upper cloth',
     'a great bow in his left hand and a large white seashell conch with a copper rim in his right hand', 'variant of BHS_C', 'TO_MAKE', 'Banner: golden palm with five stars (6.17.18). White horses. CE 6.20.9: white parasol and a white bow (the frames carry them; the plate stays).', base='BHS_C')
char('DRO_C', 'Drona at court', 'द्रोण (आचार्य)',
     'Dark-skinned wiry brahmin-warrior about 70, gaunt cheeks, piercing eyes under heavy brows, long nose, tight thin mouth, grey hair in a knot, short grey beard; white cotton, sacred thread, black deerskin over one shoulder.',
     'a dark-skinned wiry Indian brahmin-warrior of about seventy with gaunt cheeks, piercing eyes under heavy brows, a long nose, a tight thin mouth, grey hair tied in a knot and a short grey beard, white cotton garments, a sacred thread, a black deerskin over one shoulder',
     'a bow in his left hand', '-', 'TO_MAKE', 'CE 7.165.49: dark (shyama). MB2 DRONA image is a candidate only.')
char('VID_B', 'Vidura', 'विदुर',
     'Slender man of medium height about 70, calm intelligent face, deep-set kind eyes, prominent cheekbones, thin greying beard; plain white cotton and a brown shawl; no crown.',
     'a slender Indian man of medium height, about seventy, with a calm intelligent face, deep-set kind eyes, prominent cheekbones and a thin greying beard, plain white cotton garments and a brown shawl',
     'hands folded', '-', 'TO_MAKE', 'CE 2.58.40 (holds his head, sighing).')
char('DHR_C', 'Dhritarashtra, old (lament)', 'धृतराष्ट्र (वृद्ध)',
     'Huge, immensely strong old man about 90, gaunt yet broad, broad heavy face, heavy brows, deep lines around the mouth, eyes open but unseeing (pale, clouded, drifting), head tilted to listen, long white beard; plain white silk, no crown.',
     'a huge, gaunt but broad Indian man of about ninety with a broad heavy face, heavy brows, deep lines around the mouth, eyes open but pale, clouded and unfocused, the head tilted as if listening, a long white beard, plain white silk garments',
     'seated on a carved wooden seat, hands on its arms', '-', 'TO_MAKE', 'Eyes always OPEN and clouded. MB2 DHRITARASHTRA image is a candidate only.')
char('SNJ_B', 'Sanjaya, bard (lament, embassy)', 'संजय',
     'Lean charioteer-bard about 63, clear watchful eyes, close-cropped grey beard, composed face; white turban with a small gold jewel, white cotton tunic with an orange-and-gold sash; faint dust in the lines of the face.',
     'a lean Indian man of about sixty-three with clear watchful eyes, a close-cropped grey beard and a composed face, a white turban with a small gold jewel, a white cotton tunic with an orange-and-gold sash',
     'hands resting on his knees, seated on a low stool', '-', 'TO_MAKE', 'Keeps the MB2 SANJAYA turban and sash, aged to 63 (CE: after the war).')
char('ABH_A', 'Abhimanyu', 'अभिमन्यु',
     'Fair sixteen-year-old warrior with long eyes and a fearless half-smile, slim and fast; bronze-scaled armour over red cotton, gold earrings, bow and quiver.',
     'a fair, slim Indian youth of sixteen with long eyes and a fearless half-smile, bronze-scaled armour over red cotton, gold earrings',
     'a bow in his left hand and a quiver on his back', '-', 'TO_MAKE', 'CE 7.33-35 (enters the wheel formation).')
char('GHT_A', 'Ghatotkacha', 'घटोत्कच',
     'Giant rakshasa warrior three times a man\'s height: bald, shining, pot-shaped head, fierce wide eyes, huge mouth, pointed spike-like ears, dark bronze-brown skin; iron armour hung with small bells; huge bow. Fierce yet noble.',
     'a giant warrior three times the height of a man with a bald shining pot-shaped head, fierce wide eyes, a huge mouth, pointed spike-like ears and dark bronze-brown skin, iron armour hung with many small bells',
     'a huge bow in his left hand', '-', 'TO_MAKE', 'CE 7.150 (stone showers 7.150.70). Real actor look, never cartoon.')
char('UTR_A', 'Uttara, prince of Matsya (charioteer)', 'उत्तर (विराट-पुत्र)',
     'Teenage prince about 16 with a soft face; young prince\'s silks under a bronze cuirass; holds the reins.',
     'a slim Indian teenage prince of about sixteen with a soft face, young prince\'s silks under a bronze cuirass',
     'holding chariot reins in both hands', '-', 'TO_MAKE', 'Support role; small in frame.')
char('KUN_D', 'Kunti, queen mother (ALT shot)', 'कुंती',
     'Fair woman about 70, delicate but resolute face, large expressive dark eyes, fine nose, small firm mouth, grey hair; plain white cotton and a fine white shawl; upright.',
     'a fair Indian woman of about seventy with a delicate but resolute face, large expressive dark eyes, a fine nose, a small firm mouth and grey hair, plain white cotton garments and a fine white shawl, upright',
     'hands folded', '-', 'TO_MAKE (only if EXL-13 is made)', 'CE 1.1.120.')
char('DHM_A', 'Dhaumya, family priest', 'धौम्य',
     'Brahmin priest about 50, lean, calm, shaven head with a tuft, white cotton, sacred thread, holds kusha grass.',
     'a lean Indian brahmin priest of about fifty with a calm face, a shaven head with a tuft, white cotton garments and a sacred thread',
     'holding a bundle of kusha grass in his hand', '-', 'TO_MAKE (full-length only)', 'CE 2.71.7 (walks ahead chanting, holding kusha).')
add('SHV_A', 'char', 'The radiant hunter (Kirata)', 'किरात',
    'An immense hunter whose whole form glows like a golden tree so that the face is lost in light; hide garments, wild hair bound with vines, great bow. Face never shown.',
    plate('an immense hunter figure seen from three-quarter front, his whole body glowing with warm golden light like a golden tree so that his face dissolves into light, hide garments, wild hair bound with vines, holding a great bow', 'full-length'),
    plate('the same glowing hunter seen from behind among snowy pines, golden light streaming around his outline', 'full-length rear view'),
    '-', 'TO_MAKE', 'Shiva in disguise (CE 3.40). Face never sharp: no identity conflict with the channel\'s locked Shiva.')

# ---------------- CROWDS ----------------
add('X_KINGS', 'crowd', 'Kings and nobles', 'राजा और सामंत',
    'Ancient Indian kings and nobles of many regions, varied faces, ages and skin tones; draped silk only: bare-chested under an upper cloth, pleated lower cloth with a jewelled girdle; gold crowns or diadems on tied-up hair, gold collars, armlets and earrings, flower garlands; many beard styles.',
    place('a crowd of forty ancient Indian kings and nobles seated on carved stone tiers, every garment draped and wrapped silk: each man bare-chested under a fine silk upper cloth over one shoulder or both, a pleated silk lower cloth wrapped at the waist under a jewelled girdle, his hair tied up in a knot under a tall gold crown or a gold diadem, broad gold collars, gold armlets and bracelets, heavy gold earrings, sandal-paste marks on the chest and arms, garlands of fresh flowers; varied faces, ages and skin tones, many beard and moustache styles, every face different', 'medium-wide crowd reference', grand=False),
    place('the same crowd of kings seen from the side', 'side view', grand=False), '-', 'TO_MAKE',
    'Every face distinct; reject cloned faces. Draped silk and gold crowns, never Mughal or Rajput court coats and turbans (B47: rounds 1-2 failed on that).')
add('X_ARMY', 'crowd', 'Soldiers of both hosts', 'सैनिक',
    'Ancient Indian soldiers of both hosts: polished bronze-scaled armour over quilted cotton, cloth head-wraps bound with bronze bands, bronze armguards; tall bamboo longbows, spears, swords, round hide shields with bronze bosses; cavalry, chariots and caparisoned war elephants; varied faces; forests of tall coloured banners with pennants and small bells. In wides the hosts fill the frame edge to edge and run to the horizon.',
    place('a vast ancient Indian host seen from a slightly raised angle: the front ranks sharp in the foreground, archers with tall bamboo longbows and spearmen in polished bronze-scaled armour over quilted cotton, cloth head-wraps bound with bronze bands, round hide shields with bronze bosses, varied faces and skin tones; behind them rank upon rank of infantry, cavalry, chariots and war elephants in red-and-gold caparisons, running without a break to the far horizon under forests of tall coloured banners with long pennants and small bells', 'wide crowd reference', nature=True),
    place('the same host seen from behind its front rank, bows held ready, the ranks and banners running on to the horizon ahead', 'rear view', nature=True), '-', 'TO_MAKE',
    'Same kit on both sides; banners differ by host. Grand Look (B59, B60): in a wide the host never ends inside the frame. Cloth head-wraps, never Greek or Roman helmets.')
add('X_CITIZENS', 'crowd', 'Citizens of Hastinapura', 'प्रजा',
    'Men, women and elders of Hastinapura in plain cotton, varied ages and faces.',
    place('a crowd of men, women and elders of an ancient Indian city in plain cotton garments, varied ages and faces, standing along a road', 'medium-wide crowd reference', grand=False),
    place('the same crowd seen from the side', 'side view', grand=False), '-', 'TO_MAKE', 'Grief in EXL shots; reject cloned faces.')

# ---------------- ANIMALS ----------------
add('CR_HORSE_WHITE', 'animal', 'Four white war horses', 'श्वेत अश्व (चार)',
    'Four tall pure-white horses of equal size, long white manes, red-and-gold harness.',
    plate('four tall pure-white horses of equal size standing side by side, long white manes, red-and-gold harness and yokes', 'side view'),
    plate('the same four white horses seen from the front, heads raised', 'front view'), '-', 'TO_MAKE', 'Count is always four. Arjuna (6.23.14), Bhishma and Karna (8.34.3 swan-coloured) all drive white horses; the banner tells the chariots apart.')
add('CR_ELEPHANT_WAR', 'animal', 'War elephant', 'युद्ध-हाथी',
    'Colossal Indian war elephant: long tusks capped in bronze and ringed with gold, a red-and-gold caparison worked with gold thread and small mirrors, heavy fringes, a gold forehead plate, chains of bronze bells, a carved and gilded howdah with two archers and a small banner.',
    plate('a colossal Indian war elephant with long tusks capped in bronze and ringed with gold, a red-and-gold caparison worked with gold thread and small mirrors with heavy fringes, a gold plate on its forehead, chains of bronze bells, and a carved, gilded wooden howdah with a small coloured banner', 'side view'),
    plate('the same war elephant seen from the front, ears spread, the gold forehead plate catching the light', 'front view'), '-', 'TO_MAKE', 'Two tusks, one trunk. Grand Look (B59): the caparison is our design.')
add('CR_CRANE', 'animal', 'White crane at the lake', 'बगुला (यक्ष)',
    'A tall white crane with long legs and a long beak.',
    plate('a tall white crane standing on one dead branch, long legs and long beak', 'side view'), '-', '-', 'TO_MAKE', 'Yaksha first speaks as a crane (CE 3.296-297).')
add('CR_BOAR', 'animal', 'The giant boar (Muka)', 'मूक (वराह)',
    'A huge black wild boar the size of a bull, bristling mane, long curved tusks.',
    plate('a huge black wild boar the size of a bull with a bristling mane and long curved tusks', 'side view'), '-', '-', 'TO_MAKE', 'CE 3.40.7.')

# ---------------- OBJECTS ----------------
add('OBJ_DICE', 'object', 'Dice (vibhitaka nuts)', 'पासे (अक्ष)',
    'Two dark, wrinkled vibhitaka nuts used as dice, finger-sized, polished by handling, unmarked.',
    plate('two dark wrinkled vibhitaka nuts used as dice, finger-sized, polished by handling, lying on dark cloth', 'close top view'), '-',
    '-', 'TO_MAKE', 'Count: two in every shot. Material is an editorial choice (CE says aksha).')
add('OBJ_DICE_BOARD', 'object', 'Gaming board', 'द्यूत-पट',
    'Dark polished hardwood gaming board with a carved vine border, worn smooth in the middle, set into a low platform.',
    plate('a dark polished hardwood gaming board with a carved vine border, worn smooth in the middle, set into a low carved platform', 'three-quarter top view'), '-',
    '-', 'TO_MAKE', 'Design (CE gives no board).')
add('OBJ_GANDIVA', 'weapon', 'Gandiva', 'गाण्डीव',
    'Very tall dark bow of seasoned horn and wood, a hundred small gold bosses along its limbs, gold bands at the grip, thick twisted string.',
    plate('a very tall dark bow of seasoned horn and wood standing upright, a hundred small gold bosses set along its limbs, gold bands at the grip, a thick twisted string', 'front view'),
    plate('the same bow lying on its side', 'side view'), '-', 'CANDIDATE', 'Reuse the existing GANDIVA image if the owner approves (gold bands). CE 4.38.20 + 4.38.36-37: the bow with a hundred gold bosses is Gandiva, adorned with gold.')
add('OBJ_CONCH_BHISHMA', 'object', "Bhishma's conch", 'भीष्म का शंख',
    'Large white natural seashell conch, ridged spiral, slightly yellowed, copper band at the mouth.',
    plate('a large white natural seashell conch with a ridged spiral, slightly yellowed with age, a copper band at the mouth', 'side view'), '-', '-', 'TO_MAKE', 'Seashell, never metal. CE 6.23.12.')
add('OBJ_CONCH_PANCAJANYA', 'object', 'Panchajanya', 'पाञ्चजन्य',
    'Large milk-white natural seashell conch with a soft pearly sheen and a gold band.',
    plate('a large milk-white natural seashell conch with a soft pearly sheen and a gold band at the mouth', 'side view'), '-', '-', 'TO_MAKE', "Krishna's conch, CE 6.23.15.")
add('OBJ_CONCH_DEVADATTA', 'object', 'Devadatta', 'देवदत्त',
    'Large white natural seashell conch with a faint golden tint and a silver band.',
    plate('a large white natural seashell conch with a faint golden tint and a silver band at the mouth', 'side view'), '-', '-', 'TO_MAKE', "Arjuna's conch, CE 6.23.15.")
add('OBJ_CHARIOT_ARJUNA', 'vehicle', "Arjuna's chariot", 'अर्जुन का रथ',
    'Golden-brown carved wooden war chariot exactly as in frames F-TT-FLD-08 and F-TT-FLD-09 (owner, 6 Dec): ornate carving, a tall pole with an orange banner bearing an ape emblem, two large spoked wheels; four white horses.',
    plate('exactly the golden-brown carved wooden war chariot in the attached frames: the same body shape, carving, colours, gold work, rails and canopy as they show, two large spoked wheels, a tall pole with an orange banner bearing an ape emblem, yoked to four pure-white horses with the same harness, nobody on it', 'three-quarter front view')
    + ' Copy only the chariot and its horses: not the people, the sky, the light or the small star mark from the corner of any attached image.',
    plate('the same chariot with its four white horses seen from the side', 'side view'), '-', 'TO_MAKE',
    'Made again from the frames F-TT-FLD-08 and F-TT-FLD-09, the chariot the owner chose (6 Dec, B55); the earlier plate is retired. Ape banner = kapidhvaja.')
add('OBJ_CHARIOT_BHISHMA', 'vehicle', "Bhishma's chariot", 'भीष्म का रथ',
    'Grand silver war chariot built for two: a low front box where his charioteer sits with the reins (part of this plate), behind it a higher railed fighting platform; engraved silver over carved wood with white-enamel lotus and swan reliefs, nets of small silver bells, white flower garlands, a white parasol; a tall pole with a golden palm-tree emblem with five stars and a long white pennant; two large silver-rimmed wheels; four white horses abreast in silver-and-white harness with white plumes.',
    plate('a grand silver war chariot built for two, yoked abreast to four tall white horses in silver-and-white harness with white plumes: at the front a low box where its charioteer sits holding the reins, a broad-shouldered man of about forty with a short black beard, in a white turban and white quilted armour; behind and above him a higher, wider railed fighting platform with room for a tall warrior to stand and draw a great bow, empty; the whole body plated in engraved silver over carved wood, with white-enamel lotus and swan reliefs, nets of small silver bells along the rails and garlands of white flowers; a white parasol on a slender silver staff above the platform; at the back a tall pole carrying a golden palm-tree emblem set with five stars and a long white pennant; two large wheels with many spokes and silver rims', 'three-quarter front view'), '-', '-', 'TO_MAKE',
    'CE 6.16.41: a silver chariot (rajate syandane) and a golden palm banner; 6.17.18: the palm banner with five stars; 6.20.9: white parasol, white bow, white turban, pale banner, white horses, shining like a white mountain. The CE gives the charioteer no name here: he is part of this plate so he is the same man in every shot and never missing (owner, 6 Dec; B61).')
add('OBJ_CHARIOT_KARNA', 'vehicle', "Karna's chariot", 'कर्ण का रथ',
    'Grand dark bronze-and-gold war chariot built for two (charioteer in a low front box, warrior on a higher railed platform behind), bronze plates chased with gold sun discs, nets of small gold bells, two large spoked wheels with bronze rims, four swan-white horses in gold harness, a tall pole with a golden banner shaped like an elephant girth-rope.',
    plate('a grand dark bronze-and-gold war chariot built for two, with a low front box for the charioteer and a higher railed fighting platform behind it, both empty, its dark bronze plates chased with gold sun discs and nets of small gold bells along the rails, two large spoked wheels with bronze rims, yoked abreast to four swan-white horses in gold harness, a tall pole with a golden banner shaped like an elephant\'s girth rope', 'three-quarter front view'), '-', '-', 'TO_MAKE', 'Banner CE 7.6.9, 8.7.7, 8.40.81. Swan-coloured horses 8.34.3, 8.35.19. The sun discs are our design (Grand Look, B59).')
add('OBJ_CHARIOT_ABHIMANYU', 'vehicle', "Abhimanyu's chariot", 'अभिमन्यु का रथ',
    'Gleaming gold-plated war chariot built for two, lighter and swifter than the others (charioteer in front, warrior behind), fine gold repousse, small gold bells, two spoked wheels, four young tawny horses with golden trappings.',
    plate('a gleaming gold-plated war chariot built for two, lighter and swifter than the great chariots, with a low front box for the charioteer and a railed fighting platform behind it, both empty, fine gold repousse of vines and lions on its body, small gold bells along the rails, two spoked wheels, yoked to four young tawny horses with golden trappings', 'three-quarter front view'), '-', '-', 'TO_MAKE', 'CE 7.35.9: three-year-old horses with golden trappings; colour is a design choice. Charioteer Sumitra.')
add('OBJ_MACE_BHIMA', 'weapon', "Bhima's mace", 'भीम की गदा',
    'Giant iron mace with a heavy ribbed round head and a gold-banded shaft.',
    plate('a giant iron mace with a heavy ribbed round head and a gold-banded shaft', 'side view'), '-', '-', 'TO_MAKE', '-')
add('OBJ_MACE_DURYODHANA', 'weapon', "Duryodhana's mace", 'दुर्योधन की गदा',
    'Huge iron mace with a gold-chased head.',
    plate('a huge iron mace with a smooth gold-chased round head and a dark iron shaft', 'side view'), '-', '-', 'TO_MAKE', '-')
add('OBJ_YANTRA_TARGET', 'object', 'Svayamvara device and golden target', 'यंत्र और लक्ष्य',
    'High on two tall carved poles: an ornate wooden-and-bronze aerial device with one small round aperture; beyond it a small gleaming golden target.',
    plate('two tall carved wooden poles holding high between them an ornate wooden-and-bronze aerial device with one small round aperture, and just beyond the aperture a small gleaming golden target', 'front view, low angle'), '-', '-', 'TO_MAKE', 'CE 1.176.10, 1.176.34, 1.179.16. No fish (that is later tradition).')
add('OBJ_GREAT_BOW', 'weapon', 'The svayamvara bow', 'स्वयंवर-धनुष',
    'Huge stiff ancient Indian bow of dark wood and horn, taller than a man, on a carved stand.',
    plate('a huge stiff bow of dark wood and horn, taller than a man, resting on a carved wooden stand', 'front view'), '-', '-', 'TO_MAKE', 'CE 1.176.')
add('OBJ_LAMP_CLAY', 'object', 'Clay oil lamp', 'दीपक',
    'Small open clay diya: a shallow hand-pinched terracotta bowl with one pinched spout, a cotton wick, ghee, a small flame; on a low carved wooden stand. An open bowl with no handle (Indian, never a Roman lamp).',
    plate('a small open clay diya lamp: a shallow round hand-pinched bowl of plain red-brown terracotta the size of a palm, its rim pinched into one short spout where a twisted cotton wick rests with a small steady flame, golden ghee shining in the open bowl; it stands on a low carved dark-wood lamp stand with a round flat top', 'three-quarter view from slightly above'),
    '-', '-', 'TO_MAKE', 'B49: rounds 1-2 gave a Roman lamp with a handle; this open diya is the design.')

# ---------------- PLACES ----------------
NATURE = {'LOC_KURU_PLAIN', 'LOC_KHANDAVA', 'LOC_INDRAKILA', 'LOC_DVAITA_LAKE', 'LOC_VIRATA_PLAINS'}
def loc(id_, en, hi, spec, master, reverse, notes, status='TO_MAKE'):
    n = id_ in NATURE
    add(id_, 'place', en, hi, spec, place(master, 'wide master angle', nature=n), place(reverse, 'reverse angle', nature=n), 'time-of-day variants in continuity.csv', status, notes)

loc('LOC_DYUTA_SABHA', 'Dice hall of Hastinapura', 'द्यूत-सभा',
    'Colossal new gaming hall, a krosha long and as wide (CE 2.51.17): a thousand towering pillars sheathed in beaten gold and lapis lazuli, a hundred doorways under arches and pinnacles of rock crystal, a gem-set painted ceiling, a polished marble floor mirroring the light, golden seats and lion-thrones on rising tiers, the blind king\'s raised golden seat at the far end, a sunken centre with the dice board, hundreds of brass lamps, silk canopies; late-afternoon sun shafts through crystal arches into lamp smoke and gold dust.',
    'a colossal royal gaming hall so vast that its far end fades into haze: a thousand towering pillars sheathed in beaten gold and inlaid with lapis lazuli and gems, a hundred tall doorways under arches and pinnacles of carved rock crystal, a painted ceiling of gold lotus coffers set with gems high above, a polished marble floor mirroring the light, rows of golden seats and carved golden lion-thrones on rising tiers, a raised golden seat at the far end, a sunken central floor with a dark gaming board, hundreds of hanging brass oil lamps and long silk canopies of crimson, saffron and lapis blue; late-afternoon sunlight falls in great slanting shafts through the crystal arches into drifting lamp smoke and gold dust',
    'the same colossal gaming hall seen from the raised golden seat at the far end looking back toward the hundred crystal doorways, golden pillars receding in endless rows, late-afternoon sun shafts through the crystal arches, lamp smoke and gold dust',
    'CE 2.51.17-19: a thousand pillars, gold and beryl, a hundred doors, crystal arches and pinnacles, a krosha long and wide, many jewels, golden seats; 2.53.19: lion-thrones; 2.53.20: it shone with the kings like heaven with the gods (Grand Look, B59).')
loc('LOC_ANTAHPURA', "Draupadi's chamber", 'अंतःपुर (द्रौपदी का कक्ष)',
    'Queen\'s chamber of a grand palace: carved sandalwood pillars touched with gold leaf, a tall carved stone lattice window throwing patterned late-afternoon light, lotus murals in mineral colours and gold, a low carved seat with silk cushions, brass lamps on tall stands, silk hangings, a polished floor.',
    'a queen\'s chamber in a grand ancient Indian palace: carved sandalwood pillars touched with gold leaf, a tall carved stone lattice window throwing patterned late-afternoon light across the polished floor, walls painted with lotus murals in mineral colours and gold, a low carved seat with silk cushions, brass lamps on tall stands and long silk hangings in saffron and deep red',
    'the same chamber seen from the lattice window toward the carved and gilded doorway', 'CE 2.60.1-15. Grand Look (B59): richer, still a private room.')
loc('LOC_KURU_PLAIN', 'Kurukshetra', 'कुरुक्षेत्र',
    'Endless flat plain of red-brown earth by the small Hiranvati river, scattered thorn trees; two immeasurable hosts fill it edge to edge and run to the horizon: Pandavas (seven akshauhinis) on the west facing east, Kauravas (eleven, visibly larger) on the east facing west; forests of banners with pennants and bells; dust or mist.',
    'an endless flat plain of red-brown earth beside a small river, seen from high above: two immeasurable ancient Indian armies of chariots, war elephants, cavalry and infantry fill the plain from one edge of the frame to the other and run unbroken to the horizon, facing each other across a single long empty strip of earth, the right-hand army even larger than the left; above every division a forest of tall coloured banners with long pennants, bronze and gold glinting across the endless ranks, thin mist lying in the low ground at grey dawn, the sun rising behind the right-hand army',
    'the same plain seen low from the left-hand army\'s front line: across the empty strip the right-hand army stands as an endless wall of chariots, elephants and banners from one edge of the frame to the other, the rising sun behind it',
    'CE 6.20.5: Kauravas face west, Pandavas face east. Screen rule: Pandavas LEFT facing right; Kauravas RIGHT facing left. CE 1.2.15-24: one akshauhini = 21,870 chariots, 21,870 elephants, 65,610 horses, 109,350 foot; 6.16.39, 6.16.44: eleven Kaurava and seven Pandava hosts (B60).')
loc('LOC_DHR_CHAMBER', "Dhritarashtra's chamber at night", 'धृतराष्ट्र का कक्ष',
    'Royal palace chamber at night, its splendour sunk in darkness: tall carved sal-wood pillars touched with gold leaf, painted walls and silk hangings half seen, woven mats, a carved seat, one clay oil lamp between two figures, window screens open to the night, huge shadows.',
    'a royal palace chamber at night whose splendour has sunk into darkness: tall carved sal-wood pillars touched with gold leaf, painted walls and silk hangings only half seen, woven mats, a carved wooden seat and a low stool facing it, one open clay oil lamp on a carved stand between them, carved window screens open onto a dark night, warm lamplight glinting on gold and deep shadows; the dark ceiling stays plain',
    'the same chamber seen from behind the low stool toward the carved seat and the lamp, the gold on the pillars glinting in the lamplight',
    'CE 1.1.95ff (after the war). The one open diya (B49) is the only light (Grand Look, B59).')
loc('LOC_SVAYAMVARA_ARENA', 'Svayamvara arena, Kampilya', 'स्वयंवर-भूमि',
    'Colossal amphitheatre ringed by towering white palaces and pavilions with gilded pinnacles, tiers packed with thousands of kings; sandal-water sprinkled earth; the great bow on a stand; high above, the device and golden target on two poles; bright noon.',
    'a colossal amphitheatre ringed by towering white palaces and pavilions with gilded pinnacles and carved balconies, tiers packed with thousands of kings in coloured silk and gold, garlands and banners everywhere, the earth in the centre sprinkled with sandal water, a huge dark bow on a carved stand, and high above on two tall carved poles an ornate aerial device with a small aperture and a golden target beyond it, bright noon sun through coloured silk canopies',
    'the same arena seen from the centre looking up at the tiers of kings and the device on its poles',
    'CE 1.176.10-18, 1.176.34.')
loc('LOC_KHANDAVA', 'Khandava forest burning', 'खांडव वन',
    'Immense primeval forest burning at dusk: towering flames and smoke under black storm clouds pouring rain, steam rising; open plain in the foreground.',
    'an immense primeval forest burning at dusk with towering orange flames and thick smoke under black storm clouds pouring heavy rain, white steam rising, an open plain in the foreground',
    'the same burning forest seen from inside its edge looking out at the plain and the storm',
    'CE 1.218.1-2 (arrows hold off Indra\'s rain).')
loc('LOC_MAYA_SABHA', 'Maya Sabha, Indraprastha', 'मय सभा',
    'Divine crystal assembly hall: floors of rock crystal that look like still water, pools that look like floors, crystal lotuses, pillars of gold set with gems, walls of gold and jewels, hundreds of lamps reflected endlessly.',
    'a dazzling assembly hall beyond human craft: floors of rock crystal that shine like still water, clear pools with crystal lotuses, pillars of gold set with gems, walls of gold and jewels, hundreds of glowing lamps reflected endlessly in every surface, warm evening light',
    'the same crystal hall seen from a gallery above', 'CE 2.3, 2.43.')
loc('LOC_HASTINAPURA_GATE', 'Gate and royal road of Hastinapura', 'हस्तिनापुर का द्वार',
    'Colossal city gate: towering ramparts of dressed stone and fired brick with carved gate-towers, great gold-banded timber doors, a wide moat; a broad royal road; grey morning.',
    'the colossal gate of an ancient Indian capital: towering ramparts of dressed stone and fired brick with carved gate-towers rising like clouds, great gold-banded timber doors, a wide moat below, a broad dusty royal road leading out between fields, grey overcast morning',
    'the same gate seen from the road outside looking back at the towering ramparts', 'CE 2.71 (departure into exile). Grand Look (B59).')
loc('LOC_INDRAKILA', 'Indrakila in the Himalaya', 'इंद्रकील पर्वत',
    'Himalayan mountainside of snow and dark pines under a clear cold sky.',
    'a Himalayan mountainside of deep snow and dark pine forest under a clear cold blue sky, a white peak above',
    'the same snowy slope seen looking down the valley', 'CE 3.38-41.')
loc('LOC_DVAITA_LAKE', 'The lake of the Yaksha', 'यक्ष का सरोवर',
    'Still forest lake at dusk, clear water reflecting a pale sky, a dead tree branch over the water, reeds, tall dark trees.',
    'a still forest lake at dusk with clear water reflecting a pale sky, a dead tree branch reaching over the water, reeds and tall dark trees around the shore',
    'the same lake seen across the water toward the grassy bank', 'CE 3.296-297.')
loc('LOC_VIRATA_PLAINS', 'Plains of Matsya', 'मत्स्य के मैदान',
    'Open grazing plains with huge herds of white cattle, one great shami tree, a huge host raising dust on the horizon; bright noon.',
    'open grazing plains with huge herds of white cattle, a single great shami tree, and a huge army raising dust on the distant horizon under a bright noon sun',
    'the same plain seen from the distant army toward the shami tree', 'CE 4.33-61.')
loc('LOC_HASTINAPURA_COURT', 'Royal assembly hall of Hastinapura', 'हस्तिनापुर राजसभा',
    'Colossal royal assembly hall: rows of towering carved pillars sheathed in gold, carved stone walls with painted and gilded friezes, a raised platform with golden lion-thrones, high arched windows, a polished floor, packed with kings.',
    'a colossal royal assembly hall with rows of towering carved pillars sheathed in gold, carved stone walls with painted and gilded friezes, a raised platform with golden lion-thrones, a polished stone floor and high arched windows letting in great shafts of morning light',
    'the same hall seen from the throne platform toward the entrance', 'CE 5.129 (embassy), 5.57. Grand Look (B59).')
# ---------------- GRAPHICS ----------------
add('GFX_PLATE', 'place', 'Title plate', 'शीर्षक-पट',
    'Black void with slow molten-gold embers, glittering gold dust and thin smoke rising, faint heat shimmer, one slow horizontal amber flare.',
    'A black void with slow molten-gold embers, glittering gold dust and thin smoke drifting upward, faint heat shimmer, one slow horizontal amber light flare crossing the centre once; the centre of the frame stays open and empty; full-bleed 16:9, no text or writing anywhere.',
    '-', '-', 'TO_MAKE', 'Made in Flow (credits), used behind every card.')

# ---------------- VOICE-ONLY ----------------
add('VAI', 'voice', 'Narrator (Vaishampayana)', 'वैशंपायन (सूत्रधार)',
    'Locked narrator voice for the whole series.', 'LOCKED voice: library "Aakash Aryan - Calm and Professional", stability 0.35, style 0.35, speed 0.90.',
    '-', '-', 'LOCKED', 'voice_id only in voice_ids.local.csv on the laptop.')
add('DHA_A', 'voice', 'Dharma as the Yaksha (voice only)', 'यक्ष (धर्म)',
    'Unseen voice from the lake: deep as a thundercloud, slow, everywhere at once. Never shown in Handoff 1.',
    'Voice only: see voices.csv YAK.', '-', '-', 'TO_MAKE', 'CE 3.297.20-21 (palm-tall, blazing, voice like a cloud) for later films.')
