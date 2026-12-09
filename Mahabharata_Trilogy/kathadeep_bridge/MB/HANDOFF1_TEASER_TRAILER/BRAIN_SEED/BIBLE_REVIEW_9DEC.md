# Gemini "Mahabharata Bible" — poori jaanch aur meri raay
id: HT1-BIBLE-REVIEW · version: 1.0 · date: 2026-12-09 · status: READY

[V] = maine file/data mein khud jaancha. [E] = andaaza ya yaad se; pakka nahi.
Bible ki files repo mein nahi rakhi (B85); yahan sirf unki jaanch hai.

## 1. Ek line mein
Hum peeche nahi hain. Teaser ban chuka hai; Bible ka "teaser plan" hamare hi 95 s teaser ki samiksha hai [V].
Bible ek style + process framework aur prompt vault hai, script nahi. Lagbhag 60-70% wahi hai jo hamare kit mein pehle se hai [E: ginti nahi, padh kar raay].
Isme 6-8 kaam ki cheezein hain jo lena chahiye, aur 5 cheezein jo nahi lena chahiye.

## 2. Hum kahan hain (9 Dec)
| Kaam | Haal | |
|---|---|---|
| Teaser | 95.0 s, 29 clips Vids par, STS voices, -13.95 LUFS, TP -1.5 (B84) | [V] |
| Teaser ke chhote kaam | dice HALL-02/05 mein 1.5 s baad pip wale dice; HALL-11 chehre drift; FLD-02 safed dhanush; FLD-06 Krishna ka mudna; Arjun ki daadhi alag-alag; HALL-03 board ka kona; Vids ka sparkle mark | [V] laptop §12-13 |
| Naya | HALL-08B ka frame HALL-14B jaisa hi hai: dekhne mein "duplicate" lagta hai (Bible ne bhi pakda) | [V] dono ka frame ek |
| Trailer audio | pack v4 poora; sirf TL11 Yaksha, TL16 Sanjaya, TL19 Duryodhana ki awaaz baaki | [V] |
| Trailer picture | 56 frames mein 22 bane, 34 baaki; phir clips | [V] |
| Kit | B84 laptop kaam merge; check_kit READY | [V] |

## 3. Bible ki 28 files, ek-ek
| File | Kya hai | Kaam ka? |
|---|---|---|
| README_QUICKSTART | package ki list, 3 step launch | sirf jaankari |
| CLAUDE.md (showrunner) | Stage 0 gate (6 sawaal), 4-stage scene loop, 3-strike rule, file naam P0-P3, ledger | 3-strike rule haan; baaki hamare paas (START_HERE, check_kit, BRAIN) |
| asset_registry.json | anti-Roman ban list; "director_locked_favorites" mein Cosmic Krishna aur arrow ki jagah | ban list haan; favourites = aapki Flow wali tasveerein |
| continuity_ledger.json | khaali dhaancha (axis, light, audio bed) | hamara STORY_STATE.csv + scene_dna isse aage hai |
| master_bible (13 section) | rang-arc, anti-TV-serial/anti-Roman list, cast DNA, camera/lens/light, realism, astra 4-stage, continuity, grade, sound, title cards, Flow/Vids playbook, 7 scene breakdowns, workflow | dekhiye §6 |
| prompt_vault (V1-V6) | 6-angle cast sheets, Cosmic Krishna, 11 astras, mahal/rath/hathiyar, set-pieces, music + awaaz | dekhiye §6 |
| teaser_10on10_upgrade_plan | hamare teaser ke 8 dosh, R1-R5 replacement, M1-M8 drum montage, audio checklist | dekhiye §4 |
| trailer_blueprint | 2:15, 4 act, cut-speed badhti hui, 1 s sannata, title slam, stinger | dekhiye §5 |
| 7 agents (.claude/agents) | script, look, vfx, prompt compiler, sound, QC, post | install NAHI (§7) |
| scripts/extract_qc_pack.py | ffmpeg se contact sheet, pehla/aakhri frame, audio QC; network nahi | idea theek; laptop pehle se 12-frame grid banata hai |
| 12 khaali .gitkeep | folder dhaancha | kuch nahi |

