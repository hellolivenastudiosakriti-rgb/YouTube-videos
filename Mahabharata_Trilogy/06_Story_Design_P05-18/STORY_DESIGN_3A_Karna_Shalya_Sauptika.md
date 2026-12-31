# Film 3A · शेष (Karṇa, Śalya, Sauptika)

**Story Design Document · v1 · 30 Dec 2026.** This is the design of the fifth theatrical film, sequence by sequence, built only from the scene spines `SCENE_SPINE_P08_Karna.md`, `SCENE_SPINE_P09_Shalya.md` and `SCENE_SPINE_P10_Sauptika.md` in `01_Research/07_Scene_Spine_P05-18/` (BORI CE). The screenplay comes next and will follow this document.

- **Title:** "शेष" ("what is left") is a **working title**. The word runs through all three books: "What remainder do we sit and wait for?" (9.3.14, 32); "one share is left, and it is mine" (9.15.17); "five are left" (8.51.50); "I alone am left" (10.10.6, sense); "seven are left of the Pāṇḍavas, and of Dhṛtarāṣṭra's men we three" (10.9.47). Later Bhīṣma says it as a rule: a remainder of a debt, of a fire and of an enemy grows again and again, however small, if nobody stops it (12.138.58, sense; the only place in the CE). A debt is Karṇa, an enemy is Duryodhana, a fire is Aśvatthāman. Other choices: "सूर्यपुत्र" and "नींद". The Captain decides.
- **Running time:** 3h22 (202 min), with the interval at 1:42, on the light that leaves Karṇa (8.67.24–27). The locked plan says about 3h15 (`00_PLAN_P05-18_FILMS.md`). Section 9 has a trim list down to 3h06.
- **How it is checked:** `python3 -I tools/check_story.py` reads the three tables in this file (sequences, series, deferred), then checks three things:
  - every card of the three spines is placed;
  - the minutes add up;
  - the beat rules hold.
- **What the check writes:** the minute-by-minute map `generated/BEAT_MAP_3A.md` and the chart `generated/INTENSITY_3A.svg`.
- **Cards:** every scene names its spine card IDs. Only the "Lines (CE)" of those cards may be spoken. Anything written to join scenes is [सेतु]/[BRIDGE]: it adds no event, no result and no fact.
- **Sequence IDs:** `F01`–`F68` (1A = A, 1B = B, 2A = C, 2B = E). Series episodes run on from S50.

![3A beat/drop map](generated/INTENSITY_3A.svg)

---

## Captain ke liye: ek nazar mein

**Kahani ek line mein:** yudh teen baar khatm hota hai, aur teenon baar kuch bach jaata hai. Pehle ek bhai, jise koi bhai nahi kehta. Phir ek raja, jo paani ke neeche so raha hai. Phir ek beta, jise neend nahi aati.

**Film ka sawaal:** *yeh rukta kyun nahi?* CE khud yeh sawaal poochta hai. Aath baar ek hi vaakya aata hai: "…aur phir bhi maar-kaat ruki nahi" (9.23.23–30). Film mein chhah baar darwaza khulta hai, aur chhah baar koi bahar nahi nikalta:
1. Aśvatthāman, Duryodhana ka haath pakad kar: "**Dhikkaar hai yudh par! Sandhi kar lo**" (8.64.20–28). Karṇa abhi zinda hai.
2. Boodhe Kṛpa, usi raat: "raja ke saamne jhuk jaana behtar hai" (9.3.45).
3. Duryodhana paani ke andar se: "dharti tum le lo, main van chala jaaunga" (9.30.41–50).
4. Gada-yudh mein **woh ek vaar jo usne nahi kiya** (9.57.36–38).
5. Aadhi raat, bargad ke neeche: "chalo, Dhṛtarāṣṭra, Gāndhārī aur Vidura se pooch lein" (10.2.30–33).
6. Subah, nadi kinaare: astra **vaapas** le lo (10.15). Arjuna le leta hai. Doosra nahi le paata.

**Film ka dhaaga: neend.** Jod hamara hai, par har beat CE ka hai:
1. **Film chaar aadmiyon se khulti hai jinhe neend nahi aa rahi**: Karṇa, Duryodhana, Duḥśāsana, Śakuni (8.1.4–8). Teen din baad chaaron nahi rahenge.
2. Yudhiṣṭhira: Karṇa ke dar se terah saal neend nahi aayi (8.46.16).
3. Karṇa: "ya main so jaaunga, un dono ke haathon maara gaya" (8.57.36).
4. Karṇa ke girne ki raat **dono senaayein chain se soti hain**, ek hi mare hue aadmi ke liye (9.6.20, 39–41).
5. Śalya dharti par gire, "jaise so gaye hon" (9.16.54).
6. Duryodhana jheel ke paani mein **soya hua** hai (9.28.51).
7. "Beta, bas aaj ki raat so jao" (10.4.5). "Aise aadmi ko neend kahan?" (10.4.21).
8. Soya hua shivir (10.8). Marte hue log kehte hain: **Arjuna kabhi soye hue ko nahi maarta** (10.8.118).
9. **Aakhiri scene: Draupadī uth khadi hoti hai** (*uttasthau*, 10.16.36).

Yaani film chaar jaagte hue mardon se shuru hoti hai, aur ek uthti hui maa par khatm hoti hai.

**Doosra dhaaga: haath.** Kandhe par rakha haath (Karṇa ka Yudhiṣṭhira par, 8.33.36). Arjuna ki **paseene se bheegi hatheli** (8.50.47), aur Karṇa ka vaakya "rajkumar ke haathon mein paseena nahi aata" (8.57.39). Ek haath dhanush par, ek pahiye par (8.67.8). Suraj ke laal haath bete ke shareer par (8.68.38). Arjuna ka apni jaangh par haath (9.57.18). Andhe raja ka haath Kṛṣṇa ke haath mein (9.62.36). Muth jo haath se chipak gayi (10.8.136). Khuli hatheli par mani (10.16.19).

**Dhaancha:**

| Hissa | Samay | Kya hota hai | Oonchai |
|---|---|---|---|
| Opening · Shuruaat | 0:00–0:03 | Chaar aadmi, ek diya, neend nahi | 3 → 6 |
| I · Solahvaan din | 0:03–0:22 | Andha raja anjaam bhaanp leta hai. Karṇa senapati. "Yudh ka aatithya do." Nakula ke gale mein dhanush | 8 |
| II · Saarathi | 0:22–0:43 | Karṇa kehta hai: mujhme bas ek cheez kam hai, saarathi. Śalya maan jaata hai, ek shart par. Kauwa aur hans. Do shraap, khud Karṇa ke munh se | 8 |
| III · Kandhe par haath | 0:43–0:56 | Karṇa Yudhiṣṭhira ko pakad kar chhod deta hai. Bhīma ka krodh. Aśvatthāman ki pehli koshish | 9 |
| IV · Ek kamra | 0:56–1:11 | Yudhiṣṭhira: "Gāṇḍīva kisi aur ko de do." Arjuna talwaar uthata hai. *Aap* se *tum*. Phir dono bhai rote hain | 9 |
| V · Pahiya | 1:11–1:42 | Pehla paseena. Duḥśāsana. Vṛṣasena. Sabha ke wahi log gol ghere mein. Dori tooti hai, pahiya dhansta hai | 10 |
| VI · Suraj nahaane jaata hai | 1:42–1:48 | Pita ke laal haath bete ko chhoote hain. "Aaj main raja hoon" | 6 |
| VII · Aankhein jo khul gayin | 1:48–2:02 | Duryodhana ka eemaandaar jawaab. Yudhiṣṭhira apni hi gaadi chalata hai, aur aankhein khol deta hai | 9 |
| VIII · Khaali dharti, kaala paani | 2:02–2:20 | Śakuni rota hai. Gyarah senaon mein se ek aadmi. Jheel, shikaari, juaari ka aakhiri daanv | 8 |
| IX · Jaangh, aur uske baad | 2:20–2:44 | Arjuna ka ishaara. Phool haarne waale par. Rath jo pehle se raakh tha. Kṛṣṇa zor se rote hain. Ek ghada paani | 9 |
| X · Raat | 2:44–3:02 | Ullu. Darwaze par koi khada hai. Soya hua shivir (sirf aawaazein). Duryodhana ki maut; Sañjaya ki drishti gayi | 9 |
| XI · Jo bacha | 3:02–3:22 | "Yeh jeet haar jaisi hai." Draupadī. Do suraj ek nadi par. Shraap, mani, aur ek maa uth khadi hoti hai | 10 |

**Bore na ho, iske liye jaanche gaye niyam** (script khud jaanchta hai):
- Har 12 minute ke andar ek hook. Asal mein sabse lamba faasla 3 minute hai.
- Har bade action ke baad 8 minute ke andar ek shaant pal.
- Interval 50% par, us roshni par jo Karṇa ke shareer se nikal kar aasmaan mein jaati hai aur jise **sab** dekhte hain.
- Aakhiri 30 minute mein film ki sabse oonchi teevrata aati hai.
- **Film mein teen alag filmein hain, teen alag rang mein:** pehle hisse mein suraj aur dhool, doosre mein khaali maidan aur kaala paani, teesre mein raat, phir subah ki nadi. Koi do gada, do rath, do maut ek jaisi nahi dikhti.
- **Raat ka hamla dikhaya nahi jaata, suna jaata hai:** ek diya, parchhaai, pairon ki aahat, naam, aur phir wahi jheengur. CE ke saath sach bhi, aur parivaar ke saath dekhne laayak bhi.

**CE jo sabko chaunka dega** (popular kahani se alag, aur behtar):
1. **Karṇa nihattha nahi maara jaata.** Ek haath se pahiya, doosre se dhanush; woh lad raha hai (8.67.8–11).
2. **Kṛṣṇa ke chaar aarop, chaaron ek hi sabha ke** (8.67.1–5). Abhimanyu, laakh ka ghar, zeher: yeh sab yahan CE mein nahi hain.
3. **"Devta bhi jhooth bolte hain"** (8.48.11): yeh dharmaraj Yudhiṣṭhira kehte hain. Aur Arjuna unhe pehli baar "tum" kehta hai (8.49.73–87).
4. **Jaangh ka ishaara Arjuna karta hai, Kṛṣṇa nahi** (9.57.18).
5. **Phool do baar baraste hain, dono baar haarne waale par** (9.56.65; 9.60.51).
6. **Draupadī ke bete soye hue nahi maare gaye**: paanchon jaage, dhanush uthaya, lade (10.8.44–58). Aur Aśvatthāman koi paanch sir nahi laata; woh sach bolta hai: "paanchon bhai zinda hain" (10.9.48).
7. **Mani maathe se kaati nahi jaati.** Woh khud nikaal kar khuli hatheli par rakh deta hai (10.16.19). Koi ghaav nahi.
8. **Draupadī kehti hain: "guru ka beta mere liye guru hai"** (10.16.33).

**Lambaai:** 3h22, 2A aur 2B jitni hi. Teen parva ek film mein hain, isliye yeh hamari sabse tez film hai: 68 sequences, har ek 2 se 6 minute. Chhota chahiye to section 9 mein 16 minute ki kataut hai (3h06 tak), ek bhi MAIN scene khoye bina.

**Captain ke faisle (jaldi nahi, screenplay ke saath-saath):**
1. Naam: शेष, सूर्यपुत्र, ya नींद. (Meri salaah: शेष. Trailer aur poster par "सूर्यपुत्र" achha lagega, par film Karṇa ke baad bhi 100 minute chalti hai.)
2. Lambaai: 3h22 ya 3h06.
3. Film ki aakhiri tasveer: Draupadī uthti hui, ya uske baad taaron mein ek hiran jiske peeche dhanurdhar hai (10.18.13–14). (Meri salaah: dono, pehle Draupadī, phir taare aur 18.26 ka vaakya.)
4. Kālarātri ka sapna: CE kehta hai ki yoddha yudh ke pehle din se har raat ek laal kapde waali aurat ko sapne mein dekhte the (10.8.66–67). Kya 2A aur 2B ki raaton mein ek-ek chup shot daal dein, taaki 3A mein woh saamne aaye to darshak pehchaan lein? (Meri salaah: haan; dono shot ek saath shoot ho sakte hain.)
5. Karṇa ka haath Yudhiṣṭhira ke kandhe par: paanch second, bina sangeet, bina kisi safaai ke. (Meri salaah: haan. CE bhi koi kaaran nahi deta.)
6. Kṛṣṇa ka zor se rona (9.62.36): poora dikhayein? (Meri salaah: haan. Yeh aaj tak kisi ne nahi filmaya.)

---

## 1. The central story

**Whose film:** in turn Karṇa's, Duryodhana's and Aśvatthāman's: three friends who sat in one camp and are the last three commanders worth the name. Karṇa asks for a fair fight and gets a wheel in the mud. Duryodhana asks for one man at a time and gets a mace on the thigh. Aśvatthāman asks for nothing and gets a night. On the other side one man goes through all three: Yudhiṣṭhira, who wins everything and says "this victory has the face of a defeat" (10.10.12).

**The question the audience carries.** *Why does it not stop?* The CE says it itself, eight times: "and still the slaughter did not stop" (9.23.23–30). In the first half the question has a name: *will one of them say the word "brother"?* After the interval: *where is he?* In the last hour: *who is still awake?*

**The motto of this document** (not spoken in this film; it belongs to 3B): what remains of a debt, of a fire and of an enemy grows again and again, however small, if it is not stopped (12.138.58, sense).

**The thread: sleep.** Each row is a CE event; the joining is ours.

| # | Sleep | Verse | Card |
|---|---|---|---|
| 1 | Four men who find no sleep | 8.1.4–8 | KA-01-01 |
| 2 | "For thirteen years, in fear of him, I have found no sleep by night" | 8.46.16 (told first at 8.5.77) | KA-06-07 |
| 3 | "Or I shall sleep, killed by those two" | 8.57.36 | KA-07-17 |
| 4 | "Since he heard that his sister's son was killed Keśava sleeps in pain" | 9.4.11 | SH-01-07 |
| 5 | Two armies sleep happily the same night, for the same dead man | 9.6.20, 39–41 | SH-01-11 |
| 6 | Śalya on the earth, "as if fallen asleep" | 9.16.54 | SH-01-23 |
| 7 | "Today I shall take the king's long wakefulness away" | 9.26.20 | SH-02-09 |
| 8 | A king asleep under the water; "or, killed by us, you will sleep on the ground" | 9.28.51; 9.30.33 | SH-02-16, 02-24 |
| 9 | Night takes everyone but one; "sleep just this night, child"; "where is sleep for such a man?" | 10.1.31–33; 10.4.5, 21 | SP-01-04, 01-11, 01-12 |
| 10 | "To kill the sleeping is not honoured"; the camp | 10.5.9; 10.8 | SP-01-13, 01-21 to 01-28 |
| 11 | The dying, of Arjuna: he does not kill one who sleeps | 10.8.118 | SP-01-28 |
| 12 | A mother gets up | 10.16.36 | SP-02-23 |

**The second thread: hands.**

| Whose hand | What it does | Verse | Card |
|---|---|---|---|
| Karṇa | wipes the bow again and again | 8.45.33 | KA-06-04 |
| Karṇa | touches his brother's shoulder and lets him go | 8.33.36–40 | KA-05-02 |
| The sworn men | hold Kṛṣṇa's two great arms, glad | 8.37.13 | KA-05-08 |
| Arjuna | sweats, before the duel | 8.50.47 (Karṇa thinks not: 8.57.39) | KA-07-03, 07-17 |
| Aśvatthāman | presses Duryodhana's hand: "shame on war" | 8.64.20 | KA-08-16 |
| Karṇa | shakes both; then one on the bow and one on the wheel | 8.66.43; 8.67.8 | KA-09-05, 09-09 |
| The Sun | touches the body with red hands | 8.68.38 | KA-09-14 |
| Yudhiṣṭhira | the fine hand that threw dice throws a spear | 9.16.47 | SH-01-22 |
| Duryodhana | touches Sañjaya's shoulder, beside the lake | 9.28.47 | SH-02-16 |
| Arjuna | strikes his own thigh: the sign | 9.57.18 | SH-04-08 |
| Kṛṣṇa | takes the blind king's hand and weeps aloud | 9.62.36 | SH-04-26 |
| Aśvatthāman | cannot let go of the hilt; plucks a reed with the left; opens both with the jewel | 10.8.136; 10.13.17; 10.16.19 | SP-01-30, 02-13, 02-21 |

**The third thread: what is left.** The film counts, and the numbers are the CE's:

| When | What is left | Verse |
|---|---|---|
| Day 16, dawn | "It has little left; I hold it equal to straw" | 8.7.24 |
| Day 17, before the duel | "Five great car-warriors are left" | 8.51.50 |
| Night after day 17 | "What remainder do we sit and wait for?" | 9.3.14, 32 |
| Day 18, noon | "One share is left, and it is mine" | 9.15.17 |
| Day 18, afternoon | of eleven armies: nobody whom he can see | 9.28.14–16 |
| Dawn after | seven, and three | 10.9.47–48 |
| Morning | one jewel, "thinking it was what his teacher had left over" | 10.16.34 |

**Six open doors.** Peace is still possible six times. Each door is a CE verse, and each is filmed with one held shot of an opening that nobody goes through: 8.64.20–32 (F32); 9.3.45 (F38); 9.30.41–50 (F48); 9.57.36–38 (F52); 10.2.30–33 (F59); 10.15 (F67).

**The arc:**
- Four men lie awake over what they did in a hall (KA-01-01). The blind king hears that Karṇa is dead, and guesses how (KA-01-11).
- Day sixteen: a guest asks for war (KA-02-02), a bow is laid round a brother's neck (KA-02-10), a goad falls (KA-02-15).
- Karṇa says what he lacks: a driver (KA-03-06). The driver he gets has promised his enemy to break his heart (KA-03-09; 5.8 in 2A).
- Day seventeen: he tells his two curses himself (KA-04-11, 04-13). He puts his hand on Yudhiṣṭhira's shoulder and lets him go (KA-05-02).
- One room, one bed, one sword: the war nearly ends between two brothers (KA-06-11 to 07-02).
- Two sons and a brother fall (KA-07-10; 08-05; 08-08). The men of the hall stand in a ring again, and now the stake is alive (KA-08-10). A string breaks (KA-08-18); a wheel sinks (KA-09-05). **INTERVAL** on the light that all see (KA-09-11).
- The Sun goes to bathe (KA-09-14). "Today I am king" (KA-09-18).
- Duryodhana gives four reasons against peace, and each is a thing he did (SH-01-07). Śalya falls to eyes that open (SH-01-22). Śakuni weeps (SH-02-11).
- An empty earth; a lake; hunters (SH-02-13 to 02-21). A gambler's throw (SH-02-27). The sign (SH-04-08). Flowers for the loser (SH-04-19). A car that was already ash (SH-04-22). Kṛṣṇa weeps in a blind man's house (SH-04-26). One jar of water makes the last commander (SH-04-32).
- An owl (SP-01-04). A guard at a gate (SP-01-16). The camp (SP-01-20 to 01-31). A king smiles and dies at dawn, and a narrator loses his sight (SP-01-37, 01-38).
- One charioteer (SP-02-01). A mother (SP-02-06). Two reeds of fire (SP-02-13 to 02-16). A curse (SP-02-21), a jewel (SP-02-23), and "do now what comes next" (SP-03-04).

**The bookend:**
- **Opening:** one lamp, four men, no sleep.
- **Ending:** a bank in the morning, a woman who gets up from the ash; then the stars.
- **With 2B:** 2B ends with a man who walks in front of Arjuna, his feet above the ground. 3A begins the same night in the other camp (8.1.1–8); three nights later that man stands at a gate (10.6.3–6).
- **With 1A:** the hand that put down the stakes throws a spear; the covered face opens its eyes (2.71.3, 9–11 ↔ 9.16.38–39). The dance "cow! cow!" is danced back (2.68.19 ↔ 9.58.4). Droṇa's reeds (1.122.16–17) become his son's reed (10.13.17).
- **With 3B:** the hand on the shoulder, "today I am king", the king's look at a dead man's feet, the iron man, the truth about 8.61: all are paid there (11.11; 11.14; 11.27; 12.1).

**Kṛṣṇa's thread (3A):** he says "do not leave a disease untreated" of the very man who will do the night (KA-02-03). He bows down before a king on a bed (KA-06-20). He hears "and in your joy you will comfort Kuntī" (8.63.82, sense), and says nothing (KA-08-14). He treads a car down with two feet (KA-09-02). He holds Balarāma with two arms (SH-04-13). He says "I devised these means" (SH-04-20). He weeps (SH-04-26). He turns his face towards a dark camp (SH-04-28). He knew, he said so, and nobody in the CE asks him why it was not enough. The film does not explain it either.

**The camera of this war** (kept from 2A and 2B): the Pāṇḍavas in the west, left to right; the Kurus in the east, right to left. In Karṇa's last hour he faces west, and the low sun is in his eyes. At the lake the rule ends: a man comes up alone in the middle of the frame. In the night there are no sides.

## 2. Act structure

| Act | Time | Sequences | Purpose | Ends on |
|---|---|---|---|---|
| Opening · Four men awake | 0:00–0:03 | F01 | The evening of 2B's last day, in the other camp: four men, one lamp | The title, on a wick that nobody blows out |
| I · A guest, a field, a bow: the sixteenth day | 0:03–0:22 | F02–F08 | The king guesses the end. Karṇa takes a seat in which two old men died. A guest asks for war; Kṛṣṇa shows the field; a bow is laid round a brother's neck | A goad that falls out of a hand |
| II · The driver | 0:22–0:43 | F09–F15 | The honest list; the king with three folds on his brow; the crow; two curses told by the man who carries them | A son falls beside his father's car |
| III · A hand on a shoulder: the seventeenth day, to noon | 0:43–0:56 | F16–F21 | Karṇa holds the king of the other side and lets him go. The first try of a man with a dead father | "Kill Karṇa"; and Kṛṣṇa turns the car the other way |
| IV · One room | 0:56–1:11 | F22–F26 | A bed, a sword, a word. The war nearly ends between two brothers | Two men wash their faces |
| V · The wheel: the seventeenth day, to its end | 1:11–1:42 | F27–F35 | Every debt of the hall is paid in blood; the hall itself stands round the last fight | **INTERVAL:** a light leaves a body, and everybody sees it |
| VI · The Sun goes to bathe | 1:42–1:48 | F36–F37 | What a war looks like when the man it was fought on is gone | "Today I am king" |
| VII · The eyes that open: the night, and the eighteenth morning | 1:48–2:02 | F38–F43 | The four reasons; two armies asleep for one dead man; the gentlest man in the war takes his share | An army that runs, and a king who cries "Do not go!" |
| VIII · The empty earth; the lake | 2:02–2:20 | F44–F49 | Śakuni weeps; the narrator is caught; one man is left of eleven armies | A man comes up out of black water, laughing at five |
| IX · The thigh, and after | 2:20–2:44 | F50–F57 | One duel, one sign, one blow that was not struck; then every victor must look at what he has won | One jar of water on a dying man's word |
| X · The night | 2:44–3:02 | F58–F62 | An owl teaches a man. A god stands at the gate. The camp is heard, not seen | A king smiles and dies; a narrator goes blind |
| XI · What is left: the morning after | 3:02–3:22 | F63–F68 | The winners have lost. A mother sits down; a reed becomes a sun; one man can call his fire back | A mother gets up; then the stars |

