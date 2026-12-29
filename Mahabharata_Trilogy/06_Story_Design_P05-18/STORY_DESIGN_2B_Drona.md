# Film 2B · निमित्त (Droṇa)

**Story Design Document · v1 · 28 Dec 2026.** This is the design of the fourth theatrical film, sequence by sequence, built only from the scene spine `01_Research/07_Scene_Spine_P05-18/SCENE_SPINE_P07_Drona.md` (BORI CE). The screenplay comes next and will follow this document.

- **Title:** "निमित्त" is a **working title**. It is the CE's own word for this film: "be only the occasion" (6.33.33) is said on the first morning of the war, "we are only the occasion here, driver" (7.94.2) in the middle of this film, and in the last scene Arjuna sees who really did it (7.173.4–8). Other choices: "सत्य का कवच" (7.167.35) and "चक्रव्यूह" (7.33.12). The Captain decides.
- **Running time:** 3h22 (202 min), with the interval at 1:31. The locked plan says about 3h10 (`00_PLAN_P05-18_FILMS.md`). Section 9 has a trim list down to 3h06.
- **How it is checked:** `python3 -I tools/check_story.py` reads the three tables in this file (sequences, series, deferred), then checks three things:
  - every card of the Droṇa spine is placed;
  - the minutes add up;
  - the beat rules hold.
- **What the check writes:** the minute-by-minute map `generated/BEAT_MAP_2B.md` and the chart `generated/INTENSITY_2B.svg`.
- **Cards:** every scene names its spine card IDs. Only the "Lines (CE)" of those cards may be spoken. Anything written to join scenes is [सेतु]/[BRIDGE]: it adds no event, no result and no fact.
- **Sequence IDs:** `E01`–`E57` (1A = A, 1B = B, 2A = C; the letter D is kept for the rows of the deferred table). Series episodes run on from S44.

![2B beat/drop map](generated/INTENSITY_2B.svg)

---

## Captain ke liye: ek nazar mein

**Kahani ek line mein:** ek boodha guru vachan deta hai ki Yudhiṣṭhira ko zinda pakdega, aur usmein ek chhed chhod deta hai. Us chhed ko bharne mein paanch din lagte hain, chaar bete jaate hain, aur aakhir mein sach bolne wala aadmi ek aadha jhooth bolta hai.

**Doosra hissa ek hi lamba din hai.** Chaudahvein din ki subah se pandrahvein din ki shaam tak yudh rukta nahi: din, raat, phir din, aur koi kapde nahi badalta. Interval ke baad ki film usi ek din-raat ki hai.

**Film ka dhaaga: "dharti ko chhoona".** Yeh jod hamara hai, par har beat CE ka hai:
1. Yudhiṣṭhira ka rath dharti se **chaar ungal oopar** chalta hai. **Film isi pahiye se khulti hai**: na aawaaz, na nishaan. Koi iske baare mein kuch nahi kehta.
2. Abhimanyu dharti se rath ka pahiya uthata hai (7.47).
3. Arjuna sab sunkar zameen par gir padta hai (7.51.16), phir uthkar kasam khaata hai. **INTERVAL.**
4. Arjuna dharti ko baan se maarta hai, aur paani nikalta hai (7.74.56).
5. Jayadratha ka sir **zameen ko nahi chhoona chahiye** (7.121.27). Woh pita ki god mein girta hai.
6. Duryodhana: "dharti phati kyun nahi mere liye?" (7.125.17).
7. "…maara gaya. Haathi." Aur **pehli baar Yudhiṣṭhira ke ghode zameen chhoote hain** (7.164.107). Pehli baar uske pahiye ki aawaaz.
8. Ek lakh log rath-haathi-ghode se **zameen par utar aate hain** aur hathiyar rakh dete hain (7.170.39, 59).
9. Aakhiri scene: Arjuna kehta hai, mere aage ek aadmi chal raha tha, aag jaisa, **jiske pair zameen ko nahi chhoote** (7.173.4–6).

Yaani film ek pahiye se shuru hoti hai jo oopar tha aur neeche aa gaya, aur ek insaan par khatm hoti hai jo oopar hi hai.

**Doosra dhaaga: pita aur bete.** Chaar badi maut, chaar pita: Arjuna aur Abhimanyu; Vṛddhakṣatra aur Jayadratha; Bhīma aur Ghaṭotkaca; Droṇa aur Aśvatthāman. Kṛṣṇa Ghaṭotkaca ko bhejte waqt kehte hain "isi din ke liye log beta chaahte hain" (7.148.48). Agle din wahi baat Aśvatthāman kehta hai (7.166.30). Dono jagah ek hi Hindi hogi.

**Dhaancha:**

| Hissa | Samay | Kya hota hai | Oonchai |
|---|---|---|---|
| Shuruaat | 0:00–0:03 | Chaar ungal hawa; "Karṇa! Karṇa!"; title | |
| Ank 1: Zinda pakdo (din 11) | 0:03–0:20 | Karṇa hathiyar pehenta hai; Droṇa senapati; vachan mein chhed; "raja pakde gaye!" | 8 |
| Ank 2: Bulaya jaaun to lautta nahi (din 12) | 0:20–0:44 | Aag ke saamne kasam; "**Pārtha, kahan ho? Zinda ho?**"; ankush jo **maala ban jaata hai** | 8 |
| Ank 3: Pahiya (din 13) | 0:44–1:19 | **Abhimanyu** | 10 |
| Ank 4: Kasam | 1:19–1:31 | Chhaavni jo khush hoke milti nahi; Arjuna khud samajh jaata hai; kasam | 9 |
| **INTERVAL (1:31)** | | **"Kal main Jayadratha ko maarunga"**, aur do shankh | 9 |
| Ank 5: Koi nahi soya | 1:31–1:48 | Subhadrā; hari ghaas ka bistar; Kṛṣṇa ka raaz; **sapna** | 7 |
| Ank 6: Ek raasta, teen aadmi (din 14) | 1:48–2:30 | Guru se "aashirvaad dijiye"; **baanon ka ghar**; Sātyaki; Bhīma; Karṇa ke dhanush ki nok; **suraj chhupta nahi** | 9 |
| Ank 7: Ek raat, paanch roshni | 2:30–2:52 | Andhera, **deepak**, Ghaṭotkaca aur **shakti**, **Kṛṣṇa naachte hain**, **neend**, chaand | 10 |
| Ank 8: Sach ka kavach (din 15) | 2:52–3:10 | Guru-shishya aakhiri baar, muskura kar; do bachpan ke dost; "haathi"; **Droṇa** | 10 |
| Ank 9: Jo aage chalta hai | 3:10–3:22 | "Param dharm jaanna kathin hai"; **sab hathiyar rakh do**; "yeh sab jhooth hai!"; **aage chalne wala** | 9 |

**Bore na ho, iske liye jaanche gaye niyam** (script khud jaanchta hai):
- Har 12 minute ke andar ek hook. Asal mein sabse lamba faasla 4 minute hai.
- Har bade action ke baad 8 minute ke andar ek shaant pal.
- Interval 45% par: pehla hissa chhota aur tez, kyunki doosre hisse mein poora ek din-raat hai.
- Aakhiri 30 minute mein film ki sabse oonchi teevrata aati hai.
- **Har hisse ki ek hi yaad:** din 11 sone mein atki talwaar · din 12 maala · din 13 pahiya · din 14 subah: baanon ka ghar · dopahar: dhanush ki nok · shaam: god mein sir · raat: deepak, shakti, neend · din 15: ek aadha vaakya. Das ladaaiyan nahi, das alag tasveerein.

**CE jo sabko chaunka dega** (popular kahani se alag, aur behtar):
1. **Kṛṣṇa suraj ko nahi chhupate.** Asli laal suraj doob raha hai, aur sab use dekh rahe hain (7.120.43; 7.121).
2. **"Naro vā kuñjaro vā" CE mein hai hi nahi**, na shankh. Sirf ek shabd: *avyaktam*, "aspasht" (7.164.106).
3. **Talwaar se pehle Droṇa ja chuke hain** (7.165.39–47); Arjuna haath uthaaye daud raha hai: "Acharya ko zinda laao!"
4. **Poori sena, dono taraf, ek saath so jaati hai**, kyunki Arjuna ne dushman ke liye bhi neend maangi (7.159.23–34).
5. **Duryodhana aur Sātyaki bachpan ke dost hain** (7.164.18–33). Yeh scene shaayad hi kisi ne dekha ho.

**Lambaai:** 3h22, 2A jitni hi. Plan mein maine "lagbhag 3:10" likha tha; Parva 7 mein 8,152 verses hain aur chaudahvan din akela aadhi film hai. Chhota chahiye to section 9 mein 16 minute ki kataut hai (3h06 tak), ek bhi MAIN scene khoye bina.

**Captain ke faisle (jaldi nahi, screenplay ke saath-saath):**
1. Naam: निमित्त, सत्य का कवच, ya चक्रव्यूह. (Meri salaah: निमित्त.)
2. Lambaai: 3h22 ya 3h06.
3. Aage chalne wala: teen jagah kinaare par ek jhilmil, bina kisi ke kahe (E30 mein do baar, E40 mein ek baar), aur aakhiri scene mein wahi teen shot phir se. (Meri salaah: haan; ishaara itna halka ki pehli baar koi na pakde.)
4. Kṛṣṇa ka naach (E47) bina sangeet ke, bina safaai ke? (Meri salaah: haan; CE ne bhi nahi chhupaya.)
5. Yudhiṣṭhira ka pahiya bina aawaaz ke, poori film; koi baat na kare. (Meri salaah: haan.)

---

## 1. The central story

**Whose film:** Droṇa's, seen by Arjuna. An old teacher stands between two houses of pupils. He gives a promise honest to the letter, and spends five days paying for the gap in it. Round him stand the men who trust him too much (Duryodhana), who love him too much (Arjuna), and the one man on earth whom he trusts (Yudhiṣṭhira).

**The question the audience carries.** In the first half: *Who will come in behind him?* (nobody). After the interval: *Will the sun wait?* (it does not, and nobody hides it). In the last hour: *What is still allowed?* The killer himself gives the answer: "The highest dharma is hard to know; and adharma, very hard to know" (7.169.39, sense).

**The thread: touching the earth.** Each row is a CE event; the joining is ours.

| # | The ground | Verse | Card |
|---|---|---|---|
| 1 | Yudhiṣṭhira's car stands four fingers above the earth (told only when it ends) | 7.164.107 | plant from DR-01-10 on |
| 2 | A boy without a car lifts a wheel | 7.47.38–40 | DR-05-08 |
| 3 | Arjuna falls to the earth when he hears it | 7.51 | DR-06-03 |
| 4 | Arjuna strikes the earth, and there is a lake | 7.74.56 | DR-10-03 |
| 5 | "If you drop his head on the ground, your head too will burst in a hundred" | 7.121.27 | DR-18-05 |
| 6 | "How did the earth not give me a cleft?" | 7.125.17 | DR-19-06 |
| 7 | "Killed. An elephant": his horses touch the ground | 7.164.106–107 | DR-26-12 |
| 8 | A whole army gets down and lays its weapons on the earth | 7.170.39, 59 | DR-28-08 |
| 9 | "He does not touch the ground with his feet" | 7.173.6 | DR-29-06 |

**The second thread: fathers and sons.** Four great deaths, four fathers, and one sentence said twice:

| Son | Father | What the father does | Verse |
|---|---|---|---|
| Lakṣmaṇa | Duryodhana | "Kill him!": this grief kills the next boy | 7.45.18 |
| Abhimanyu | Arjuna | an oath with a day in it | 7.51.20, 37 |
| Jayadratha | Vṛddhakṣatra | made a curse out of love, and it falls in his lap | 7.121.21–39 |
| Añjanaparvan; then Ghaṭotkaca | Ghaṭotkaca; then Bhīma | he fights on; he fights on | 7.131; 7.154 |
| Aśvatthāman (alive) | Droṇa | dies of a lie about him | 7.164–165 |

"For this men wish for sons": Kṛṣṇa to Ghaṭotkaca (7.148.48); Aśvatthāman of himself (7.166.30). The same Hindi.

**The third thread: words kept to the letter.** Nobody in this film simply lies until the fifteenth day; everybody keeps a word, and the word kills.

| Who | The word | What it does | Verse |
|---|---|---|---|
| Droṇa | "alive, if Arjuna does not guard him" | takes Arjuna away for two days | 7.11.20 |
| Arjuna | "Called, I will not turn back" (= Yudhiṣṭhira at the dice, 2.53.13) | leaves the camp without him | 7.16.39 |
| Droṇa | "today I shall bring down one of their best" | Abhimanyu | 7.32.12 |
| Yudhiṣṭhira and Bhīma | "by the road you go we shall follow you" | they cannot | 7.34.20, 22 |
| Arjuna | "tomorrow I shall kill Jayadratha" | a day against the sun | 7.51.20 |
| Sātyaki | "You are a pledge, left with me" | the pledge himself sends his keeper away | 7.86.21 |
| Bhīma | Duḥśāsana is mine | Sātyaki lowers his bow, twice | 7.99.26; 7.122.68–69 |
| Karṇa | four of Kuntī's sons will live | he touches two of them with the tip of his bow | 7.114.67–68; 7.142.15–17 |
| Kṛṣṇa | "I will not fight, I will hold the horses" (as Arjuna repeats it) | he stands up into a weapon; his own armed car carries another man | 7.28.17–19; 7.122.42–46 |
| Yudhiṣṭhira | the man who does not speak falsely | "…killed. An elephant" | 7.164.106 |

**The arc:**
- Karṇa arms at last (DR-01-02). Droṇa is made commander on Karṇa's word (DR-01-04), and promises Yudhiṣṭhira alive, with a gap (DR-01-09).
- The sworn men draw Arjuna away (DR-02-05, 02-06). Kṛṣṇa is afraid for him in the dark (DR-02-08); a weapon meant for him becomes a garland (DR-03-04).
- On the thirteenth day the wheel is made for one of the best. A boy goes in who cannot come out (DR-04-03). One man closes the door (DR-05-02). Six ring him (DR-05-06 to 05-09).
- Arjuna comes home to a camp that does not greet him, and swears (DR-05-12 to 06-03). **INTERVAL.**
- Subhadrā, the green bed, the driver's secret, the dream (DR-06-06 to 07-07).
- One day, one road: Arjuna, then Sātyaki, then Bhīma go in; the king is left alone (DR-08-05, 12-04, 15-03). The sun goes down by itself; a head falls into a father's lap (DR-18-05).
- The war does not stop for the night. Lamps (DR-22-02). The spear kept for Arjuna is spent on Ghaṭotkaca (DR-24-08), and Kṛṣṇa dances (DR-25-01). Both armies sleep (DR-25-08).
- Teacher and pupil meet the last time, with love (DR-26-04). The lie (DR-26-12). He puts down his bow, and is gone before the sword (DR-27-04, 27-05).
- The son hears it (DR-27-07). The camp quarrels over what was done (DR-27-11 to 28-05). A weapon that grows when it is fought is quieted by laying down weapons (DR-28-08).
- Arjuna asks who walked before him (DR-29-06).

**The bookend:**
- **Opening:** a wheel that does not touch the earth, and nobody says a word about it.
- **Ending:** a man who does not touch the earth; behind them, a king's wheels creak.
- **With 2A:** 2A ends on a car driving away, and over black one more turn of a wheel (6.117.34). 2B begins with that sound.
- **With 1A:** Droṇa came to Hāstinapura as a poor man with a son (A11, A12). He dies of the love of that son, on the floor of a golden car. Drupada, who said that a king is no poor man's friend (A11), falls the same morning by his arrow (DR-26-01).

**Karṇa's thread (2B):**
- He weeps first, arms second, bows third (DR-01-02, 01-03). He gives the command away to another (DR-01-04).
- Three brothers fall before his eyes; the CE gives him no word (DR-03-10). He asks the teacher how a boy can be killed, and is told (DR-05-07, 05-08).
- Five bouts with Bhīma; he weeps for the king's brothers; the tip of his bow (DR-15-05 to 17-02).
- "A hero with wishes" (DR-21-03). He spares Sahadeva (DR-22-06). He stands alone under a falling sky (DR-24-07) and gives away the one thing he had kept (DR-24-08).
- "Today he has become a man" (DR-25-02): the best portrait of him in the poem, by the man who plans his death.
- He runs with the others when Droṇa falls (DR-27-06).

3A carries it on: he is the next commander.

**The camera of this war** (kept from 2A): the Pāṇḍavas in the west, left to right; the Kurus in the east, right to left. On day fourteen Arjuna goes through, and the rule is held by his horses' heads: east until the head has fallen, west after.

## 2. Act structure

| Act | Time | Sequences | Purpose | Ends on |
|---|---|---|---|---|
| Opening | 0:00–0:03 | E01 | The wheel; a name called at night; the title | A hand on a helmet like the sun |
| I · Take him alive (day 11) | 0:03–0:20 | E02–E06 | Karṇa arms; the commander; the promise with a gap | "Let someone call him out" |
| II · Called, I will not turn back (day 12) | 0:20–0:44 | E07–E12 | The sworn men; "are you alive?"; the garland | A camp that sits as if cursed |
| III · The wheel (day 13) | 0:44–1:19 | E13–E21 | One boy goes in; one man closes the door; six | Wheels in the dark: a car is coming home |
| IV · The oath | 1:19–1:31 | E22–E23 | The father works it out alone | **INTERVAL**: Gāṇḍīva and two conchs |
| V · Nobody sleeps | 1:31–1:48 | E24–E28 | Fear in one camp, grief in the other; the dream | "The king alone is to be guarded" |
| VI · One road, three men (day 14) | 1:48–2:30 | E29–E41 | Three gates, one sun; everyone is sent away from the king | The sun sets by itself |
| VII · Five lights of one night | 2:30–2:52 | E42–E48 | Dark, lamps, the spear, sleep, the moon | "Now, wanting victory, I must do a mean deed" |
| VIII · The mail of truth (day 15) | 2:52–3:10 | E49–E53 | The last duel; the half-line; Droṇa; the son | "You put on the mail of truth" |
| IX · The man who walks before | 3:10–3:22 | E54–E57 | What is dharma? Weapons on the ground; the back of light | A king's wheels creak |