## 4. Teaser ke 8 dosh — har ek par jawab
| # | Bible kehta hai | Meri raay |
|---|---|---|
| 1 | sparkle watermark: 2.39 crop + 1.04x scale se hatao | **NAHI.** Mark chhupana Google ki sharton aur AI-disclosure ke khilaf; hamara B46 niyam: mark jaisa hai waisa. 2.39 look theek, mark chhupane ke liye nahi. |
| 2 | 0:15 dice pip wale ban jaate hain | **SAHI** [V laptop §12b]. HALL-02/05 dobara Vids, ya sirf pehle 1.2 s. |
| 3 | 0:34-0:38 kapda kheench akda hua, choti bandhi; 0:43 wahi clip dobara | Duplicate wali baat **SAHI** [V]: HALL-08B = HALL-14B ka frame. Sujhav: 08B naya frame, alag camera (Duhshasana ka MCU, Bhima ki taraf mudta). Choti: CE mein use baalon se ghaseeta gaya [E: 2.60.22 yaad se], to sabha mein khule bikhre baal sahi; 14B prompt mein khule likhe hain, clip mein choti dikhi ho to woh drift [E: dekhna baaki]. |
| 4 | 0:55 aur 1:15 neela Krishna cartoon lagta hai | **SAHI**, aap bhi yahi keh rahe ho. Shyama (saanwla, neela nahi). §8 plan. |
| 5 | Arjun ke 3 alag chehre (1:01, 1:08, 1:17) | **SAHI** [V laptop: daadhi FLD-07/11 mein poori, prompt mein chhoti]. Ek portrait + sheet se teeno frame edit. |
| 6 | 1:12 Kaal roop "calendar-art moorti", chakra cartoon | **Aadha sahi** [E: frame dekha nahi]. Aapka Cosmic Krishna yahan lagao. |
| 7 | 1:17 se 1:19 din se jamuni toofan ka jump | **SAHI**; WAR-14 shaam (dusk) ka hai par jump bada hai. Aapka arrow lagao. |
| 8 | title cards generic peele, bokeh; letterbox gayab | Raay [E]: cards ke rang/font par khula hoon; letterbox shots aur cards mein ek jaisa rakhna sahi niyam hai. Build mein chhota kaam. |

Audio checklist par:
- Sabha awaazon par 2.2 s pathar-hall reverb, maidan par khuli hawa: **haan**, sasta ffmpeg kaam [E: build_edit mein abhi reverb nahi].
- Bhima ki chhaati 110 Hz +3 dB, "Govinda" ki reverb tail: B84 mein milta-julta ho chuka [V §13].
- "Kaalosmi" ke neeche sub-bass, baaki shor neeche: haan.
- Title ka gaaya "Ma-ha-bha-ra-ta" hatao: **aapka faisla** (B68 mein aapko pasand tha). Meri raay: rakho; ghanta + shankh uske saath jod sakte hain.
- "kim akurvata": pack L10 ka STT "किमकुर्वत" sunta hai, jo sandhi ka sahi roop hai [V]. "a" kaan se saaf sunai deta hai ya nahi [E]; chahiye to sasta dobara banega.
- Act I 10-12 s chhota karo, 0:37 par Kurukshetra: **aadha.** Sabha hamari kahani ka dil hai ("ek prashna"). 4-6 s kas sakte hain (HALL-04/07 ke beech) [raay].
- -14 LUFS / -1 dBTP: hum -13.95 / -1.5 par [V]; theek.

