# B94 prompt book data: the owner's realism manual (NB3 stills + Omni motion), teaser 4.0 and trailer v3.
# English visuals, Devanagari dialogue in quotes, positive wording only, plain-English reference binding.
# The studio name is a placeholder here ({STUDIO}); the builder fills it outside the repo.

STILL_OPEN = "Candid live-action 65mm cinema photograph, edge-to-edge full-bleed 16:9. "
STILL_CLOSE = (" Authentic ancient Indian craftsmanship in every detail: heavy handloom silk with deep creases and dusty hems, "
               "hand-hammered antique gold and oxidized bronze with dark patina and hammer marks, weathered carved stone; "
               "unretouched skin with visible pores, fine creases and stray loose hairs; motivated light with deep falloff, "
               "natural lens halation and fine 35mm film grain.")
PROP_EXTRA = "Sharp focus across the whole object, true scale and weight, real material texture with dust, scratches and wear. "
MOTION_OPEN = "One continuous unbroken live-action shot at 24fps with real-world weight and inertia, starting exactly from the attached frame. "
SILENT = " All visible figures keep closed lips."
LISTEN = " All other figures listen in silence with closed lips."

# Character plates (manual step 1: front, three-quarter, full body)
PLATES = [
    ("Plate 1 · front", "Waist-up front portrait at eye level, 85mm lens, plain dark warm-grey backdrop, one soft window light from screen-left. "),
    ("Plate 2 · 3/4", "Head-and-shoulders three-quarter portrait turned toward screen-right, 85mm lens, the same dark backdrop and window light. "),
    ("Plate 3 · full body", "Full-body costume plate standing upright, head to bare feet in frame, 50mm lens, the same dark backdrop and window light. "),
]
CHAR_CLOSE = (" Candid live-action photograph of a real Indian actor in costume; unretouched skin with visible pores, uneven pigmentation, "
              "fine creases and stray loose hairs; true human proportions with two hands of five natural fingers each; sharp focus on the eyes; "
              "heavy handloom cloth and hand-hammered metal with natural wear; fine 35mm film grain.")

CHARS = [
 dict(id="KRISHNA", name="Krishna (sarathi, yuddh)", attach="Aapka locked KRISHNA_SHYAMA chitra (chehra wahi rahega)",
  d="the charioteer from the attached locked portrait, a man of about forty-eight with natural deep warm dark-brown shyama skin and warm sunlit highlights, a calm oval clean-shaven face, a gentle half-smile, steady dark-brown eyes, shoulder-length wavy black hair, a hammered antique-gold headband with one peacock feather at the right temple, a white tilak, crescent gold earrings, a saffron-yellow raw-silk upper cloth over a yellow silk lower garment, dark leather charioteer wristguards, a long braided rein looped in one hand."),
 dict(id="ARJ_D", name="Arjun (dyut sabha)", attach="Locked ARJ_D portrait",
  d="the archer prince from the attached portrait, a tall slim-waisted broad-shouldered Indian man of about thirty-two with long arms and a youthful face of rare striking beauty: warm medium-brown skin with a soft sheen, large long-lidded fearless eyes, finely drawn brows, a straight noble nose, a short neat black beard and moustache, long thick glossy wavy black hair flowing past his shoulders, bare-headed, his ears, neck and arms bare of ornaments, a plain gold-bordered white handloom silk lower garment and a fine white silk upper cloth over his left shoulder."),
 dict(id="ARJ_H", name="Arjun (yuddh, Kiriti)", attach="Locked ARJ_H portrait (wahi jo teaser mein use hua)",
  d="the archer prince from the attached portrait, ageless and youthful at about thirty-five, the same short neat black beard, a tall conical dark-bronze kirita crown with gold sun rays and a front sunburst around a large ruby, long wavy black hair flowing down his back, a fitted cuirass of burnished bronze plates with gold trims engraved with lotuses and thunderbolts over white silk, lotus-petal gold shoulder guards, gold armguards, gold earrings, a slim garland of small gold lotuses, a long white silk upper cloth, two great quivers on his back and a white conch with a silver band at his belt."),
 dict(id="ARJ_C", name="Arjun (brahman vesh, swayamvar)", attach="Locked ARJ_D portrait (chehra ke liye)",
  d="the same man from the attached portrait at about twenty-two, a wispy young beard, long hair in a brahmin topknot, a black deerskin wrapped over one shoulder, a plain white cotton lower cloth, a sacred thread across his bare chest, pale ash marks on his forehead and upper arms, a calm fearless gaze."),
 dict(id="DRP_C", name="Draupadi (ek vastra, dyut sabha)", attach="Locked DRP_C portrait",
  d="the queen from the attached portrait, a tall Indian woman of about thirty-five with warm golden-brown skin, a soft oval face with high cheekbones, very large long lotus-petal eyes, finely arched dark brows, full lips, a small red dot on her forehead, extremely long blue-black curling hair bound in one long thick plait falling forward over her right shoulder to her knees, wearing one single plain unbleached hand-woven cotton garment draped fully over both shoulders and wrapped down to her ankles, her arms, neck and ears bare of ornaments, a regal upright bearing."),
 dict(id="DRP_A", name="Draupadi (dulhan, swayamvar)", attach="Locked DRP_C portrait (chehra)",
  d="the same woman from the attached portrait at about eighteen, radiant and regal, knee-length black curling hair woven with fresh white jasmine, red-bordered fine white silk draped over both shoulders, delicate gold ornaments at her ears, neck and wrists, a long white flower garland held in both hands."),
 dict(id="DRP_B", name="Draupadi (samrajni, Indraprastha)", attach="Locked DRP_C portrait (chehra)",
  d="the same woman from the attached portrait at about thirty as a glamorous empress, her knee-length hair in a heavy coiled plait woven with jasmine and a gold ornament at the parting, deep crimson-and-gold wild silk with a heavy gold border, temple jewellery of hammered gold and rubies at her neck, arms and waist, gold earrings, a regal half-smile."),
 dict(id="YUD_D", name="Yudhishthir (dyut sabha)", attach="Locked YUD_D portrait",
  d="the king from the attached portrait, a tall large-framed Indian man of about thirty-six with golden-fair skin, a long face, a strong prominent nose, large long calm eyes, a full neat black beard, his head slightly inclined as if listening, gold-bordered white wild-silk garments; for the dice-hall plates he is bare-headed, his ears, neck and arms bare of ornaments."),
 dict(id="BHM_D", name="Bhima (dyut sabha)", attach="Locked BHM_D portrait",
  d="the giant prince from the attached portrait, an Indian man of about thirty-five with warm sun-browned golden skin, enormously broad shoulders, very thick long arms, a barrel chest and thick neck, a wide open face with fierce eyes, a broad nose, thick curly black hair tied back with a red cloth band and a thick curly black beard, red-and-white handloom cotton garments, bare-armed."),
 dict(id="NAK_D", name="Nakul (dyut sabha)", attach="Locked NAK_D portrait",
  d="the handsome twin from the attached portrait, a fair, strikingly handsome Indian man of about thirty-three with a fine-boned oval face, elegant arched brows, long wavy hair loose on his shoulders, an elegant trimmed beard, blue-and-white silk garments, bare-headed with his ears and neck bare of ornaments."),
 dict(id="SAH_D", name="Sahadev (dyut sabha)", attach="Locked SAH_D portrait (til baayein gaal par, portrait jaisa)",
  d="the slighter twin from the attached portrait, a fair handsome Indian man of about thirty-three with a squarer face, narrow thoughtful eyes, straight level brows, a small mole on his cheekbone exactly as in his portrait, straight hair in a tight knot on top of his head, a close-cropped beard, white-and-ochre silk garments, bare-headed with his ears and neck bare of ornaments."),
 dict(id="SHK_B", name="Shakuni", attach="Locked SHK_B portrait",
  d="the Gandhara prince from the attached portrait, a lean sharp-featured man of about sixty with pale skin, narrow clever light-brown eyes, a hooked nose, thin lips with a slight habitual smile, a thin pointed grey beard, long slender fingers with three silver rings, a dark wool shawl over black silk, a small leather dice pouch at his belt, standing easy and upright on both feet."),
 dict(id="DSH_C", name="Duhshasan (naya roop A, B87)", attach="Pehli baar: koi attach nahi. Phir apna chuna hua A portrait",
  d="a heavy-set, bull-necked Indian prince of about thirty-three, younger brother of a great king, with a broad hard handsome face, a strong hooked nose, a heavy square jaw, sun-darkened wheat-brown skin with a little sweat at the temples, small hot restless dark eyes under heavy black brows, a thin pale old scar running through his left eyebrow, a thick curled black moustache and a short coarse black beard, thick wavy black hair pulled back into a rough knot, a hammered antique-gold diadem set with one large uncut emerald, a dark bottle-green raw-silk upper cloth with a broad tarnished gold border, a dark maroon handloom silk lower garment, broad ruby-set gold armlets, a thick gold chain on his bare chest and heavy gold rings on thick fingers."),
 dict(id="DUR_C", name="Duryodhan (dyut sabha)", attach="Locked DUR_C portrait (agar hai)",
  d="a tall massively built Indian prince of about thirty-five with heavy shoulders and very thick powerful thighs, a handsome hard face, a thick black moustache and short beard, a proud raised chin, hooded intense eyes, a jewelled hammered-gold diadem, crimson-and-black silk garments and heavy antique gold ornaments, a huge iron mace with a gold-chased head resting on his shoulder."),
 dict(id="DUR_D", name="Duryodhan (raja, Udyog)", attach="DUR_C portrait (chehra)",
  d="the same man from the attached portrait at about forty-eight, grey threads in his thick moustache, a jewelled hammered-gold diadem, black-and-gold silk garments, a gold serpent ornament on his armlet, cold calm certain eyes, seated upright on a lion-footed throne."),
 dict(id="KRN_E", name="Karna (yuddh)", attach="Locked KRN_E (E1) portrait",
  d="the warrior from the attached portrait, a very tall lion-built Indian man of about fifty-five with warm golden-bronze skin, large wide eyes, straight heavy brows, a strong square jaw, a calm proud mouth, a beard, bare earlobes, long wavy dark hair bound under a bronze helmet-band, plain bronze-scaled armour over quilted cotton, a great bow in his left hand and a quiver on his back."),
 dict(id="KRN_F", name="Karna (Ganga tat, Kunti se milan) · NAYA", attach="Locked KRN_E portrait (chehra)",
  d="the same man from the attached portrait at about fifty-five, at his noon prayer: bare-chested and wet from the river, long wavy dark hair loose and dripping, bare earlobes with old healed scars, faint pale healed scar-lines across his chest and arms where his golden armour was once cut away, a wet white silk lower garment, a white silk upper cloth over one shoulder, sun-bronzed skin with river water beading on it, a calm proud face."),
 dict(id="KUN_D", name="Kunti (rajmata) · hook", attach="Locked KUN_D (agar hai)",
  d="a fair Indian woman of about seventy with a delicate but resolute face, large expressive dark eyes red at the rims, a fine nose, a small firm mouth, grey hair in a simple knot, plain white handloom cotton garments and a fine white shawl drawn over her head, upright, both hands clasped at her chest."),
 dict(id="BHS_C", name="Bhishma (sabha)", attach="Locked BHS_C portrait",
  d="the grandsire from the attached portrait, a very tall long-limbed broad-shouldered Indian man appearing about eighty-five, wheat-brown skin, a long oval face with high cheekbones, deep-set steady clear eyes, a strong straight nose, thin firm lips, long white hair in a topknot and a long white beard, perfectly upright, all-white cotton and wild-silk garments with a white upper cloth over one shoulder, one plain gold ring."),
 dict(id="BHS_D", name="Bhishma (yuddh)", attach="BHS_C portrait (chehra)",
  d="the same old man from the attached portrait in a white turban and white armour of quilted cotton sewn with silvered bronze scales, a white upper cloth, a great white bow in his left hand, his long white beard over the armour."),
 dict(id="DRO_C", name="Dronacharya", attach="Locked DRO_C portrait",
  d="a dark-skinned wiry Indian brahmin-warrior of about seventy with gaunt cheeks, piercing eyes under heavy brows, a long nose, a tight thin mouth, grey hair tied in a knot and a short grey beard, plain white cotton garments, a sacred thread, a black deerskin over one shoulder."),
 dict(id="VID_B", name="Vidur", attach="Locked VID_B portrait",
  d="a slender Indian man of medium height, about seventy, with a calm intelligent face, deep-set kind eyes, prominent cheekbones and a thin greying beard, plain white cotton garments and a brown wool shawl."),
 dict(id="DHR_C", name="Dhritarashtra", attach="Locked DHR_C portrait",
  d="the old blind king from the attached portrait, a huge gaunt but broad Indian man of about ninety with a broad heavy face, heavy brows, deep lines around the mouth, eyes open, pale, clouded and unfocused, his head tilted as if listening, a long white beard, plain white silk garments, big gaunt hands resting on his knees."),
 dict(id="SNJ_B", name="Sanjay", attach="Locked SNJ_B portrait",
  d="the bard from the attached portrait, a lean Indian man of about sixty-three with clear watchful eyes, a close-cropped grey beard and a composed face, a white turban with a small gold jewel, a white cotton tunic with an orange-and-gold sash."),
 dict(id="ABH_A", name="Abhimanyu", attach="Locked ABH_A (agar hai)",
  d="a fair slim Indian youth of sixteen with long eyes and a fearless half-smile, bronze-scaled armour over red cotton, gold earrings, a bow in his left hand, dust and sweat on his cheekbones, the bright eager gaze of a young lion."),
 dict(id="DHM_A", name="Dhaumya (purohit, vanvaas)", attach="-",
  d="a lean Indian brahmin priest of about fifty with a calm face, a shaven head with a tuft, plain white cotton garments, a sacred thread, a bundle of kusha grass held in both hands."),
]