## 3. Sequence table (checked by the script)

Intensity is one value per minute, 1–10. The beat types are:
- `HOOK`: a question or a shock that pulls the viewer forward;
- `SET`: an action or spectacle peak;
- `TURN`: a decision that changes the story;
- `QUIET`: a breath;
- `TITLE`, `INTERVAL`, `END`.

An ID written with `~` is an excerpt: E01 shows a piece of E04 in advance and is not counted twice.

| Seq | Start | End | Sequence | Cards | Intensity per minute | Beats |
|---|---|---|---|---|---|---|
| E01 | 0 | 3 | Cold open: four fingers of air | DR-01-01, ~DR-01-10 | 4 6 6 | TITLE@1, HOOK@2 |
| E02 | 3 | 6 | He weeps first, arms second, bows third | DR-01-02, DR-01-03 | 4 6 5 | HOOK@4 |
| E03 | 6 | 10 | A boat without a helmsman; the end, told first | DR-01-04..DR-01-07 | 5 6 7 4 | HOOK@8, QUIET@9 |
| E04 | 10 | 14 | The boon with a gap in it | DR-01-08..DR-01-11 | 5 7 5 5 | TURN@11 |
| E05 | 14 | 17 | A sword sticks in the gold of a shield | DR-01-12, DR-02-01, DR-02-02 | 5 7 6 | SET@15, HOOK@16 |
| E06 | 17 | 20 | "The king is taken!" | DR-02-03, DR-02-04 | 8 4 6 | SET@17, QUIET@18, HOOK@19 |
| E07 | 20 | 24 | The oath in the fire | DR-02-05, DR-02-06 | 6 7 4 6 | SET@21, QUIET@22, TURN@23 |
| E08 | 24 | 28 | "Where are you, Pārtha? Are you alive?" | DR-02-07, DR-02-08 | 6 6 8 7 | SET@26, HOOK@27 |
| E09 | 28 | 32 | The bird; Satyajit falls; the king runs | DR-02-09..DR-02-13 | 4 6 7 6 | QUIET@28, HOOK@30, HOOK@31 |
| E10 | 32 | 36 | One elephant; a heart made two | DR-02-14, DR-02-15, DR-03-01, DR-03-02 | 5 8 4 6 | SET@33, QUIET@34, HOOK@35 |
| E11 | 36 | 41 | The goad and the garland | DR-03-03..DR-03-06 | 6 7 8 6 4 | HOOK@37, SET@38, QUIET@40 |
| E12 | 41 | 44 | Brothers | DR-03-07..DR-03-10 | 5 6 4 | HOOK@42, QUIET@43 |
| E13 | 44 | 47 | "Today I shall bring down one of their best" | DR-03-11, DR-04-01, DR-04-02 | 5 6 7 | HOOK@45 |
| E14 | 47 | 51 | "My father taught me" | DR-04-03, DR-04-04 | 4 5 7 6 | QUIET@47, TURN@49, HOOK@50 |
| E15 | 51 | 56 | The door opens | DR-04-05..DR-04-07 | 7 8 8 7 7 | SET@52, HOOK@54, HOOK@55 |
| E16 | 56 | 60 | Only one man stood | DR-04-08, DR-04-09 | 7 8 4 7 | SET@57, QUIET@58, HOOK@59 |
| E17 | 60 | 63 | One man in the gap | DR-05-01, DR-05-02 | 6 8 7 | SET@61, HOOK@62 |
| E18 | 63 | 67 | The mango orchard; Lakṣmaṇa | DR-05-03..DR-05-05 | 7 8 4 8 | SET@64, QUIET@65, TURN@66 |
| E19 | 67 | 72 | Six around one | DR-05-06..DR-05-08 | 8 7 7 8 9 | HOOK@67, HOOK@69, TURN@70, SET@71 |
| E20 | 72 | 76 | The two cousins | DR-05-09, DR-05-10 | 10 9 3 5 | SET@72, QUIET@74, HOOK@75 |
| E21 | 76 | 79 | "I wanted honey, and did not see the fall" | DR-05-11 | 3 4 5 | QUIET@76, HOOK@78 |
| E22 | 79 | 85 | The camp that does not greet | DR-05-12, DR-06-01 | 3 4 5 5 6 7 | QUIET@79, HOOK@81, HOOK@83, HOOK@84 |
| E23 | 85 | 91 | The oath | DR-06-02, DR-06-03 | 6 7 4 7 9 9 | HOOK@86, QUIET@87, TURN@89, HOOK@90, INTERVAL@91 |
| E24 | 91 | 94 | "I shall go home, wishing to live" | DR-06-04, DR-06-05 | 6 5 6 | HOOK@91, HOOK@92, HOOK@93 |
| E25 | 94 | 98 | Three women | DR-06-06, DR-06-07 | 6 4 5 7 | HOOK@94, QUIET@95, HOOK@97 |
| E26 | 98 | 101 | The green bed; the secret | DR-07-01..DR-07-03 | 4 5 6 | QUIET@98, HOOK@100 |
| E27 | 101 | 105 | The dream | DR-07-04..DR-07-07 | 4 6 6 7 | QUIET@101, HOOK@102, TURN@104 |
| E28 | 105 | 108 | "Be our boat"; guard the king alone | DR-07-08..DR-07-11 | 4 6 5 | QUIET@105, HOOK@106, HOOK@107 |
| E29 | 108 | 110 | Walls inside walls | DR-08-01..DR-08-04 | 6 8 | HOOK@108, SET@109 |
| E30 | 110 | 113 | "Think well of me, brahmin"; the river's son | DR-08-05..DR-08-07, DR-09-01, DR-09-02 | 6 7 6 | HOOK@110, SET@111, HOOK@112 |
| E31 | 113 | 115 | A razor smeared with honey; a mail tied with a thread | DR-09-03..DR-09-06 | 6 4 | HOOK@113, QUIET@114 |
| E32 | 115 | 119 | On the yoke; a lake and a house of arrows | DR-09-07, DR-09-08, DR-10-01..DR-10-05 | 8 6 7 4 | SET@115, HOOK@117, QUIET@118 |
| E33 | 119 | 122 | "Here is your game of dice" | DR-10-06..DR-10-08, DR-11-01 | 7 8 5 | HOOK@119, SET@120, QUIET@121 |
| E34 | 122 | 125 | The conch without the bow | DR-11-02..DR-11-08 | 7 6 7 | SET@122, HOOK@123, TURN@124 |
| E35 | 125 | 128 | "You are a pledge, left with me" | DR-12-01..DR-12-06 | 6 4 6 | HOOK@125, QUIET@126, HOOK@127 |
| E36 | 128 | 131 | "We are only the occasion here, driver" | DR-13-01..DR-13-06, DR-14-01..DR-14-06 | 6 5 7 | HOOK@128, QUIET@129, SET@130 |
| E37 | 131 | 135 | "I am not Arjuna, Droṇa" | DR-15-01..DR-15-07 | 6 8 5 6 | HOOK@131, SET@132, QUIET@133, HOOK@134 |
| E38 | 135 | 139 | The brothers who are sent to save Karṇa | DR-16-01..DR-16-07 | 8 7 5 8 | SET@135, HOOK@136, QUIET@137, HOOK@138 |
| E39 | 139 | 143 | The tip of a bow; the arm; the sword | DR-17-01..DR-17-05, DR-18-01..DR-18-03 | 7 6 8 5 | TURN@139, HOOK@140, HOOK@141, QUIET@142 |
| E40 | 143 | 147 | The sun does not hide | DR-18-04, DR-18-05 | 7 8 9 4 | HOOK@143, SET@145, QUIET@146 |
| E41 | 147 | 150 | It sets now | DR-19-01..DR-19-05 | 6 7 4 | HOOK@147, HOOK@148, QUIET@149 |
| E42 | 150 | 153 | Shame; the dark; the oldest man in the war | DR-19-06, DR-19-07, DR-20-01..DR-20-06, DR-21-01 | 6 7 4 | HOOK@151, QUIET@152 |
| E43 | 153 | 155 | Generals | DR-21-02..DR-21-06, DR-22-01 | 6 6 | HOOK@153, HOOK@154 |
| E44 | 155 | 158 | The lamps | DR-22-02..DR-22-07 | 8 5 7 | SET@155, QUIET@156, HOOK@157 |
| E45 | 158 | 160 | Names, as at a svayaṃvara | DR-23-01..DR-23-06 | 6 7 | HOOK@159 |
| E46 | 160 | 165 | The boat of his kinsmen | DR-23-07..DR-23-09, DR-24-01..DR-24-08 | 6 7 8 10 4 | HOOK@160, SET@163, QUIET@164 |
| E47 | 165 | 169 | Kṛṣṇa dances | DR-25-01..DR-25-07 | 7 6 4 6 | TURN@165, HOOK@166, QUIET@167, HOOK@168 |
| E48 | 169 | 172 | The sleep; the moon | DR-25-08..DR-25-10 | 5 2 5 | HOOK@169, QUIET@170, HOOK@171 |
| E49 | 172 | 175 | Teacher and pupil, the last time | DR-25-11, DR-26-01..DR-26-05 | 6 8 5 | HOOK@172, SET@173, QUIET@174 |
| E50 | 175 | 178 | "Where has that play of ours gone?" | DR-26-06..DR-26-09 | 6 7 7 | HOOK@175, TURN@176, HOOK@177 |
| E51 | 178 | 182 | "Killed. An elephant" | DR-26-10..DR-26-14 | 6 8 7 8 | HOOK@178, TURN@179, SET@181 |
| E52 | 182 | 187 | "I lay my weapon down" | DR-27-01..DR-27-05 | 7 8 9 10 4 | HOOK@182, HOOK@183, SET@185, QUIET@186 |
| E53 | 187 | 190 | The son does not know | DR-27-06..DR-27-11 | 6 7 7 | HOOK@187, HOOK@188, HOOK@189 |
| E54 | 190 | 193 | "The highest dharma is hard to know" | DR-28-01..DR-28-05 | 7 7 5 | HOOK@190, HOOK@191, QUIET@192 |
| E55 | 193 | 197 | A hundred thousand men get down | DR-28-06..DR-28-10 | 6 7 9 4 | HOOK@194, SET@195, QUIET@196 |
| E56 | 197 | 199 | "All this is false!" | DR-29-01..DR-29-05 | 6 7 | HOOK@198 |
| E57 | 199 | 202 | The man who walks before | DR-29-06..DR-29-10 | 4 7 8 | QUIET@199, HOOK@200, HOOK@201, END@202 |

<!-- chart-label 26 "Alive?" -->
<!-- chart-label 38 The garland -->
<!-- chart-label 52 The door -->
<!-- chart-label 72 Abhimanyu -->
<!-- chart-label 90 The oath -->
<!-- chart-label 115 The lake -->
<!-- chart-label 132 Bhīma -->
<!-- chart-label 145 The sun -->
<!-- chart-label 163 The spear -->
<!-- chart-label 170 Sleep -->
<!-- chart-label 185 Droṇa -->
<!-- chart-label 195 Weapons down -->

## 4. Sequence notes

How to read a note:
- **See:** what is on screen, in CE terms.
- **Lines:** CE lines to use, with the verse. "sense" = the Hindi is made from the Sanskrit of the verse.
- **Beats** (`HOOK`, `SET`, `TURN`, `QUIET`) stand at the minute given in the table.
- **[BRIDGE]:** what the film must invent (craft only). **[DESIGN]:** where the CE is silent and we choose.
- **Mirror:** a told tale that the film only touches; whole in the series (section 6).
- **Recall:** one shot of an earlier film. At most one a day, two on day fourteen.
- **Not CE:** what the popular versions put here and the film does not.

### Opening (0:00–0:03)

**E01 · Cold open: four fingers (0:00–0:03)**
- **See:** black, and the turn of a wheel: the last sound of 2A. Grey dawn on the plain; the camera lies on the ground between two armies (K24, the mark of every morning). Wheels go past close to the lens, and every one of them groans and cuts the earth. Hands on reins; one pair has scarred thumbs (Sumitra: we shall need that face in E14). Then one wheel goes past **without a sound, and leaves no track**. Between its rim and the ground is a strip of air as high as four fingers. Then night, before that dawn: the blind king and Sañjaya, who has come back from the camp again (7.1.6–7). A camp from fire to fire: a cry.
- **Lines:**
  - Dhṛtarāṣṭra: "What did the Kurus do, my child, driven by Time, when Bhīṣma was killed?" (7.1.9, sense);
  - narration: goats and sheep without a herdsman (7.1.23); a broken boat on the great sea, in a wind from every side (7.1.28, sense);
  - the kings: "Karṇa! Karṇa!" (7.1.32, sense).
- **TITLE@1:** the title stands **in the strip of air**, between the wheel and the earth. Nobody in the film ever speaks of it until the CE does (7.164.107).
- **HOOK@2:** a whole army calls one name; we see an empty tent flap, and nobody comes out yet.
- **[BRIDGE]:** the wheel is an excerpt of E04, shot once. The four fingers are the CE's (164.107); that we see them on the first morning is [DESIGN].
- **Cut:** a hand on a helmet like the sun.
- **Not CE:** nothing may explain the wheel here, by word, music or a look.
- **Why this opening:** the film begins with a car that does not touch the earth and ends with a man who does not (173.6). In the middle the car comes down.

### Act I · Take him alive: the eleventh day (0:03–0:20)

**E02 · He weeps first, arms second, bows third (0:03–0:06)**
- **See:** Karṇa comes to an army without a master, sighing, in tears (7.2.8). Then the CE's own hero entrance (7.2.23–29): gold mail, a helmet like the sun, sixteen quivers, the elephant-girth banner on blue, white horses like pale clouds bathed in blessed water, girls with a golden cup; behind him three men with one nose, his brothers of the driver's house [DESIGN; E12]. Then the bed of arrows by day, before everyone: he gets down, his words broken, and joins his palms (7.3.7–8).
- **Lines:**
  - Karṇa: "When a man of the great vow is killed, who today can be without doubt that the sun will rise?" (7.2.6, sense); "This load is now laid on me" (7.2.14, sense);
  - Karṇa: "I am Karṇa, good be with you; speak to me today, Bhārata, with a pure and kind word, and look at me with your eyes" (7.3.9);
  - Bhīṣma: "Be the ground on which your friends stand" (7.4.2–3, sense); "A bond with the good, they say, is better than a bond by birth" (7.4.11, sense); "So guard the army of the Kurus as your own" (7.4.12, sense).
- **HOOK@4:** the helmet closes over a wet face.
- **Double floor:** 7.4.11 is said by the one man there who knows whose son he is. The camera stays on Karṇa for one breath, on Bhīṣma for one more. No word of the secret.
- **Recall:** one second of the day he laid his weapons down (`P2C07S44-08`), before his hands close on the mail.
- **Not CE:** Bhīṣma telling him to change sides in this scene (that was 6.117, alone).

**E03 · A boat without a helmsman; and the end, told first (0:06–0:10)**
- **See:** Duryodhana offers the army to Karṇa's judgement; Karṇa steps back and names another man (7.5.16). No one thanks him. The jars, the garland, the bards: **an old man is glad.** On the shout of joy, cut: a dark room far away, and Sañjaya's voice says that this man is dead. The blind king falls. **Women come from all sides and hold him with their hands** (7.9.1–5).
- **Lines:**
  - Duryodhana: "An army without a leader does not stand in battle for one hour, as a boat without a helmsman does not stand in the water" (7.5.8, sense);
  - Karṇa: "They are each other's rivals: if you honour one, the rest, sad at heart, will surely not fight" (7.5.15); "Droṇa is fit to be made commander" (7.5.16, sense);
  - Droṇa: "The virtues you have named in me, wishing victory, I shall try to make true" (7.5.35, sense);
  - narration: "he of the golden car was brought down by Pṛṣata's son" (7.7.30, sense);
  - Dhṛtarāṣṭra: "Surely nobody dies of another's pain, since I hear that Droṇa is killed, and live, fool that I am" (7.8.9, sense); "Two sounds never left him while he lived: the sound of the Veda, for those who wanted it, and the sound of the bowstring, for archers" (7.8.34, sense).
- **HOOK@8:** the garland, and the death, in one cut. From here on the question is never *whether*, but **by what**.
- **QUIET@9:** women's hands. They stay in this room, silent, to the end of the film.
- **The roll-call** (7.9.7–69): the king asks who stood before each of them; each name gets one face and one breath, Abhimanyu's the longest. It is the film's cast list.
- **Not CE:** the reason of an old curse; any word of the women.

**E04 · The boon with a gap in it (0:10–0:14)**
- **See:** the commander asks what he may give. Three heads together: Duryodhana, Karṇa, Duḥśāsana (7.11.5). Droṇa's face lights up with joy at the wish, and he praises the king's heart. Then he is told why, and **the smile goes out**. He gives the boon, and leaves a gap in it. In the west a small council; dawn; two armies still as two rows of trees asleep in flower (7.12.21). **The silent wheel of E01 rolls out here.**
- **Lines:**
  - Duryodhana: "If you give me a boon, take Yudhiṣṭhira alive, best of car-fighters, and bring him here to me" (7.11.6);
  - Droṇa: "Surely nobody hates Dharma's son, since you wish him to live" (7.11.10, sense);
  - Duryodhana: "But if he, true to his word, is brought here and beaten again at dice, the Pāṇḍavas will go to the forest again, following him" (7.11.17, sense);
  - Droṇa: "If the hero Arjuna does not guard Yudhiṣṭhira in battle, know that the eldest Pāṇḍava is already brought into your power" (7.11.20);
  - Yudhiṣṭhira: "There is a gap in the promise that Droṇa made, and that gap, great archer, he has laid in you" (7.12.5, sense);
  - Arjuna: "The sky may fall with its stars, the earth may go to pieces: Droṇa will surely not seize you while I live" (7.12.10).
