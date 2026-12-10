# CHECK_REPORT: execution-readiness test of Handoff 1
id: HT1-CHECK · version: 1.1 · date: 2026-12-05 · status: READY

Written by `tools/check_kit.py` from the files on disk. 215 files; 82 shots, 36 lines, 91 assets, 55 sounds.

| check | result | problems |
|---|---|---|
| every file has an id/version/date/status header | **PASS** | - |
| all MB2 columns filled in every shot row | **PASS** | - |
| prompts are final (MB2 grammar, no placeholders, no banned words) | **PASS** | - |
| every ref and [TAG] exists in assets.csv | **PASS** | - |
| clip lengths legal; ON lines fit their clips; speakers cast | **PASS** | - |
| every sound id has a sound row | **PASS** | - |
| every line carries a CE source and a flag (no M) | **PASS** | - |
| edit plans and cut-downs add up; every line and sound exists | **PASS** | - |
| no key, e-mail, voice id or device id in any file | **PASS** | - |
| markdown files under 12 KB (data CSVs may be larger) | **WARN** | 8: BRAIN_SEED/CHANGELOG.md 13.6 KB; BRAIN_SEED/DECISIONS.md 24.6 KB; BRAIN_SEED/FIX_PACK_8DEC.md 13.4 KB; BRAIN_SEED/FIX_RESULTS_8DEC.md 23.5 KB; SEQ_HALL/screenplay.md 29.1 KB; TEASER_NOW.md 12.5 KB; TEASER_PREVIEW.md 12.1 KB; TEASER_PROMPTS_HI_B92.md 99.5 KB |
| agent files are valid subagents (frontmatter, least privilege, sections) | **PASS** | - |
| crew complete (11 agents, roster, task map) and BRAIN seed present | **PASS** | - |
| cinema craft: camera, light, DNA, grade, make order and reference stacks resolve | **PASS** | - |
| Phase 1: every reference once, in dependency order (137 prompts, 23 batches) | **PASS** | - |
| craft v2: joins, speeds, continued takes, L-cuts, overlays, 9:16 twins and slow motion follow the rules | **PASS** | - |

Verdict: **READY**
