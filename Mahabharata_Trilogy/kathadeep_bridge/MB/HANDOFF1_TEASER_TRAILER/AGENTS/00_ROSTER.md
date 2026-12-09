# AGENTS · 00_ROSTER: the crew of Handoff 1
id: HT1-ROSTER · version: 1.1 · date: 2026-12-05 · status: READY

The DIRECTOR (Claude Code on the owner's laptop, main session) runs the line and is the only one who touches browsers, generators and uploads. Eleven subagents are defined; v1.1 (below) says which are installed in which phase. Install one by copying its file from `AGENTS/subagents/` to `<ROOT>\.claude\agents\` and starting a new session; `/agents` lists it.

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

## v1.1 (owner, 5 Dec night): the Brain judges, agents only automate, one phase at a time
The owner's rules: the laptop does automation only; all review is the Brain's (the owner's cloud Claude session); run only the agents a phase needs, so that tokens are not wasted.

| Phase | Work | Agents installed | Who judges |
|---|---|---|---|
| 1 References (S3) | 134 Flow image prompts (`PHASE1_REFERENCES.md`) | **none** | owner picks, Brain verdict |
| G1 Screenplay | punch-up and canon pass | none (done in the Brain) | Brain, then owner |
| 2 Voices + Day-0 (S4, Day-0) | auditions via `el_capped.py`; V1-V5 on Vids (Omni 1.2, 1080p); C, K tests | 06 sound, 08 qc-inspector | Brain reads `EXEC_REPORT` |
| 3 Frames + animatic (S5-S6) | frames with stacks; animatic | + 07 editorial-post | Brain (frame packs), owner (timing) |
| 4 Clips, voices, sound (S7-S9) | clips per sequence | + 10 production-office, 11 librarian | Brain on FLAGs, owner |
| 5 Build, review, release (S10-S12) | drafts, seams, finals, cut-downs | the same | Brain, then owner |

- **Not installed in v1.1:** 01 canon-keeper, 02 story-dialogue, 03 prompt-smith, 04 action-unit, 05 look-design, 09 red-team. The Brain does their work. Where `AGENT_TASK_MAP.csv` or `SPAWN_BRIEFS.md` names one of them, the DIRECTOR packs the same inputs for the owner to send to the Brain. Install one only if the owner says so.
- **Running agents:**
  - At most 2 at a time, never two heavy jobs together.
  - One brief, one reply of at most 300 words, then the agent is done; it is not kept running.
- **No talking between agents.**
  - Never enable agent teams, and never let one agent message another.
  - The DIRECTOR passes on only the lines a next agent needs, never a whole reply.
  - Agents write only to their own `media\<dept>\` folder and never read `DIARY.md` or another agent's folder.
- **Model and effort per agent** are set in its file's frontmatter: `model:` (opus, sonnet or haiku) and `effort:` (opus high, sonnet medium, none for haiku). Model is honoured by every version. Effort is honoured only where the installed Claude Code version supports it. Check it once at the first install, and never set the variable `CLAUDE_CODE_EFFORT_LEVEL`, which overrides it.
- **The DIRECTOR's own session:** Opus at effort high; medium for long repetitive browser loops once they run cleanly; never max (the judging is done in the Brain). Keep the `<ROOT>` `CLAUDE.md` short, because every turn and every agent pays for it.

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

## B86 (owner, 9 Dec): names, own memory, one at a time
Every agent has a name. Call it by its technical name (left); the name is how the owner and the reports speak of it.

| # | Call as | Name | Why the name | Memory file |
|---|---|---|---|---|
| 01 | canon-keeper | Vyasa | wrote the story down | `AGENTS/memory/01_vyasa.md` |
| 02 | story-dialogue | Sauti | first told the story aloud | `AGENTS/memory/02_sauti.md` |
| 03 | prompt-smith | Maya | built the Maya Sabha | `AGENTS/memory/03_maya.md` |
| 04 | action-unit | Drona | teacher of every weapon | `AGENTS/memory/04_drona.md` |
| 05 | look-design | Chitrasena | master of the arts | `AGENTS/memory/05_chitrasena.md` |
| 06 | sound | Tumburu | the singer | `AGENTS/memory/06_tumburu.md` |
| 07 | editorial-post | Sutradhar | holds the threads of the show | `AGENTS/memory/07_sutradhar.md` |
| 08 | qc-inspector | Sanjaya | divine sight, sees every detail | `AGENTS/memory/08_sanjaya.md` |
| 09 | red-team | Vidura | tells the truth no one wants | `AGENTS/memory/09_vidura.md` |
| 10 | production-office | Dhaumya | kept the days and dues | `AGENTS/memory/10_dhaumya.md` |
| 11 | librarian | Shuka | remembered every word | `AGENTS/memory/11_shuka.md` |

Rules (owner): an agent is called only when its job comes; never two at once; it reads its memory first, does the one job, adds at most 3 lines to its memory, reports to the DIRECTOR and stops. The DIRECTOR copies those lines into `BRAIN_SEED/LAPTOP_LOG.md`. Effort: opus agents medium, sonnet low, Sanjaya high (the frame audit). The 7 agents of the Gemini Bible are not installed (token burn, B85).