- **TURN@11:** the smile goes out. This is the engine of three days, and of the film: a promise that is honest to the letter.
- **Mirror (40 s):** the blind king tells what Kṛṣṇa has done since he was a boy among cowherds (7.10): finished shots of 1A, 1B and 2A in his grade, and what we never filmed stays voice. Line: "When the ripe are to be killed, Sañjaya, even grass turns to thunderbolts" (7.10.47, sense). The whole hymn is S44.
- **[BRIDGE]:** the pairs of the first hour (7.13.1–44) are ten seconds of banners.
- **Cut:** a boy laughs inside a ring of swords.

**E05 · A sword sticks in the gold of a shield (0:14–0:17)**
- **See:** Abhimanyu drags a king by the hair like a lion a bull; Jayadratha cannot bear to see it (7.13.56–57). Tiger and lion, no gap between them. **Jayadratha's sword sticks in the bright rim of the shield; he pulls; it breaks** (7.13.66–67). Six steps back. The boy throws sword and shield into the air, looks at him, and roars (7.13.70). He catches Śalya's spear and sends it back. Then an uncle's mace: Bhīma holds the boy back with effort and goes himself; both fall in the same moment, like two banners (7.14.29).
- **Lines:**
  - Dhṛtarāṣṭra: "You tell many wonderful duels, Sañjaya; hearing them I long for men who have eyes" (7.14.1);
  - Virāṭa, Drupada, Yudhiṣṭhira, Sātyaki, the Kekayas and the rest: "Well done! Well done!" (7.13.77, sense);
  - Abhimanyu, lifting a mace: "Come! Come!" (7.14.6, sense).
- **SET@15 (7):** the small duel that nobody thinks about any more by evening. On the thirteenth day one man will remember it.
- **HOOK@16:** the point of a broken sword stays in a leaf of gold; a foot treads it into the earth (K29).
- **Remember his face:** Karṇa's son Vṛṣasena holds a whole line alone (7.15.1–17); one shot, his father looks.
- **Not CE:** Abhimanyu learning in the womb; any word between him and Jayadratha.

**E06 · "The king is taken!" (0:17–0:20)**
- **See:** red horses; an old man who runs about like a youth and calls out his own name as he shoots (7.7.14–15). The boy who guards the king's wheel stops him as the shore the sea, and falls (7.15.21–25). Droṇa stands beside Yudhiṣṭhira like Death. Then a river, and Arjuna crossing it. Dust, dusk, no friend and no foe. Night: the commander looks at his king with shame.
- **Lines:**
  - soldiers: "The king is taken!" (7.15.39, sense);
  - Droṇa: "Let someone call him out in battle and draw him to another place; without beating him Kuntī's son will never turn back" (7.16.6, sense);
  - Suśarman: "We have always been humiliated, king, by the bearer of Gāṇḍīva, though we did him no wrong" (7.16.12, sense); "Let the earth today be without Arjuna, or let it be without Trigartas" (7.16.16, sense).
- **SET@17:** three words, and for ten seconds the audience must believe them.
- **QUIET@18:** Arjuna goes home behind all his army, glad, on a car like the moon among stars (7.15.51–52).
- **HOOK@19:** five brothers stand up; every one of their names begins with *truth* (7.16.17–18).
- **Not CE:** Droṇa spying a weakness in Arjuna; the Trigartas as fools or villains.

### Act II · Called, I will not turn back: the twelfth day (0:20–0:44)

**E07 · The oath in the fire (0:20–0:24)**
- **See:** the CE's own set piece (7.16.22–28): each man brings his own fire; clothes of kuśa grass; ghee on the skin; bowstrings for belts; gold and cows given away. **"They spoke to one another once more"**: that is all the text gives of goodbye, and one minute of the film is made of it. Then thousands of voices. Dawn: the call from the south.
- **Lines:**
  - the sworn men, voice after voice: the worlds of those who speak untruth, who give up one who came for refuge, who strike one who begs … "may we go to those worlds" (7.16.29–34, sense) "if we turn back from battle without killing Dhanaṁjaya, or, pressed by him, turn our faces in fear" (7.16.35, sense);
  - Arjuna: "Called, I will not turn back: this is my settled vow; and the sworn men call me, king, again and again" (7.16.39);
  - Yudhiṣṭhira: "You have heard, my child, what Droṇa means to do; act so that it becomes untrue" (7.16.42, sense);
  - Arjuna: "While the Pāñcāla lives, the teacher will not have his wish" (7.16.44, sense); "But if that tiger of a man, Satyajit, is killed in battle, lord, then you must not stand in any way, even if all are with you" (7.16.45, sense).
- **SET@21 (7):** ten thousand fires, one voice. **QUIET@22:** a father ties his grown son's grass belt [DESIGN on 16.26].
- **TURN@23:** 7.16.39 is, word for word, what Yudhiṣṭhira said at the dice (2.53.13). **The same Hindi.** One brother lost everything by it; the other leaves him by it. Yudhiṣṭhira hears himself. No cut-in; only his face.
- **Plant:** the first of three lists (16.29–36). The other two come in one night: E23 and E25.

**E08 · "Where are you, Pārtha? Are you alive?" (0:24–0:28)**
- **See:** a half-moon of cars on level ground; they shout for joy at the sight of him. Devadatta: an army stands as if made of stone. Tvaṣṭṛ's weapon: each man sees Arjuna in his neighbour, and strikes (7.18.11–14). Then the cowherds Kṛṣṇa gave away cover them with arrows until **neither Arjuna, nor the car, nor Keśava is seen** (7.18.18). Outside, men wave their clothes. Inside: dark, two men breathing.
- **Lines:**
  - Arjuna, half smiling: "Look, son of Devakī, at these Trigarta brothers about to die in battle today: they are glad where they should weep" (7.17.5);
  - the soldiers: "This is Arjuna! This is Govinda!" (7.18.13, sense); "The two Kṛṣṇas are killed!" (7.18.19, sense);
  - Kṛṣṇa, sweating, tired: "**Where are you, Pārtha? I do not see you. Are you alive, killer of enemies?**" (7.18.21, sense).
- **SET@26 (8):** the screen goes black with arrows.
- **HOOK@27:** the question. Arjuna "understands that human feeling of his" (7.18.22): one breath, one face, then the wind, and arrows fly like dry leaves, like birds from trees.
- **Why it must be here:** the same lips said "I am Time" on the first morning of this war (6.33.32), eleven days ago. He who made the cowherds' army is hidden by it, and he is afraid for his friend.
- **Not CE:** a joke from Kṛṣṇa afterwards; a divine escape.

**E09 · The bird; Satyajit falls; the king runs (0:28–0:32)**
- **See:** the bird from above, two seconds: Droṇa the beak, Bhagadatta in the middle like the sun on the eastern hill (7.19.16–19). A gallery of horses, twelve seconds, no names: parrot-feather, cloud-black, silver, dove, every colour of 7.22. Droṇa sees Dhṛṣṭadyumna, "the sight he did not want" (7.19.26). Satyajit takes bow after bow and falls; **at once, on swift horses, Yudhiṣṭhira flees** (7.20.17): his wheels make no sound even now.
- **Lines:**
  - Dhṛṣṭadyumna: "While I live, Kauravya, you must have no fear" (7.19.24, sense);
  - Duryodhana, laughing: "See the Pāñcālas, Rādheya, broken by Droṇa's arrows, frightened like deer by a lion" (7.21.11, sense);
  - Karṇa: "They remember the pains of poison, of fire, of the dice, and their life in the forest" (7.21.20, sense);
  - Dhṛtarāṣṭra: "It would be very cruel to give up Duryodhana to save what is left of my sons" (7.23.13, sense).
- **QUIET@28:** wind on ten thousand flags. **HOOK@30:** the half-moon arrow; the king turns his horses. It is not cowardice, it is obedience to 16.45, and his face says what it costs.
- **HOOK@31:** the blind king names the one choice that could still save the rest of his sons, and says he will not make it. The women hear him.
- **Not CE:** the reason for Droṇa's look ("born for his death", *0142): we leave the look alone.

**E10 · One elephant; a heart made two (0:32–0:36)**
- **See:** a brother cuts down a brother: two seconds of Yuyutsu's hand after it (7.24.13–14; no gore). Then a living siege tower: ears, trunk and feet drawn in (7.25.21). It throws Sātyaki's car through the air; it sprays Bhīma's horses and they bolt; **after the cry we do not see Bhīma for eight seconds**. Far in the south Arjuna hears it. His car turns; thousands call after him; it turns back; it turns again: three wheel-tracks in one circle of dust.
- **Lines:**
  - the army: "Alas, Bhīma is killed by the elephant!" (7.25.22, sense);
  - Arjuna: "This is surely his roar" (7.26.3, sense); in his mind: "Which would be the better deed for me: to turn back here, or to go to Yudhiṣṭhira?" (7.26.13, sense);
  - Arjuna to Kṛṣṇa: "My mind has been made two today by the sworn men. Shall I kill them, or guard my own who are hard pressed? You know what I think: which would be well done?" (7.27.4–5, sense).
- **SET@33 (8):** the elephant. **QUIET@34:** the heart made two. **HOOK@35:** he asks, as he asked at the interval of 2A; and this time **Kṛṣṇa says no word: he turns the horses** (7.27.6).
- **Not CE:** Bhīma under the elephant's belly (*0188–*0189).

**E11 · The goad and the garland (0:36–0:41)**
- **See:** an old man on a dark hill with a white parasol comes down like Death. Kṛṣṇa takes the car round; for one clear second Arjuna has the old man's back before his drawn bow, **and lets the string down slowly, remembering dharma** (7.27.29). The diadem is knocked round; he sets it straight. The goad, whispered over, thrown. It does not miss: Keśava stands up into it, **and on his breast it is a garland** (7.28.17–18). Then one arrow into the elephant, like a snake into an anthill, and one into the old man's heart.
- **Lines:**
  - Arjuna to the king: "**Look well at the world**" (7.28.13, sense);
  - Arjuna, his heart tired: "'I will not fight, I will hold the horses', you said, lotus-eyed one, and you do not keep your promise" (7.28.19, sense);
  - Kṛṣṇa: "There is no one in the worlds whom it could not kill, Indra and Rudra included" (7.28.33, sense); "So I have undone it for your sake. He is without the great weapon now, Pārtha: strike" (7.28.34, sense).
- **HOOK@37:** the blow not struck: plant for 7.117–118, 7.164–165.
- **SET@38 (8):** the garland. **QUIET@40:** he falls like a flowering karṇikāra from a mountain top; and **the conqueror drives round him by the right, slowly** (7.29.1). No triumph.
- **Mirror (10 s):** the Earth asks a boon for her son (7.28.26–31); whole in S45.
- **Same Hindi:** 28.13 = 6.104.47 = 45.15. An old king hears it today; tomorrow a boy says it to a boy.
- **Not CE:** a cloth that holds up Bhagadatta's eyelids, cut by Arjuna (*0224–*0226).

**E12 · Brothers (0:41–0:44)**
- **See:** two brothers on one car, limbs pressed together, one arrow (7.29.11): Śakuni's own. Then his magic: a darkness, and from the darkness cruel voices abusing Arjuna (7.29.22–23). He laughs, undoes it, and Śakuni runs "like a common man". Nīla, all blue, burns like a fire and goes out. Then three brothers of Karṇa's fall before his eyes, one after another, in one minute.
- **Lines:**
  - soldiers: "Friend, where are you?" (7.31.23–24, sense);
  - Aśvatthāman, smiling: "Nīla, why do you burn many fighters with your arrows? Fight with me alone" (7.30.21–22, sense);
  - Karṇa: "Do not be afraid" (7.31.50, sense).
- **HOOK@42:** the voices in the dark. **QUIET@43:** three sons of a driver's house. **The CE gives Karṇa no word here: we give him none.** Two armies look at each other and go slowly home (7.31.77).
- **Cut:** a camp that sits "as if cursed, thinking, dumb" (7.32.4).

### Act III · The wheel: the thirteenth day (0:44–1:19)

