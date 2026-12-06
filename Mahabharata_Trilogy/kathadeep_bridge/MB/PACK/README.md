# PACK: the teaser's sound, ready to build
id: MB-TEASER-PACK · version: 1.1 · date: 2026-12-06 · status: READY

Made by the Brain on 6 Dec (B66-B68) from ElevenLabs, in the locked voices, and cut to the teaser's picture: 4 OFF lines, 7 temp ON lines, 1 walla, the sung title, 16 sounds, 5 ambience beds, 4 music cues, plus the ember plate made by code. `PACK.csv` lists every file with its length, sha256, source take and why it was picked (names only, no ids).

## Where it is
The media is **not in this repo** (public): Eleven Music's terms and an unreleased teaser. It travels as one zip outside Git, `MB_TEASER_PACK_2026-12-06.zip` (8,200,133 bytes; sha256 starts `daeee5fb`); the owner chooses how it reaches the laptop. Extract it into `<MB>\` so that `<MB>\PACK\voice\L08.mp3` exists, then `git restore .`. `.gitignore` keeps the media out of Git.

`build_edit.py` 1.5 finds `<MB>\PACK` by itself. A file in the media folder always wins over the pack, so a later STS file, a new take or the owner's own music simply replaces the pack's. The build report says how many pack files it used.

## What is in it
| Folder | Files | Note |
|---|---|---|
| `voice/` | L08, L09 (Kṛṣṇa), L10, L11 (Dhṛtarāṣṭra), W01 | OFF lines final; W01 = two elder voices panned apart |
| `voice_temp/` | L01-L07 | ON lines as temp TTS in the locked voices; the final is the STS of the chosen take |
| `sfx/` | 16 SFX, 5 AMB, VOX_TITLE | picks and trims in `PACK.csv`; SFX_TITLE_HITS rebuilt as five hits 0.5 s apart (cut-downs); the teaser's sung title VOX_TITLE and its four hits SFX_TITLE_HITS_CHANT (B68) |
| `music/` | TZ-M1 to TZ-M4 | cut to the picture, below |
| `plate/` | TT-GFX-01.mp4 | `make_plate.py --crf 26`, 14 s, loops behind the cards |

## Music cut to the picture
- **TZ-M1** (0:00.5): builds under the dice; stops dead on जितम् (0:15.2).
- **TZ-M2** (0:26.5): sarangi lament; the drums enter with Bhīma's vow (0:36.3), hit on its last word and on the fist to the chest (0:42.4).
- **TZ-M3** (0:44.7): two takes joined. The war rise; the drop to one drone on the bow (0:54.2); a crossfade under the light's riser (1:03.1-1:04.3) into one long swell that peaks on the release flash (1:15.9); a clean cut there, so the sung title and its four hits land on silence (B68).
- **TZ-M4** (1:19.9): the low drone under the release card and the stinger.

## The sung title (B68)
- **VOX_TITLE** (1:15.9): one deep male voice sings म… हा… भा… रत on one held tone, rising into each syllable, like a Vedic recitation, over a tanpura drone. Eleven Music take C2, cut to 3.0 s by splices inside the held vowels (no time-stretch). STT reads महाभारत; the syllables start at 0.12, 1.06, 2.00 and 2.74 s.
- **SFX_TITLE_HITS_CHANT**: four hits on those syllables; the title's letters follow them, र and त together.
- Our own tune: no melody, words or recording from any film or serial.

## [E] for the owner's ear
- L09 should say लोकों (worlds). STT hears लोगों in all three takes; t3 is the one STT is least sure of, so most likely right. Listen once.
- ON lines: the temp TTS has the right voice and words but not the lips. With a clip's own sound the lips match but the voice is Vids'. The final is STS of the chosen take.
- Eleven Music on a paid plan: online video (YouTube) yes; film, TV and radio no.
- The sung title: the idea of a word sung drawn out is free to use; a tune is not, and ours is one held tone of our own.

## Make it again
`el_capped.py plan TZ-M3`, edit the section lengths, then `el_capped.py music TZ-M3 --plan <file>`; sounds and voices as in `tools/README.md`; the plate with `make_plate.py`. The sung title: `el_capped.py music VOX_TITLE --plan <file>` with the word in the plan's `lines` in Devanagari (romanized words came out garbled), checked with `stt --stt-grain character`, then cut to the picture.
