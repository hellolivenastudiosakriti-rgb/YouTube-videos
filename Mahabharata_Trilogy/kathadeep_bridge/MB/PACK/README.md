# PACK: the teaser's sound, ready to build
id: MB-TEASER-PACK · version: 4.0 · date: 2026-12-08 · status: READY

Made by the Brain on 6-7 Dec (B66-B70) from ElevenLabs, in the locked voices, and cut to the teaser's picture: 4 OFF lines, 8 temp ON lines, 1 walla, the sung title, 17 sounds, 5 ambience beds, 4 music cues, plus the ember plate made by code. **v4 (B81):** the trailer's sound: music TR-M1 to TR-M7, 13 effects, 7 beds, the laughter walla, eight Dhṛtarāṣṭra OFF lines (TL01-TL12) and three temp ON lines (L04b, TL15, TL17). TL11, TL16 and TL19 have no voice yet (Yakṣa, Sañjaya, Duryodhana not picked), so they stay silent. **v3 (B74):** the owner's voice picks: her cry L12 (D-A), Bhīma's vow L06 (B-A, heavy), Bhīṣma L05 (S-A, heavy) and Kṛṣṇa's L08 and L09 in his new voice (K-2), fitted to the slots with a divine echo. **v2 (B69-B70):** the fiercer L04, her cry L12, the cloth pull and TZ-M2 cut again; it serves the teaser and the two scene teasers TZ_PUKAR and TZ_PRASHN. `PACK.csv` lists every file with its length, sha256, source take and why it was picked (names only, no ids).

## Where it is
The media is **not in this repo** (public): Eleven Music's terms and an unreleased teaser. It travels as one zip outside Git, `MB_TEASER_PACK_2026-12-08_v4.zip` (16,223,959 bytes; sha256 starts `30896030`; it holds all of v3; before it v3, `MB_TEASER_PACK_2026-12-07_v3.zip`, 8,230,199 bytes, `8bfd1944`; v2, `MB_TEASER_PACK_2026-12-06_v2.zip`, 8,269,977 bytes, `385f331a`); the owner downloads it from the chat and puts it on the laptop. Extract it into `<MB>\`, overwriting the older pack, so that `<MB>\PACK\voice_temp\L12.mp3` exists, then `git restore .`. (v1 was `MB_TEASER_PACK_2026-12-06.zip`, 8,200,133 bytes, `daeee5fb`.) `.gitignore` keeps the media out of Git.

`build_edit.py` 1.5 finds `<MB>\PACK` by itself. A file in the media folder always wins over the pack, so a later STS file, a new take or the owner's own music simply replaces the pack's. The build report says how many pack files it used.

## What is in it
| Folder | Files | Note |
|---|---|---|
| `voice/` | L08, L09 (Kṛṣṇa), L10, L11 (Dhṛtarāṣṭra), W01 | OFF lines final; W01 = two elder voices panned apart |
| `voice_temp/` | L01-L07, L12 | ON lines as temp TTS in the locked voices; L04 and L12 made with eleven_v3 and direction tags (B69); the final is the STS of the chosen take |
| `sfx/` | 17 SFX, 5 AMB, VOX_TITLE | picks and trims in `PACK.csv`; SFX_TITLE_HITS rebuilt as five hits 0.5 s apart (cut-downs); the teaser's sung title VOX_TITLE and its four hits SFX_TITLE_HITS_CHANT (B68) |
| `music/` | TZ-M1 to TZ-M4 | cut to the picture, below |
| `plate/` | TT-GFX-01.mp4 | `make_plate.py --crf 26`, 14 s, loops behind the cards |

## Music cut to the picture
- **TZ-M1** (0:00.5): builds under the dice; stops dead on जितम् (0:15.2).
- **TZ-M2** (0:26.5; v2, B69): the sarangi lament runs on under the pull and stops dead on the cut after her cry (0:38.6); 2.4 s of silence with card 1's boom; the drums enter with Bhīma's vow (0:41.0), hit on its last word and on the fist to the chest (0:47.2). Made from the same take: 1.7 s of the lament played twice through a 0.12 s crossfade at a matching place (spectral match 0.97), no time-stretch.
- **TZ-M3** (0:49.4): two takes joined. The war rise; the drop to one drone on the bow (0:58.9); a crossfade under the light's riser (1:07.8-1:09.0) into one long swell that peaks on the release flash (1:20.6); a clean cut there, so the sung title and its four hits land on silence (B68).
- **TZ-M4** (1:24.6): the low drone under the release card and the stinger.

## The sung title (B68)
- **VOX_TITLE** (1:20.6): one deep male voice sings म… हा… भा… रत on one held tone, rising into each syllable, like a Vedic recitation, over a tanpura drone. Eleven Music take C2, cut to 3.0 s by splices inside the held vowels (no time-stretch). STT reads महाभारत; the syllables start at 0.12, 1.06, 2.00 and 2.74 s.
- **SFX_TITLE_HITS_CHANT**: four hits on those syllables; the title's letters follow them, र and त together.
- Our own tune: no melody, words or recording from any film or serial.

## [E] for the owner's ear
- L04 and L12 (v2): fiercer temp takes; L04 shouts "पहले तुमने किसे हारा था?" and slows on "स्वयं को… या… मुझे?"; L12 says गोविंदा with the last vowel held. Listen once.
- L09 should say लोकों (worlds). STT hears लोगों in all three takes; t3 is the one STT is least sure of, so most likely right. Listen once.
- ON lines: the temp TTS has the right voice and words but not the lips. With a clip's own sound the lips match but the voice is Vids'. The final is STS of the chosen take.
- Eleven Music on a paid plan: online video (YouTube) yes; film, TV and radio no.
- The sung title: the idea of a word sung drawn out is free to use; a tune is not, and ours is one held tone of our own.

## Make it again
`el_capped.py plan TZ-M3`, edit the section lengths, then `el_capped.py music TZ-M3 --plan <file>`; sounds and voices as in `tools/README.md`; the plate with `make_plate.py`. The sung title: `el_capped.py music VOX_TITLE --plan <file>` with the word in the plan's `lines` in Devanagari (romanized words came out garbled), checked with `stt --stt-grain character`, then cut to the picture.

## The trailer (v4, B81)
- Music cues are one take each, whole; the build trims and fades them to the edit plan.
- **TL09:** all four takes ran longer than its 5.83 s slot (6.1-9.2 s), so the shortest was sped up 6 per cent with the pitch kept (6.01 s file).
- **TL01:** take 2, because STT heard take 1's अंधा as अंदर.
- A test animatic here with slates (no frames) used every pack file; only frames and TL11, TL16, TL19 were missing.