**E13 · "Today I shall bring down one of their best" (0:44–0:47)**
- **See:** dawn. A king insults a teacher before all. The teacher, hurt, pays with a promise. Far away the blind king already knows the end of it, and asks how the boy **played** (7.32.24: the CE's own word). Then IMAX, from above, the one overhead shot that does not cut: a wheel of princes in red clothes, red ornaments, red flags, gold garlands (7.33.13–14) turns once, and shuts. Lakṣmaṇa, good to look at, at their head.
- **Lines:**
  - Duryodhana: "You had Yudhiṣṭhira near you today and did not take him" (7.32.6, sense); "You gave me a boon in love, and afterwards changed it" (7.32.8, sense);
  - Droṇa: "I tell you a truth today, child, and it will not be otherwise: today I shall bring down one of their best, a great car-fighter" (7.32.12);
  - Dhṛtarāṣṭra: "Cruel is this dharma of the kṣatriya, made by the lawgivers, in which heroes who want a kingdom let their weapon fall on a child" (7.32.22).
- **HOOK@45:** a life given as the price of a taunt. He does not know yet whose.
- **Not CE:** the wheel as a lotus with princes for its filaments (*0254).

**E14 · "My father taught me" (0:47–0:51)**
- **See:** men who cannot get near one old man. A finger in the dust draws the wheel. A king looks round for four names and finds one, the youngest. The boy is glad. His uncles promise. Then he stands beside his driver, who has had a face since the first shot of the film, and who is the only one to say it.
- **Lines:**
  - Yudhiṣṭhira: "You, or Arjuna, or Kṛṣṇa, or Pradyumna could break the wheel; no fifth is found, great-armed one" (7.34.15);
  - Abhimanyu: "**My father taught me the way of breaking the array. But I cannot come out again in any trouble**" (7.34.19);
  - Yudhiṣṭhira: "Break the array, best of fighters, and make a door for us; by the road you go, child, we shall follow you" (7.34.20); Bhīma: "I shall follow you" (7.34.22, sense);
  - Abhimanyu: "like an angry moth the blazing fire" (7.34.24, sense);
  - Sumitra: "This is too great a load, long-lived one, that the Pāṇḍavas have laid on you. Think with your mind, and then fight" (7.35.3, sense); Abhimanyu: "Sumitra, drive the horses quickly" (7.34.29, sense).
- **QUIET@47:** the finger in the dust. **TURN@49:** "I cannot come out." Everybody has heard it. **HOOK@50:** he calls himself a moth. Nobody answers the word. Leave the silence.
- **[DESIGN]:** Uttarā is not in the scene; a thread of hers is round his wrist.
- **Not CE:** hearing it in the womb (*0259).

**E15 · The door opens (0:51–0:56)**
- **See:** three-year-old horses, gold harness, a karṇikāra on the banner; twenty paces; and before Droṇa's eyes he goes in (7.35.15). The army opens like water and forgets its dead. A mouthful is snatched from a lion's mouth: Duryodhana (7.36.7). Karṇa shakes like a mountain in an earthquake. Śalya sits down. The boy laughs and strikes back only those who strike first. **An old man's eyes go wide with joy** (7.38.9–10).
- **Lines:**
  - soldiers: "Do not go! Stand! Come to me! Here I am!" (7.35.17–18, sense);
  - Droṇa: "I do not think any other bowman his like in battle. If he wished, he could kill this army; for some reason he does not wish it" (7.38.13, sense);
  - Dhṛtarāṣṭra: "My mind is made two, Sañjaya, by shame and by delight" (7.38.1, sense);
  - Duryodhana: "He guards Arjuna's son, because Arjuna is his pupil" (7.38.18, sense);
  - Duḥśāsana: "I shall swallow Saubhadra today, as Rāhu the sun" (7.38.22, sense); "When the two Kṛṣṇas hear that he was swallowed by me, they will go from the world of the living to the world of the dead" (7.38.23, sense).
- **SET@52 (8):** he goes in. **HOOK@54:** the teacher's joy. **HOOK@55:** a plan said aloud: kill the boy, and the father will die of it.
- **Music:** the only happy battle of the war. Let the audience love it. Behind him, not shown to him, the opening gets narrower.

**E16 · Only one man stood (0:56–1:00)**
- **See:** two men who were in the hall and a boy who was not. He speaks for his mother's house, for Kṛṣṇā, for his uncle; Duḥśāsana sits down and faints. The Pāṇḍavas play their instruments. Karṇa's younger brother falls like a flower from a mountain; Karṇa sees it. Karṇa himself is driven off; **the array breaks; an army runs. No one stood there except the Saindhava** (7.40.10). The boy blows his conch.
- **Lines:**
  - Abhimanyu: "In the hall, while King Dhṛtarāṣṭra listened, you angered Dharmarāja Yudhiṣṭhira with your harsh words" (7.39.3, sense); "Today I shall be free, in battle, of my debt to that anger, to Kṛṣṇā who has not forgiven, and to my father's wish" (7.39.7, sense);
  - Duryodhana to Karṇa: "See the hero Duḥśāsana, burning like the sun among the enemies, fallen into Abhimanyu's power" (7.39.20, sense).
- **SET@57 (8)** the debt of the hall; **QUIET@58** Karṇa and his brother; **HOOK@59** the one man who has not moved, in the road behind the boy.
- **Debt:** the first of the film's debts, and the only one paid with a clean hand.
- **Not CE:** a word about the cloth (App. I no. 6).

**E17 · One man in the gap (1:00–1:03)**
- **See:** they all run in after him, along a road marked with his dead. A silver boar on a banner; big horses that seem to dance; a white parasol. Jayadratha fills the piece the boy had broken (7.42.6). Bhīma's horses fall; the king cuts his bow and laughs; in a wink he has another. **The road is still there; one man stands in it.** On his face, one line of an old boon and two seconds of a man with a shaven head in cold water (B20).
- **Lines:**
  - Dhṛtarāṣṭra: did no one of Yudhiṣṭhira's army go in after him? (7.41.2, sense);
  - Jayadratha, remembered: "May I alone hold back all the Pāṇḍavas in battle" (7.41.15, sense); the god: "I give it to you, except for Pārtha Dhanaṁjaya" (7.41.16, sense).
- **SET@61 (8):** four uncles against one boon. **HOOK@62:** Bhīma's face, then Yudhiṣṭhira's: "by the road you go, child, we shall follow you."
- **Dignity:** he is not a sneering villain. He was shamed, he did tapas, he has been given one day's work in the world, and this is it.
- **Not CE:** "for one day only" (*0303).

**E18 · The mango orchard; Lakṣmaṇa (1:03–1:07)**
- **See:** dust like the inside of a shell; **only what is gold on him is seen: mail, ornaments, bow** (7.43.20). A hundred princes as young as he, gold banners, tall bows, shout "I first! I first!"; he is seen as a hundred, as a thousand; and then they lie **like a five-year mango orchard broken by the wind as it comes to fruit** (7.44.27). No blood: fruit on the ground, a row of young faces, and his own, which has seen them. Then one more boy, in the colours of a king's house, with his father close behind him.
- **Lines:**
  - Rukmaratha: "Enough of fear, heroes! He is nothing while I am here" (7.44.10, sense);
  - Abhimanyu to Lakṣmaṇa: "**Look well at the world:** you will go to the other world" (7.45.15, sense);
  - Duryodhana, his dear son fallen: "**Kill him!**" (7.45.18, sense).
- **SET@64 (8)** the orchard; **QUIET@65** the fruit; **TURN@66:** a father's grief for his son is what kills the other father's son. The film's hinge.
- **The CE will not let us make him only a victim.** Neither do we.

**E19 · Six around one (1:07–1:12)**
- **See:** Droṇa, Kṛpa, Karṇa, Aśvatthāman, Bṛhadbala, Kṛtavarman: K35, the camera in the middle turning with the one. Everyone in the ring is somebody's father or somebody's son. He holds them; the Kosala king falls. Karṇa, hurt, asks the teacher how. The teacher looks at the boy with open love. Then, **slowly, as if laughing** (7.47.26), he answers. The bow is cut as he shoots; horses; side-drivers; **Sumitra**. Six men, "hurrying at the hour for hurry", and one child without a car (7.47.33). Sword and shield, a leap into the sky, every face looking up. The sword is cut, the shield broken. **He lifts a wheel out of the dust and runs at Droṇa.**
- **Lines:**
  - Śakuni: "Let us all crush him, before he kills us here one by one" (7.47.16, sense);
  - Karṇa: "He crushes us all; tell us quickly the way to kill him" (7.47.17, sense);
  - Droṇa: "Does any one of you see a gap in this boy?" (7.47.18, sense); "He hurts my very life, he stuns me with his arrows; and yet the killer of enemies gladdens me again and again" (7.47.21, sense); "I see no difference between him and the bearer of Gāṇḍīva in battle" (7.47.23, sense);
  - Droṇa: "His bow can be cut, and the string, by well-set arrows" (7.47.28, sense) … "Do that, great archer, Rādheya, if you can" (7.47.29, sense) … "Take his car and his bow from him, **if you wish it**" (7.47.30, sense).
- **HOOK@67** the ring; **HOOK@69** the teacher's love; **TURN@70** the answer; **SET@71 (9)** the wheel: Kṛṣṇa's frame of 2A (6.55), same dust, same height, a boy.
- **Care:** Sumitra's end is a rein that goes slack. The CE says "both side-drivers" (47.32); of the driver himself it says nothing, and neither do we.
- **Not CE:** Karṇa creeping up from behind.

**E20 · The two cousins (1:12–1:16)**
- **See:** the kings cut the wheel to pieces. A mace. Two cousins strike, both fall like two banners. One gets up first. **The blow is a sound from behind; the wind drops; his hair falls over his eyes** (7.48.12–17). A forest fire gone out at winter's end. They shout for joy; from other eyes water falls. Silence; the sky speaks. Then a real sun, like a crown of lotuses on the western mountain, takes back the shine of the swords and goes into the fire, its own dear body (7.48.41–42).
- **Lines:**
  - Duḥśāsana's son: "Stand! Stand!" (7.48.9, sense);
  - the beings in the sky: "**Alone he lies here, killed by six great car-fighters of the Dhārtarāṣṭras, with Droṇa and Karṇa at their head: we do not hold this to be dharma**" (7.48.21, sense);
  - Yudhiṣṭhira: "This hero has gone to heaven, killed without turning his face" (7.48.34, sense).
- **SET@72 (10):** no music at all from the leap to the word of the sky. **QUIET@74:** his face like the full moon. **HOOK@75:** the exact light and the exact mountain that come back twenty-four hours later (E40).
- **Care:** no wound is shown. He says nothing in the CE; he says nothing here.
- **Not CE:** his thirst and last speech (App. I no. 7); both cousins dying (*0330).

**E21 · "I wanted honey, and did not see the fall" (1:16–1:19)**
- **See:** men who have put off mail and bows sit round a king (7.49.1–2). He is the only man in the camp who says "I". Nobody answers him.
- **Lines:**
  - Yudhiṣṭhira: "I alone have done this thing, unloved, to Subhadrā, to Keśava and Arjuna, wishing what I liked, wishing victory" (7.49.10, sense); "Wanting honey I did not see that there was such a fall as this" (7.49.11, sense); "He who should have been put first at food, in riding, at beds and ornaments: him, a child, we put first in battle" (7.49.12, sense);
  - "Now that Saubhadra is killed, how shall I look at Kaunteya Arjuna, or at Subhadrā?" (7.49.8, sense).
- **QUIET@76; HOOK@78:** wheels in the dark, far off: a car is coming home.
- **Same picture:** honey and the cliff (2A, 5.50.26; 5.62): then it was said of Duryodhana.
- **Not CE:** Vyāsa's visit, sixteen kings, the birth of Death (App. I no. 8).

### Act IV · The oath (1:19–1:31)

**E22 · The camp that does not greet (1:19–1:25)**
- **See:** the last red light, one car, two men; one of them already knows. They pray to the twilight and drive on, talking. **No drum, no conch, no vīṇā, no lamp. The fighters see him and turn their faces down** (7.50.9–13). The tent. He looks at his brothers and at his sons, one by one. He counts. The lens of 1B that saw a boy run into his arms: this time the place between them stays empty.
- **Lines:**
  - Arjuna: "Why is my heart afraid, Keśava, and why does my speech stick?" (7.50.4, sense);
  - Kṛṣṇa: "Clearly it will be well with your brother and his counsellors. Do not grieve; some other thing, a little unwished, will be there" (7.50.7, sense);
  - Arjuna: "And Saubhadra does not come out today with his brothers, glad, laughing, to meet me" (7.50.16, sense);
  - Arjuna: "The colour of all your faces is bad; I do not see Abhimanyu; and you do not greet me" (7.50.19, sense); "I had not taught him the way out of the array. You did not send the boy into the enemy's ranks?" (7.50.21, sense);
  - Arjuna: "What peace is there for my heart, if I do not see that face?" (7.50.33, sense); "Alone, wanting help, fighting with so many, he surely thought of me" (7.50.46, sense); "Or no: he was born of me, he was Mādhava's sister's son, born of Subhadrā: he could not say such a thing" (7.50.48, sense);
  - Arjuna: "Why did you not tell me this in the battle, Kṛṣṇa?" (7.50.60, sense).
- **QUIET@79** the twilight prayer. **HOOK@81** faces turn away. **HOOK@83** he works it out alone, step by step, while nobody speaks. **HOOK@84** the question to Kṛṣṇa, who gives no answer.
- **No effect of any kind** in this sequence: the most terrible omen of the war is a camp that does not play music (E16 of the omen kit).
- **Same Hindi:** 50.33 is Kuntī's refrain (5.88).

**E23 · The oath (1:25–1:31) · INTERVAL**
- **See:** Kṛṣṇa, himself full of sharp grief, takes hold of him. Then a question that no brother can meet with his eyes. Bow and sword in hand, his face full of tears; no one can look at him. The king tells it, short, in seven sentences: door, road, one man, six, one. **He falls to the ground.** They hold him. He crushes hand in hand and looks round like a madman. Then he promises.
- **Lines:**
  - Kṛṣṇa: "This is the road of all heroes who do not turn back" (7.50.62, sense);
  - Arjuna: "**Or are your mail and your weapons for ornament, and your words for speaking in assemblies, that you did not guard my son?**" (7.50.78, sense);
  - Yudhiṣṭhira: "Then we all said to Saubhadra: 'Break the array, child'" (7.51.5, sense); "We followed him, wanting to go in by the way he went in" (7.51.8, sense); "small Jayadratha, my child, by Rudra's boon stopped us all" (7.51.9, sense);
  - Arjuna: "**I promise you the truth: tomorrow I shall kill Jayadratha**" (7.51.20, sense), and the refrain twice more (7.51.21, 22);
  - Arjuna, three of the thirteen: the worlds of those who betray trust (7.51.26), who eat alone while their own look on (7.51.32), who leave one that came for refuge (7.51.33);
  - Arjuna: "And know yet another promise of mine: if the sun goes to its setting and this wicked man is not killed, here I shall enter the blazing fire" (7.51.37, sense).
- **HOOK@86** the ornaments. **QUIET@87** he falls, and the tent holds its breath. **TURN@89** the promise. **HOOK@90** the second promise.
- **INTERVAL@91:** Gāṇḍīva drawn left and right; Janārdana, angry, blows Pāñcajanya; Devadatta answers; the sound goes out over a dark plain to the other camp, **where one man lifts his head** (7.52.1). Black.
- **Two oaths face to face:** the sworn men's list (E07) and this one, same form, same lens (K32).
- **Care:** 51.37 is said as the CE says it. No fire is near him, no picture of it, no detail.
- **Not CE:** Kṛṣṇa planning the sunset; an oath made in a rage without the king's account.

### Act V · Nobody sleeps (1:31–1:48)

**E24 · "I shall go home, wishing to live" (1:31–1:34)**
- **See:** the other camp. A man gets up as if sinking in a deep sea, **afraid of Abhimanyu's father, ashamed** (7.52.4). He asks an assembly of kings for leave to go home. They have use for him. At one fire two brothers sit side by side, one joking, one who looks angry and is gentle (Durjaya, Durmukha; E38) [DESIGN]. By night he sits near an old teacher's feet and asks a pupil's question; a finger dipped in lamp-black draws tomorrow's walls on his palm [DESIGN on 53.27; 63]. Across the dark two friends quarrel in low voices.
- **Lines:**
  - Jayadratha: "So, good be with you: I shall go to my own house, wishing to live" (7.52.5, sense); "Therefore give me leave, bulls among men" (7.52.12, sense);
  - Duryodhana: "Do not be afraid, tiger of a man" (7.52.14, sense);
  - Jayadratha to Droṇa: "Tell me, sir, the difference between Phalguna and me" (7.52.22, sense); Droṇa: "The teaching was the same, child, for you and for Arjuna; but by practice, and by being used to hardship, Arjuna is more than you" (7.52.24, sense); "In turn we shall all be killed by strong Time and go to the other world, each with his own deeds" (7.52.31, sense);
  - Kṛṣṇa: "Without counsel with me you have lifted too great a load. How shall **we** not be laughed at by all the world?" (7.53.3, sense);
  - Arjuna: "Do not think little of my weapons, do not think little of my strong bow" (7.53.52, sense); "Truth is sure in a brahmin, humility in the good; fortune is sure in the able, victory is sure in Nārāyaṇa" (7.53.54, sense).
- **HOOK@91** the news arrives. **HOOK@92** the pupil's question. **HOOK@93** "we".
- **Plant:** "I shall go home": he was not let go. Duryodhana says so himself in E42 (7.127.10).
- **Not CE:** Jayadratha hidden in a pit; a coward played for laughs.

**E25 · Three women (1:34–1:38)**
- **See:** hard winds, a headless shape across the sun's place, rivers that run back (7.54.3–7): five seconds. A brother goes to his sister's door, very low himself. She has heard. She asks who guarded him. Then she does what nobody expects: **she blesses the road of her son.** Draupadī comes with Virāṭa's daughter; the three fall to the ground; he, in great pain, sprinkles them with water with his own hands (7.55.32–34).
- **Lines:**
  - Kṛṣṇa: "Tomorrow you will hear that the Saindhava's head is taken in battle, outside Samantapañcaka" (7.54.20, sense);
  - Subhadrā: "By whom were you killed, like one with nobody?" (7.55.9, sense); "**Shame on Bhīmasena's strength, shame on Pārtha's bowmanship**" (7.55.12, sense); "Ah hero, you were seen and are lost to me, like wealth in a dream" (7.55.16, sense); "How shall I hold her up, like a cow without her calf?" (7.55.17, sense);
  - Subhadrā: "the way of heroes who fight and do not turn back" (7.55.22, sense) … "of those who pity the wretched, who always share" … "**go that way, my little son**" (7.55.26, 29, sense);
  - Kṛṣṇa: "Subhadrā, do not grieve for your son. Pāñcālī, comfort Uttarā" (7.55.36, sense).
- **HOOK@94** the rivers. **QUIET@95** water on three faces. **HOOK@97** the third list.
- **The film's triptych:** the sworn men (E07) and Arjuna (E23) call down on themselves the ways of the wicked; the same night, in the same form, a mother calls down on her son the ways of the good. Same lens, same rhythm.
- **Draupadī hears her own words** ("Shame on Bhīma's strength": 3.13.59; 5.80.31) in another woman's mouth. Same Hindi; no cut-in.
- **Uttarā** has no word in the CE here. Only her hand on herself, once [BRIDGE]. Nobody says why.
- **Not CE:** Kṛṣṇa telling Subhadrā of a rebirth; a blame laid on her for falling asleep.

**E26 · The green bed; the secret (1:38–1:41)**
- **See:** a man makes a bed for his friend: level ground, **darbha grass green as beryl** (7.56.1): the one fresh green of the film. Garlands, parched grain, the best weapons round it. Arjuna gives him the night offering meant for the god; one white oleander (*karavīra*) has a bent petal [DESIGN]. Fires where nobody sleeps. In the middle of the night a man wakes, remembers a promise, and speaks to his driver. A horse breathes.
- **Lines:**
  - Kṛṣṇa, smiling: "Sleep, Pārtha, good be with you; I go, for your good" (7.56.5, sense);
  - a fighter at a fire: "If any good was done by us, if anything was given, if anything was offered in the fire, by the fruit of it all may Savyasācin beat his enemies" (7.56.15, sense);
  - Kṛṣṇa to Dāruka: "**This world without Arjuna, Dāruka, I could not look at for a moment; and that will not be**" (7.56.24, sense); "Arjuna is half of my body" (7.56.30, sense); "When you hear the sound of Pāñcajanya, blown on the ṛṣabha note, come to me fast" (7.56.36, sense);
  - Dāruka: "How should he be beaten, whose driver you have become, tiger of a man?" (7.56.40, sense).
- **QUIET@98** hands and grass. **HOOK@100** he arms his own car, in secret: mace, spear, discus, four horses.
- **[DESIGN]:** the old soldier of S42 gives away his whole life's small goodness in one line (56.15).
- **Music:** the *ṛṣabha* note is a real note of the scale. The composer plants it here, on a finger touching a conch, and answers it in E41.
- **Not CE:** Kṛṣṇa saying that he will break his vow.

**E27 · The dream (1:41–1:45)**
- **See:** the body on the grass does not move; the dreamer stands up, because in every state he had always risen before Kṛṣṇa (7.57.3–4). Then the flight, **held by the right arm**: over a white mountain, a lotus lake, a city of cities, seas, and over the hill where he was born (7.57.22–32). Ninety seconds without a word. A mountain burning like stars. A god who laughs. And **beside him, his own evening flowers** (7.57.60), one oleander with the same bent petal. The lake like the sun's disc, two serpents that become a bow and an arrow; a tawny-eyed student who draws it once while Arjuna watches hands, feet, string (7.57.74–76).
- **Lines:**
  - Kṛṣṇa: "What is this despair for? Say it, best of men. One must not grieve; grief destroys the work" (7.57.7, sense);
  - Arjuna: "When the promise is broken, how should one like me live, Acyuta?" (7.57.12, sense);
  - Śiva, as if laughing: "Welcome, best of men! Rise, be rested. Say quickly, heroes, what your hearts wish" (7.57.46, sense).
- **QUIET@101** he rises in his sleep. **HOOK@102** the earth from above. **TURN@104** the flowers. Nobody explains them.
- **Double floor:** he gave the flowers to Kṛṣṇa. The whole film hangs on this look, and on its answer in E57.
- **Recall:** one frame of the gift in the forest (`P2C02S11-08`; 3.41), when he remembers it (57.78).
- **Not CE:** the Pāśupata used on Jayadratha.

**E28 · "Be our boat"; guard the king alone (1:45–1:48)**
- **See:** the machinery of a king's morning, thirty seconds: a hundred and eight young men with golden jars, fire, cows with gilded horns; a boy at the door on his knees (7.58). Friends come in one by one; **two friends on one seat** (7.59.6). A king gets up from his fine seat and embraces his brother. Kṛṣṇa yokes the horses himself. One order is given to one man. Far away a blind king listens for music from the houses of his city, and hears none.
- **Lines:**
  - Yudhiṣṭhira: "Carry us over this great sea of pain and anger: **be our boat today, Mādhava, for we want to cross**" (7.59.12, sense);
  - Kṛṣṇa: "Having killed the Saindhava, Jiṣṇu will come to you today" (7.59.21, sense);
  - Arjuna to Sātyaki: "**You must not look to me in any way, Sātvata; the king alone is to be guarded, with your whole self**" (7.60.32, sense);
  - Dhṛtarāṣṭra: "I did not want the game of dice; Vidura did not praise it; **the Saindhava did not want the dice**; Bhīṣma did not want the dice" (7.61.26, sense).
- **QUIET@105** clean gold jars, for the last time. **HOOK@106** Sātyaki's "so be it" (7.60.34): this order is what will break. **HOOK@107** five empty rooms.
- **White:** Arjuna is dressed in white today (64.17), and at the gate somebody else will be too.
- **Boat:** 5.8 (the Kurus without a helmsman) ↔ 59.12.

### Act VI · One road, three men: the fourteenth day (1:48–2:30)

> **How this act works.** Not ten battles: one road from west to east, three men on it, one behind the other, and a king at the back who hears only conches. The sun is the clock. The same three camera places at the gate are used three times, with the sun lower each time (K33). Until E40 Arjuna's white horses run left to right; when the head has fallen they turn, and for the first time that day they run home.

**E29 · Walls inside walls (1:48–1:50)**
- **See:** a charioteer tells a king the truth. Then one map shot, held for ten seconds: gate, corridor, flower, needle (7.63.21–28). At the needle's side, behind them all, one man. At the gate, an old man **in white mail, white clothes, a white turban** (7.63.29). Crows play before the ape banner. Arjuna drives at the front line, and fear does what a weapon did on day twelve: **the whole world is Pārtha** (7.64.43).
- **Lines:**
  - Sañjaya: "This lament of yours, king, is of no use now, like a dam when the water is gone" (7.62.2, sense); "Before this, king, Kṛṣṇa did not think so much of Yudhiṣṭhira, or of Bhīṣma, or of Droṇa, as he thought of you" (7.62.11, sense); "But when he knew that you had fallen from the dharma of kings, from then on Kṛṣṇa has not thought so much of you" (7.62.12, sense);
  - Droṇa to Jayadratha: "Stand three gavyūtis behind me" (7.63.14, sense); "Be at ease, Saindhava" (7.63.15, sense);
  - soldiers: "This is Pārtha! Where is Pārtha? Here is Pārtha!" (7.64.42, sense).
- **HOOK@108** the map: the audience must be able to count the walls all day. **SET@109 (8)** the first wall goes.
- **Same Hindi:** *bahu man-* "बहुत माना" (S43).

**E30 · "Think well of me, brahmin"; the river's son (1:50–1:53)**
- **See:** two men in white at one gate. The pupil joins his palms. The teacher laughs and shoots; he cuts the string of Gāṇḍīva. Kṛṣṇa looks at the sun. **Arjuna drives round his teacher by the right, and goes on, shooting backwards** (7.66.31). A river's son strikes at a man who does not fight, and dies by his own mace. Two brothers, one from each side; salt in a wound; Arjuna leans on the flagstaff, senseless; and a driver talks to his friend **with the sound off**: the CE gives us no words (7.68.16).
- **Lines:**
  - Arjuna: "**Think of me with kindness, brahmin, and say 'svasti' to me**" (7.66.3, sense); "As Aśvatthāman is to be guarded by you, sinless one, so am I too, always" (7.66.5, sense);
  - Droṇa: "Without beating me, Bībhatsu, Jayadratha cannot be beaten" (7.66.7, sense);
  - Kṛṣṇa: "**Pārtha, Pārtha, great-armed one, let the time not pass us by**" (7.66.29, sense);
  - Droṇa: "Where are you going, Pāṇḍava? Surely you do not turn back in battle without beating the enemy?" (7.66.32, sense); Arjuna: "You are my teacher, not my enemy" (7.66.33, sense);
  - Varuṇa: "It is not to be thrown at one who is not fighting: it would fall on you yourself" (7.67.50, sense).
- **HOOK@110** the two in white. **SET@111 (7)** the duel that is a bow. **HOOK@112** "as one who has been to the city of the dead" (7.68.19).
- **Hidden [DESIGN]:** in the first wide shot after the gate, and again when he comes back to himself, very small at the edge of the frame, **a heat shimmer with a line in it goes before his horses**. Nobody mentions it. (First and second far shape; see E57.)
- **Mirror (8 s):** a river asks for her son's life: two seconds of water, one woman's voice (7.67.45).
- **Not CE:** Kṛṣṇa breaking his vow by taking the mace; it is the vow that kills the man (67.55).

**E31 · A razor smeared with honey; a mail tied with a thread (1:53–1:55)**
- **See:** a king comes alone, insults, and begs in one breath. The old man does not take it ill. Then hands that taught both boys tie a knot behind one of them, and lips pray to everything that has feet and everything that has none (7.69.41–48).
- **Lines:**
  - Duryodhana: "I did not know you: you are like a razor smeared with honey" (7.69.14, sense);
  - Droṇa: "You are the same to me as Aśvatthāman" (7.69.19, sense); "And I am not able to go fast today, for I am old" (7.69.22, sense); "You are a king, a hero, skilled, who made this feud with the Pāṇḍavas: go yourself" (7.69.26, sense);
  - Droṇa: "I shall so bind this golden mail on you, king, that no arrows, no weapons, will hold on you in battle" (7.69.35, sense); "I bind the mail on you, king, with the thread of Brahmā" (7.69.69, sense).
- **HOOK@113** the razor. **QUIET@114** the knot.
- **Mirror (10 s):** five pairs of hands pass one mail on: a god, a king of gods, a seer, a seer, a teacher (7.69.62–67). Whole in S46.
- **Sañjaya with a bow in his hand** (7.70.41): one shot. He is a witness, and he is on a side.

**E32 · On the yoke; a lake and a house of arrows (1:55–1:59)**
- **See:** dove-coloured horses mixed with blood-red. **Dhṛṣṭadyumna stands on the yoke of Droṇa's car, on the haunches of the horses, sword in hand** (7.72.25). One arrow would end him; Sātyaki cuts it. All the armies stop and look at two men (7.73.21–22), and the sun turns past noon (7.73.48). Then the road again. Tired horses among hills of the dead. Arjuna gets down and stands on the ground **like a mountain** (7.74.41). He strikes the earth: water. He builds: beams of arrows, pillars of arrows, a roof of arrows. Kṛṣṇa laughs aloud. **Inside: hands.** Arrows drawn out of wet flanks, one by one; horses that roll, and drink. The war beats on the roof like rain.
- **Lines:**
  - Droṇa, in his mind: "This strength in weapons, that was in Rāma, in Kārtavīrya, in Dhanaṁjaya, and in Bhīṣma, is in this best of the Sātvatas" (7.73.36–37, sense);
  - Arjuna, softly: "The horses are hurt with arrows and weary, and the Saindhava is far. What do you think best to do now?" (7.74.36, sense);
  - Kṛṣṇa: "There is no pool here for the horses, Arjuna … They want water to drink, not to bathe in" (7.74.55, sense); Arjuna: "Here it is" (7.74.56);
  - the Kurus: "What greater wonder has been in the world, or will be, than this, that Pārtha and Govinda let their horses loose in battle?" (7.75.10, sense).
- **SET@115 (8)** the yoke. **HOOK@117** water out of the ground. **QUIET@118** one full minute with no line. **The best-loved image of the day**, and nobody in the hall will have expected it to be true.
- **One frame, two days:** the yoke of today is the yoke of E52: same lens, same side.
- **Not CE:** swans, lotuses, fish in the lake, Nārada coming to see it (*0538).

**E33 · "Here is your game of dice" (1:59–2:02)**
- **See:** like two fish out of a torn net they are through; and a king in tied mail passes them, turns, and faces them. He is not afraid, and both armies honour it. Fourteen arrows slip from gold; fourteen more. Kṛṣṇa turns his head: he has never seen such a thing. Arjuna laughs: he knows whose knot this is. No place on the body that is not guarded … **the palms of both hands** (7.78.29). Then a ring of cars, dust, no sun, and Kṛṣṇa blows, **his eyelashes grey with dust, his face running with sweat** (7.78.37).
- **Lines:**
  - Kṛṣṇa: "**Here your game of dice has come, for victory or for the other**" (7.77.4, sense); "The kingdom taken by a trick, the life in the forest, the pains of Kṛṣṇā: hold them in your heart, Pāṇḍava" (7.77.14, sense);
  - Arjuna: "May I, Mādhava, come to the end of the pain of her who did not deserve it, of Kṛṣṇā's being dragged by the hair" (7.77.21, sense);
  - Duryodhana: "Whatever weapon you have learned, divine or human, show it to me quickly, Pārtha, if you were born of Pāṇḍu" (7.77.36, sense);
  - Kṛṣṇa: "I see what was never seen before, like stones that creep: the arrows you send, Pārtha, do nothing" (7.78.6, sense); Arjuna: "This is Droṇa's thought, Kṛṣṇa, put upon the Dhārtarāṣṭra" (7.78.11, sense);
  - Kṛṣṇa: "Draw the bow with all your strength; I shall fill the conch" (7.78.35, sense).
- **HOOK@119** the dice. **SET@120 (8)** the palms: the hands that threw, that slapped a thigh, that will lift a mace on the last day. **QUIET@121** the conch: the most human close-up of Kṛṣṇa in the war.
- **Gallery (12 s):** nine flags and one ape, cloth and sun (7.80).
- **Not CE:** arrows between nail and flesh; Duryodhana running away (*0552).

**E34 · The conch without the bow (2:02–2:05)**
- **See:** the west. A king stands without a weapon, **his arms raised**, before Droṇa (7.81.41); tomorrow it is the other way round. Five boys, one deed, like the five fingers of a hand (7.83.7–10): look at their faces. Ghaṭotkaca whirls a Rākṣasa like himself and breaks him "like a full jar on a stone" (7.84.22); his father looks, half proud, half afraid. Then, over the whole field, **one conch, and no bow under it.** The king makes a wrong story out of a sound.
- **Lines:**
  - the Pāṇḍavas: "The king is taken by Bhāradvāja!" (7.81.45, sense);
  - Yudhiṣṭhira, in his mind: "Surely it is not well with Pārtha, as the king of conches sounds" (7.85.38, sense);
  - Yudhiṣṭhira to Sātyaki: "Dark, young, Guḍākeśa, good to look at … he went into the Bhārata army at the rising of the sun; and the day is passing" (7.85.80, sense); "I do not know, Vārṣṇeya, whether he lives or not" (7.85.81, sense); "I am the teacher of your teacher. Go where Dhanaṁjaya is" (7.85.98–99, sense).
- **SET@122 (7)** the raised arms. **HOOK@123** the conch: E33 heard from the other side, one sound and two hearts (K34). **TURN@124** he sends away the man who was left to guard him.
- **He is wrong, and every word is love.**
- **Plant:** the five sons of Draupadī; the elephant "Aśvatthāman" goes past behind Bhīma, alive, a cow-bell at its neck [DESIGN; 164.71, 101].

**E35 · "You are a pledge, left with me" (2:05–2:08)**
- **See:** a man argues for the king against the king. Then the second feeding of horses of the day: four men unharness, water, honey-wine, a lion banner; two brothers, two drivers, Dāruka and his younger brother. The gate again, the sun lower. The old man makes his best joke. The pupil's pupil goes round him too.
- **Lines:**
  - Sātyaki: "**You are a pledge, left with me today by Savyasācin, lord**" (7.86.21, sense); "Who will be your guardian when I am gone?" (7.86.26, sense);
  - Yudhiṣṭhira: "Dhṛṣṭadyumna will hold Droṇa in his anger, as the shore the sea" (7.86.47, sense); "He was born from the fire for Droṇa's destruction" (7.86.49, sense);
  - Sātyaki: "Let people not say of me: 'he was afraid'" (7.87.2, sense); to Bhīma: "You, Bhīma, guard the king: that is your greatest work" (7.87.66, sense);
  - Droṇa: "**Your teacher left the battle and went off like a coward: while I was fighting him, he went round me by the right**" (7.88.25, sense); Sātyaki: "Blessing to you, brahmin. Let the time not pass me by" (7.88.27, sense);
  - Sañjaya to the king: "No good deed of yours is seen, Bhārata, at the beginning, or in the middle, or behind; this defeat has you for its root" (7.90.4, sense).
- **HOOK@125** the pledge. **QUIET@126** the horses drink. **HOOK@127** the joke at the gate.
- **Second guard, sent away:** Sātyaki asks Bhīma to stay. An hour later Bhīma too is sent (E37).
- **Not CE:** "the pupil follows his teacher's road" (*0604), the best-known line of this scene.

**E36 · "We are only the occasion here, driver" (2:08–2:11)**
- **See:** two men on one car who talk like friends. An elephant carries its dead king back through its own army. A silver car runs in circles, a thousand times, like the sun; and Droṇa's wounded horses carry him back to his door: **the gatekeeper gives up his second runner** (7.93.33–35). Hill people with stones; stone dust like fireflies. Then Duḥśāsana runs, and the old man stops him and says the thing nobody says any more: make peace. He goes on "as if he had not heard what he heard". Droṇa takes heads like one who gathers flowers; Dhṛṣṭadyumna, water falling from his eyes, climbs on his car a second time (7.98.43–49). And look at him: **grey to the ears, past eighty, like a youth of sixteen** (7.101.69).
- **Lines:**
  - Sātyaki, laughing: "**We are only the occasion here, driver.** Our enemies were burned before by Keśava and Phalguna; we kill here men already killed" (7.94.2, sense);
  - the driver: "Whom does King Vaivasvata remember today, great-armed one?" (7.95.19, sense);
  - Droṇa to Duḥśāsana: "Is it well with the king? Is the Saindhava alive?" (7.98.2, sense); "**Did you not know before, when you took the dice at the game, that these would become arrows, terrible as snakes?**" (7.98.5, sense); "Make peace with the Pāṇḍavas" (7.98.15, 16, 18, sense).
- **HOOK@128** *nimitta*: the word of 6.33.33, said on the field by a man who never heard it said. **Same Hindi.** The film's middle.
- **QUIET@129** the last offer of peace in the war, made by the enemy's own commander. **SET@130 (7)** the second leap (CE order: 7.98.1–24, then 98.43–52).
- **A vow keeps a man alive:** Sātyaki lowers his bow before Duḥśāsana, "remembering Bhīmasena's word" (7.99.26): one frame of 2.61.
- **Care:** no peoples called by their birth (87.36–37; 95.20), no caricature.
- **Not CE:** Sātyaki knowing the Gītā.

**E37 · "I am not Arjuna, Droṇa" (2:11–2:15)**
- **See:** he sent one man out of love; now his own order frightens him. He falls into faintness before Bhīma. Black iron mail worked with gold. The gate for the third time, long shadows: **the first asked leave, the second laughed, the third breaks the car**, and under the shout says the truest sentence anyone says to Droṇa. Eyes shut, a bull in the rain of arrows. The gatekeeper's car flies. Then three roars answer each other across a plain, and a king in the west smiles.
- **Lines:**
  - Yudhiṣṭhira: "Having sent Sātyaki to follow the Pāṇḍava, whom shall I send in battle to follow the Sātvata?" (7.102.11, sense);
  - Bhīma: "**Rise, rise, king of kings!** Command me" (7.102.29–30, sense);
  - Droṇa: "If Kṛṣṇa's friend, your younger brother, went in, he went in by my leave" (7.102.81, sense);
  - Bhīma: "**I am not Arjuna, Droṇa, who is tender: I am Bhīmasena, your enemy**" (7.102.84, sense); "You are our father, our teacher, our kinsman, and we are your sons: so we think of you, all of us, and stand bowed before you" (7.102.85, sense);
  - Yudhiṣṭhira, in his mind: "By good luck Dhanaṁjaya lives" (7.103.33, sense), and again, and again (103.34–36); "Will King Duryodhana, seeing the Saindhava thrown down, make peace with us?" (7.103.45, sense);
  - Droṇa to the king: "Those terrible things that Śakuni threw before in the Kuru assembly, thinking them dice: they were arrows, hard to bear" (7.105.16, sense); "**And the stake is the Saindhava, king: there the game is decided**" (7.105.18, sense).
- **HOOK@131** whom shall I send? **SET@132 (8)** the gate broken. **QUIET@133** the king counts his brother's life on his fingers. **HOOK@134** the dice table is the field; cut to Śakuni's hands: today they hold a bow.
- **Uttiṣṭha:** the word of the Gītā, said to the king by the brother who never asks why.
- **Alone:** from here on nobody stands beside Yudhiṣṭhira but Dhṛṣṭadyumna.

**E38 · The brothers who are sent to save Karṇa (2:15–2:19)**
- **See:** the longest duel of the CE, in five bouts (104–112). The first is soft: **Rādheya fights softly, the Pāṇḍava hard** (7.104.33), and only we know why. White horses and tawny ones mixed like clouds. What Bhīma remembers, ninety seconds, cut on hoof-beats: shots of 1A and 1B, no new picture. Then a king, from love, sends his brothers one after another between the two; and each time **Karṇa walks round the dead boy by the right, weeping** (7.108.39; 109.22–23), until he faints (7.111.20). He stands on Durmukha's car, because it is there.
- **Lines:**
  - remembered: "Choose another husband; your husbands are no more" … "like sesame without seed" (7.107.12, sense), each in its own voice of 1A;
  - Duryodhana: "Go, Durjaya! The Pāṇḍava is about to swallow Rādheya there" (7.108.34–35, sense); "There, Durmukha, Rādheya has been left without a car by Bhīmasena" (7.109.15, sense);
  - Sañjaya: "You yourself drank the Kālakūṭa, so hard to digest, great king; get now its fruit, all of it" (7.110.26, sense);
  - ten great fighters of both sides: "Well done! Well done!" (7.112.16, sense);
  - Duryodhana, in his mind: "It has come, that wholesome word of Vidura's" (7.112.37, sense).
- **SET@135 (8)** the bouts. **HOOK@136** Durjaya. **QUIET@137** a driver's son weeps for a king's. **HOOK@138 · Vikarṇa:** the man who stood up alone in 1A falls as the last of seven names; the arrow has already flown when his face turns to us. No line; one second without music.
- **Number:** "thirty-one" (7.112.36), as the king says it.
- **Not CE:** Bhīma's lament over Vikarṇa (*0880–*0882); Bhīma sorry, or glad.

**E39 · The tip of a bow; the arm; the sword (2:19–2:23)**
- **See:** two armies step back out of arrow range **to watch** (7.113.14). An earring falls like a light from the sky. Bhīma has nothing left and goes on with what lies on the ground: a wheel, a trunk, a dead horse. Karṇa has him, and stops. **He touches him with the tip of his bow** (7.114.68), laughs, wounds him with words; then turns his car, and his face changes when nobody can see it (K36). Sātyaki reaches Arjuna like a swimmer land, and **Arjuna is not glad**. A rested man lifts a tired one. For the first time in the war Arjuna is slow, because he admires. The arm. The man sits down and strews himself a bed of arrows **with his left hand** (7.118.17). Then a tired man with a sword, and a whole army crying "no".
- **Lines:**
  - Karṇa: "Tūbaraka! Fool! Belly! You who never learned weapons, do not fight, child, coward in battle!" (7.114.69, sense); "Go where those two Kṛṣṇas are: they will guard you in battle" (7.114.79, sense);
  - Kṛṣṇa: "Dearer to you than breath, Kirīṭin, here comes Sātyaki" (7.116.15, sense); Arjuna: "**It is not dear to me, great-armed one, that Sātyaki comes to me**" (7.116.26, sense); "And Jayadratha must be killed, and the sun hangs low" (7.116.31, sense);
  - Kṛṣṇa: "This is not even, Arjuna" (7.117.44, sense);
  - Bhūriśravas: "You have done a cruel deed, Kaunteya, that you cut off my arm when I was not looking, and was busy" (7.118.4, sense); Arjuna: "But the killing of a child, his weapon laid down, without car, without mail, of Abhimanyu, friend: what man of dharma would praise that?" (7.118.26, sense); "The love I have for Dharmarāja … that I have for you, elder brother of Śala" (7.118.29, sense);
  - Sātyaki: "**'Not to be killed, not to be killed!' you say to me, you men without dharma, who stand in dharma's coat**" (7.118.42, sense).
- **TURN@139** the tip of the bow. **HOOK@140** not glad. **HOOK@141** the arm. **QUIET@142** a bed made with one hand: the second bed of arrows of this war.
- **Neither lies.** The film gives each his whole argument and does not judge.
- **Mirror (5 s):** the same hair, the same foot, two generations before (7.119.13–14): a wordless flash; whole in S47.
- **Care:** the sword goes up; the crowd's faces come down. 118.15 not spoken.
- **Not CE:** a debate before the arrow (*0950, *0957); any answer of Bhīma to Karṇa (*0914, *0917).

**E40 · The sun does not hide (2:23–2:27)**
- **See:** one real sun at three heights: three hands above the mountain, one hand (red), one finger; it touches the mountain only in E41 (7.123.19). **Everybody looks at it**: Jayadratha, Karṇa, Duryodhana, Arjuna, Kṛṣṇa, a king in the west. They wish for it to set (7.120.43). Karṇa cannot lift an arm without pain, and holds three men. Banner: a silver boar falls like a flame. Now Kṛṣṇa speaks fast, and tells a father's story. One arrow, honoured every day with scent and garlands. **It takes the head as a hawk takes a bird from the tree-top** and carries it up, away from the noise, out of the war, over fields, to a flat stone by a river [place: DESIGN] where an old man says his evening prayer. Something falls in his lap. He does not notice. He finishes his prayer. **He stands up.**
- **Lines:**
  - Arjuna: "So drive the horses, Kṛṣṇa, that the sun may not set, that my word may be true" (7.120.5, sense);
  - Duryodhana: "Little is left of the day, best of men in the world" (7.120.12, sense); Karṇa: "I stand in battle now because one must stand, giver of honour; no limb of mine moves at all" (7.120.25, sense); "Victory rests on fate" (7.120.28, sense);
  - "I am Pārtha: stand!" "I am Karṇa: stand, Phalguna!" (7.120.70, sense);
  - Kṛṣṇa: "Dhanaṁjaya, cut off the head of the evil-minded Saindhava; the sun wants to go to Asta, best of mountains" (7.121.16, sense); the father, remembered: "Whoever makes my son's head fall upon the earth, his head too shall burst in a hundred" (7.121.22, sense); "So cut off Jayadratha's head, and drop it in Vṛddhakṣatra's own lap" (7.121.25–26, sense).
- **HOOK@143** three heights of one sun. **SET@145 (9)** the arrow. **QUIET@146** the river, the prayer, the mat. A father's curse, made of love, comes home.
- **Hidden [DESIGN]:** the third far shape, in the red haze before the horses (E57).
- **The ground:** the whole trick of the CE is that a head must not touch the earth by Arjuna's hand.
- **Care:** the head never in close view, never held up; the old man's end: hands, then the empty mat. 120.13 without a picture of fire.
- **NOT CE, item one of the QR video:** Kṛṣṇa hiding the sun; darkness; Jayadratha coming out to look; "there is the sun" (*1009, *1010, *1025; App. I no. 16). Duryodhana's own list of Kṛṣṇa's crooked deeds does not have it (9.60.28–37).

**E41 · It sets now (2:27–2:30)**
- **See:** his great vow is kept; the sun is not down yet; and the first thing he does is weep over his first teacher, whom his slow arrows have laid on the floor of a car. Then **one conch on the bull's note** (E26): a car with a high Suparṇa banner comes through the dust by itself, four horses that nobody has seen in this war, and Sātyaki rides it. Karṇa loses another car. Bhīma tells his brother what was said to him. Now, and only now, **the sun goes down** (7.123.19). Kṛṣṇa embraces him and shows him the field at walking pace, bright as if with painted cloths. For the first time today the white horses run right to left. A king jumps from his car.
- **Lines:**
  - Arjuna: "'Let this defiler of the family be sent to the other world'" (7.122.14, sense); "When Kṛpa taught me weapons long ago, he said to me: 'On no account, Kauravya, may you strike your teacher'" (7.122.24, sense);
  - Kṛṣṇa, of Karṇa: "Vāsava's spear burns with him, like a great meteor; it is honoured and kept for your sake" (7.122.33, sense);
  - Arjuna to Karṇa: "**I shall kill Vṛṣasena in battle while you look on**" (7.123.16, sense);
  - Kṛṣṇa: "By good luck, Jiṣṇu, your great promise has been brought to its end" (7.123.21, sense); Arjuna: "Yours is the load, Vārṣṇeya, yours is the victory, lord" (7.123.29, sense);
  - Yudhiṣṭhira: "By good luck I see you two" (7.124.3, sense).
- **HOOK@147** the note answered. **HOOK@148** a vow made while the last is still warm; paid in 3A. **QUIET@149** the field: the last red, a painted cloth. In 3B Gāndhārī will show the same field to Kṛṣṇa.
- **Same Hindi:** 122.14 = 2.66.29 (Vidura's word at a birth; Gāndhārī in the hall; now Arjuna).
- **The spear** is named here; from now on we count who remembers it.

### Act VII · Five lights of one night (2:30–2:52)

> **How this act works.** One night, five lights, in the order of the CE: **no light at all** (7.129) → **lamps in the hands of men on foot** (7.138) → **the light in the sky** (7.150–154) → **no lamp, only breath** (7.159) → **the moon, slowly, slowly** (7.159.42–46). Each light has its own lens and its own sound. Nobody has changed his clothes since the dawn of day 14.

**E42 · Shame; the dark; the oldest man in the war (2:30–2:33)**
- **See:** Duryodhana, face covered with tears. For twelve verses it is true shame, and the actor gets every one of them. Then he blames. The old teacher answers with the dice, for the third time, and says of himself what Bhīma said of him at noon. He will not take off his mail again. Karṇa counts his own side's crimes, poison, lac, dice, and offers them as proof that fate is against them. **Night. No lamp, no line, forty seconds**: gold, eyes, a horse's tooth; an army like the sky with stars (7.129.24). A black iron car with eight wheels. And Śaṃtanu's own brother falls on the night field, and nobody in the poem says a word.
- **Lines:**
  - Duryodhana: "How did the earth not give me a cleft, in the assembly of kings, me, fallen from right conduct, a traitor to my friends?" (7.125.17, sense);
  - Droṇa: "What other man in the world but me, a brahmin only in name, would do harm to them, who are like sons, always walking in dharma?" (7.126.17, sense); "I shall not take off my mail without having killed all the Pāñcālas" (7.126.32, sense); the message to his son: "Do as your father taught you: stand firm in kindness, in self-control, in truth, and in straightness" (7.126.34, sense);
  - Duryodhana: "Jayadratha, wanting to live, was going home; I held him back" (7.127.10, sense); Karṇa: "Fate, that does no other work, is awake while others sleep" (7.127.22, sense);
  - Aśvatthāman: "**Go, child, fight with others … It is not right, Haiḍimba, that a father be pained by a son**" (7.131.57, sense).
- **HOOK@151** the cleft in the earth. **QUIET@152** gold in the dark.
- **Hold this for 3A:** the last lesson a father sends his son is: be kind. And the man of the last night (10.8) says "go, child" to a boy whose own son he has just killed.
- **Bāhlīka:** he gave a kingdom away (2A, 5.147.27). The gold torque of S38 in the glow of a burning car. No line.
- **Not CE:** Droṇa's reason for the door left open; lamps before 7.138.

**E43 · Generals (2:33–2:35)**
- **See:** Yudhiṣṭhira answers every weapon of his teacher with the same weapon, one minute, his equal. Who taught him? Then three men who fight on one side say in one hour everything they think of each other. A sword half out between an uncle and a friend. **An hour later Karṇa's life is saved by the car of the man whose tongue he wished to cut** (7.134.51). In the dark, the two men of the last night stand face to face for the first time, and each says it.
- **Lines:**
  - Karṇa: "At him I shall loose the spear that does not fail, made by Śakra" (7.133.8, sense);
  - Kṛpa: "Kṣatriyas are heroes with their arms; the twice-born are heroes with speech; Phalguna is a hero with the bow; **Karṇa is a hero with wishes**" (7.133.23, sense);
  - Duryodhana: "Shame on me, the greedy, for whose sake all my kinsmen, worthy of happiness, never beaten, come to the last pain" (7.134.73, sense); "**You were born, great-armed one, for the killing of the Pāñcālas**" (7.134.79, sense);
  - Aśvatthāman: "The Pāṇḍavas are always dear to me, and to my father too … but not in battle" (7.135.1–2, sense);
  - Dhṛṣṭadyumna: "Before this night comes to its bright dawn, having killed your father, I shall send you too to the world of death" (7.135.31, sense);
  - Kṛṣṇa to Yudhiṣṭhira: "**He who was made for his destruction, he will kill him tomorrow**" (7.137.46, sense).
- **HOOK@153** two enemies in the dark. **HOOK@154** a day is named.
- **The word** *manoratha*, "the chariot of the mind", is a pun every Hindi ear hears.
- **Care:** 133.52 is his worst line of the night; he has just been told the truth.

**E44 · THE LAMPS (2:35–2:38)**
- **See:** one lamp. A king, gently, to men on foot. Then ten, a thousand, a hundred thousand, in one rising shot; and the same from the other side: seven lamps on each elephant, ten on each car, two on a horse's back. The light goes past earth and sky, **and the gods wake** (7.138.30). Then small things in that light: gold-worked mail that falls "like a net of stars"; a mace, and two armies that both believe one king dead (7.141.56–59). And Sahadeva with nothing left in his hands but a wheel: Karṇa, laughing, **touches him with the tip of his bow**, and turns away; the face in the lamplight.
- **Lines:**
  - Duryodhana, gently: "Put away, all of you, your best weapons, and take burning lamps in your hands" (7.138.12, sense);
  - Karṇa: "There is Arjuna, fighting hard with the Kurus: go there, Mādreya, or home, if you like" (7.142.15, sense).
- **SET@155 (8)** the lamps: IMAX. **QUIET@156** the lamp-bearers: they carry nothing to fight with. **HOOK@157** the second brother he lets live (K36). Nobody understands; the audience does.
- **Three heights of one light:** the bearer's face, the car, the sky.
- **Not CE:** lamps handed down by gods (*1165).

**E45 · Names, as at a svayaṃvara (2:38–2:40)**
- **See:** the lamps are thrown down. **Black screen, only names**, called out by kings as they strike (7.147.35). Then no sound at all, for the length of a breath (7.147.36). Then everything. Under burning lamps on the ground, own men kill own men; a father and a son (S42's [DESIGN] pair) stop in time. A blade of grass moves, and men run.
- **Lines:**
  - gods, Gandharvas, men: "Good luck be to Droṇa in battle!" (7.145.12, sense);
  - Duryodhana: "If I was to be left by you, you should not have told me then: 'We two shall beat the sons of Pāṇḍu in battle'" (7.147.5, sense).
- **HOOK@159** names in the dark. The herald of 1A called them out like this at Draupadī's svayaṃvara (A21): the CE makes the comparison itself.
- **Care:** 7.144.40–42 without a wound shown: two seconds each, faces.

**E46 · The boat of his kinsmen (2:40–2:45)**
- **See:** Kṛṣṇa names the spear, and in the next breath the boy. Arjuna hears both. **No one says it.** He comes, as he always comes, before the call is over: the tawny beard, the gold crown like a gateway, the eyes of the boy of 1B who carried them all over a mountain. He is glad to be asked. Then midnight: a duel of two men who, for an hour, are each other's only equal: a mountain that rains, a thumb, a cloud with a rainbow. A bolt with eight wheels, **caught in two hands** and thrown back (7.150.91). Alāyudha comes for Bhīma, and Ghaṭotkaca lets go of Karṇa for his father. Then red clouds, and the sky falls. "For the Bhāratas who sink so there is no island." **Karṇa alone stands there, taking the rain on his breast** (7.154.43). A whole army screams one sentence at him. He takes down what has been wrapped in one cloth, on three hooks, since E02, "laid by for heaps of years". It goes through the boy and **up among the stars**.
- **Lines:**
  - Yudhiṣṭhira: "The sound is heard without a break of your kinsmen crying, Pārtha, pierced by Karṇa's arrows, as of men without a protector" (7.148.22, sense);
  - Kṛṣṇa: "I do not think the time has come, sinless one, for you to meet the driver's son" (7.148.33, sense);
  - Kṛṣṇa: "**Ghaṭotkaca, my child, understand what I shall tell you.** The hour of your valour has come, and no one else's at all" (7.148.40, sense); "Be a boat for your kinsmen, who are sinking in the sea of battle" (7.148.41, sense); "**For this, Haiḍimba, men wish for sons: 'How shall he carry us over sorrow?'**" (7.148.48, sense);
  - Ghaṭotkaca: "Today I shall give the driver's son a battle in the night that people will tell of as long as the earth holds" (7.148.58, sense);
  - Sañjaya: "In that rout without bounds, when the quarters looked empty, Karṇa alone I saw there, king" (7.154.43, sense);
  - the Kurus: "**With the spear, Karṇa, kill the Rākṣasa today, quickly!**" (7.154.48, sense).
- **HOOK@160** the spear and the boy, one breath. **SET@163 (10)** the sky; the spear. **QUIET@164** a star that is not a star. No music, then only the Kurus' drums, and Karṇa's glad face with the knowledge behind it.
- **His last act:** he makes himself as big as the foot of Vindhya; and even dead he crushes a part of the king's army (7.154.61). In the film a mountain falls away from us.
- **Look:** not a monster for one shot. 7.150.4–10 is painted whole, on his father's shoulders and with the eyes we know [DESIGN]. Every shot that frightens is followed by one where he looks for his father's face.
- **[BRIDGE]:** Karṇa's hand goes once to his bare ear.
- **Not CE:** a whole akṣauhiṇī crushed (*1241); anyone telling him to grow.

**E47 · KṚṢṆA DANCES (2:45–2:49)**
- **See:** the hardest cut of all six films: from the boy's face to this. All weep. **He holds back the reins and dances, like a tree shaken by the wind** (7.155.3). No music explains him. We hold on Arjuna's face. Then the answers, one floor under the other: to Arjuna the reason; to Sātyaki, quietly, the heart. Then the cut to a king on the seat of his car, **wiping his eyes with both his hands** (7.158.25). Vyāsa stands on the road.
- **Lines:**
  - Arjuna: "This joy is too great, Madhusūdana, in the wrong place" (7.155.6, sense);
  - Kṛṣṇa: "Know that Karṇa is already killed in battle, Dhanaṁjaya" (7.155.12, sense); "**Devoted to brahmins, true of speech, one who does tapas, firm in his vows, and kind even to enemies: so Karṇa is called Vṛṣa**" (7.155.24, sense); "And now, let go by the gift of Śakra, Karṇa has come to be a man" (7.155.27, sense);
  - Kṛṣṇa: "For Ekalavya with his thumb not gods … could beat in battle, ever, Pārtha" (7.156.19, sense); "If Karṇa had not killed him with the spear in the great battle, I should have had to kill Bhīma's son Ghaṭotkaca" (7.156.25, sense); "for the setting up of dharma this is my promise, that does not pass" (7.156.28, sense);
  - Kṛṣṇa to Sātyaki: "**Thinking 'this is Phalguna's death', I had neither sleep nor joy in my mind, best of fighters**" (7.157.38, sense);
  - Dhṛtarāṣṭra: "And you, Gāvalgaṇi: how did this great matter pass you by, that you did not put it into his mind?" (7.157.18, sense);
  - Yudhiṣṭhira: "**The love I have by nature for Sahadeva, Janārdana: twice that love I had for Ghaṭotkaca**" (7.158.31, sense);
  - Vyāsa: "On the fifth day, child, the earth will be yours" (7.158.60, sense); "Where dharma is, there is victory" (7.158.62, sense).
- **TURN@165** he dances. **HOOK@166** the best portrait of Karṇa in the poem, by the man who plans his death. **QUIET@167** the answer to Sātyaki. **HOOK@168** twice that love.
- **The film gives both and solves nothing.** Kṛṣṇa's judgement on the boy (156.26–27) and the king's (158.27–32) stand side by side, as in the CE.
- **Recall (one):** the back of a boy on a mountain path (1B, 3.145). Ekalavya's hand: one second of A12.
- **Care:** 157.8 not spoken.

**E48 · THE SLEEP; the moon (2:49–2:52)**
- **See:** "a night of three watches, like one of a thousand". Men who will not leave the line and cannot stand in it. Arjuna's voice, high, over everything: he asks **both** armies. The weapon-noise stops from one side to the other like rain. **Ninety seconds from above, one slow move, only breath**: men in the nests of cars, on elephants' shoulders, horses that broke the even ground and sleep still yoked; two friends with a red thread, on two sides, an arm's length apart [DESIGN, S42]; **"like a wonderful picture on a cloth, made by skilled masters"** (7.159.40). Then red, then gold, slowly, slowly. The army wakes like a lotus wood. And an old man laughs at a king.
- **Lines:**
  - Arjuna: "**If you think it right, stop, soldiers; close your eyes here on the field of battle for a while**" (7.159.24, sense); "Then, when the moon has risen … you shall fight each other again, for heaven, Kurus and Pāṇḍavas" (7.159.25, sense);
  - Kaurava soldiers: "**Because you have comforted us we wish you good, Pārtha: good be to you! Get soon, hero, what is dear to your heart**" (7.159.33, sense);
  - Duryodhana: "You bear with them, because they were your pupils" (7.160.8, sense); Droṇa: "**Now, wanting victory, I must do a mean deed**" (7.160.10, sense); "Good luck to you, king!" (7.160.23, sense); "Skilled with dice, crooked, a gambler, a cheat … he will beat the Pāṇḍavas in battle!" (7.160.31, sense); "You are the root of this feud: so go you against Arjuna" (7.160.29, sense).
- **HOOK@169** he stops the war for the enemy too. **QUIET@170** the sleep: the still point of the film. **HOOK@171** the mean deed.
- **IMAX no. 3.** No score. The sound mix is breath, harness, a trunk moving dust.
- **Not CE:** nothing needs adding; most viewers will think we invented it.
- **Care:** second halves of 159.41–42 left out.

### Act VIII · The mail of truth: the fifteenth day (2:52–3:10)

**E49 · Teacher and pupil, the last time (2:52–2:55)**
- **See:** the driver of the sun makes the sky copper. An old king and an old king fall by two arrows in half a verse. Then a whole war **turns its face to the east and prays** (7.162.1): Karṇa's father rises on both sides. Swords make the sound of clothes beaten at a washing place. Through dust that is a second night, two cars. **All the fighters of both armies stop, to see it** (7.163.23). Whatever weapon the old man looses, the pupil undoes, laughing. There is no enmity in one frame.
- **Lines:**
  - Bhīma: "**The time has come for that for which a kṣatriya woman bears a son**" (7.161.7, sense);
  - Dhṛṣṭadyumna: "May he lose his sacrifices and good works … from whom Droṇa gets free today" (7.161.37, sense);
  - unseen voices: "The teacher is beyond the Pāṇḍava, and the Pāṇḍava beyond Droṇa: no one can see a gap between these two" (7.163.38, sense); "If Rudra made himself two and fought himself with himself, there a likeness could be found" (7.163.39, sense).
- **HOOK@172** the prayer. **SET@173 (8)** the duel. **QUIET@174** "he holds Arjuna back, **with love, smiling**" (7.163.33).
- **The clean fight:** seven men with clean hands and a list of the arrows nobody used (7.164.11–14): ten seconds. The CE puts it one hour before the lie, and says nothing.
- **Same Hindi:** 161.7 is his mother's message (5.88.74; 5.135.9), in her other son's mouth.
- **Recall:** two boys in a hermitage (A11), one second, when Drupada falls. He says no last word in the CE.

**E50 · "Where has that play of ours gone?" (2:55–2:58)**
- **See:** two men drive at each other and **laugh, without fear**: they grew up together (7.164.20–21). Whole, no cut away. Then the other side of the field: Kuntī's sons, frightened. Two cars standing side by side in the dust, twenty seconds. We see one by one: Arjuna turns his face away; the others nod; Yudhiṣṭhira says nothing. An elephant we know by its bell.
- **Lines:**
  - Duryodhana: "**Shame on anger, friend, shame on greed; shame on folly, shame on unforgivingness; shame on the kṣatriya's way, shame on the strength of the breast**" (7.164.23, sense); "I remember all those things that we two did in our boyhood" (7.164.25, sense);
  - Sātyaki: "**This is not the hall, king's son, nor the teacher's house, where we came together then, king, and played**" (7.164.27, sense);
  - Duryodhana: "Where has that play of ours gone, in boyhood, bull of the Śinis, and where from is this battle now? Time is hard to pass over" (7.164.28, sense);
  - Sātyaki: "If I am dear to you, king, kill me; do not delay" (7.164.31, sense);
  - Kṛṣṇa: "**Turn to the way to victory, leaving dharma, Pāṇḍava**" (7.164.68, sense); "If Aśvatthāman is killed, he would not fight: so I think. Let some man tell him that he is killed in the battle" (7.164.69, sense);
  - Bhīma, **with shame**: "Aśvatthāman is killed!" (7.164.72, sense).
- **HOOK@175** two friends. **TURN@176** leaving dharma. **HOOK@177** a big man who cannot look up; and Droṇa **does not shake from his firmness** (7.164.75).
- **Same Hindi:** 164.23cd = 12.7.5: after the war Yudhiṣṭhira will say Duryodhana's words.
- **Care:** the elephant's end in shadow and sound; its bell once more.

**E51 · "Killed. An elephant" (2:58–3:02)**
- **See:** the seers stand round an old man as people stand round a bed; **his father is among them** (7.164.87). He looks at one face. Then he turns to the only man on earth he trusts, and asks. The question is not given in the CE; we see lips. Kṛṣṇa, troubled, speaks quickly; Bhīma explains, like a boy. And Yudhiṣṭhira says it. **What covers the last word is his own voice, going down.** Then: a creak. A thud. **For the first time in this film we hear his wheels.** They cut the earth like everybody's.
- **Lines:**
  - the seers: "The battle you fought is against dharma. It is the hour of your death" (7.164.89, sense); "Lay your weapon down in the battle, Droṇa; look at us, who stand here together" (7.164.90, sense);
  - narration: from the Pāṇḍava's childhood on he had hoped for truth in him (7.164.96, sense);
  - Kṛṣṇa: "Save us from Droṇa. Untruth may be better than truth" (7.164.99, sense);
  - Bhīma: "In this world of men you are known as one who tells the truth" (7.164.104, sense);
  - Yudhiṣṭhira, **not clearly**: "…killed. An elephant" (7.164.106, sense).
- **HOOK@178** a father at the bedside. **TURN@179** two words; four fingers of air. **SET@181 (8)** his weapons do not come (7.164.118); **the yoke again**, the frame of E32: a man with a sword on the haunches of red horses.
- **NOT CE, item two of the QR video:** "aśvatthāmā hataḥ… naro vā kuñjaro vā", and a conch blown over it. Neither is in the CE; neither is even in Ganguli's text of this chapter. The CE has one word: *avyaktam*, "not clearly".
- **Not CE:** the list of permitted lies (*1310).

**E52 · "I lay my weapon down" (3:02–3:07)**
- **See:** a teacher lays an arrow on a pupil who was to him like a son; Sātyaki cuts it. The earth shakes, the horses weep. A big man takes hold of an old man's wheel and speaks **softly**; it is the worst cruelty of the day. The bow is put down on the seat, its string still drawn. He calls four names, and his son's. He sits down on the floor of the car and gives all beings freedom from fear. **Two suns** (7.165.40): with the five who see it, we see it. Cut to what the others see: an old man, sitting. A man climbs up with a sword. **Arjuna has been running since the first word**, arms raised.
- **Lines:**
  - Bhīma: "For one, for a son, having killed many … how are you not ashamed?" (7.165.31, sense); "And he lies fallen today: he you asked has told you" (7.165.32, sense);
  - Droṇa: "**Karṇa! Karṇa, great bowman! Kṛpa! Duryodhana! Make your effort in the battle: this I say again and again. Good be to you from the Pāṇḍavas! I lay my weapon down**" (7.165.33–34, sense);
  - Sañjaya: "Only we five, of human birth, saw then the great-souled one, joined in yoga, going the highest way" (7.165.42, sense);
  - Arjuna: "**Bring the teacher alive! Do not kill him, son of Drupada!**" (7.165.50, sense); the soldiers: "Not to be killed! He is not to be killed!" (7.165.51, sense);
  - Sañjaya: "Grey to the ears, dark, eighty-five years old, for your sake he moved in the battle like one of sixteen" (7.165.49, sense).
- **HOOK@182** the horses. **HOOK@183** the soft voice. **SET@185 (10)** one light, one sword, one man running. **QUIET@186** a red sun on the ground.
- **IMAX no. 4, and the quietest.** No choir. A turning wheel slows down and stops.
- **Same frame, third time:** the hand in the hair (2.60 in size and light; 7.117.53, a foot on a chest); and the yoke of day 14, when one arrow would have ended the man and Sātyaki cut it.
- **Care:** no gore. The hand, the running man, the sun. Nothing thrown is seen.
- **Not CE:** a spoken *Om* (*1331).

**E53 · The son does not know (3:07–3:10)**
- **See:** **Bhīma and Dhṛṣṭadyumna dance, holding each other** (7.165.63); an army runs, and calls to itself to stop. One man rides the other way, against the stream, smiling, asks a simple question, and nobody can answer him. An uncle tells it. Then a weapon and its cure in one speech. In the west, before that weapon comes, the longest silence of five brothers: Arjuna does not raise his voice.
- **Lines:**
  - Aśvatthāman: "**Why does this army run, as if afraid, Bhārata?**" (7.165.90, sense); Duryodhana, **with shame**, to Kṛpa: "Tell him all, good be to you, how this army has run" (7.165.96, sense);
  - Kṛpa: "Bhīmasena, with shame, said to your father: 'Aśvatthāman is killed'; **and your father took note of it**" (7.165.113, sense); "his arms raised, in haste, saying again and again: 'Bring the teacher alive'" (7.165.122, sense);
  - Aśvatthāman: "But that he, going in dharma, had his hair seized, while all the armies looked on: that cuts my vitals" (7.166.23, sense); "**For this, tiger of men, men wish for a son**" (7.166.30, sense); "Death in the battle, running away, the laying down of weapons, begging the enemies, going for refuge: these are the ways to quiet the great weapon" (7.166.48–49, sense);
  - Arjuna to Yudhiṣṭhira: "'This Pāṇḍava has every dharma, and he is my pupil; he will not speak falsely': such trust he put in you" (7.167.34, sense); "**You put on the mail of truth, and went into untruth**" (7.167.35, sense); "And I, wanting the kingdom, stood aside while he was being killed" (7.167.49, sense).
- **HOOK@187** a question. **HOOK@188** the sentence that sent Ghaṭotkaca (148.48), in another son's mouth. **HOOK@189** the mail of truth.
- **The CE's own knot:** we **saw** one unclear half-line; here we **hear** Kṛpa tell a second, loud sentence (165.116). Nobody corrects him. A lie grows when it is told on.
- **Recall:** Aśvatthāman's birth-neigh and a father's thousand cows (167.28–29): voice only.

### Act IX · The man who walks before (3:10–3:22)

**E54 · "The highest dharma is hard to know" (3:10–3:13)**
- **See:** no one moves. Bhīma answers like a man who has been hurt and wants to hurt. The killer answers for himself: born from the fire for this one deed, and **his fever is not gone**. Arjuna can only say one word, three times. Sātyaki lifts a mace; Bhīma plants his feet and **stops him at the sixth step**. The youngest asks pardon for everyone.
- **Lines:**
  - Bhīma: "We are tormented by fear, and you cut our vitals with speech, like one who strews salt on the wound of the wounded" (7.168.14–15, sense);
  - Dhṛṣṭadyumna: "That you, who follow dharma, call me guru-killer: **for that I was born, the Pāñcāla's son, from the fire**" (7.168.28, sense); "Even now that I have cut off his head, my fever is not gone" (7.168.34, sense);
  - Arjuna: "Shame! Shame! Shame!" (7.169.7, sense);
  - Dhṛṣṭadyumna: "By adharma Bhīṣma was killed …, and Bhūriśravas by adharma, by you, who know dharma" (7.169.37, sense); "**The highest dharma is hard to know; and adharma, very hard to know**" (7.169.39, sense);
  - Sahadeva: "Forgive Pārṣata, and let Pārṣata forgive you; **we are the ones who ask forgiveness: what else is there but peace?**" (7.169.53, sense).
- **HOOK@190** the fever. **HOOK@191** the thesis of all six films: given to the killer, laughing, with the deed on his hand. Nobody in the frame answers. **QUIET@192** Sahadeva.
- **Care:** 169.30 not spoken; 168.35 only for Ekalavya's debt, if at all.

**E55 · A hundred thousand men get down (3:13–3:17)**
- **See:** lights in a clean sky, balls of black iron, wheels like rings of the sun. **The rule must be seen before it is said:** each arrow shot upward makes two lights (7.170.21). The Truthful, in the middle of it, defends his lie: not one word of excuse, a list; under each item one shot we remember. Then Kṛṣṇa with raised arms. Iron falls on earth, all over a plain, like hail; then nothing. **One man still stands on his car**: all of it comes down on him. Two men lay down their weapons and **walk into the fire**. They pull him out by force.
- **Lines:**
  - Yudhiṣṭhira: "**Having crossed the sea of Bhīṣma and Droṇa … I shall sink with my people where there is no water: in the hoof-print that is Droṇa's son**" (7.170.29, sense); "he by whom that boy, Saubhadra, not skilled in battles, was given to be killed" (7.170.31, sense); "who said no word when Kṛṣṇā, gone to the hall, asked her question" (7.170.32, sense);
  - Kṛṣṇa: "**Quickly lay down your weapons, and get down from your beasts!**" (7.170.38, sense); "But those who fight against it, even in their mind, all of them it will kill" (7.170.42, sense);
  - Bhīma: "No one here must in any way let go his weapons!" (7.170.45, sense);
  - Kṛṣṇa: "What is this, son of Pāṇḍu? Though you are held back, Kaunteya, you do not turn from the fight!" (7.171.15, sense);
  - Aśvatthāman: "This weapon does not come back, king; it cannot be used twice" (7.171.27, sense).
- **HOOK@194** the hoof-print. **SET@195 (9)** iron on the ground. **QUIET@196** a clean sky, a kind wind; horses and fighters glad (7.171.20–21).
- **Rhyme:** on the first morning four brothers walked weaponless between the armies (6.41). Here everybody does. The only battle of the war that is won by laying down weapons.
- **The Lord who quiets it bears the weapon's own name.** Nobody says so.
- **Care:** 170.28 without detail.

**E56 · "All this is false!" (3:17–3:19)**
- **See:** the last fire: the sun does not warm; water heats and the creatures born in it find no peace. Brahmā's weapon: "as in a moment that dark grows quiet". **A field of ash, wide and still**, a whole akṣauhiṇī that nobody can recognise any more (7.172.34); and out of it one clean car, two men, and a sound of two conchs. A son lays down his bow, jumps from his car, runs. He runs into Vyāsa.
- **Lines:**
  - Dhṛtarāṣṭra: "Never before was there such a rough word of Bībhatsu's" (7.172.8, sense); Sañjaya: "A split had come inside him; he remembered his sorrow" (7.172.11, sense);
  - Aśvatthāman: "**Shame! Shame! All this is false!**" (7.172.42, sense); "Why did it not kill these two, who have the nature of mortals, Keśava and Arjuna?" (7.172.49, sense);
  - Vyāsa: "These two seers, highest among the old gods, are born, age after age, for the ordering of the world's way" (7.172.81, sense).
- **HOOK@198** the third man who lays his weapon down today: the father (165.34), an army (170.59), the son. Only his is laid down in despair. He bows, and **thinks much of Keśava** (7.172.91).
- **Mirror (10 s):** an old seer on a mountain, arms raised, dries himself in the wind (7.172.52–53); whole in S48.

**E57 · The man who walks before (3:19–3:22)**
- **See:** evening. A golden car with nobody in it. Arjuna on foot. He has something to ask, and he asks it like a child who has kept it all day. **While he speaks we go back to three shots we have already seen**: the heat at the edge of the frame in E30, the line in it when he came back to himself, the red haze of E40. This time we see what was there: **a back, a burning spear, feet that do not touch the ground.** Everything we took for the greatest day of the greatest archer: he walked behind.
- **Lines:**
  - Arjuna: "**In the battle, while I was killing the enemies with a flood of clean arrows, I saw a man going before me, bright as fire**" (7.173.4, sense); "He does not touch the ground with his feet, and he does not let go the spear" (7.173.6, sense); "**All the enemies he has broken people think broken by me.** The armies are burnt by him; I burn them after him, from behind" (7.173.7, sense); "Tell me this, blessed one: who is that highest of men?" (7.173.8, sense);
  - Vyāsa: "You have seen Śaṁkara, Pārtha" (7.173.10, sense); "**That Śiva, child, full of fire, goes before you**" (7.173.14, sense); "He is Time, he the Ender, Death; he Yama, night and days" (7.173.67, sense);
  - Vyāsa: "**Go, fight, Kaunteya. There is no defeat for you, who have for counsellor and guard, at your side, Janārdana**" (7.173.106, sense).
- **QUIET@199** an empty golden car. **HOOK@200** a man before me. **HOOK@201** three shots, seen again.
- **END@202:** one before him, one beside him; and the man who has both weeps. Far ahead a back of light goes toward the sixteenth day, **four fingers above the earth** [the height: DESIGN]. Behind them, for the first time in the film, a king's wheels creak. Black.
- **Why this ending:** the wheel of E01 has come down; this man has not. And the word of the first morning of the war, *be only the occasion* (6.33.33), said by a tired man on a car at noon (7.94.2), is at last seen by the one it was said to.
- **Mirrors:** the child with five tufts of hair on a mother's lap, who stops a god's arm (7.173.59–63), and a few of his names: ten seconds and one line; whole in S49.
- **Care:** his companions (173.12–13) not shown. His face is never shown: a back, light, a spear.

## 5. Character introduction plan

These are the faces new in 2B, or seen here for the first time at full size. Those carded in 1A, 1B or 2A keep their card. The marker is a CE detail (or, where marked, a [DESIGN] sign from the registers) that makes the face easy to find again.

| Character | First on screen | Introducing deed | Name card | Marker |
|---|---|---|---|---|
| Sumitra | E01 · DR-01-01 (a pair of hands on reins, days before we need him) [DESIGN] | "This is too great a load" (7.35.3) | सुमित्र · अभिमन्यु का सारथि | Thumbs scarred by reins [DESIGN] |
| Vṛṣasena | E05 · DR-02-02 | Holds a breaking army alone | वृषसेन · कर्ण-पुत्र | A golden peacock on the banner (7.80.16–17) |
| Satyajit | E07 · DR-02-06 | Is left behind to guard the king | सत्यजित् · पांचाल | Grey, broad, quiet [DESIGN] |
| The five of the oath | E06 · DR-02-04 | Five brothers whose names begin with *truth* | one caption for all five | Grass clothes, bowstring belts (7.16.22–24) |
| Bhagadatta | (carded in 2A); at full size E11 · DR-03-03 | Throws a goad that is a weapon | — | A white parasol on a dark elephant |
| Śakuni's two brothers | E12 · DR-03-07 | Fall to one arrow on one car | none: "Śakuni's brothers" | "Alike to look at" (7.29.11) |
| Karṇa's three brothers | E02, behind him; E12 · DR-03-10 | Fall before his eyes | none | Adhiratha's nose, plain good mail [DESIGN] |
| The red princes | E13 · DR-04-02 | A wheel of one colour | none | Red clothes, red flags, gold garlands (7.33.13–14) |
| Lakṣmaṇa | (carded in 2A); E13, E18 · DR-05-05 | Rides at the head of the wheel | — | "Good to look at" |
| Bṛhadbala | E19 · DR-05-07 | One of the six; falls | बृहद्बल · कोसल | — |
| Duḥśāsana's son | E20 · DR-05-09 | Gets up first | none: the CE gives no name | His father's jaw [DESIGN] |
| Dāruka | (seen in 1A, 2A); E26 · DR-07-03 | Is told a secret at midnight | दारुक · कृष्ण का सारथि | — |
| Dāruka's younger brother | E35 · DR-12-03 | Answers laughter with jokes on a car | none: the CE gives no name | One gold ring in the ear [DESIGN] |
| Śrutāyudha | E30 · DR-08-06 | Throws what should not be thrown | श्रुतायुध · नदी का पुत्र | River-pearls, sea-green cloth [DESIGN] |
| Durjaya, Durmukha | E24 (at one fire, laughing together) [DESIGN]; E38 · DR-16-03, 16-04 | Say yes, and go | दुर्जय; दुर्मुख | The one who jokes; the one who looks angry and is gentle [DESIGN] |
| Vikarṇa | (carded in 1A); E33, E38 · DR-16-07 | Falls as the last of seven names | — | The face of the one who stood up (2.61) |
| Bhūriśravas | (carded in 2A); at full size E39 · DR-17-05 | Lifts a tired man | — | The sacrificial post on his banner |
| Vṛddhakṣatra | E40 · DR-18-05 | Prays at evening | none: he is named in Kṛṣṇa's words | A flat stone by a river [DESIGN] |
| Somadatta | (seen in 2A); E43 · DR-22-01 | Comes back to fight after a faint | सोमदत्त | — |
| Bāhlīka | (seen in 1A, 2A); E42 · DR-21-01 | Runs up to save his son | — | The old gold torque |
| Añjanaparvan | E42 · DR-20-06 | A giant boy beside his father | अंजनपर्वा · घटोत्कच-पुत्र | Black as collyrium (7.131.44) |
| Alāyudha | E46 · DR-24-05 | Comes to settle an old debt | अलायुध · राक्षस | One white eyebrow [DESIGN] |
| The seers | E51 · DR-26-10 | Stand between burning cars | none | Thin old men in bark; no glow [DESIGN] |
| The man who walks before | E30, E40 (unmarked); E57 · DR-29-06 | Goes in front | none | A back, a burning spear, feet above the ground (7.173.4–6) |

Rules:
- Name cards appear in Devanagari, with one CE epithet and nothing else.
- A character seen only once (MENTION) gets a caption, not a card.
- **On the field a banner is a name card.** The nine flags of 7.80 are shown once, in twelve seconds (E33); from then on every man can be found by his flag, even at night.
- Of the brothers who fall to Bhīma on day fourteen only Durjaya, Durmukha and Vikarṇa are named. The number spoken is the CE's: thirty-one.
- Two men of one name are never both named on screen (Vṛddhakṣatra; Śrutāyus; Vinda and Anuvinda; Alambusa).
- The five sons of Draupadī are captioned together again (E34), as in 2A: they are needed in 3A.

## 6. Told tales: mirrors in the film, full stories in the series

In the film a told tale appears only at the moment the CE tells it. Two styles are used:
- **inlay** (`STY_INLAY`) for tales about other people;
- **memory** (live action, memory grade) for what a person tells of their own life.

| Mirror in the film | Where | Length |
|---|---|---|
| The blind king tells the deeds of Kṛṣṇa (finished shots of 1A, 1B and 2A in his grade) | E04 | 40 s |
| Jayadratha's boon: a man in cold water (**memory**, from B20) | E17 | 5 s |
| The Earth asks for her son's life | E11 | 10 s |
| A river asks for her son's life | E30 | 8 s |
| Five pairs of hands pass one mail on | E31 | 10 s |
| What Bhīma remembers on hoof-beats (shots of 1A and 1B; **memory**) | E38 | 90 s |
| The same hair, the same foot, two generations before | E39 | 5 s |
| A father sets his son on a throne, and curses out of love | E40 | 20 s |
| Under each item of Yudhiṣṭhira's list, one shot we remember | E55 | 40 s |
| An old seer on a mountain, arms raised | E56 | 10 s |
| A child on a mother's lap who stops a god's arm; a few names | E57 | 10 s |

### Series table (checked by the script)

These cards are not in the theatrical cut, or appear there only as a mirror. The episode numbers carry on from 2A (S32–S43).

| Ep | Episode | Cards |
|---|---|---|
| S44 | The blind king's hymn: the deeds of Kṛṣṇa (7.10) | DR-01-08 |
| S45 | The Earth's son: the goad of Vaiṣṇava (7.28.22–35) | DR-03-05 |
| S46 | The mail that passed through five hands (7.69.49–67) | DR-09-05 |
| S47 | Śini and Somadatta: one svayaṃvara, two generations (7.119) | DR-18-03 |
| S48 | Two birds on a fig tree: Nārāyaṇa on Mount Maināka (7.172.51–90) | DR-29-04 |
| S49 | The man who walks before: the hymn of the thirteenth night, Śiva's names and deeds (7.57.48–59; 7.173, whole) | DR-29-08, DR-29-09 |

- The CE decides the length: these are short tales, so the episodes are short.
- **As written (29 Dec):** S44 39:25, S45 17:35, S46 19:10, S47 24:05, S48 31:30 (it goes on to 7.172.90), S49 55:40 (it opens with the hymn that E27 leaves without words, and has the whole of 7.173). Together 187:25.
- S48 and S49 come out only **after** the film: they tell what its last scene shows.
- S47 is best released just before the film. The audience then knows, when a foot strikes a chest in E39, what it is.

### Deferred table (checked by the script)

2B defers nothing and receives nothing.

## 7. CE knots: decisions to lock before the screenplay

| Where | The knot | Proposed staging |
|---|---|---|
| E02 · DR-01-03 | Karṇa and Bhīṣma met alone, with the secret (6.117); now by day before the army, no secret (7.3–4) | Both. The first private, the second public; only Bhīṣma's look joins them |
| E03 · DR-01-06 | The death is told first (7.7–7.9), then the five days | As the CE has it: garland, cut, a king on the floor |
| E09 · DR-02-10, 02-12 | Kṣatradeva falls (7.20.44) and rides again (7.22.18) | He is not named when he falls |
| E17 · DR-05-01 | Jayadratha's boon: the god in person (3.256), or the end of a dream (7.41.11–17) | B20 has shown the first. Here one line, no new picture |
| E26, E28 · DR-07-02, 07-08 | Nobody slept (7.56.7); Yudhiṣṭhira had slept well (7.58.7) | The bards wake a man who is not asleep: a face, no line |
| E27 · DR-07-07 | Arjuna won the Pāśupata in the forest (3.41); he must see it again (7.57) | The dream gives it back to his memory (57.78) |
| E26, E41 · DR-07-03, 19-02 | Kṛṣṇa does not fight; he has his own car armed | Both true: the car comes, and another man fights on it |
| E28, E34 · DR-07-10, 11-08 | Sātyaki is told to guard the king and nothing else; the king sends him away | The heart of that hour. He says so himself (E35) |
| E35 · DR-12-06, 13-01 | He leaves Kṛtavarman behind (7.88.53); he turns back and beats him (7.91) | Once, on screen |
| E38 · DR-16-07 | "Thirty-one" brothers (7.112.36; 7.122.86); the lists give thirty-two | "इकतीस", as spoken |
| E38, E44 · DR-16-07, 22-03 | Vikarṇa and Citrasena fall (7.112.30); both are named among the living (7.139.17) | Vikarṇa stays dead. Citrasena is not named when he falls |
| E42, E43 · DR-21-01, 22-01 | Somadatta falls (7.132.8–10), then fights and dies (7.137.33) | He faints first, and dies later |
| E44 · DR-22-06 | Karṇa spares Sahadeva for "Kuntī's word", which the blind king learns only after the war | We see it. Sañjaya does not say it aloud in the film |
| E46, E47 · DR-23-07, 25-03, 25-06 | Kṛṣṇa on Ghaṭotkaca: "always devoted to you" (7.148.36); "a hater of sacrifice" (7.156.26–27). Yudhiṣṭhira: "dear to me, and I to him" (7.158.32) | All three are spoken. The film does not judge |
| E46 · DR-24-02 | *vikaca* (7.150.7): "hairless" or "with hair open" | The bald head of his name, as the register has it |
| E48 · DR-25-09 | The war was set for the new moon (5.140.18); on this night the moon rises late and pale (7.159.42–46; 7.161.1) | The late moon is shown. Nobody counts days aloud |
| E51, E53 · DR-26-12, 27-08 | One unclear half-line (7.164.106); in Kṛpa's telling a second, loud sentence (7.165.115–116) | We **see** the first and **hear** the second |
| E52 · DR-27-05 | Light, sword, then Arjuna's cry (7.165.39–52); in Kṛpa's telling the cry comes first (7.165.121–122) | The light has gone before either. Cry and run at the same time as the hand |
| E53, E55 · DR-27-10, 28-10 | The weapon comes "with its calling back" (7.166.42); it cannot be used twice (7.171.27) | Once only |
| E55 · DR-28-07 | 7.170.35, a hard verse inside a bitter list: perhaps the one true debt | Spoken like the rest; not explained |
| E57 · DR-29-06 | "Kṛṣṇa" in 7.173.8 is a vocative to Vyāsa (Kṛṣṇa Dvaipāyana) | The Hindi says "भगवन्" there, so that nobody turns to look at the wrong man |

## 8. Deliberately not shown (for the QR verification video)

| Popular version | What the CE says | Card |
|---|---|---|
| **Kṛṣṇa hides the sun; Jayadratha comes out to look** | A red, hurrying, real sun (7.120.43; 7.121.15–16, 45); it sets at 7.123.19. The trick is *1009, *1010, *1025; App. I no. 16. Duryodhana's own list of Kṛṣṇa's crooked deeds (9.60.28–37) does not have it | DR-18-05 |
| **"Aśvatthāmā hataḥ… naro vā kuñjaro vā"; a conch over the last word** | One half-line, all of it "not clearly" (7.164.106). The famous words are neither in the CE nor in Ganguli's text of this chapter | DR-26-12 |
| Dhṛṣṭadyumna kills a living, praying man | "Of one whose life was gone" (7.165.47); the light has left first (7.165.39–41) | DR-27-04, DR-27-05 |
| Droṇa dies with *Om* on his lips | *1331. He calls three names, wishes them good, and cries his son's name (7.165.33–35) | DR-27-04 |
| Abhimanyu learned the wheel in the womb; his mother fell asleep | *0259. "My father taught me" (7.34.19); "I had not taught him the way out" (7.50.21) | DR-04-03, DR-06-01 |
| Karṇa cuts the boy's bow from behind | "As he was shooting" (7.47.31), on Droṇa's advice | DR-05-08 |
| Abhimanyu's thirst and long last speech; both cousins die | App. I no. 7; *0330. He says nothing; Duḥśāsana's son lives (7.48.10–14; 8.4.14) | DR-05-09 |
| Abhimanyu speaks of Draupadī's cloths | App. I no. 6 | DR-04-08 |
| Vyāsa comes that night with sixteen kings and the birth of Death | App. I no. 8 | DR-05-11 |
| Arjuna cuts the cloth that holds up Bhagadatta's eyelids | *0224–*0226. One arrow in the elephant, one in the old king's heart (7.28.37–43) | DR-03-04, DR-03-06 |
| Bhīma under the elephant's belly | *0188–*0189 | DR-02-15 |
| Jayadratha is hidden, a coward | He asks for leave to go home, and is kept (7.52; 7.127.10). On the field he fights (7.121.11–12) | DR-06-04, DR-20-01 |
| Swans, lotuses and fish in Arjuna's lake; Nārada comes to look | *0538 | DR-10-03 |
| Arrows between Duryodhana's nail and flesh; he runs | *0552. The palms of his hands (7.78.29) | DR-10-08 |
| A chart of every hero's banner | App. I no. 5. Nine flags and the ape (7.80) | DR-11-01 |
| "The pupil follows his teacher's road" | *0604. "Your teacher ran away" (7.88.25) | DR-12-04 |
| Bhīma throws eight cars | *0795 | DR-15-04 |
| Bhīma mourns Vikarṇa: "you stood for dharma" | *0880–*0882. The last of seven names (7.112.30) | DR-16-07 |
| Bhīma answers Karṇa's insults | *0914, *0917. He is silent, and tells his brother later (7.123.2–6) | DR-17-02 |
| A long debate on dharma before the arm is cut | *0950, *0957. The debate comes after (7.118.3–30) | DR-17-05 |
| Lamps handed down by gods | *1165. Foot-soldiers put down their weapons and take lamps, gladly (7.138.12–13) | DR-22-02 |
| Ghaṭotkaca is told to fall on the enemy; a whole akṣauhiṇī is crushed | *1241. Nobody tells him; "one part" of the army (7.154.60–61) | DR-24-08 |
| "No sin in untruth to women, in marriage…" | *1310. One verse only (7.164.99) | DR-26-11 |

## 9. If a shorter cut is needed (to 3h06)

These trims keep every MAIN card: a cut card becomes a line or a caption, and stays placed. Total: −16 min. Run the checker after any trim; the beat rules must still hold. Nearly all of them are in the second half, so the interval moves to 48%.

| Trim | Saves |
|---|---|
| E05: Bhīma's and Śalya's maces as one shot (the pair returns in 3A) | 1 min |
| E12: Nīla and the mixed fight as banners | 1 min |
| E29: the first wall and the elephants become part of the map shot | 1 min |
| E30: the river's son as one throw and one return | 1 min |
| E34: the five boys and the jar as captions | 1 min |
| E35: Sātyaki's arming goes; the horses' water stays | 1 min |
| E36: Droṇa's noon (three fathers and sons) as one shot | 1 min |
| E37: the king's counting to half | 1 min |
| E38: five bouts become three | 1 min |
| E41: the new cars go; the conch and the field stay | 1 min |
| E43: Droṇa and Yudhiṣṭhira's weapons as one exchange; one quarrel instead of two | 1 min |
| E45: the ring round Sātyaki goes | 1 min |
| E46: Alāyudha as one shot | 1 min |
| E49: the fall of the two kings and the four pairs as one shot | 1 min |
| E54: Sātyaki's and Dhṛṣṭadyumna's words to one exchange | 1 min |
| E56: the weapon of fire as one shot | 1 min |

**Never trim:**
- the cold open, and the silent wheel;
- "Are you alive?", and the garland;
- any minute of E14–E23;
- Subhadrā's list; the green bed; the flowers in the dream;
- the house of arrows;
- the conch without the bow;
- the tip of the bow; Vikarṇa;
- the sun, and the father's lap;
- Duryodhana's shame;
- the lamps; the spear; the dance; the sleep;
- Duryodhana and Sātyaki;
- any minute of E51–E53;
- "Lay down your weapons";
- the last scene.

## 10. Beat map

The minute-by-minute table, the hook list and the per-sequence continuity checklist (sets and characters from the 05 registers) are generated in `generated/BEAT_MAP_2B.md`.
