# SOUND_BIBLE: voices, sound design, music and mix
id: HT1-SOUND · version: 1.2 · date: 2026-12-06 · status: READY

## 1. Principles
1. **Hear, then see.** Each cut opens on sound over black: the teaser on one die striking wood; the trailer on a lamp hiss and a far jackal. Important lines pre-lap the picture (TL09 over the sand, TL12 before Arjuna listens).
2. **Silence is a weapon.** TZ-M1 stops dead on "जितम्!", then about 10 s of near-silence under Draupadī (only the lattice wind). The war montage stops dead on the mace spark. The trailer ends on one conch over black.
3. **Narration and dialogue above everything** (MB2 rule 6). Music only where it is spotted; never wall to wall.
4. **Every sound matches the visible instant.** Ambience only for what is seen; no bells unless a bell is rung on screen; a clip's own audio is untrusted and muted (ON shots use the STS voice only).

## 2. Levels (MB2 §9; `build_edit.py` applies them)
| Layer | Level | Notes |
|---|---|---|
| Voice (all lines) | -17 LUFS | above everything |
| Ambience beds | -30 LUFS | 0.3 s crossfades at cuts |
| SFX | -24 LUFS (per `sounds.csv` level) | hits may sit at -20 |
| Walla (W01, laughter) | -30 LUFS | panned apart |
| Music | -25 LUFS, ducked about 6 dB under voice | fades 2.0 s in, 2.5 s out; hard stops have no fade (TZ-M1, TR-M3, TR-M6) |
| Master | -14 LUFS integrated, true peak ≤ -1.5 dBTP | two-pass loudness normalisation |

## 3. Voices
- **Cast** (`voices.csv`, 13 rows): VAI (narrator) and KRISHNA are locked; the others are auditioned at S4: three library candidates per character on the character's own line, the owner picks by ear, the pick is written to `voice_ids.local.csv` (local only, never shared).
- **Families keep a cast of 40+ distinct:** narrators (VAI, SNJ_B), elders (DHR_C, BHS_C, walla), royals (YUD_D, DUR_D), warriors (BHM_D, ARJ_H), sly (SHK_B), women (DRP_C), divine (KRISHNA, DHA_A). No two named characters share a voice. In one scene, contrast age, timbre and pace: Shakuni silky and nasal, Yudhiṣṭhira warm and hollow, Bhīṣma deep and aged, Bhīma a booming bass.
- **Processing:** KRISHNA a light hall reverb on the Sanskrit (about 10% wet), no pitch change; DHA_A cave reverb, -2 semitones, slight doubling; DHR_C close and dry; everyone else per `voices.csv`.
- **Delivery** is written per line in `lines.csv`; performances are restrained, spoken, not recited.

## 4. Pipelines (S8)
**OFF lines (19) and walla:** `el_capped.py tts <LINE> --takes 3` uses `tts_text` (lexicon respellings applied) → SOUND proposes, the owner picks → `voice/<LINE>.wav`.
**ON lines (12 shots, 14 line ids):**
1. The clip speaks the line (model speech, lips in sync).
2. `el_capped.py sts <SHOT>` puts the locked voice on it (timing and lips kept) → `voice/<SHOT>.wav`.
3. `el_capped.py stt voice/<SHOT>.wav` → `qc_clip.py --stt`: every word exact (lexicon variants allowed).
4. A wrong word: retake the clip; or splice at most one word from a TTS take of the same voice at a natural pause; or trim, if CANON_KEEPER allows. Echo or noise: `el_capped.py isolate` first.
L04b and L04c are not new recordings: they are later parts of the L04 take (the edit starts the take later).
**Sanskrit:** L08 and L10 have respellings in `lexicon.csv` so TTS says them right; always read back (MB2: "ख्रिश्न" for "कृष्ण" happened before).

