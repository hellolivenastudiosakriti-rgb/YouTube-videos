# महाभारत त्रयी — BORI Critical Edition Film Project
**AI hyper-realistic trilogy · har dialogue BORI Critical Edition (CE) se cite kiya hua · zero character drift ke liye ek locked look-bible · ek 2:54 ka ghoshna trailer jiska har frame aur har shabd film ka hi hai**

## Status — 30 Nov 2026
| | Part I · प्रतिज्ञा और सभा | Part II · वन और शंख | Part III · कुरुक्षेत्र और स्वर्गारोहण | Total |
|---|---|---|---|---|
| Chapters (YouTube episodes) | 7 | 8 | 10 | **25** |
| Runtime (from the scripts) | 180:35 | 185:05 | 238:05 | **603:45 (≈10 h 4 min)** |
| Clips to generate in Google Flow (incl. auto alt-takes) | 1,785 | 1,812 | 2,417 | **6,014** |
| VO characters for ElevenLabs | 33,680 | 45,002 | 97,958 | **176,640** (1,358 lines) |
| Characters (of them speaking) | 85 (58) | 65 (51) | 77 (41) | **144 (94)** |
| Looks / reference sheets | 139 / 132 | 93 / 89 | 99 / 93 | **256 / 240** |
| Extras sheets · creature sheets | 19 · 16 | 22 · 10 | 20 · 18 | **33 · 29** |
| Locations (master plates) | 49 | 34 | 31 | **88** |

**Trailer TRL01 "प्रश्न" (2:54):**

| Item | Count |
|---|---|
| Film clips pulled | **64** |
| New clips | **4** (title plate + slow-motion paasa) |
| Lines, all cut from the film's own VO takes | **25** |
| New VO characters | **0** |
| Cards | **8** |
| New Flow Music cues | **7** |
| Cut-downs | **4** (60 · 30 · 15 · 6 s) |
| English and Hindi subtitles | `.srt` |

**Checks**
* 306 scenes (298 film + 8 trailer). `tools/mbx.py compile` gives **0 problems**.
* Zero-drift audit `tools/mbx.py audit`: **0 drift**.
  * Every look, extra, creature, location, music cue, SFX and voice is used exactly where the bibles say.
  * The trailer uses **0 sheets or places the film does not**.

**Audio**

| Source | What | Count / length |
|---|---|---|
| Google Flow Music | theme masters | 17 (46:00) |
| Google Flow Music | scene cues | 235 (384:00) |
| Google Flow Music | trailer cues | 7 (2:45) |
| — | deliberate silences | 10 film + 4 trailer |
| ElevenLabs Music | Sanskrit-chant cues only | 4 (3:25) |
| ElevenLabs SFX | effects (incl. 45 seamless loops, 6 trailer hits) | 144 |
| ElevenLabs voices | locked VOX IDs | 109 |

Totals regenerate in `04_Production/05_Scene_Index_GENERATED.md` → "Audio totals".

## Shuru kahan se (start here)
0. **19 Dec 2026 se naya kaam: `00_START_HERE_HANDOFF.md` sabse pehle padho.** Parva 1–4 ka CE read → `01_Research/02_Master_Read_P01-04/`, CE-only bibles → `01_Research/03_Master_Bibles_P01-04/`, scene spines → `01_Research/04_Scene_Spine_P01-04/`, design registers → `05_Design_Registers_P01-04/`. Neeche wali list purane track (30 Nov – 10 Dec) ki hai.
1. **Kahani aur tathya:** `02_Master_Bible/` (parva-dar-parva) → `01_Research/01_BORI_FactCheck_CrossMatch_Report.md`.
2. **Production kaise chalega:** `04_Production/00_PRODUCTION_WORKFLOW.md` (12 stages, QC gates, trailer-first kram).
3. **Kaun, kahan, kya sunai dega:**
   * `01_Cast_and_Look_Bible.md` + `01b_Cast_Census_GENERATED.md` — har character, har look, har sheet, kis part se pehle.
   * `02_Location_Bible.md`
   * `03_Audio_Bible.md`
