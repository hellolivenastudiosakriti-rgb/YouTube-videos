# COSTS: what the teaser, the trailer and the film really cost
id: HT1-COSTS · version: 1.2 · date: 2026-12-05 · status: READY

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

## Prices (the owner's approximate figures, 5 Dec) [E until the bills come]
Rupee prices move with the dollar. Replace each with the bill amount once the invoice is in `PROOF/`.

| Plan | Accounts | Price | Per month |
|---|---|---|---|
| Claude | 2 | about ₹2,000 a month each | ₹4,000 |
| Google AI Pro (Flow, Vids) | 4 (W1-W4) | ₹3,500 a year each, paid once a year (list price about ₹1,950 a month) | about ₹1,167 |
| ElevenLabs Creator | 1 | about ₹2,000 a month | ₹2,000 |
| VPS | 1 | not known yet | ? |
| **Known total** | | | **about ₹7,167 a month + the VPS** |

## So far [V], as of 5 Dec night
| Pot | Used | Notes |
|---|---|---|
| Claude, Brain cloud session (30 Nov-5 Dec) | 810 calls; 1.97 M output tokens; 4.35 M cache-write; 183 M cache-read | Covers the film scripts and HT1. Laptop sessions are not counted yet. |
| ElevenLabs (cycle to 29 Dec) | 27,291 of 222,669 characters | 2,344 by the Brain (auditions, demos, checks, the Dhṛtarāṣṭra re-audition; per-call ledger `04_Production/Audio/ledgers/S4_brain_el_ledger.csv`); 5,902 on 30 Nov for the old trailer (VO 1,249 + SFX 4,653) |
| Flow, Vids | 212 Phase 1 images; no video yet | Image mode costs no credits (`CAPACITY_T.md`) |

The account counter updates a few minutes late, so a reading right after a run can be short. Voice Design returns no cost with its answer: its 160 characters come from the counter after the run (27,291 − 26,655 = 636 = 476 per-call + 160).

## Budget per Part [E]
The real limit is video seconds, not money. Corrected on 5 Dec (B41): Google AI Pro gives **1,000 Flow credits a month per account** [V plan terms], so W1-W4 make about 4,000 credits, not 10,000. Unused credits do not roll over.

"Today's plans" means Vids at 2,000 s a month (500 s × 4) plus Flow at about 1,333 s a month (4,000 credits at about 3 credits a second [E]): about 3,333 s of video a month. Money is the known total above, ₹7,167 a month, plus the VPS.

| Part | Clips | Video seconds | Months | Money (fees for those months) | VO characters |
|---|---|---|---|---|---|
| Teaser + trailer | 75 shots | 1,348 (+130 ALT) | under 1 (0.4) | one month of fees: about ₹7,200 | about 7,500, plus STS |
| Part 1 | 1,785 | 13,846 | 4.2 | about ₹29,800 | 33,680 |
| Part 2 | 1,812 | 14,150 | 4.2 | about ₹30,400 | 45,002 |
| Part 3 | 2,417 | 18,154 | 5.4 | about ₹39,000 | 97,958 |
| **Three Parts** | 6,014 | 46,150 | **13.8** | **about ₹99,200** | 176,640 |

ElevenLabs characters are not the limit (222,669 a month). The old figure (8.7 months for the trilogy) assumed 10,000 Flow credits and was wrong.

## Waiting on the owner
- The VPS: its monthly price and what it runs.
- The bills (one PDF per plan per month) to replace the approximate prices.