PLACE_PLATES = [("Plate A · master wide", "Master wide establishing plate, 24mm lens, eye level, the space empty of people: "),
                ("Plate B · reverse", "Reverse-angle wide plate from the opposite side, 24mm lens, the space empty of people: ")]
PLACES = [
 dict(id="LOC_DYUTA_SABHA", name="Dyut sabha, Hastinapur",
  d="a colossal royal gaming hall so vast its far end fades into haze, a thousand towering pillars sheathed in beaten gold and lapis lazuli carrying soot from ghee lamps, a hundred tall doorways under arches of carved rock crystal, gem-set lotus ceiling coffers, rows of golden seats and carved lion-thrones on rising sandstone tiers, an elders' dais of polished stone at screen-right, and in the centre a square gaming court three steps below the floor with gold-inlaid lines around a dark carpet and a low dark carved board; late-afternoon sunbeams slant from high screen-right through drifting lamp smoke and gold dust, warm amber bounce off the polished floor."),
 dict(id="LOC_ANTAHPURA", name="Draupadi ka kaksh",
  d="a queen's chamber in a grand ancient Indian palace: carved sandalwood pillars touched with gold leaf, a tall carved stone jali window throwing patterned late-afternoon light across a polished floor, lotus murals in mineral colours and gold, a low carved seat with silk cushions, brass lamps on tall stands, long silk hangings in saffron and deep red, fine dust glowing in the light."),
 dict(id="LOC_KURU_PLAIN", name="Kurukshetra",
  d="an endless flat plain of red-brown earth beside a small river at grey dawn, thin mist in the low ground, two immeasurable armies of chariots, elephants, cavalry and infantry filling the plain to the horizon across one long open strip of earth, the screen-right army larger, forests of tall triangular banners, bronze and gold glinting, the sun rising low at screen-right behind the screen-right army."),
 dict(id="LOC_DHR_CHAMBER", name="Dhritarashtra ka raat ka kaksh",
  d="a royal chamber at night whose splendour has sunk into darkness: tall carved sal-wood pillars touched with gold leaf, painted walls and silk hangings half seen, woven mats, a carved wooden seat and a low stool facing it, one open clay oil lamp on a carved stand between them, carved window screens open onto the dark night, a plain dark ceiling."),
 dict(id="LOC_SVAYAMVARA_ARENA", name="Swayamvar rangbhoomi, Kampilya",
  d="a colossal amphitheatre ringed by towering white palaces and pavilions with gilded pinnacles and carved balconies, tiers of golden seats under coloured silk canopies, garlands and banners everywhere, sandal-water-sprinkled earth in the centre, a huge dark bow on a carved stand, and high above on two tall carved poles an ornate wooden-and-bronze aerial device with one small round aperture and a small golden target beyond it, bright noon sun."),
 dict(id="LOC_MAYA_SABHA", name="Maya sabha, Indraprastha",
  d="a dazzling assembly hall of rock-crystal floors that shine like still water, clear pools with crystal lotuses, pillars of beaten gold set with gems, walls of gold and jewels, hundreds of small flames of brass lamps reflected in every surface, warm evening light."),
 dict(id="LOC_HASTINAPURA_GATE", name="Hastinapur ka dwar",
  d="the colossal gate of an ancient Indian capital: towering ramparts of dressed stone and fired brick, carved gate-towers rising like clouds, great gold-banded timber doors, a wide moat, a broad dusty royal road leading out between fields, grey overcast morning, colour drained toward ash and earth."),
 dict(id="LOC_HASTINAPURA_COURT", name="Hastinapur raj-sabha (Udyog)",
  d="a colossal royal assembly hall with rows of towering carved pillars sheathed in gold, carved stone walls with painted and gilded friezes, a raised platform with golden lion-thrones, a polished stone floor and high arched windows letting in great shafts of morning light."),
 dict(id="LOC_GANGA_GHAT", name="Ganga tat (hook) · NAYA",
  d="a wide sacred riverbank at noon: broad worn sandstone steps descending into the slow green-brown Ganga, the far bank a pale line of sand and trees, harsh overhead sun, heat shimmer over the water, a few river birds, wet stone glistening, a single carved stone pillar-lamp on the steps."),
]

PROPS = [
 ("OBJ_DICE", "Paase (bahede ke beej)", "Macro product plate, 100mm lens, on dark polished hardwood: two dark brown deeply wrinkled oval vibhitaka forest nuts with natural organic ridges, each the size of a fingertip, lit by one slanting warm sunbeam."),
 ("OBJ_DICE_BOARD", "Khel-chauki", "Top-down product plate, 50mm lens: a low dark polished hardwood gaming board with a carved vine border and inlaid gold lines, standing on a dark carpet, warm slanting light."),
 ("OBJ_GANDIVA", "Gandiv", "Product plate, 50mm lens, on dark cloth: a very tall laminated horn-and-wood recurve bow, dark and glossy, with small hammered-gold bosses and a gold-banded grip, its string of twisted sinew taut."),
 ("OBJ_CHARIOT_ARJUNA", "Arjun ka rath", "Three-quarter plate, 35mm lens, on the dusty plain at dawn: a heavy golden-brown carved teak-and-bronze Indian war ratha for two warriors with a curved dome canopy and kalasha finials, a tall pole flying an orange banner with an ape emblem, yoked to four snow-white warhorses."),
 ("OBJ_CHARIOT_BHISHMA", "Bhishma ka rath", "Three-quarter plate, 35mm lens, at dawn: a grand silver-plated war ratha under a white parasol, a tall pole with a golden palm-tree emblem and five stars and a long white pennant, yoked abreast to four white horses with white plumes."),
 ("OBJ_CHARIOT_KARNA", "Karna ka rath", "Three-quarter plate, 35mm lens, in harsh afternoon sun: a dark bronze-and-gold war ratha with heavy spoked wheels, a tall pole flying a golden banner with an elephant-rope emblem, yoked to four tall bay horses."),
 ("OBJ_CHARIOT_ABHIMANYU", "Abhimanyu ka rath", "Three-quarter plate, 35mm lens, midday: a small gold-plated war ratha with four young tawny horses in golden trappings, a slim pole with a red pennant."),
 ("OBJ_CONCHES", "Teen shankh", "Product plate, 85mm lens, on dark cloth: three seashell conches side by side: a milk-white conch with a gold band, a white conch with a silver band, and a large white conch with a copper band."),
 ("OBJ_MACES", "Do gada", "Product plate, 50mm lens, on dusty earth: two huge iron maces, one with a ribbed round iron head, one with a gold-chased round head, thick wrapped leather grips."),
 ("OBJ_GREAT_BOW", "Swayamvar ka dhanush", "Product plate, 35mm lens: a huge dark unstrung bow resting on a carved sandalwood stand in sandal-water-sprinkled earth, bright noon sun."),
 ("OBJ_YANTRA_TARGET", "Yantra aur lakshya", "Low-angle plate, 50mm lens, against a clear blue noon sky: an ornate wooden-and-bronze aerial device on two tall carved poles with one small round aperture and a small gleaming golden target just beyond it."),
 ("OBJ_LAMP_CLAY", "Mitti ka deep", "Macro plate, 100mm lens, in darkness: one open hand-shaped clay oil lamp on a carved wooden stand, a cotton wick, a small steady flame, warm light on the grain of the wood."),
]

# ---------- shots ----------
# each: id, kahani (Hinglish), ce, dur (seconds in the cut), clip (generate), refs (attach, plain words),
#       still (body), motion (body), sound, kind ('ON' for dialogue)
SHOTS = {}
def S(id_, kahani, ce, clip, refs, still, motion, sound, edit=False):
    SHOTS[id_] = dict(id=id_, kahani=kahani, ce=ce, clip=clip, refs=refs, still=still, motion=motion, sound=sound, edit=edit)

HALL_LIGHT = ("hard slanting late-afternoon sunbeams fall from high screen-right through rock-crystal arches into drifting lamp smoke, "
              "fine gold dust glittering in the shafts, warm amber bounce rising from the polished floor, deep 6:1 chiaroscuro between the gold-sheathed pillars")
COURT = "the square gaming court three steps below the floor of the colossal gold-pillared dice hall"
WAR_LIGHT = "harsh midday sun burning through towering clouds of ochre dust, great shafts of light breaking onto glinting bronze and gold"