## 5. Sound design (S9)
- `sounds.csv`: 51 sounds (14 ambience beds, 35 SFX, 2 walla). 26 reuse sounds made on 30 Nov (`reuse` column: listen first; keep if it matches the picture), 25 are new: `el_capped.py sfx <ID> --takes 2`.
- Prompts end with "High-end cinema sound design, clean, wide stereo, no music, no voices." Ambience beds are 20 s loops.
- Spotting: `EDIT_*/sound.csv` lists every line, hit and bed with its time and level.

## 6. Leitmotifs (instrument palettes for the cues)
| Who or what | Palette |
|---|---|
| Kṛṣṇa, the divine answer | bansuri, a vast swell of strings |
| Draupadī | sarangi, solo high strings; silence under her question |
| The blind king's lament | tanpura drone, sarangi, a soft frame-drum pulse |
| The dice | tabla and pakhawaj ticking like rolling dice, tightening strings |
| Kurukṣetra and war | dhol, nagara, pakhawaj, low brass, driving string ostinato |
| Gods and riddles | rudra veena, santoor shimmer, deep drone |
| Title | five ceremonial drum hits (SFX_TITLE_HITS), one per akshara. The teaser (B68): the title sung, drawn out (VOX_TITLE: one deep voice on one held tone, rising into each syllable, like a Vedic recitation; our own tune, nothing from any film or serial), on four hits (SFX_TITLE_HITS_CHANT), र and त together |
All cues are instrumental: no vocals, no lyrics, no choir.

## 7. Music cues (S9): our own AI music
Owner, 5 Dec: the music is ours, made with AI. Flow Music first; ElevenLabs Music by hand in the browser is the option (`el_capped.py` has no music command). Instrumental only. Prompts name instruments, tempo and mood, never an artist, a song title or another creator's track. The reference reels taught pacing; their music is never used.
| Cue | Edit | Span | Role |
|---|---|---|---|
| TZ-M1 | teaser | the hand → "जितम्!" (16.7 s) | tension that stops dead |
| TZ-M2 | teaser | no answer → card 2 | sarangi lament, then drums to one hit |
| TZ-M3 | teaser | armies → title | war anthem, drop at the bow, swell to the release flash, then the sung title on four hits (B68) |
| TZ-M4 | teaser | release → stinger | one drone fading to nothing |
| TR-M1 | trailer | prologue | hushed drone and bansuri breath |
| TR-M2 | trailer | Act I rise | bright heroic cue, peak on the target |
| TR-M3 | trailer | the hall → "जितम्!" (10 s) | dice percussion, hard stop |
| TR-M4 | trailer | laughter → her eyes | shehnai over dhol, sarangi lament |
| TR-M5 | trailer | Act III | mystical, hush for the riddle, luminous swell |
| TR-M6 | trailer | card A → mace spark (45.6 s) | war cue, drop, swell, battle rhythm, dead stop |
| TR-M7 | trailer | finale | elegy, silence, five hits, dark tail |
Exact in and out times, fades and prompts: `EDIT_*/music.csv`. Flow Music returns about a minute per prompt; the build cuts it to the span. Downloads from automation did not land on 5 Dec, so the owner downloads the cues once.

## 8. The war soundscape (trailer montage, 20.5 s)
The arrow-cam: one arrow whistling past the ear → volley: hundreds of bows creak, then one huge snap and whoosh → arrow cloud hissing down onto shields → rapid arrows around the grandsire → elephant trumpets and thundering footfalls → the wheel formation: drums under wind → a single chariot's wheels and hooves → night battle: torches roaring, distant drums → stone rain from the dark sky → a bowstring drawn (Karṇa), then another (Arjuna) → two maces meet: one spark and **total silence**.

## 9. Mix and stems
`build_edit.py` mixes four buses: voice, ambience, SFX, music (music ducked by the voice bus), then normalises to -14 LUFS. `--stems` keeps the four bus files next to the master: the music-and-effects bed (ambience + SFX + music) is what every dub is mixed on (`DUBS/README.md`).
