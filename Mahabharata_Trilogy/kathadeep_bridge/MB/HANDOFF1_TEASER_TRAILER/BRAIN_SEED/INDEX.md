# BRAIN · INDEX: what is where
id: HT1-BRAIN-INDEX · version: 1.6 · date: 2026-12-06 · status: READY

Kept by the librarian. One line per place. "kit" = `<MB>\HANDOFF1_TEASER_TRAILER\` with `<MB>` = `<ROOT>\HT1\Mahabharata_Trilogy\kathadeep_bridge\MB` (v1.1 layout, START_HERE); read-only except by check_kit.py.

| Need | Where |
|---|---|
| First actions | kit `START_HERE.md`; the teaser path now: kit `TEASER_NOW.md` (B41) |
| Shots, final prompts | kit `SEQ_*\shots.csv`; camera, light, stacks: kit `CINEMA_CRAFT\shot_design.csv` |
| Continuity | kit `CINEMA_CRAFT\CONTINUITY_PROTOCOL.md`, `scene_dna.csv`; kit `continuity.csv` |
| Words | kit `lines.csv`, `cards.csv`, `lexicon.csv`, `voices.csv`; dubs: kit `DUBS\` |
| Rules | kit `CINEMA_CRAFT\GRAND_LOOK.md` (B59), `CANON_POLICY.md`, `LOOK_BIBLE.md`, `SOUND_BIBLE.md`, `ACTION_BIBLE.md`, `QC_SPEC.md`, `BUILD_SPEC.md`, `RELEASE.md` |
| Risks and gates | kit `RISK_REGISTER.md`, `GATES_REPORT.md`, `CHECK_REPORT.md` |
| Money | kit `CAPACITY_T.md`, `COSTS.md`, `cost_ledger.csv`; ledgers in `media\` (vids, flow, elevenlabs) |
| Tests | kit `DAY0_TESTS.md` and `.csv` (36 tests) |
| Crew | kit `AGENTS\` (roster, charter, protocol, briefs, task map); installed per phase in `<ROOT>\.claude\agents\` (`00_ROSTER.md` §v1.1) |
| Tools | kit `tools\` (check_kit, build_edit, seam_check, storyboard, qc_clip, el_capped; README) |
| Phase 1 | kit `PHASE1_REFERENCES.md`, `PHASE1_BATCHES.csv`; `tools\review_pack.py`; takes in `media\refs\`, packs and verdicts in `media\review\` |
| Media | `<MB>\media\`: refs, review, portraits, sheets, plates, frames, clips, voice, stt, sfx, music, builds, seams, pages; picks.csv, qc_log.csv, grade_trims.csv |
| Agent outputs | `media\` canon, lines, look, prompts, action, redteam, qc (logged in `INBOX.md`) |
| Quarantine | `media\_quarantine\<date>\NOTE.md` (never deleted without the owner) |
| Local secrets | `media\voice_ids.local.csv` and the key file: local only, never read by agents, never zipped |
| Owner decisions | repo `NOW.md` (1 Dec list never edited; 5 Dec list U1-U7) |
| Source text | BORI CE e-text (lookup tool in the repo: `04_Production/tools/mbh.py v 2.60.7`); Hindi translation: repo `01_Research/anuvad_hi/` |

## BRAIN files
| File | What |
|---|---|
| `STATE.md` | stage, done, blocked, next five actions (≤ 3 KB) |
| `DECISIONS.md` | decisions with date and reason |
| `DECISIONS_1.md` | B01-B33, moved unchanged from `DECISIONS.md` |
| `DECISIONS_2.md` | B34-B46, moved unchanged from `DECISIONS.md` |
| `DECISIONS_3.md` | B47-B58, moved unchanged from `DECISIONS.md` |
| `CANON.md` | canon policy, source tags, licence, translation QA, rulings |
| `ASSETS.csv` | every asset with its status |
| `LESSONS.md` | failure catalogue (MB2 §8) plus our lessons |
| `GLOSSARY.csv` | ids and terms |
| `CHANGELOG.md` | dated changes |
| `DIARY.md` | 3 lines per agent call |
| `INBOX.md` | agent outputs waiting for the DIRECTOR |