S("TT-HALL-13", "Shakuni ka haath, paase ghoomte hain — khel shuru (CE 2.53-54).", "2.54", 6,
  ["Shakuni portrait", "Paase plate", "Dyut sabha master"],
  "Extreme close-up insert, 100mm macro lens: the right hand of the lean Gandhara prince from the attached portrait, palm down, held a hand's breadth above a dark polished gaming board, long pale fingers with three silver rings closed loosely around two dark wrinkled oval vibhitaka nuts. One slanting late-afternoon sunbeam through drifting lamp smoke lights the hand gold; behind it a soft dark blur of gold-sheathed pillars and small flames of brass lamps in the colossal dice hall.",
  "[00:00-00:03] The ringed fingers roll the two nuts slowly inside the loose fist, silver rings glinting in the sunbeam. [00:03-00:06] The hand opens toward the lens and the two nuts fly out in slow motion straight toward the camera, tumbling through the sunbeam. Static camera held perfectly still.",
  "two nuts clicking inside a closed hand, a soft air whoosh, quiet hall air")
S("TT-HALL-01", "Paase chauki par girte hain (CE 2.54).", "2.54", 6,
  ["Paase plate", "Khel-chauki plate", "Dyut sabha master", "HALL-13 frame"],
  "Extreme macro close-up, 100mm macro lens: two dark brown deeply wrinkled oval vibhitaka nuts tumbling in mid-air a hand's breadth above a dark polished hardwood gaming board with a carved vine border, a single slanting late-afternoon sunbeam cutting through drifting lamp smoke and lighting both nuts gold; behind them a soft dark blur of gold-sheathed pillars and small brass lamp flames in the colossal dice hall.",
  "[00:00-00:03] The two nuts tumble slowly through the sunbeam in slow motion. [00:03-00:06] They strike the board, bounce once and roll to rest side by side, a puff of fine dust rising into the beam. Static camera held still above the board; the falling nuts land in razor focus.",
  "two nuts striking and rolling on hardwood, faint airy hall tone")
S("TT-HALL-12", "Sabha ki vishalta — 200 raja, beech mein do khiladi (CE 2.51-52).", "2.52", 8,
  ["Dyut sabha master", "Dyut sabha reverse", "Raja crowd plate", "Khel-chauki plate"],
  f"High wide establishing shot from the upper gallery, 24mm lens, of the colossal dice hall: its far end fades into haze, a thousand gold-and-lapis pillars march away in rows, rising sandstone tiers hold about two hundred kings in many-coloured silk and gold crowns. In the centre, {COURT}, two players sit face to face across the low board: the king at screen-left, the Gandhara prince at screen-right; four brothers sit on the carpet behind the king, two Kaurava princes stand behind the prince, the corners of the board open. {HALL_LIGHT}. Perfectly centred symmetrical composition.",
  "[00:00-00:04] The sunbeams shift slowly through the smoke and the crowd on the tiers stirs. [00:04-00:08] Lamp smoke drifts across the beams as the camera descends. Slow crane down from the gallery.",
  "low airy hall tone and distant rustling silk")
S("TT-HALL-03", "Yudhishthir Draupadi ko daanv par lagata hai (CE 2.58.37).", "2.58.37", 10,
  ["Yudhishthir portrait", "Bhima portrait", "Arjun (sabha) portrait", "Dyut sabha master", "HALL-12 frame"],
  f"Medium close-up, 50mm lens: the king from the attached portrait seated on the dark carpet at screen-left of the low gaming board in {COURT}, facing screen-right toward the Gandhara prince opposite, his golden-fair face hollow and pale, eyes lowered to the board, bare-headed with his own dark hair, his ears, neck and arms bare of ornaments, in plain gold-bordered white silk. Softly out of focus behind him sit his giant brother gripping his knees and his bearded archer brother with lowered eyes, both bare-headed and bare of ornaments; kings on the tiers beyond. {HALL_LIGHT}.",
  "Imperceptibly slow dolly creep from medium close-up to close-up. After a small inhale the king speaks to the Gandhara prince in a quiet, hollow, broken voice, clear slow Hindi, lips in exact sync: \"ऐसी पांचाली को दाँव पर लगाकर — मैं खेलता हूँ, सौबल।\" He lifts his eyes to the prince on the last word, then his lips close and his eyes hold." + LISTEN,
  "his voice, his breath, faint airy hall tone")
S("TT-HALL-04", "Bade log chup, raja stabdh (CE 2.58.38-40).", "2.58.38", 6,
  ["Bhishma (sabha) portrait", "Drona portrait", "Vidur portrait", "Raja crowd plate", "Dyut sabha reverse"],
  f"Wide shot, 35mm lens: the elders' dais on the screen-right side of the colossal dice hall, a broad low platform of polished stone with a row of separate tall carved golden lion-thrones with red cushions and footstools. On the throne nearest the centre the very tall white-bearded grandsire from the attached portrait sits upright, sweat on his brow, eyes closed; on the next the dark wiry teacher, face turned aside; on the next the slender counsellor holding his head in both hands. Behind them along the raised gallery about thirty kings in many-coloured draped silk and gold crowns half-rise from their own golden seats with shocked faces. {HALL_LIGHT}.",
  "[00:00-00:03] The kings rise half out of their seats and lean toward each other with raised hands. [00:03-00:05] The grandsire stays perfectly still with closed eyes while the counsellor rocks slowly with his head in his hands. [00:05-00:06] A carved golden pillar slides close past the lens and fills the frame. Slow lateral dolly to the left along the dais.",
  "rustling silk, creaking wooden seats, three old voices murmuring \"धिक्… धिक्…\" low in the gallery")
S("TT-HALL-05", "Shakuni: \"जितम्!\" — Draupadi bhi haar di gayi (CE 2.58.43).", "2.58.43", 6,
  ["Shakuni portrait", "Paase plate", "HALL-01 frame"],
  "Extreme close-up, 85mm lens: the lean Gandhara prince from the attached portrait leaning low over the gaming board, facing screen-left, his narrow light-brown eyes looking down at two dark wrinkled vibhitaka nuts under his ringed hand, a thin pointed grey beard; one slanting late-afternoon sunbeam across his face, lamp smoke drifting, dark gold pillars behind; a thin blade of lamp light across his far eye.",
  "Static camera held perfectly still. His eyes flick up to look straight across the board and he speaks to the king in a soft triumphant whisper, clear Hindi, lips in exact sync: \"जितम्!\" Right after the word a slow wicked smile spreads under his beard and a soft, low, almost silent laugh escapes him while his eyes stay locked across the board." + LISTEN,
  "his whisper, his soft laugh, the click of two nuts")
S("TT-HALL-06", "Draupadi doot se: \"pehle kise haara tha?\" (CE 2.60.7).", "2.60.7", 12,
  ["Draupadi (ek vastra) portrait", "Antahpura master"],
  "Medium close-up, 85mm lens: the queen from the attached portrait standing in her chamber in one plain unbleached hand-woven cotton garment draped fully over both shoulders, her knee-length blue-black hair in one long thick neat plait falling forward over her right shoulder to her knees, tied with a plain cotton thread, red-rimmed fierce eyes, facing screen-left toward a messenger who is a soft out-of-focus shoulder at the left edge of frame. Behind her carved sandalwood pillars and a tall carved stone jali window throwing patterned late-afternoon light across her shoulder and the wall, fine dust glowing in the light, a Rembrandt triangle of light on her shadow-side cheek.",
  "One slow continuous dolly push-in from medium close-up to close-up, arriving on her face for the last three words. After a sharp inhale she speaks to the messenger in a fierce voice shaking with fury, clear slow Hindi, lips in exact sync, rising to a shout and ending in a burning cry: \"सभा में उस जुआरी से पूछो — पहले तुमने किसे हारा था — स्वयं को, या मुझे?\" She leans toward him and raises her chin on the last three words, then her lips close and her eyes blaze." + LISTEN,
  "her voice and breath, faint evening wind through the stone lattice")
S("TT-HALL-11", "Paanch bhai — sab kuch haar chuke (CE 2.58).", "2.58", 6,
  ["Yudhishthir portrait", "Bhima portrait", "Arjun (sabha) portrait", "Nakul portrait", "Sahadev portrait", "Dyut sabha master"],
  f"Medium-wide shot, 35mm lens: five brothers from the attached portraits seated in a row on the screen-left side of the colossal dice hall, all facing screen-right, bare-headed, their ears, necks and arms bare of ornaments: the king with lowered eyes, the giant gripping his knees, the bearded archer with his jaw set, the handsome twin with long wavy hair and blue-and-white silk, the slighter twin with his hair in a tight top-knot, white-and-ochre silk and the small mole on his cheekbone, both twins with bowed heads. {HALL_LIGHT}.",
  "[00:00-00:03] The bearded archer slowly lifts his eyes toward screen-right while the giant's hands tighten on his knees. [00:03-00:06] The king keeps his eyes lowered as the twins raise their heads. Slow lateral dolly to the right along the row at eye level." + SILENT,
  "faint wind in a vast stone hall")
S("TT-HALL-17", "Duhshasan Draupadi ko baalon se kheench kar sabha mein laata hai (CE 2.60.22-25). Raungte khade.", "2.60.25", 8,
  ["Draupadi (ek vastra) portrait", "Dyut sabha master", "HALL-06 frame"],
  "Low-angle medium close-up, 50mm lens, handheld, in the high carved doorway opening into the colossal gold-pillared dice hall: the queen from the attached portrait, fully covered from both shoulders to her ankles in her one plain unbleached hand-woven cotton garment, both fists clenched on the garment at her chest. Her long thick blue-black plait is pulled taut upward and away out of the top of frame toward screen-right, wrenching her head back and sideways, loose strands torn across her face; she staggers toward screen-right against the pull, bare feet slipping on polished stone, red-rimmed eyes burning with fury and shame, tears on her cheeks. Across her and the floor falls the long hard shadow of a big man standing out of frame; behind her, out of focus, gold pillars and rising tiers of kings. Hard late-afternoon sunbeams through lamp smoke, deep shadow.",
  "Handheld slow pull back, the camera stumbling backward with her. She twists against the pull, clutching her garment, her head wrenched back by the plait, and speaks to the man dragging her in a low breathless voice breaking into a desperate plea, clear slow Hindi, lips in exact sync: \"मैं आज रजस्वला हूँ… एक ही वस्त्र है… मुझे सभा में मत ले जा!\" Then her lips close, her chest heaving.",
  "her voice and ragged breath, bare feet on stone, the rustle of cotton, low hall tone")
