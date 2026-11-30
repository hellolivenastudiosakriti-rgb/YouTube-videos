# महाभारत त्रयी — BORI Critical Edition Film Project
**AI hyper-realistic trilogy · har dialogue BORI Critical Edition (CE) se cite kiya hua · zero character drift ke liye ek locked look-bible**

## Status — 30 Nov 2026
| | Part I · प्रतिज्ञा और सभा | Part II · वन और शंख | Part III · कुरुक्षेत्र और स्वर्गारोहण | Total |
|---|---|---|---|---|
| Chapters (YouTube episodes) | 7 | 8 | 10 | **25** |
| Runtime (from the scripts) | 180:35 | 185:05 | 238:05 | **603:45 (≈10 h 4 min)** |
| Clips to generate in Google Flow (incl. auto alt-takes) | 1,785 | 1,812 | 2,417 | **6,014** |
| VO characters for ElevenLabs | 33,680 | 45,002 | 97,866 | **176,548** (1,357 lines) |
| Characters (of them speaking) | 85 (58) | 65 (51) | 77 (41) | **144 (94)** |
| Looks / reference sheets | 139 / 132 | 93 / 89 | 99 / 93 | **256 / 240** |
| Extras sheets · creature sheets | 19 · 16 | 22 · 10 | 20 · 18 | **33 · 29** |
| Locations (master plates) | 49 | 34 | 31 | **88** |

* **298 scenes**, compiler `tools/mbx.py compile`: **0 problems**. Zero-drift audit `tools/mbx.py audit`: **0 drift** — every look, extra, creature, location, music cue, SFX and voice in the bibles is used exactly where the bibles say it is, so the census counts exactly the sheets production needs.
* **Audio:** Google Flow Music — 17 theme masters (46:00) + 235 scene cues (384:00) + 10 deliberate silences. ElevenLabs Music — only 4 Sanskrit-chant cues (3:25). ElevenLabs SFX — 138 effects (45 seamless loops). ElevenLabs voices — 109 locked VOX IDs. Totals are regenerated in `04_Production/05_Scene_Index_GENERATED.md` → "Audio totals".

## Folder map
| Path | Kya hai |
|---|---|
| `01_Research/01_BORI_FactCheck_CrossMatch_Report.md` | Gemini ki 6 files vs BORI Sanskrit — scorecard, myth-busts, production guardrails |
| `02_Master_Bible/01…04` | Poori kahani parva-dar-parva (CE citations) + character registry aur world bible |
| `03_Screenplays/` | **v1** prose screenplays (pehla draft). Jahan bhi `04_Production` se farq ho, **v2 (04_Production) maanya hai** — neeche ki suchi dekhein |
| `04_Production/00_PRODUCTION_WORKFLOW.md` | Production pipeline step-by-step (image sheets → Flow clips → ElevenLabs → Flow Music → edit/mix), chapter table with hooks, environment isolation, pending inputs |
| `04_Production/01_Cast_and_Look_Bible.md` | Locked face DNA (har character), har umar/costume ka LOOK, group sheets, extras, creatures |
| `04_Production/01b_Cast_Census_GENERATED.md` | Census per part + production order (kaunsi sheet kis part se pehle chahiye) — generated |
| `04_Production/02_Location_Bible.md` | Global style blocks + 88 location master plates |
| `04_Production/03_Audio_Bible.md` | Themes, scene cues, SFX, voices, mix spec, tool reality check |
| `04_Production/05_Scene_Index_GENERATED.md` | Har scene: runtime, LOC, cast, CE source, hook — generated |
| `04_Production/Part1/`, `Part2/`, `Part3/` | **25 shooting scripts** — scene by scene: meta (LOC/CAST/CE/HOOK/MUSIC/SFX), shot table, dialogue with CE citation per line, NOT-CE guardrails per chapter |
| `04_Production/build/` | Compiled output: `<chapter>_prompts.md` (Flow mein paste karne wale clip prompts + reference sheets), `_shots.csv`, `_vo.csv` (ElevenLabs), `cue_sheet.csv`, `sfx_usage.csv`, `vo_all.csv`, `usage_audit.md` |
| `04_Production/tools/mbx.py` | Compiler + census + zero-drift audit (sirf Python standard library) |
| `04_Production/tools/mbh.py` | BORI CE lookup (`v 9.62.68`, `ch 10.8`, `g REGEX 10`) — BORI ka text repo mein nahi rakha (© BORI); environment ki setup script use download karti hai |

## Rebuild / check
```bash
cd Mahabharata_Trilogy/04_Production
python3 tools/mbx.py all        # census + locations + compile
python3 tools/mbx.py audit      # zero drift: unused / mis-listed looks, locations, cues, SFX, voices
python3 tools/mbx.py audit --fix   # rewrite PARTS and USED IN from the scripts
```

