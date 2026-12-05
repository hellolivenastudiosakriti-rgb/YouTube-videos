# PROOF: proof of every fact, and a record of every step
id: HT1-PROOF · version: 1.1 · date: 2026-12-05 · status: READY

The owner's order (5 Dec, night; B35): keep proof of everything from the start. After the film, a proof video and a public facts file will show the audience how close we are to the Mahābhārata, and that this telling is our own. The full rights pack is `Mahabharata_Trilogy/04_Production/Legal/` (`RIGHTS_AND_PROVENANCE.md`, `DISCLAIMERS.md`). This page is the part the laptop needs.

## Two promises to the audience
1. **True to the text.** Every line, card and story beat has a CE reference (parvan.adhyāya.śloka) that anyone can check in the BORI e-text. Wherever we trim, add or change something, we say so (`T`, `NR`, CREATIVE, canon flags).
2. **Our own work.** These are made for this project:
   - the screenplay, and the Hindi and English wording;
   - the shot design, and the pictures and video made with AI tools under our direction;
   - the music, the sound and the edit.

   The epic is ancient and free to retell. The Critical Edition's text belongs to BORI, so we cite it and quote only short lines.

## What to keep: the tools write it, so it costs no tokens
- **Every prompt and every take,** rejected ones included: `refs\...\*_prompt.txt`, the takes and `media\verdicts\`.
- **ElevenLabs ledgers** from `el_capped.py`: date, model, voice name, characters and file hash.
- **Flow and Vids:** the prompt file and the downloaded take of every generation, named by shot id, plus one screenshot per project showing the prompt and the plan.
- **Each month:** the invoice PDF of every plan, and a PDF of each tool's terms on the day you generate.
- **Costs:** `COSTS.md`.
- **Git history:** the date of every script and fact file.

Never delete. Move unwanted files to `rejected\`.

## The facts file
- **Teaser and trailer:** `PROOF/HT1_FACTS.md`, made by `python tools\make_facts.py`. It lists every spoken line and card with its CE reference and fidelity flag. Run it again after any change to `lines.csv` or `cards.csv`.
- **Film:** the same for each chapter, from the film scripts' CE citations, at release.
- **Publishing:** a view-only Google Drive link in every description. Any viewer, or any AI assistant they give it to, can check it against the CE.

## At release, not before
- **Copyright notice** for our version: the script, the edit, the music, and the pictures as selected and arranged. Show the rights pack to a media lawyer once.
- **Disclaimer cards** (`DISCLAIMERS.md`). Fixed on 5 Dec (B43): some voices come from the ElevenLabs Voice Library, which are licensed AI voices of real voice artists, so the cards now say that no face is of a real person and that some voices are licensed AI voices of voice artists.
- **YouTube:** answer "yes" to the altered or synthetic content question at upload. Realistic AI video must be disclosed.
- **The proof film:** scene → CE verse on screen → our line → the source page.