S("TT-HALL-10", "Draupadi sabha ke beech akeli (CE 2.60.26-30).", "2.60", 6,
  ["Draupadi (ek vastra) portrait", "Raja crowd plate", "Dyut sabha master", "HALL-17 frame"],
  f"Wide shot, 24mm lens: the queen from the attached portrait standing alone in {COURT}, a small upright figure in one plain cotton garment draped over both shoulders, her long thick plait falling forward over her right shoulder, a few strands torn loose around her face; around her gold pillars and kings in many-coloured silk and gold crowns on their own golden seats along the raised galleries. A single shaft of sunlight from a high crystal arch falls on her alone like a spotlight while the crowd sinks into shadow; drifting lamp smoke.",
  "[00:00-00:03] She stands perfectly still and upright while the seated kings shift and lean forward. [00:03-00:06] She turns her head slowly toward screen-left and her eyes burn toward the seated brothers. Slow crane up and back, the hall widening around her." + SILENT,
  "rustling silk, low wind in a vast stone hall")
S("TT-HALL-14B", "Vastra-haran: Duhshasan kapda kheenchta hai, Draupadi pukarti hai \"गोविंद!\" (CE 2.61.40; 5.58.21). Maryada: woh poori dhaki rehti hai.", "2.61.40", 8,
  ["Draupadi (ek vastra) portrait", "Duhshasan A portrait", "Dyut sabha master", "HALL-10 frame"],
  f"Medium two-shot, 40mm lens, eye level, on the dark carpet of the sunken gaming court in the colossal gold-pillared dice hall. At screen-left the queen from the first attached portrait, long blue-black hair loose with torn strands, fully covered from shoulders to ankles in her one plain unbleached cotton garment, leans back from the pull, both fists clenched on the garment at her chest, tears on her cheeks. At screen-right, an arm's length away, the bull-necked Kaurava prince from the second attached portrait, scar through his left eyebrow, emerald diadem, bottle-green and maroon silk, leans back with his whole weight, both ringed fists gripping strictly the far trailing end of her garment, a cruel grin. The cloth between them stretches taut and whole, loose folds on the carpet at his feet. Behind her, out of focus, her five husbands sit with bowed heads. Hard late-afternoon sunbeams through lamp smoke, deep chiaroscuro.",
  "Slow push-in toward her. [00:00-00:03] He hauls the cloth toward screen-right in hard jerks, hand over hand, the cloth sliding fast through his fists, while she staggers, clutching the garment at her chest, fully covered. [00:03-00:05] She throws her head back, eyes shut, and cries upward to the high arches in a desperate piercing scream that cracks at its height, lips in exact sync: \"गोविंद!\" [00:05-00:08] He keeps hauling; she stays fully covered, trembling." + LISTEN,
  "her cry, the rushing swish of sliding cloth, faint airy hall tone")
S("TT-HALL-08", "Bhima ki pratigya (CE 2.61.45-46).", "2.61.45", 10,
  ["Bhima portrait", "Yudhishthir portrait", "Arjun (sabha) portrait", "Duryodhan (sabha) portrait", "Dyut sabha master"],
  "Low-angle medium shot, 35mm lens: the giant prince from the attached portrait risen to his full height on the screen-left side of the colossal dice hall, facing screen-right, bare-chested in his lower garment with his upper cloth thrown down, his huge bare arms at his sides, fists clenched, eyes blazing, a red cloth band in his thick curly hair, bare-headed. Behind him, out of focus, his brothers sit bare-chested with their upper cloths on the floor. Across the court at screen-right, out of focus, the Kaurava prince he swears against stands fully dressed in silk and gold beside his elder brother; the low board between them holds only the two nuts. A sun shaft behind him rims his shoulders and hair with gold; lamp smoke; deep shadow between gold pillars.",
  "Slow push-in from the low angle, ending in a medium close-up. His chest rises in a deep breath and he speaks across the hall in a huge thundering furious voice, clear slow Hindi, lips in exact sync: \"इस पापी की छाती चीरकर — मैं इसका रक्त पीऊँगा!\" He strikes his chest hard with his right fist on the last word, then his lips close and his chest heaves." + LISTEN,
  "his voice, the thud of fist on chest, faint airy hall tone")
S("TT-HALL-08B", "Duhshasan ki thandi hansi — pratigya ke saamne (CE 2.61).", "2.61", 8,
  ["Duhshasan A portrait", "Dyut sabha master", "HALL-14B frame"],
  f"Medium close-up, 85mm lens at f/2, eye level: the heavy-set bull-necked Kaurava prince from the attached portrait with the thin scar through his left eyebrow, curled black moustache, emerald diadem, bottle-green raw-silk upper cloth over maroon silk and ruby armlets, standing on the floor of {COURT} at screen-right, both ringed fists holding the long end of a plain unbleached cotton cloth taut toward screen-left where it runs out of frame, his head turned toward screen-left, a cold sneer; behind him, deep out of focus, gold pillars and tiers of kings. Hard late-afternoon sunbeams through lamp smoke.",
  "Very slow push-in. [00:00-00:04] He stops pulling and holds the cloth taut; he slowly turns his head toward screen-left as if a man roars at him across the hall, his grin hardening into a cold sneer. [00:04-00:08] His eyes narrow; the cloth trembles taut in his fists." + SILENT,
  "faint airy hall tone, the creak of stretched cloth")
S("TT-FLD-01", "Kurukshetra: do vishal senaayein aamne-saamne (CE 6.19-20).", "6.20", 8,
  ["Kurukshetra master", "Bhishma ka rath plate"],
  "Extreme wide aerial shot from very high, looking steeply down, 24mm lens, over Kurukshetra at grey dawn: two immeasurable ancient Indian armies of chariots, war elephants, cavalry and infantry fill the whole plain edge to edge and run unbroken to the horizon, divided by one long open strip of red-brown earth. The screen-left army, facing screen-right, is drawn up like a colossal thunderbolt ending in three great pointed prongs; the screen-right army, even larger, faces screen-left in vast dense divisions under many-coloured triangular banners, and at its very front stands one silver chariot under a white parasol. Thin mist in the low ground; the orange rim of the sun rising low behind the screen-right army.",
  "Slow aerial glide forward over the open strip. [00:00-00:04] Mist drifts across the strip and tens of thousands of banners ripple. [00:04-00:07] The sun's rim climbs and long golden rays sweep across both hosts. [00:07-00:08] The camera tips down into a drifting wall of dust that fills the frame.",
  "wind over a wide plain, flapping banners, the deep murmur of a vast host")
S("TT-FLD-02", "Bhishma ka shankh — yuddh ka aarambh (CE 6.23.12-13).", "6.23.12", 8,
  ["Bhishma (yuddh) portrait", "Bhishma ka rath plate", "Teen shankh plate", "Kurukshetra master"],
  "Medium-wide shot, 35mm lens: the grand silver war chariot at the very front of the screen-right army, facing screen-left, yoked abreast to four white horses with white plumes; its charioteer holds the reins in the low front box and behind him, high on the platform under a white parasol, stands the white-bearded grandsire from the attached portrait in white armour and a white turban, holding a large white conch with a copper band to his lips with both hands, his great white bow against the silver rail. A tall pole carries a golden palm-tree emblem with five stars and a long white pennant; behind him the endless host and its banners fill the frame to the horizon. The rising sun directly behind him rims him, the chariot and the horses in gold; his face in soft shadow; dust and thin mist.",
  "Slow crane up. [00:00-00:04] He blows the conch, chest swelling, while the charioteer holds the four white horses as they toss their heads. [00:04-00:08] He lowers the conch and lifts his great white bow high as the palm banner and the white pennant stream in the wind.",
  "wind, snorting horses, creaking chariot wood")
S("TT-FLD-10", "Shankh ka close (CE 6.23.13).", "6.23.13", 6,
  ["Bhishma (yuddh) portrait", "Teen shankh plate", "FLD-02 frame"],
  "Extreme close-up from the side, 100mm lens: the weathered hands and long white beard of the grandsire from the attached portrait as he holds a large white conch with a copper band to his lips, its spiral mouth pointing screen-left; the rising sun directly behind him draws a gold rim along the conch, his knuckles and his beard; the engraved silver chariot rail and white parasol a soft blur behind; fine dust and thin mist hanging in the air.",
  "Static camera held perfectly still. [00:00-00:03] His chest swells and he blows the conch in slow motion, cheeks filling, beard trembling in the blast. [00:03-00:06] The dust hanging before the conch's mouth shivers and blows away in a slow wave across the frame.",
  "a deep breath and wind")
S("TT-FLD-03", "Krishna aur Arjun ke shankh — Panchajanya, Devadatta (CE 6.23.14-15).", "6.23.15", 8,
  ["Krishna portrait", "Arjun (yuddh) portrait", "Arjun ka rath plate", "Teen shankh plate", "Kurukshetra master"],
  "Medium-wide shot, 35mm lens: the golden-brown carved war chariot with its tall pole flying an orange banner with an ape emblem, yoked to four snow-white horses at the front of the screen-left army, facing screen-right. Seated in front, the charioteer from the first attached portrait, natural deep warm dark-brown skin, gold headband with one peacock feather, holds braided white reins in one hand and a milk-white conch with a gold band at his lips; standing behind him the radiant archer prince from the second attached portrait in burnished bronze armour and his tall bronze kirita crown holds a white conch with a silver band at his lips. The rising sun ahead of them lights both faces warm gold and makes the gold rays of the archer's crown blaze like a small sun; the endless host and its banners behind them to the horizon; dust and thin mist.",
  "A slow short arc of about thirty degrees around the front of the chariot from left to right. [00:00-00:04] Both men blow their conchs, chests swelling, while the four white horses toss their heads and stamp. [00:04-00:08] Both lower their conchs and the orange ape banner streams out in the wind.",
  "wind, stamping hooves, creaking wood")
S("TT-FLD-04", "Arjun ke haath se Gandiv chhoot jaata hai (CE 6.23.29-30).", "6.23.29", 6,
  ["Arjun (yuddh) portrait", "Gandiv plate", "Arjun ka rath plate"],
  "Extreme close-up, 100mm lens: the left hand of the archer prince from the attached portrait, an engraved gold armguard on his wrist, loosening on the gold-banded grip of a very tall dark recurve bow with small gold bosses, inside the carved teak rail of the golden-brown chariot; dawn light from screen-right, dust in the air, the orange banner a soft blur behind.",
  "Slow tilt down following the bow. [00:00-00:03] His fingers slowly open and tremble on the grip. [00:03-00:06] The bow slides from his hand in slow motion and falls onto the wooden floorboards of the chariot, bouncing once.",
  "the bow knocking on wooden boards, a heartbeat, soft wind")
S("TT-FLD-05", "Arjun: \"rajya se kya, Govind?\" (CE 6.23.32).", "6.23.32", 12,
  ["Arjun (yuddh) portrait", "Krishna portrait", "Arjun ka rath plate", "FLD-04 frame"],
  "Medium close-up, 50mm lens: the radiant archer prince from the attached portrait in burnished bronze armour and his tall bronze kirita crown sitting sunk on the rear seat of the golden-brown chariot, facing screen-right toward the charioteer, whose saffron-yellow silk shoulder is a soft out-of-focus shape at the right edge of frame; tears in his eyes, his empty hands open on his knees; the orange ape banner above, dawn light from screen-right on his wet eyes making the gold rays of his crown glint even in grief, dust in the air. A real man photographed in true human proportion, two hands with five natural fingers each, real stubble and real metal.",
  "Handheld camera with a subtle natural breathing sway. His chest lifts in a ragged breath and he speaks to the charioteer in a strong clear voice breaking with grief, clear slow Hindi, lips in exact sync: \"राज्य से हमें क्या, गोविंद? भोगों से क्या — जीवन से भी क्या?\" He opens both empty hands on the last words, then his lips close and a tear runs down." + LISTEN,
  "his voice and breath, soft wind, a horse shifting")
