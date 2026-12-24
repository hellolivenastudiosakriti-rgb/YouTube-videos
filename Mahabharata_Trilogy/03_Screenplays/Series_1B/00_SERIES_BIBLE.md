# Series 1B · the series bible

What is only in the 1B series (S16–S31), not in the films. Everything else comes from `04_Production` (looks, places, voices) and `07_Continuity_Bible`. A look, place or extra already fixed for the 1A series is in `../Series_1A/00_SERIES_BIBLE.md` and is used again as it is. The rule is the same: CE first; **[DESIGN]** where the CE is silent; once fixed, always the same.

## 1. The rules of the series

The seven rules of the 1A series bible hold (the CE sets the length; every verse is heard or seen; only CE lines are spoken; the CE's order; a finished film shot is shown again as the same shot; the frame has its own light; two picture styles). For 1B, three more:

1. **The frame is the forest.** In the Vana most tales are told to the five brothers and Draupadī by someone who sits in front of them: Kṛṣṇa, Bṛhadaśva, Lomaśa, Mārkaṇḍeya. The listener's face matters as much as the tale, because every tale is told for a reason. The frame is lit as in the film scene it belongs to. [DESIGN]
2. **A film mirror is not repeated as new.** Where Film 1B shows a glimpse of the tale (B05, B10, B11, B18, B21), the episode uses the same faces, the same places and, for the same verse, the same Hindi.
3. **Build:** `python3 -I ../Series_1A/tools/build_series.py --series 1B [S16 …]`. The hand-written sources are in `src/`; never edit the built files.

## 2. New characters and looks

Year 41 is the year of the Rājasūya and the dice (`07_Continuity_Bible/00_STORY_YEARS.md`).

| LOOK | CHAR | LOOK NAME | AGE | LOOK DNA | IN |
|---|---|---|---|---|---|
| PDY_B | CH_PRADYUMNA | On the makara chariot, year 41 | ~22 | the face of PDY_A six years younger: tall and dark like his father, long eyes, a quick proud smile; gold mail over yellow silk, a quiver, a sword, finger-guards of iguana skin (3.18.1–3); after 3.18.21 a white bandage at the collarbone [DESIGN] | S16 |
| SMB_C | CH_SAMBA | Before Dvārakā, year 41 | ~21 | the face of SMB_B six years younger: thickset, long stout arms (3.120.13), short curls, blue-and-yellow silk under mail, a bow and a mace (3.17.11, 19) | S16 |
| CDS_A | CH_CHARUDESHNA | Rukmiṇī's younger son in our count | ~20 | lean, quiet, his mother's light skin [DESIGN]; mail, a bow; he calls out to his enemy before he shoots, even in anger (3.17.25–26) | S16 |
| DKI_A | CH_DARUKI | Dāruka's son, the trained charioteer (3.19.3; 3.20.6) | ~22 | his father's square face; Yādava charioteer's short cotton tunic, leather wrist-guards, a goad; eyes always on the horses [DESIGN] | S16 |
| UGS_A | CH_UGRASENA | King Āhuka, who is Ugrasena (3.16.12, 23; 5.126.38) | ~80 | a thin old king, white beard, a plain gold band, sea-green shawl [DESIGN] | S16 |
| UDV_A | CH_UDDHAVA | Uddhava "of great mind" (2.46.11) | ~45 | clean-shaven, ink on his fingers, white cotton, a palm-leaf roll at his belt [DESIGN] | S16 |
| GDD_A | CH_GADA | Gada, Kṛṣṇa's younger brother (*gadāgraja*, 3.19.17) | ~36 | broad, smiling, sleeves tied up, grease on his forearms from the engines [DESIGN] | S16 |
| KTV_C | CH_KRITAVARMAN | Hṛdika's son, year 41 | ~38 | the face of KTV_A thirteen years younger; Bhoja mail | S16 |
| VSD_B | CH_VASUDEVA | The real Vasudeva, Ānakadundubhi (3.21.7) | ~65 | the same face as the falling VSD_A, but whole: turban tied with care, white shawl, a slow kind look [DESIGN] | S16 |
| KSV_A | CH_KSHEMAVRIDDHI | Śālva's minister and commander (3.17.11) | ~50 | heavy bronze mail, a grey beard in two points, a face that does not move (3.17.13) [DESIGN] | S16 |
| VGV_A | CH_VEGAVAT | The daitya Vegavat (3.17.17) | — | very tall, runs bent forward like a wind-pressed tree; dark skin, copper bands; no horns, no fangs [DESIGN] | S16 |
| VVN_A | CH_VIVINDHYA | The dānava Vivindhya (3.17.22) | — | a mountain of a man, a bow as tall as a door; no horns, no fangs [DESIGN] | S16 |

## 3. New places

| LOC | WHAT | LOOK | IN |
|---|---|---|---|
| LOC_DVARAKA_PLAIN | The level ground before Dvārakā, with plenty of water (3.17.2) | green coastal grass, wells and fire-pits dug for a krośa round (3.16.16), Śālva's camp with six roads and nine slopes (3.17.4); the burning-ground, the shrines, the ant-hills and the sacred trees left free (3.17.3) | S16 |
| LOC_MARTTIKAVATA | Mārttikāvata, Śālva's town (3.15.16; 3.21.14) | red-earth walls on a dry plain; outside it a great round print of yellow grass, where Saubha used to rest [DESIGN]. The same town as Citraratha's in S21 (3.116.6) | S16, S21 |
| LOC_SAUBHA_SEA | The ocean's womb and navel (3.21.16) | a whirl in deep blue water, Saubha still in the air above it, a krośa off (3.21.25); a long beach where Kṛṣṇa's chariot and army stand | S16 |
| LOC_PRAGJYOTISHA_SKY | The sky of Prāgjyotiṣa, where Saubha shows itself again (3.23.9) | low hills, a wide brown river mouth, storm-light; Saubha hangs lower than before; it comes down at the water's edge [DESIGN; "in the ocean's womb", 7.10.14] | S16 |

## 4. New extras and creatures

| ID | WHAT | IN |
|---|---|---|
| X_FALSE_MESSENGER | A man of Dvārakā, Āhuka's servant to all eyes (3.22.10–11): dust-grey, his voice stuck in his throat; one wrong thing about him: he casts no shadow, and nobody notices [DESIGN] | S16 |
| X_SAUBHA_HOST | Śālva's men and dānavas (3.17.5–6; 3.21.21–29): well fed, many-coloured mail and banners; among them tall quiet dānavas, without horns or fangs [DESIGN] | S16 |
| X_SAUBHA_WOMEN | The women who run from the burning city (3.23.39): seen from behind and from far, children in their arms | S16 |
| X_ANARTA_PLAYERS | The players, dancers and singers of Ānarta, sent outside the city (3.16.14) | S16 |
| CR_MAKARA_BANNER | Pradyumna's banner (3.18.2, 7): a sea-beast with open jaws on a golden pole | S16 |
| CR_VANARA_DANAVA | The dānava in the shape of a monkey who rains rocks (3.23.10): huge, against the sun, the face in shadow. The CE names him later: Dvivida, king of vānaras, at Saubha's gate (5.128.41) | S16 |

## 5. The episodes

Built from `src/` by `tools/build_series.py --series 1B`. The verse range is every verse of the episode's cards.

| Ep | Title | CE | Length |
|---|---|---|---|
| S16 | सौभ | 3.15–3.23.41 | 49:15 |

To come, in this order: S17 Nala; S18 Pulastya's tīrthas; S19 Agastya to Bhagīratha; S20 Ṛśyaśṛṅga; S21 Paraśurāma; S22 Cyavana; S23 Māndhātṛ, Somaka, the hawk and the dove; S24 Aṣṭāvakra; S25 Yavakrīta; S26 and S27 Mārkaṇḍeya; S28 Skanda; S29 Mudgala; S30 Rāma; S31 Sāvitrī. The card ranges are in `06_Story_Design_P01-04/STORY_DESIGN_1B_Vana_Virata.md`, section 6.