4. **Shoot:** `04_Production/Part1–3/` (25 scripts) → `04_Production/build/<chapter>_prompts.md` (Flow mein paste karne wale prompts) + `_vo.csv` (ElevenLabs).
5. **Trailer:** `04_Production/Trailer/TRAILER_BIBLE.md` → `TRL01_Trailer.md` → `build/TRL01_EDL.md`.
6. **Source text:** `SOURCES.md` (BORI CE kahan se aur kaise; text khud is project mein nahi).

## Folder map
| Path | Kya hai |
|---|---|
| `SOURCES.md` | BORI Critical Edition ka source (indology.info/bombay/mahabharata), attribution, lookup tool, kya repo mein nahi hai aur kyun |
| `01_Research/01_BORI_FactCheck_CrossMatch_Report.md` | Gemini ki 6 files vs BORI Sanskrit — scorecard, myth-busts, production guardrails |
| `02_Master_Bible/01…04` | Poori kahani parva-dar-parva (CE citations) + character registry aur world bible |
| `03_Screenplays/` | **v1** prose screenplays (pehla draft). Jahan bhi `04_Production` se farq ho, **v2 (04_Production) maanya hai** — neeche ki suchi dekhein |
| `04_Production/00_PRODUCTION_WORKFLOW.md` | Production pipeline step-by-step (image sheets → Flow clips → ElevenLabs → Flow Music → edit/mix), chapter table with hooks, trailer-first order, environment isolation, pending inputs |
| `04_Production/01_Cast_and_Look_Bible.md` | Locked face DNA (har character), har umar/costume ka LOOK, group sheets, extras, creatures |
| `04_Production/01b_Cast_Census_GENERATED.md` | Census per part + production order (kaunsi sheet kis part se pehle chahiye) — generated |
| `04_Production/02_Location_Bible.md` | Global style blocks + 88 location master plates |
| `04_Production/03_Audio_Bible.md` | Themes, scene cues, **trailer cues (§2b)**, SFX + trailer hits, voices, mix spec, tool reality check |
| `04_Production/05_Scene_Index_GENERATED.md` | Har scene: runtime, LOC, cast, CE source, hook; audio totals — generated |
| `04_Production/Part1/`, `Part2/`, `Part3/` | **25 shooting scripts** — scene by scene: meta (LOC/CAST/CE/HOOK/MUSIC/SFX), shot table, dialogue with CE citation per line, NOT-CE guardrails per chapter |
| `04_Production/Trailer/TRAILER_BIBLE.md` | Trailer ka design: concept, beat sheet, hit map, music map, title cards, colour script, "5000-crore look" ke 12 niyam, mix/delivery, cut-downs, spoiler + CE guardrails, production order, launch kit |
| `04_Production/Trailer/TRL01_Trailer.md` | Trailer ki shooting script — har shot ka TC aur film-clip SOURCE, har line ka `VO =` film take, EN/HI subtitles |
| `04_Production/Trailer/TRL_CUTDOWNS.md` | 60 · 30 · 15 · 6 s cut-downs (wahi shots) |
| `04_Production/Trailer/RUN_TRAILER_NOW.md` | **Trailer abhi banao** — 70 images → 68 clips → VO / SFX (bane hue) → Flow Music → edit → mix → upload, step by step |
| `04_Production/Audio/` | `VOICE_CASTING_LIBRARY.csv` (har trailer voice ka ElevenLabs Voice Library ID + 2 vikalp), `ledgers/` (har bani VO / SFX file ka janm-praman) |
| `04_Production/Legal/` | `RIGHTS_AND_PROVENANCE.md` (subscription, terms, ledger, authorship — kya sambhaalna hai), `DISCLAIMERS.md` (trailer 5 s, har episode 10 s, YouTube description, credits) |
| `04_Production/build/` | Compiled output (neeche ki table) |
| `04_Production/tools/mbx.py` | Compiler + census + zero-drift audit + trailer checks (sirf Python standard library) |
| `04_Production/tools/el_generate.py` | ElevenLabs: VO (`vo`), SFX (`sfx`), Voice Changer (`sts`) — har file ki ledger row ke saath |
| `04_Production/tools/provenance.py` | Flow / Flow Music se download hui files ka ledger (prompt + hash + plan + tareekh) |
| `04_Production/tools/mbh.py` | BORI CE lookup (`v 9.62.68`, `ch 10.8`, `g REGEX 10`) — BORI ka text repo mein nahi rakha (© BORI); `SOURCES.md` dekhein |