S("TT-FLD-07", "Ek prakash Arjun ke chehre par — 'hazaar sooraj' (CE 6.33.12).", "6.33.12", 8,
  ["Arjun (yuddh) portrait", "Arjun ka rath plate", "FLD-05 frame"],
  "Close-up, 85mm lens: the radiant archer prince from the attached portrait in burnished bronze armour standing in his chariot, facing screen-right, his face washed by an intense white-gold light from screen-right, as bright as a thousand suns rising at once, tears on his cheeks, eyes wide with awe, his black hair blowing back from under the tall bronze kirita crown which flares in the light, squinting against the glare; behind him the dawn sky over the plain, warm optical halation blooming across the frame.",
  "Slow push-in. [00:00-00:04] The white-gold light on his face grows brighter and the wind strengthens as his eyes widen and his pupils contract. [00:04-00:07] His lips part in awe and he slowly raises his right hand to shield his eyes. [00:07-00:08] The light blooms across the lens until the whole frame burns white.",
  "a rising roaring wind, his sharp stunned inhale")
S("TT-FLD-08", "Vishwaroop / Kaal roop — aapka locked chitra, roop dheere-dheere bada hota hai (CE 6.33; B90).", "6.33.32", 8,
  ["Aapka FAV_COSMIC (pehla)", "Arjun (yuddh) portrait", "Arjun ka rath plate", "Kurukshetra master"],
  "Keep the first attached favourite image exactly in its composition, light and colours. Extreme wide shot, 24mm lens, low over the dusty plain of Kurukshetra at night: a sky full of stars and galaxies, and high at screen-left a vast black hole ringed by a slowly turning disc of glowing gold light. At screen-right, towering kilometres above real dust and haze, the colossal form of Time made of living white-gold light, as bright as a thousand suns, many crowned faces with calm closed lips, many arms holding golden weapons: a blazing discus, mace, conch, trident, axe, sword, noose and bow; its edges veiled by atmospheric haze and optical overexposure. Below at screen-left the golden-brown chariot with its orange ape banner and four snow-white horses standing still; on it the archer prince from the attached portrait seen from behind, kneeling with joined palms, his bow at his feet; both hosts stand frozen.",
  "Slow tilt up and pull back. The colossal form slowly rises and swells larger and taller, its crowned faces climbing high into the starry sky and its many arms spreading wider until it towers over the whole plain, serene, lips closed, weapons steady; the gold ring around the black hole turns slowly; dust on the plain lifts gently in a slow wind. The kneeling archer, the horses and both armies stay perfectly still. Real optical overexposure and haze, true depth and scale, natural film grain.",
  "one deep low hum that slowly swells, distant high-altitude wind")
S("TT-FLD-09", "Arjun uthta hai, dhanush uthata hai (CE 18.73).", "18.73", 8,
  ["Arjun (yuddh) portrait", "Krishna portrait", "Gandiv plate", "Arjun ka rath plate"],
  "Medium shot, 35mm lens: the radiant archer prince from the attached portrait in burnished bronze armour and his tall bronze kirita crown standing tall in the golden-brown chariot, facing screen-right, lifting a very tall dark recurve bow with small gold bosses in his left hand, his right hand at the quiver on his back, his face resolute; in front of him the charioteer with deep warm dark-brown skin and a peacock-feather headband gathers the white reins. The low sun ahead lights his face, the arrowhead and his crown's gold rays, which blaze like a small sun; a warm gold rim light outlines his hair and shoulders; the endless host and banners behind to the horizon.",
  "The camera rises slowly on a pedestal from his chest to just above his eye line. [00:00-00:04] He draws an arrow, nocks it and pulls the string back to his ear in one strong movement. [00:04-00:08] He releases; the arrow flies out of frame to screen-right while the charioteer snaps the reins.",
  "the creak of a drawn bow, the twang of the string, the whoosh of an arrow, wind")
S("TT-FLD-11", "Doori kaan tak — chhodna (CE 6.43).", "6.43", 6,
  ["Arjun (yuddh) portrait", "Gandiv plate", "FLD-09 frame"],
  "Extreme close-up, 100mm lens: the right hand of the archer prince from the attached portrait in a braided leather finger guard drawing the taut sinew string of a very tall dark recurve bow back to his cheek, facing screen-right, his eye razor sharp beside the string, the grey vulture feathers of one long arrow between his fingers, an engraved gold armguard on the bow arm, sweat pores on his knuckles; dawn light from screen-right, the plain and banners a soft blur behind.",
  "Static camera held perfectly still. [00:00-00:03] The string comes back the last inch in slow motion, the bow creaking, the feathers trembling against his cheek. [00:03-00:05] His fingers open, the string snaps forward and shivers as the arrow leaves frame to screen-right. [00:05-00:06] A flare of dawn light sweeps across the lens and the frame burns white.",
  "a creaking bowstring, a sharp twang, a whoosh")
S("TT-WAR-14", "Aapka teer — Mahendra astra jaisa (B56).", "B56", 5,
  ["Aapka FAV_ARROW (pehla)", "Kurukshetra master"],
  "Keep the first attached favourite image exactly in its composition, light and colours. Low aerial tracking frame, 35mm lens, racing parallel to one long hand-forged ancient Indian iron war arrow streaking from screen-left toward screen-right across the vast dusty Kurukshetra plain: a plain smooth wooden shaft with tight braided cord bindings and grey vulture fletching, its broad iron head heated to blinding incandescent white-gold, carving crisp white supersonic condensation rings and a ripping trail of dark soot smoke through heat-warped air. Below, carved bronze-and-teak war chariots with fluttering triangular banners, armoured elephants and dense hosts stretch to the hazy horizon under a harsh low golden-copper afternoon sun; natural 180-degree motion blur.",
  "The camera races alongside the streaking arrow as it accelerates toward screen-right low over the plain. [00:00-00:02] Heat haze ripples off the incandescent tip, white shock rings burst outward one after another, smoke streams behind the feathers. [00:02-00:05] It climbs and bursts into a radiant fan of thousands of white-gold burning arrows streaking down toward the far ranks, sparks falling with gravity, until blinding sunlight blooms across the lens.",
  "a deep thunderous bowstring twang, a tearing supersonic air-rip, a rising metallic whistle, then a thunderclap")
S("TT-WAR-11", "Haathiyon ka dhaava.", "6.44", 5,
  ["Kurukshetra master"],
  f"Low-angle wide shot, 24mm lens: a line of six colossal armoured war elephants with bronze-capped gold-ringed tusks, hammered gold forehead plates and red-and-gold caparisons hung with bronze bells, charging toward the camera across the dusty plain, two archers in each gilded howdah, the host behind running to the horizon in a huge cloud of dust; {WAR_LIGHT}, the sky steel-grey at the edges.",
  "Slow pull back. [00:00-00:03] The elephants charge forward in slow motion, ears spread, dust bursting under their feet. [00:03-00:05] The lead elephant raises its trunk high as it thunders closer, bells swinging.",
  "thundering footfalls, trumpeting elephants, clanking bells")
S("TT-WAR-13", "Rath ka pahiya.", "6.44", 5,
  ["Kurukshetra master"],
  f"Low ground-level close-up, 24mm lens: a spoked teak chariot wheel with a bronze rim racing past through the dust toward screen-right, horses' hooves blurred at the edge of frame, dust and small stones flying; {WAR_LIGHT}.",
  "Fast pan right following the wheel. [00:00-00:03] The wheel thunders past close to the lens, throwing up dust and stones. [00:03-00:05] The dust cloud swirls in its wake and small stones bounce and settle on the cracked earth.",
  "a rattling wheel, galloping hooves, flying stones")
S("TT-WAR-10", "Do gada takraati hain.", "9.57", 5,
  ["Do gada plate"],
  "Close-up, 50mm lens: two huge iron maces, one with a ribbed round iron head swinging in from screen-left and one with a gold-chased round head swinging in from screen-right, an instant before they meet in the air, the powerful sweat-sheened forearms of two warriors at the edges of frame; dust and harsh light; the background a blur of a dusty field.",
  "Static camera held perfectly still; the maces meet in the centre of frame. [00:00-00:02] The two maces swing toward each other. [00:02-00:05] They collide in slow motion with a burst of bright sparks hanging in the air and a ring of dust blasting outward across the ground; the arms recoil.",
  "two maces whooshing, one huge metallic clang")
S("TT-WAR-09", "Arjun close — Arjun-Karna dwandva shuru (CE 8.67).", "8.67", 5,
  ["Arjun (yuddh) portrait", "Gandiv plate", "Arjun ka rath plate"],
  f"Medium close-up, 50mm lens: the archer prince from the attached portrait in war dress, standing in the golden-brown chariot under the orange ape banner, facing screen-right, drawing a very tall dark recurve bow with small gold bosses to his ear, eyes fixed, jaw set, sweat beads on his temple, the forged iron arrowhead beginning to glow cherry-red to white-gold from heat; {WAR_LIGHT}.",
  "Slow creeping push-in toward his eye along the arrow shaft. [00:00-00:03] He draws the string slowly to his ear, the bow creaking, his eyes narrowing, as the arrowhead brightens toward white-gold, heat shimmer rippling around it. [00:03-00:05] He holds at full draw, utterly still, as white sparks lift off the tip and dust drifts across his face; the wind stalls.",
  "a creaking bow, stalled wind, distant war drums")
S("TT-WAR-08", "Karna close — dwandva (CE 8.67.8-11).", "8.67.8", 5,
  ["Karna (yuddh) portrait", "Karna ka rath plate", "Kurukshetra master"],
  f"Medium close-up, 50mm lens: the tall golden-bronze warrior from the attached portrait in plain bronze-scaled armour standing on his dark bronze-and-gold chariot under a golden elephant-rope banner, facing screen-left, drawing a great bow to his ear, eyes fixed, jaw set, sweat on his cheek, the forged iron arrowhead beginning to glow molten sun-gold; {WAR_LIGHT}.",
  "Slow creeping push-in toward his eye along the arrow shaft. [00:00-00:03] He draws the string slowly to his ear, the bow creaking, as the glow at the arrowhead swells into a molten sun-gold flame. [00:03-00:05] He holds at full draw, utterly still, as golden sparks lift off the tip and dust drifts across his face.",
  "a creaking bow, wind, distant war drums")
