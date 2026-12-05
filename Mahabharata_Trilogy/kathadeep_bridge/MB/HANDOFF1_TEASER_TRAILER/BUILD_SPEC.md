# BUILD_SPEC: from shot rows to masters
id: HT1-BUILD · version: 1.1 · date: 2026-12-05 · status: READY

## 1. Prompts into the generators
- **Frames (Flow image mode, free):** paste `frame_prompt` exactly. Each `[TAG]` names a plate from `assets.csv`: in Flow, @mention or attach that plate and delete nothing else; in Vids, attach the image and delete the bracketed tag from the text. Attach every plate listed in `refs`, and for shots after the first of a scene also the previous approved frame of that scene (MB2 §8).
- **Clips:** start frame = the approved frame; paste `motion_prompt` exactly; length = `sec`; takes = `takes` (hero shots may get one extra if the first two fail). Never make a clip from the last frame of another clip.
- **ON shots:** the motion prompt already holds the exact Devanagari line and the delivery; do not retype the line.
- **Refusals:** soften the wording at most twice (positive words, fewer combat words), then use the fallback in `risk`. Never a trick to pass a filter.

## 2. Media folder (everything named by id)
```
media\clips\<shot>_t<n>.mp4   takes as downloaded (renamed from the generator's title)
media\clips\<shot>.mp4        the chosen take (or a picks.csv row: shot,file,in_s[,edit,item])
media\frames\<frame_id>.png   approved frames       media\portraits\<asset>.png  approved plates
media\voice\<line>.wav        picked TTS take (OFF, walla)      media\voice\<shot>.wav  STS of the chosen ON take
media\voice_<lang>\<line>.wav dub voices                         media\stt\<shot>.json   STT words
media\sfx\<id>.wav            sounds and beds                     media\music\<cue>.wav   music cues
media\plate\TT-GFX-01.mp4     ember plate
```

## 3. Building (`tools/build_edit.py`)
| Command | Result |
|---|---|
| `build_edit.py TEASER --mode animatic` | frames timed to the plan, slates where frames are missing, Hindi subtitles burned (S6 gate; never published) |
| `build_edit.py TEASER --mode draft` | clips where chosen, slates elsewhere, mix at final levels; temp native audio for ON shots without STS (flagged) |
| `build_edit.py TEASER --mode final --preset slow --stems` | stops if anything is missing; master + `.hi.srt` + `.en.srt` + stems |
| `build_edit.py TZ_V45 --vertical --subs hi --mode final` | 9:16 master with burned Hindi subtitles |
| `build_edit.py TRAILER --lang te --mode final` | Telugu dub on the same picture (Sanskrit lines keep the Hindi master audio) |
| `build_edit.py TEASER --mode final --rotate` | also `<out>_rot9x16.mp4`: the 16:9 master turned 90° clockwise, for Instagram full screen |
| `build_edit.py TZ_RQ --mode final` | a 9:16 reel (TZ_RQ, TZ_RK, TR_RW are vertical by themselves and take the native 9:16 twins) |

How it cuts: each row takes `dur` seconds of the chosen take from its in-point (`picks.csv`, or 0.3 s before the first STT word of an ON line, else 0.3 s), scales to 1920×1080 (or crops 9:16 at `v_crop_x`), applies the letterbox, and joins each row by its `transition` (Craft v2): `cut`; `flash` (2 frames to white, 6 from white); `whip` (horizontal blur over 4 frames on each side); `wipe` (an 8-frame blend on real handles); `dissolve` (14 frames, MB2's 0.6 s); never a dip to black. `speed` is a constant (1.2) or a ramp (1.0>2.2) between 0.87x and 3x: frames are dropped, never blended. `take=cont` returns to the same take after a cutaway (in = the earlier in + the time gone by); `lcut` keeps the spoken take running under the next rows; `over` typesets a card over the picture. A row whose shot ends on a fill takes the end of the take when the next row wipes, flashes or dissolves out of it; otherwise it stays clear of the fill. Every row keeps 0.3 s handles inside the raw clip (the kit was checked for it). A take shorter than needed is flagged, not frozen.
Sound: four buses (voice, ambience, SFX, music), music ducked under voice, two-pass normalisation to -14 LUFS / -1.5 dBTP (`SOUND_BIBLE.md` §2), then a gain trim until the EBU R128 meter (the one `qc_clip.py` uses) reads -14 ± 0.2: on short cut-downs the two meters differ by up to 1 LU. The report next to the master lists every row, what was used, what is missing and the loudness.

## 4. Titles and cards
Typeset by headless Chrome (correct Devanagari shaping) on the ember plate TT-GFX-01: TITLE (five aksharas on the five detected drum hits), CARD-1…5, CARD-A, CARD-R in molten gold; DISC white on black (5 s) after the last frame; DISC-S (2 s) on the 15 s and 30 s cuts; no card on the 6 s bumper (`--disc` changes this). Fonts load from Google Fonts (open licence); without internet Chrome uses Nirmala UI or Noto. The release date goes on CARD-R only after the owner fixes it.

## 5. Subtitles
`.hi.srt` and `.en.srt` are always written next to the master (YouTube sidecars). Burned subtitles (`--subs hi|en|te|…`) only for vertical cuts and animatics. Sanskrit lines carry their Hindi meaning (spoken) and an English transliteration in `.en.srt`.

## 6. Masters and delivery
| Master | Size | From |
|---|---|---|
| Teaser 16:9 | 1920×1080, 24 fps, H.264 CRF 18, AAC 320k, -14 LUFS | `EDIT_TEASER` |
| Trailer 16:9 | same | `EDIT_TRAILER` |
| Cut-downs | TZ_60, TZ_30, TZ_15, TR_60, TR_30, TR_15, TR_06 16:9; TZ_V45, TZ_15, TR_15 also 9:16 | `CUTDOWNS/cutdowns.csv` |
| Reels 9:16 | TZ_RQ 30 s, TZ_RK 25 s, TR_RW 20 s, from the native 9:16 twins | `CUTDOWNS/cutdowns.csv` |
| Instagram full screen | teaser and trailer turned 90° clockwise (`--rotate`), 1080×1920 | the 16:9 masters |
| Dubs | en, te, ta first (U6) | `DUBS/` |
Keep originals of every take; the Google AI mark stays visible (MB2 rule 8). Name masters `HT1_<EDIT>_<lang>_<WxH>_v<n>.mp4`.

## 7. Grade and polish
Matching only (`LOOK_BIBLE.md` §2): EDITORIAL may add a light grain to the final master and a 2-frame fade at the open and at the end; no look LUT, no sharpening halos, no frame-rate tricks. Speed changes stay within 0.87-3.0x: never slower than 1.15x (MB2 §8; no frame blending) and never a freeze.

## Grade, trims and finish (added 5 Dec)
`build_edit.py` now grades every shot with its scene grade (`CINEMA_CRAFT/grades.csv`, gentle ffmpeg chains that unify, never restyle), applies seam trims approved in `<media>/grade_trims.csv`, and in the final adds one shared film finish (fine temporal grain + soft vignette) before the letterbox, so clips from different accounts and generators share one texture. Run `tools/seam_check.py <EDIT> --write-trims` after each draft.
