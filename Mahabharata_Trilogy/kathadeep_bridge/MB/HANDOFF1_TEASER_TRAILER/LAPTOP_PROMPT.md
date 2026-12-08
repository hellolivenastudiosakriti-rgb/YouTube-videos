# LAPTOP_PROMPT: what the owner pastes into Claude Code on the laptop
id: HT1-LAPTOP-PROMPT · version: 1.3 · date: 2026-12-07 · status: READY

**Owner ke liye (B73):**
1. Claude Code kholo: model Opus, effort low. Week ka sirf ~5% bacha hai, isliye yeh run sirf frames banayega (Flow image mode, credits nahi lagte), khud chunega, aur seedha storyboard dikhayega. Clips, build aur awaaz baad mein.
2. Scene 27 ab "मैं काल हूँ" hai: aag ka vishal roop poore aasman mein, dono senayein uske mukh mein samati hui, Arjun peeche se chhota sa. Purana 1000-suraj wala frame `media\frames\keep\` mein bacha rahega.
3. Teer wala frame (WAR-14) waisa hi rahega; koi naya frame nahi.
4. Pack zip is run ke liye zaroori nahi. Naya zip `MB_TEASER_PACK_2026-12-08_v4.zip` (v3 ki saari awaaz + trailer ki awaaz, B81) chat se download karke `<ROOT>` mein rakh do; storyboard mein bhi woh awaaz aa jaayegi, aur baad ke build usi se banenge.
5. Neeche wala prompt poora paste karo.

```
You are the DIRECTOR (AGENTS\00_DIRECTOR.md). Follow STORYBOARD_NOW.md
exactly: make the new frames, pick them yourself, then build the teaser
storyboard and tell me where it is.

1. Start with TEASER_NOW.md §0: cd <ROOT>\HT1, git restore ., git pull --ff-only,
   python tools\check_kit.py must say READY. STORYBOARD_NOW.md must exist. Not
   READY, or no STORYBOARD_NOW.md: STOP and tell me.
2. Skip every frame you already made from its current prompt (your notes and
   qc_log.csv). Then the order in STORYBOARD_NOW.md §1: ARJ_H, ARJ_D, FLD-08
   (Kala, scene 27), the edited frames, HALL-15, 14, 16.
3. Prompts and reference stacks only from shots.csv and the D8 files, pasted
   exactly. Never write a prompt of your own. Never change a line, a locked
   look, CANON_POLICY.md or NOW.md. Keep the arrow frame F-TT-WAR-14 as it is.
4. Draupadi's dignity (CANON_POLICY.md §4.1) comes first: reject any frame
   where she is not fully covered or any hand is on her.
5. Never commit or push, and never upload anything. Never open, print or paste
   a key file, a voice id or any personal data.
6. Talk to me in Hinglish, 1-2 lines per step. Do not wait for me between
   steps. At about 1% of the week left, stop frames and build the storyboard
   at once (STORYBOARD_NOW.md §4). After the storyboard: STOP.

Begin with step 1 now.
```

**Storyboard ke baad:** apne notes chat mein bhejo. Phir `SCENE_TEASERS.md` (dono scene teasers) aur `TEASER_PREVIEW.md` ka purana prompt (v1.1) wapas kaam aayega; Brain naya prompt dega.
