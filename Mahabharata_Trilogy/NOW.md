> **19 Dec 2026 · naya kaam yahan hai:** sabse pehle `00_START_HERE_HANDOFF.md` padho. Parva 1–4 ka CE read, master bibles, scene spines (716 cards) aur design registers wahan se shuru hote hain; is file ka baaki hissa purana track hai (teaser/trailer/Kathadeep, 1–10 Dec). Captain se ab Hindi (Devanagari) mein baat karo.

# NOW — naye chat mein sabse pehle yeh padho (1 Dec 2026)
**Project:** Mahābhārata trilogy (BORI CE). Branch `ccr-43a322cd-rcdqbs`. Sab kuch repo mein hai; Captain se Hinglish mein, chhote jawaab.

## Ab tak
* 25 chapter scripts, bibles, compiler (`04_Production/tools/mbx.py all` / `audit` = 0 problems).
* Trailer 2:54 (`04_Production/Trailer/`). Teaser 60 s = trailer ka CUT_60.
* **Kathadeep bridge:** `kathadeep_bridge/` — MASTER + APPENDIX, `ANALYSIS_01Dec2026.md`, `MAHABHARAT_HANDOFF.md`, `jobs/TEASER60/`.
* **Audio bana hua (ElevenLabs Creator):** trailer ki 25 lines (v4), teaser ki 5 OFF lines (Multilingual v2), 43 SFX.
  * Files zip mein Captain ke paas; ledgers `04_Production/Audio/ledgers/`.
* **Legal:** `04_Production/Legal/` (rights, disclaimers).

## Captain ke faisle (1 Dec)
1. Look: 5000-crore, ultra hyper-realistic; Iron Age sirf disclaimer mein. STY_MASTER update ho chuka.
2. Pehle Hindi.
3. Kṛṣṇa = Kathadeep ki Rāma wali awaaz (Arjun); Kathadeep ki baaki awaazein bhi; bache hue nayi.
4. Google Vids 1080p, Omni 1.2 (5 Dec) ke baad video; tab tak frames / chehre / jagahen. Jagah ki continuity sakht.
5. Poora trailer banega; pehle teaser (Captain manually).
6. voice_id repo mein nahi: `04_Production/Audio/voice_ids.local.csv` (git-ignored, Captain ke paas copy).
7. Kathadeep ke locked chehre wahi.

## 1 Dec raat
* **Mobile shot board:** https://claude.ai/artifact/JCdoJW9ACb33532Kbab2vW (copy `kathadeep_bridge/jobs/TEASER60/teaser-dashboard.html`). Generator: `jobs/TEASER60/_build/` (`gen.py` → prompts, `dash.py` → page).
* 19 shots, Flow Omni 1.1 Flash: 128 s, 204 credits for one take each.
* **Audio:** saari 24 film lines (trailer ki 25) dono models mein bani — v4 aur Multilingual v2. Captain dono sunkar chunenge.
* Captain ke dusre account (Kathadeep) ka "mahabharat" folder / prologue / bane characters: link (cshk_…) 403 — dusre account ka hai.
  * Wahan ke Claude se zip / MD manga hai.
  * Aate hi `kathadeep_bridge/` mein milaana hai: kaunse characters bane, teaser mein kya bacha.

## Look v2 — Indian (Captain: v1 "Roman" lag raha tha)
* `jobs/TEASER60/_build/look_india.py`: har pātra / jagah / vastu Indian vocabulary mein (dhoti, uttarīya, mukuṭa, kuṇḍala, keyūra, kavaca, sabhā-maṇḍapa); Roman / Greek naam se mana. Draupadī glamorous (crimson-gold silk, temple jewellery). Chehre Kathadeep ke locked.
* Shot board v2 usi link par; purane portraits / frames na lein — 0 se. Film bible (`04_Production`) abhi nahi badla — Captain OK ke baad.

## Teaser build (Claude) — `kathadeep_bridge/jobs/TEASER60/BUILD_STATUS.md`
* Tool `jobs/TEASER60/_build/teaser.py`: fetch → sts → build. v01 animatic bana: 60.00 s, −14 LUFS, abhi slates + temp TTS.
* v2 takes mein English tag bola gaya hai; cut mein hata diya, `el_generate vo` theek kiya.
* ⚠ 6 lines shot se lambi hain (table BUILD_STATUS mein). Timing Captain tay karein.
* Chahiye: clips (`T06.mp4`…), SFX zip, `M01_teaser.wav`.

## MB: Production Brain (4 Dec)
* The Kathadeep laptop sent MB1 (the prompt) and MB2 (context). They are in `kathadeep_bridge/MB/inbox/`; the MB2 copy has names replaced by [owner] and W1-W4.
* **Stage A is ready:** `kathadeep_bridge/MB/STAGE_A/` A0–A3, 2,492 words. Waiting for the owner's "NEXT"; Stage B1 comes after that.
* ⚠ The repo is **public**. Older files (MASTER/APPENDIX, `jobs/TEASER60/audio.md`, `character_bible.md`, `dash.py`) contain the owner's and account names. Removing them is the owner's call.