## 3. Sequence table (checked by the script)

Intensity is one value per minute, 1–10. The beat types are:
- `HOOK`: a question or a shock that pulls the viewer forward;
- `SET`: an action or spectacle peak;
- `TURN`: a decision that changes the story;
- `QUIET`: a breath;
- `TITLE`, `INTERVAL`, `END`.

An ID written with `~` is an excerpt: F62 shows one shot of a scene that belongs to 3B and does not count it. In F50 the cards stand in the order of the film: the river first, then the man who comes from it.

| Seq | Start | End | Sequence | Cards | Intensity per minute | Beats |
|---|---|---|---|---|---|---|
| F01 | 0 | 3 | Cold open: four men awake | KA-01-01 | 3 5 6 | HOOK@1, TITLE@2 |
| F02 | 3 | 6 | A blind king guesses the end | KA-01-02, KA-01-03, KA-01-05..KA-01-12 | 5 4 7 | HOOK@3, QUIET@4, HOOK@5 |
| F03 | 6 | 9 | The third man in this seat | KA-01-04, KA-01-13..KA-01-15 | 5 6 6 | HOOK@6, HOOK@8 |
| F04 | 9 | 11 | "I hold it equal to straw" | KA-01-16..KA-01-19, KA-02-01 | 6 7 | HOOK@9, SET@10 |
| F05 | 11 | 14 | The hospitality of war | KA-02-02..KA-02-05 | 6 8 6 | HOOK@11, SET@12, HOOK@13 |
| F06 | 14 | 16 | "Look at this field" | KA-02-06 | 3 4 | QUIET@14, HOOK@15 |
| F07 | 16 | 19 | A bow round a brother's neck | KA-02-07..KA-02-12 | 6 8 5 | HOOK@16, SET@17, QUIET@18 |
| F08 | 19 | 22 | The goad falls | KA-02-13..KA-02-17, KA-03-01..KA-03-03 | 5 7 4 | HOOK@20, QUIET@21 |
| F09 | 22 | 25 | "In what I am less than Phalguna" | KA-03-04..KA-03-06 | 4 5 5 | HOOK@22, HOOK@24 |
| F10 | 25 | 29 | "Who will drive?" | KA-03-07..KA-03-09, KA-03-13, KA-03-15 | 5 7 5 6 | HOOK@25, TURN@26, QUIET@27, HOOK@28 |
| F11 | 29 | 32 | He climbs up second | KA-03-16..KA-03-19 | 5 6 5 | HOOK@29, HOOK@30, QUIET@31 |
| F12 | 32 | 35 | "Whoever shows me Dhanaṁjaya" | KA-03-20, KA-04-01..KA-04-07 | 6 6 7 | HOOK@32, HOOK@34 |
| F13 | 35 | 37 | "What is the name of this flight?" | KA-04-08..KA-04-10 | 4 5 | QUIET@35, HOOK@36 |
| F14 | 37 | 40 | Two curses, told by himself | KA-04-11..KA-04-14 | 6 7 5 | HOOK@37, HOOK@38, QUIET@39 |
| F15 | 40 | 43 | "There comes that car" | KA-04-15..KA-04-18 | 6 7 8 | HOOK@40, HOOK@41, SET@42 |
| F16 | 43 | 46 | The hand on the shoulder | KA-05-01..KA-05-03 | 7 9 4 | HOOK@43, SET@44, QUIET@45 |
| F17 | 46 | 48 | "I give you the king in trust" | KA-05-04..KA-05-07 | 6 8 | HOOK@46, SET@47 |
| F18 | 48 | 50 | Hands on Kṛṣṇa's arms | KA-05-08..KA-05-10 | 8 5 | SET@48, QUIET@49 |
| F19 | 50 | 52 | A smile without an answer; "Is Gāṇḍīva in your hand?" | KA-05-11..KA-05-14 | 6 7 | HOOK@50, HOOK@51 |
| F20 | 52 | 54 | The first try | KA-05-15, KA-05-16 | 7 8 | HOOK@52, SET@53 |
| F21 | 54 | 56 | Weariness is a weapon | KA-06-01..KA-06-05 | 7 4 | HOOK@54, QUIET@55 |
| F22 | 56 | 60 | "This world has become Karṇa" | KA-06-06..KA-06-09 | 3 5 6 6 | QUIET@56, HOOK@57, HOOK@59 |
| F23 | 60 | 63 | The sword | KA-06-10..KA-06-12 | 7 9 6 | HOOK@60, TURN@61 |
| F24 | 63 | 65 | The hunter and the man who spoke the truth | KA-06-13..KA-06-15 | 4 5 | QUIET@63, HOOK@64 |
| F25 | 65 | 68 | आप becomes तुम | KA-06-16..KA-06-18 | 7 8 7 | HOOK@65, TURN@66, HOOK@67 |
| F26 | 68 | 71 | A god bows; two brothers wash their faces | KA-06-19, KA-06-20, KA-07-01, KA-07-02 | 5 4 5 | HOOK@68, QUIET@69 |
| F27 | 71 | 74 | A great sweat | KA-07-03..KA-07-09 | 5 6 7 | HOOK@71, HOOK@72, HOOK@73 |
| F28 | 74 | 77 | Fourteen villages | KA-07-10..KA-07-13 | 7 4 6 | HOOK@74, QUIET@75, HOOK@76 |
| F29 | 77 | 79 | "The prince's two hands do not sweat" | KA-07-14..KA-07-18 | 6 7 | HOOK@77, HOOK@78 |
| F30 | 79 | 83 | A game with life for the stake | KA-08-01..KA-08-05 | 6 7 7 9 | HOOK@79, HOOK@80, HOOK@81, SET@82 |
| F31 | 83 | 86 | A tree in flower | KA-08-06..KA-08-09 | 4 7 6 | QUIET@83, HOOK@84, HOOK@85 |
| F32 | 86 | 90 | The very men of the hall | KA-08-10..KA-08-16 | 6 5 5 6 | HOOK@86, QUIET@87, HOOK@88, TURN@89 |
| F33 | 90 | 93 | The string breaks | KA-08-17..KA-08-19 | 7 9 7 | HOOK@90, SET@91, HOOK@92 |
| F34 | 93 | 96 | With his two feet | KA-09-01..KA-09-04 | 8 9 7 | HOOK@93, SET@94, HOOK@95 |
| F35 | 96 | 102 | "Wait a moment, Pāṇḍava" | KA-09-05..KA-09-11 | 7 8 5 9 10 9 | HOOK@96, HOOK@97, TURN@98, QUIET@98, HOOK@99, SET@100, INTERVAL@102 |
| F36 | 102 | 105 | The sun goes to bathe | KA-09-12..KA-09-15 | 5 4 5 | HOOK@102, QUIET@103, HOOK@104 |
| F37 | 105 | 108 | "Today I am king" | KA-09-16..KA-09-19 | 5 6 4 | HOOK@105, HOOK@106, QUIET@107 |
| F38 | 108 | 110 | The honest answer | SH-01-01, SH-01-06, SH-01-07 | 5 6 | HOOK@108, HOOK@109 |
| F39 | 110 | 112 | "They have built this road" | SH-01-08..SH-01-10 | 5 6 | HOOK@110, HOOK@111 |
| F40 | 112 | 114 | Two armies sleep, for the same dead man | SH-01-11, SH-01-12 | 3 5 | QUIET@112, HOOK@113 |
| F41 | 114 | 116 | Two maces | SH-01-13..SH-01-19 | 7 6 | SET@114, HOOK@115 |
| F42 | 116 | 120 | The eyes that open | SH-01-20..SH-01-23 | 6 7 9 4 | HOOK@116, HOOK@117, SET@118, QUIET@119 |
| F43 | 120 | 122 | "Do not go! Do not go!" | SH-01-24..SH-01-31 | 6 7 | HOOK@120, HOOK@121 |
| F44 | 122 | 125 | The narrator is taken | SH-02-01..SH-02-07 | 7 4 8 | HOOK@122, QUIET@123, TURN@124 |
| F45 | 125 | 128 | Śakuni weeps | SH-02-08..SH-02-12 | 6 5 7 | HOOK@125, QUIET@126, HOOK@127 |
| F46 | 128 | 131 | He looked in all directions | SH-02-13..SH-02-17 | 7 4 6 | HOOK@128, QUIET@129, HOOK@130 |
| F47 | 131 | 133 | Men with loads of meat | SH-02-20..SH-02-22 | 5 6 | HOOK@131, HOOK@132 |
| F48 | 133 | 137 | A voice out of the water | SH-02-23..SH-02-27 | 6 5 6 7 | HOOK@133, QUIET@134, HOOK@135, TURN@136 |
| F49 | 137 | 140 | Out of the lake | SH-02-28..SH-02-31 | 8 6 6 | SET@137, HOOK@138, HOOK@139 |
| F50 | 140 | 143 | A white-haired man from the river | SH-03-01, SH-02-32, SH-03-25, SH-03-26, SH-03-27, SH-04-01, SH-04-02 | 3 4 5 | QUIET@140, HOOK@141, HOOK@142 |
| F51 | 143 | 146 | Flowers for the wrong man | SH-04-03..SH-04-06 | 6 7 8 | HOOK@143, HOOK@144, SET@145 |
| F52 | 146 | 150 | The sign | SH-04-07..SH-04-10 | 6 8 9 5 | HOOK@146, TURN@147, SET@148, QUIET@149 |
| F53 | 150 | 153 | The foot; the plough | SH-04-11..SH-04-15 | 6 7 6 | HOOK@150, HOOK@151, HOOK@152 |
| F54 | 153 | 156 | "Who has a better end than I?" | SH-04-16..SH-04-20 | 5 7 6 | HOOK@153, HOOK@154, HOOK@155 |
| F55 | 156 | 158 | The car that was already ash | SH-04-21..SH-04-24 | 7 4 | SET@156, QUIET@157 |
| F56 | 158 | 162 | He takes the blind king's hand | SH-02-18, SH-02-19, SH-04-25..SH-04-28 | 3 5 4 6 | QUIET@158, HOOK@159, HOOK@161 |
| F57 | 162 | 164 | One jar of water | SH-04-29..SH-04-32 | 4 6 | QUIET@162, HOOK@163 |
| F58 | 164 | 167 | The owl | SP-01-01..SP-01-06 | 3 4 6 | QUIET@164, HOOK@165, HOOK@166 |
| F59 | 167 | 170 | "Sleep just this night, child" | SP-01-07..SP-01-15 | 4 5 6 | HOOK@167, HOOK@168, HOOK@169 |
| F60 | 170 | 173 | Someone stands at the gate | SP-01-16..SP-01-19 | 8 6 9 | SET@170, HOOK@171, HOOK@172 |
| F61 | 173 | 178 | The camp | SP-01-20..SP-01-31 | 7 8 9 8 3 | HOOK@173, HOOK@174, SET@175, HOOK@176, QUIET@177 |
| F62 | 178 | 182 | A king between three fires | SP-01-32..SP-01-38, ~SH-01-02 | 4 6 7 6 | QUIET@178, HOOK@179, TURN@180, HOOK@181 |
| F63 | 182 | 185 | "This victory has the face of a defeat" | SP-02-01..SP-02-04 | 5 6 4 | HOOK@182, HOOK@183, QUIET@184 |
| F64 | 185 | 188 | "By good luck", three times | SP-02-05..SP-02-08 | 6 7 6 | HOOK@185, HOOK@186, HOOK@187 |
| F65 | 188 | 191 | A young man by the sea | SP-02-09..SP-02-12 | 5 6 6 | QUIET@188, HOOK@189, HOOK@190 |
| F66 | 191 | 194 | Two suns over a river | SP-02-13..SP-02-16 | 8 10 7 | HOOK@191, SET@192, HOOK@193 |
| F67 | 194 | 198 | A king without a place | SP-02-17..SP-02-21 | 5 6 7 6 | QUIET@194, HOOK@195, TURN@196, HOOK@197 |
| F68 | 198 | 202 | The jewel; a deer among the stars | SP-02-22, SP-02-23, SP-03-01, SP-03-03, SP-03-04 | 5 7 5 4 | HOOK@198, HOOK@199, QUIET@200, END@202 |

<!-- chart-label 12 The guest -->
<!-- chart-label 26 The driver -->
<!-- chart-label 44 The shoulder -->
<!-- chart-label 61 The sword -->
<!-- chart-label 82 Duḥśāsana -->
<!-- chart-label 100 The wheel -->
<!-- chart-label 118 The eyes -->
<!-- chart-label 137 The lake -->
<!-- chart-label 148 The thigh -->
<!-- chart-label 156 The ash -->
<!-- chart-label 175 The camp -->
<!-- chart-label 192 Two suns -->

## 4. Sequence notes

How to read a note:
- **See:** what is on screen, in CE terms.
- **Lines:** CE lines to use, with the verse. "sense" = the Hindi is made from the Sanskrit of the verse.
- **Beats** (`HOOK`, `SET`, `TURN`, `QUIET`) stand at the minute given in the table.
- **[BRIDGE]:** what the film must invent (craft only). **[DESIGN]:** where the CE is silent and we choose.
- **Mirror:** a told tale that the film only touches; whole in the series (section 6).
- **Recall:** one shot of an earlier film. The plan is in `07_Continuity_Bible/07_RECALL_SCENES.md` §4D–4F.
- **Not CE:** what the popular versions put here and the film does not.

### Opening (0:00–0:03)

**F01 · Cold open: four men awake (0:00–0:03)**
- **See:** black, and a wick that takes fire. One tent, one lamp, four men who do not lie down. Karṇa sits with his back straight. Duryodhana walks. Duḥśāsana looks at his own hand. Śakuni has something small in his palm and does not throw it. They do not look at one another. From far away, very soft, one sound that all four hear: cloth drawn over a stone floor. Nobody turns his head. Outside, on the field, men with lamps carry men without.
- **Lines:** nobody speaks (the CE gives them no word). Narration: "Two days was the battle … with Karṇa as commander" (8.1.15, sense); "remembering it they burned" (8.1.7, sense); the night was as long as a hundred years (8.1.8, sense).
- **HOOK@1:** the sound of the cloth. We have heard it once, in the hall (1A, `P1C07`). No picture of her, no memory shot.
- **TITLE@2:** the lamp is now a sun low over a plain; the title stands on the thin line of what has not burned yet. Then the narration of 8.1.16: before we have seen him fight we are told that he falls. The film never asks *whether*.
- **Why these four:** Karṇa himself named them to Kṛṣṇa as the men by whose fault it all came (5.141.2). In three days every one of them is dead: F30, F35, F45, F62.
- **Prop:** the lamp is K53. The same lamp, lower each time, stands in F09, F38 and F58 [DESIGN].
- **Cut:** the wick, to the light in a blind man's room that he cannot see.
- **Not CE:** any word of regret aloud; a flashback; dice with a will of their own.

### Act I · A guest, a field, a bow: the sixteenth day (0:03–0:22)

**F02 · A blind king guesses the end (0:03–0:06)**
- **See:** two nights later: horses like the wind; Sañjaya at the door, his palms joined, his head at the king's feet (8.1.25–27). He says it. The king answers quietly, almost politely. Then he falls like an elephant, and the women shake like plantain trees in the wind (8.3.1–6). **Vidura sprinkles water on his face** (8.3.7). He sits up, silent, like a madman, and begins to talk; and by talking he finds the end of the story by himself.
- **Lines:**
  - Dhṛtarāṣṭra: "What colour did their faces have, Sañjaya?" (8.1.45, sense); "Tell it as you please" (8.1.49, sense);
  - Dhṛtarāṣṭra: "I hope my son Duḥśāsana was not killed while he ran?" (8.5.46, sense): he asks because he fears it;
  - Dhṛtarāṣṭra: "Like a bird with cut wings … as merry little boys, playing, catch a bird, cut off its two wings and let it go" (8.5.53–55, sense);
  - Dhṛtarāṣṭra: "He who took the car from **his brother Bhīmasena**, and laughed at him" (8.5.69, sense);
  - Dhṛtarāṣṭra: "Surely his bow was cut, or his car went into the earth, or his weapons were lost" (8.5.75, sense).
- **HOOK@3:** the messenger at the door: the third time in three films.
- **QUIET@4:** water on a face; a real bird on the sill. In 8.5.54 the word for the bird is *śakuni*. He says his brother-in-law's name and does not hear it; the film leaves it to those who know.
- **HOOK@5:** the word *brother* slips out. Sañjaya lifts his head; nobody corrects anybody. They both know (5.138–141, 2A). No Pāṇḍava does.
- **The three who are left:** on "who still stands" (8.4.88–108) three faces pass in a row: Kṛpa, Kṛtavarman, Aśvatthāman. The last hour belongs to them.
- **The foot-washing vow** (8.5.76 = 3.243.15; the Hindi of B19): dusty feet, one shot (`P2C06S48-02`).
- **Care:** 8.5.26 is not spoken.
- **Not CE:** the king asking for the story of Karṇa's birth.

**F03 · The third man in this seat (0:06–0:09)**
- **See:** Droṇa is dead since the afternoon. **Weapons slip out of open hands; those that are tied on stay hanging and look like stars** (8.2.4–5). In the king's tent, on lion seats, nobody wants to speak first. The one who speaks is the son of the dead man. Then the seat: udumbara wood, linen, **jars of gold and jars of earth** side by side (8.6.36–38), water in the horn of an elephant.
- **Lines:**
  - Aśvatthāman: "The heroes who were ours are dead. Yet we must not despair of victory: when all things are well done, even fate is brought round" (8.6.13–14, sense); "Let us make Karṇa our commander" (8.6.15, sense);
  - Duryodhana: "Both of them were old, and both had regard for Dhanaṁjaya. I honoured them, Rādheya, at your word" (8.6.21, sense);
  - Karṇa: "I shall be your commander, there is no doubt of it. Be steady, great king, and know the Pāṇḍavas defeated" (8.6.34).
- **HOOK@6:** the hands that open.
- **HOOK@8:** the third man in this seat. Same tent, same camera as for Bhīṣma (2A) and Droṇa (2B); the seat is lower, because there are fewer cushions left [DESIGN].
- **Mirror:** his first crowning in the arena (1.126): then only gold; now earth beside it.
- **Aśvatthāman:** two nights ago he ran at Karṇa with a sword (7.133–134). He asks nothing for himself. The film begins here to make him a man we would trust.
- **Not CE:** Aśvatthāman asking for the command.

**F04 · "I hold it equal to straw" (0:09–0:11)**
- **See:** the last watch of the night; a sudden shout: "Yoke! Yoke!" (8.7.4). Karṇa's car comes out with the sun behind it: white horses coloured like the young sun, a white flag, the elephant-girth on the banner. When they see him **nobody thinks any more of Bhīṣma or Droṇa** (8.7.12): two veterans who were weeping stop, and one of them is ashamed. A sea-monster of men; a half-moon against it. Then the west: men with wreaths on their heads, red teeth, cloths of many colours, dusted with fragrant powder, nooses in their hands, who do not leave each other (8.8.14–17). Bhīma in a howdah of iron set with jewels, like the autumn sky with its stars out (8.8.23).
- **Lines:**
  - Yudhiṣṭhira: "Look, Pārtha: its heroes are killed, it has little left; I hold it equal to straw. … The thorn that has been in my heart for twelve years will be drawn" (8.7.23–26, sense).
- **HOOK@9:** the sun gets up, and it is a man.
- **SET@10 (7):** two elephants against the light; Bhīma leaps down before his falls (8.8.41–42).
- **What is left (count 1):** "it has little left". The camera has seen it: gaps in the rows, held for one breath each.
- **A face to keep:** Prativindhya, the eldest of Draupadī's sons, has his arm bound by his mother's brother Śikhaṇḍin [DESIGN]. No caption, no word on what is coming.
- **Care:** 8.8.3–9 no picture.

**F05 · The hospitality of war (0:11–0:14)**
- **See:** Arjuna goes into the sworn men as a great wind into the sea. Flowers fall, a voice without a body speaks. And a man on the other side hears it, and laughs. **With the hand that holds an arrow Aśvatthāman beckons him to come** (8.12.18). Arjuna, who is called, asks his driver what comes first: the only war in the world in which that is a question of manners. Then arrows out of his bow, his fingers, his hair, his eyes, the pores of his skin (8.12.30–31). Both on the car bleed.
- **Lines:**
  - Aśvatthāman: "If you think, hero, that I am a guest who has come here and is worthy of honour, then today, with your whole self, give me the hospitality of war" (8.12.19);
  - Kṛṣṇa: "Aśvatthāman, be steady; strike quickly, and bear it" (8.12.23, sense); "The quarrel of brāhmaṇas is subtle; the victory and defeat of warriors are coarse" (8.12.24, sense);
  - Kṛṣṇa to Arjuna: "Why are you careless? Kill this warrior! Overlooked he will do harm, like a disease that has grown bad because nothing was done" (8.12.67, sense).
- **HOOK@11:** the beckoning hand.
- **SET@12 (8):** the house of arrows.
- **HOOK@13:** the reins are cut and the horses carry him far away (8.12.68). Kṛṣṇa looks after them longer than he needs to. Arjuna is already looking somewhere else.
- **Double floor:** this is the only place in the CE with the word "hospitality of war". In F63 a king will say that they were killed by carelessness (10.10.16–23, sense).
- **[BRIDGE]:** the look after the horses. No music.

