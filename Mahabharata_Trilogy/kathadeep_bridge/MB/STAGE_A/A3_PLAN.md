# A3_PLAN: stages, files, first calendar, agent roster
id: MB-A3 · version: 1.1 · date: 2026-12-05 · status: READY

## 1. Two tracks, two handoffs (owner update 5 Dec)
| Track | Step | Files |
|---|---|---|
| **T: teaser and trailer (Handoff 1)** | T1 | CANON_POLICY, the cast and assets of the teaser and trailer (all except Kṛṣṇa newly designed), voices, LOOK, SOUND and ACTION essentials |
| | T2 | AGENTS/ (00_ROSTER, 00_DIRECTOR, BRAIN_PROTOCOL, SPAWN_BRIEFS, 01-11), AGENT_TASK_MAP.csv |
| | T3 | DAY0_TESTS.md, START_HERE.md |
| | T4 | SEQ_TEASER/ (90 s), SEQ_TRAILER/ (TRL01), cut-downs, dub scripts, release notes |
| **R: research (here)** | R1 | full Hindi translation `01_Research/anuvad_hi/`, in parva order: Film 1's source (Ādi, Sabhā) first |
| | R2 | full character register (CE speakers, named persons, roles, animals) |
| | R3 | script strengthening per film once its source is translated |
| **Handoff 2: films** | B, E, F, G | remaining foundations, then 3-8 min sequence packs in production order (about 33 / 34 / 43 at today's runtime) |

Only `shots.csv` and the translation files may exceed 12 KB.

## 2. First calendar (MB2 calculator) [E]
**Monthly capacity**
- Flow: 10,000 credits ÷ 3 per second (Omni 1.2 [E]) = 3,333 raw s.
- Vids: 2,000 raw s [?].
- Total: 5,333 raw s.

**Raw seconds per final second**
- Dialogue: r/u = 1.25/0.9 = 1.39.
- Action: 2.0/0.55 = 3.64.
- So one month = **64 min of dialogue picture or 24 min of action**.

| Block | Minutes (dialogue + action) | Clips | Raw s | Flow credits | Vids s | Months | Ready |
|---|---|---|---|---|---|---|---|
| Day-0, teaser, TRL01 | 1.5 + 3 | ~120 | ~900 | ~1,700 | ~340 | 0.5 | teaser ~20 Dec; TRL01 early Jan 2027 |
| Film 1 | 165.6 + 15 | 2,134 | 17,071 | 32,000 | 6,400 | 3.2 | P1C01 mid-Jan; done ~end Mar 2027 |
| Film 2 | 170.1 + 15 | 2,181 | 17,446 | 32,700 | 6,540 | 3.3 | ~mid-Jul 2027 |
| Film 3 | 168.1 + 70 | 3,660 | 29,280 | 54,900 | 10,980 | 5.5 | ~end Dec 2027 |
| **Total** | 608 | ~8,100 | ~64,700 | ~121,000 | ~24,300 | **~12.5** | |

**Accounts W1-W4**
- Each account gives about 1,333 raw s a month (about 16 min of dialogue picture or 6 min of action).
- Sequences are assigned whole: one account and one platform each.
- Hero sequences go to Vids (about 37% of raw seconds).

**Hero and support shots**
- Hero, about 15% of shots: 8-10 s, 2-3 takes.
- Support: 6 s, 1-2 takes, establishing clips reused with a new crop or time of day.

**Not a limit:** voices are about 215k characters for the whole trilogy [E].

**Day-0 updates:** c, Vids charging, action r, u for 3-4 s cuts, operator clips per hour. CAPACITY_PLAN recomputes all of this.

**If Ultra is bought:**
- Months = raw seconds needed ÷ (5,333 + Ultra credits ÷ 3) per month.
- Example: 25,000 extra credits a month [?] gives 13,667 raw s a month, so the 3 films take about 4.7 months instead of 12.
- Every extra hour of war action costs about 2.5 months at today's capacity, or about 1 month with that Ultra example [E].

**Teaser and trailer budget:** generous, with 3-4 takes per hero shot, about 4,000-6,000 credits in December [E]. They are real film shots and are reused in the films.

## 3. Proposed agent roster (11 + DIRECTOR)
| # | Agent | Mission | Model | Called when |
|---|---|---|---|---|
| 00 | DIRECTOR (main session) | drives browsers, spends, publishes, talks to the owner, merges agent files | inherit | always |
| 01 | CANON_KEEPER | checks lines, cards and captions against the CE; sets flags; vetoes non-canon | opus | each pack before frames; line edits |
| 02 | STORY_DIALOGUE | repairs lines (8-15 words, trims, ADR), keeping meaning and source | opus | failed fit, readback or owner note |
| 03 | PROMPT_SMITH | final prompts; lints MB2 §7-8; rewrites after refusal (twice, then the shot changes) | sonnet | pack intake, refusal, drift |
| 04 | ACTION_UNIT | action grammar; turns Day-0 and execution results into set-piece shot lists | opus | Day-0 report; action sequences |
| 05 | LOOK_DESIGN | portrait and plate prompts, costume phases, grade tags, continuity | sonnet | S3, new phase, grading |
| 06 | SOUND | auditions, STS/TTS manifests, SFX, ambience and music cues, mix spec | sonnet | S4, S8, S9 |
| 07 | EDITORIAL_POST | assembly, titles, subtitles, 16:9 and vertical masters, cut-downs | sonnet | S6, S10, S12 |
| 08 | QC_INSPECTOR | automatic checks on every clip and build (counts, freeze, black, sync, words, loudness); flags only | haiku | each download batch and build |
| 09 | RED_TEAM | independent review: canon, faith and policy, continuity, failure catalogue | opus | before owner gates and publishing |
| 10 | PRODUCTION_OFFICE | ledger, credits per account, calendar, licence log, releases | haiku | each spend batch; weekly |
| 11 | LIBRARIAN | Brain Keeper and Token Steward: digest, STATE ≤3 KB, compaction, token cost per file; proposes quarantine, never deletes | sonnet | session start and end; weekly |

- **Makers and checkers:** 01 checks 02; 09 checks 03, 04 and 05; 08 checks 06 and 07.
- **Limits:** at most 2 heavy jobs at once, and no agent gets browser tools.
- **Access (U7):** 06 SOUND and 08 QC call ElevenLabs only through a local wrapper with a character cap per task and a ledger. Flow, Vids and Flow Music stay with the DIRECTOR.
- **Install:**
  1. The Brain writes the files (T2).
  2. The owner copies `AGENTS/` to `D:\KathaDeep\.claude\agents\`.
  3. Claude Code loads them in a new session; `/agents` lists them.
  4. The DIRECTOR runs each agent's smoke test.
- **Why 11 agents:** 11 merges two roles that share the same files and trigger. Veto cost: split into two haiku agents.