S("TT-WAR-15", "Dono astra hawa mein takraate hain (CE 8.67.8-11).", "8.67.8", 6,
  ["Kurukshetra master", "WAR-09 frame", "WAR-08 frame"],
  "Extreme wide shot, 24mm lens, low over the dusty plain of Kurukshetra in warm late-afternoon light: from screen-left a single arrow blazing white-gold like a small sun and from screen-right a single arrow blazing deep molten orange meet in the air at the centre of frame high above the plain; at the meeting point a sphere of blinding white overexposure, a ring of fire and a radial shock wave of dust bursting outward across the ground, sparks falling with gravity; far below, tiny chariots and both hosts under their banners, soldiers bracing and shielding their eyes; real fire, smoke, dust and heat shimmer.",
  "Static camera held still, with a slight shake on the impact. [00:00-00:02] The two blazing arrows streak toward each other from both sides and meet at the centre in a blinding white bloom across the sensor and a ring of fire. [00:02-00:06] Frames later the shock wave rolls outward, lifting a wall of dust and throwing the tiny soldiers back, sparks falling slowly with gravity, the light fading back to golden afternoon.",
  "two rising whistles, a beat of silence, then one deep chest-rattling boom and the rumble of the shock wave")
S("TT-NGT-03", "Dhritarashtra ki aankhein — 'kya kiya, Sanjay?' (CE 6.23.1).", "6.23.1", 8,
  ["Dhritarashtra portrait", "Raat ka kaksh master", "Mitti ka deep plate"],
  "Extreme close-up, 100mm lens: the eyes of the old blind king from the attached portrait, open, pale and clouded, drifting in empty space, deep lines around them, a tiny reflection of a lamp flame in each eye; warm flickering light from one clay lamp at screen-right, the other side of his face in darkness, deep darkness around.",
  "Static camera held perfectly still. [00:00-00:04] The clouded eyes drift slowly while the tiny lamp reflections tremble. [00:04-00:08] A single tear wells up and runs down the lined cheek.",
  "the soft hiss of a lamp flame, his slow breath")
S("TT-GFX-01", "Cards ke peeche ka angaar plate (title, presents, cards).", "-", 8,
  ["-"],
  "Abstract plate: a deep black void with slow molten-gold embers, glittering gold dust and thin smoke drifting upward, faint heat shimmer, and one slow horizontal amber light flare crossing the centre once; the centre of the frame stays open and dark for title lettering added in the edit.",
  "Static camera locked off on a black void. Molten-gold embers, glittering gold dust and thin smoke drift slowly upward with gentle heat shimmer; halfway through, one soft horizontal amber flare crosses the centre once and fades, leaving the centre dark and open.",
  "a soft crackle of fire")

# ---------- trailer-only shots ----------
S("TR-NGT-00", "Andhere mein ek deep jalta hai — trailer ki pehli roshni.", "1.1", 5,
  ["Mitti ka deep plate", "Raat ka kaksh master"],
  "Extreme macro close-up, 100mm lens, in deep darkness: an open hand-shaped clay oil lamp on a carved wooden stand, its cotton wick catching fire from a small ember, the first small flame blooming warm gold, a thin thread of smoke rising, the grain of the wood and the fingerprints in the clay glowing in the new light; everything beyond the lamp falls into deep black.",
  "Static camera. [00:00-00:02] A tiny ember glows at the tip of the wick. [00:02-00:05] The wick catches; a small flame blooms, steadies and throws warm flickering light over the clay and the carved stand.",
  "a soft breath of air, the hiss of a catching wick, a far jackal call in the night")
S("TT-NGT-02", "Andha raja aur Sanjay — kahani yahin se (CE 1.1.95-101).", "1.1.98", 8,
  ["Dhritarashtra portrait", "Sanjay portrait", "Raat ka kaksh master", "Mitti ka deep plate"],
  "Wide shot, 35mm lens, of the dark palace chamber at night: the old blind king from the first attached portrait on a carved wooden seat at screen-left facing screen-right, and the lean bard in a white turban from the second attached portrait on a low stool at screen-right facing him, one small open clay lamp on a carved stand between them throwing huge swaying shadows of both men across the plastered walls; carved window screens open onto the dark night; the two men framed between two dark carved sal-wood pillars in the soft foreground.",
  "Static camera held perfectly still. [00:00-00:04] The lamp flame flickers and the huge shadows sway. [00:04-00:08] The king turns his clouded eyes slightly toward the bard and speaks in a flat dry old voice, clear slow Hindi, lips in exact sync: \"मैं अंधा हूँ, संजय।\" Then his lips close; the bard leans forward with his hands on his knees." + LISTEN,
  "his voice, the hiss of the lamp flame, a distant jackal")
S("TT-RISE-01", "Draupadi ka swayamvar — hazaaron raja (CE 1.176-178).", "1.177", 8,
  ["Swayamvar arena master", "Raja crowd plate", "Swayamvar dhanush plate", "Yantra plate"],
  "Extreme wide shot, 24mm lens, of the vast svayamvara amphitheatre: tiers of tall white pavilions packed with thousands of kings in many-coloured draped silk with gold crowns and armlets, garlands and banners everywhere, and in the sandal-water-sprinkled earth of the centre a huge dark bow resting on a carved stand; high above on two tall carved poles an ornate wooden-and-bronze aerial device with one small round aperture and a small golden target beyond it hangs still; bright noon sun with crisp shadows, coloured silk canopies tinting the faces saffron and crimson.",
  "Slow crane down toward the bow. [00:00-00:04] Banners ripple and the crowd of kings stirs and leans forward. [00:04-00:08] The whole crowd falls still, every face turned toward the bow." + SILENT,
  "banners flapping, wind, a vast crowd's hush")
S("TT-RISE-02", "Brahman vesh mein Arjun dhanush chadhata hai (CE 1.179.15-17).", "1.179.16", 6,
  ["Arjun (brahman) portrait", "Swayamvar dhanush plate", "Swayamvar arena master"],
  "Medium shot, 35mm lens: the young brahmin archer from the attached portrait in a black deerskin, standing in the centre of the svayamvara arena, gripping the huge dark bow upright in his left hand and the twisted sinew string in his right hand at the lower tip, his face calm; behind him out-of-focus tiers of kings in coloured silk under silk canopies; bright noon sun with crisp shadows.",
  "Slow circle from left to right around him. [00:00-00:03] In one swift movement he bends the huge bow and slips the string onto its tip. [00:03-00:06] He takes five arrows in his right hand, nocks one and draws to his ear, aiming high into the sky.",
  "the creak of a bending bow, the snap of a string, wind")
S("TT-RISE-03", "Lakshya-bhed — sone ka lakshya girta hai (CE 1.179.18).", "1.179.18", 5,
  ["Yantra plate"],
  "Low-angle close shot, 50mm lens, looking straight up at the ornate wooden-and-bronze aerial device with one small round aperture high on its carved poles, a small gleaming golden target just beyond the aperture, against a clear plain blue noon sky.",
  "Slow tilt down following the falling target. [00:00-00:02] A swift arrow flashes up through the small round aperture and strikes the golden target. [00:02-00:05] The golden target breaks free and falls through the aperture in slow motion, spinning and glinting in the sun.",
  "the whistle of an arrow, a sharp metallic strike, wind")
S("TT-RISE-04", "Draupadi varmala lekar aage badhti hai (CE 1.179.21).", "1.179.21", 6,
  ["Draupadi (dulhan) portrait", "Swayamvar arena master", "Raja crowd plate"],
  "Medium shot, 50mm lens: the radiant young bride from the attached portrait in red-bordered fine white silk walking across the svayamvara arena toward screen-right, holding a long white flower garland in both hands, a soft smile, fresh white jasmine woven in her knee-length curling hair; out-of-focus tiers of kings behind her; flower petals drifting down through the air; noon sun through a saffron silk canopy falling soft and warm on her face.",
  "Slow tracking shot alongside her. [00:00-00:03] She walks slowly forward toward screen-right as petals drift through the sunlight. [00:03-00:06] She lifts the garland in both hands and her eyes rise to someone ahead.",
  "soft wind, footsteps on earth, a distant crowd murmur")
S("TT-RISE-07", "Indraprastha ki samrajni — Maya sabha (CE 2.3; 2.43).", "2.43", 6,
  ["Draupadi (samrajni) portrait", "Maya sabha master"],
  "Medium shot, 50mm lens: the glamorous empress from the attached portrait in deep crimson-and-gold wild silk with temple jewellery of hammered gold and rubies and a heavy jasmine-woven plait, standing on a floor of rock crystal that shines like still water in the dazzling crystal assembly hall, her reflection beneath her, gem-set gold pillars and hundreds of small brass lamp flames behind her; warm evening lamplight from above and a golden bounce from the crystal floor, her jewels glittering; she faces the camera, turned slightly to screen-left, with a regal half-smile.",
  "A slow short arc of about thirty degrees toward her three-quarter face. [00:00-00:03] She turns her head slowly toward screen-left with a regal half-smile. [00:03-00:06] She lifts her chin and the lamplight glitters on her jewels and in the crystal floor." + SILENT,
  "soft lamp flames, a faint ripple of water, the rustle of heavy silk")
S("TT-EXL-01", "Vanvaas: Pandav aur Draupadi Hastinapur chhodte hain (CE 2.71).", "2.71", 8,
  ["Yudhishthir portrait", "Bhima portrait", "Arjun (sabha) portrait", "Draupadi (ek vastra) portrait", "Dhaumya portrait", "Hastinapur dwar master"],
  "Wide shot, 35mm lens: five exiled brothers and the queen from the attached portraits walking out of the great gold-banded timber gate of Hastinapura onto the dusty royal road toward screen-right, all wrapped in black deerskin: the king with his face covered by a cloth, the giant with his huge arms spread wide, the bearded archer scattering sand from his fist, the twins with dust smeared over their bodies, and the queen with her loose hair falling over her face; ahead of them a brahmin priest holds kusha grass high; weeping citizens line the road; grey overcast morning, soft flat light, colour drained toward ash and earth, fine dust hanging in the air.",
  "Slow crane up and back. [00:00-00:04] The procession walks slowly toward screen-right while citizens along the road weep and stretch out their hands. [00:04-00:07] Dust rises around their feet and the priest lifts the kusha grass high. [00:07-00:08] A gust sweeps grey dust across the lens until it fills the frame." + SILENT,
  "wind, footsteps on a dusty road, distant weeping")
S("TT-EXL-02", "Draupadi ki aankhein — khule baal (CE 2.71).", "2.71", 6,
  ["Draupadi (ek vastra) portrait", "Hastinapur dwar master", "EXL-01 frame"],
  "Close-up, 85mm lens: the queen from the attached portrait walking on a dusty road toward screen-right, her knee-length black curling hair falling loose over her face like a veil, her fierce dark eyes visible through the strands, a black deerskin over her plain cotton garment, dust on her cheekbones; the great timber city gate a soft blur behind; grey overcast morning, soft flat light, colour drained toward ash and earth.",
  "The camera moves slowly backward ahead of her as she walks toward it. [00:00-00:03] The wind stirs the strands of hair across her face. [00:03-00:06] She turns her eyes toward the lens through the hair, unblinking." + SILENT,
  "wind and footsteps on dust")