**F06 · "Look at this field" (0:14–0:16)**
- **See:** the car stops. Kṛṣṇa does what he did on day fourteen on the ride home, but now he shows the living. Gold-backed bows; hands that still hold them, "without life they look as if they lived". Then men who are not dead, with their brothers beside them, the weapons laid down. **A man runs with a helmet full of water. He comes back, kneels, and sees that it is too late** (8.14.54). He pours it into another man's mouth [BRIDGE].
- **Lines:**
  - Kṛṣṇa: "This great, terrible end of the Bharatas goes on, Pārtha, and of the kings on the earth, for Duryodhana's sake" (8.14.27, sense); "See the living, Pārtha, lying there and moaning on every side, served by their kinsmen, who weep again and again" (8.14.51–52, sense); "They went for water, Arjuna, and many lost their breath" (8.14.54, sense).
- **QUIET@14.** The only sound is water in metal.
- **HOOK@15:** "This deed fits only you, Arjuna" (8.14.58, sense). He praises and shows in one breath; Arjuna cannot tell which it is.
- **Pairs:** water for Bhīṣma (6.116), water for the horses (7.75); the jar of water in F57.

**F07 · A bow round a brother's neck (0:16–0:19)**
- **See:** four duels, each with one thing we shall need. (1) The king of the south throws a lance bright as the sun and **breaks the ornament on Aśvatthāman's head** (8.15.37); a hand goes to bare hair, and from now on he ties a dark cloth over his brow [DESIGN]. (2) Yuyutsu and Ulūka: brother against cousin, a glance. (3) Karṇa and Nakula: bow for bow, both armies stand still like people at a play (8.17.75). Nakula has nothing left and runs. **Karṇa runs after him, laughing, and lays his strung bow round his neck.** It looks like the halo round the moon (8.17.92). (4) Sutasoma, Bhīma's son, on foot, still laughing.
- **Lines:**
  - Nakula: "You are the root of these misfortunes, of the hatred and the quarrel. Today I shall kill you, and my work will be done" (8.17.50–51, sense);
  - Karṇa: "Strike me, child; we want to see your manhood. First do a deed in battle, hero, and then boast" (8.17.53);
  - Karṇa: "Do not fight with your elders, nor with the strong, Pāṇḍava. Fight with your equals, child. Do not be ashamed. Go home, son of Mādrī, or to where Kṛṣṇa and Phalguna are" (8.17.94, sense).
- **HOOK@16:** the lance.
- **SET@17 (8):** the bow is a halo, not a noose: it is held flat, there is no pull, and the wood shakes a little because the hand on it does.
- **QUIET@18:** Nakula climbs up behind Yudhiṣṭhira and breathes like a snake in a jar (8.17.97). Karṇa stands a moment with the empty hand.
- **Double floor:** "with your elders". It is the nearest he ever comes to telling a brother.
- **The thread:** Bhīma and Sahadeva were let go on day fourteen (2B, E38, E44). Nakula is the third. Yudhiṣṭhira is F16. Arjuna is the fifth name, and the promise to Kuntī was four (5.144.20–22).

**F08 · The goad falls (0:19–0:22)**
- **See:** Kṛpa stops Dhṛṣṭadyumna; the killer of a teacher cannot lift a foot. Śikhaṇḍin holds his banner-pole and does not fall. Then Satyasena of the Trigartas throws an iron lance with a golden shaft: **it goes through Kṛṣṇa's left arm into the earth, and the goad falls out of his hand, and the reins** (8.19.12–14). He picks them up. He says nothing. Further on **the wheels of the same car sink into red mud to the nave, and the horses pull them out** (8.19.31–33). Evening: twice in one afternoon the gentle king beats Duryodhana, and nobody remembers it.
- **Lines:**
  - Dhṛṣṭadyumna: "My mind is confused, friend; sweat comes on my limbs; there is trembling in my body, and my hair stands on end" (8.18.55–56, sense; **the Hindi of 6.23.29**, 2A);
  - Duryodhana: "Go, go quickly, driver: take me there where the Pāṇḍava king shines" (8.20.6–7, sense);
  - Dhṛtarāṣṭra: "By his own will, plainly, Arjuna did not kill us all" (8.22.1, sense).
- **HOOK@20:** the goad in the dust. Lens and height are those of F34 and F35: when Karṇa's wheel goes down, the audience has seen the same earth let go of another.
- **QUIET@21:** the armies come back from evening prayer; the sun goes.
- **Plant:** Duryodhana with a mace in his hand and no chance to use it (8.20.28).
- **Not CE:** a warning to Yudhiṣṭhira that he "may not" kill Duryodhana (*0179); Kṛṣṇa crying out.

### Act II · The driver (0:22–0:43)

**F09 · "In what I am less than Phalguna" (0:22–0:25)**
- **See:** the tent of F01, the same lamp, lower. Karṇa presses one hand with the other and looks at Duryodhana (8.22.7). He sleeps [BRIDGE]: of the four of F01 he is the first who can. Elsewhere, for ten seconds, Arjuna sits alone, his hand on Gāṇḍīva, and does not say what he is thinking [BRIDGE] (the plant for F23). Then grey light, and a man of fifty-nine who tells his king, item by item, what the other man has and he has not.
- **Lines:**
  - Karṇa: "Arjuna is always careful, firm, able, steady; and Adhokṣaja wakes him when the moment has come. … Tomorrow, lord of the earth, I shall kill his whole purpose" (8.22.8–9, sense);
  - Karṇa: "I shall kill that hero, or he will kill me" (8.22.30);
  - Karṇa: "But I must also say in what I am less than Phalguna" (8.22.44); the string that is divine, the quivers without end, the car, the horses; "his rein-holder is the Dāśārha, to whom all the world bows" (8.22.45–48, sense);
  - Karṇa: "If this hero Śalya would be my driver, victory is certain for you. … Let the best of cars, yoked with the best horses, always come behind me" (8.22.50–52, sense);
  - Duryodhana: "All this I shall do" (8.22.59, sense).
- **HOOK@22:** two hands pressed.
- **HOOK@24:** "All this I shall do." Behind Karṇa stand the spare cars in a row. In F35 the same frame, and the row is not there; the CE does not say why, and neither does the film.
- **The bow** has a name, Vijaya, "victory" (8.22.36); it is better than Gāṇḍīva, he says (22.39). True, and it does not help.
- **Not CE:** Karṇa as a boaster. This is the most honest speech of the whole war.

**F10 · "Who will drive?" (0:25–0:29)**
- **See:** Duryodhana, bowed, before the king of the Madras. **Śalya's brow goes into three folds; he shakes his hands, rolls his eyes** (8.23.19–20), gets up from the middle of the kings and goes. Duryodhana holds him by the arm, and finds the one sentence that works. Śalya's face opens like a boy's. He will drive; he has one condition, and says it in half a line. **Karṇa stands beside them the whole time, and nobody looks at him.**
- **Lines:**
  - Śalya: "You despise me, son of Gāndhārī, when you say to me so calmly: 'Be a driver'" (8.23.21, sense); "Look at my two arms, hard as the vajra" (8.23.26, sense); "I have been insulted, and I shall not fight at all" (8.23.39, sense);
  - Duryodhana: "As this world thinks Karṇa more in virtues than Dhanaṁjaya, so it thinks you more than Vāsudeva" (8.23.48, sense);
  - Śalya: "That you say in the middle of the army that I am better than Devakī's son: I am pleased with you. … And one agreement I have with Vaikartana: I shall let my words go before him just as I please" (8.23.51–53, sense);
  - Duryodhana: "I do not think at all that Karṇa was born in a charioteer's family. … With earrings, with mail, like the sun: how should a doe give birth to a tiger?" (8.24.159–160, sense).
- **HOOK@25:** three folds.
- **TURN@26:** he gets up and goes; one compliment brings him back.
- **Mirror at 27 (QUIET), 10–15 s:** Duryodhana tells of a god who asked "who will drive?", and Brahmā took the reins (8.24.94–110). One inlay image only: **horses that go down on their knees.** It is filmed once with F34, where Arjuna's own horses do the same.
- **HOOK@28:** the doe and the tiger: **the Hindi of the arena** (1.127.15, A13). Twice in his life Duryodhana guesses the whole truth and does not ask. Karṇa has known since 5.139 that it is so. One look, and he says nothing.
- **Double floor:** "one agreement". The audience of 2A knows to whom he gave his word on the road (5.8).
- **Care:** 8.23.30–38 stay unspoken; one half-line may stand (23.30).
- **Not CE:** Śalya hating Karṇa from the start for his birth; any scheme of Kṛṣṇa's.

**F11 · He climbs up second (0:29–0:32)**
- **See:** Karṇa walks round the car by the right, stands before the Sun, and **lets Śalya climb up first** (8.26.8–9). It is his last prayer to his father, and neither of them says so. The car: tiger skins, an axle that does not sing, three golden cases, three silver bamboos (8.26.56). Everybody cries "Win!"; and **his horses fall** (8.26.36). Nobody counts it. On the car he looks at Bhīṣma's bed far off, and at an empty place where a car stood, and says aloud that he is afraid.
- **Lines:**
  - Śalya: "To blame oneself, to honour oneself, to blame others, to praise others: this fourfold conduct the noble do not practise" (8.25.8; **the Hindi of 2.41.15**, A30). Within the hour he does two of the four;
  - Duryodhana: "The hard deed that Droṇa and Bhīṣma did not do in battle, do that deed, Rādheya" (8.26.17–19, sense);
  - Karṇa: "Those two without blame, as if not to be killed, were killed by the others: so there is fear in me too, today, in this battle" (8.26.43, sense);
  - Karṇa: "Nothing here is certain, however one thinks. Who, his doubts gone, would be proud at sunrise today, when the guru has been struck down?" (8.26.47, sense);
  - Karṇa: "Treachery to a friend I cannot bear" (8.26.53, sense; **the half-line of 7.2.19**, E02).
- **HOOK@29:** the sun and the man.
- **HOOK@30:** the horses' knees. Same angle as F34.
- **QUIET@31:** fear, said in a calm voice.
- **Props to set down now:** the long case with sandal powder; the row of spare cars; the conch with its fierce voice. All three return in F33–F35.

**F12 · "Whoever shows me Dhanaṁjaya" (0:32–0:35)**
- **See:** the front seat of one car, for three minutes: two men side by side who look forward and wound each other. Behind them an army sings. Karṇa asks **every man he meets** where Arjuna is, and offers for the answer a cart of jewels, then an elephant of gold, then horses, then a car, then everything he owns (8.27.2–12). It is a counting song that climbs, and it ends without an answer. Śalya answers each verse with a picture: a child in its mother's lap that wants the moon.
- **Lines:**
  - Śalya: "You remember, do you not, when the son of Dhṛtarāṣṭra was carried off by others, and you were the first to run?" (8.26.66–67, sense); Karṇa: "Let it be, let it be" (8.26.71, sense);
  - Karṇa: "Whoever shows me today the great-souled one with the white horses, to him I shall give the boon he wishes" (8.27.2);
  - Śalya: "As a child, lying in its mother's lap, wants to take the moon down, so you, out of folly, want to win Arjuna today" (8.27.33);
  - Karṇa: "And there is this arrow, Śalya, lying alone in one quiver, washed, adorned … It lies in sandal powder, worshipped for many years" (8.27.57–58, sense); "I shall never shoot it at another than Phalguna, or Kṛṣṇa" (8.27.60);
  - Karṇa: "Sons of a father's sister and a mother's brother, standing together on one car, come at me alone: **see, Śalya, how well I am born**" (8.27.63–64, sense);
  - Śalya: "I treat you, who are going astray, out of friendship. … The even ground and the uneven, the weariness of the horses: I must know all this" (8.28.2–8, sense).
- **HOOK@32:** "Do you remember?"
- **HOOK@34:** he opens the case. White powder; something that lies very still.
- **Double floor:** "you too have been set on by the Pāṇḍavas" (8.27.95, sense): he guesses the whole of 5.8 in one sentence, and drives on with the man.
- **Care:** 27.5 and the words on whole peoples (27.67–70; **27.71–91**) are not spoken, in no version. The card KA-04-05 is only the note that says so.
- **Not boring because:** nobody shouts. Every insult is said while a horse is being steered.

**F13 · "What is the name of this flight?" (0:35–0:37)**
- **See:** above them real birds go over real water. Śalya points with the whip, and tells. A crow that lives on what children leave (8.28.11–12) knows a hundred flights and one. A swan knows one. Over the open sea there is no island and no tree. **The crow touches the water with both wings and its beak, again and again.** The swan comes back, lifts it with two feet, trembling, sets it on its back, and carries it home (8.28.52–53).
- **Lines:**
  - the swan: "You told us of many flights; but you fly this one without naming it. **What is the name of the flight, crow, that you are flying now?**" (8.28.45–46, sense);
  - the crow: "With my breath I come to you: bring me to the shore of an island" (8.28.49, sense);
  - Śalya: "Guarded by Droṇa, Drauṇi, Kṛpa, by Bhīṣma: why did you not kill Pārtha then, alone, in Virāṭa's city?" (8.28.56, sense).
- **QUIET@35.** Style: inlay, 70–80 seconds, in the colours of a shell [DESIGN]; whole in S51.
- **HOOK@36:** the question about the name of the flight. The children in the cinema will ask it all week.
- **Double floor:** the one who carries his passenger home on his back sits on the other car.

**F14 · Two curses, told by himself (0:37–0:40)**
- **See:** Karṇa does not get angry any more. He tells. **Memory grade:** a grove, a head asleep in a lap, a thigh that must not move, a line of blood that runs towards the sleeping cheek; an eye opens. "Who are you?" "A charioteer." Then a second memory: grass, a small bell, an arrow that has left the string; **no bell.** A young man before an old one, with seven hundred elephants, fourteen thousand cows, his house, everything: the same list as in F12, and all of it for one word of pardon. Then Śalya's face: for the first time he has no answer.
- **Lines:**
  - Karṇa: "It is known to me how those two are, Arjuna and Vāsudeva. … I shall fight them without fear. But more than that, Rāma's curse burns me today, and that of the best of brāhmaṇas" (8.29.1–3, sense);
  - Rāma (in the telling): "You got it by a trick; when the hour for it comes it will not shine for you" (8.29.6, sense);
  - the brāhmaṇa (in the telling): "**May your wheel fall into a pit**, as you fight in battle, when you have come to the one danger" (8.29.31, sense); "What I have said, charioteer, will be so" (8.29.37, sense);
  - Karṇa: "A friend is made by seven steps" (8.29.21, sense); "This I have told you, though you revile me, out of friendship" (8.29.40, sense);
  - Śalya: "Everywhere there are good people. … Every man is always clever at the faults of others; his own he does not know" (8.30.85–87, sense).
- **HOOK@37, HOOK@38:** two curses. From here on the camera sees **every hole in this field**.
- **QUIET@39:** two men on one seat, silent, for the first time at peace.
- **[BRIDGE]:** after 30.87 Karṇa laughs, not bitterly, and says "Drive!" (30.88).
- **Knots:** 12.2–12.3 tell both curses a little differently; the film follows Karṇa's own mouth. No insect is shown.
- **Care:** the calf is never seen hurt. 8.30.7–82 does not exist for us: not one word.
- **Not CE:** Karṇa lifting the earth, a crying cow that names the hour, Indra seen in the grove (Karṇa only says so, 29.4).

**F15 · "There comes that car" (0:40–0:43)**
- **See:** two armies again. The king on the other side gives out the pairs like places at a table: "Then you, Rādheya" to Arjuna; to himself Kṛpa (8.31.33–35). Śalya sees the car first. Karṇa cannot: dust has closed over it. Then the noise when Gaṅgā and Yamunā meet (8.31.68). Karṇa in the middle of the Pāñcālas; two of his sons guard his wheels, the eldest his back. **A son falls beside the car.** A second arrow is meant for the next son. **Karṇa cuts it. Bhīma takes another. Karṇa cuts that too** (8.32.53–54).
- **Lines:**
  - Śalya: "There comes that car, with white horses, with Kṛṣṇa for its driver: the son of Kuntī, for whom you keep asking" (8.31.38, sense);
  - Śalya: "Be content with that; say it with your voice and be glad" (8.31.60, sense); "He could lift the earth with his two arms …, who could win Arjuna in battle" (8.31.61; **the Hindi of 5.58.24 and 5.122.56**);
  - Bhīma: "Ha, Suṣeṇa, you are dead!" (8.32.53, sense).
- **HOOK@40:** the pairs. Almost every one of them will come true in another way.
- **HOOK@41:** "There comes that car."
- **SET@42 (8):** a father with one hand for the enemy and one for his child. He does not stop beside the dead one: there is a second to cover.
- **Double floor:** "you shall be our king" (8.31.55, sense), from a king's mouth to a "charioteer's son". Kṛṣṇa offered him the same (5.138).
- **Care:** the fallen head only as a lotus on the ground (8.32.50); no cut is shown.
- **Knot:** a Satyasena, son of Karṇa, dies again at 9.9. Nobody speaks the name of this morning's son.

### Act III · A hand on a shoulder: the seventeenth day, to noon (0:43–0:56)

**F16 · The hand on the shoulder (0:43–0:46)**
- **See:** two brothers stand car against car, and only one of them knows it. Ninety arrows in the twinkling of an eye: the king's mail, worked in gold, **falls like a cloud from the sun**, and he stands in his jewels like the night sky without a cloud (8.33.28–30). His spear burns in the air and is cut in seven. He goes away on foot, sad. **Karṇa runs after him and touches his shoulder with his hand.** He laughs, as if scolding. Then he lets him go.
- **Lines:**
  - Yudhiṣṭhira: "Karṇa, Karṇa, you who see in vain, son of the charioteer, hear my word" (8.33.11, sense);
  - Karṇa: "How does one born in a good house, who stands in the dharma of warriors, leave the enemies in the great battle to save his breath?" (8.33.37, sense); "You belong to the strength of the brāhmaṇas, to study and to the work of sacrifice" (8.33.38, sense); "Do not fight, **son of Kuntī**; do not go near heroes" (8.33.39).
- **HOOK@43:** "you who see in vain", said by the one who does not see.
- **SET@44 (9):** the shoulder. **Five seconds, no music.** The whole battle goes out of focus and out of hearing: we hear one man breathe, and then the other. The hand has a callus from the string. It does not press.
- **QUIET@45:** far above, the sound of cars with song and playing; men run faster towards their death because they hear it (8.33.55–57). Below, red dust from very high. "A very great sadness comes on most of the army" (8.33.66, sense).
- **Double floor:** the film gives no reason, because the CE gives none here. Those who saw 2A have their own (5.144.20). **No flash of Kuntī, no second look.** It is paid in 3B, when she speaks (11.27).
- **Thread:** hands (section 1).
- **Knot:** "the Pāṇḍya" who fights here fell yesterday: he is not named.
- **Not CE:** that he "remembers Kuntī's word" (*0449, *0451); Śalya's warning that the king could burn him.

**F17 · "I give you the king in trust" (0:46–0:48)**
- **See:** Yudhiṣṭhira without mail, on another man's car. Bhīma has seen it from far, and did not understand what he saw. He puts his brother into two men's hands like something borrowed. Śalya looks at Bhīma's face and is afraid of it. Karṇa and Bhīma: an arrow that could split mountains, drawn to the ear; **Karṇa sits down on the floor of his car without his senses** (8.34.36–40). Then the brothers run at Bhīma like moths; he loses his car and laughs, and goes on with the mace.
- **Lines:**
  - Bhīma: "The king got free of a great danger, I do not know how, before my eyes. … Either I shall kill Karṇa, or he will kill me. … **I give you the king today as a thing left in trust**" (8.34.6–9, sense);
  - Śalya: "I never saw his look like this before, Karṇa, not when Abhimanyu was killed, nor the rākṣasa Ghaṭotkaca" (8.34.13, sense);
  - Karṇa: "This is my heart's wish, longed for since a long time: that I kill Arjuna in battle, or that Dhanaṁjaya kill me. … If Bhīmasena is killed or loses his car, Pārtha will come at me" (8.34.21–22, sense).
- **HOOK@46:** the look on Bhīma's face. It is the look of F30.
- **SET@47 (8):** the arrow and the fall. The man who had his hand on a shoulder lies, ten minutes later, on the floor of his own car; Śalya, his enemy, drives him out of danger, carefully.
- **Noon:** one sound shot: names called in the dust, no faces (8.35.39–60; 8.36).
- **Not CE:** Bhīma wanting to cut out his tongue (App.); the elephants in close shot.

**F18 · Hands on Kṛṣṇa's arms (0:48–0:50)**
- **See:** the wooden ape on the banner **roars** (8.37.8–9). A hundred men fall down with fear, get up, and climb the car. They take hold of the horses, the wheels, the pole. **Some hold Keśava's two great arms; others, glad, hold Pārtha** (8.37.13). For one breath he, whom a whole court could not bind (5.128–129), is held by hands, and by glad ones. He shakes them off as an elephant his riders. Then a word that ties feet: an army stands as if made of iron. Birds come out of the sky and eat the snakes.
- **Lines:** Arjuna: "This dreadful binding of the car: there is no man on earth who could bear it, other than I" (8.37.18, sense).
- **SET@48 (8):** the only fight in six films in which nobody uses a weapon.
- **QUIET@49:** feet that cannot move, and Arjuna's face above them. The CE says that he kills them as they stand (8.37.23). The film stays on the face.
- **Rhyme:** the best sink down one by one: Karṇa (F17), Arjuna (here, 37.30), Aśvatthāman (F19, F20).
- **Remember:** glad hands on Kṛṣṇa's arms; in F53 his own two arms go round his brother.

**F19 · A smile without an answer; "Is Gāṇḍīva in your hand?" (0:50–0:52)**
- **See:** a sky like a canopy of gold: Aśvatthāman's net of arrows. Draupadī's five sons run at him together, like five boys at a wave. Then Yudhiṣṭhira, who has just been told that he is a brāhmaṇa, tells a brāhmaṇa that he is no brāhmaṇa. **Aśvatthāman smiles, thinks that it is fitting and true, and gives no answer at all** (8.39.34). At noon three fires burn on one field. Then he comes at Arjuna, and Arjuna's hands forget what they know. Kṛṣṇa looks from one to the other.
- **Lines:**
  - Yudhiṣṭhira: "There is no love in you, and there is no gratitude in you, that you want to kill me today" (8.39.31, sense); "you are a brāhmaṇa in name" (8.39.32, sense; **the Hindi of 7.126.17**);
  - Arjuna: "There is the banner of wise Karṇa: one sees it again and again" (8.40.81, sense);
  - Kṛṣṇa: "This is most strange, Pārtha: Droṇa's son does better than you today. **Is Gāṇḍīva in your hand? Are you firm on the car? Are your two arms well?** Did he hurt your fist?" (8.40.123–125, sense).