**`04_Production/build/`**

| File | Kya hai |
|---|---|
| `<chapter>_prompts.md` | Flow mein paste karne wale clip prompts + reference sheets |
| `<chapter>_shots.csv` | shot list |
| `<chapter>_vo.csv` | ElevenLabs lines |
| `cue_sheet.csv`, `sfx_usage.csv`, `vo_all.csv` | music, SFX aur saari VO |
| `usage_audit.md` | zero-drift audit |
| `TRL01_EDL.md` / `.csv` | trailer EDL |
| `TRL01_pull_list.csv` | 64 film clips, generation order |
| `TRL01_vo_pull.csv` | 25 film VO takes |
| `TRL01_subtitles_en.srt`, `TRL01_subtitles_hi.srt` | subtitles |
| `TRL01_CE_sources.md` | har line aur card ka shlok |
| `TRL01_cutdowns.csv` | cut-downs |
| `TRL01_sheets_needed.md` | trailer ke 70 reference images, prompts ke saath, pehli zaroorat ke kram mein |

## Rebuild / check
```bash
cd Mahabharata_Trilogy/04_Production
python3 tools/mbx.py all        # census + locations + compile (film + trailer)
python3 tools/mbx.py audit      # zero drift: unused / mis-listed looks, locations, cues, SFX, voices; trailer-only sheets
python3 tools/mbx.py audit --fix   # rewrite PARTS and USED IN from the scripts
```

## Script conventions
* Dialogue line: `- L03 · KRS_B · VOX_13 · [tags] हिन्दी पाठ {CE 9.62.68}` — har line ke ant mein CE adhyāya.śloka, ya `{CREATIVE — …}`.
* `(V.O.)` narrator, `(O.S.)` off-screen, `VO (sky)` ākāśavāṇī. Narrator CE ke hisaab se badalta hai:
  * Part III mein Sañjaya.
  * 10.9.58 par uski divya-drishti jaane ke baad Vaiśampāyana (10.10 se).
  * Antim scene mein Sūta (18.5.26).
* Shot MODE:
  * `F2V` — sheet se first frame.
  * `ING` — ingredients, kai reference sheets.
  * `T2V` — text only: inlay / divine / wide.
  * `INS` — insert / title.
  * Trailer mein `PULL` (film clip) aur `GFX` (edit mein card).
* **Trailer line:** `{CE 2.60.7 · VO = P1C07S02 L05}` — text us film-line ka ansh hona chahiye. Compiler jaanchta hai, aur on-camera line ka sahi lip-sync take bhi chunta hai.
* Har chapter ke ant mein **NOT-CE guardrails** — kya screen par nahi aana chahiye (popular versions, star passages, Appendix, later tradition).

