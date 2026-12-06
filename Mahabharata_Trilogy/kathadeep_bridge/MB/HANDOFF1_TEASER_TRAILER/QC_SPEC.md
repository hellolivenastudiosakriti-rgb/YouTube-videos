# QC_SPEC: acceptance of frames, clips, voices and builds
id: HT1-QC · version: 1.2 · date: 2026-12-06 · status: READY

Principle: machines check everything, eyes check what machines flag plus every hero shot's last third, and nobody checks their own work (MB1 §7B). QC_INSPECTOR runs the tools and flags; RED_TEAM judges taste, canon and faith; the owner approves at the gates.

## 1. Frames (S5)
Per `LOOK_BIBLE.md` §4: plates attached, identity, counts, light, place, costume, no text, full-bleed 16:9. The storyboard page (`tools/storyboard.py --seq SEQ_X --embed`) shows the frame, the line and the source; the owner answers "OK" or "<shot> redo: <reason>".

## 2. Clips (S7): automatic, every take
`python tools/qc_clip.py <media>/clips/<shot>_t<n>.mp4 --shot <shot> --sheet --log <media>/qc_log.csv`
| Check | Pass condition | Tool |
|---|---|---|
| RES | 1920×1080 (download the 1080p upscale) | ffprobe |
| DUR | within 0.6 s of the planned `sec` | ffprobe |
| BLACK | no black frames | blackdetect |
| FREEZE | no frozen picture longer than 0.3 s | freezedetect |
| JUMP | no hidden cut or jump (scene score > 0.42) inside the take | scene detect |
| WORDS (ON) | every word of the line present and in order after STS (lexicon variants allowed) | `el_capped.py stt` + `qc_clip.py --stt` |
| SHEET | 3×3 contact sheet incl. the last third | ffmpeg |

## 3. Clips (S7): by eye
Every FLAG, plus every HERO take before it is chosen. The per-shot checks are in `SEQ_*/qc.csv`:
- ID identity matches the plates in every third; BODY no morphing or extra limbs; LAST the last third as clean as the first;
- MATCH light, place, costume, screen direction against `continuity.csv` and the neighbours; TEXT no letters or modern objects;
- ON shots: LIPS match the STS voice (no slip over 2 frames), SILENT everyone else keeps lips closed;
- slow-motion shots (`SP_SLOWMO`): FREEZE it moves, it does not freeze; join-out shots: FILL the dust, pillar, body or flare really covers the frame in the last second;
- S1…Sn: the shot's own checks (counts, banners, marks) from `shots.csv` `qc`.
A take that fails any is retaken (at most the planned takes + 1), then the shot's fallback is used (risk column) and RED_TEAM is told.

## 4. Choosing the take
Best identity first, then performance, then motion. Write the choice in `<media>/picks.csv` (`shot,file,in_s`); for ON shots leave `in_s` empty and let the STT words set it. Mark the status in `<media>/status.csv` (CLIP OK).

## 5. Voices and sound (S8-S9)
| Item | Pass |
|---|---|
| OFF line | owner's pick of 3 takes; STT equals the line; no mispronounced Sanskrit (L08, L10 checked by ear by CANON_KEEPER) |
| ON line | STS output passes WORDS; no echo (else `isolate`), no clicks at the cut |
| SFX | matches the picture at that instant; no voices, no music, no bells unless rung on screen |
| Music cue | instrumental, no vocals; length covers its span (`EDIT_*/music.csv`); hard stops land on the frame |

## 6. Builds (S10)
`python tools/qc_clip.py TEASER_final.mp4 --build TEASER` then the 14 checks in `EDIT_TEASER/qc.csv` (same for the trailer):
RUN runtime ±0.04 s · LUFS -14 ±0.5, true peak ≤ -1 dBTP · VOICE every line clear over music · BLACK only at the open and after the last frame · JOIN every flash, whip, wipe and dissolve where the plan puts it, never a black frame between shots · FREEZE none except title holds · WORDS STT of the mix equals the lines · CARDS spelling and Devanagari shaping · HITS title letters on their hits (five; the teaser's sung title four, र and त on the last, B68) · DIR screen direction · DISC present and verbatim · SUBS in sync, Sanskrit with meaning · CANON sign-off · FAITH RED_TEAM pass.
Cut-downs: the same checks against `CUTDOWNS/cutdowns.csv`; vertical masters also: faces inside the 9:16 crop (fix `v_crop_x`), subtitles clear of the platform buttons. Reels: every twin matches its 16:9 source (face, costume, light, action). Rotated masters (`--rotate`) are turned 90° clockwise like the reference reels: upright when the phone is turned a quarter to the left; check the title.

## 7. Owner review (S11)
A phone page per build: the video, the timecoded screenplay, and the list of FLAGs that were fixed. The owner answers with row items or shot ids ("the vow: longer pause"). Changes go back through the same checks.

## 8. Logs
`<media>/qc_log.csv` (every automatic result), `<media>/status.csv` (per shot), `ledger_elevenlabs.csv` (voice and sound spend), the DIRECTOR's spend ledger (Flow credits, Vids seconds). PRODUCTION_OFFICE sums them weekly.

## Continuity checks (added 5 Dec)
- Every take is checked against its scene's `must_not_change` list (`CINEMA_CRAFT/scene_dna.csv`) and its anchors (`anchor` column): faces, costume state, props, light side, time of day, screen direction.
- Every draft gets `tools/seam_check.py`: flagged seams inside a scene are fixed by an approved trim, another take, or the fix ladder in `CINEMA_CRAFT/CONTINUITY_PROTOCOL.md` §7. The seams page goes to RED_TEAM before the owner.
