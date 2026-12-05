# DUBS: English, Telugu, Tamil first
id: HT1-DUBS-README · version: 1.0 · date: 2026-12-05 · status: READY

Owner decision U6: Hindi is the original; dub order 1) English, Telugu, Tamil, 2) Bengali, Marathi, Kannada, Malayalam, 3) Indonesian. The teaser and trailer are dubbed first because they are cheap; their reach per language decides the film dubs.

## Files
`dub_script.csv`: every line and card with `hi`, `en`, `te`, `ta`, the CE source and the kind. English is ready. Telugu and Tamil are Brain drafts marked `NATIVE_CHECK`: a native speaker must read them before any recording (STORY_DIALOGUE organises it; the owner approves).

## Rules
- **Sanskrit stays Sanskrit** in every dub (U5): L01, L03, L08, L10 and W01 reuse the Hindi master audio. Their meaning is spoken in the dub language where the Hindi speaks it (L09, L11) and subtitled where Hindi subtitles it (L01, L03).
- **Same characters, same voices:** each dub line is made with TTS in the target language, then (optional, SOUND decides by ear) speech-to-speech with the character's locked voice so Kṛṣṇa sounds like Kṛṣṇa in every language. Length must fit the Hindi line's slot (±10%); STORY_DIALOGUE shortens a dub line that runs long, keeping its meaning.
- **ON lines** are dubbed as voice-over on the same picture (lips stay Hindi); that is normal for dubs and needs no new clips.
- **Cards** are typeset in each language's script (the `en`, `te`, `ta` columns of `cards.csv`); the title stays "महाभारत" with a small transliteration under it.

## Pipeline
1. Native check of `te` and `ta` → status READY in `dub_script.csv`.
2. `el_capped.py` TTS per line into `<media>/voice_<lang>/<line>.wav` (task cap per language: about 2,500 characters for the teaser and trailer together).
3. Build on the same picture and music-and-effects bed: `build_edit.py TEASER --lang te --mode final --stems` (Sanskrit lines take the Hindi audio automatically).
4. QC: STT in the target language, timing within the slot, loudness -14 LUFS.
5. Upload as an extra audio track on the same YouTube video where the channel has the feature [?]; otherwise publish the subtitle track only and wait for the owner's decision.
