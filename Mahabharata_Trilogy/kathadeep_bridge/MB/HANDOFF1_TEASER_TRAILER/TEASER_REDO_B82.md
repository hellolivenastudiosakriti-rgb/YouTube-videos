# TEASER REDO · B82 · the owner's storyboard review (8 Dec, evening)
id: HT1-TEASER-REDO-B82 · version: 1.0 · date: 2026-12-08 · status: READY

Row = the row number on STORYBOARD_TEASER.html. The shots.csv prompts of these shots are new (B82): pull first. Every prompt keeps FRAME_RULES §1 (the scene block, the shot line, the shots.csv prompt pasted exactly). "Edit" = Flow edit of the current frame of that row: keep everything, change only what is written. One Flow job at a time (rule 6).

## The hall's story state (owner, B82)
- Rows 2-8 (the game is on): only **two players** sit at the board, face to face: Yudhishthira screen-left, Śakuni screen-right. The four brothers sit behind Yudhishthira; Duryodhana and Duḥśāsana stand behind Śakuni. Nobody sits at the corners.
- From row 10 (the game is over): **nobody sits at the board.** It lies empty with only the two dice. The Kauravas stand at the screen-right edge, fully dressed.
- Every hall frame shows the same sunken court, three steps down, carpet and low board, as the row-5 master. Never a throne, raised platform or stairway behind a player.

## Orders, in this order
| # | Row | Shot | What is wrong (owner) | Do | Refs (first = geography) |
|---|---|---|---|---|---|
| 1 | 5 | HALL-12 | four people at the board's corners; row 6 does not match | **Edit** row 5: change only the people at the board, so it matches the story state above. This is the new master. | row-5 frame |
| 2 | 4 | HALL-02 | a raised platform behind Śakuni that row 5 does not have | **New** from the new shots.csv prompt | new HALL-12; SHK_B; OBJ_DICE; OBJ_DICE_BOARD |
| 3 | 6 | HALL-03 | a carved table; seats differ from row 5 | **New**, the mirror of row 4: Yudhishthira opposite Śakuni at the same low board | new HALL-12; new HALL-02; YUD_D; BHM_D; ARJ_D |
| 4 | 16 | HALL-15 | people sit playing at the board after the game | **Edit** row 16: remove everyone at the board; leave the two dice; the Kauravas stand dressed at the screen-right edge | row-16 frame; new HALL-12 |
| 5 | 17 | HALL-16 | the five vanish; not close enough | **New**: chest-up close-up, 85 mm f/1.8, eye level; the five as soft dark shapes seated far behind at screen-left; her hair black as her portrait | new HALL-15; DRP_C |
| 6 | 19 | HALL-08 | new players at the board behind Bhīma | **Edit** row 19: remove everyone at the board; across the court Duḥśāsana and Duryodhana stand fully dressed; the kings dressed | row-19 frame; new HALL-15; BHM_D; DUR_C |
| 7 | 27 | FLD-05 | big head, bad hands, cartoon look | **New** from the new prompt (true proportions, real skin and metal) | FLD-07; ARJ_H; KRISHNA; OBJ_CHARIOT_ARJUNA |
| 8 | 28 | FLD-06 | the chariot has no Arjuna | **Edit** row 28: add Arjuna sunk on the rear platform under the canopy, head bowed, soft focus, as in the new row 27 | row-28 frame; new FLD-05; ARJ_H |

## The audit (agent 08, after EVERY pick)
`python tools\storyboard.py --audit TEASER --embed` → `media\pages\AUDIT_TEASER.html`. Each row shows master · before · THIS · after with STORY_STATE.csv's must and must-not lines. One NO = REDO (write the line in status.csv). The maker never audits its own frame. After the eight orders, audit **all 30 rows** again, not only these eight: a new master can break an old neighbour (rows 2, 3, 8, 10, 13).