- **HOOK@50:** a smile without an answer. It is cut against F16: the same reproach, twice in one morning, and both times a man goes away silent.
- **HOOK@51:** four questions, like fingers that feel for broken bones. With love, says the CE, and with anger.
- **Double floor:** "no gratitude", from the man whose one sentence killed his father, two days ago.
- **Five boys:** Prativindhya's arm is still bound; Śatānīka is the one who laughs [DESIGN]. No names are called.
- **Knot:** Duryodhana's banner stays the jewelled elephant of 2A.

**F20 · The first try (0:52–0:54)**
- **See:** Dhanaṁjaya is far. Droṇa's son stands before the man who killed Droṇa. They need few words. Bow, spear, mace, banner, horses, car, sword, the shield of a hundred moons: gone in the twinkling of an eye (8.42.34–36). Then Aśvatthāman **leaves his own bow and goes after him with bare hands**, as Garuḍa falls on a snake, and drags him about. An arrow; Sahadeva carries the man away.
- **Lines:**
  - Aśvatthāman: "Today I shall send you to death, if you stand in the battle **unguarded by Pārtha** and do not run away" (8.42.23–25, sense);
  - Dhṛṣṭadyumna: "The answer this same sword of mine will give you, that gave it to your father" (8.42.26, sense);
  - Kṛṣṇa: "Free him, long-armed one: he has come into Drauṇi's mouth, as into the mouth of Death" (8.42.41, sense).
- **HOOK@52:** the sword of 2B (E52), in the same hand.
- **SET@53 (8):** the hands. One choreography, filmed twice: here at noon, with a rescuer; in F61 at night, without one. **Same angles, same number of steps.**
- **Not CE:** a vow by Droṇa's body; blood drunk or promised.

**F21 · Weariness is a weapon (0:54–0:56)**
- **See:** one long shot from Kṛṣṇa's seat: he drives and tells what he sees, and his voice knows more than it says. "The king is in the mouth of Death"; twenty breaths later: "he lives". In between he praises Karṇa. Then noon stops: **Karṇa wipes his old bow, again and again**, like a workman, stops his own men with an oath, and joins the weapon of Bhārgava. The sky goes flat and white. Arjuna wants to go at him. **Kṛṣṇa turns the car the other way.**
- **Lines:**
  - Kṛṣṇa: "There Karṇa, when he has beaten the Pāñcālas, looks into all directions: for your sake, such is my mind" (8.43.32, sense); "I tell you something dear, Pārtha: the king lives" (8.43.51, sense);
  - Duryodhana, as if with love: "See, Karṇa, how the army is hard pressed" (8.45.28, sense);
  - Arjuna: "I see nothing by which one could run from Karṇa in battle" (8.45.48, sense);
  - Kṛṣṇa: "The king is badly wounded. When you have comforted him, then you will kill Karṇa" (8.45.51, sense);
  - Bhīma: "If I go there, the great heroes will say of me: 'He is afraid'" (8.45.62, sense).
- **HOOK@54:** the weapon that his curse said would not shine for him "when the hour comes" (F14) shines. So this is not yet the hour.
- **QUIET@55:** out of the noise. The driver's plan is in the CE, said plainly: let weariness take him (8.45.50). In F29 Karṇa will plan the same for Arjuna.
- **Three brothers, three fears** in twenty seconds: one is afraid for the king, one of being called afraid, one of turning his back.
- **Same lens** for Karṇa's bow here and Arjuna's string in F27.

### Act IV · One room (0:56–1:11)

**F22 · "This world has become Karṇa" (0:56–1:00)**
- **See:** the only quiet room of the day. A lamp by daylight, one bed, no servant. The king lies alone. He hears two men get down from a car, and his face lights up: **they have come, so Karṇa is dead.** He thanks them. They stand in the door and know at once what he thinks, and neither finds the word. He asks, and asks: sixteen times "did you?". With every question his voice climbs and their two faces sink. Then Arjuna says it: "I left him, and came to see you."
- **Lines:**
  - Yudhiṣṭhira: "Welcome, son of Devakī; welcome to you, Dhanaṁjaya" (8.46.3, sense);
  - Yudhiṣṭhira: "For thirteen years, in fear of him, I have found no sleep by night, and by day no ease anywhere" (8.46.16, sense); "Waking and sleeping I always see only Karṇa, here and there: **this world has become Karṇa**" (8.46.19, sense);
  - Yudhiṣṭhira: "Does he lie on the ground, killed by you?" (8.46.32, sense); "This fire that always lies burning in my heart: quench it for me today, Phalguna, and say: 'I met that man today and killed him'" (8.46.48, sense);
  - Arjuna: "I left Karṇa, and came in haste to see you" (8.47.8–12, sense).
- **QUIET@56:** a room without wind.
- **HOOK@57:** "this world has become Karṇa". He is a man who cannot say why. He has been looking at his mother's feet for thirteen years (12.1.41–42); nobody in this film knows it, and nothing hints at it.
- **HOOK@59:** the lamp is moved away from his face, by himself, so that they will not see it [BRIDGE].
- **Camera:** one room, one axis, no shot from outside until F27. In fifteen minutes the only weapon in the room will be the most dangerous of the war.
- **Knot:** "bring her by force" was Duryodhana's order (2.59–60); the king remembers it as Karṇa's. It is left out.

**F23 · The sword (1:00–1:03)**
- **See:** the king on the bed says what twelve hours of pain say. He takes back everything he ever hoped for. Then one sentence too many. **Arjuna's face does not change. He takes his sword.** Kṛṣṇa, who stands between them, is the only one who sees it. He does not hold his arm. He asks a question, as if a tool had been taken from the wrong shelf.
- **Lines:**
  - Yudhiṣṭhira: "You promised me his death: why did you bring us into the middle of enemies, lift us up, and crush us on the bare ground?" (8.48.3, sense); "What the voice in the sky said to Pṛthā, when you were seven days old … **surely the gods too speak what is not true**" (8.48.6–11, sense);
  - Yudhiṣṭhira: "If you had given this bow to Keśava and become his driver, then Keśava would have killed fierce Karṇa" (8.48.14, sense);
  - Kṛṣṇa: "**What is this, Pārtha? You have taken the sword.** I see nobody here whom you must fight" (8.49.2–3, sense);
  - Arjuna: "'Give Gāṇḍīva to another': whoever tells me that, I would cut off his head: that is my secret vow" (8.49.9, sense);
  - Kṛṣṇa: "Now I know, Pārtha, that you have not served the old" (8.49.14, sense); "It is not easy at all to know what must be done and what must not" (8.49.18, sense); "Not to kill living beings, friend, is the highest of all, such is my mind" (8.49.20, sense).
- **HOOK@60:** the gods lie: said by the son of Dharma.
- **TURN@61 (9):** the sword. **Nobody shouts.** The loudest sound is the leather of the sheath. This is the vow whose hand we saw at night in F09.
- **HOOK@62:** "Tell me this, lord, so that I may know it" (8.49.33, sense). The blade is still bare while he asks.
- **Recall:** one second of a voice over a mountain, seven days after a birth (A11, 1.114).
- **Double floor:** he is wrong about the gods by four hours. And Kṛṣṇa's list of those whom one does not kill (8.49.22, sense) is a list of all that is done in this war: nobody in the room says so.
- **Care:** 8.48.15 only its second half, if at all; 8.49.29 and 53 ("in marriage") are not spoken.
- **Not CE:** "shame on Gāṇḍīva" as an oath-word of its own; Draupadī in the room.

**F24 · The hunter and the man who spoke the truth (1:03–1:05)**
- **See:** Kṛṣṇa tells two tales to a man with a sword. **The lamp throws the shadow of three pairs of hands on the cloth of the tent** [DESIGN], and out of the hands come a hunter, a beast that drinks and whose eye is its nose, flowers; then rivers that meet, people who hide, robbers, and an old man who has sworn to tell the truth. He points.
- **Lines:**
  - the robbers: "By which way, lord, have the many people gone? Asked by truth, tell us" (8.49.44, sense); Kauśika: "They have gone into this wood" (8.49.45, sense);
  - Kṛṣṇa: "From holding, they say, comes 'dharma': dharma holds the creatures" (8.49.50); "One gets free by not uttering a sound: there one should utter no sound at all" (8.49.51, sense);
  - Arjuna: "Give me a counsel, by which both may live: he, and my word" (8.49.61–63, sense).
- **QUIET@63.** Whole in S52.
- **HOOK@64:** the shadow of the pointing hand stays on the wall one moment too long.
- **Double floor:** in 2B an untruth killed a teacher; here a truth kills a village. The man who said that untruth lies on the bed and listens.
- **Same Hindi in 3B:** 8.49.27–31, 51–55 = 12.110.4–18.

**F25 · आप becomes तुम (1:05–1:08)**
- **See:** Kṛṣṇa finds it: a killing without blood. **"Say 'tvam' to him."** Arjuna stands before his brother and speaks softly, as one carries out a sentence; and with the first word the king's hand closes on the sheet. In four films he has never once called him anything but आप. Every sentence of it is true; that is why it kills. Then he cannot bear it, and the sword is out again, half: this time for himself. Kṛṣṇa lays his hand on the other hand, and finds a second bloodless death: praise yourself.
- **Lines:**
  - Kṛṣṇa: "On Karṇa the game is staked today" (8.49.64, sense); "Say *tvam* to Yudhiṣṭhira, who is *bhavān* to you, Pārtha. For a guru to whom one says *tvam* is killed" (8.49.67, sense): in Hindi "जिन्हें तुम 'आप' कहते हो, उन्हें 'तुम' कहो";
  - Arjuna: "Do not talk, king, you who stand a krośa's length from the battle" (8.49.73, sense); "You are strong in speech, Bhārata, and hard" (8.49.81, sense); "You are the player; because of you the kingdom was lost" (8.49.87, sense);
  - Kṛṣṇa: "Tell your own virtues here, Pārtha, of yourself; so you will have killed yourself at once" (8.49.91, sense);
  - Arjuna: "In my hand arrows are drawn, these, and a bow stretched" (8.49.95, sense); "**Today Rādhā will be without her son, or Kuntī without me**: know that for truth, king. Forgive what I said" (8.49.98, sense).
- **HOOK@65:** how can one kill a man and let him live?
- **TURN@66 (8):** आप becomes तुम.
- **HOOK@67:** "Rādhā or Kuntī". Either way, Kuntī.
- **Double floor:** in the dice hall **it was Arjuna who stopped Bhīma**: "who may go beyond the eldest brother?" (2.61.7–8, A33). Kṛṣṇa has just asked him the same with nearly the same words (8.49.21, sense). One sound of that hall under the first *tum*.
- **Rule for all writers:** no line of Arjuna's to Yudhiṣṭhira before this minute may have तुम (checked in 1A–2B before the screenplay of F25 is locked).
- **Care:** 8.49.83 "bed" and 8.49.88–90 are not spoken; the second sword is only half out, a hand lies on the hand; help-line card with the release.

**F26 · A god bows; two brothers wash their faces (1:08–1:11)**
- **See:** the king gets up from his bed. He is not angry. He agrees. He is looking for his sandals to walk into the forest [BRIDGE]. And **Kṛṣṇa, before whom everybody bows, bows down before him** and stays there. Yudhiṣṭhira lifts him up in haste, frightened. Then Arjuna's head at two feet, and both brothers weep aloud, a long time. **One bowl of water, two pairs of hands** (8.50.13). They are glad. He smells his brother's head.
- **Lines:**
  - Yudhiṣṭhira: "I go today to the forest. Live happily, without me. Great-souled Bhīmasena is a fit king" (8.49.104, sense);
  - Kṛṣṇa: "By my wish this dishonour was done to you. … Forgive us both, me and Pārtha. … Forgive me, king, who bow to you" (8.49.109–111, sense);
  - Yudhiṣṭhira: "With the boat of your understanding we have crossed the sea of pain and grief" (8.49.116, sense);
  - Kṛṣṇa, as if laughing: "You have only said *tvam* to the king, and have come to such faintness: had you killed him, what would you have done after?" (8.50.3, sense);
  - Yudhiṣṭhira: "Come, come, Pārtha, embrace me. You have told me what had to be told, though unkind, and I have forgiven it" (8.50.26, sense);
  - Arjuna: "Without killing Karṇa I do not turn back today: by this truth I touch your feet" (8.50.34, sense).
- **HOOK@68:** he wants to go to the forest (thirty chapters of 3B are in this line).
- **QUIET@69:** two men wash their faces. No music, only the bowl.
- **HOOK@70:** a promise with a time in it. It is kept in F37.
- **Why it matters:** two of the five weep together here, and nobody is dead. The next time they stand together over a face it will be too late to ask.
- **Care:** 8.49.102cd, 105cd and 8.50.17 are not spoken.

### Act V · The wheel: the seventeenth day, to its end (1:11–1:42)

**F27 · A great sweat (1:11–1:14)**
- **See:** the tent flap opens for the first time in fifteen minutes: light, noise, dust. The horses have rolled on the ground and are fresh. Good birds go round the car. Everything around him says *victory*, **and a great sweat breaks out on Arjuna** (8.50.47). We see the hand on which an arrow is drawn, and it is wet. Kṛṣṇa sees it too. He does not say "do not be afraid". He tells him exactly how good the other man is.
- **Lines:**
  - Kṛṣṇa: "Do not think little of Karṇa. … He is strong, bold, skilled, a fighter of many ways, who knows place and time" (8.50.57–58, sense);
  - Kṛṣṇa: "Today it is seventeen days" (8.51.2, sense); "**Five are left**: Aśvatthāman, Kṛtavarman, Karṇa, the lord of the Madras, Kṛpa" (8.51.50, sense); "but if you honour your guru, and have pity on Aśvatthāman, on Kṛpa, on Kṛtavarman … kill Karṇa" (8.51.55–58, sense);
  - Kṛṣṇa: "That I saw the hero Saubhadra, with the eyes of a bull, killed by six …: **that burns my limbs, friend**" (8.51.67–71, sense);
  - Arjuna: "Arrows are the stake, and Gāṇḍīva the dice, and my car the board" (8.52.13, sense).
- **HOOK@71:** the wet palm.
- **HOOK@72, what is left (count 2):** five. Over the last three names the camera rests on **three empty places** in the dust. Tomorrow night they are filled (F58).
- **HOOK@73:** he wipes the string (8.52.2): the lens of F21. The sweat is gone; the board is set.
- **Double floor:** what Kṛṣṇa says here, to one man, alone, about Abhimanyu, he will **not** say aloud at the wheel (F35). The popular version has the two mixed.
- **Care:** 8.50.64, 51.78c, 79ac, 52.10–32 thinned out.

**F28 · Fourteen villages (1:14–1:17)**
- **See:** the first of the wheel-guards: Uttamaujas's arrow, and **Karṇa looks at the ground for one breath** (8.53.11): an ear ornament in the dust, his father's shape. Śatānīka and Vṛṣasena, two young men of one size, laugh at each other across two bows. Then Bhīma, alone in the middle of them all, and the only comic scene of the day: a stock-taking. Behind the greatest mace on earth sits a younger brother who is afraid, because he has not seen the two others for an hour. Viśoka looks up: **an ape, a jewel, a white conch, a discus that lies unused, a string of pearls.** Bhīma gives him fourteen villages.
- **Lines:**
  - Bhīma: "When I fight I know nothing. Let me not cover our own army with arrows" (8.54.10, sense); "The king is hurt, and the Diademed one has not come. … I do not know if he lives" (8.54.11–12, sense); "How much of my arrows would be left in my car? Find it out, and tell me" (8.54.14, sense);
  - Viśoka: "Sixty thousand arrows, hero; razors and broad-heads, ten thousand each …" (8.54.15, sense); "The ape banner is seen in the elephant army. … See at his side Devadatta, white like a pale cloud" (8.54.25–28, sense);
  - Bhīma: "**I give you fourteen of the best villages, charioteer, for telling me dear news**" (8.54.29, sense).
- **HOOK@74:** the second son.
- **QUIET@75:** counting.
- **HOOK@76:** two white cars near each other; "as he hears that Pārtha comes he gives up his life", and fights like the wind (8.55.24–25).
- **Knot:** Suṣeṇa falls here, once; his name is not said again (60.6; 65.28; 9.9).
- **Care:** 54.29c is left out.

**F29 · "The prince's two hands do not sweat" (1:17–1:19)**
- **See:** Śakuni catches Bhīma's spear in the air and throws it back. Bhīma throws him down. **Duryodhana, in the middle of a rout, picks his uncle up in his own arms and runs** (8.55.67–69). Karṇa alone against them all: he takes the cars from Draupadī's five sons, one after another, and lets them stand. Five boys look up at a man who does not kill them. Then Śalya sees a banner; and something happens that no one explains: **he stops wounding Karṇa, and says "He is yours."** Two hands, one after the other, with the same lens as in F27.
- **Lines:**
  - Duryodhana: "Uncle, conquer mighty Bhīmasena" (8.55.44, sense);
  - Śalya: "**This is that car that comes, white-horsed, Kṛṣṇa its driver, of whom you ask, Karṇa**" (8.57.14, sense); "Go against him; there is no other bearer of the bow" (8.57.22, sense);
  - Karṇa: "Now you are yourself, Śalya, and now you please me" (8.57.33, sense); "Or I shall sleep, killed by those two" (8.57.36, sense);
  - Karṇa: "**The prince's two hands do not sweat, they do not tremble**; they are great, with the scars of the string" (8.57.39, sense);
  - Karṇa: "Fear comes over me when I see the two Kṛṣṇas on one car" (8.57.47–48, sense); "Tire them out" (8.57.52, sense).
- **HOOK@77:** a proud man carries his uncle.
- **HOOK@78:** "Who shows me Dhanaṁjaya?", he asked all morning (F12). Now somebody does.
- **Double floor:** each of the two is afraid, and each believes that the other is not (8.50.47; 8.54.11; 8.57.39, 48). The film cuts between them, and no one ever tells them.
- **What the hands know:** Karṇa praises, line by line, the man he will meet in an hour; at the end of the list he laughs.

**F30 · A game with life for the stake (1:19–1:23)**
- **See:** in the noise two white cars stand side by side for a moment. Arjuna bends to Bhīma's ear; we see two mouths and hear nothing; Bhīma laughs, and lets him go (8.58.20–22). Then the sea that has Karṇa's name: Draupadī's brothers sink in it like merchants from a wrecked boat, **and her five sons lift them out, with their cars for boats** (8.60.22). Then Duḥśāsana runs at Bhīma, without fear. He does what is hard to do: he cuts Bhīma's bow. The mace carries him ten bow-lengths. Bhīma jumps down, and looks at him for a long time. **From here on we see only those who see:** a hundred faces, hands that open, weapons that fall, closed eyes.
- **Lines:**
  - Kṛṣṇa: "The world is being made empty of Pāñcālas. Go, Pārtha; kill Karṇa" (8.60.10, sense);
  - narration: "They play, with life for the stake" (8.60.30, sense);
  - men who run: "**This is not a man**" (8.61.10, sense);
  - Bhīma: "Say now, in fury, again: '**Cow! Cow!**'" (8.61.11, sense; **the Hindi of 2.68.19**, A35); "These sorrows we know, never any joys, from the bad heart of Dhṛtarāṣṭra and his son" (8.61.14, sense).
- **HOOK@79:** two mouths that move.
- **HOOK@80:** the boats. In the hall Karṇa himself called Draupadī a boat (2.64.1–3). Her sons have a day and a half to live.
- **HOOK@81:** the dice word, *stake*.
- **SET@82 (9):** a bent back, a sword that stops, two red hands that rise, and silence for eight seconds. Then his voice.
- **Neither shown nor said:** what he did. Sañjaya says that he drank (8.61.6, 10); Bhīma will tell the mother that it did not pass his teeth and lips (11.14.14–18, 3B). The film shows what the crowd could bear to see.
- **After it:** Kṛṣṇa's face, Arjuna's face. No triumph. One vow of four is kept (2.61.44–46).
- **Not CE:** the arm torn off; Draupadī's hair washed in blood; Draupadī on the field.
- **Knot:** ten brothers fall to Arjuna here (58.23–28), though Bhīma swore for all: ten cars far off, no word.

**F31 · A tree in flower (1:23–1:26)**
- **See:** Karṇa has heard it. Śalya reads his face and speaks to him, for the first time, as one speaks to a man who is hurt. **Karṇa sets a human feeling in his heart** (8.62.16). His eldest son Vṛṣasena has gone out to pay for Duḥśāsana: he takes Nakula's white horses, then his sword; he strikes everybody, even Kṛṣṇa, and shouts like a boy. Those who know Arjuna say: he has been offered into the fire (8.62.54). Three folds on a brow; thirty paces between a father and a son. **A śāla tree in full flower falls** (8.62.60).
- **Lines:**
  - Śalya: "Do not be shaken, Rādheya; this does not suit you. … The burden is laid on you: carry it, long-armed one, as you can" (8.62.8–14, sense; for the first half **the Hindi of 7.158.23–24**);
  - Arjuna's word is the CE's silence: he says nothing. His vow of day fourteen (7.123.16–18, E41) is heard again as one breath of sound [BRIDGE].
- **QUIET@83:** *mānuṣyaka*, "human", stands only here with this word "feeling" in the CE. Two minutes after "this is not a man".
- **HOOK@84:** a father looks on.
- **HOOK@85:** he lets fall at once the water from his two eyes (8.63.1), turns his car, and calls the other by name. Two cars with tiger skins, two white teams, two men with sandal on their arms: nowhere does the CE make them more alike (8.63.3–24).
- **Double floor:** Abhimanyu's father has done it to Karṇa's son. The film says nothing; it has shown both boys.
- **Care:** the tree is all we see.