R1-R5 aur M1-M8 par:
- R1 dice, R5 ek Arjun: **lo** (hamare shots ke dobara-banao ki tarah, hamare prompts mein).
- R2 laal Banarasi saree, kapda badhta hua: **NAHI.** CE: woh ekavastra thi (ek vastra) [E: 2.60 yaad se]; hamara kora sooti vastra rahega. Badhta kapda CE mein hai [E: 2.61.40-41], par teaser mein "no miracle on screen" aapka faisla.
- R3 Duryodhana-Shakuni smirk: CE mein vow Duhshasana ke khilaf hai (2.61.44-45), isliye Duhshasana sahi. Par naya angle chahiye (upar #3).
- R4 shyama Krishna: **lo**, aapki tasveer se.
- M1-M8 drum montage: teaser ke liye **nahi** (34 trailer frame pehle). Inme se kai trailer ke shots se milte hain (chakravyuh, Ghatotkacha, Karna).

## 5. Trailer blueprint (2:15) par
Lene laayak: 4 act, cut-speed badhti hui (4 s se 0.8 s), title se pehle 1 s poora sannata, title slam, aakhir mein Dhritarashtra stinger. Hamara trailer abhi lagbhag 2:54 hai [V test 174 s]; 2:15-2:30 tak kasna achha rahega [raay].
CE wale achhe pal (lo): Duryodhana "sui ki nok" (5.125.26); "main kaal hoon... pehle hi mare ja chuke" (Gita 11.32-33); Karna ka dhansa pahiya; Ghatotkacha aur Vasavi Shakti; Ashwatthama ki seenk aur mani; Mahaprasthan ka kutta; Maya Sabha mein Duryodhana ka girna [E: sab yaad se, line-by-line CE jaanch baaki].
NAHI (CE mein nahi, TV-serial jaise) [E: yaad se]:
- Bhishma "Aaj se mera jeevan... sinhasan ka rakhwala" aur VO "Kuch samrajya patthar se..."
- Shakuni "Yuddh talwar se nahi, chhal se"
- Draupadi "Agar Dharma chup hai..."
- Karna "Aaj ya toh tu nahi... ya main nahi"
- Bhima khambha todta hua; Nagastra se Arjun ka mukut udna (CE mein mukut gira [E: 8.66], par "tod kar udna" style hai).
Hamara niyam: har line ka CE source.

## 6. Master bible aur vault: kya lena
**Lena:**
1. Anti-Roman/anti-Western negative suffix har frame prompt mein (hamare B47 Mughal fix jaisa) — sasta aur kaam ka.
2. Shyama Krishna (aapka faisla) — §8.
3. Aapka Cosmic Krishna (FLD-08) aur arrow (WAR-14) "locked favourite" ki tarah.
4. Sabha ke baad Draupadi ke baal khule (HALL-10 se aage); kamre wala HALL-06 bandha reh sakta hai [CE E].
5. 3-strike rule: ek shot 3 baar fail = prompt badlo ya shot badlo, aage na ghisto.
6. 1 frame/sec contact sheet QC (laptop ke 12-frame grid jaisa).
7. Trailer grammar §5.
8. Sabha/maidan reverb.
**Na lena / dhyaan:**
1. Watermark crop (upar).
2. Unke 7 agents (§7).
3. CE ke bahar ki lines (§5).
4. Draupadi laal Banarasi saree sabha mein (ekavastra).
5. Arjun ka midnight-indigo kavach: aapne kaansa (bronze) lock kiya hai.
6. "ARRI Alexa 65 / Rajamouli" jaise naam prompt mein: model ko kam farak padta hai [E]; hamara FRAME_TAIL wahi kaam karta hai.
7. "Nano Banana 3", "Omni 1.2" jaise naam: hum jo tool chala rahe hain wahi rakho; naam ka dawa maine jaancha nahi [E].

## 7. Agents aur tokens
- Is cloud session mein koi agent nahi chal raha [V]. Laptop session idle hai, 7-din limit ki chetavni dikh rahi hai [V].
- Bible ke 7 agents `model: inherit` aur parallel chalte hain: har scene par 7 bade model ek saath = token jalna. **Install mat karo.**
- Niyam (pakka): agent tabhi jab uska kaam ho; ek waqt ek; effort low; laptop prompt mein bhi yahi.

## 8. Krishna ka rang — plan (aapki tasveer aate hi)
1. Aap Flow wali 3 tasveerein chat mein bhejo: Krishna, Cosmic Krishna, arrow.
2. Main dekh kar KRISHNA ka naya lock likhunga (shyama, wahi chehra/mukut/peetambar), CE: "kṛṣṇa" = saanwla [E].
3. Teaser ke Krishna frames FLD-03, FLD-05, FLD-06, FLD-09: Flow mein "sirf twacha ka rang badlo" edit, baaki sab wahi; phir 4 Vids clip.
4. FLD-08 = aapka Cosmic Krishna; WAR-14 = aapka arrow.
5. Trailer ke Krishna frames naye lock se hi banenge.

## 9. Meri independent raay
- Bible achha "style aur discipline" dastavez hai; uski sabse kaam ki cheez hamare teaser ki **baahar ki aankh** se samiksha hai: 8 mein se 6 baatein sahi hain.
- Uski kamzori: kahani aur dialogue CE se nahi, TV-serial yaad se; aur watermark chhupana jaisi galat salah.
- Hum peeche nahi; bas teaser ke 6-7 chhote fix aur trailer ke 34 frame bache hain.
- Kram: (1) Krishna rang + Cosmic + arrow, (2) HALL-08B naya angle, dice, Arjun ka ek chehra, (3) teaser v2 build, aap dekho, (4) phir trailer frames.
