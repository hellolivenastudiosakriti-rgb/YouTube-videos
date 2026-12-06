# PHASE1_OWNER_FACES: the owner's own faces for ten looks
id: HT1-PHASE1-OWNER-FACES · version: 1.5 · date: 2026-12-06 · status: READY

The owner's order (5 Dec, night; B27): some characters keep the faces the owner made earlier on the laptop. Their reference pictures are made again with the kit's realistic prompts, with the owner's photo attached as the face reference. The rest of Phase 1 does not change.

**6 Dec (the owner's storyboard notes; B53, B54):** Draupadī's face and skin now come from the owner's new image (photo 11), refined; photo 8 is retired. Arjuna gets a new design from the CE with no photo; photo 5 is no longer used. The owner may favourite a new Arjuna image in Flow at any time: the Brain then writes a verdict line for it.

## What comes from where
- **From the owner's photo:** the face, skin tone, build, hair and beard, and the signature things it shows: Bhīma's red band, Śakuni's turban, Karṇa's golden scale armour and sun mark, Bhīṣma's war dress, Sañjaya's small gold hoop earrings.
- **From the kit's prompt:** the reference format (waist-up, plain grey background, even light), photo-real skin and cloth, the age of each look, and the CE must-haves.
- **Kit choices kept over the photo.** The owner may switch any of them; the Brain then writes a new verdict line.
  - DRP_C keeps one plain unbleached cotton garment over both shoulders and no ornaments (CE 2.60: a single garment). The red saree of photo 11 (and the maroon one of photo 8) is not used. Her hair is blue-black, long and curling (CE 1.155.42).
  - DRP_B keeps the heavy braid with jasmine (the empress, before the dice). Her hair is loose only from the dice hall on.
  - KRN_C is aged to about 45, because Karṇa is older than Yudhiṣṭhira (36). The photo looks about 28.
  - BHS_C (court) is bareheaded with a white topknot and no armour. The photo shows his war look (BHS_D).
  - SNJ_B keeps the white turban with a small gold jewel and the white tunic with the orange-and-gold sash, because the shot prompts name him by the turban (TT-NGT-06). The photo's ash mark, bead necklaces, armband and red-bordered cloth are not used.
- **Canon flag C3** (`CANON_POLICY.md` §5): the CE calls Arjuna śyāma (dark). The new ARJ_D (B54) is a warm medium-brown; the owner may ask for darker. The kit's Yudhiṣṭhira is golden-fair, and the owner's photo is darker. The owner's faces win.
- **Canon flag C4** (B53): the CE calls Draupadī śyāmā and names her Kṛṣṇā for her dark colour (1.155.42, 1.155.50). The owner wants her not too dark (6 Dec): her skin is warm golden-brown, as in photo 11. The owner's choice wins.

## The photos
| # | owner's file | saved as | used for | status |
|---|---|---|---|---|
| 1 | 223920 | `BHM_D.png` | Bhīma | ready |
| 2 | 223919 | `YUD_D.png` | Yudhiṣṭhira (also the face of YUD_E) | ready |
| 3 | 223914 | `DRP_B.png` | Draupadī as empress: the dress only; her face comes from the LOCKED DRP_C (6 Dec) | ready |
| 4 | 223913 | `KRN_C.png` | Karṇa (also the face of KRN_E) | ready |
| 5 | 223912 | `ARJ_D.png` | (6 Dec: no longer used; the new ARJ_D is a CE design, B54) | not used |
| 6 | 223911 | `SNJ_B.png` | Sañjaya (the owner's word, 5 Dec; the Brain had guessed Droṇa) | ready |
| 7 | 223910 | `SHK_B.png` | Śakuni | ready |
| 8 | 223921 | `DRP_C.png` | (6 Dec: retired; photo 11 takes its place, B53) | not used |
| 9 | 223923 | `BHS_D.png` | Bhīṣma: the face for BHS_C and the look for BHS_D | ready |
| 10 | 223924 | (not used) | The owner, 5 Dec: Arjuna's war look (ARJ_H), like every age look, is made from the LOCKED ARJ_D portrait with the kit prompt (B34) | not used |
| 11 | the owner's Flow favourite of 29 Nov, 01:31 PM (in the same Flow project) | `DRP_C_2.png` | Draupadī: the face and skin of every Draupadī look (6 Dec, B53) | ready |

## DIRECTOR: once
1. The owner has uploaded the photos to the Flow project "HT1 references" (5 Dec, night). In the owner-face rounds, attach them from there, matched by name or number to the table. Also save a copy of each in `media\owner_refs\` under its "saved as" name, for the record: download it from Flow, or copy the original if it is on the laptop. They never go into the repo, and are never edited, cropped or upscaled. If you cannot tell which photo is which character: STOP and ask the owner.
   - These photos are face references only: never use one for a frame or a clip. A Flow Character named by an asset id (for example BHM_D) holds only that look's LOCKED portrait (`PHASE1_REFERENCES.md` step 7). If a photo was saved as a Flow Character, rename it OWNER_<asset id>, for example OWNER_BHM_D.
2. Run `git restore .`, then `git pull --ff-only`. `tools\review_pack.py` must show version 1.2 or later.
3. Apply the five ready files:
   - `python tools\review_pack.py apply B01 PHASE1_VERDICTS\OF_B01.txt`
   - `python tools\review_pack.py apply B02 PHASE1_VERDICTS\OF_B02.txt`
   - `python tools\review_pack.py apply B02 PHASE1_VERDICTS\OF_B02_SNJ_B.txt`
   - `python tools\review_pack.py apply B10 PHASE1_VERDICTS\OF_B10.txt`
   - `python tools\review_pack.py apply B12 PHASE1_VERDICTS\OF_B12.txt`
   Apply each file once only. Photo 10 is not used (B34).
   If photo 6 was already saved as `DRO_C.png`, rename it to `SNJ_B.png`. Droṇa (DRO_C) has no owner photo: his round 1 goes the usual way, with the kit prompt.
4. Run `python tools\review_pack.py next`. The owner-face rows of B01 and B02 show a new round with "Brain file" and "attach: Brain: owner_refs\...".
5. Make them the usual way:
   - use the prompt file's text exactly;
   - attach the listed images in the listed order;
   - generate 4 variants;
   - save them as that round.
6. Round 1 of these rows needs no pick, because the new round replaces it. Every other row of wave 1 goes on as before.
7. BHS_D and DRP_B appear by themselves once BHS_C and DRP_C are LOCKED. Each attaches the locked portrait first and the owner's photo second. ARJ_H and every other age look attach only the LOCKED portrait, with the kit prompt.
8. Full-length views, sheets and the other variants attach the LOCKED portraits as before, so the owner's faces carry through.

## DIRECTOR: 6 Dec (B53-B55)
1. Download photo 11 from the Flow project (the favourite of 29 Nov, 01:31 PM) and save it unedited as `media\owner_refs\DRP_C_2.png`. Not found: 1 line to the owner, and go on with everything else; DRP_C waits.
2. Copy `media\frames\F-TT-FLD-08.png` and `F-TT-FLD-09.png` into `media\frames\keep\` (copy, never move): they are the chariot's reference.
3. Apply the seven `PHASE1_VERDICTS\D6_*.txt` files, each once (`TEASER_NOW.md` §1).
4. When ARJ_D, ARJ_H and DRP_C are LOCKED again, give their Flow Characters the new portraits; rename the old ones `<id>_OLD` and never attach them.

## What the Brain checks
- The face matches the owner's photo.
- The age and the CE must-haves are right.
- There is no text or watermark; Google's own ✦ corner mark is allowed (B46).
- Every Draupadī look keeps the face of photo 11, and every Arjuna look keeps the new ARJ_D face (clean-shaven, thin moustache).
- Droṇa (DRO_C) does not look like the Sañjaya photo. Both are lean, grey-bearded elders, so the faces must differ.