**F32 · The very men of the hall (1:26–1:30)**
- **See:** a ring forms by itself. The camera rises to a height that we know: **the camera of the dice hall** (A32–A34), same axis, same lens. In the middle no board but two cars. Around it, in the same places, **the very men of that hall** (8.63.26). Some places are empty: Bhīṣma's, Droṇa's, Vikarṇa's, and since an hour Duḥśāsana's. Birds wheel to one side, grass bends to the other. Two voices over a sky ask for something no one has asked for in this war: a draw. The banners snap at each other; the drivers look at each other. Karṇa asks his enemy a friend's question. Arjuna asks a friend the same. And at the edge of the ring a man takes a king's hand.
- **Lines:**
  - narration: "The very same men of the hall were there, and were the lookers-on. … On these two hung the dice" (8.63.26–27, sense);
  - Indra's voice: "Let the victory of these two be equal" (8.63.49, sense); Brahmā's: "Let the victory be the two Kṛṣṇas'" (8.63.55, sense);
  - Karṇa: "If Pārtha should somehow kill me here today, what would you do after it? Tell me the truth, friend" (8.63.73, sense);
  - Arjuna: "Today you will comfort Abhimanyu's mother, free of your debt, **and, in your joy, Kuntī, your father's sister**" (8.63.82, sense; *samprahr̥ṣṭaḥ* belongs to Kṛṣṇa: "you, full of joy, will comfort Kuntī too");
  - Aśvatthāman: "Be kind, Duryodhana; make peace with the Pāṇḍavas. **Enough of enmity; shame on war!**" (8.64.20); Duryodhana: "As you have said, friend, so it is. … This Wolf-belly said many things: that stands in my heart. How should there be peace?" (8.64.29–30, sense).
- **HOOK@86:** the ring seen from above.
- **QUIET@87:** two voices; no figures. In the CE it is Indra, Arjuna's father, who begs for a draw. The Sun says nothing.
- **HOOK@88:** Kṛṣṇa hears that this evening he will comfort Kuntī, "full of joy", and **looks at the horses.** He laughed a moment ago. The silent shot of the film.
- **TURN@89: the first open door.** For five verses it is possible. Duryodhana's face opens, and closes at one name. Cut to Bhīma's hands.
- **Double floor:** the last man in the war to beg for peace is the man of F61.
- **Not CE:** the Sun and Indra quarrelling about their sons; a painted ape that really bites [the cloths snap; BRIDGE].

**F33 · The string breaks (1:30–1:33)**
- **See:** arms go up; two armies shout the name each of its own. Karṇa strikes first. Bhīma dances with anger beside the car and scolds his brother like a trainer. Then everything stops for one sound: **Arjuna's bowstring, drawn too far, breaks** (8.65.32). His hands are empty. **In that moment Karṇa covers him with a hundred small arrows.** He does not wait. Nobody asks him to. The string goes on again. Karṇa stands and shines like Rudra; his guards of wheel and foot, two thousand of the best, are gone; those who can run, run. **He looks round once: all the directions are empty** (8.65.45).
- **Lines:**
  - Bhīma: "How did the son of the charioteer pierce you first, Diademed one, with ten great arrows? … Kill him; or I shall crush him with my mace" (8.65.14–15, sense);
  - Kṛṣṇa: "Today Karṇa has crushed your weapons in every way with weapons. What is this, Diademed one?" (8.65.16, sense);
  - no word at the string.
- **HOOK@90:** he is the better one, and everybody sees it.
- **SET@91 (9): the string.** Shot no. 1 of a pair: lens, distance, length and height are written down here, and F35 repeats them. **No comment, no glance at the audience, no music.**
- **HOOK@92:** the empty ring. The row of spare cars from F09 and F11 is not there. He runs straight at Arjuna.
- **Not CE:** the string cut by Karṇa here (that is the second one, 66.53, F35); a rule named aloud.

**F34 · With his two feet (1:33–1:36)**
- **See:** the long case is opened; white powder flies up. The arrow that has been worshipped for years lies on the string. Śalya sees at once that it is aimed too low, or too high, and says so: the first plain truth of the day, **and Karṇa does not believe him**, because of the whole morning. Then the fastest foot in the world: **Kṛṣṇa treads the car down with both feet; the horses go on their knees; the arrow takes the crown and not the head** (8.66.10–11). Gold made by the Self-born falls like the sun from the western mountain. **Arjuna ties up his hair with a white cloth** and stands. Then ornaments of a goldsmith's work fall from Karṇa's ears too, and the mail of the best craftsmen.
- **Lines:**
  - Śalya: "This arrow will not reach the neck, Karṇa. Look well, and set another" (8.66.7, sense); Karṇa: "Karṇa does not set an arrow twice, Śalya. Men like me do not use tricks" (8.66.8, sense); "You are killed, Phalguna!" (8.66.9, sense);
  - the snake: "Know that I have been wronged; my enmity is born today from the killing of my mother" (8.66.21, sense); Kṛṣṇa: "The one whose mother you killed, when you were feeding the bright Fire in the Khāṇḍava" (8.66.23, sense).
