# Series 1A · the series bible

What is only in the series, not in the films. Everything else comes from `04_Production` (looks, places, voices) and `07_Continuity_Bible`. The rule is the same: CE first; **[DESIGN]** where the CE is silent; once fixed, always the same.

## 1. The rules of the series

1. **The CE sets the length.** Spoken words at 138 a minute, plus the time the pictures need. Nobody stretches an episode to a round number, and nobody cuts a verse.
2. **Every verse is used.** Heard or seen. `tools/build_series.py` counts them.
3. **Only CE lines are spoken.** Star passages and appendix passages are listed in section 6 of each episode, not used.
4. **The order is the CE's.** The episodes follow the Ādi and the Sabhā from the front to the back.
5. **What the film has shown is shown again with the same shot.** What a later film will show appears here only as a leather shadow, without a face.
6. **The frame.** Sauti tells at Naimiṣa; inside his telling Vaiśaṃpāyana tells at the snake sacrifice; inside that the characters tell each other. Each level has its own light: Naimiṣa green and gold daylight, the sacrifice red and smoky, the told tale in its own world. [DESIGN]
7. **Two picture styles for told tales:** `STY_INLAY` (shadow puppets) for a list, a glimpse or something from a later film; full live action for a tale that has its own scenes.

## 2. New characters and looks

| LOOK | CHAR | LOOK NAME | AGE | LOOK DNA | IN |
|---|---|---|---|---|---|
| SUT_A | CH_SAUTI | Ugraśravas, Lomaharṣaṇa's son, the Sūta | ~55 | lotus-shaped bright eyes (1.1.7), short grey beard, white cotton lower garment and a travel-stained ochre upper cloth, a small cloth bag, dusty feet, folded hands [all but the eyes DESIGN] | S01–S07 |
| JAN_B | CH_JANAMEJAYA | The king, before the sacrifice | ~24 | the same face as the film's JAN_A; gold diadem, red-bordered white silk, bow at his back when he hunts [DESIGN] | S02, S06, S07 |
| STS_A | CH_SHRUTASHRAVAS | The ṛṣi Śrutaśravas (1.3.12) | ~70 | white matted hair, bark cloth, calm narrow face [DESIGN] | S02 |
| SMS_A | CH_SOMASHRAVAS | His son Somaśravas, born of a she-serpent (1.3.15) | ~25 | very still, almost unblinking pale eyes, smooth dark skin, bark cloth [DESIGN] | S02 |
| AYD_A | CH_AYODA | Āyoda Dhaumya, the teacher (1.3.19) | ~65 | thin, sharp-eyed, grey beard, a staff; when he smiles, teeth of black iron (1.3.75) | S02 |
| ARN_A | CH_ARUNI | Āruṇi of Pañcāla, later Uddālaka (1.3.20, 29) | ~16 | lean, earnest, antelope skin, mud to the shoulders [DESIGN] | S02 |
| UPM_A | CH_UPAMANYU | Upamanyu; "very fat" (1.3.35) | ~14 | round face and belly, laughing eyes, antelope skin; thin and blind only in 1.3.50–75 | S02 |
| VED_A | CH_VEDA | The pupil Veda (1.3.79) | ~17 → 30 | broad shoulders, silent, "like an ox in the yoke" (1.3.81) | S02 |
| VED_B | CH_VEDA | The teacher Veda (1.3.83) | ~50 | the same broad shoulders, kind tired eyes, greying beard, white cotton [DESIGN] | S02 |
| VDW_A | CH_VEDA_WIFE | Veda's wife (1.3.98) | ~40 | proud, quick, white cotton with a red border; ears bare until the last scene [DESIGN] | S02 |
| UTT_A | CH_UTTANKA | Uttaṅka, Veda's pupil | ~22 | upright, tense, thin beard, white cotton and antelope skin, a small bundle [DESIGN] | S02, S06 |
| PSY_A | CH_PAUSHYA | King Pauṣya (1.3.85) | ~45 | heavy, courteous, gold armlets, cream silk [DESIGN] | S02 |
| PSW_A | CH_PAUSHYA_QUEEN | His queen, whom the impure cannot see (1.3.112) | ~35 | still, clear face, deep green silk, two heavy round gold earrings [DESIGN; the earrings are CE, their form is not] | S02 |
| TAK_A | CH_TAKSHAKA | Takṣaka as a naked mendicant, "now seen, now unseen" (1.3.136) | — | only a tall shape in heat-haze and dust; no detail is ever visible | S02 |
| TAK_B | CH_TAKSHAKA | Takṣaka, king of the nāgas | ageless | a huge copper-red serpent whose upper body can be a man's: hooded crown, gold-flecked eyes like the film's Aśvasena, his son [DESIGN] | S02, S06, S07 |
| IND_D | CH_INDRA | Indra unnamed: the man on the bull; the fair man (1.3.101, 148) | ageless | the film's Indra, IND_B, without diadem or vajra; two black garments (1.3.152); on the bull a giant | S02 |

## 3. New places

| LOC | WHAT | LOOK | IN |
|---|---|---|---|
| LOC_NAIMISHA | The Naimiṣa forest; Śaunaka's twelve-year sattra (1.1.1–2) | a clearing under old trees by a slow river [DESIGN], leaf huts, one great brick altar with a steady fire, grass seats in a ring, deer at the edge; daylight green and gold | S01–S07 |
| LOC_AYODA_GURUKULA | Āyoda Dhaumya's school (1.3.19) | leaf huts at the edge of rice fields with earth dykes, a cattle pen, scrub forest with arka bushes and an old stone-less well [DESIGN] | S02 |
| LOC_VEDA_HOUSE | Veda's house (1.3.83) | a brāhmaṇa's mud-walled house round a swept courtyard, one lamp niche, a plain clay altar [DESIGN] | S02 |
| LOC_PAUSHYA_PALACE | King Pauṣya's palace (1.3.106) | a small painted timber palace, an audience porch, inner rooms with silk and lamps [DESIGN] | S02 |
| LOC_TAKSHAKA_WORLD | The nāga world under the hole (1.3.138) | black wet stone, green light without a source, coils that turn out to be pillars; the loom and the wheel stand in the only white light [DESIGN] | S02 |

## 4. New extras and creatures

| ID | WHAT | IN |
|---|---|---|
| X_JANAMEJAYA_BROTHERS | Śrutasena, Ugrasena, Bhīmasena (1.3.1): three young men in the consecrated dress of the sacrifice | S02 |
| CR_SARAMA | Saramā, the dog of the gods (1.3.9): a tall white-grey hound with human anger in her eyes; she speaks | S02 |
| CR_SARAMEYA | Her son (1.3.2): a half-grown brown pup, a white blaze; he speaks | S02 |
| CR_BULL_AIRAVATA | The bull "beyond measure" (1.3.101), Airāvata king of the nāgas (1.3.174): white, mountain-high, horns like a gateway | S02 |
| X_WEAVERS | Two women at the loom, Dhātṛ and Vidhātṛ (1.3.147, 172): one in black, one in white, faces always bent | S02 |
| X_SIX_BOYS | Six boys turning the wheel, the six seasons (1.3.148, 173): each in the colour of one season [DESIGN] | S02 |
| CR_HORSE_AGNI | The horse that is Agni (1.3.170, 173): huge, smoke-dark, embers under the skin | S02 |

## 5. The episodes

Built from `src/` by `tools/build_series.py`. The verse range is every verse of the episode's cards.

| Ep | Title | CE | Length |
|---|---|---|---|
| S01 | नैमिष | 1.1–1.2 | 38:45 |
| S02 | उत्तंक | 1.3 | 27:50 |