## Script conventions
* Dialogue line: `- L03 · KRS_B · VOX_13 · [tags] हिन्दी पाठ {CE 9.62.68}` — har line ke ant mein CE adhyāya.śloka, ya `{CREATIVE — …}`.
* `(V.O.)` narrator, `(O.S.)` off-screen, `VO (sky)` ākāśavāṇī. Narrator CE ke hisaab se badalta hai: Part III mein Sañjaya, aur 10.9.58 par uski divya-drishti jaane ke baad Vaiśampāyana (10.10 se); antim scene mein Sūta (18.5.26).
* Shot MODE: `F2V` (sheet se first frame), `ING` (ingredients — kai reference sheets), `T2V` (text only — inlay/divine/wide), `INS` (insert/title).
* Har chapter ke ant mein **NOT-CE guardrails** — kya screen par nahi aana chahiye (popular versions, star passages, Appendix, later tradition).

## v2 ne v1 (03_Screenplays) mein kya sudhaara — mukhya
1. Day 1: Śveta ka yuddh Appendix I No. 4 hai (CE nahi); CE mein Uttara Śalya ke haathon marta hai aur Śaṅkha bachaaya jaata hai (6.45.35–52).
2. Gadā-yuddh jheel par nahi — **Samantapañcaka** mein, Duryodhana ke prastaav par (9.54.4–7); jaangh ka ishaara Arjuna ki apni jaangh par thapki (9.57.18).
3. Kṛṣṇa ko Aśvatthāmā ki raat wali yojana Gāndhārī ke paas hi soojhi (9.62.66–68); 9.62 Janamejaya–Vaiśampāyana samvaad hai.
4. Aśvatthāmā ne maṇi **khud di** (10.15.27, 10.16.19) — kisi ne kaati nahi; Draupadī: "guruputro gurur mama" (10.16.33); Pāṇḍav samajh kar Draupadī-putron ke sir kaatna — CE nahi.
5. Sañjaya ki divya-drishti Duryodhana ki mṛtyu par samaapt (10.9.58).
6. Loha ka Bhīma **Duryodhana ne banwaaya** tha (11.11.27); Bhīma: rakt "daanton-hothon se aage nahi gaya" (11.14.15); Gāndhārī ki nazar se sirf nakhoon kharaab hue (11.15.7).
7. Striyon ko "rahasya na rakh sakna" shaap **12.6.10** mein hai, 11.27 mein nahi; abhishek Dhaumya aur Dhṛtarāṣṭra ne kiya (12.40.12–15); Cārvāka bhikshu-roop rākṣasa tha, brāhmaṇ nahi (12.39.22–23).
8. Babhruvāhana ke baan se Arjuna ki "mṛtyu" = Bhīṣma ke chhal-vadh par **Vasuon aur Gaṅgā ka shaap** utaarna (14.82.8–20).
9. Svarga mein narak ki jhalak "chhal ke badle chhal" thi (18.3.14); kutta **Dharma** the, Yama nahi (17.3.16).
10. Aśvasena ka naam 8.66 mein nahi, par 9.60.35 mein Duryodhana leta hai.
11. Draupadī ke beton ke naam CE mein asangat (1.213.72–78 vs 1.90.82 vs 10.8.55–58) — cast bible mein note; dialogue mein pita ka naam nahi.
12. Gāndhārī vidhva nahi — unka look "mourning white" hai, "widow's" nahi.
13. Compiler ab kai underscore wale IDs (jaise `X_SOLDIER_PANDAVA`) bhi padhta hai; isse 5 chhupe PARTS-gap pakde gaye aur theek hue.

## Source of truth
BORI electronic text (© Bhandarkar Oriental Research Institute, Pune; typed by the BORI team, collated by Prof. John D. Smith) — 18 parvas, constituted text + star passages + Appendix I. Lookup: `04_Production/tools/mbh.py`.

## Pending inputs from you (Captain)
1. **12 character reference images** + naam → LOOK IDs se map karke DNA lock karna.
2. **Kathadeep workflow MD** — abhi tak mila nahi; dobara bhejein, to merge kar doonga.
3. **Prologue file** → Part I cold open se jodna.
4. Sabhā ke paase ka design: vibhītaka (Vedic) ya sone-vaiḍūrya (Virāṭa 4.6.1) — default vibhītaka.
5. Launch se pehle licence check: Flow Music ki commercial terms; ElevenLabs Music film/TV use (self-serve terms se bahar — isiliye sirf 4 cues); ElevenLabs voice plan (≈1.77 lakh characters, retakes ke saath ~2–3×).
