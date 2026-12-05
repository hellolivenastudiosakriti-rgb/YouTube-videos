# COSTS: what the teaser, the trailer and the film really cost
id: HT1-COSTS · version: 1.1 · date: 2026-12-05 · status: READY

The owner's order (5 Dec, night; B36): log every cost, so the owner knows what the teaser, the trailer and each Part really cost. One row per spend goes in `cost_ledger.csv`.

## How it is counted
- **Fixed costs (subscriptions):**
  - Claude (2 accounts);
  - Google (Flow, and Vids on W1-W4);
  - ElevenLabs Creator;
  - the VPS;
  - anything else.

  Each month's bills are shared out by that month's work (teaser, trailer, Part 1 …).
- **Usage (units):** Claude tokens, ElevenLabs characters, Flow credits and Vids seconds. They show how much of each plan the work used. Under a subscription, tokens cost nothing extra; they tell us when a bigger plan or another month is needed.
- **Money:** in rupees, as billed, tax included.
- **Tags:** [V] = from a bill, a dashboard or a ledger. [E] = estimate.

## Where the numbers come from (no tokens spent)
| Pot | Source | Who |
|---|---|---|
| Claude tokens | `python tools\token_usage.py --csv media\token_log.csv`, once a week | laptop for its sessions; Brain for its own |
| ElevenLabs | `el_capped.py` ledger and the account page | laptop |
| Flow credits | the credits page, before and after each sequence | laptop or owner |
| Vids seconds | each account's usage page | owner |
| Bills | invoices: one PDF per plan per month (`PROOF/README.md`) | owner |

## So far [V], as of 5 Dec night
| Pot | Used | Notes |
|---|---|---|
| Claude, Brain cloud session (30 Nov-5 Dec) | 810 calls; 1.97 M output tokens; 4.35 M cache-write; 183 M cache-read | Covers the film scripts and HT1. Laptop sessions are not counted yet. |
| ElevenLabs (cycle to 29 Dec) | 26,655 of 222,669 characters | 1,708 by the Brain (auditions, demos, checks; per-call ledger `04_Production/Audio/ledgers/S4_brain_el_ledger.csv`); 5,902 on 30 Nov for the old trailer (VO 1,249 + SFX 4,653) |
| Flow, Vids | 212 Phase 1 images; no video yet | Image mode costs no credits (`CAPACITY_T.md`) |

The account counter updates a few minutes late, so a reading right after a run can be short. The per-call ledger is exact; both show 1,708 for the Brain.

## Budget per Part [E]
The real limit is video seconds, not money. The film scripts need, with alt takes:

| Part | Clips | Video seconds | Months at today's plans | VO characters |
|---|---|---|---|---|
| Teaser + trailer | 75 shots | 1,348 (+130 ALT) | under 1 | about 7,500, plus STS |
| Part 1 | 1,785 | 13,846 | 2.6 | 33,680 |
| Part 2 | 1,812 | 14,150 | 2.7 | 45,002 |
| Part 3 | 2,417 | 18,154 | 3.4 | 97,958 |

"Today's plans" means Vids at 2,000 s a month plus Flow at about 3,333 s a month (10,000 credits at about 3 credits a second). So each Part costs about that many months of the whole subscription stack, plus any top-ups. The whole trilogy is about 8.7 months at today's plans.

## Waiting on the owner
For each item, the monthly price and the start date:
- Claude account 1;
- Claude account 2;
- the Google plan(s) behind Flow and Vids;
- ElevenLabs Creator;
- the VPS, and what it runs;
- anything else (music, storage, domain).