## v2 ne v1 (03_Screenplays) mein kya sudhaara — mukhya
1. Day 1: Śveta ka yuddh Appendix I No. 4 hai (CE nahi); CE mein Uttara Śalya ke haathon marta hai aur Śaṅkha bachaaya jaata hai (6.45.35–52).
2. Gadā-yuddh jheel par nahi — **Samantapañcaka** mein, Duryodhana ke prastaav par (9.54.4–7); jaangh ka ishaara Arjuna ki apni jaangh par thapki (9.57.18).
3. Kṛṣṇa ko Aśvatthāmā ki raat wali yojana Gāndhārī ke paas hi soojhi (9.62.66–68); 9.62 Janamejaya–Vaiśampāyana samvaad hai.
4. Aśvatthāmā ne maṇi **khud di** (10.15.27, 10.16.19) — kisi ne kaati nahi.
   * Draupadī: "guruputro gurur mama" (10.16.33).
   * Pāṇḍav samajh kar Draupadī-putron ke sir kaatna — CE nahi.
5. Sañjaya ki divya-drishti Duryodhana ki mṛtyu par samaapt (10.9.58).
6. Loha ka Bhīma **Duryodhana ne banwaaya** tha (11.11.27).
   * Bhīma: rakt "daanton-hothon se aage nahi gaya" (11.14.15).
   * Gāndhārī ki nazar se sirf nakhoon kharaab hue (11.15.7).
7. Striyon ko "rahasya na rakh sakna" shaap **12.6.10** mein hai, 11.27 mein nahi.
   * Abhishek Dhaumya aur Dhṛtarāṣṭra ne kiya (12.40.12–15).
   * Cārvāka bhikshu-roop rākṣasa tha, brāhmaṇ nahi (12.39.22–23).
8. Babhruvāhana ke baan se Arjuna ki "mṛtyu" = Bhīṣma ke chhal-vadh par **Vasuon aur Gaṅgā ka shaap** utaarna (14.82.8–20).
9. Svarga mein narak ki jhalak "chhal ke badle chhal" thi (18.3.14); kutta **Dharma** the, Yama nahi (17.3.16).
10. Aśvasena ka naam 8.66 mein nahi, par 9.60.35 mein Duryodhana leta hai.
11. Draupadī ke beton ke naam CE mein asangat (1.213.72–78 vs 1.90.82 vs 10.8.55–58) — cast bible mein note; dialogue mein pita ka naam nahi.
12. Gāndhārī vidhva nahi — unka look "mourning white" hai, "widow's" nahi.
13. Compiler ab kai underscore wale IDs (jaise `X_SOLDIER_PANDAVA`) bhi padhta hai; isse 5 chhupe PARTS-gap pakde gaye aur theek hue.
14. Part III ke title par Gītā ka pehla shlok **"धर्मक्षेत्रे कुरुक्षेत्रे…" (6.23.1)** ab film mein hai — pehle chhoot gaya tha. Dhṛtarāṣṭra ka "सब कुछ बताओ" ab sahi shlok **6.15.72** cite karta hai ("शुरू से" CE mein nahi tha).

## Source of truth
BORI Critical Edition, electronic text:
* © Bhandarkar Oriental Research Institute, Pune.
* Typed by the BORI team, collated by Prof. John D. Smith.
* Contents: 18 parvas, constituted text + star passages + Appendix I.

Download link, attribution aur lookup: **`SOURCES.md`**.

## Pending inputs from you (Captain)
1. **12 character reference images** + naam → LOOK IDs se map karke DNA lock karna.
2. **Kathadeep workflow MD** — abhi tak mila nahi; dobara bhejein, to merge kar doonga.
3. **Prologue file** → Part I cold open se jodna.
4. Sabhā ke paase ka design: vibhītaka (Vedic) ya sone-vaiḍūrya (Virāṭa 4.6.1). Default vibhītaka — trailer ka pehla aur aakhri shot yahi paasa hai.
5. Launch se pehle licence check:
   * Flow Music ki commercial terms.
   * ElevenLabs Music film/TV use (self-serve terms se bahar — isiliye sirf 4 cues).
   * ElevenLabs voice plan (≈1.77 lakh characters; retakes ke saath ~2–3×).
6. Trailer card par "समीक्षित संस्करण (Critical Edition) पर आधारित" hai. BORI ka naam card ya credits mein lagane se pehle BORI se attribution wording confirm karein.
