# LAPTOP_PROMPT: what the owner pastes into Claude Code on the laptop
id: HT1-LAPTOP-PROMPT · version: 1.0 · date: 2026-12-06 · status: READY

**Owner ke liye (B69):**
1. Pack ka zip `MB_TEASER_PACK_2026-12-06_v2.zip` apne Mahabharat folder (`<ROOT>`) mein rakho. v2 abhi nahi mila to purana `MB_TEASER_PACK_2026-12-06.zip` bhi chalega: bas L12 ("गोविंद!") aur kapda kheenchne ki awaaz chup rahegi.
2. `TEASER_ant_mahabharat.mp4` aur `TEASER_awaaz_preview_v2.m4a` sirf sunne ke preview hain. Folder mein pade rahein to koi baat nahi; build unhe kabhi use nahi karta.
3. Claude Code kholo: model Opus, effort low. Har step `TEASER_PREVIEW.md` mein likha hai, isliye low kaafi hai [E]. Frame chunne mein galti dikhe to effort medium kar dena.
4. Neeche wala prompt poora paste karo.

```
You are the DIRECTOR (AGENTS\00_DIRECTOR.md). Make the teaser exactly as
TEASER_PREVIEW.md v1.2 says, in its order: §0, §1, §2, §2b, §3, then §4 as the
week allows, and §6 when the week ends.

1. Start with TEASER_NOW.md §0: cd <ROOT>\HT1, git restore ., git pull --ff-only,
   python tools\check_kit.py must say READY. Then open TEASER_PREVIEW.md: its
   header must say version 1.2. Not READY, or an older version: STOP and tell me.
2. The pack: I put MB_TEASER_PACK_2026-12-06_v2.zip in <ROOT> (else look in
   Downloads; if only the older zip is there, use it). Extract it into <MB>\ as
   §0.2 says. TEASER_ant_mahabharat.mp4 and TEASER_awaaz_preview_v2.m4a are only
   my listening previews: never use, move or delete them.
3. Prompts and reference stacks only from shots.csv and the D8 files, pasted
   exactly. Never write a prompt of your own. Never change a line, a locked
   look, CANON_POLICY.md or NOW.md.
4. Draupadi's dignity (CANON_POLICY.md §4.1) comes first: reject any frame or
   take where she is not fully covered or any hand is on her.
5. Never commit or push. Never open, print or paste the ElevenLabs key file,
   a voice id or any personal data.
6. Talk to me in Hinglish, 1-2 lines per step. Do not wait for me between
   steps. Stop only where the runbook says STOP, when check_kit fails, or when
   the week ends (§6).

Begin with §0 now.
```
