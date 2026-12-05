# AGENTS · BRAIN_PROTOCOL: shared memory
id: HT1-BRAIN-PROTOCOL · version: 1.1 · date: 2026-12-05 · status: READY

`<MB>\BRAIN\` (v1.1 layout in `START_HERE.md`) is the crew's memory (seeded from `BRAIN_SEED\`). Agents have no memory between calls; the BRAIN is how today's agent knows what yesterday's agent learned.

| File | Holds | Writes | Rule |
|---|---|---|---|
| `INDEX.md` | where everything is | librarian | one line per folder or key file |
| `STATE.md` | stage, next gate, spend left, blockers | production-office | ≤ 3 KB; overwrite, do not append |
| `DECISIONS.md` | decisions with date and reason (owner's and the Brain's) | DIRECTOR only | append-only; never edit an old line (the owner's 1 Dec list lives in NOW.md) |
| `INBOX.md` | agent outputs waiting for the DIRECTOR | DIRECTOR; librarian closes | one line per output: date · agent · path · OPEN, MERGED or RETURNED |
| `CANON.md` | canon rulings and escalations | canon-keeper | append-only, with CE refs |
| `ASSETS.csv` | every asset and its status (TO_MAKE, MADE, LOCKED) | look-design | LOCKED rows change only by owner decision |
| `LESSONS.md` | what went wrong and the fix | any agent via the DIRECTOR | one line per lesson |
| `GLOSSARY.csv` | terms and ids | librarian | — |
| `CHANGELOG.md` | dated changes to the kit and BRAIN | librarian | — |
| `DIARY.md` | 3 lines per agent call (done, learned, next) | every agent | append-only |

## Read order for any agent
`INDEX.md` → `STATE.md` → its own reading list (at most 5 files). Grep before reading a large CSV; read only the rows you need. Never paste whole CSVs into a reply.

## Diary format (`DIARY.md`, 3 lines per call)
```
2026-12-07 · look-design · S5 SQ_HALL
done: 11 frames checked; 9 PASS, 2 FIX (HALL-04 lamp count, HALL-09 tilt) → media\look\frame_check_2026-12-07.csv
learned: the frame stack with the master first holds the crystal arches; without it they turn to stone
next: re-check HALL-04 and HALL-09 variants
```

## Inbox
Agents write only to their own output folders (`media\<dept>\`, see each agent's Outputs). The DIRECTOR logs each reply's file in `INBOX.md`, merges what is accepted (for example a repaired line into `lines.csv`, then `check_kit.py`), and marks it MERGED or RETURNED with the reason. Nothing reaches the kit or the owner without passing through the inbox.

## Compaction
- `STATE.md` is overwritten, never appended: stage, done, blocked, next five actions.
- `LESSONS.md` keeps one line per lesson; when two lessons say the same thing, the librarian merges them and notes it in `CHANGELOG.md`.
- MERGED and RETURNED inbox lines older than 7 days move to `INBOX_<month>.md`.

## Token stewardship
- The librarian names the 3-5 files each agent needs today in `STATE.md` ("today's files").
- Replies are at most 300 words; long outputs go to files and the reply gives the path.
- Old diary lines move to `DIARY_<month>.md` when `DIARY.md` passes 30 KB.

## Never in the BRAIN
Keys, voice ids, e-mails, passwords, device ids, personal names of real people. The BRAIN may be zipped for the Brain session; check_kit's secret scan runs on it too.
