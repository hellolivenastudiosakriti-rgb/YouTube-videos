# AGENTS · 00_ROSTER: the crew of Handoff 1
id: HT1-ROSTER · version: 1.0 · date: 2026-12-05 · status: READY

The DIRECTOR (Claude Code on the owner's laptop, main session) runs the line and is the only one who touches browsers, generators and uploads. Eleven subagents do the rest from files. Install: copy `AGENTS/subagents/*.md` to `D:\KathaDeep\.claude\agents\`, start a new session, `/agents` lists 11.

| # | Agent | Model | Makes | Checked by | Tools | Call it when |
|---|---|---|---|---|---|---|
| 00 | DIRECTOR | main session | generations, downloads, pages, uploads | owner (gates), RED_TEAM | all, incl. browser | always on |
| 01 | canon-keeper | opus | sign-offs of lines, cards, facts | owner on conflicts | Read Grep Glob Write | before any word is recorded or published |
| 02 | story-dialogue | opus | line and dub repairs | 01 | Read Grep Glob Write Edit | a line does not fit or fails canon or STT |
| 03 | prompt-smith | sonnet | final prompts, softenings | 09 | Read Grep Glob Write Edit | a prompt is new, refused or changed |
| 04 | action-unit | opus | action plans and fallbacks | 09 | Read Grep Glob Write | an action shot fails or a set-piece changes |
| 05 | look-design | sonnet | S3 requests, scene masters, frame checks | 09 (and 08 on takes) | Read Grep Glob Write Edit | before S3 and S5; every frame |
| 06 | sound | sonnet | voices, STS/STT, SFX, stems | 08 | Read Grep Glob Write Bash | any audio |
| 07 | editorial-post | sonnet | animatics, drafts, finals, trims | 08 | Read Grep Glob Write Edit Bash | any build |
| 08 | qc-inspector | haiku | QC logs, seam pages | (makes nothing) | Read Grep Glob Write Bash | after every take and build |
| 09 | red-team | opus | reviews with block/fix/note | (makes nothing) | Read Grep Glob Write | before every gate and release |
| 10 | production-office | haiku | ledgers, STATE, licence log | DIRECTOR | Read Grep Glob Write Edit | after each session; spend questions |
| 11 | librarian | sonnet | BRAIN index, hygiene, quarantine | DIRECTOR | Read Grep Glob Write Edit Bash | morning and evening; disk or memory mess |

## Org chart
```
OWNER ── gates, faith, money, release
  └─ DIRECTOR (only one who clicks, spends, publishes, talks to the owner)
       ├─ WORDS    01 canon-keeper ◄── checks ── 02 story-dialogue
       ├─ PICTURE  03 prompt-smith · 04 action-unit · 05 look-design ── checked by ──► 09 red-team
       ├─ SOUND+POST 06 sound · 07 editorial-post ── checked by ──► 08 qc-inspector (also every take)
       └─ OFFICE   10 production-office (ledgers, STATE, licences) · 11 librarian (BRAIN, disk, tokens)
```

## Veto: who can stop whom
| Holder | Can stop | Until |
|---|---|---|
| canon-keeper | any line, card, title or description | the line is fixed and re-signed (faith questions go to the owner) |
| red-team | any gate (a "block" item) | the block is fixed or the owner overrules in writing |
| qc-inspector | any take or build that FAILs QC_SPEC | a retake, trim or rebuild passes |
| look-design | a frame or take that breaks the scene DNA or a locked look | a new variant passes the frame check |
| production-office | a submit that would pass an account's cap in CAPACITY_T | the owner approves the spend |
| librarian | nothing (advises; never deletes) | — |
| DIRECTOR | any agent output (returns it with the reason) | — |
| OWNER | everything | — |

## Rules of the crew
1. A maker never checks its own work: 01 checks 02; 09 checks 03, 04, 05; 08 checks 06, 07 and the takes.
2. Agents never talk to each other; they leave files and the DIRECTOR passes them on (`BRAIN_PROTOCOL.md`, Inbox).
3. At most 2 heavy jobs at once (renders, STS, builds, frame checks of a whole scene) on the 2-core laptop; light agents (canon-keeper, prompt-smith, production-office) may run beside one heavy job.
4. Only `el_capped.py` reaches ElevenLabs; only the DIRECTOR spends Vids seconds or Flow credits.
5. "Delete" means quarantine with a note. Secrets never enter a file.
6. Every agent replies in at most 300 words and writes 3 diary lines.
7. An agent is called only when its trigger in `AGENT_TASK_MAP.csv` fires.

## Token economy
- Every agent starts cold: its brief names at most 5 files; it greps and reads only the rows it needs.
- Measuring is done by scripts (`check_kit.py`, `qc_clip.py`, `seam_check.py`, `build_edit.py`), never by loading media or whole CSVs into context.
- haiku for counting and logging (08, 10); sonnet for volume work (03, 05, 06, 07, 11); opus only where judgement is the job (01, 02, 04, 09).
- Long output goes to files; replies carry paths and numbers. The librarian keeps `.md` files under 12 KB and `STATE.md` under 3 KB.
- Token class per task (small, medium, large) is in `AGENT_TASK_MAP.csv`; a large task is never run beside another heavy job.
