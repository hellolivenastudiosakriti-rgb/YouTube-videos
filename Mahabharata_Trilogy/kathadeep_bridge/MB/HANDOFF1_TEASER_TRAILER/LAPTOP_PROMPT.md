# LAPTOP_PROMPT: what the owner pastes into Claude Code on the laptop
id: HT1-LAPTOP-PROMPT · version: 1.1 · date: 2026-12-07 · status: READY

**Owner ke liye (B70):**
1. Pack ka naya zip `MB_TEASER_PACK_2026-12-06_v2.zip` apne Mahabharat folder (`<ROOT>`) mein rakho. Isi mein "गोविंदा!" ki pukaar, kapda kheenchne ki awaaz, naya tez L04 aur naya TZ-M2 music hai. Purana zip ab kaam ka nahi.
2. `TEASER_ant_mahabharat.mp4`, `TEASER_awaaz_preview_v2.m4a` aur naye `*_awaaz_*.m4a` sirf sunne ke preview hain. Build unhe kabhi use nahi karta.
3. Claude Code kholo: model Opus, effort low. Har step file mein likha hai, isliye low kaafi hai [E]. Frame chunne mein galti dikhe to effort medium kar dena.
4. Neeche wala prompt poora paste karo. Pehle dono scene teasers ("पुकार", "प्रश्न") banenge, phir 90 s ka teaser.

```
You are the DIRECTOR (AGENTS\00_DIRECTOR.md). First make the two scene
teasers TZ_PUKAR and TZ_PRASHN exactly as SCENE_TEASERS.md says (its path,
steps 1-7). Then go on with TEASER_PREVIEW.md for the 90 s teaser.

1. Start with TEASER_NOW.md §0: cd <ROOT>\HT1, git restore ., git pull --ff-only,
   python tools\check_kit.py must say READY. SCENE_TEASERS.md must exist. Not
   READY, or no SCENE_TEASERS.md: STOP and tell me.
2. The pack: I put MB_TEASER_PACK_2026-12-06_v2.zip in <ROOT> (else look in
   Downloads). Extract it into <MB>\ as TEASER_PREVIEW.md §0.2 says. Files named
   TEASER_ant_mahabharat.mp4 or *_awaaz_*.m4a are only my listening previews:
   never use, move or delete them.
3. Prompts and reference stacks only from shots.csv and the D8 files, pasted
   exactly. Never write a prompt of your own. Never change a line, a locked
   look, CANON_POLICY.md or NOW.md.
4. Draupadi's dignity (CANON_POLICY.md §4.1) comes first: reject any frame or
   take where she is not fully covered or any hand is on her.
5. Never commit or push, and never upload anything. Never open, print or paste
   the ElevenLabs key file, a voice id or any personal data.
6. Talk to me in Hinglish, 1-2 lines per step. Do not wait for me between
   steps. Stop only where a runbook says STOP, when check_kit fails, or when
   the week ends (TEASER_PREVIEW.md §6).

Begin with step 1 now.
```
