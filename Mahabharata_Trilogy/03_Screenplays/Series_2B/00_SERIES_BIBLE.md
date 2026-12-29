# Series 2B · the series bible

What is only in the 2B series (S44–S49), not in the films. Everything else comes from `04_Production` (looks, places, voices) and `07_Continuity_Bible`. A look, place or extra already fixed for an earlier series is in `../Series_1A/`, `../Series_1B/` or `../Series_2A/00_SERIES_BIBLE.md` and is used again as it is. The rule is the same: CE first; **[DESIGN]** where the CE is silent; once fixed, always the same.

## 1. The rules of the series

The seven rules of the 1A series bible hold (the CE sets the length; every verse is heard or seen; only CE lines are spoken; the CE's order; a finished film shot is shown again as the same shot; the frame has its own light; two picture styles), and the four of 2A. For 2B, four more:

1. **A tale told in the middle of a battle is a breath.** In the Droṇa Parva a tale comes when something has just happened that nobody can bear: the news of Droṇa's death, a weapon caught on a chest, a son and a teacher killed in one day. The episode begins with that minute, and ends in the same minute. [DESIGN]
2. **Short verses, short episodes.** The CE gives these tales 14, 19 and 28 verses. They stay short: a tale of nineteen verses is not made into an hour.
3. **The god is not described by us.** S48 and S49 say what the CE says of Mahādeva: many forms, a few of them terrible, one of them a child on a lap. The words about the *liṅga* (7.172.86–90; 7.173.83–94) are heard, with dignity, and never made into a picture; his companions (7.173.12–13) are never a joke.
4. **Build:** `python3 -I ../Series_1A/tools/build_series.py --series 2B [S44 …]`. The hand-written sources are in `src/`; never edit the built files.

## 2. New characters and looks

Ages are for people whose age the story needs. Gods and seers are "ageless".

| LOOK | CHAR | LOOK NAME | AGE | LOOK DNA | IN |
|---|---|---|---|---|---|
| KRS_Y | CH_KRISHNA | The boy among the cowherds (7.10.2–4) | ~7 | bare dusty feet, dark skin, a short yellow cloth wound tight, black curls from behind with dry grass in them; small hands that are not in a hurry. The face is never shown: the man who tells this has never seen it. No flute, no crown, no peacock feather [DESIGN] | S44 |
| MHI_B | CH_PRITHVI | The Earth as a young mother (7.28.27–32) | ageless | the face of MHI_A before the load: wheat-brown skin, green silk, whole feet, a small clay bell at the ankle; a child in the bend of her arm; the walk of one on whom everyone stands [DESIGN] | S45 |
| NRK_A | CH_NARAKA | Naraka, a child (7.28.28–31) | 3, then 5, 10, 15 | wheat-brown, round-faced, always a smear of dry earth somewhere; laughs when he falls, because it never hurts [DESIGN] | S45 |
| NRK_B | CH_NARAKA | Naraka, whom none could bend (7.28.32, 35; 5.47.74) | ~35 | very big, handsome and bored; dark bronze skin, heavy gold flowers at neck and arms; the same surprised eyes as the child. No horns, no fangs [DESIGN] | S45 |
| AGV_A | CH_AGNIVESHYA | Agniveśya, the teacher of Droṇa (7.69.66–67; 1.121.6; 1.122.24) | ~65 | a brāhmaṇa of the forest, smoke-dark hands with short hard nails, grey matted hair, one patched bark cloth; careful with everything he touches, as if it might wake [DESIGN] | S46 |
| SNI_A | CH_SHINI | Śini, grandfather of Sātyaki (7.119.8–14) | ~38 | broad as a door, a merry sunburnt face, a nose once broken; short beard, plain brown cotton, hard dusty feet like the roots of a tree; no crown, no umbrella over his car [DESIGN] | S47 |
| SMD_Y | CH_SOMADATTA | Somadatta at the svayaṃvara (7.119.11–18) | appears 50 | the face of SMD_A twenty-five years younger to the eye: iron-dark beard, straight back, white-and-maroon silk, a thin gold circlet; the man who has never been touched by anyone's foot. In the forest: beard to the waist, bark cloth [DESIGN] | S47 |
| VSD_Y | CH_VASUDEVA | Vasudeva before his wedding (7.119.7, 10) | ~18 | the kind slow look of VSD_B on a thin boy; ears that go red; white cotton, a horse's reins in his hands [DESIGN] | S47 |
| DVI_A | CH_DEVAKI | Devakī at her svayaṃvara (7.119.9–11) | ~18 | dark, still, long-lidded eyes that will be seen again in KRS_A; cream silk with a deep red border, a garland of white flowers; she looks at things until she has understood them [DESIGN] | S47 |
| DEK_A | CH_DEVAKA | Devaka, her father (7.119.9) | ~50 | a mild king, grey at the temples, sandal paste, a cream shawl; one hand always near his daughter's elbow [DESIGN] | S47 |
| ASW_P | CH_ASHVATTHAMA | In an earlier birth (7.172.82–85) | ~14 | the eyes of ASW_A in a thin boy of the river bank; one cotton cloth, wet clay to the elbows, a bare forehead without a jewel [DESIGN] | S48 |
| PUH_A | CH_PUSHAN | Pūṣan at the sacrifice (7.173.48) | ageless, looks ~70 | round and kind, white eyebrows, a gold thread, crumbs on his chest; good strong teeth until the scene [DESIGN] | S49 |

## 3. New places

| ID | NAME | WHAT | IN |
|---|---|---|---|
| LOC_VRAJA_VANA | The Yamunā woods where the cowherds live (7.10.2–4) | dusk; grass higher than a man, hoof-dust, hundreds of cows close together, bells; the river heard and not seen. Known by sound, smell and touch only: there is no wide view of it [DESIGN] | S44 |
| LOC_BHUMI_ANGAN | The yard where the Earth's son grows up (7.28.32) | a floor of smoothed clay, no wall round it, only the horizon; the ground gives way under him like dough [DESIGN] | S45 |
| LOC_AGNIVESHYA_ASHRAMA | Agniveśya's hermitage (1.122.24–26; 7.69.66) | one hut black with smoke, a fire that is never let out, bows hung in a tree; the place where the poor boy Droṇa learned [DESIGN] | S46 |
| LOC_DEVAKA_NAGARA | The svayaṃvara ground of Devaka's city (7.119.9–14) | a round field of washed sand among hundreds of coloured umbrellas; a low platform; one wooden peg in the middle, for a sundial [DESIGN] | S47 |
| LOC_SOMADATTA_VANA | The forest of Somadatta's penance (7.119.15–18) | one flat stone under an old tree, all the seasons over it; crickets [DESIGN] | S47 |
| LOC_SOMADATTA_GRIHA | Somadatta's house among the Kurus (7.119.19; 7.61.9) | a wide court full of sacrificial posts, more of them every year; a birth room with a small window to the east [DESIGN] | S47 |
| LOC_MAINAKA | The top of Mount Maināka, north of Kailāsa (7.172.52; 6.7.40) | one bare white summit above all others; wind, frost, stars that draw lines; later the same place with two seats in the snow, near as in a courtyard; and at dusk a fig tree hanging from the sky [DESIGN] | S48 |
| LOC_NADI_KUTI | A hut on a river bank in another birth (7.172.83–85) | reeds, wet clay, one oil lamp; a figure as high as a boy [DESIGN] | S48 |
| LOC_DEVA_YAJNA | The gods' place of sacrifice (7.173.42–51) | golden bricks, a long row of seats with a leaf plate before each, all but the last; a roof that can be leapt through; later no light at all [DESIGN] | S49 |
| LOC_TRIPURA | The three cities in the sky (7.173.52–58) | iron, silver, gold: three turning wheels at three heights above the clouds; below them one bare hill with a man who does not move [DESIGN] | S49 |
| LOC_VIRASTHANA | The burning-ground of the plain, "the place of heroes" (7.173.76) | hundreds of pyres to the horizon, a burnt trunk among them, a thatched shed for the dying at its edge; no moon [DESIGN] | S49 |

## 4. New extras, creatures and props

| ID | WHAT | IN |
|---|---|---|
| CR_HAYARAJA | The horse king of the Yamunā woods (7.10.3): never whole; two nostrils with steam, a wet mane, one hoof that fills the frame [DESIGN] | S44 |
| CR_VRISHA_DANAVA | The dānava in a bull's shape (7.10.4): two horns as wide as a cart above a herd of cows, a shoulder, four hooves [DESIGN] | S44 |
| X_SUPARNA | The two birds of the mind (7.172.70): side by side on the lowest branch of the hanging fig tree, one dark, one bright, as big as cranes, long quiet necks; they do not eat; one calls and the other answers [DESIGN] | S48 |
| CR_YAJNA_MRIGA | The sacrifice as it runs (7.173.43; as a deer, 10.18.13–14): a deer made of flame, an arrow in its breast; it leaps over the gods and through the stars, comes back limping, and lies down as fire | S49 |
| CR_VRISHABHA | The oldest and whitest ox of the carts (for 7.173.30–31): when it stands the camp looks small; a flame upright in its eye [DESIGN] | S49 |
| X_TRIPURA_LORDS | Tārakākṣa, Kamalākṣa, Vidyunmālin (7.173.53): three brothers of one face in iron, silver and gold, each on his own highest tower; they wave to one another [DESIGN] | S49 |
| X_SHIBIR_JAN | The people of the camp nobody looks at (for 7.173.12–28): a dwarf who counts horseshoes, a big-eared water-carrier, a woman with a turned foot and the bandages, a shaven lean old man who carries the hurt over a stream, a lamplighter in a turban, a walking stack of branches, a groom's boy of nine without one tooth; always with dignity [DESIGN] | S49 |

**The chest of a hundred sons [DESIGN], S44:** a long wooden chest, its rim worn low by small hands. In it the toys of a hundred boys; under each toy a mark cut with a knife, which the blind king reads with his thumb: horse with a bitten ear, clay bull, five painted demons, gilt crown, bowl, chariot with two wooden kings in the yoke, a wrestler that comes apart, a spinning top, a hollow ball on a thread, a bag of river pebbles, a shell, soldiers, a plough, a wooden charioteer; a dry flower put there by the one sister; a sword folded from one blade of grass, without a mark. It may be seen again, closed, in Film 3B.

## 5. The episodes

Built from `src/` by `tools/build_series.py --series 2B`. The verse range is every verse of the episode's cards.

| Ep | Title | CE | Length |
|---|---|---|---|
| S44 | सौ खिलौने | 7.10 | 39:25 |
| S45 | पृथ्वी का बेटा | 7.28.22–35 | 17:35 |
| S46 | पाँच हाथ | 7.69.49–67 | 19:10 |
| S47 | जीवित रहो | 7.119 | 24:05 |
| S48 | पीपल के दो पंछी | 7.172.51–90 | 31:30 |
| S49 | आगे चलने वाला | 7.57.48–59; 7.173 | 55:40 |

The card ranges are in `06_Story_Design_P05-18/STORY_DESIGN_2B_Drona.md`, series table.