## Owner ke faisle (5 Dec) — 1 Dec wali list nahi badli, yeh naye hain
1. Pehle poore Mahābhārata (CE) ka Hindi anuvaad hoga: `01_Research/anuvad_hi/` (README, PROGRESS.csv). 1.1 ho gaya. CE ke bahar wale moments ka faisla anuvaad ke baad.
2. Film Hindi mein hogi. Sanskrit sirf zaroori jagah, aur hamesha uske arth ke saath. Dubbing hogi: English aur doosri bhashayein.
3. Lagbhag poora Mahābhārata dikhana hai: facts sahi, aur film jaisa touch (action, emotion, drama, humour).
4. Locked sirf Kṛṣṇa ka roop hai (1 Dec ke #7 ko owner ne khud seemit kiya). Baaki sab characters CE se naye banenge: poori list, har detail.
5. Sabse pehle teaser aur trailer par poori mehnat. Unki reach dekh kar owner Google AI Ultra le sakte hain.
6. Agents ko zaroorat ke tools milenge (jaise SOUND ko ElevenLabs). Browser sirf DIRECTOR ke paas rahega.
7. Sab tayyar hone ke baad files laptop wale Claude ko jaayengi. Brain ki salaah hai do handoff: pehle teaser aur trailer kit, phir films.
* Stage A v1.1 mein yeh sab hai (A0 coverage, A1 U1–U7, A2 Q3, A3 tracks).

## Agla kaam
* Captain: teaser ki character list Kathadeep se milaana; portraits / plates / frames banana; 5 Dec ke baad Vids clips.
* Claude: clips aate hi STS (`tools/el_generate.py sts`), speech-to-text jaanch, SFX / music mix, 60 s build, review page.
* **Pending:**
  * awaazon par Captain ka kaan (`jobs/TEASER60/audio.md` §2);
  * kaunsa Google khaata;
  * Flow Music terms ka PDF;
  * BORI attribution wording.

## Handoff 1 kit taiyaar (5 Dec, shaam) — upar ke faisle nahi badle
* Kit: `kathadeep_bridge/MB/HANDOFF1_TEASER_TRAILER/` — `START_HERE.md` se shuru. `CHECK_REPORT.md` READY, `GATES_REPORT.md` PASS.
* Teaser "प्रश्न" 90 s, trailer "यदाश्रौषम्" 2:51.5, 8 cut-downs; 63 shots, 34 lines, 87 assets (17 turnaround sheets).
* Owner ke screenshots se cinema craft: 75 camera terms, 47 light styles, 17 scene DNA, reference stacks (≤14), `seam_check.py`, grades; Day-0 mein K1–K4 camera tests (`CINEMA_CRAFT/`).
* Crew: 11 subagents + roster, DIRECTOR charter, BRAIN protocol, briefs, task map (`AGENTS/`); `BRAIN_SEED/`.
* Brain ke faisle B01–B15: `BRAIN_SEED/DECISIONS.md` (owner kisi ko bhi veto kar sakte hain).
* Owner ke liye: repo private (manual); e-book se pehle BORI permission; Telugu/Tamil native check; awaazein kaan se (S4).
* Kit dobara banane ke liye: `python3 kathadeep_bridge/MB/_gen/make_kit.py` aur `make_agents.py`, phir `tools/check_kit.py`.

## Operating model v1.1 (5 Dec, raat) — upar ke faisle nahi badle
* Owner ka order: pehle teaser + trailer ke saare references (kirdar, cheezein, jagah, bheed), owner chunenge, Brain review karega; tab asli kaam.
* Phase 1 = `PHASE1_REFERENCES.md` + `PHASE1_BATCHES.csv`: 134 prompts, 83 assets, 20 batches, 4 waves; sirf Flow image mode (free). `tools/review_pack.py`: next, pack, pick, apply, status.
* Laptop sirf automation; review sab Brain (yeh cloud session). Judgement agents (01–05, 09) install nahi honge.
* Agents phase-wise: Phase 1 mein zero; ek saath max 2; aapas mein baat nahi; har agent file mein `model:` aur `effort:`.
* Laptop layout: owner ke Mahabharat folder mein alag `HT1\` (sparse git clone); prologue ko haath nahi; laptop se commit/push nahi.
* Brain ke faisle B16–B19: `BRAIN_SEED/DECISIONS.md`. Batch list dobara: `python3 kathadeep_bridge/MB/_gen/make_phase1.py`.

## Craft v2 (5 Dec, raat) — upar ke faisle nahi badle
* Owner ka OK: reference reels se sirf craft seekhna (pacing, peaks, joins); unka music, shots ya look kabhi nahi.
* Joins: cut, flash, whip, wipe, dissolve; black dip kabhi nahi. 6 shots ke end mein "hidden join" (dhool, khamba, aadmi, flare).
* Slow motion sirf peaks par (10 shots + unke twins), dialogue mein kabhi nahi; edit mein speed 0.87–3.0x.
* Naye inserts: Shakuni ka haath (HALL-13), Bhishma ka shankh (FLD-10), Gandiva ki pratyancha (FLD-11), arrow-cam (WAR-14). Naye reference pictures nahi chahiye.
* Teaser v2 90.0 s, trailer v2 2:49.3. Instagram: dono 90° ghuma kar full screen (`build_edit.py --rotate`), aur 3 reels (30, 25, 20 s) 8 native 9:16 twins se (~120 Vids s).
* Music hamara apna AI music: pehle Flow Music, option ElevenLabs Music (haath se). Kisi aur creator ka music kabhi nahi.
* Day-0 mein K5–K10 (44 s, Flow). Phase 1 ke 134 prompts aur 20 batches wahi hain (pinned): laptop chalta rahe.
* Brain ke faisle B20–B26: `BRAIN_SEED/DECISIONS.md`. Baaki: owner ka G1 OK (phone page).

## Owner faces aur voice audition (5 Dec, raat, baad mein) — upar ke faisle nahi badle
* Owner ka order: 10 looks ke chehre owner ki purani photos se — Bhīma, Yudhiṣṭhira, Draupadī (2), Karṇa, Arjuna (2), Śakuni, Bhīṣma, aur photo 6. Photo se chehra, body, baal; kit ke realistic prompt se format, quality aur CE ki zaroori cheezein. Poori list: `PHASE1_OWNER_FACES.md`.
* Photo 6 (Droṇa?) aur photo 10 (Arjuna war?) owner confirm karega; tab tak unki files HOLD par.
* Laptop aur Brain alag accounts par hain. Status aur review folders owner haath se laata hai. Brain ke verdicts aur nayi prompt files git se jaati hain (`PHASE1_VERDICTS\`); laptop sirf `git pull` karta hai.
* Voice audition: teaser ke 7 characters, har ek ki 3 library voices, 585 characters kharch. Owner sun kar chunega. Voice ids sirf laptop ki local file mein.
* Brain ke faisle B27–B29: `BRAIN_SEED/DECISIONS.md`.

## Photo 6 = Sañjaya aur Brain ki voice picks (5 Dec, raat, aur baad mein) — upar ke faisle nahi badle
* Owner: photo 6 Sañjaya hai (jise divya drishti mili). Brain ka Droṇa wala andaaza galat tha: `OF_B01_DRO_C.txt` hata diya, naya `OF_B02_SNJ_B.txt`. Chehra, daadhi, body aur sone ki baaliyan photo se; kit ki safed pagdi (chhota sone ka jewel) aur kesariya-sunehri patka rahega, kyunki shots mein usse pagdi se pehchana jaata hai. Droṇa ab normal raste se, kit ke prompt par.
* Awaaz ka rang har kirdaar ka ek; emotion har line ke saath badlega. Camera par boli lines: video ka abhinay, phir STS. Peeche se aane wali lines: eleven_v3 ke direction tags.
* Brain ki pasand (naap kar, sun kar nahi; owner ka kaan aakhri): Śakuni 3 Kabir R, Yudhiṣṭhira 1 Viraj, Draupadī 2 Riya Rao, Bhīṣma 3 Shardul K, Bhīma 2 Taksh, Arjuna 1 Vikram, Dhṛtarāṣṭra 3 Sanjay. 14 situation takes, 971 characters; ElevenLabs mein 1,96,166 bache (29 Dec ko reset).
* Brain ke faisle B30–B31: `BRAIN_SEED/DECISIONS.md`.

## Laptop khud chunega, proof, cost, ad breaks (5 Dec, raat, sabse baad) — upar ke faisle nahi badle
* Owner: images gazab bani; laptop khud chunega. Niyam `PHASE1_SELF_PICK.md`: CE ke facts pakke, unke andar sabse zabardast screen presence. Owner sirf pick sheet dekhega; Brain sirf FLAG rows.
* Photo 10 nahi: Arjuna ka yuddh look (aur har umar wala look) LOCKED portrait se, kit ke prompt par. Kit ke look choices owner ko manzoor.
* Proof shuru se: har prompt, take, ledger, bill rakhna, kuch delete nahi (`PROOF/README.md`). Facts file `PROOF/HT1_FACTS.md` (draft) owner ki Drive par bhi (private); release par view-only link, copyright aur disclaimers ke saath.
* Cost: `COSTS.md` + `cost_ledger.csv` + `tools/token_usage.py`. Asli limit video seconds: Part 1 ≈ 2.6, Part 2 ≈ 2.7, Part 3 ≈ 3.4 mahine aaj ke plans par [E]. Owner se plans ke daam chahiye.
* Script: poori trilogy pehle se hai (25 chapters = YouTube episodes, ~10 ghante). Ad breaks: `04_Production/06_Ad_Breaks_GENERATED.md` (53 breaks, scene ke hook par).
* Brain ke faisle B32–B37: `BRAIN_SEED/DECISIONS.md`.

## Śakuni ki muskaan aur hansi (5 Dec, raat, aakhir mein) — upar ke faisle nahi badle
* Owner: "जितम्" ke baad wicked smile ya laugh. CE khud deta hai: 2.54.11 mein Śakuni "जितम्" hanste hue-sa kehta hai (prahasann iva). Isliye L01 ab 2.54.11 cite karta hai; 2.54.3 wali pehli jeet mein hansi nahi hai.
* L03 (2.58.43): verse mood deta hai — jeet se chamakta, ghamand mein choor. Muskaan aur dheemi hansi us mood ki hamari vyakhya; facts file mein "our reading" likha hai.
* Beat video prompt mein (TT-HALL-02, TT-HALL-05); CE citation prompt mein kabhi nahi. L03 ki hansi music ke hard stop ki khamoshi mein.
* Demo: 4 eleven_v3 takes (Kabir R, Anil), 86 characters, audition page ke Śakuni card mein.
* ElevenLabs ka sahi hisaab: Brain ne ab tak 1,708 characters kharch kiye (per-call ledger `04_Production/Audio/ledgers/S4_brain_el_ledger.csv`). Pehle likhe 585 aur 971 account counter se the, jo der se update hota hai. Bache: 196,014.
* Brain ke faisle B38: `BRAIN_SEED/DECISIONS.md`.

## Teaser ab, turant (5 Dec, raat, sabse aakhir mein) — upar ke faisle nahi badle
* Owner: script OK (G1 paas). Brain 16 T lines sign karta hai. Facts file DRAFT rahegi jab tak cut final na ho, aur usmein sirf woh shabd jo kisi cut mein hain.
* Aawazein LOCK (owner ka kaan = Brain ki pasand): Śakuni Kabir R, Yudhiṣṭhira Viraj, Draupadī Riya Rao, Bhīṣma Shardul K, Bhīma Taksh, Arjuna Vikram; Kṛṣṇa ki aawaz wahi (1 Dec #3), account mein naam ab "Arjun - Soothing Audiobook Narration". Laptop aawaz naam se dhoondhta hai; id kisi file mein nahi.
* Dhṛtarāṣṭra: pehli teen budhi nahi lagi. Naye 5 vikalp (audition page 4-8): 3 Voice Design se (sirf text description, kisi asli insaan ki nahi) aur 2 library ki budhi Hindi aawazein. Brain ki pasand 5; owner sun kar chunega.
* Umar ke hisaab se aawaz: ek kirdaar ka rang ek; umar abhinay se (v3 tags, video + STS); 20+ saal ka fark ho to usi rang ke parivaar mein alag audition.
* Teaser ka poora raasta: `TEASER_NOW.md` (laptop). Storyboard + animatic par owner ka OK, phir hi Vids ka ek bhi second.
* Daam (owner ke andaaze): Claude 2 × ₹2,000/mahina; Google AI Pro 4 × ₹3,500/saal; ElevenLabs ₹2,000/mahina; VPS abhi pata nahi. Flow credits 1,000/mahina har AI Pro account (4 accounts ≈ 4,000), 10,000 nahi. Isliye Part 1 ≈ 4.2, Part 2 ≈ 4.2, Part 3 ≈ 5.4 mahine; teeno Parts ≈ ₹99,200 + VPS [E] (`COSTS.md`).
* Disclaimer: "koi aawaz asli insaan ki nahi" hataya — library aawazein voice-artists ki licensed AI aawazein hain. Ab: koi chehra asli insaan ka nahi; kuch aawazein voice-artists ki licensed AI aawazein.
* Repo private: owner kal tak karega. Uske baad laptop par `git pull` ek baar GitHub sign-in maangega (browser mein; token kabhi chat ya file mein nahi).
* Brain ke faisle B39–B43: `BRAIN_SEED/DECISIONS.md`.

## Dhṛtarāṣṭra LOCK aur pāse ki detail (5 Dec, raat, ekdam aakhir mein) — upar ke faisle nahi badle
* Owner: Dhṛtarāṣṭra ke liye 5 number. LOCK: "Old Blind King B - Designed" (Voice Design, sirf text description se, kisi asli insaan ki nahi), eleven_v3 par, jaisa audition mein suna. Saaton teaser aawazein ab LOCK.
* Jaanch: laptop wala tool asli line L10 par chalaya: shabd sahi, 5.58 s, 37 characters [V]. Tool ab woh model aur v3 text bhejta hai jo owner ne suna tha.
* Asli aawaz plan se dheemi (L10 5.6 s, plan 3.8 s). Isliye teaser ka ant naya: title ke drum ke baad L10, card ke upar tak; L11 king ke chehre par. "the hall" aur "the draw" 0.3 s chhote. 60 s cut bhi aise hi. Teaser 90.0 s, 0 problems [V].
* Pāsa: CE mein Śakuni koi number nahi bolta; pāse uthata hai aur sirf "जितम्" kehta hai (2.53.25; phir 2.54.3, 2.54.7, 2.54.11). Hamare pāse vibhītaka ke beej hain, bina nishaan. Isliye "6" na bola jayega, na dikhega. Par detail usi level ki: jo pakka chahiye woh still frame mein (do pāse, teen angoothiyan), nateeja alag insert ya Flow ke "first and last frame" se, aur CE ka shabd sahi pal par.
* Kai kirdaar ek frame mein: pehle frame Flow image mode mein refs ke saath, phir video usi frame se. Isliye Vids/Flow ki 3-ingredient seema chehron ko nahi rokti. Day-0 V4 (teen buzurg) naapega; fail ho to ek frame mein do chehre.
* Wan.video: 5 references tak [V web], par naya account chahiye; START_HERE: naya account ya kharid nahi. Sirf owner ke faisle se, aur tab jab koi kai-chehron wala test fallback ke baad bhi do baar fail ho.
* Brain ke faisle B44–B45: `BRAIN_SEED/DECISIONS.md` (B01–B19 ab `DECISIONS_1.md` mein, bina badlaav).

## Flow ka ✦ mark (5 Dec, raat, sabse aakhri) — upar ke faisle nahi badle
* Laptop ruka: Flow ki har image ke neeche-daayein kone mein chhota ✦ (kabhi "AI"), aur pick ka niyam koi bhi mark mana karta tha. 24 mein se 24 takes par mark; Flow ke apne download mein bhi [V laptop].
* Wajah [V Google help]: India mein AI Pro account par har image aur video par dikhne wala mark apne-aap lagta hai; band karne ka switch sirf AI Ultra mein. SynthID aur Content Credentials har file mein waise bhi rehte hain.
* Faisla (owner ki raay, B46): mark chalega — references, frames, storyboard, animatic par. Kabhi crop, blur ya paint nahi (account ka khatra [E]). Koi aur text, logo ya doosra star ho to take fail.
* Video: Day-0 har clip mein mark note karega (frame se aaya ya platform ka, kahan, 2.39 patti ke andar ya nahi). Final cut mein mark dikhe to release se pehle owner ka faisla: rakhein, ya un shots ke liye AI Ultra (kharid).
* Storyboard jaldi: HALL ke frames bante hi, phir FIELD ke baad, laptop owner ko storyboard page bhejega (sirf dekhne ke liye, rukna nahi).
* Brain ka faisla B46: `BRAIN_SEED/DECISIONS.md`.

## Teen FLAG ka jawab (6 Dec) — upar ke faisle nahi badle
* Laptop ki report [V laptop]: teaser ki Phase 1 rows mein 79 LOCK, sab prompt hash se match, 0 credits; 20 portraits Flow Characters mein; 14 frames FRAME OK (HALL-06, FIELD 01-11, WAR-12, WAR-14). Usage limit par ruka.
* X_KINGS (raja Mughal jama mein aaye): purane prompt mein kapdon ka naam hi nahi tha, sirf "silk turbans". Round 3: lipta hua resham, nange seene par uttarīya, dhoti aur jewelled kamarband, sone ke mukut, pagdi nahi. Wahi shabd raja wale frames mein bhi. Round 3 bhi fail ho to HALL-12, 04, 10 bina plate ke banenge aur kapde frame mein hi jaanche jayenge; STOP nahi (B47).
* SAH_D ki sheet (mole doosre gaal par): locked portrait hi side tay karta hai. Sheet ka round 3: mole aur ek baali portrait jaisi, kabhi ulti nahi. Fail ho to HALL-11 bina sheet ke; STOP nahi. Laptop ek baar batayega ki portrait mein mole tasveer ki kis taraf hai (B48).
* Diya (har baar Roman lamp handle ke saath): ab khula mitti ka diya, ek tonti, rui ki baati, ghee, nakkashidar stand par. Trailer ke saath banega. NGT-03 (aankhon ka close-up, teaser ka aakhri shot) ab akela banega, isliye teaser ko 26 frames chahiye; NGT-02, Sañjaya ka full-length aur sheet trailer ke saath (B49).
* Do mark wala take (Google ka, aur attach ki hui image se copy hua) fail; doosra take chuno (LESSONS B20).
* Files: `PHASE1_VERDICTS/BF_B07.txt`, `BF_B19.txt`, `BF_B06.txt`; `TEASER_NOW.md` 1.4; faisle B47-B49 `BRAIN_SEED/DECISIONS.md`.

## Laptop ki report ka review (6 Dec, baad mein) — upar ke faisle nahi badle
* [V laptop] X_KINGS round 3 pass aur LOCK. SAH_D sheet round 3 fail; portrait mein mole tasveer ki daayin taraf, kaan ke paas (yaani uska baaya gaal, spec jaisa). 26 mein se 25 frames FRAME OK; storyboard page owner ko bheja.
* HALL-11 (judwa ek jaise): prompt mein ab dono ke baal, daadhi aur kapde: Nakula ke khule lehradaar baal aur neela-safed, Sahadeva ka tight joda aur safed-gerua. Sahadeva ki sheet ki jagah uska locked full-length. Fail ho to sabse alag baalon wala take; woh bhi na mile to animatic mein slate (B50).
* Animatic nahi rukega: ffmpeg 9 wali dikkat theek (build_edit 1.4); agent 07 zaroori nahi (owner copy kare ya us ek file ki ijazat de); animatic v1 abhi bina awaaz ke, v2 temp awaaz ke saath, OK v2 par (B51).
* ElevenLabs key: owner `ELEVENLABS_KEY_FILE` ko KathaDeep ki `Tools\elevenlabs_key.txt` par set karein (setx), Claude Code dobara kholein; key chat mein kabhi nahi. Laptop file kabhi nahi kholega.

## Key aur full access (6 Dec, raat) — upar ke faisle nahi badle
* Owner: laptop wale Claude ke paas ElevenLabs key aur full access pehle se hai. Ab setx aur restart nahi: laptop pehle `el_capped.py quota` chalayega; key na mile to KathaDeep ki key file sirf `Test-Path` se dekhega (True/False) aur har el_capped command mein `--key-file` se dega. File kabhi kholni nahi, key kabhi type nahi; 401 aaye to STOP (B52).
* `el_capped.py` 1.4: Notepad wali key file (BOM ke saath) bhi chalegi.
* Agent 07 laptop khud copy karega; Claude Code use na dhoondh paaye to owner ek baar restart karein (`claude --continue`).
* Bina awaaz wala animatic v1 ab nahi: owner ko seedha temp awaaz wala animatic milega.
* Files: `TEASER_NOW.md` 1.6, `tools/el_capped.py` 1.4; faisla B52 `BRAIN_SEED/DECISIONS.md`.

## Storyboard par owner ke notes (6 Dec, raat, aakhir mein) — upar ke faisle nahi badle
* Draupadī: chehra aur rang owner ki nayi image se (Flow favourite, 29 Nov 01:31 PM; photo 11, bina badlaav `owner_refs\DRP_C_2.png`). CE unhe śyāmā kehta hai aur rang ki wajah se Kṛṣṇā naam (1.155.42, 1.155.50), par owner ka faisla jeeta: garm sunehra-bhoora rang (canon flag C4). Baal CE jaise: neele-kaale, ghunghrale, ghutno tak, khule; ek hi saada vastra, gehne nahi. Photo 8 band (B53).
* Arjun: naya design, bina photo (photo 5 ab nahi): lamba, patla, chauda seena, lambi bhujayein, garm gehua-bhoora rang, daadhi nahi, patli kaali mooch (koi bhai unke jaisa nahi dikhta); ARJ_H 48 saal, safed baal nahi, sone ka ooncha kirīṭ. Laptop khud chunega aur pack B01 owner ko dikhayega; pasand na aaye to ek line (`ARJ_D=C`) ya apni image favourite karein (B54).
* Rath: scene 27-28 wala rath hi pakka. Un do frames se naya plate; har rath wale frame mein wahi (B55).
* Scene 30 ka teer: Day 3 ka Māhendra (Aindra) astra (CE 6.55.110-111: shuddh agni ke rang ke teer aasmaan mein; Gāṇḍīva ki garaj 6.55.105; shaam 6.55.127). Shot reel jaisa: ek jalta teer, phir saikdon aag ke teeron ka jaal, safed flash. Gītā ke baad (6.41.1) Arjun sirf dhanush-baan uthate hain, koi astra nahi; isliye scene 29 saada teer (B56).
* Sabha: har bada aur raja apne aasan par, seedhiyon par kabhi nahi (CE 2.53.17-19 siṃhāsana, 2.51.19 sone ke aasan): daayin taraf manch par Bhīṣma, phir Droṇa, phir Vidura; raja galleries mein sone ke aasan par. Scene 14 wala frame ab scene 7 ka sahara (B57).
* Ek run: laptop STOP se animatic tak ek saath. Dobara banenge scenes 6, 7, 9, 10, 11, 13, 16, 21, 23, 24, 26, 28, 29, 30 (25 sirf agar uska rath alag dikhe). Trailer ke Arjun-Draupadī looks (ARJ_C, ARJ_E, ARJ_G, DRP_A, DRP_B) trailer ke saath naye chehre se (B58).
* Files: `PHASE1_VERDICTS/D6_*.txt` (7), `TEASER_NOW.md` 1.7, `TEASER_AFTER_OK.md`, `PHASE1_OWNER_FACES.md` 1.5; faisle B53-B58 `BRAIN_SEED/DECISIONS.md` (B34-B46 ab `DECISIONS_2.md` mein, bina badlaav).

## Grand Look (6 Dec, raat, sabse aakhir mein) — upar ke faisle nahi badle
* Owner ka hukm: sab kuch ultra-real aur itna bhavya ki dekhne wala nazar na hata sake. Mahābhārata ke apne cues (rang, dhvaja, shankh, vyūh, samay) wahi rahenge, bas sab bada aur shandaar. Owner ke reference reels se seekha hua ab lock hai: `CINEMA_CRAFT/GRAND_LOOK.md` (B59).
* Sena: har wide mein dono senayein frame ke ek kinare se doosre kinare tak aur kshitij tak. Kaurava sena saaf badi dikhegi (11 akṣauhiṇī bamuqabla 7; CE 6.16.39, 6.16.44). Pehle din ka Pāṇḍava vajra vyūh FLD-01 mein (6.19.7, 6.19.34) (B60).
* Rath do logon ke liye: aage neeche saarathi, peeche ooncha manch yoddha ke liye. Bhīṣma ka rath chaandi ka (6.16.41), safed chhatra (6.20.9), sone ka taad-dhvaj paanch taaron wala (6.17.18), chaar safed ghode. Saarathi plate ka hissa, isliye ab kabhi khaali nahi (B61).
* Astra ki seedhi: L0 saadharan teer; L1 teer hawa mein pankhe ki tarah bant jaate hain, har yoddha ke rang ki chamak aur chingariyaan; L2 divya astra poori taaqat se (aasmaan mein bhanwar, bijli, hazaaron teeron ka suraj jaisa phailaav, safed flash). Arjun safed-sunehri aag + neeli-safed bijli, Bhīṣma chaandi jaisi chaandni, Karṇa pighla suraj-sona, Droṇa gehra neela-baingani, Abhimanyu sona laal kinare ke saath, Bhīma dhool aur chingariyaan, Ghaṭotkaca baingani-kaala dhuaan. Scene 30 (WAR-14) L2 par (B62).
* Sabha: CE ke hisaab se ek kos lambi-chaudi, hazaar sone aur vaiḍūrya ke khambhe, sau darwaze, sphaṭik ke toraṇ (2.51.17-19).
* Dobara banenge: Bhīṣma ka rath, sena, maidan, sabha, Draupadī ka kaksh, raat ka kaksh (`D7_*.txt`), phir teaser ke saare frames, sirf scene 27 (hazaar suraj) waisa hi. Scene 12/14 (HALL-07) mein Bhīṣma ka pose aur chehra purane pasandida frame se (B63).
* Files: `CINEMA_CRAFT/GRAND_LOOK.md`, `TEASER_NOW.md` 1.8, `PHASE1_VERDICTS/D7_*.txt` (8); faisle B59-B63 `BRAIN_SEED/DECISIONS.md`.

## Arjun ka aura, Draupadī ki choti, poori awaaz aur preview (6 Dec, Grand Look ke baad) — upar ke faisle nahi badle
* Arjun: storyboard mein "kisi sena ka senapati" lag rahe the. Ab tejasvi rajkumar: jawaan, adbhut sundar chehra jo andar se chamakta lage, shaant nidar kamal-netra, clean-shaven, patli moonchh, lambe chamakdaar lehardaar baal. Sabha mein (ARJ_D) patla sone ka mukut, safed resham aur moti; yuddh mein (ARJ_H) Indra ka diya suraj jaisa chamakta ooncha sone ka kirīṭa aur sone ka kavach (CE 4.39.18, 4.39.20, 3.161.19, 3.165.13-14, 3.171.4-6, 4.39.15). Abhi sirf do portrait; FLD-03, 04, 05, 07, 09, 11 aur HALL-11 apne hi frame se edit honge, pose, roshni aur set wahi (B64).
* Draupadī: sabha ke scenes 9 aur 11 (HALL-06) mein ghutno tak ke baal ek lambi moti choti mein, daayein kandhe par aage; scene 13 (HALL-10) mein wahi choti, chehre ke paas kuch latein khinch kar khuli (CE 2.60.15, 2.60.22, 2.60.28). Naya chehra LOCKED hai, wahi rahega (B65).
* Awaaz (B66): Brain ne ElevenLabs se teaser ki poori awaaz bana di: Kṛṣṇa aur Dhṛtarāṣṭra ki OFF lines L08-L11 (STT se chuni), L01-L07 temp awaaz locked voices mein, sabha ka shor, 15 sound effects, 5 maahaul, aur 4 music cue picture ke hisaab se kaate (dhanush girte hi ek drone, roshni ke saath uthaan, teer chhootne ke flash par shikhar, title ke paanch dhamake). Media public repo mein nahi: `MB/PACK/README.md`. Eleven Music: YouTube haan, film, TV, radio nahi [E].
* Preview (B67): owner ka sandesh hi Vids ka OK hai, animatic ka STOP nahi. `build_edit.py` 1.5 kisi bhi stage par poora teaser banata hai: clip nahi to uska frame camera move ke saath, har awaaz pack se, dhamakon par camera shake, title paanch dhamakon par. Pehle frames se ek build (bina credit), phir jaise clips aayein, dobara. Laptop ka hafta khatam ho to Plan B: `storyboard.py --vids TEASER --embed` ka page, jisse owner khud Vids par clips bana sake. Raasta: `TEASER_PREVIEW.md`.
* Baaki: pack ka zip laptop tak kaise jaaye (Drive par ek baar mein nahi gaya); L09 ek baar kaan se suno (लोकों).
* Files: `TEASER_PREVIEW.md`, `TEASER_NOW.md` 1.9, `TEASER_AFTER_OK.md` 1.1, `CINEMA_CRAFT/GRAND_LOOK.md` 1.1, `PHASE1_VERDICTS/D8_*.txt`, `MB/PACK/`; faisle B64-B67 `BRAIN_SEED/DECISIONS.md` (B47-B58 ab `DECISIONS_3.md` mein, bina badlaav).

## Aakhir mein gaaya hua "महाभारत" (6 Dec, raat, sabse aakhir mein) — upar ke faisle nahi badle
* Owner: aakhir mein "Mahabharat" purani filmon ki tarah kheench kar gaaya jaaye, lekin copyright ki tension na rahe. Owner ki 5 min ki purani recording Brain ko nahi mili (uploads aur Drive dono mein nahi); isliye andaaz us zamaane ki filmon jaisa, dhun apni (B68).
* Ab teaser ke title par ek gehri purush awaaz "मा… हा… भा… रत" gaati hai: ek hi lamba sur, har akshar mein neeche se upar uthti hui, Vedic paath jaisi; neeche sirf tanpura aur mandir jaisi goonj. Eleven Music ka take C2, 3.0 s tak kaata (lambe swar ke andar jod, speed nahi badli). STT padhta hai "महाभारत" [V].
* Chaar dhamake (SFX_TITLE_HITS_CHANT), har akshar par ek: म, हा, भा pehle teen par, र aur त saath chauthe par. L10 aur L11 0.55 s aage khiske (1:18.95, 1:24.85); L11 ki jagah 5.0 s, uska take 4.86 s; sab 1:30 se pehle khatam [V].
* Test build: 95.00 s, -14.06 LUFS, 38 pack files [V]. Cut-downs aur reels mein paanch tez dhamake hi rahenge; trailer ka title tab gaaya jaayega jab uska music banega.
* Copyright [E]: kisi shabd ko kheench kar gaane ka idea free hai, dhun nahi; hamari dhun ek sur ki, apni hai; kisi film ya serial ki dhun, shabd ya recording nahi li. Eleven Music: YouTube haan; film, TV, radio nahi.
* Pack ab 8.2 MB (gaaye title ke saath), abhi laptop tak nahi gaya.
* Files: `SOUND_BIBLE.md` 1.2, `LOOK_BIBLE.md` 1.5, `QC_SPEC.md` 1.2, `TEASER_PREVIEW.md` 1.1, `tools/` (build_edit 1.6, el_capped 1.6), `MB/PACK/`; faisla B68 `BRAIN_SEED/DECISIONS.md`.

## Teaser aur tez: L10 akela, Draupadī ki pukaar, juye ke baad Pāṇḍav (6 Dec, sung title ke baad) — upar ke faisle nahi badle
* Owner: Sanskrit ke baad Hindi arth bolne se teaser lamba kheenchta hai. Ab teaser L10 par akela khatam hota hai, uska arth sirf subtitle mein. L11 teasers se bahar, Film 1 mein rahega (B69).
* L04 (Draupadī ka prashn) aur tez: awaaz uthti hai, "पहले तुमने किसे हारा था?" par chillahat, aakhri teen shabd jalti pukaar; rona kabhi nahi. HALL-06 dobara banega.
* "No answer" ke baad naya beat: kheenchna (HALL-14: sirf kheenchne wale ka angoothi wala haath aur tana hua kapda), paanchon bhai bina upar ke vastra (HALL-15), unki pukaar "गोविंद!" (L12, HALL-16; CE 5.58.21), pukaar par hard cut. Draupadī poori dhaki rahengi, un par koi haath nahi. Screen par na Kṛṣṇa, na chamatkaar (woh Dvārakā mein the: 3.14.1-2). Unki prarthana (2.544*) CE nahi, isliye nahi li.
* Serial wali baat jaanchi: CE mein gehne daav par lage aur haare gaye (2.58.9-10), aur kheenchne se pehle Pāṇḍavon ne upar ke vastra utaar diye (2.61.38-39) [V]. Mukut aur gehne utaarna hamara arth hai [E]. Isliye juye ke baad sabha mein Pāṇḍav bina mukut, bina gehne, aur kheenchne se bina upar ke vastra. ARJ_D dobara (bina mukut); HALL-03, 08, 11 apne hi frame se edit; HALL-15 HALL-11 ka edit. CANON_POLICY §4.1 badla, §4.10 naya.
* Teaser 90.0 s hi raha.
* Files: `TEASER_PREVIEW.md` 1.2, `LAPTOP_PROMPT.md` 1.0, `CANON_POLICY.md` 1.4, `START_HERE.md` 1.9, `PHASE1_VERDICTS/D8_B01.txt` 1.1; faisla B69 `BRAIN_SEED/DECISIONS.md`.

## Do scene teasers: "पुकार" aur "प्रश्न" (7 Dec) — upar ke faisle nahi badle
* Owner: logon ko teaser ka music bahut pasand aaya. Ab Draupadī ke dono scenes se teaser, sab kuch tayyar, taaki laptop wala Claude bas banaye; wait nahi (B70).
* "पुकार" (`TZ_PUKAR`), 27.3 s + 2 s disclaimer: paase; Yudhiṣṭhira unhe daav par lagate hain ("ऐसी पांचाली को दाँव पर लगाकर…"); badon ka "धिक्… धिक्…"; Śakuni ka "जितम्!" aur music ek dam band; woh akeli, vilaap shuru; kheenchna (sirf haath aur kapda); paanchon bina upar ke vastra; unki pukaar "गोविंदा!"; hard cut, 0.7 s sannata, gaaya hua title, "भाग १ — जल्द".
* "प्रश्न" (`TZ_PRASHN`), 38.9 s + 2 s disclaimer: paase; "जितम्!"; sannate mein unka tez prashn: "पहले तुमने किसे हारा था?" par chillahat, phir "स्वयं को… या… मुझे?" dheere, alag alag; vilaap ke neeche Bhīṣma jawaab nahi de paate; card "हर युद्ध एक प्रश्न से शुरू होता है।"; sannata, phir boom; dhol par Bhīma ki pratigya, dhamake par mutthi; gaaya hua title, "भाग १ — जल्द".
* Har shot sabha ka hai aur pehle se teaser mein hai, isliye sab W1 se. Kab release ho, owner hi tay karenge; laptop kabhi upload nahi karega.
* Awaaz (B69 wali, yahin bani): L04 aur L12 Draupadī ki locked awaaz mein temp take, ElevenLabs v3 aur direction tags se (locked voice nahi badli). Pukaar "गोविंदा" bolti hai, aakhri swar kheencha hua, jaise door kisi ko bulate hain; subtitle "गोविंद!" hi. Kapda kheenchne ki awaaz nayi. TZ-M2 dobara kaata: pukaar ke baad cut par vilaap ek dam rukta hai, pratigya ke saath dhol. STS tak hont match nahi karenge.
* Yahan test build, sirf clips missing [V]: "पुकार" 29.29 s, "प्रश्न" 40.90 s, poora teaser 95.00 s, teeno lagbhag -14 LUFS.
* Laptop ko pack ka naya zip `MB_TEASER_PACK_2026-12-06_v2.zip` (8.3 MB) chahiye. Owner ke download kiye `TEASER_ant_mahabharat.mp4` aur `*_awaaz_*.m4a` sirf sunne ke preview hain; build unhe use nahi karta.
* Laptop: `LAPTOP_PROMPT.md` 1.1 ka prompt, Opus effort low. Pehle `SCENE_TEASERS.md`, phir `TEASER_PREVIEW.md`. HALL-14 ka clip 3 s se shuru (`media\picks.csv`).
* Baaki: L04b aur L04c (TZ_60, TZ_30, TZ_15, TR_06) ke temp take nahi bane; dono scene teasers ke 9:16 version nahi bane.
* Files: `SCENE_TEASERS.md` 1.0, `LAPTOP_PROMPT.md` 1.1, `TEASER_PREVIEW.md` 1.3, `TEASER_NOW.md` 2.1, `CUTDOWNS/`, `tools/` (build_edit 1.7, el_capped 1.7), `MB/PACK/` 2.0; faisla B70 `BRAIN_SEED/DECISIONS.md`.

## Brain ke "kaan", awaaz ke naye takes aur aakhri teer (7 Dec, baad mein) — upar ke faisle nahi badle
* Owner: logon ko teaser ki awaaz pasand aayi, par Kṛṣṇa ki awaaz achhi nahi lagi; Bhīma mein bhaari aadmi ki awaaz aur khatarnak gussa chahiye; Draupadī ka "गोविंदा" fusfusahat jaisa laga, usmein gussa aur thoda rona chahiye. ElevenLabs teaser aur trailer ke liye use kar sakte hain (B71).
* Brain sun nahi sakta, naapta hai: `tools/listen.py` (pitch, jor, saans wali awaaz, kaanpna, seene ka bass) aur `el_capped.py` 1.8 `stt --events`. Naap ne owner ki baat pakki ki [V]: purana गोविंदा sadha hua, patla aur saans wala tha; purane Bhīma mein jor lagbhag nahi tha. Connector registry mein koi "sunne wala" connector nahi mila [V].
* Naye temp takes (ElevenLabs v3, locked voices): Draupadī ke 10, Bhīma ke 10 ("bhaari" effect ke saath: sur 2 semitone neeche, seene ka bass, halki garaj, sabha ki goonj), Kṛṣṇa ki 4 awaazein (purani nayi direction ke saath + 3 nayi Hindi awaazein). Owner audition page par kaan se chunenge; picks pack v3 mein jaayengi. Kṛṣṇa ki locked awaaz owner ki pick ke baad hi badlegi.
* Sabse asli emotion ka raasta [E]: koi insaan line ko asli emotion se bole, phir STS use character ki locked awaaz mein badle.
* Aakhri teer (WAR-14) jaisa hai waisa lock: jalta teer, bhanwar, hazaaron teeron ka suraj, safed flash. Naya niyam har astra ke liye: asli aag, dhuaan aur roshni, kabhi cartoon, game ya anime jaisa nahi (`CINEMA_CRAFT/GRAND_LOOK.md` 1.2).
* KathaDeep ep08 ke adhyay 6-7 (divya drishti, hazaar suraj, Viśvarūpa, Kāla) divya drishyon ka paimana hain. FLD-08 ke clip mein Viśvarūpa dikhana owner ke "haan" par hai, kyunki `CANON_POLICY.md` §4 abhi use Handoff 1 mein nahi dikhata.
* Owner ke zaroori points ab `BRAIN_SEED/MEMORY.md` mein. Jawab Roman Hinglish mein.
* Files: `tools/listen.py` 1.0, `tools/el_capped.py` 1.8, `CINEMA_CRAFT/GRAND_LOOK.md` 1.2, `SEQ_WAR/shots.csv`, `BRAIN_SEED/MEMORY.md`; faisla B71 `BRAIN_SEED/DECISIONS.md`.

## Owner ka sudhaar: lock screen recordings ka, ep08 sirf reference; Bhīṣma ki awaaz bhi bhaari (7 Dec, aur baad mein) — upar ke faisle nahi badle
* Owner: visuals ka lock wahi hai jo owner ki bheji screen recordings se bana (`CINEMA_CRAFT/GRAND_LOOK.md`, B59-B63), super ultra hyper-realistic. KathaDeep ep08 sirf reference hai, lock nahi. Isliye teaser mein ep08 ki wajah se kuch nahi badla; Viśvarūpa wala sawaal wapas, `CANON_POLICY.md` §4 waisa hi (B72).
* Bhīṣma ki awaaz bhi bekaar lagi, bhaari chahiye: L05 ke naye temp takes (unki locked awaaz naye andaaz mein + do bujurg Indian awaazein) halke "bhaari" effect ke saath audition page par (S). Shardul K Kṛṣṇa ki list se hata di, kyunki woh Bhīṣma ki locked awaaz hai.
* Files: `BRAIN_SEED/MEMORY.md`, `BRAIN_SEED/STATE.md`; faisla B72 `BRAIN_SEED/DECISIONS.md`.

## Scene 27 ab "मैं काल हूँ"; laptop ke liye frames + storyboard ka seedha raasta (7 Dec, raat) — upar ke faisle nahi badle
* Owner: scene 27 mein 1000 suraj nahi, "मैं काल हूँ, लोकों का नाश करने वाला" dikhe, aisa gajab ki public pagal ho jaaye. Ab FLD-08: aag aur safed-sone ki roshni ka vishal roop poore aasman mein, anginat haath aur mukut wale sir, dono senayein nadi ki tarah uske jalte mukh mein samati hui, Arjun rath par chhota sa sirf peeche se. Asli aag, dhuaan aur roshni; khoon nahi, kuchle sir nahi (B73).
* `CANON_POLICY.md` 1.5 §4: vishva-roop sirf ek baar, FLD-08 mein (L09 par), aur kahin nahi. Purana 1000-suraj frame laptop par `keep` mein bacha rahega.
* Teer wala frame (WAR-14) waisa hi, owner ko pasand hai.
* Laptop ka naya raasta `STORYBOARD_NOW.md`: naye frames, khud chunna, phir seedha teaser storyboard owner ko. Prompt `LAPTOP_PROMPT.md` 1.2 (Opus, effort low, week ka ~5%).
* Awaaz ke picks (D, B, S, K) abhi bhi audition page par owner ka intezaar; pack v3 unke baad.
* Files: `_gen/kit_shots.py`, `SEQ_FIELD/shots.csv`, `CANON_POLICY.md`, `STORYBOARD_NOW.md`, `LAPTOP_PROMPT.md`; faisla B73 `BRAIN_SEED/DECISIONS.md`.

## Owner ki awaaz picks lock: D-A, B-A, S-A, K-2 (7 Dec, raat) — upar ke faisle nahi badle
* Owner ne chuna: Draupadī ki pukaar D-A (gusse aur aansuon wali cheekh), Bhīma B-A (dahaad phir garaj, bhaari effect), Bhīṣma S-A (unki apni awaaz, sabse gehri), Kṛṣṇa K-2 (Rudra) (B74).
* Kṛṣṇa ki awaaz ab Rudra hai (teaser aur trailer ke liye, owner ki pick). 1 Dec #3 wala faisla upar waisa hi likha hai; woh purani awaaz account mein bachi hai.
* Rudra ka audition take slot se lamba tha (11.2 s, slot 7.8 s), isliye L08 aur L09 usi awaaz aur andaaz mein alag banaye, beech ke lambe ruk chhote kiye, aur divya goonj lagayi. L09 mein "लोकों" kaan se confirm karna hai.
* Pack v3 (`MB_TEASER_PACK_2026-12-07_v3.zip`) chat mein diya; laptop par `<ROOT>` mein rakhna hai.
* Files: `voices.csv`, `PACK/README.md`, runbooks; faisla B74 `BRAIN_SEED/DECISIONS.md`.

## Owner ka vision: grand, hyper-real, continuity bina chook (7 Dec, raat) — upar ke faisle nahi badle
* Owner: film grand dikhe, kapde shaandaar, "boom bam" visuals hamesha; cinematics aur detailing sabse zaroori; continuity aur seamlessness mein koi chook nahi; har character ki apni cheezein (jaise Gāṇḍīva sirf Khāṇḍava ke baad) har scene mein sahi; composition, camera angle, lens, depth, move, light, effects sab; frames itne pakke ki Vids ko galti ka mauka na mile; sab Brain aur har agent mein save ho (B76).
* Saved: `CINEMA_CRAFT/OWNER_VISION.md` (har agent pehle yahi padhta hai, aur kaun kya dekhega), `CINEMA_CRAFT/SIGNATURE_OBJECTS.csv` (hathiyar aur cheezein, kab se kab tak).
* Kapde: har shot mein shaandaar shahi poshak; CE ke "khone" wale pal (gehne dice ke baad, upar ke vastra Karṇa ke hukum par) wahi rahenge, ek baar, zor se (HALL-15).
* Draupadī: gravity ke liye ek kandha dikh sakta hai (owner); kisi ka haath uske badan par nahi, woh apna vastra pakde rahegi; sawaal (row 9) mein poori dhaki.
* Aage: teaser aur trailer Flow aur Vids se; phir yahi script aur frames filmon (CDs) ke liye.

## Laptop ka kaam jud gaya; kaansa kavach; har frame ke pakke niyam (8 Dec) — upar ke faisle nahi badle
* Laptop ke B75-B78 (bundle se) repo mein: sabha ka naksha, har row ki fix-list, Gāṇḍīva aur rath ki plates, aaj ke picks (B79).
* Arjuna ka kavach: kaansa, sone ki kinari, har field frame mein ek jaisa (owner).
* Kāla roop (K11): har haath mein shastra, chakra aag ke saath ghoomta hua (owner).
* Draupadī: jahan FIX_PACK §B kehta hai, ek kandha dikh sakta hai (owner, 8 Dec); kisi ka haath uske badan par nahi; uska sawaal (HALL-06) poori tarah dhaka.
* Naya `CINEMA_CRAFT/FRAME_RULES.md`: har jagah ka pakka "scene block", har shot ki line (size, lens, depth, angle, composition, kaun kahan kya pehne kya pakde, pichhle shot se jod), refs ka kram, 10 baaton ki pick-jaanch, har 4 frame par storyboard mein milaan.

## Laptop ke sawaalon ke jawab: HALL-03, kaansa mukut, daadhi wala Arjun (8 Dec) — upar ke faisle nahi badle
* HALL-03 (L02, Draupadī ko daav par lagana): us waqt gehne aur mukut haare ja chuke hain (2.58), isliye bhai bina mukut aur gehnon ke, par shaandaar reshmi vastra mein, neeche wale board par. B79 mein Brain ki "mukut aur gehne" wali baat galat thi (B80).
* Har prompt mein ab: Arjun ka kavach kaansa sone ki kinari ke saath, mukut gehra kaansa sone ki kirnon ke saath; aur owner ki tasveer wala daadhi wala Arjun (pehle "clean-shaven" likha tha).
* HALL-08: Bhīma ke peeche Kaurav poore reshmi vastra aur gehnon mein; sirf paanch Pāṇḍav HALL-15 ke baad bina upar ke vastra.

## 8 Dec 2026 · B81: trailer sound pack v4
- Pack v4 (`MB_TEASER_PACK_2026-12-08_v4.zip`) = v3 + the trailer's music, effects, beds, walla and Dhṛtarāṣṭra lines. Sent in the chat; extract into `<MB>\` like v3.
- Still silent: TL11 (Yakṣa), TL16 (Sañjaya), TL19 (Duryodhana) until the owner picks their voices.

## 8 Dec 2026 · B82: the owner's teaser storyboard review
- Eight frames are redone (rows 4, 5, 6, 16, 17, 19, 27, 28): `TEASER_REDO_B82.md`.
- Every frame is audited beside its neighbours by agent 08 before FRAME OK (`storyboard.py --audit TEASER`).
- Teaser first; the trailer after it.

## 9 Dec 2026 · B85: laptop ka teaser jud gaya; Gemini Bible ki jaanch — upar ke faisle nahi badle
- Laptop ka B82-B84 repo mein: 29 clips, 95 s teaser, STS awaazein. Naye shots HALL-14B (kheenchna + "Govinda" ek frame mein) aur HALL-08B kit mein; Duhshasana = DSH_C (owner ki haan tak CANDIDATE).
- Laptop ne jo files haath se badli, woh `_gen/frozen.txt` mein; make_kit unhe nahi chhoota.
- Bible ki poori jaanch: `HANDOFF1_TEASER_TRAILER/BRAIN_SEED/BIBLE_REVIEW_9DEC.md`. Uske 7 agents install nahi; watermark crop nahi; CE ke bahar ki lines nahi.
- Agla: owner ki 3 tasveerein (Krishna, Cosmic Krishna, arrow) aate hi Krishna ka naya rang; HALL-08B naya angle; dice; Arjun ka ek chehra.

## 9 Dec 2026 · B86: owner ka saanwla Krishna, Cosmic aur arrow; agents ke naam aur memory — upar ke faisle nahi badle
- Krishna ab owner ki tasveer jaisa: saanwla (shyama), neela nahi; sone ki patti mein ek mor-pankh (owner, 9 Dec). 1 Dec ka neela roop owner ne khud hataya.
- FLD-08 (main kaal hoon) owner ki Cosmic tasveer se; sirf ye theek: chaar safed ghode khade, Arjun ka rath aur kapi-dhvaj, Arjun kaanse kavach mein, senayein khadi.
- WAR-14 owner ke arrow se; teer screen-right ki taraf, shaft par koi akshar nahi.
- Agents ke naam: Vyasa, Sauti, Maya, Drona, Chitrasena, Tumburu, Sutradhar, Sanjaya, Vidura, Dhaumya, Shuka. Har ek ki apni memory; ek waqt ek agent; kaam karke report aur band.
- Laptop har kaam `LAPTOP_LOG.md` mein likhega. Laptop ka kaam: `TEASER_FIX_B86.md` (teaser v2).

## 9 Dec 2026 · B87: Duhshasana ka naya roop, sab characters ek saath lock — upar ke faisle nahi badle
- Duhshasana naye prompt se: bhaari-bharkam, Duryodhan jaisa khandani chehra, baayi bhauh par purana nishaan, ghani moonchh aur chhoti daadhi, panne wala mukut, gehra hara upar aur maroon neeche (A). Doosra vikalp kaansa aur kaala (B). Purana patla chehra hata.
- Teaser ke saare characters ek sheet par; owner har ek par LOCK ya REMAKE bolega. Order: `HANDOFF1_TEASER_TRAILER/TEASER_LOCK_B87.md`.
- "महाभारत" wala gaana rahega (owner).
- Trailer ki awaazein (Brain ki pasand, owner sun ke pakka karega): Yaksha = Guru, Sanjaya = Sanjay, Duryodhan = Shivank S.
- Pehle teaser final, phir trailer.

## 9 Dec 2026 · B88: owner ki baat — kadi se kadi judi film, sach ke saath — upar ke faisle nahi badle
- Film "linked" ho: har ghatna ke peeche ka kaaran (shraap, vachan, apmaan) film mein dikhe; CE ke khilaaf kuch nahi.
- Draupadi wala scene itna sachcha aur gehra ho ki aansoo aa jaayein: rajasvala, ek vastra, baal pakad ke Duhshasana ne ghaseeta (CE 2.60).
- "अंधे का पुत्र अंधा" CE mein nahi hai; film mein nahi dikhega.
- Trilogy ke baad: sach ki jaanch ke saath back-story series (Ekalavya ke baad kya hua, Karna, aadi). Jo CE mein nahi (jaise Barbarik / Khatu Shyam), use "parampara / Skanda Purana" bata ke hi dikhayenge.
- Owner poori script padhega aur sunega (`MB_SCRIPT_READ.zip`), tab kaam aage.

## 9 Dec 2026 · B89: teaser v3 (owner: "haan, v3 do") — upar ke faisle nahi badle
- Sabha chhoti (42.75 s). Draupadi ki nayi line: "मैं आज रजस्वला हूँ… एक ही वस्त्र है… मुझे सभा में मत ले जा!" (CE 2.60.25), sirf uska chehra, choti kheenchi hui, kheenchne wale ki sirf parchhai.
- Pehla "जितम्" aur Bhishma ki line teaser se bahar (trailer mein rahengi).
- Cosmic: owner ki nayi tasveer (black hole, sone ke hathiyaar); clip mein sab sthir, sirf roshni ka chakra ghoomta hai; bijli nahi.
- Naya dhamaka: Karna dhanush kheenchta hai, phir dono astra hawa mein takraate hain (CE 8.67.8-11), phir teer, phir 0.6 s kaala sannata, phir "महाभारत" gaana.
- Owner ka bheja reference trailer dekha aur suna; uski seekh `TEASER_V3_B89.md` mein.

## 9 Dec 2026 · B90: teaser tez aur asli — upar ke faisle nahi badle
- Teaser ab tez (87 s): chhote shots, aakhir mein drum montage. Pehle aapka teer, phir haathi, pahiya, gadaa; phir Arjun close, Karna close, astra takraate hain, phir kaala pal aur "महाभारत".
- Cosmic roop asli lagega aur dheere-dheere bada hota jaayega; animation jaisa nahi, bijli nahi.
- Arjun wahi rahega jo teaser mein ab tak use hua (ARJ_H).
- Awaazein lock: Yaksha = Guru, Sanjaya = Sanjay, Duryodhan = Shivank S.

## 9 Dec 2026 · B92: prompt Devanagari mein, sirf positive shabd — upar ke faisle nahi badle
- LOCK: image, scene/motion aur voice — teeno ke prompt Devanagari mein.
- LOCK: prompt mein sirf woh likho jo dikhna/sunna chahiye; "nahi/kabhi nahi" ki jagah uska positive roop. CE ki dialogue lines jaisi hain waisi rehti hain.
- Teaser 4.0 ke sab 31 shots + card plate + Duhshasana (A/B) ke Devanagari prompt: `TEASER_PROMPTS_HI_B92.md`.

## 9 Dec 2026 · B93: Mahabharata asli ghatna ki tarah — upar ke faisle nahi badle
- LOCK: film itihaas ki tarah dikhegi, mythology ki tarah nahi: sirf CE ki ghatnayein aur lines, asli log, asli jagah, asli physics; vishwaroop aur astra bhi aise jaise camera ke saamne sach mein hue.
- Baad ki kahaniyan (lok-katha, serial ki lines) film mein nahi; back-story series mein "parampara" likh kar.
- Darshak ko utna hi kaha jaayega jitna granth kehta hai ("महाभारत में लिखा है"); DISC card waisa hi rahega. Niyam: CANON_POLICY §9.

## 10 Dec 2026 · B94: realism manual lock, naya trailer — upar ke faisle nahi badle
- LOCK: aapka manual sabse upar ka prompt niyam. Visuals English mein, bola gaya dialogue Devanagari mein (B92 ka "sab Devanagari" isse badla); sirf positive shabd; tag ki jagah saade shabd; still 100-220 shabd, motion 60-150.
- Draupadi ka ek saada vastra, aapka cosmic chitra (bada hota hua) aur Arjun ka vanar-dhwaj waise hi rahe.
- Naya trailer (2:08) Baahubali ki banawat par: studio logo, "KathaDeep Films presents", dheema shuru, bhavya duniya, sabha, vanvaas, Kurukshetra, tez montage, title, phir hook: Kunti aur Karna.
- Teaser 4.0 ke aage logo aur presents card.