S("TT-EXL-14", "Duryodhan: \"sui ki nok jitni bhoomi bhi…\" (CE 5.57.18).", "5.57.18", 10,
  ["Duryodhan (raja) portrait", "Hastinapur raj-sabha master"],
  "Medium close-up, 50mm lens, from just below his chin line: the king from the attached portrait seated calmly on a lion-footed golden throne in the great royal assembly hall of Hastinapura, facing screen-left, jewelled hammered-gold diadem, black-and-gold silk, grey threads in his thick moustache, cold calm certain eyes, his right hand raised with thumb and forefinger almost touching; morning light from high arched windows rims his crown and shoulders, warm bounce from the polished floor lights his face from below; out-of-focus gold pillars and courtiers behind.",
  "Static camera from a slight low angle. After a slow breath he speaks to the assembly in a calm, low, cold and absolutely certain voice, clear slow Hindi, lips in exact sync: \"सुई की नोक जितनी भूमि भी… हम पाण्डवों को नहीं देंगे।\" His raised thumb and forefinger close together as he speaks, then his lips close and his eyes hold." + LISTEN,
  "his voice, quiet morning hall air, a faint rustle of silk")
S("TT-WAR-02", "Teeron ka baadal (CE 6.45).", "6.45", 5,
  ["Kurukshetra master"],
  f"Wide shot, 24mm lens: the screen-left army's front line of infantry on the dusty plain raising large round hide-and-bronze shields above their heads as a dark cloud of tens of thousands of arrows with ember-glowing heads arcs down toward them from screen-right, darkening the sun, the shield wall running on to the horizon; {WAR_LIGHT}.",
  "Slow tilt down from the sky to the shield wall. [00:00-00:02] The dark cloud of arrows rushes down from screen-right. [00:02-00:05] The arrows strike the raised shields like hail in showers of sparks and the soldiers brace under them.",
  "a rising whistle of thousands of arrows, then arrows drumming on shields")
S("TT-WAR-01", "Bhishma ka parakram — chandni jaise teer (CE 6.45-46).", "6.45", 5,
  ["Bhishma (yuddh) portrait", "Bhishma ka rath plate", "Kurukshetra master"],
  f"Medium shot, 35mm lens: the white-bearded grandsire from the attached portrait in white armour standing high on his silver chariot under its white parasol, his charioteer driving the four white horses, in the thick of battle, facing screen-left, drawing his great white bow with an arrow whose forged iron head glows silver-white from heat; dust and smoke around him, the golden palm banner above; {WAR_LIGHT}.",
  "Handheld camera with controlled shake that jolts with each release. [00:00-00:03] He looses arrow after arrow in a steady rhythm toward screen-left, each leaving a pale streak of heat shimmer. [00:03-00:05] Streams of silver-white arrows pour from his bow while the charioteer holds the rearing white horses.",
  "rapid bowstring twangs, whooshing arrows, horses, wind")
S("TT-WAR-03", "Chakravyuh — ek chhota sona rath andar ghusta hai (CE 7.33-35).", "7.34", 6,
  ["Kurukshetra master", "Abhimanyu ka rath plate"],
  "Extreme high top-down aerial shot, 24mm lens: a colossal circular battle formation of tens of thousands of chariots, elephants and soldiers arranged in concentric spiralling rings like a great wheel filling the frame on the red-brown plain, endless hosts beyond it to the horizon, drifting dust, and one small gold-plated chariot entering through a narrow gap in the outer ring; harsh midday sun casting short shadows.",
  "Slow descending aerial. [00:00-00:03] The rings of the formation slowly turn like a great wheel. [00:03-00:06] The small gold chariot drives through the gap toward the centre and the ring closes behind it.",
  "a deep rumble of thousands of wheels and hooves, distant war drums")
S("TT-WAR-04", "Abhimanyu — solah saal ka veer (CE 7.35-48).", "7.36", 5,
  ["Abhimanyu portrait", "Abhimanyu ka rath plate", "WAR-03 frame"],
  f"Medium shot, 35mm lens: the sixteen-year-old warrior from the attached portrait in bronze-scaled armour standing on a small gold-plated chariot drawn by four young tawny horses in golden trappings, driving into a wall of enemy chariots and elephants, facing screen-right, drawing his bow with a fearless half-smile, the iron arrowhead glowing gold-red from heat; {WAR_LIGHT}.",
  "Fast tracking shot alongside the chariot. [00:00-00:03] He looses arrows rapidly to the left and right as the chariot charges forward. [00:03-00:05] Enemy warriors fall back before him and the chariot plunges deeper into the dust.",
  "galloping hooves, rattling wheels, bowstrings, clashing bronze")
S("TT-WAR-07", "Doobta sooraj — akela rath (CE 8.67).", "8.67", 6,
  ["Arjun ka rath plate", "Kurukshetra master"],
  "Wide silhouette shot, 50mm lens: a single war chariot with four horses and a streaming ape banner racing along a low ridge toward screen-right against an enormous deep ember-orange setting sun, an archer standing tall in it with a drawn bow, dust trailing behind and glowing red in the low light.",
  "Slow pan right following the chariot. [00:00-00:03] The chariot races across the face of the setting sun. [00:03-00:06] The dust billows behind it, glowing red, and the banner streams out as the chariot shrinks toward the horizon.",
  "galloping hooves, rattling wheels, wind")
S("TT-NGT-04", "Raja toot jaata hai: \"vijay ki aasha na rahi\" (CE 1.1.102 ff).", "1.1.102", 10,
  ["Dhritarashtra portrait", "Raat ka kaksh master", "Mitti ka deep plate"],
  "Close-up, 85mm lens: the old blind king from the attached portrait seated at screen-left of the dark palace chamber at night, facing screen-right, head bowed, his big gaunt hands pressed together before his mouth, clouded eyes open and wet; warm light of one clay lamp from screen-right on one side of his face, the other side in darkness; deep shadows.",
  "Imperceptibly slow dolly creep. His chest shudders in a breath and he speaks to the bard in a deep rasping old voice breaking into a sob, clear slow Hindi, lips in exact sync: \"तभी, संजय… मुझे विजय की आशा न रही।\" His hands drop and his head sinks on the last words, then his lips close and his shoulders shake." + LISTEN,
  "his voice and sob, the hiss of the lamp flame")
S("TR-HOOK-01", "HOOK: Ganga tat par Karna ki prarthana; Kunti uske uttariya ki chhaya mein khadi (CE 5.142-143).", "5.143", 6,
  ["Karna (Ganga tat) portrait", "Kunti portrait", "Ganga tat master"],
  "Wide shot, 35mm lens, at noon on the worn sandstone steps of the Ganga: the tall warrior from the first attached portrait stands waist-deep at the river's edge with his back to the camera, facing the sun with both arms raised in prayer, bare-chested, his sun-bronzed back glistening and scorched by the harsh overhead light, wet hair down his back; on the steps behind him, in the narrow shade cast by his white upper cloth spread on the stone, stands the grey-haired queen mother from the second attached portrait in plain white cotton with a white shawl over her head, hands clasped at her chest, waiting; heat shimmer over the slow green-brown water.",
  "Static camera held still. [00:00-00:03] He finishes his prayer and slowly lowers his arms. [00:03-00:06] Behind him she steps forward one pace and speaks in a trembling low voice of a woman of seventy, clear slow Hindi, lips in exact sync: \"तुम कौन्तेय हो… राधेय नहीं।\" Her lips close; he stands still, his back to her." + LISTEN,
  "her voice, slow river water lapping on stone, harsh noon stillness")
S("TR-HOOK-02", "HOOK: Karna mudta hai — aankhein (CE 5.144.3).", "5.144", 5,
  ["Karna (Ganga tat) portrait", "HOOK-01 frame"],
  "Extreme close-up, 100mm lens: the face of the warrior from the attached portrait as he turns toward the camera, river water running from his wet hair over his sun-bronzed brow, his large wide eyes red-rimmed and utterly still, a bare earlobe with an old healed scar, harsh noon light from above carving his cheekbones, the river a bright blur behind.",
  "Static camera. [00:00-00:02] He turns his head slowly toward the lens. [00:02-00:05] His eyes fill with water while his face stays perfectly still; one drop runs from his hair down his cheek." + SILENT,
  "slow river water, a single breath held")
S("TR-HOOK-03", "HOOK: Karna ka uttar — 'sada paanch hi rahenge' (CE 5.144, condensed T).", "5.144", 10,
  ["Karna (Ganga tat) portrait", "Kunti portrait", "Ganga tat master", "HOOK-02 frame"],
  "Medium two-shot, 50mm lens, on the sandstone steps of the Ganga at noon: at screen-right the tall warrior from the first attached portrait, wet and bare-chested in a white silk lower garment, faces screen-left toward the grey-haired queen mother from the second attached portrait at screen-left in plain white cotton and a white shawl, her hands reaching toward him; his calm proud face wet with river water and tears; harsh overhead sun, heat shimmer over the river behind them.",
  "Imperceptibly slow push-in toward him. He takes a slow breath and speaks to her in a calm, deep, steady voice that trembles only at the end, clear slow Hindi, lips in exact sync: \"सदा पाँच ही रहेंगे, यशस्विनी — अर्जुन के बिना, कर्ण के साथ… या अर्जुन के साथ, मेरे मरने पर।\" Then his lips close and he holds her gaze." + LISTEN,
  "his voice, slow river water, distant river birds")

