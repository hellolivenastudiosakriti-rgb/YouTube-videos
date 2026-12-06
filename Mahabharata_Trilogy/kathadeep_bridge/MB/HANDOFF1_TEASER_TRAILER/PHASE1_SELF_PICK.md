# PHASE1_SELF_PICK: the DIRECTOR picks the references itself
id: HT1-PHASE1-SELF-PICK · version: 1.2 · date: 2026-12-06 · status: READY

The owner's order (5 Dec, night; B33): the laptop picks the Phase 1 takes itself, by this page, and LOCKs them. The owner only looks at the pick sheets and can change any pick. The Brain sees only the FLAG rows. For Phase 1 pictures this replaces "owner picks, Brain verdict" (B17). Canon, words and gates stay with the Brain.

## The rule behind every pick (B32)
True to the CE, and as beautiful as the CE allows. Every fact in `assets.csv` `visual_spec` is fixed: age, build, skin, hair, costume, ornaments and weapons. Within those facts, pick the take with the most screen presence: the face a cinema audience cannot look away from.

## Hard checks: one fail and the take is out
1. **Marks:** Google's own mark is allowed: one small ✦ star (or an "AI" badge) in its fixed bottom-right place, which Google puts on every image from our accounts (B46). Never crop, blur or paint it over. Anything else fails: text, letters, numbers, a logo, a second star, or a star anywhere else. Look at all four corners.
2. **Body:**
   - two hands with five fingers each;
   - no extra or fused limbs;
   - both eyes aligned and looking the same way;
   - natural teeth;
   - ears and earrings in pairs.
3. **Format:**
   - the framing the prompt asks for (waist-up, full-length or sheet);
   - a plain mid-grey background for character references;
   - full-bleed 16:9 with even light;
   - no borders, collage or split panels (sheets excepted).
4. **Canon:**
   - everything in the asset's `visual_spec` is there, and nothing contradicts it;
   - nothing modern: buttons, zips, glasses, watches, plastic, printed fabric, modern hair or make-up;
   - nothing Roman, Greek or Persian-looking (Mughal or Rajput court coats and turbans count as Persian-looking, B47).
5. **Face:**
   - Owner-face rows: the same person as the photo in `media\owner_refs\`. Pick only from the new round (B27).
   - Variants, full-length views and sheets: the same person as the LOCKED portrait.
   - Kṛṣṇa: his locked look (U3).
   - One-sided marks (Sahadeva's mole, his single earring): the same side as in the LOCKED portrait; in a front view, the same side of the picture (B48).
6. **Realism:**
   - real skin with pores, fine lines and natural unevenness;
   - real cloth weave and worn metal;
   - nothing plastic, waxy, painted, cartoon-like or game-like.

## Then choose, in this order
1. **Screen presence (B32):** the most striking, charismatic face and bearing that still fits the age and the spec.
2. **Expression:** calm and neutral for references, unless the spec says otherwise (Śakuni's slight habitual smile).
3. **Sharpness:** face, hands and ornaments at full size.
4. **Continuity:** closest to the character's other LOCKED looks.

A tie goes to the earlier letter.

## When nothing passes
- **First round with no passing take:** `REDO asset:view` (same prompt, new round).
- **Second round with no passing take:**
  - no third round;
  - write a `# FLAG:` line with the reason;
  - the owner brings these rows to the Brain.

## Steps, per batch
1. Run `python tools\review_pack.py next`. Make the rounds it lists, exactly as before.
2. Judge from the 2×2 grid first. Then open your choice at full size to confirm checks 1, 2 and 5. This keeps the tokens low.
3. Write `media\verdicts\SELF_<batch>.txt`. For every row, write one `# why:` line of at most 20 words, then the LOCK or REDO line:
   ```
   # why: all checks pass; strongest presence; B has a sixth finger
   LOCK ARJ_D:portrait=C
   ```
4. Apply it: `python tools\review_pack.py apply <batch> media\verdicts\SELF_<batch>.txt`.
5. Make the pick sheet: `python tools\review_pack.py pack <batch>`. Tell the owner: "<batch>: N LOCKED, M REDO, K FLAG".
6. If the owner sends a change (for example "ARJ_D=B"), apply `LOCK ARJ_D:portrait=B` the same way.

Picking is judgement. Run it on the strongest model the laptop has (B15).

## Keep everything (proof, B35)
- Never delete or overwrite a take, a prompt file or a verdict file. Rejected takes stay where they are.
- These files are the production record for the proof film (`PROOF/README.md`).

## Never pick alone
- ALT rows: only when the owner says.
- Anything that would change a kit choice (`PHASE1_OWNER_FACES.md`) or a CE fact: FLAG it.