- **HOOK@93:** a man who cannot believe the truth because he has been told it so often as an insult.
- **SET@94 (9):** two feet. The knees of the horses: the shot of F10's mirror, filmed once.
- **HOOK@95:** the third son at this wheel. One lost his mother, so that he might live; one was given to a river by his; and Arjuna. **Recall:** one shot of the forest fire (A26).
- **Second of three crowns:** F07 (the ornament), F34 (the diadem and Karṇa's own), F68 (the jewel).
- **The white cloth** stays to the end of the film. No verse gives him the crown back.
- **Double floor:** gold earrings where the born ones were (3.294). The ears are whole: he cut them himself and has no scar (3.294.31–32).
- **Not CE:** the snake asking to be shot a second time; Karṇa answering *it*.

**F35 · "Wait a moment, Pāṇḍava" (1:36–1:42)**
- **See:** minute by minute, in one stretch without a cut in time.
  - **1.** The wheel goes into the ground. The weapon he had from Rāma does not shine. He shakes both hands, and says what only one other person in the whole CE says (Draupadī in the forest, 3.31.7–8, B06).
  - **2.** He is still the better one. He cuts the new string; another is on before he sees it (8.66.53–55).
  - **3.** The wheel is swallowed. **Tears fall from him, from anger.** "Wait a moment." The field goes quiet by itself: two armies lower their hands to hear.
  - **4.** Kṛṣṇa answers. Four times "where had your dharma gone then?", and all four from one hall.
  - **5.** **One hand on the bow, one on the wheel.** He fights and lifts at the same time (our picture for "again he made an effort to free the car", 8.67.8, sense); he puts out fire with water and makes the day dark with clouds (67.10); the Wind's weapon carries his clouds away while he looks on (67.11). The wheel does not come.
  - **6.** The banner falls. The arrow like a ray of the sun. "By that truth." The head comes down **like the sun with its red disc from the mountain of setting** (8.67.24); the body, always used to ease, lets go of its life as a rich man leaves his house (67.25); **and a light goes out of the body into the sky, and all the fighters see it** (67.27).
- **Lines:**
  - Karṇa: "'Dharma protects those who put dharma first': so those who know dharma have always said. … **I think dharma does not always protect**" (8.66.43, sense; **the Hindi of 3.31.7–8**);
  - Karṇa: "**Wait a moment, Pāṇḍava**. … On one whose hair is loose, on one who has laid down his weapon, on one in misfortune, heroes do not strike. … You are a hero, **son of Kuntī**: therefore wait a moment" (8.66.60–65, sense);
  - Kṛṣṇa: "By good fortune you remember dharma here, Rādheya. … When you, Suyodhana, Duḥśāsana and Śakuni had Draupadī brought into the hall in one garment … when Śakuni, who knows the dice, beat him who does not know them … when you laughed in the hall at Kṛṣṇā … when you called the Pāṇḍava to the game again: **where had your dharma gone then?**" (8.67.1–5, sense; **the Hindi of 7.118.43**);
  - Arjuna: "If tapas has been done by me, if my gurus were pleased, if I have listened to my friends: by that truth let this arrow kill Karṇa" (8.67.20, sense).
- **HOOK@96**, **HOOK@97**: the wheel; the second string.
- **TURN@98, QUIET@98:** "Wait a moment." The one still minute between the broken string and the ray: no drum, wind in the banners, a man who speaks and wipes his eyes [BRIDGE]. Shot no. 2 of the pair of F33: same lens, same length. In F33 nobody waited, and nobody said so. Here nobody says so either.
- **The unsaid word:** he says his brother his mother's name, *Kaunteya*. One word more would stop the arrow. Two men on this field know it, and they look at each other: he and Kṛṣṇa. He asked Kṛṣṇa not to tell (5.139.20–21). He keeps it himself.
- **HOOK@99:** four charges. **While Kṛṣṇa speaks we see Karṇa's face, never the hall.** No Abhimanyu, no poison, no lac house: they are not in the CE here. Kṛṣṇa too says "Rādheya", and does not say the other name.
- **SET@100 (10):** the hand on the bow and the hand on the wheel; then the ray.
- **INTERVAL@102 (1:42):** the light. It goes up, out of the frame, and is gone; the low sun is still there. All faces look up, on both sides, and for one breath they are one army. Cut to black in the middle of the breath. No music, no title, no word.
- **Double floor:** "like the best ray of the thousand-rayed one" (8.67.16): the son of the Sun is killed by a ray.
- **When:** in the afternoon (8.67.33), with the sun low in his eyes [DESIGN: he faces west].
- **Care:** no wound, no cut: the sun on a mountain.
- **Not CE:** Karṇa shot with his back turned, without a weapon, both arms round the wheel (App. 42); his bent head at Kṛṣṇa's words (*1148); the light going "into the sun" (*1162); a dying dialogue; Kuntī on the field; his last gift of gold teeth.

### Act VI · The Sun goes to bathe (1:42–1:48)

**F36 · The sun goes to bathe (1:42–1:45)**
- **See:** (first picture after the interval: exactly the last one before it: all faces turned up.) Then heads come down one by one. A car with a cut banner drives away without a fighter; **Śalya drives it, and he has got what he promised, and it hurts him.** Around the dead man a ring of people from both armies: glad, afraid, lost, grieving, "each as his nature was" (8.68.4). Duryodhana can only say a name. And then the only one who still has something to do here: **the low sun lays its red light on the man's forehead, on his chest, on his feet, and goes down to the western sea, as if he wished to bathe** (8.68.38).
- **Lines:**
  - Śalya: "There was no such battle, Bhārata, as today was that of Karṇa and Arjuna" (8.68.9, sense); "Success comes in turns, success is not always" (8.68.12, sense);
  - Duryodhana: "**Ah Karṇa! Ah Karṇa!**" (8.68.32);
  - narration (Sañjaya): "**He who always said only 'I give', and not 'There is not'**, when he was asked by those who ask" (8.68.44, sense); "to whom nothing was not to be given to brāhmaṇas, not even his own life" (8.68.45, sense).
- **HOOK@102:** where did the light go? The CE says: into the sky. No one in the film says more.
- **QUIET@103:** the most tender minute of the film. *Kara* means ray and hand. People bathe when someone of the family has died. **The CE does not say "father", and neither do we.** Sound: the river of 5.142, where he used to stand till his back burned (2A, C21). No music.
- **HOOK@104:** two conches, wrapped in golden nets; the two men kiss them and blow at once (8.68.56). The picture is still on Karṇa: "beauty did not leave him" (8.68.41).
- **Pair:** Droṇa's light only five saw (7.165.42–43, 2B E51); this one everybody.
- **Care:** the field in a wide shot from above, ornaments like stars (8.68.20, 28–29); no wounds.
- **Not CE:** Kuntī on the field; the light "into the sun" (*1162); the last gift.

**F37 · "Today I am king" (1:45–1:48)**
- **See:** the same tent, the same bed as in F22–F26: the third time today. Kṛṣṇa stands before it with joined hands and **a small smile** (8.69.13). Yudhiṣṭhira asks to see. He goes there in his white car, with lamps [DESIGN], and stands before the man whom he has seen in every dream. He praises his two friends; he says the word he has waited thirteen years for. **His eye stays one breath too long on the dead man's feet**, and he does not know why [BRIDGE; 12.1.41–42]. Then the other king: an old man on a floor, whose hand looks for another hand.
- **Lines:**
  - Kṛṣṇa: "The low man who laughed at Kṛṣṇā when she was won at the game: today the earth drinks the blood of that charioteer's son. … **Look at him**, tiger among men" (8.69.17–18, sense; the drinking of blood left out);
  - Yudhiṣṭhira: "By good fortune! By good fortune!" (8.69.19, sense); "**Today I am king of the earth, Govinda, with my brothers**" (8.69.31, sense);
  - Sañjaya: "So came this very great, hair-raising destruction, by your bad counsel, king. It is past: why do you grieve?" (8.69.40, sense).
- **HOOK@105:** Kṛṣṇa knows (5.138–141), and says "look at him".
- **HOOK@106:** "Today I am king": beside the eldest brother of the five.
- **QUIET@107:** Dhṛtarāṣṭra and Gāndhārī on the floor; "without mind" (8.69.43). The lamp of the first scene is lower [DESIGN].
- **Double floor:** in 3B (11.27; 12.1) this shot comes back with the sentence that is missing here. For now the film leaves the audience of the CE alone with it.
- **Not CE:** Kuntī running to the body; the five learning it here.

### Act VII · The eyes that open: the night, and the eighteenth morning (1:48–2:02)

**F38 · The honest answer (1:48–1:50)**
- **See:** the evening. An old man, who has carried Duryodhana as a child, sits down beside him and says what nobody else may say. It takes a minute, and he is right in every sentence. Duryodhana is silent a long time. He does not shout. **He gives four reasons why it cannot be, and each is something he did himself**, and he knows it. Two pictures without sound: a woman's hand on bare earth; another woman's hand that brings water (9.4.18–19).
- **Lines:**
  - Kṛpa: "Seventeen days today" (9.3.27, sense); "**What remainder do we sit and wait for?**" (9.3.14, sense); "At Govinda's word he would set you in the kingdom" (9.3.46, sense); "I do not tell you this from weakness, nor to save my breath" (9.3.49, sense);
  - Duryodhana: "You have done everything, fighting with your life laid down. … All that does not please me, as medicine does not please a dying man" (9.4.3–5, sense); "We put him out of his kingdom: how should he trust us? … How should he believe my words again?" (9.4.7, sense); "She sleeps on the bare ground, always, until the enmity is paid" (9.4.18, sense); "When I have blazed above kings like the sun, how should I walk behind Yudhiṣṭhira, like a servant?" (9.4.22, sense).
- **HOOK@108: the second open door** (9.3.45). Held shot: the tent flap, and beyond it, quite near, the lights of the other camp.
- **HOOK@109:** a villain who is honest. The sentence "since he heard that his sister's son was killed Keśava sleeps in pain" (9.4.11) is his, not a friend's.
- **What is left (count 3).**
- **Care:** 9.4.16–17 is not spoken. **Not CE:** Draupadī's vow of the unbound hair: her vow is the bare ground.

**F39 · "They have built this road" (1:50–1:52)**
- **See:** the last camp of the eleven armies is not the old camp. **A treeless white slope of the Himālaya, a red river, stars.** Horses drink beside kings. He asks Aśvatthāman again; the CE stops to paint him, the most handsome man of the army, "his head covered" (9.5.8); a hand goes to the dark cloth. And for the second time he names somebody else. The king gets down to the ground, joins his hands, and looks up to a man on a car: the uncle of his enemies.
- **Lines:**
  - Duryodhana: "**They have built this road; it will be hard to walk again**" (9.4.41, sense); "I remember what the heroes did who were killed for my sake; I am paying that debt" (9.4.42, sense);
  - Aśvatthāman: "He left his own sister's sons, and came to us: let Śalya be the lord of our army" (9.5.18–19, sense);
  - Duryodhana: "This is that hour come, for friends, in which wise men test who is a friend and who is not" (9.5.23, sense).
- **HOOK@110:** snow and a red river: never seen before in this war.
- **HOOK@111:** the third time nobody will be left whom he could name (F57).
- **Same camera** as Bhīṣma's, Droṇa's and Karṇa's consecration (F03): fourth man, same seat, fewer lamps.

**F40 · Two armies sleep, for the same dead man (1:52–1:54)**
- **See:** one cut over two camps. Here they sleep happily: nobody thinks of Karṇa any more (9.6.18–20). There they sleep happily: because of Karṇa (9.6.39–41). **Yudhiṣṭhira asleep: the first time in six films that we see it.** Before that Kṛṣṇa has told him who must kill Śalya: "you". Then dawn: hands on one spear shaft, an oath. A caption of what is left.
- **Lines:**
  - Kṛṣṇa: "I think and think, Bhārata, and find no warrior to match him when he fights" (9.6.27, sense); "Do not have pity because he is your mother's brother" (9.6.36, sense);
  - narration: "He slept that night like an elephant from whom the dart has been drawn" (9.6.39, sense): in Hindi "शल्य" stands for both, and nobody explains it;
  - all together: "**Nobody must fight the Pāṇḍavas alone**" (9.7.8, sense).
- **QUIET@112:** breathing, on both sides the same.
- **HOOK@113:** a pact. It breaks before noon, out of love (F43).
- **Caption:** 11,000 cars there, 6,000 here (9.7.36–40), beside the eleven and seven of 2A.

**F41 · Two maces (1:54–1:56)**
- **See:** Bhīma's mace, whole, for the first time since the lake of lotuses: gold bands, a hundred bells, sandal paste, dents (9.10.42–50). He pulls a spear out of his own chest and kills the driver with it. Then **circle, distance, sound, and that both can fall**: in ninety seconds the audience learns all it needs for F51. Beside it three small pictures: Nakula over a young man of Karṇa's house, and he does not know whom he has before him; Arjuna, who shoots at his teacher's son "gently at first" (9.13.27); Nakula, who smiles at his uncle while he shoots.
- **Lines:** narration: "But for the lord of the Madras, or Rāma, joy of the Yadus, nobody can bear Bhīmasena's rush" (9.11.6–7, sense).
- **SET@114:** iron.
- **HOOK@115:** Aśvatthāman notices the gentleness and hates it more than an arrow [BRIDGE: a face].
- **Knots:** the edges of the mace are never counted; the "son of Karṇa" gets no name.

**F42 · The eyes that open (1:56–2:00)**
- **See:** Yudhiṣṭhira counts, like a clerk: Bhīṣma, Droṇa, Karṇa, each had his man. "One share is left, and it is mine." His brothers look at him as if for the first time. **He takes the reins of his white horses himself.** The man who had been soft trembles with anger (9.15.47). Two equals; nobody can tell who will win; horses, drivers, bows, all go; he stands on a car that no longer moves and holds a spear that has lain for years on the best seat of their tent, fed and garlanded like a guest (9.16.43). Then the close-up with which film 1A ended: the king who went away with covered face so as not to burn people with his eyes (2.71.3, 9–11). The same face, no cloth, the lids closed. **They open** (9.16.38–39).
- **Lines:**
  - Yudhiṣṭhira: "**One share is left, and it is mine**: Śalya, the great car-warrior" (9.15.17, sense); "Let there be victory, or death!" (9.15.15, sense);
  - Yudhiṣṭhira: "You there, **you are killed!**" (9.16.47, sense);
  - narration: "The bull of men was met by the earth, risen **as if from love**, as a dear woman meets the dear man who falls on her breast; long had the lord enjoyed her" (9.16.53–54, sense): "as if fallen asleep".
- **HOOK@116**, **HOOK@117**: the counting; the reins.
- **SET@118 (9):** the hand. "The fine hand" (9.16.47) that put down the stakes opens in the same lens as in A32.
- **QUIET@119:** grass. The gentlest death of the war. Nobody says "mother's brother".
- **Why this is our picture and no one else's:** the CE keeps this man's eyes shut for sixteen years of story, and opens them once.
- **Care:** 9.16.50 not shown; the younger brother's end (9.16.59–65) off screen.

**F43 · "Do not go! Do not go!" (2:00–2:02)**
- **See:** seven hundred Madra horsemen ride out for their dead king, against the order. **Duryodhana on an elephant, under a white umbrella, stretches out both arms: "Do not go!"** They go. The pact of the morning has held for four hours. Then he alone: a whole army turned to run, and he tells them the truth, and they turn round. For one hour, says the CE, he is the best man on the field: no horse, no car that does not carry his arrow (9.21.3). Beside him the clans of the Vṛṣṇis fight each other like lions. Draupadī's five sons ride against Kṛpa, and laugh. Dust; fists; no more rules.
- **Lines:**
  - Duryodhana: "**Do not go! Do not go!**" (9.17.2, sense);
  - Śakuni: "'We must fight together': so the pact was made. Why then do you bear it, king?" (9.17.20, sense);
  - Duryodhana: "I do not see that place on the earth or in the mountains where, if you go, the Pāṇḍavas would not kill you. What use is running?" (9.18.56, sense; the end is the Hindi of 7.97.28);
  - Bhīma's side: "Today the king who holds to the truth, Yudhiṣṭhira, has no enemy" (9.18.14, sense).
- **HOOK@120:** a broken pact.
- **HOOK@121:** "So the battle was without limits" (9.22.88, sense).
- **Seed:** Sātyaki and Kṛtavarman (9.20): the same two begin the end of their clan (16.4, 3B).
- **Faces:** the five, with a joke of theirs, third time in this film.
- **Care:** 9.19.1 and 9.22.77–85 as in the spine; the elephant falls without a close-up.

### Act VIII · The empty earth; the lake (2:02–2:20)

**F44 · The narrator is taken (2:02–2:05)**
- **See:** Arjuna, on the eighteenth day, tired, not proud. He asks the question of the film, and with every "and still" we see one dead face for one breath: Bhīṣma's bed, Droṇa's empty car, Karṇa's red light, Śalya in the grass. **Eight times.** Then without a word, small pictures of an army that comes apart: one gives water to his horses, one ties up another's wound, one carries his son. An old man without a leg says, without hatred, what a king is for him now. And then **the voice that has told us three films stops in the middle of a sentence.** For the first time in battle we see him from outside: old mail, dust, a sword badly held. A rope.
- **Lines:**
  - Arjuna: "Eighteen days it is today, Janārdana, that this great battle goes on. … Their host was as if without end" (9.23.16–17, sense); "… **and still the slaughter did not stop**" (9.23.23–30, eight times);
  - a wounded man: "What have you to do with Duryodhana? Look, if he still lives! Fight, all of you together: **what will the king do for you?**" (9.24.39, sense);
  - narration, breaking off: "I too laid down my own life, and with four others …" (9.24.46–47, sense); "Sātyaki … took me alive" (9.24.51, sense).
- **HOOK@122:** the title question, said aloud by the winner.
- **QUIET@123:** water for horses. Nobody is named.
- **TURN@124:** the film has no narrator. Three minutes without his voice, until F46.
- **Knot:** the seer and the prisoner are one man in the CE (6.2.9–13; 6.16.9–10; 9.24.51). We keep both and explain nothing.
- **Not CE:** a Sañjaya who only sits in a palace and watches: here he fights, badly, for his king.

**F45 · Śakuni weeps (2:05–2:08)**
- **See:** a prisoner tied behind Sātyaki's car, who sees everything. Duryodhana on a horse, umbrella, looking about. Suśarman, who swore on day twelve before the fire, stands across from the man he swore to kill; one look. Then father and son in one battle: **Ulūka shoots seventy arrows to save his father, and falls** (9.27.26–29). And the close-up nobody expects: **Śakuni, his throat full of tears, remembers Vidura** (9.27.31). No music. No flashback of the dice; only, far away, the hum of a hall and a voice without words. Sahadeva speaks low: he gives him what his vow in the hall had promised, a stand.
- **Lines:**
  - Kṛṣṇa: "There stands Duryodhana in the middle of the horses, Pārtha, the umbrella held over him, looking about again and again" (9.26.7, sense);
  - Arjuna: "Today I shall take the king's long wakefulness away" (9.26.20, sense);
  - Sahadeva: "Stand firm in the law of the kṣatriya and fight; **be a man!** … Take today the fruit of that work" (9.27.46–47, sense; **the Hindi of 2.68.38–41**, A35, for what he takes up from there).
- **HOOK@125:** the last of the sworn men.
- **QUIET@126:** the villain weeps. The hall falls silent.
- **HOOK@127:** the lance on the ground; a hand that opens (9.27.56–60 off screen).
- **Double floor:** within the hour two men think of Vidura's word: Śakuni here, Duryodhana in F46.
- **Not CE:** the limp, dice of bones, a prison and a revenge for his family: nowhere in the text or its apparatus.
- **Knot:** Sudarśana, "your son", who fell on day fourteen (7.102.99), falls here again: no name.

**F46 · He looked in all directions (2:08–2:11)**
- **See:** a hundred cars are left; he sends them. Then **the camera makes one full turn with his eyes, from the very place from which film 2A showed eleven armies** (C27). The same light, the same drum, broken on the ground. Nothing. His horse is dead. The lord of eleven armies goes on foot; he has never walked; he takes off his mail and his crown and leaves them on the dead horse, and keeps only the mace. On the other side a sword is lifted over the narrator, and an old man stands there whom the dust does not touch. "Not him." Then two men who have never been alone together stand opposite each other on a road.
- **Lines:**
  - narration, back again: "Eleven full armies had come together for your son. … **Then he looked to all sides and saw the earth empty**" (9.28.14–16, sense);
  - Dhṛṣṭadyumna: "What use is this captive? Nothing is gained if he lives" (9.28.35, sense); Vyāsa: "**Let Sañjaya be set free alive**" (9.28.37, sense); Sātyaki: "Svasti, Sañjaya. Go!" (9.28.38, sense);
  - Duryodhana: "No one else lives in this war but you, Sañjaya. … Tell the king: 'Your son Duryodhana has gone into the lake'" (9.28.48–49, sense).
- **HOOK@128, what is left (count 5):** nobody.
- **QUIET@129:** neither can look at the other; neither can speak (9.28.41–42).
- **HOOK@130:** **he touches Sañjaya's shoulder** (9.28.47): the lens and the length of F16. Then the water closes over him without a splash and turns to glass. He sleeps.
- **Mirror:** Vyāsa promised it before the first arrow: "he will come out of this war alive" (6.2.12, 2A C01). He comes himself to keep his word.
- **Knot:** the text calls it both evening and midday; the film shows a white, late light. His own thought of Vidura (9.28.26–27) is seen on his face; we do not hear the voice a second time (F45).

**F47 · Men with loads of meat (2:11–2:13)**
- **See:** three horsemen kneel at a lake as black as slate and talk to it, softly. The answer comes from below without a ripple. Aśvatthāman wants to fight now, tonight; the king wants one night's rest. Behind the reeds stand **four thirsty men with meat on a pole.** They bring it every day to Bhīma; they like him. They hear a voice out of the water. They look at each other. Wet hands, a whisper, a price. Then the noise of an army with torches; "Give us leave"; three men go, far, to a banyan.
- **Lines:**
  - Duryodhana: "By good luck I see you, bulls of men … alive. … When I have rested this one night, tomorrow with you I shall fight the enemies" (9.29.14–17, sense);
  - Aśvatthāman: "**Without killing all the Pāñcālas I do not take off my armour**" (9.29.21; **the Hindi of 7.126.32**, 2B E42: his father's words, night fourteen);
  - the three: "Here come the Pāṇḍavas, glad, with the look of victory. We shall go away now; give us leave, lord" (9.29.60, sense).
- **HOOK@131:** an oath over black water. He asked for one night. He will not get it, and his friend will take it.
- **HOOK@132:** eighteen armies are gone, and hunters decide the war.
- **Knot:** it is not said to be the tree of F58. We plant the tree, and say nothing.
- **Care:** hunters without mockery. The payment is seen, the word "traitor" does not exist here.

**F48 · A voice out of the water (2:13–2:17)**
- **See:** the whole host of the winners on a shore, and nobody dares to touch the water. Kṛṣṇa names a list of those who were killed "by means", quietly, almost dryly. Yudhiṣṭhira calls down like someone calling a guest out of a house. We are under the water with the other: eyes closed; at the word "fear" they open. **He gives him everything: earth, elephants, treasure.** "Breathe, son of Kuntī, and those who follow you." For one breath there is peace in it. The answer is a needle. And then the most dangerous sentence of the war, from the kindest mouth in it: **"kill one of us, and be king".** Bhīma's jaw. Kṛṣṇa's eyes close for a second [BRIDGE].
- **Lines:**
  - Kṛṣṇa: "A man of māyā must be killed by māyā: that is true, Yudhiṣṭhira" (9.30.6, sense);
  - Duryodhana: "Without a car, without a quiver, alone … **I wanted to breathe**" (9.30.36, sense); "All those brothers of mine are killed. … **Let this empty earth be yours now, king**" (9.30.41–45, sense);
  - Yudhiṣṭhira: "It does not enter my mind, king: it is like the cry of a bird" (9.30.51, sense; "पंछी की पुकार", for *śakuni*; not explained); "**What the point of a needle holds up of the ground, so little of the earth you would not give me before**. How do you give the earth now?" (9.30.59–60, sense; **the Hindi of 5.125.26**, 2A C16);
  - Yudhiṣṭhira: "Take the weapon that you like. … **Kill one of us, and be king**" (9.31.24–25, sense).
- **HOOK@133:** how do you besiege a lake?
- **QUIET@134:** "I wanted to breathe."
- **HOOK@135: the third open door** (9.30.41–50). Held shot: the still water between two men.
- **TURN@136:** the gambler puts the whole earth on one throw. Again.
- **Pair:** 9.30.33 is his own message through Ulūka (5.157.12), sent back with the same Hindi.
- **Care:** the comparison in 9.30.42 is left out.

**F49 · Out of the lake (2:17–2:20)**
- **See:** **glass breaks from below: iron first, then the shoulder, then the face with open eyes** (9.31.35–38). They clap; he takes it for scorn (9.31.42). He asks for one man at a time. Yudhiṣṭhira answers with Abhimanyu, and in the same breath gives him armour: **an enemy's servant holds out gold mail; it is a hand too narrow, he laces it himself, wet** [DESIGN], and ties up his hair. Kṛṣṇa is angry with the king for the first time in the CE. Then he tells of a courtyard at night: **a man of iron, and before it another, the same blow for thirteen years**; rust where the face is. Bhīma steps forward.
- **Lines:**
  - Duryodhana: "It is not just that one hero should be made to fight by many" (9.31.49, sense);
  - Yudhiṣṭhira: "You did not have this insight, Suyodhana, when many great car-warriors killed Abhimanyu: how was that? … **Put on armour, hero, and tie up your hair**" (9.31.51–52, sense);
  - Kṛṣṇa: "What rash thing is this that you have said, king? … He has practised for thirteen years, king, on **a man of iron**, wishing to kill Bhīmasena" (9.32.3–4, sense); "**So this is the dice game begun again**" (9.32.7, sense);
  - Bhīma: "Today I shall go to the other shore of the enmity" (9.32.15, sense); Duryodhana: "Do not thunder in vain, son of Kuntī, like an autumn cloud without water" (9.32.49, sense; **the Hindi of 7.133.20**).
- **SET@137 (8):** the rise. In the middle of the frame: the sides are over.
- **HOOK@138:** "tie up your hair". Draupadī's hair, ten years, is not mentioned. A comb of wet fingers.
- **HOOK@139:** the iron man. **Planted here, it comes back in 3B in a blind father's arms** (11.11.15–29).
- **His own men are his enemies:** they cheer him, too, "as men excite a rutting elephant" (9.32.51).
- **Care:** 9.32.38 without "in her time"; 9.32.40 (Bhīṣma "killed") is left out: he is alive.

### Act IX · The thigh, and after (2:20–2:44)

**F50 · A white-haired man from the river (2:20–2:23)**
- **See:** in the middle of the last quarrel everybody gets up, because an elder brother comes: a big man, white of skin, in blue (9.54.42), wet to the knees [DESIGN]. (Thirty seconds back: a clear spring in the mountains; a man with a gold staff and a vīṇā, who likes quarrels, tells him the news; he sends his people home, sings one verse to the river, and looks back twice.) **He goes round and asks each man how he is, by age.** He smells Kṛṣṇa's head. Draupadī's five sons bow before him: **the last time that we see all five awake by daylight.** Duryodhana is glad as a boy. He says where he wants to die. And he walks there, on foot, in the middle of the Pāṇḍavas, and they keep his step.
- **Lines:**
  - Rāma: "Forty days, and two more, today, since I went out" (9.33.5, sense); in one breath of memory: "Let help be given to them too, slayer of Madhu" (9.34.10–11, sense);
  - Rāma, to the river: "Where is there joy like dwelling at the Sarasvatī?" (9.53.33–35, sense);
  - Yudhiṣṭhira: "See, Rāma, this great battle of two brothers" (9.33.15, sense);
  - Duryodhana: "Let us go quickly from here to Samantapañcaka. … He who finds his end in battle there will surely have heaven" (9.54.5–6, sense).
- **QUIET@140:** the only visitor of the war who has nothing to win.
- **HOOK@141:** he loves both.
- **HOOK@142:** he chooses the ground himself. One image, if needed: a king behind a plough and laughter in the sky (9.52; whole in S64).
- **Then the ring:** all kings sit down on the grass; a white man in blue in the middle of them, "like the moon among stars" (9.54.40–42). The ring of the hall had four sides and a cloth.
- **Not CE:** Rāma naming the ground (*0313).

**F51 · Flowers for the wrong man (2:23–2:26)**
- **See:** Bhīma reads out the bill, once, whole: bed, poison, lac, dice, forest, kitchen. Then two weapons and nothing else. Sparks "like a sky full of fireflies". "Like two cats for one piece of food". Circles and names of steps from the CE's own list. They rest, leaning on iron, breathing at each other; they go on. Duryodhana is lighter, and better. Bhīma falls; Duryodhana falls; Bhīma falls again, and his armour of divine strength is broken. **And flowers fall from an empty sky, on the wrong man.**
- **Lines:**
  - Bhīma: "In Virāṭa's city, as if we had gone into another womb: **today I kill it all**" (9.55.30, sense);
  - Duryodhana: "Why so many boasts? … Long wished for, long lying in my heart, this mace-battle with you has by good luck been brought" (9.55.36–38, sense);
  - the blind king, far away: "He who was protector of the world, my son, went lifting a mace, like one without a protector" (9.55.4, sense).
- **HOOK@143:** a bill (F41 has taught us the steps; now the price).
- **HOOK@144:** "a doubt comes to all beings, who will win" (9.56.10).
- **SET@145 (8):** petals on iron. The winners stand under them and are silent. Duryodhana does not look up.
- **Sound:** no score. The hum of a whirling mace (9.56.13) is the music.
- **Say it once:** 9.32.29–44 and 9.55.15–44 are half in the same words: the list is heard only here.
- **Same lens and light** for the second rain (F54).

**F52 · The sign (2:26–2:30)**
- **See:** Arjuna asks, quite openly, who is the better man. Kṛṣṇa tells him, quite openly: the other. "If he fights by dharma, he will not win." His hands lie on his knees and do nothing. We see Arjuna think; it takes him three seconds. **Then he strikes his own thigh with his hand, once** (9.57.18; which thigh, the CE does not say): the gesture that Duryodhana made before Draupadī, before Maitreya, before Kaṇva: same lens, same angle in 1A, 1B, 2A. Bhīma sees it. They fight on, they tire, they rest. Then comes the blow of which nobody ever tells: Duryodhana has hit him. Bhīma stands, asleep on his feet. **He thinks that he is only waiting, and does not strike again.** Two men breathe. Then the leap.
- **Lines:**
  - Kṛṣṇa: "Their teaching was the same; Bhīma is stronger, but Dhārtarāṣṭra has taken more trouble" (9.57.3, sense); "If Bhīmasena fights by dharma he will not win" (9.57.4, sense); "**… this Kaurava, son of Dhṛtarāṣṭra, will be your king**" (9.57.17, sense);
  - narration: "He thought him standing, about to strike; **therefore your son did not strike him again**" (9.57.38, sense).
- **HOOK@146:** the god of the story says who is better.
- **TURN@147: the sign is Arjuna's** (9.57.18).
- **SET@148 (9):** just before it, **the fourth open door**: one more blow and he is king (9.57.36–38). Held three seconds. Then a mace, a sound, his face, dust.
- **QUIET@149:** the river stands still, then runs the other way: the bend and the camera of 8.68.47. A sound out of the earth.
- **Care:** no close-up of the thighs; 9.57.48, 53, 55 only as river, dust, sound.
- **Not CE:** Kṛṣṇa slapping his thigh; "Gāndhārī's gaze" that made him iron (3.240.6–8 has another reason, S46); Kṛṣṇa's trick with a cloth.

**F53 · The foot; the plough (2:30–2:33)**
- **See:** Bhīma dances. **They are the steps that Duḥśāsana danced around him in the hall** (2.68, A35). Nobody laughs. His foot on a king's crown. The best of the Somakas look away. Yudhiṣṭhira runs, kneels down in the dust, weeps over the man. And the big white man, who came as a guest, screams, tears up the plough and runs at Bhīma. **Kṛṣṇa throws both arms around him from behind and holds him with all his strength**: dark and white, moon and sun in one evening sky (9.59.10).
- **Lines:**
  - Bhīma: "'**Cow! Cow!**': before them we dance now again" (9.58.7, sense; Hindi of 2.68.19);
  - Yudhiṣṭhira: "He is a king, and a kinsman, and he is killed. … **He is our brother.** … Why then, Bhīmasena, do you stand on a king?" (9.58.15–17, sense);
  - Rāma: "**Shame! Shame, Bhīma!** … Below the navel one must not strike" (9.59.4–6, sense); Kṛṣṇa: "Know that the Kali age has come; and know the Pāṇḍava's vow" (9.59.21, sense); Rāma: "The Pāṇḍava will be known in this world as a crooked fighter" (9.59.23, sense);
  - Yudhiṣṭhira: "That pain lives very heavy in Bhīmasena's heart: **I thought of that, and looked away**" (9.59.33, sense).
- **HOOK@150:** a dance we know.
- **HOOK@151:** the only time in six films that Kṛṣṇa needs his strength against somebody he loves.
- **HOOK@152:** *prāptaṁ kaliyugam*: said to one angry man in an open field; nobody else turns his head. Two brothers then speak of a victory and do not look at each other (9.59.37–44).
- **Pair:** "two eyes full of tears" (9.58.18) = Arjuna for Bhīṣma (6.115.37): same Hindi.
- **Care:** 9.58.10 without the clause on her cloth; 9.58.11 "बाँझ तिल", no slur.

**F54 · "Who has a better end than I?" (2:33–2:36)**
- **See:** wet cloths in the air; they tell Bhīma how great he was. Kṛṣṇa: "He is like a log. Come." **Then the log sits up.** On both arms, like a snake with a cut tail (9.60.24–25). He reads films 2A, 2B and 3A back to them, crime by crime; for every item one silent shot we have already made: a man behind whom another shoots; a mouth that says half a word; a spear in the night sky; an arm in the dust; a wheel. No one contradicts him. Kṛṣṇa's answer ends on a child. Then the man on the ground says who he is, **and the second rain of flowers falls, and music, and the sky is like beryl. For him.** One after another the winners look at the ground.
- **Lines:**
  - Duryodhana: "**Do you think I did not see what you said to Arjuna?**" (9.60.28, sense); "With Śikhaṇḍin in front you had the grandfather killed …" (9.60.30–35, sense, as captions of the pictures);
  - Kṛṣṇa: "**One was killed, by many**" (9.60.46; the Hindi of 7.48.13, 2B E20);
  - Duryodhana: "I have studied, given gifts, ruled the earth with its seas, stood on the heads of my enemies: **who has a better end than I?**" (9.60.47, sense); "You will live on, your purpose broken, and grieve" (9.60.50, sense);
  - Kṛṣṇa: "You could not have killed them by straight fight. **These means were devised by me**" (9.60.57–58, sense).
- **HOOK@153**, **HOOK@154:** he sits up; the flowers.
- **HOOK@155:** no defence and no blame. He says it; conches are blown over a man who is alive.
- **Not CE:** the covered sun in the list (*0364). Its absence is the best proof for 2B.
- **Care:** 9.60.12, 9.60.43.

**F55 · The car that was already ash (2:36–2:38)**
- **See:** the winners drive into the losers' camp: "like a stage when the people have gone" (9.61.4). They get down. Kṛṣṇa does not move from his seat. **"You first, with the bow and the quivers; then I"** (9.61.9–10, sense). Arjuna obeys. Kṛṣṇa lays his hand on four white necks, takes off the harness [BRIDGE], and gets down. **The ape on the banner is gone. The car burns from inside, without a sound, and sinks down as ash.** It has been ash for a long time. He was sitting on it.
- **Lines:**
  - Kṛṣṇa: "Then I shall get down, after you, best of the Bharatas" (9.61.9, sense); "It was burnt before by weapons of many kinds, Arjuna; **because I sat on it in battle it did not fall apart**" (9.61.18, sense);
  - Kṛṣṇa to Yudhiṣṭhira: "You brought me honey-milk and said: 'This is your brother, Kṛṣṇa, and your friend: he is to be guarded.' … **He is guarded**" (9.61.23–25, sense);
  - Kṛṣṇa: "For good luck we should stay outside the camp" (9.61.35, sense).
- **SET@156 (7):** no explosion. Black stripes have grown on the rail since 2B [DESIGN].
- **QUIET@157:** seven men walk out of the firelight to a river. From a tent door five young men wave, laughing [BRIDGE]. A wheel, a shield, an iron club and a great bow lean there [DESIGN]: they are used in F61.
- **Knot:** nobody asks why. The CE gives "good luck" as the reason, and so do we.
- **Not CE:** Hanumān flying from the banner with a speech; horses burning (9.61.14 is not shown).

**F56 · He takes the blind king's hand (2:38–2:42)**
- **See:** a road at sunset. **Women whom not even the sun had seen in their houses** walk on it, and all the people see them (9.28.71); down to the cowherds and shepherds everybody runs (9.28.73). One carries a child's shoe [DESIGN]. The only brother left of a hundred and one, Yuyutsu, brings them home. In the camp a winner is afraid of a woman's eyes under a bandage. He sends the only one who can go. Night. Kṛṣṇa enters the house of the blind king, touches two pairs of feet; **then he takes the old man's hand, and weeps aloud** (9.62.36). It lasts. He washes his eyes. He speaks. She answers him with her own sentence. In the middle of comforting he stops: he has seen something. He gets up.
- **Lines:**
  - Vidura: "By good luck you live, son" (9.28.84, sense);
  - Kṛṣṇa: "By your fault, king, all the kṣatra has gone to its end" (9.62.43, sense); to Gāndhārī: "'Hear my word, fool: **where dharma is, there is victory.**' That word of yours has now come, daughter of kings" (9.62.58–59, sense; the Hindi of 5.146.16);
  - Gāndhārī: "So it is, long-armed Keśava, as you say" (9.62.61, sense);
  - Kṛṣṇa: "Droṇa's son has an evil purpose; therefore I rose suddenly" (9.62.68, sense); Dhṛtarāṣṭra: "Go quickly, long-armed one! **Guard the Pāṇḍavas!**" (9.62.70, sense).
- **QUIET@158:** feet on a road; no crying is heard, only sandals.
- **HOOK@159:** the most powerful being of the story holds an old man's hand and cries like a child. No music, no cut away, eighteen seconds. She draws a second cloth over the bandage (9.62.64).
- **HOOK@161:** the father of the hundred says "guard the Pāṇḍavas". He goes, he tells them (9.62.73). **Nobody warns the camp.** The film does not explain it, and lets the audience notice: Kṛṣṇa's face, turned to the few lights.
- **Knot, the hardest of the war:** see section 7.
- **Care:** 9.28.65–67 only hands before faces.

**F57 · One jar of water (2:42–2:44)**
- **See:** the one who lost lies alone and **ties up his loose hair** (9.63.4–5). One listener sits near him. He sends greetings home, and thinks of his sister. The camera lies on the ground with him to the end of the sequence. Three come. Only three. They run, and then sit down on the ground, all of them. "Where is your umbrella?" He wipes his eyes with both hands and comforts them. Then Aśvatthāman, hand on hand. **One clay jar of water, a king who cannot stand, an old teacher who pours**: the fifth consecration of this war, without gold, drum or army. He embraces him and goes, roaring, and the king "entered that night".
- **Lines:**
  - Duryodhana: "I shall go behind them, **like a traveller who has lost his caravan**" (9.63.34, sense); "How will my sister Duḥśalā be?" (9.63.35, sense);
  - Aśvatthāman: "Where is your spotless umbrella, where is the fan, king?" (9.64.17, sense); "My father was killed by those mean ones with a most cruel deed; and I do not burn for that as I burn for you today" (9.64.33, sense); "Today, while Vāsudeva looks on, I shall send **all the Pāñcālas**, by every means, to the house of the king of the dead" (9.64.35, sense);
  - Duryodhana: "Teacher, quickly bring a jar full of water" (9.64.36, sense).
- **QUIET@162:** a man, dust, a strand of hair.
- **HOOK@163:** drops in the dust. The camera of F03 and F39, for the last time: same angle, no seat. The night comes down like a lid.
- **Seed:** Cārvāka (9.63.38) is one line; it is paid in 3B (12.39).
- **Not CE:** Aśvatthāman promising the Pāṇḍavas' heads (*0401); Jayantī (*0380).

### Act X · The night (2:44–3:02)

**F58 · The owl (2:44–2:47)**
- **See:** three men, three cars, one bush; behind it, on the wind, the feast of the winners: from here to the morning **the Pāṇḍavas are only a noise.** They drive into a forest and stop under a banyan with a thousand branches. They wash and say the evening prayer (10.1.23). Then the most beautiful sky of the war, "like a fine cloth" sewn with stars, over its worst night. Two fall asleep like children. The third hisses like a snake. Above him thousands of crows sleep, each on its own perch. **A soft sound.** One shadow; feathers that fall for a long time. The owl is glad. He argues with himself like a pupil before a teacher; the teacher is a bird. Then he wakes the two, and cannot say it. He is ashamed.
- **Lines:**
  - narration: "Then, when the sun had reached the western mountain, **Night came, the nurse of the whole world**" (10.1.24, sense);
  - Aśvatthāman: "This bird has given me a lesson in battle … and the time has come, I think" (10.1.44, sense); "If I take the way of the moth and the fire and fight fairly, I give up my life, there is no doubt" (10.1.46, sense);
  - Aśvatthāman, choked: "**We three alone are left**" (10.1.63, sense); "Tell us what is best for us" (10.1.66, sense).
- **QUIET@164:** the stars; the crickets of this night. **The same crickets come back in F61.**
- **HOOK@165:** the sound of the owl: no music. It returns at the fence of the camp.
- **HOOK@166: covered with shame** (10.1.55). Before he has said a word of the plan we know that he knows. He does not tell the plan: he tells of a foot on a head.
- **The blind king's lamp** of the first scene, nearly out: "How shall I be able to hear Bhīma's words?" (10.1.14, sense; it comes true in 15.4, 3B).
- **Knot:** another banyan, or the same as in F47: not said.
- **Care:** no wounds of birds; no bird speaks. **Not CE:** *0005 ("by any means an enemy is to be killed"); two uncles who are the ashamed ones.

**F59 · "Sleep just this night, child" (2:47–2:50)**
- **See:** an old man, a man of few words, a young one: without a fire, by starlight. Kṛpa takes a handful of earth: rain on rock, a field without rain. **"Let us go to Dhṛtarāṣṭra and Gāndhārī and ask them."** The way there is open: we see it, a white road in starlight, for four seconds. Nobody answers him, not even with a no. Aśvatthāman explains better than anyone why no one should believe him now, and goes on. Then Kṛpa stops arguing. He holds out a cloth and puts a child to bed. And again: "like red put on white". Then the horses are yoked. **The hand of the old man ties the armour that he had just asked him to take off.**
- **Lines:**
  - Kṛpa: "Rain that falls on a mountain, what fruit does it bring? And no rain on a ploughed field: what fruit does that bring?" (10.2.5, sense); "Let us go, then, to Dhṛtarāṣṭra and to Gāndhārī, come together, and ask them, and great-minded Vidura" (10.2.31, sense);
  - Aśvatthāman: "**In man after man there is a mind, and each is beautiful**" (10.3.3, sense); "This mind of mine that has come to me today is born of misfortune. … It will destroy my grief" (10.3.17, sense); "What shall I say in the assembly?" (10.3.23, sense);
  - Kṛpa: "You have been awake for long, dear one: **sleep just this night**" (10.4.5, sense);
  - Aśvatthāman: "Where is sleep for a sick man?" (10.4.21, sense); "That cuts my vitals" (10.4.24; the Hindi of 7.166.23);
  - Kṛpa: "The killing of the sleeping is not honoured, by dharma" (10.5.9, sense); "**It would be like red put on white**" (10.5.15, sense);
  - Aśvatthāman: "This dike was broken into a hundred pieces by them before" (10.5.16, sense); "I shall gladly get birth as a worm or a moth" (10.5.25, sense);
  - Kṛpa and Kṛtavarman: "We two have set out with you **as one caravan**" (10.5.30, sense).
- **HOOK@167: the fifth open door** (10.2.30–33).
- **HOOK@168:** the film began with four men who find no sleep. Here is the fifth.
- **HOOK@169:** loyalty turns a good man in two verses.
- **Plant:** Kṛpa names whom one must not kill (10.5.9–10). F61 shows him doing it.
- **Knot:** "Karṇa when the wheel had fallen" (10.5.18) is his word; what we saw was F35.
- **Care:** 10.3.19cd–20cd is not spoken.

**F60 · Someone stands at the gate (2:50–2:53)**
- **See:** the camp from outside: a few lights, open gate, no guard. **No: someone stands there.** As high as the gate; light like moon and sun; skins; snakes; a thousand eyes. He does not move. Aśvatthāman throws all he has. Every arrow, spear, sword and mace goes out in him like a lamp. When his hands are empty he looks up, and **there is no star left, no sky: only Janārdana's faces, by thousands** (10.6.17). He remembers Kṛpa's word. He recites who must never be struck: he knows it by heart. And he asks the god for help against the guard. **He does not know that they are one.** The camera does: it stands at the being's height. Then an altar of gold, fire without wood, drums in the dark, a great crowd in white. He sits down in the light with raised arms.
- **Lines:**
  - Aśvatthāman: "Against cows, brāhmaṇas, kings, women … **the sleeping, the frightened**, those just risen … one shall not lift weapons: so of old the teachers taught" (10.6.21–22, sense); "I do not know it, however I think" (10.6.29, sense);
  - Aśvatthāman: "To that god I go for shelter" (10.7.11; the Hindi of 7.173.33); "This self, born in the family of Aṅgiras, I pour today into the fire" (10.7.54, sense);
  - Mahādeva, as if smiling: "**Nobody else is dearer to me than Kṛṣṇa.** To do him honour, and to know you, I guarded the Pāñcālas. … But they are overcome by Time" (10.7.61–63, sense).
- **SET@170 (8):** the guard. In 2B he walked before Arjuna, his feet above the ground (7.173). Whoever saw S49 knows him; whoever did not, does not need to. No name.
- **HOOK@171:** the pupil of Droṇa recites the rule he is about to break.
- **HOOK@172 (9):** the god says who has guarded them, **and steps out of the gate, into the man.** The gate is free. The dark cloth has slipped from his brow; the jewel shines.
- **Mirror:** Dhṛṣṭadyumna was born from a fire to kill Droṇa (1.155, A19). Out of a fire comes the one who kills him.
- **Voice:** Śiva's boon voice of 2B, not SHV_C.
- **Care:** a man sits in light; nobody burns; not to be imitated: content card. The companions are a crowd with dignity (S49). **Not CE:** a fight of Kṛṣṇa at the gate; a name called at the gate.

**F61 · The camp (2:53–2:58)**
- **See:** almost nothing. **We hear.**
  - **1.** "Softly" (10.8.6). He jumps in where there is no gate. Footsteps. The sound of the owl.
  - **2.** A tent, a lamp, a white bed, garlands. A foot touches a sleeper. A hand goes into hair: **the frame of 2B, `P3C05S112-06`, the other way round.** Two sentences in the dark. The lamp falls over. We stay outside, with women who see a tall shadow go by and put their hands on their mouths.
  - **3.** Eyes that see him and shut (10.8.43).
  - **4.** The door of F55. **Five young men, awake, on their feet, facing us, one shot each:** a bow, a lance, **a wheel lifted high**, a club, arrows. They fight. Then, in the same places, the things on the ground, without them.
  - **5.** One arrow, **between the brows**, a finger from the jewel: Śikhaṇḍin's. No one else hits him in the face that night.
  - **6.** *She* stands in the dust: dark, in red, crested, a noose in her hand, smiling. Everybody has seen her: on other nights, in dreams. "This is that."
  - **7.** Eleven seconds of black dust with names. **Every name we have learnt in three films, once.** "Father!" "Son!"
  - **8.** At the gate two men with torches. Kṛpa's face lit from the side by the fire he has made; before him two joined hands. Cut.
  - **9.** Voices of dying men, who praise a man who will never hear it.
  - **10.** Silence. The crickets of F58.
- **Lines:**
  - Aśvatthāman: "I shall enter the camp and **walk like Time**" (10.8.8, sense);
  - Dhṛṣṭadyumna: "Teacher's son, kill me with a weapon, do not be long" (10.8.19, sense); Aśvatthāman: "For those who kill their teacher there are no worlds" (10.8.20, sense);
  - women: "**A rākṣasa or a man: we do not know him**" (10.8.30, sense);
  - narration: "In dreams, on other nights, the chief fighters had always seen her leading the sleepers, and Drauṇi striking" (10.8.66, sense); "This is that" (10.8.69, sense);
  - voices: "What is this? Who is it? What sound?" (10.8.73, sense); "**One who sleeps, who has laid down his weapon, who joins his hands, whose hair is loose, Pārtha Dhanaṁjaya does not kill**" (10.8.118, sense).
- **HOOK@173**, **HOOK@174**: the hair; the shadow.
- **SET@175 (9):** the five. This is the scene that everyone tells wrongly. **They were not asleep, they were not five boys mistaken for their fathers, nobody cuts off a head.** The wheel is Abhimanyu's (7.47.38–39, `P3C04S75-06`).
- **HOOK@176:** Kālarātri: planted once each in the nights of 2A and 2B [DESIGN; the Captain's decision 4]. No tongue, no skulls: a woman with a rope.
- **QUIET@177:** and then crickets.
- **Kṛpa's list:** the words of F59, "loose hair", "I am yours", stand before him as men (10.8.100–102). No comment, no music.
- **Choreography** of the bare hands and the sword is that of F20: we know how he moves.
- **Care:** 10.8.14–22, 35–62, 71–72, 84ef, 105–114, 126–135: neither shown nor told. No blood in any frame except one line on a blade. No names of Draupadī's sons. No word about Śikhaṇḍin's body. Age rating as for the whole film: the fear is in the ear.
- **Not CE:** a bowstring round the throat (*0030); "Aśvatthāman mistakes the sons"; Draupadī in the camp; the tents burning first.

**F62 · A king between three fires (2:58–3:02)**
- **See:** grey light. He wants to put away the sword, **and his hand does not open** (10.8.136). He looks at it as if it were someone else's. "By good luck! By good luck!" they shout, and clap; then he laughs too. They drive to a man who is still breathing and keeps beasts away with one arm. They wipe his face; now the hand opens. The mace lies beside him like a wife. Aśvatthāman sends messages to the dead, name by name, as one sends greetings. Then he bends to an ear and says the truth: all of it. **Duryodhana opens his eyes.** He thanks. He says who did not do for him what this one did. He blesses. He dies; breath on cold air, and then none. On the road to the city, in the first light, the man who has told us three films stands still, **and the picture itself goes: colours, edges, black.**
- **Lines:**
  - Aśvatthāman: "For Gāndhārī I grieve, and for your father: **as two beggars they will wander over this earth**" (10.9.29, sense; Vidura's sentence, 5.123.19–21: the Hindi of 2A C16);
  - Aśvatthāman: "When you have honoured the teacher, tell him that Dhṛṣṭadyumna has been killed by me today" (10.9.43, sense);
  - Aśvatthāman: "Duryodhana, if you are alive, hear a word sweet to the ear: **seven are left, and we three**: those five brothers, Vāsudeva, and Sātyaki" (10.9.47–48, sense);
  - Duryodhana: "What neither Gaṅgā's son did for me, nor Karṇa, nor your father, that you have done for me today" (10.9.53, sense); "**Svasti. … In heaven we shall meet again**" (10.9.55, sense; the Hindi of 3.236.9, B19);
  - Sañjaya: "When your son had gone to heaven, that divine sight, given by the ṛṣi, was lost to me" (10.9.58, sense).
- **QUIET@178:** a hand.
- **HOOK@179, what is left (count 6):** seven, and three. Recall `P2C08S06-05`, `-07`: Karṇa's dream (5.141.30–39, 2A C19): the same ten people, in white.
- **TURN@180:** he hears that children were killed too. He says nothing about it. The camera waits two seconds longer than is comfortable.
- **HOOK@181:** black. Then, for one shot, without sound: **a man with both arms raised runs into a silent palace** (9.1.14–15). (The scene itself opens film 3B.)
- **From here** another voice tells: Vaiśampāyana. Nobody announces it; the voice is simply another.
- **Not CE:** the heavenly car (*0046–*0048); five heads in a bundle; "you have ended my line too": that he grieves about the children.
- **Care:** 10.9.34–40 is loyalty, not a wish to die: played and shot as such.

### Act XI · What is left: the morning after (3:02–3:22)

**F63 · "This victory has the face of a defeat" (3:02–3:05)**
- **See:** a river in the first sun. From above we count seven people; one washes, two are still asleep. **A man on foot, black with smoke.** He tells it like a driver: what sound it made ("as of a great forest that is cut with axes"). Yudhiṣṭhira falls; Sātyaki catches him. Then he says the sentence on which the whole next film stands. And he thinks of her. "Go, bring her." They walk into what was the camp. **The camera walks backwards before seven faces; it does not turn round.**
- **Lines:**
  - the charioteer: "**I alone am left of that army**, lord of the earth; I got free somehow, soul of dharma, from Kṛtavarman, who was busy" (10.10.6, sense);
  - Yudhiṣṭhira: "Others win by being conquered; we, winning, are conquered" (10.10.10, sense); "**This victory has the face of a defeat; therefore the victory is a defeat**" (10.10.12, sense; one Hindi here and in 12.1.15, 3B); "… like rich merchants who have crossed the sea and sink in a poor river, careless" (10.10.23, sense; "असावधानी", S34).
- **HOOK@182:** he was asleep when they were killed.
- **HOOK@183:** "bring her here" (10.10.26).
- **QUIET@184:** seven faces, light from the front. We never see what they see.
- **Knots:** "nobody got free" (10.8.102) and this man: both stand. The half-line about Drupada as if he lived (10.10.24) is not spoken.

**F64 · "By good luck", three times (3:05–3:08)**
- **See:** a gold car comes out of the low sun. Nakula drives, a woman stands. She walks the last steps herself. She falls; Bhīma holds her. Then she sits down in ash, and **says "by good luck" three times to her husband.** She does not raise her voice. She names Subhadrā's son before her own. She will sit here until it is done. He says the correct words to her. She looks at his bare head: **"I have heard of a jewel."** Then she turns to the one who has never asked for reasons.
- **Lines:**
  - Draupadī: "**By good luck, king, you will enjoy this whole earth today**, now that you have given your own sons to Yama by the law of the kṣatra. By good luck, Pārtha, you are well: you will not remember Subhadrā's son" (10.11.10–11, sense);
  - Draupadī: "I have heard of a jewel on the head of Droṇa's son, born with him. … When I have put it on your head, king, I will live" (10.11.20, sense);
  - Draupadī to Bhīma: "In the greatest trouble you were **an island** for the Pārthas in the town of Vāraṇāvata. … And in Virāṭa's town you pulled me too out of the trouble" (10.11.23–24, sense).
- **HOOK@185:** the murderers cried *diṣṭyā* in the same dawn (10.8.148). The same word, "अहोभाग्य".
- **HOOK@186:** a jewel "on your head". The third crown.
- **HOOK@187:** he is already on the car. **Nakula drives him** (10.11.28). Wheel marks in ash, then in sand, then in wet grass.
- **Care:** her fast (10.11.15) is a vow of law: one sentence, content card and help-line card. **Not CE:** "leave the kingdom … fire, poison, rope" (App. 1).

**F65 · A young man by the sea (3:08–3:11)**
- **See:** Kṛṣṇa says who is in danger now, and tells why. A morning in the years of the forest; wet sand; **a young man who laughs too much** and wants to exchange. "Take what you can lift." He takes the discus with the left hand; it does not move. With both; with every muscle. Kṛṣṇa is friendly the whole time. Then he asks a very simple question: what did you want it for? "To fight with you." Before that a still older picture: Droṇa, who gives his son what he asks, and does not look at him. Then **Kṛṣṇa's own car**: four horses, the Bird on the pole. For the first time in six films the driver drives his own. Two brothers stand beside him, left and right.
- **Lines:**
  - Kṛṣṇa: "Bhīma is dear to you above all your brothers; he is in danger today: **why do you not go to him?**" (10.12.3, sense);
  - Droṇa: "This weapon must not be used by you, above all not on men. … **You will never stand on the road of good men**" (10.12.8–9, sense);
  - Aśvatthāman, by the sea: "Give me too your weapon, the discus" (10.12.15, sense); Kṛṣṇa: "Take what you can lift, or use in battle; without the weapon that you wish to give me" (10.12.19, sense);
  - Kṛṣṇa: "He than whom no other man on earth is dearer to me: **even he never said to me the word that you say**" (10.12.27–28, sense).
- **QUIET@188:** the sea. The only bright morning of the last hour.
- **HOOK@189:** the left hand: in four minutes it plucks a reed.
- **HOOK@190:** Arjuna stands beside him during this sentence, and looks at his own hands.
- **Mirror:** Yudhiṣṭhira once took Kṛṣṇa's reins (`P1C06S15-03`, 2.2). Now Kṛṣṇa drives him.
- **Not CE:** "you cannot even hold it" (*0060).

**F66 · Two suns over a river (3:11–3:14)**
- **See:** a wide, quiet river. An old man teaches; pupils sit round him; among them, with his back to us, **a man in a rag of grass, smeared with butter, grey with dust: the worst man of the world at his morning prayers.** Bhīma, with bow and arrow: "Stand!" He looks round, sees three men on a car, and thinks: this has come. **His left hand pulls a reed out of the bank: the close-up of his father's hand by the well** (`P1C03S25-07` to `-09`). One word. Arjuna gets down from the car. One word. Two suns over one river. And between them two men with white hair and bare hands.
- **Lines:**
  - Aśvatthāman: "**For no Pāṇḍava!**" (10.13.18, *apāṇḍavāya*: that no Pāṇḍava may be left; the short Hindi is fixed in the screenplay);
  - Kṛṣṇa: "Arjuna, Arjuna! The divine weapon that is in your heart, taught by Droṇa: this is the time for it now" (10.14.2, sense);
  - Arjuna: "**Svasti**" (10.14.5): first to the teacher's son, then to himself, then to his brothers; "Let the weapon be stilled by the weapon" (10.14.6, sense);
  - the two old men: "The great car-warriors who have gone before … never in any way used this weapon on men" (10.14.16, sense).
- **HOOK@191 (8):** the reed. Father: to get a ball out of a well for children. Son: this.
- **SET@192 (10):** the two suns. The second and last 10 of the film. The water boils without a sound; birds fall silent; shadows double.
- **HOOK@193:** two old men between the lights, and Arjuna's question: "if I draw mine back, he will burn us all" (10.15.3). (His first word, "svasti", went to the man who has killed his sons.) He ends the gesture in F67 (10.15.5–10).
- **Camera:** no sides. The two lights stand left and right of two thin old men, seen from the river.
- **Not CE:** a chase; weapons that meet; a voice from the sky.

**F67 · A king without a place (3:14–3:18)**
- **See:** Arjuna **takes his back.** It costs him: one black line more on the bow hand. The other cannot. He says why, like a boy before a teacher, and it is the only confession of this night: "from fear of Bhīmasena". Vyāsa explains what happens to a country over which two such weapons meet: twelve years without rain. **For five verses all could still be well** (10.15.19–27): the old man asks for the jewel and for peace. He gives the jewel: "here am I". But the reed will fall. It cannot be in vain. An old man closes his eyes, and says: "Do so." Then Kṛṣṇa, **glad** (10.16.1), tells of a name. And then, not glad, he tells the other where he will live. **He takes the jewel from his own head and lays it on an open hand.** The brow under it is whole. He walks into the reeds; we hear him longer than we see him.
- **Lines:**
  - Arjuna: "What is good here for us and for the worlds, that you two please draw together" (10.15.4, sense);
  - Aśvatthāman: "Wishing to save my breath, I let go this weapon **from fear of Bhīmasena**. … I have done evil here, brahman" (10.15.13–18, sense);
  - Vyāsa: "For twelve years Parjanya does not rain on that kingdom. … The Pāṇḍavas, and you, and the kingdom must always be guarded by us" (10.15.23–25, sense);
  - Aśvatthāman: "**Here is the jewel, here am I.** The reed will fall on the unborn" (10.15.31, sense);
  - Kṛṣṇa: "His name will be Parikṣit" (10.16.3, sense); "That child, born dead, will gain a long life" (10.16.8, sense); "**Three thousand years you will walk this earth, and nowhere, at no time, find talk with anyone**" (10.16.10, sense);
  - Aśvatthāman: "With you, brahman, I shall stay among men" (10.16.18, sense).
- **QUIET@194:** he takes the light back.
- **HOOK@195:** "no fear at all from weapon, sickness or hunger" (10.15.29), says the man who has just said "from fear".
- **TURN@196: the sixth open door**, and the only one through which half a step is made. Then a reed on sand, dark at one end.
- **HOOK@197:** a king without a place. The CE does not show him again.
- **Knots:** Vyāsa's "do so" has no reason in the CE; "no place among men" and "I shall stay among men": both stand, one after the other. In 3B the mothers will quote the promise as "I shall bring him to life" (14.65.17; 14.66.11): here he says "will gain a long life" and no more.
- **Care:** the weapon's way is never shown, no woman in the shot; content card. 10.16.12 is spoken without any make-up.
- **Not CE:** a jewel cut out by force, a wound that never closes, "until the end of the Kali age", "spare one" (*0067), "I shall make him live" (*0070).

**F68 · The jewel; a deer among the stars (3:18–3:22)**
- **See:** she sits where she sat. They stand round her. Bhīma lays something on the ash before her and quotes a sentence of hers, and does not notice what he quotes: "I have no sons" (3.13.112). She notices. She looks at the jewel for a long time. **She gives it away.** The king puts it on his head; it is morning; a mountain with the moon on it. The only coronation of this film: in ash, without a drum, by a mother. **Then she gets up.** The king asks Kṛṣṇa what everybody in the cinema asks: how could one man do this? Kṛṣṇa says "surely", and a name; and his face adds nothing. The sky above them, by day, for one shot: **a deer of stars, and behind it an archer** (10.18.13–14).
- **Lines:**
  - Bhīma: "This jewel is yours, good one. … Get up, let go your grief" (10.16.26, sense); "'I have no husbands, no sons, and no brothers, and not you either, Govinda'" (10.16.28, sense; **the Hindi of 3.13.112**, 1B B05); "The debt of the enmity is paid" (10.16.31, sense);
  - Draupadī: "**I have only come to the end of a debt. The teacher's son is my teacher. Let the king tie this jewel on his head**" (10.16.33, sense);
  - Yudhiṣṭhira: "How, Kṛṣṇa, were all my sons killed by Drauṇi?" (10.17.2, sense); Kṛṣṇa: "Surely Drauṇi went for shelter to the god of gods … therefore one man killed many" (10.17.6, sense);
  - Kṛṣṇa: "You should not keep it in your mind: for it was not done by Drauṇi. It was the grace of Mahādeva. **Do the work that comes next**" (10.18.26, sense).
- **HOOK@198:** the sentence of thirteen years ago has come true, word for word, except for one word.
- **HOOK@199:** what will she do with it?
- **QUIET@200:** she stands up (10.16.36). The last sleeper of the film's thread is awake.
- **END@202 (3:22):** the last words of the parva are the last words of the film. Behind the king, far away on the road, very small, the first women come (film 3B). Black.
- **The title card** "शेष" may stand here a second time, instead of at the start [the Captain's decision with no. 1].
- **Why she says it:** *debt* is Kṛṣṇa's own word about her (5.58.21, 2A). She closes the account that he opened.
- **Care:** 10.16.30cd is not spoken: the truth about it is said in 3B (11.14.14–18).
- **Not CE:** Draupadī forgiving Aśvatthāman bound before her; Aśvatthāman led in ropes; a speech on Kṛpī as a mother. (These belong to the Purāṇa.)

## 5. Character introduction plan

These are the faces new in 3A, or seen here for the first time at full size. Those carded in an earlier film keep their card. The marker is a CE detail (or, where marked, a [DESIGN] sign from the registers) that makes the face easy to find again.

| Character | First on screen | Introducing deed | Name card | Marker |
|---|---|---|---|---|
| Aśvatthāman | (carded in 1A); at full size F03 · KA-01-13 | Is the first to speak, and proposes another man | — | The jewel on his brow; from F07 on a dark cloth over it [DESIGN] |
| The king of the Pāṇḍyas | F07 · KA-02-07 | Throws a lance bright as the sun | पांड्यराज · मलयध्वज | Sandal and aloe on the banner (8.15.32); at the end a riderless elephant (8.15.35) |
| Satyasena of the Trigartas | F08 · KA-02-15 | Wounds Kṛṣṇa's arm | none: "a Trigarta" | An iron lance with a golden shaft (8.19.12) |
| Śalya | (carded in 2A); at full size F10 · KA-03-08 | Is insulted, gets up and goes | शल्य · मद्रराज | Three folds between the brows (8.23.19) |
| Rāma, Bhṛgu's son (memory) | (carded in 1A); F14 · KA-04-11 | Sleeps in a pupil's lap | — | An axe beside him |
| The brāhmaṇa with the calf (memory) | F14 · KA-04-13 | Says one sentence | none | A small bell in his fist [DESIGN] |
| Suṣeṇa, Karṇa's son | F15 (guards a wheel) · F28 · KA-07-10 | Falls on the seventeenth day | सुषेण · कर्ण-पुत्र | His father's ears [DESIGN: whole, bare] |
| Vṛṣasena | (carded in 2B); F31 · KA-08-07 | A tree in flower that falls | — | The golden peacock on his banner |
| Viśoka, Bhīma's driver | (seen in 2A, 2B); F28 · KA-07-12 | Counts arrows in a storm | विशोक · भीम का सारथि | A tally of knots on a cord [DESIGN] |
| Draupadī's five sons | (captioned in 2A, 2B); F19, F28, F30, F31, F43, F50, F55 | Are young | one caption for all five, in F19 only | Each has one thing: bow, lance, wheel, club, arrows (10.8.47–57) |
| Kālarātri | one silent shot each in the nights of 2A and 2B (if the Captain agrees); F61 · SP-01-25 | Smiles, a rope in her hand | none | Dark, in red, crested, a noose (10.8.64–65) |
| The hunters | F47 · SH-02-21 | Hear a voice under water | none | Loads of meat (9.29.22–24) |
| Balarāma | (carded in 1A); F50 · SH-03-01 | Comes back from a river | — | White skin, dark-blue cloth, white streaks in the hair |
| The guard at the gate | (E57 of 2B, S49); F60 · SP-01-16 | Does not move | none | A thousand eyes; Hṛṣīkeśas in his rays (10.6.7–9) |
| Dhṛṣṭadyumna's driver | F63 · SP-02-01 | Is the one who came out | none: the CE gives no name | Black with smoke [DESIGN] |

Rules:
- Name cards appear in Devanagari, with one CE epithet and nothing else.
- A character seen only once (MENTION) gets a caption, not a card.
- Of Karṇa's sons only Suṣeṇa and Vṛṣasena are named. The son who falls in F15 is "a son"; so is the one of day eighteen (F41).
- Of the brothers only Duḥśāsana is named. No number is spoken.
- **In the night nobody is named by a caption.** The voices name each other.
- The five sons have their five names in one caption in F19. Nobody calls them by name, by day or by night: the film adds no lines. The audience knows them by their five things, and by them it recognises them in F61.

## 6. Told tales: mirrors in the film, full stories in the series

In the film a told tale appears only at the moment the CE tells it. Two styles are used:
- **inlay** (`STY_INLAY`) for tales about other people;
- **memory** (live action, memory grade) for what a person tells of their own life.

| Mirror in the film | Where | Length |
|---|---|---|
| "Who will drive?": horses that go down on their knees | F10 | 10–15 s |
| The crow over the sea | F13 | 70–80 s |
| A head in a lap; a bell in the grass (**memory**) | F14 | 60 s |
| A blind beast at the water; a man who spoke the truth (shadows of three pairs of hands) | F24 | 80 s |
| What the river has seen: a dead star, a girl who grew old waiting, a king who ploughed | F50 | 40 s |
| Droṇa gives and does not look; the discus on wet sand (**memory**) | F65 | 100 s |
| Under Duryodhana's list, one shot for each deed (finished shots of 2A and 2B) | F54 | 40 s |
| A deer of stars, an archer behind it | F68 | 8 s |

### Series table (checked by the script)

These cards are not in the theatrical cut, or appear there only as a mirror. The episode numbers carry on from 2B (S44–S49).

| Ep | Episode | Cards |
|---|---|---|
| S50 | Three cities, one arrow: "Who will drive?", and how Rāma got his weapons (8.24) | KA-03-10..KA-03-14 |
| S51 | A hundred flights and one: the crow and the swan (8.28) | KA-04-08, KA-04-09 |
| S52 | The hunter who went to heaven, the truthful man who did not (8.49.30–56) | KA-06-13, KA-06-14 |
| S53 | The Moon, who loved one wife (9.34) | SH-03-02 |
| S54 | Trita in the well (9.35) | SH-03-03 |
| S55 | The river that turns round: seven Sarasvatīs, and the man who bled leaves (9.36–37) | SH-03-04..SH-03-06 |
| S56 | The skull on the leg; a king who became a brāhmaṇa (9.38–39) | SH-03-07..SH-03-09 |
| S57 | The kingdom in the fire (9.40) | SH-03-10, SH-03-11 |
| S58 | A river between two angry men; Namuci's head (9.41–42) | SH-03-12..SH-03-14 |
| S59 | Skanda: "To whom will the child go first?" (9.43) | SH-03-15, SH-03-16 |
| S60 | The Mothers; the spear and the mountain (9.44–45) | SH-03-17, SH-03-18 |
| S61 | Water, fire, gold; a pot of jujubes; twelve years like one day (9.46–48) | SH-03-19..SH-03-22 |
| S62 | The silent guest and the weeping plants (9.49) | SH-03-23 |
| S63 | The child who taught the old men (9.50) | SH-03-24 |
| S64 | One night; the ploughing king; upstream (9.51–53) | SH-03-25..SH-03-27 |
| S65 | The one under the water; the forgotten share (10.17–18) | SP-03-02, SP-03-03 |

- The CE decides the length: S59 and S60 will be long, S53, S54 and S57 short.
- **S53–S64 are one river journey** with one traveller (Balarāma), one storyteller (Vaiśampāyana) and one motto, Arundhatī's twelve years that were like one day (9.47.36–37). They can be watched alone; together they are a film of their own.
- S50, S51 and S52 come out **after** the film: they enlarge its three mirrors.
- S58 (Namuci: a word, a promise with a gap in it, a head that rolls after a friend and calls "killer of a friend!") is best released the week before the film. It prepares F23–F25 (a vow with a gap in it) and F52, and tells nothing of them.
- S65 comes last. Its end is the end of the film (10.18.26) and the beginning of 3B.

### Deferred table (checked by the script)

| Row | Cards | Goes to |
|---|---|---|
| D01 | SH-01-02..SH-01-05 | 3B: opening |

Why: Sañjaya comes home after everything (9.1–9.2, the forenoon after day eighteen) and the blind king falls again. The CE tells it at the head of Parva 9, before the events. In the film the same scene stands where it happened in time: one silent shot at the end of F62, and the whole scene as the first of film 3B. Nothing is lost, and the end of Karṇa's part is not told twice.

## 7. CE knots: decisions to lock before the screenplay

| Where | The knot | Proposed staging |
|---|---|---|
| F02 · KA-01-02 | Karṇa's death is told first (8.1.16–27), then the two days | As the CE has it. The film never asks *whether* |
| F04 · KA-01-07 | Yudhāmanyu and Uttamaujas stand in the list of the dead (8.4.75), guard Arjuna's wheels all through this parva, and fall in 10.8 | They are not named in the list |
| F09 · KA-03-05 | Indra's bow Vijaya is Karṇa's here (8.22.36), Rukmin's at 5.155.5, 10 | Karṇa says the name; nobody compares |
| F10, S50 · KA-03-10 | Whose city was of gold: 8.24.18 and 7.173.53 differ | S49 used the one, S50 uses the other; a caption in S50 says so |
| F14 · KA-04-11, 04-13 | Both curses are told again, a little differently, by Nārada (12.2–12.3) | Here Karṇa's own mouth; Nārada's words in 3B. No insect is shown in either |
| F15, F28, F33, F41 · KA-04-18, 07-10, SH-01-14 | Suṣeṇa and Satyasena fall on day seventeen (8.32.49–50; 8.53.10–11), and again (8.60.4–6; 9.9) | Suṣeṇa falls once (F28). The others are "a son of Karṇa" |
| F16 · KA-05-01 | "The Pāṇḍya" fights (8.33.21) after his death (8.15.41–43) | Not named |
| F16 · KA-05-02 | Why does Karṇa let the king go? The CE gives here only his mocking words; the reason is in 5.144.20–22 and, for Nakula, in 8.17.94 | Five seconds without a reason |
| F19 · KA-05-12 | *nāga* on Duryodhana's banner (8.40.36): elephant or snake | The jewelled elephant of 2A |
| F21 · KA-06-04 | Karṇa's Bhārgava weapon works on the same noon (8.45), though Rāma's curse says it will fail him | It fails in "the hour for it" (8.29.6): F35. Nobody explains |
| F22 · KA-06-08 | "Bring her by force" is remembered as Karṇa's word; in 2.59–60 Duryodhana gives that order | The king speaks as he remembers; we have seen it otherwise. No correction |
| F27 · KA-07-07 | Abhimanyu fell to six (8.51.67), or to five and the man of tricks (8.51.76) | Kṛṣṇa speaks no number here |
| F30 · KA-08-01 | Bhīma's vow is for all the brothers; Arjuna kills ten (8.58) | Seen, not counted, not discussed |
| F38 · SH-01-10 | Aśvatthāman stands "with his head covered" (9.5.8); no reason given | The dark cloth since F07 [DESIGN] |
| F41 · SH-01-15 | Bhīma's mace: eight edges here (9.10.50), six at 5.50.24, 28 and 7.109.10 | The same prop as always; nobody counts |
| F42 · SH-01-20 | Who guards the king's wheels: two answers in one speech (9.15.19–24) | Four riders; no assignment is spoken |
| F44 · SH-02-07 | Sañjaya sees everything by Vyāsa's gift (6.2.9–13), and is a prisoner on the field (9.24.51; 9.28.35–40) | Both. Vyāsa's own hand joins them |
| F46 · SH-02-10 | A Sudarśana falls here (9.26), and at 7.102.99 | Not named: "the brothers who are left" |
| F51–F57 · SH-02-19 | The duel in the afternoon (9.56.34; 9.1.12); the women on the road and Yuyutsu at sunset (9.28) | By light: duel, road and ash, palace |
| F47, F58 · SH-02-22 | A banyan (9.29.63); a banyan with a thousand branches (10.1.21) | Perhaps the same tree. Nobody says so |
| F49 · SH-02-31 | "Bhīṣma lies killed" (9.32.40); he lives until 13.154 | "Lies", without the second word |
| F50 · SH-03-01, 02-32 | Balarāma left "under Puṣya" (9.33.5) or "under Maitra" (9.34.12) | No star is named |
| F52 · SH-04-08 | On which side the mace falls: the CE speaks of "thighs", and Arjuna strikes his own thigh, without saying which | Never "left" |
| F55 · SH-04-22 | The white horses burn; later he is again "the man with white horses" (10.12.25; 14.72) | New white horses in 3B; no word |
| F56, F57 · SH-04-28 | **The hardest of the war.** Kṛṣṇa knows what Aśvatthāman has in mind (9.62.66–72), goes back and tells them (9.62.73). Nobody warns the camp | Shown as it stands: a face turned to a dark camp. No excuse, no accusation |
| F59, F35 · SP-01-14 | "Karṇa, when the wheel had fallen" (10.5.18); in 8.67.8–11 he fights on, one hand on the bow | Two mouths, one picture (F35) |
| F60, F68 · SP-01-19, 03-04 | Why they had to die: Time (10.7.63), "from fear of them" (10.8.146), carelessness (10.10.16–23), Mahādeva's grace (10.18.26) | Each is said once, by the one who says it |
| F61 · SP-01-23 | The fifth son is Śrutakīrti (10.8) or Śrutasena (1.57; 1.90; 1.213) | No name in the night. By day "श्रुतसेन", as in 1B–2B |
| F61, F63 · SP-01-27, 02-01 | "Nobody got free of the two" (10.8.102); the driver did (10.10.6) | Both, in this order |
| F63 · SP-02-04 | "Her father, the old king" as if he lived (10.10.24); he fell in 7.161 | The half-line is not spoken |
| F67 · SP-02-19 | Vyāsa agrees to the way of the weapon (10.15.32), without a reason | An old man closes his eyes |
| F67 · SP-02-20 | The promise: "will gain a long life" (10.16.8); quoted later as "I shall bring him to life" (14.65.17; 14.66.11) | Here the first. In 3B the mothers quote as mothers quote |
| F67 · SP-02-21 | "No place among men" (10.16.11); "among men, with you" (10.16.18) | One after the other |
| F68 · SP-02-22 | Bhīma quotes 3.13.112, "once you said to the slayer of Madhu" | The Hindi of B05, word for word |
| F68 · SP-03-01 | Kṛṣṇa says "surely" (10.17.6); at the gate Hṛṣīkeśas stood by thousands (10.6.9, 17) | "निश्चय ही", and a face that adds nothing |

## 8. Deliberately not shown (for the QR verification video)

| Popular version | What the CE says | Card |
|---|---|---|
| **Karṇa is shot unarmed, with his back turned, both arms round the wheel** | App. I no. 42. He fights on, weapon against weapon, and between two of them tries again to free the car (8.67.8–11). Then the banner falls, and then he (8.67.12–24) | KA-09-09 |
| **Kṛṣṇa throws the lac house and Abhimanyu's death at him** | *1142–*1146. Four charges, all four from the dice hall (8.67.1–5) | KA-09-08 |
| Karṇa bends his head in shame | *1148. The CE says nothing of the kind; he goes on fighting (8.67.8) | KA-09-08 |
| The *left* wheel; he lifts the earth four fingers high | *1122–*1124; *1130. "The wheel" | KA-09-05, KA-09-09 |
| A light that goes from Karṇa into the sun | *1162. A light goes up to the sky (8.67.27); the sun touches him and goes to bathe (8.68.38) | KA-09-11, KA-09-13 |
| Karṇa dies at sunset | In the afternoon (8.67.33) | KA-09-11 |
| Karṇa on his last day gives away gold teeth to a begging Kṛṣṇa | A folk tale: nowhere in the CE | KA-09-14 |
| The snake speaks to Karṇa and is refused | The snake comes back by itself, says to the other car who it is (8.66.20–21), and is cut by Arjuna (8.66.24) | KA-09-01 |
| The Sun and Indra quarrel about their sons | Indra asks for a draw (8.63.48–49) | KA-08-12 |
| Karṇa spares the king "remembering Kuntī's word" | *0449, *0451. A hand and a laugh (8.33.36–40) | KA-05-02 |
| Bhīma wants to cut out Karṇa's tongue | App. I no. 11 | KA-05-05 |
| Bhīma tears off an arm; Draupadī washes her hair in blood | Neither is in the CE. What Bhīma does (8.61) is kept from the eye; what he did not do, he says himself (11.14.14–18, 3B) | KA-08-05 |
| "He is not yours to kill" | *0179 | KA-03-01 |
| Draupadī's vow of the unbound hair | "On the bare ground" (9.4.18) | SH-01-07 |
| **Śakuni limps, throws dice of his father's bones, and takes revenge for a prison** | Nowhere in the CE. He weeps, and remembers Vidura (9.27.31–32) | SH-02-11 |
| Gāndhārī opens her eyes and makes her son's body iron, except the thighs | Nowhere in the CE. His upper body is of vajra by Maheśvara, the lower of flowers by the Goddess (3.240.6–8; S46) | SH-04-08 |
| **Kṛṣṇa slaps his thigh** | Arjuna does it (9.57.18). Kṛṣṇa has only said what he thinks (9.57.3–17) | SH-04-08 |
| Balarāma names the ground | *0313. Duryodhana names it himself (9.54.4–6, 12) | SH-04-01 |
| A hidden sun in Duryodhana's list | *0364 | SH-04-17 |
| Aśvatthāman promises the Pāṇḍavas' heads | *0401. "All the Pāñcālas" (9.64.33–37) | SH-04-32 |
| "By any means an enemy is to be killed" | *0005. He is ashamed (10.1.55) | SP-01-05 |
| Dhṛṣṭadyumna is choked with a bowstring | *0030, *0033 | SP-01-21 |
| **Five sleeping boys are taken for their fathers; five heads are carried to Duryodhana, who grieves** | They are awake and fight (10.8.44–58). "The five live" (10.9.47–48). Duryodhana thanks him (10.9.53) | SP-01-23, SP-01-36 |
| Kālarātri with tongue and skulls | Dark, her mouth and eyes red, in a red garland and red cloth, crested, alone, a noose in her hand, smiling (10.8.64–65) | SP-01-25 |
| A heavenly car comes for Duryodhana | *0046–*0048. He is silent and gives up his breath (10.9.55–56) | SP-01-37 |
| Draupadī is in the camp that night | She is at Upaplavya (10.11.5) | SP-02-05 |
| Aśvatthāman is bound, led before Draupadī, and forgiven | Not in the CE: he gives the jewel himself and goes (10.16.19) | SP-02-21 |
| The jewel is cut out; a wound that never closes; "until the end of the Kali age" | He gives it (10.16.19); "three thousand years" (10.16.10) | SP-02-21 |
| "Spare one"; "I shall make him live" | *0067; *0070 | SP-02-20 |
| "You cannot even hold it" | *0060 | SP-02-10 |

## 9. If a shorter cut is needed (to 3h06)

These trims keep every MAIN card: a cut card becomes a line or a caption, and stays placed. Total: −16 min. Run the checker after any trim; the beat rules must still hold. Ten of the sixteen are before the interval, which moves to 49%.

| Trim | Saves |
|---|---|
| F02: the king's lament to its last third | 1 min |
| F07: the king of the south as one lance; Yuyutsu and Ulūka as a glance | 1 min |
| F08: Kṛpa and Śikhaṇḍin as one shot; the goad and the wheels stay | 1 min |
| F11: the car's inventory goes; the horses' knees stay | 1 min |
| F15: the pairs as one line | 1 min |
| F17: the brothers who run at Bhīma as one shot | 1 min |
| F20: the bare hands stay, the exchange of weapons goes | 1 min |
| F22: the king's questions to four | 1 min |
| F28: the counting of arrows to half | 1 min |
| F32: gods and beings who take sides as one shot | 1 min |
| F42: the four riders and the first bouts as one shot | 1 min |
| F45: Ulūka as one shot | 1 min |
| F49: the choice of weapon to one exchange | 1 min |
| F54: his list to four crimes | 1 min |
| F56: the drive to Hāstinapura and back as two shots | 1 min |
| F64: Bhīma's three rescues to one | 1 min |

**Never trim:**
- the cold open with the four sleepless men;
- the bow round Nakula's neck, the hand on the king's shoulder;
- "Who will drive?"; the crow; the two curses;
- any minute of F23–F26;
- the sweating hand and the hand that does not sweat;
- the men of the hall; "shame on war";
- any minute of F34–F37;
- "It is too late for peace";
- the eyes that open;
- the narrator who is taken; Śakuni's tears;
- the man under the water, and his offer of the earth;
- the sign; the blow he did not strike;
- the car of ash; the weeping; the jar;
- any minute of F58–F68.

## 10. Beat map

The minute-by-minute map with intensities, beats and the continuity checklist is written by the checker to `generated/BEAT_MAP_3A.md`, the chart to `generated/INTENSITY_3A.svg`.