# ---------- teaser and trailer order ----------
TEASER = [  # (time, src or card, dur, words)
 ("0:00", "LOGO", 2.5, "Studio logo — {STUDIO} (logo aap edit mein doge) · aag ki dheemi whoosh"),
 ("0:02.5", "CARD", 2.0, "KathaDeep Films presents · \"कथादीप फ़िल्म्स प्रस्तुत करते हैं\" (angaar plate GFX-01 par)"),
 ("0:04.5", "BLACK", 0.5, "kaala · paase ki khatak"),
 ("0:05", "TT-HALL-13", 2.0, ""), ("0:07", "TT-HALL-01", 1.5, ""), ("0:08.5", "TT-HALL-12", 1.0, ""),
 ("0:09.5", "TT-HALL-03", 3.4, "YUD_D ON: \"ऐसी पांचाली को दाँव पर लगाकर — मैं खेलता हूँ, सौबल।\""),
 ("0:12.9", "TT-HALL-04", 3.0, "walla: \"धिक्… धिक्…\""),
 ("0:15.9", "TT-HALL-05", 1.6, "SHK_B ON: \"जितम्!\" · music ruk jaata hai"),
 ("0:17.5", "TT-HALL-06", 3.6, "DRP_C ON: \"सभा में उस जुआरी से पूछो — पहले तुमने किसे हारा था —\""),
 ("0:21.1", "TT-HALL-11", 1.5, ""),
 ("0:22.6", "TT-HALL-06", 3.9, "(wahi take) \"…स्वयं को, या मुझे?\""),
 ("0:26.5", "TT-HALL-17", 3.85, "DRP_C ON: \"मैं आज रजस्वला हूँ… एक ही वस्त्र है… मुझे सभा में मत ले जा!\""),
 ("0:30.35", "TT-HALL-10", 1.2, ""),
 ("0:31.55", "TT-HALL-14B", 4.3, "DRP_C ON: \"गोविंद!\" · kapde ki sarsarahat"),
 ("0:35.85", "CARD", 1.5, "\"एक प्रश्न,\""),
 ("0:37.35", "TT-HALL-08", 2.8, "BHM_D ON: \"इस पापी की छाती चीरकर —\""),
 ("0:40.15", "TT-HALL-08B", 1.7, ""),
 ("0:41.85", "TT-HALL-08", 2.9, "\"— मैं इसका रक्त पीऊँगा!\" · chhati par mukka"),
 ("0:44.75", "CARD", 1.2, "\"जिसका उत्तर…\""),
 ("0:45.95", "TT-FLD-01", 1.8, ""), ("0:47.75", "TT-FLD-02", 1.6, "Bhishma ka shankh"), ("0:49.35", "TT-FLD-10", 1.2, ""),
 ("0:50.55", "TT-FLD-03", 1.6, "Panchajanya + Devadatta"),
 ("0:52.15", "CARD", 1.2, "\"…अठारह अक्षौहिणी ने दिया।\""),
 ("0:53.35", "TT-FLD-04", 1.8, "dhadkan, dhanush girta hai"),
 ("0:55.15", "TT-FLD-05", 7.0, "ARJ_H ON: \"राज्य से हमें क्या, गोविंद? भोगों से क्या — जीवन से भी क्या?\""),
 ("1:02.15", "TT-FLD-07", 3.0, "KRISHNA OFF: \"कालोऽस्मि लोकक्षयकृत् प्रवृद्धः।\""),
 ("1:05.15", "TT-FLD-08", 5.0, "KRISHNA OFF: \"मैं काल हूँ — लोकों का नाश करने वाला, बढ़ा हुआ।\""),
 ("1:10.15", "TT-FLD-09", 1.5, ""), ("1:11.65", "TT-FLD-11", 1.6, "twang → safed flash"),
 ("1:13.25", "TT-WAR-14", 1.6, "drum montage shuru"), ("1:14.85", "TT-WAR-11", 0.9, ""), ("1:15.75", "TT-WAR-13", 0.7, ""),
 ("1:16.45", "TT-WAR-10", 1.0, ""), ("1:17.45", "TT-WAR-09", 1.0, "Arjun close"), ("1:18.45", "TT-WAR-08", 1.0, "Karna close"),
 ("1:19.45", "TT-WAR-15", 2.2, "astra takraate hain · boom"),
 ("1:21.65", "BLACK", 0.6, "poora sannata (-22 LUFS dip)"),
 ("1:22.25", "TITLE", 4.0, "\"महाभारत\" — abhi wala gaaya hua title · DHR_C OFF: \"धर्मक्षेत्रे कुरुक्षेत्रे… किमकुर्वत, संजय?\""),
 ("1:26.25", "CARD", 2.7, "\"भाग १ — जल्द\""),
 ("1:28.95", "TT-NGT-03", 2.7, "HOOK: andhe raja ki aankh, ek aansu"),
 ("1:31.65", "DISC", 5.0, "disclaimer card (jaisa hai)"),
]

TRAILER = [
 ("PRE", "0:00", "LOGO", 4.0, "Studio logo — {STUDIO} · gehri drone, aag ki whoosh"),
 ("PRE", "0:04", "CARD", 2.5, "\"कथादीप फ़िल्म्स प्रस्तुत करते हैं\" · KathaDeep Films presents (GFX-01 par)"),
 ("I · cold open (dheema, 15 s)", "0:06.5", "BLACK", 1.0, "deep ki sisakari, door siyaar"),
 ("I · cold open (dheema, 15 s)", "0:07.5", "TR-NGT-00", 2.5, "andhere mein deep jalta hai"),
 ("I · cold open (dheema, 15 s)", "0:10", "TT-NGT-03", 2.5, "andhi aankhein"),
 ("I · cold open (dheema, 15 s)", "0:12.5", "TT-NGT-02", 3.5, "DHR_C: \"मैं अंधा हूँ, संजय।\" (1.1.98)"),
 ("I · cold open (dheema, 15 s)", "0:16", "TT-HALL-13", 1.5, "DHR_C OFF: \"पर मैंने जो-जो सुना — वह सुनो।\" (1.1.101) L-cut"),
 ("I · cold open (dheema, 15 s)", "0:17.5", "TT-HALL-01", 1.5, "paase girte hain = pehla music hit"),
 ("II · duniya ki bhavyata (music uthta hai)", "0:19", "TT-RISE-01", 3.0, "swayamvar — hazaaron raja"),
 ("II · duniya ki bhavyata (music uthta hai)", "0:22", "TT-RISE-02", 1.5, "dhanush chadhta hai"),
 ("II · duniya ki bhavyata (music uthta hai)", "0:23.5", "TT-RISE-03", 2.0, "lakshya bheda — slow motion"),
 ("II · duniya ki bhavyata (music uthta hai)", "0:25.5", "TT-RISE-04", 2.5, "dulhan, varmala"),
 ("II · duniya ki bhavyata (music uthta hai)", "0:28", "TT-RISE-07", 2.5, "Indraprastha ki samrajni"),
 ("II · duniya ki bhavyata (music uthta hai)", "0:30.5", "TT-HALL-12", 2.0, "dyut sabha — vishalta"),
 ("III · ghaav", "0:32.5", "TT-HALL-04", 1.2, "walla \"धिक्… धिक्…\""),
 ("III · ghaav", "0:33.7", "TT-HALL-03", 3.4, "YUD_D: \"ऐसी पांचाली को दाँव पर लगाकर — मैं खेलता हूँ, सौबल।\""),
 ("III · ghaav", "0:37.1", "TT-HALL-05", 1.6, "SHK_B: \"जितम्!\" · music ek dum band"),
 ("III · ghaav", "0:38.7", "TT-HALL-17", 3.85, "DRP_C: \"मैं आज रजस्वला हूँ… एक ही वस्त्र है… मुझे सभा में मत ले जा!\""),
 ("III · ghaav", "0:42.55", "TT-HALL-10", 1.2, ""),
 ("III · ghaav", "0:43.75", "TT-HALL-11", 1.2, ""),
 ("III · ghaav", "0:44.95", "TT-HALL-14B", 3.5, "DRP_C: \"गोविंद!\""),
 ("III · ghaav", "0:48.45", "TT-HALL-08", 5.5, "BHM_D: \"इस पापी की छाती चीरकर — मैं इसका रक्त पीऊँगा!\""),
 ("III · ghaav", "0:53.95", "TT-HALL-08B", 1.2, ""),
 ("IV · mod (vanvaas → yuddh ka faisla)", "0:55.15", "TT-EXL-01", 2.5, "vanvaas"),
 ("IV · mod (vanvaas → yuddh ka faisla)", "0:57.65", "TT-EXL-02", 2.0, "Draupadi ki aankhein"),
 ("IV · mod (vanvaas → yuddh ka faisla)", "0:59.65", "TT-EXL-14", 5.5, "DUR_D: \"सुई की नोक जितनी भूमि भी… हम पाण्डवों को नहीं देंगे।\""),
 ("IV · mod (vanvaas → yuddh ka faisla)", "1:05.15", "CARD", 1.5, "\"अठारह अक्षौहिणी।\" · sub hit"),
 ("V · Kurukshetra", "1:06.65", "TT-FLD-01", 1.8, ""),
 ("V · Kurukshetra", "1:08.45", "TT-FLD-02", 1.4, "Bhishma ka shankh"),
 ("V · Kurukshetra", "1:09.85", "TT-FLD-03", 1.4, "do shankh"),
 ("V · Kurukshetra", "1:11.25", "TT-FLD-04", 1.5, "dhadkan, dhanush girta hai"),
 ("V · Kurukshetra", "1:12.75", "TT-FLD-05", 6.0, "ARJ_H: \"राज्य से हमें क्या, गोविंद? भोगों से क्या — जीवन से भी क्या?\""),
 ("V · Kurukshetra", "1:18.75", "TT-FLD-07", 3.0, "KRISHNA OFF: \"कालोऽस्मि लोकक्षयकृत् प्रवृद्धः।\""),
 ("V · Kurukshetra", "1:21.75", "TT-FLD-08", 4.5, "KRISHNA OFF: \"मैं काल हूँ — लोकों का नाश करने वाला, बढ़ा हुआ।\""),
 ("V · Kurukshetra", "1:26.25", "TT-FLD-09", 1.3, ""),
 ("V · Kurukshetra", "1:27.55", "TT-FLD-11", 1.2, "twang → flash"),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:28.75", "TT-WAR-14", 1.4, "SNJ_B VO shuru: \"काल प्राणियों को पकाता है… काल प्रजाओं का संहार करता है।\" (1.1.188) — poore montage par"),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:30.15", "TT-WAR-02", 1.0, ""),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:31.15", "TT-WAR-01", 1.0, ""),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:32.15", "TT-WAR-11", 0.8, ""),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:32.95", "TT-WAR-03", 1.0, "chakravyuh"),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:33.95", "TT-WAR-04", 0.9, "Abhimanyu"),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:34.85", "TT-WAR-13", 0.6, ""),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:35.45", "TT-WAR-10", 0.8, ""),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:36.25", "TT-WAR-09", 0.8, "Arjun close"),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:37.05", "TT-WAR-08", 0.8, "Karna close"),
 ("VI · yuddh montage (1 s se kam kat, VO upar)", "1:37.85", "TT-WAR-15", 2.0, "astra takraate hain"),
 ("VII · dip aur title", "1:39.85", "TT-WAR-07", 2.5, "doobta sooraj · awaaz neeche (-22 LUFS)"),
 ("VII · dip aur title", "1:42.35", "TT-NGT-04", 4.5, "DHR_C: \"तभी, संजय… मुझे विजय की आशा न रही।\""),
 ("VII · dip aur title", "1:46.85", "BLACK", 0.6, "poora sannata"),
 ("VII · dip aur title", "1:47.45", "TITLE", 4.5, "\"महाभारत\" — abhi wala gaaya hua title, paanch drum hit"),
 ("VIII · HOOK (title ke baad)", "1:51.95", "TR-HOOK-01", 4.0, "KUN_D: \"तुम कौन्तेय हो… राधेय नहीं।\" (5.143)"),
 ("VIII · HOOK (title ke baad)", "1:55.95", "TR-HOOK-02", 2.0, "Karna mudta hai — sannata"),
 ("VIII · HOOK (title ke baad)", "1:57.95", "TR-HOOK-03", 6.5, "KRN_F: \"सदा पाँच ही रहेंगे, यशस्विनी — अर्जुन के बिना, कर्ण के साथ… या अर्जुन के साथ, मेरे मरने पर।\" (5.144, T)"),
 ("VIII · HOOK (title ke baad)", "2:04.45", "BLACK", 1.5, "ek shankh"),
 ("VIII · HOOK (title ke baad)", "2:05.95", "CARD", 2.5, "\"महाभारत · भाग १ · जल्द\""),
 ("END", "2:08.45", "DISC", 5.0, "disclaimer card (jaisa hai)"),
]
