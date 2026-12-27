# Film 2A · धर्मक्षेत्र (Udyoga + Bhīṣma)

**Story Design Document · v1 · 26 Dec 2026.** This is the design of the third theatrical film, sequence by sequence, built only from the scene spines in `01_Research/07_Scene_Spine_P05-18/` (BORI CE). The screenplay comes next and will follow this document.

- **Title:** "धर्मक्षेत्र" is a **working title**: the first word of the Gītā (6.23.1). The other choice is "शरशय्या". The Captain decides.
- **Running time:** 3h22 (202 min), with the interval at 1:47. The locked plan says about 3h20 (`00_PLAN_P05-18_FILMS.md`). Section 9 has a trim list down to 3h08.
- **How it is checked:** `python3 -I tools/check_story.py` reads the three tables in this file (sequences, series, deferred), then checks three things:
  - every card of the Udyoga and Bhīṣma spines is placed;
  - the minutes add up;
  - the beat rules hold.
- **What the check writes:** the minute-by-minute map `generated/BEAT_MAP_2A.md` and the chart `generated/INTENSITY_2A.svg`.
- **Cards:** every scene names its spine card IDs. Only the "Lines (CE)" of those cards may be spoken. Anything written to join scenes is [सेतु]/[BRIDGE]: it adds no event, no result and no fact.
- **Sequence IDs:** `C01`–`C48` (1A = A, 1B = B, 2A = C). Series episodes run on from S32.

![2A beat/drop map](generated/INTENSITY_2A.svg)

---

## Captain ke liye: ek nazar mein

**Kahani ek line mein:** yuddh rokne ki har koshish ho jaati hai, aur har koshish ko woh log dekhte rehte hain jo use bacha sakte the. Phir das din tak ek boodha aadmi apne hi pote-parpoton se ladta hai, aur unhein khud bata deta hai ki use kaise maarna hai.

**Film ka dhaaga: "dekhna" (आँख).** CE mein 2A ka lagbhag har bada mod aankh par hai:
1. Vyāsa andhe raja ko aankhein dene ko kehte hain; woh mana kar deta hai (6.2.6–7). **Film yahin se khulti hai.**
2. Kṛṣṇa jaagte hain aur pehle Arjuna ko dekhte hain (5.7.8).
3. Yudhiṣṭhira: "unhone mujhe dekhte hue dekha" (5.31.13), yaani apni hi chuppi.
4. Draupadī: "Pāṇḍu ke bete dekhte rahe" (5.80.24).
5. Dhṛtarāṣṭra: "mujhe aankh waalon se jalan hoti hai" (5.69.1).
6. Sabha mein hansi: raja aankhein band kar lete hain; chaar log aur rishi dekhte hain (5.129.12–13).
7. Arjuna do senaon ke beech dekhta hai, aur baith jaata hai (6.23.25–47). **INTERVAL.**
8. "Main tumhein divya aankh deta hoon" (6.33.8).
9. Śikhaṇḍin: "is duniya ko achchhi tarah dekh lo, Bhīṣma" (6.104.47).
10. Bhīṣma ki band aankhein khulti hain, aur woh Karṇa ko pyaar se dekhte hain (6.117.4–6). **Film yahin band hoti hai.**

Yaani film ek aankh se shuru hoti hai jo khulna nahi chahti, aur ek aankh par khatm hoti hai jo khulti hai. Yeh jod hamara hai; har beat CE ka hai.

**Doosra dhaaga: karz (ऋण).** Kṛṣṇa par Draupadī ki pukaar ka karz hai (5.58.21). Bhīṣma, Droṇa, Kṛpa aur Śalya, chaaron kehte hain: "aadmi dhan ka daas hai" (6.41.36, 51, 66, 77). Bhīṣma marne ke din kehte hain ki aaj main tumhare ann ka karz chuka doonga (6.105.27). Karṇa: "maine Duryodhana ka dhan khaaya hai" (6.117.22). Jo log adharma ke saath khade hain, woh sab karz mein khade hain.

**Dhaancha:**

| Hissa | Samay | Kya hota hai | Oonchai |
|---|---|---|---|
| Shuruaat | 0:00–0:03 | Andha raja aankhein lene se mana karta hai; title | |
| Ank 1: Kiski taraf? | 0:03–0:16 | Virāṭa ki sabha, Dvārakā mein sirhana aur pairon ki taraf, Śalya ka vachan | |
| Ank 2: Do gharon ke beech Sañjaya | 0:16–0:37 | Paanch gaon, jaagti raat, "tab use pachhtaava hoga", **Karṇa hathiyar rakh deta hai** | |
| Ank 3: Kṛṣṇa khud jaate hain | 0:37–1:08 | Draupadī ke baal, Vidura ka ghar, **sui ki nok**, baandhne ki saazish, **hansi** | 9 |
| Ank 4: Karṇa se do baar poochha gaya | 1:08–1:36 | Kṛṣṇa, phir Kuntī; do senapati; Ulūka; "aadha rathi"; Ambā; "palak jhapakte" | |
| Ank 5: Maidan | 1:36–1:47 | Yuddh ke niyam, pehli subah, shankh | |
| **INTERVAL (1:47)** | | **Arjuna dhanush chhodkar rath mein baith jaata hai** | 9 |
| Ank 6: Gīt | 1:47–2:02 | "Bhīṣma maare gaye"; Gītā; **kaal ka roop**; "jaisa chaho waisa karo" | 10 |
| Ank 7: Pehle saat din | 2:02–2:35 | Yudhiṣṭhira paidal; Uttara; **chakra**; das bete; sangeet ki raat | 9 |
| Ank 8: Aathwan aur nauwan din | 2:35–2:57 | Irāvat; sone ke deepak; **chaabuk**; **Bhīṣma ka tambu** | 9 |
| Ank 9: Daswan din aur shayya | 2:57–3:22 | "Yeh Śikhaṇḍin ke baan nahi hain"; **girna**; takiya; paani; **Karṇa** | 10 |

**Bore na ho, iske liye jaanche gaye niyam** (script khud jaanchta hai):
- Har 12 minute ke andar ek hook. Asal mein sabse lamba faasla 6 minute hai.
- Har bade action ke baad 8 minute ke andar ek shaant pal.
- Interval 53% par.
- Aakhiri 30 minute mein film ki sabse oonchi teevrata aati hai, aur kahin 4 minute ki dheel nahi hai.
- **Har yuddh ke din ki ek hi yaad:** 1 Uttara · 2 dost · 3 chakra · 4 pehle bhai aur pehli raat · 5 Sātyaki ke das bete · 6 "Bhīma kahan hai?" · 7 Yudhiṣṭhira ka krodh · 8 Irāvat · 9 chaabuk · 10 girna. Das din das alag scene lagenge, ek hi ladaai nahi.

**Lambaai:** 3h22. Isse chhota chahiye to section 9 mein 14 minute ki kataut likhi hai (3h08 tak).

**Captain ke faisle (jaldi nahi, screenplay ke saath-saath):**
1. Naam: धर्मक्षेत्र ya शरशय्या.
2. Kya 2A mein ek hi Sanskrit line boli jaaye: 6.23.1, andhe raja ke mukh se? (Meri salaah: haan.)
3. Sui ki nok waali line poori sirf ek baar, bhari sabha mein (5.125.26)? (Meri salaah: haan.)
4. Karṇa ko raaj dete waqt Kṛṣṇa ki ek baat (5.138.15) film mein rakhein ya nahi? (Meri salaah: chhod dein; QR video mein bata dein.)

---

## 1. The central story

**Whose film:** Bhīṣma's. He is the oldest man in every room of the first half and the target of the second. Round him stand three men who are asked to choose: Arjuna, Karṇa, Duryodhana.

**The question the audience carries:** *They all see it coming. Why does nobody stop it?* And after the interval, when we already know that Bhīṣma falls: *Who will do it, and what will it cost him?*

**The thread: seeing.** Each row is a CE event:

| # | The eye | Verse | Card |
|---|---|---|---|
| 1 | A blind king is offered eyes and refuses | 6.2.6–7 | BH-01-03 |
| 2 | Kṛṣṇa wakes and sees Arjuna first | 5.7.8 | UD-01-08 |
| 3 | Yudhiṣṭhira names his own looking-on in the dice hall | 5.31.13 | UD-04-10 |
| 4 | "They see the honey, they do not see the fall" | 5.50.26 | UD-07-06 |
| 5 | "I envy those who have eyes" | 5.69.1 | UD-07-19 |
| 6 | Draupadī: "while Pāṇḍu's sons looked on" | 5.80.24 | UD-08-07 |
| 7 | The laugh: kings shut their eyes; four men and the seers see | 5.129.12–13 | UD-09-26 |
| 8 | Arjuna looks, and sits down | 6.23.25–47 | BH-04-03, BH-04-04 |
| 9 | "I give you a divine eye" | 6.33.8 | BH-04-20 |
| 10 | Bhīṣma's sidelong look, which Śikhaṇḍin does not understand | 6.112.79–80 | BH-12-12 |
| 11 | "You who kill with the eye" | 6.115.62 | BH-13-06 |
| 12 | "Who was always before your eyes": the closed eyes open, with love | 6.117.4–6 | BH-13-10 |

**The second thread: debt.** Kṛṣṇa owes Draupadī a call for help (5.58.21). Four elders say "man is the slave of wealth" (6.41.36, 51, 66, 77). Bhīṣma pays "the debt of my master's rice-ball" (6.105.27). Karṇa has "eaten Duryodhana's wealth" (6.117.22). Nobody on the Kuru side stands there because he believes in it, except one.

**The ladder of peace.** The film counts the offers, and each is made by someone with less left to give:

| Who asks | Of whom | What | Verse |
|---|---|---|---|
| Drupada's old priest | the Kuru hall | the father's share | 5.20 |
| Yudhiṣṭhira | Duryodhana, through Sañjaya | five villages | 5.31.18–20 |
| Kṛṣṇa | the Kuru hall | half, and two brothers' hands joined | 5.93; 5.122–124 |
| Kṛṣṇa | Karṇa | the crown itself | 5.138 |
| Kuntī | Karṇa | a mother | 5.143–144 |
| Vyāsa | Dhṛtarāṣṭra | "you are able to stop them" | 6.4.4–9 |
| Bhīṣma, on the fourth night | Duryodhana | "let peace be made" | 6.61.31; 6.64.15 |
| Bhīṣma, on the bed | Duryodhana | "let the war end with me" | 6.116.41–49 |
| Bhīṣma, on the bed | Karṇa | "go to your brothers" | 6.117.19–20 |

**The arc:**
- The allies meet (UD-01-01). Duryodhana takes an army; Arjuna takes a man who will not fight (UD-01-09).
- Sañjaya goes and comes back. The offer falls from half a kingdom to five villages (UD-04-10). The king cannot sleep (UD-05-01), and in the morning he can only beg his son (UD-07-11).
- Karṇa lays down his weapons until Bhīṣma falls (UD-07-14).
- Kṛṣṇa goes himself. Draupadī shows him her hair (UD-08-07). In the hall he is refused by the needle's point (UD-09-18), and he laughs (UD-09-26).
- Karṇa is told who he is, by Kṛṣṇa and then by Kuntī, and stays where he is (UD-11-01 to UD-11-10).
- Bhīṣma takes command and says aloud how he can be killed (UD-13-19). Arjuna vows it before an envoy (UD-12-09).
- On the first morning Yudhiṣṭhira loses heart, then Arjuna (BH-03-12, BH-04-04). Kṛṣṇa answers; Arjuna stands (BH-04-29).
- Bhīṣma fights for ten days. Twice Kṛṣṇa runs at him himself (BH-07-07, BH-11-10). On the ninth night they go and ask him (BH-11-15).
- He falls and does not touch the ground (BH-12-20). Both families sit round him once more (BH-13-07). He asks for peace. Then Karṇa comes (BH-13-10).

**The bookend:**
- **Opening:** a dark room, an old blind man, eyes offered and refused.
- **Ending:** a lamp, an old man with closed eyes, who opens them for the one he had always spoken against.
- **The first big image** is a plain with no fighting on it yet. **The last** is a car driving away over the same plain (6.117.34), which is where 2B begins.
- **With 1A:** Bhīṣma's vow lifts 1A (A04; 1.94). His fall closes 2A. The Vasus of A02 stand in the sky at C45.

**Karṇa's thread (2A):**
- He is asked for by name before he is seen: Yudhiṣṭhira wants his fire broken (UD-02-02).
- In the hall he answers the priest (UD-03-03). He boasts, is cut down by Bhīṣma, and lays down his weapons (UD-07-14).
- Kṛṣṇa tells him, and he already knows (UD-11-02). He tells his dream of the end (UD-11-05). Kuntī comes at noon; he gives her four sons and keeps one (UD-11-08 to UD-11-10).
- The vow again before the kings (UD-12-02). "Half a *ratha*" (UD-12-12). "Five nights" (UD-14-01).
- Kṛṣṇa asks him once more on the field (BH-05-07). On the eighth night he asks for Bhīṣma's weapon (BH-10-16).
- He comes to the bed (BH-13-10). One arm. He asks leave, and drives to Duryodhana (BH-13-13).

2B carries it on: his first day in battle.

## 2. Act structure

| Act | Time | Sequences | Purpose | Ends on |
|---|---|---|---|---|
| Opening | 0:00–0:03 | C01 | Hook: the refused eyes; the title | Cut to full light: Virāṭa's hall, four dawns after the wedding |
| I · Whose side? | 0:03–0:16 | C02–C05 | The allies; the choice; the promise that should not be asked; the first envoy | "We shall eat dust" |
| II · Sañjaya between two houses | 0:16–0:37 | C06–C10 | Five villages; the sleepless night; the message; Karṇa lays down his weapons | "I envy those who have eyes" |
| III · He goes himself | 0:37–1:08 | C11–C18 | Everyone asks for peace but one; the road; the hall; the needle; the laugh | Kuntī's message |
| IV · Karṇa is asked twice; the march | 1:08–1:36 | C19–C25 | The crown refused; the mother; two commanders; Ulūka; Ambā | "In the blink of an eye", and he will not |
| V · The plain | 1:36–1:47 | C26–C28 | The covenant; the first dawn; the conches | **INTERVAL**: Arjuna sits down |
| VI · The song | 1:47–2:02 | C29–C32 | The end told first; the Gītā | "I will do your word" |
| VII · The first seven days | 2:02–2:35 | C33–C39 | One thing per day; the wheel; the first nights | Music from both camps |
| VIII · The eighth and ninth days; the tent | 2:35–2:57 | C40–C43 | Irāvat; the lamps; the whip; "how am I to kill him?" | The plan, from Arjuna's own mouth |
| IX · Day ten; the bed of arrows | 2:57–3:22 | C44–C48 | The fall; the pillow; water; Karṇa | A car drives away |

## 3. Sequence table (checked by the script)

Intensity is one value per minute, 1–10. The beat types are:
- `HOOK`: a question or a shock that pulls the viewer forward;
- `SET`: an action or spectacle peak;
- `TURN`: a decision that changes the story;
- `QUIET`: a breath;
- `TITLE`, `INTERVAL`, `END`.

An ID written with `~` is an excerpt: C01 shows a piece of C26 in advance and is not counted twice.

| Seq | Start | End | Sequence | Cards | Intensity per minute | Beats |
|---|---|---|---|---|---|---|
| C01 | 0 | 3 | Cold open: a blind king is offered eyes | ~BH-01-03, ~BH-01-01 | 4 7 6 | HOOK@1, TITLE@2 |
| C02 | 3 | 7 | Virāṭa's hall: the first council | UD-01-01..UD-01-07 | 5 5 6 6 | HOOK@5 |
| C03 | 7 | 11 | Dvārakā: the head and the feet | UD-01-08..UD-01-11 | 4 6 7 6 | QUIET@7, TURN@9 |
| C04 | 11 | 14 | The halls on the road; "it should not be done; do it, uncle" | UD-02-01, UD-02-02, UD-02-11, UD-02-12 | 5 5 7 | HOOK@13 |
| C05 | 14 | 16 | Rivers into two seas; the priest before the Kurus | UD-03-01..UD-03-03 | 6 6 | HOOK@15 |
| C06 | 16 | 22 | Sañjaya at Upaplavya: lamp-black on white cloth | UD-04-01..UD-04-10 | 4 4 5 6 7 6 | QUIET@16, HOOK@20 |
| C07 | 22 | 25 | The king cannot sleep | UD-04-11, UD-05-01, UD-05-03, ~UD-05-07, UD-05-10, UD-05-12, UD-06-01 | 3 4 6 | QUIET@22, HOOK@24 |
| C08 | 25 | 29 | "Then he will repent of this war" | UD-07-01..UD-07-06 | 5 6 7 6 | HOOK@27 |
| C09 | 29 | 32 | Father and son: the consecrated beast | UD-07-07..UD-07-11 | 4 5 7 | QUIET@29, HOOK@31 |
| C10 | 32 | 37 | The room of the two dark ones; Karṇa lays down his weapons | UD-07-12..UD-07-19 | 5 6 8 5 5 | TURN@34, QUIET@36 |
| C11 | 37 | 41 | "The time for friends has come" | UD-08-01..UD-08-06 | 4 5 6 8 | HOOK@40 |
| C12 | 41 | 45 | Draupadī: the hair in her left hand; the chariot leaves | UD-08-07..UD-08-10 | 7 7 8 6 | HOOK@42, TURN@43 |
| C13 | 45 | 47 | The red evening; "I will bind Janārdana"; a city without houses | UD-08-11..UD-08-14 | 5 7 | HOOK@46 |
| C14 | 47 | 51 | Kuntī; the refused meal; Vidura's clean food | UD-08-15..UD-08-17 | 3 5 6 6 | QUIET@47, HOOK@50 |
| C15 | 51 | 55 | Into the hall: "peace lies in you, king, and in me" | UD-08-18, UD-08-19, UD-09-01, UD-09-05, UD-09-06, UD-09-13 | 6 7 6 8 | HOOK@52, HOOK@54 |
| C16 | 55 | 60 | The peace that never was; the needle's point | UD-09-14..UD-09-20 | 6 6 7 8 8 | TURN@58, HOOK@59 |
| C17 | 60 | 66 | Gāndhārī; the rope; the laugh of lightning | UD-09-21..UD-09-27 | 5 6 7 8 9 4 | HOOK@61, SET@64, QUIET@65 |
| C18 | 66 | 68 | Kuntī's message; "we two have done our work" | UD-10-01, UD-10-02, UD-10-05, UD-10-07 | 5 6 | HOOK@67 |
| C19 | 68 | 74 | Karṇa on Kṛṣṇa's chariot | UD-10-06, UD-11-01..UD-11-06 | 5 6 7 6 8 6 | HOOK@70, SET@72 |
| C20 | 74 | 78 | The shadow of his upper cloth | UD-11-07..UD-11-10 | 3 5 7 8 | QUIET@74, TURN@77 |
| C21 | 78 | 81 | The fourth way; the army marches; "how can there be battle with those who must not be killed?" | UD-11-11, UD-11-12, UD-11-14..UD-11-17 | 5 6 7 | HOOK@80 |
| C22 | 81 | 84 | Two commanders; the brother who will not watch | UD-12-01..UD-12-06 | 6 7 5 | HOOK@82 |
| C23 | 84 | 87 | Ulūka: "blameless Kṛṣṇā set you free" | UD-12-07..UD-12-10 | 6 7 8 | TURN@86 |
| C24 | 87 | 93 | "Half a ratha"; Ambā | UD-12-11..UD-12-14, UD-13-01..UD-13-05, UD-13-07, UD-13-09..UD-13-12, UD-13-14, UD-13-15, UD-13-18, UD-13-19 | 6 7 6 8 5 7 | HOOK@88, SET@90, QUIET@91, HOOK@92 |
| C25 | 93 | 96 | "In the blink of an eye"; two marches | UD-14-01..UD-14-04 | 5 7 6 | HOOK@94 |
| C26 | 96 | 99 | The covenant; "I too am the world" | BH-01-01..BH-01-07, BH-02-01, BH-02-02, BH-02-05, BH-02-06, BH-02-09 | 4 5 7 | QUIET@96, HOOK@98 |
| C27 | 99 | 102 | The first morning; Yudhiṣṭhira loses heart | BH-03-05..BH-03-13 | 6 7 7 | HOOK@100, HOOK@101 |
| C28 | 102 | 107 | Between the two armies; Arjuna sits down | BH-04-01..BH-04-04 | 7 8 7 7 9 | SET@103, HOOK@105, INTERVAL@107 |
| C29 | 107 | 110 | "Bhīṣma is killed" | BH-03-01..BH-03-04 | 7 6 5 | HOOK@107, QUIET@109 |
| C30 | 110 | 115 | "I will not fight"; worn clothes; the work alone | BH-04-05..BH-04-19 | 5 6 5 6 7 | HOOK@111, HOOK@113 |
| C31 | 115 | 119 | Time | BH-04-20..BH-04-23 | 7 8 10 5 | HOOK@115, SET@117, QUIET@118 |
| C32 | 119 | 122 | "Do as you wish" | BH-04-24..BH-04-30 | 5 6 8 | TURN@121 |
| C33 | 122 | 127 | He takes off his armour and walks to the enemy | BH-05-01..BH-05-08 | 7 4 6 7 7 | HOOK@122, QUIET@123, HOOK@126 |
| C34 | 127 | 131 | Day one: Uttara | BH-05-09..BH-05-14 | 8 6 7 8 | SET@127, SET@129, TURN@130 |
| C35 | 131 | 136 | "I shall go to the forest"; day two: the friends | BH-06-01..BH-06-10 | 4 7 6 8 5 | QUIET@131, HOOK@132, SET@134, QUIET@135 |
| C36 | 136 | 142 | Day three: the wheel | BH-07-01..BH-07-09 | 5 6 7 8 9 4 | HOOK@136, HOOK@139, SET@140, QUIET@141 |
| C37 | 142 | 147 | Day four: the first eight brothers; "Make peace" | BH-08-01..BH-08-11 | 6 8 4 6 5 | SET@143, QUIET@144, HOOK@145 |
| C38 | 147 | 152 | Days five and six: ten sons; the friend; the herb | BH-09-01..BH-09-13 | 5 7 7 6 4 | HOOK@148, TURN@149, HOOK@150, QUIET@151 |
| C39 | 152 | 155 | Day seven: Yudhiṣṭhira's anger; the night of music | BH-09-14..BH-09-21 | 6 8 3 | HOOK@153, QUIET@154 |
| C40 | 155 | 161 | Day eight: Irāvat; Ghaṭotkaca's account | BH-10-01..BH-10-13 | 6 7 8 6 8 5 | HOOK@156, SET@157, SET@159, TURN@160, QUIET@160 |
| C41 | 161 | 165 | "Shame on wealth"; golden lamps; "proof enough" | BH-10-14..BH-10-20 | 7 6 7 8 | HOOK@161, SET@163, HOOK@164 |
| C42 | 165 | 171 | Day nine: the whip | BH-11-01..BH-11-11 | 5 6 7 7 9 7 | QUIET@165, HOOK@168, SET@169, TURN@170 |
| C43 | 171 | 177 | The tent | BH-11-12..BH-11-18 | 5 6 4 6 7 8 | QUIET@173, HOOK@175, TURN@176 |
| C44 | 177 | 181 | Śikhaṇḍin at the point | BH-12-01..BH-12-13 | 7 7 6 7 | HOOK@177, HOOK@180 |
| C45 | 181 | 188 | The fall | BH-12-14..BH-12-20 | 7 8 8 10 9 8 10 | HOOK@182, SET@184, TURN@185, SET@187 |
| C46 | 188 | 194 | Swans; they weep, they dance; the pillow | BH-12-21, BH-12-22, BH-13-01..BH-13-06 | 5 7 4 6 5 6 | QUIET@190, TURN@191 |
| C47 | 194 | 198 | The whole family, one last time; "Let the war end with me" | BH-13-07..BH-13-09 | 3 6 7 8 | QUIET@194, HOOK@195, HOOK@197 |
| C48 | 198 | 202 | Karṇa | BH-13-10..BH-13-13 | 5 7 8 6 | TURN@200, END@202 |

<!-- chart-label 9 Kṛṣṇa's hands -->
<!-- chart-label 34 Karṇa's vow -->
<!-- chart-label 64 The laugh -->
<!-- chart-label 77 Four sons -->
<!-- chart-label 90 Ambā -->
<!-- chart-label 117 Time -->
<!-- chart-label 127 Uttara -->
<!-- chart-label 140 The wheel -->
<!-- chart-label 157 Irāvat -->
<!-- chart-label 169 The whip -->
<!-- chart-label 187 The fall -->
<!-- chart-label 200 Karṇa -->

## 4. Sequence notes

How to read a note:
- **See:** what is on screen, in CE terms.
- **Lines:** CE lines to use, with the verse (5 = Udyoga, 6 = Bhīṣma). "sense" = the Hindi is made from the Sanskrit of the verse.
- **[BRIDGE]:** what the film must invent (craft only).
- **Cut:** how the sequence ends.
- **Not CE:** what the popular versions put here and the film does not.

### Opening (0:00–0:03)

**C01 · Cold open: a blind king is offered eyes (0:00–0:03)**
- **See:** a wide plain at dusk, tents by the thousand on the west and the east side (6.1.5–6). Villages with only children and old people in them; not one man, horse, car or elephant (6.1.7, 25). Then a dark room. An old king sits alone and grieves (6.2.1–3). A seer has come to him.
- **Lines:**
  - Vyāsa: "King, the time of your sons and of the other kings has gone round. They will meet in battle and kill each other" (6.2.4);
  - Vyāsa: "If you wish to see it in battle, I give you eyes; look at this war" (6.2.6);
  - Dhṛtarāṣṭra: "I do not like to see the killing of kin, best of brahmin seers; but let me hear of this war completely" (6.2.7).
- **HOOK@1:** a man blind from birth is offered his eyes, and says no.
- **TITLE@2:** black. The title comes with sound only: one conch, far off [BRIDGE].
- **[BRIDGE]:** an excerpt of C26, shot once. The title in the dark: for one moment the audience has the king's eyes.
- **Cut:** full light. Virāṭa's hall, gems and garlands. Caption from 5.1.1: four dawns after Abhimanyu's wedding.
- **Not CE:** a touch, a ray, a mirror or a vision-screen. The gift is given by word (6.2.9–12).
- **Who offers:** Vyāsa is the king's own begetter, and it was at the sight of him that Ambikā shut her eyes, so that her son was born blind (1.100.5–6, 10; A06). One second of recall [BRIDGE].
- **Why this opening:** every person in the first half has eyes and does not use them. The king says it aloud. 1A opened on a snake sacrifice, 1B on a corpse in a tree, 2A opens on a refusal.

### Act I · Whose side? (0:03–0:16)

**C02 · Virāṭa's hall: the first council (0:03–0:07)**
- **See:** the last picture of 1B, now a council: the same hall, the same seats (P2C06S87-03; 5.1.1–7). Draupadī's sons are boys on gold-inlaid seats (5.1.6). Talk stops; all look at Kṛṣṇa (5.1.8–9). A brother with a plough on his banner blames the victim, gently. Sātyaki is on his feet before he has finished (5.2.13).
- **Lines:**
  - Kṛṣṇa: "By unrighteousness he would not want even the kingdom of the gods; with righteousness he would wish for lordship in some one village" (5.1.14); "What Duryodhana's mind is, what he will do, is not truly known" (5.1.23); an envoy, for half the kingdom (5.1.24);
  - Balarāma: "He grew hot and was beaten by force; in that Śakuni had no fault" (5.2.11);
  - Sātyaki: "I do not blame your words, you of the plough banner; I blame those who listen to your words" (5.3.4); "Today Pāṇḍu's son Yudhiṣṭhira gets the kingdom, or all of them lie killed on the earth" (5.3.23);
  - Drupada: "Good men, asked first, stand by the one who called them first" (5.4.9);
  - Kṛṣṇa: "Our tie to the Kurus and the Pāṇḍus is equal, however the Pāṇḍavas and they may behave" (5.5.3);
  - Drupada to his old priest: "You need have no fear of them: you are a brahmin who knows the Veda, you are on an envoy's work, and you are old" (5.6.16).
- **Beats:** HOOK@5: Sātyaki is on his feet; the first council has already split.
- **[BRIDGE]:** Drupada's list of kings (5.4.10–25) is a run of banners and ferries, no roll-call.
- **Cut:** the priest's slow ox-pace out of the gate [DESIGN]; Arjuna's car with white horses overtakes him and turns the other way: Dvārakā (5.7.4).
- **Not CE:** Sātyaki offering to cut off Bhīṣma's head (*0017).

**C03 · Dvārakā: the head and the feet (0:07–0:11)**
- **See:** Kṛṣṇa asleep. Duryodhana sits on a fine seat at his head; Arjuna stands at the hinder end of the bed, bowed, hands folded (5.7.5–7). The eyes open: first Arjuna (5.7.8). Then the bargain: an army of cowherds, or one man who will not fight.
- **Lines:**
  - Duryodhana: "I came to you first today, Slayer of Madhu; good men stand by the one who came first" (5.7.11);
  - Kṛṣṇa: "That you came first, king, I have no doubt; Pārtha Dhanaṃjaya I saw first" (5.7.13); "The younger should be given the first choice, so we have heard" (5.7.15); the Nārāyaṇas, "my equals in build" (5.7.16); "Let them be the soldiers of one; and I, not fighting in the battle, my weapons laid down, on the one side alone" (5.7.17, sense);
  - Balarāma: "I cannot bear to stand without Kṛṣṇa even for a moment. I am no helper of the Pārthas, nor of Duryodhana" (5.7.25–26, sense);
  - Kṛṣṇa: "With what thought did you choose me, who will not fight?" (5.7.31); Arjuna: "I too want fame; that is why I chose you" (5.7.33, sense); "that you should drive my chariot has always been in my mind, a wish of many nights" (5.7.34, sense); Kṛṣṇa: "I will be your charioteer. Let your wish come true" (5.7.35, sense).
- **Beats:** QUIET@7: a sleeping man, one waiting at his head, one at his feet.
- **TURN@9:** Arjuna chooses. The CE gives him **no spoken word** (5.7.19): his face, and his hand.
- **[BRIDGE]:** Duryodhana goes out glad between two rows of cowherds, all of Kṛṣṇa's build; for one second he does not know which back is Kṛṣṇa's [DESIGN].
- **Cut:** Kṛṣṇa's empty hands take the reins for the first time.
- **Not CE:** Kṛṣṇa pretending to sleep (do not wink); "I did not know you had come" (*0034–*0038); "I choose you" as a spoken line.

**C04 · The halls on the road; "it should not be done; do it, uncle" (0:11–0:14)**
- **See:** Śalya's army in many-coloured mail (5.8.3–4) and halls on the road, bright with gems; from hall to hall he is honoured like a god (5.8.6–9). The builder steps out: Duryodhana. Then Upaplavya: he embraces his sister's twins.
- **Lines:**
  - Śalya: "Which of Yudhiṣṭhira's men made these halls?" (5.8.10, sense); Duryodhana: "Be true to your word, good man; give me a boon. Be the leader of my whole army" (5.8.12); Śalya: "Done. What else shall I do?" (5.8.13);
  - Yudhiṣṭhira: "You will have to drive Karṇa, no doubt" (5.8.26); "break the fire of the Sūta's son, which will bring us victory. It should not be done, and yet do it, uncle" (5.8.27);
  - Śalya: "So you too, king, will get your kingdom, as Śakra did when he had killed Vṛtra" (5.18.12).
- **Mirror (15 s, inlay):** a king of the gods carried by seers, his foot on a seer's head; he falls as a snake (5.17.10–15). Cut to Yudhiṣṭhira, who freed that snake himself (B17). The CE gives him no word here: only his face [BRIDGE]. The whole tale is S32.
- **HOOK@13:** the most uncomfortable request he ever makes, and he calls it wrong himself.
- **Cut:** Śalya's army turns its back and marches to Duryodhana (5.18.25).
- **Not CE:** Draupadī, Subhadrā and Abhimanyu greeting him (*0058).

**C05 · Rivers into two seas; the priest before the Kurus (0:14–0:16)**
- **See:** Sātyaki's army, weapons washed in oil, "like a cloud with lightning", goes into the camp and disappears like a small river in the sea (5.19.1–6). Seven here; eleven there (5.19.13, 26–27); no room in Hāstinapura even for the chiefs (5.19.28). The old priest walks through all of it into the hall.
- **Lines:**
  - Priest: "Dhṛtarāṣṭra's sons have got their father's wealth; why have Pāṇḍu's sons not got it?" (5.20.5); "do not let this time pass you by" (5.20.21, sense);
  - Bhīṣma: "You have said the truth, all of it; but your words are too sharp" (5.21.4, sense);
  - Karṇa: "Out of fear Duryodhana would not give even a last foot of ground; by dharma he would give the whole earth, even to an enemy" (5.21.12);
  - Bhīṣma: "If we do not do what this brahmin said, we shall surely be killed by him in battle and eat dust" (5.21.17).
- **Beats:** HOOK@15: the grandfather says before the whole hall how it will end.
- **Cut:** dust on the priest's feet, going home the same day (5.21.21).

### Act II · Sañjaya between two houses (0:16–0:37)

**C06 · Sañjaya at Upaplavya: lamp-black on white cloth (0:16–0:22)**
- **See:** the king admits everything and offers nothing (5.22). On the other bank a banished man asks after the cooks and the slave-women of the house that threw him out (5.23.8–17). Sañjaya before Kṛṣṇa and the old kings; then one long take: greetings to a whole city, down to the lame, the blind and the poor (5.30.7–40).
- **Lines:**
  - Dhṛtarāṣṭra: "I do not fear Arjuna or Vāsudeva, Bhīma or the twins, as I always fear the anger of the king when it is lit, Sūta" (5.22.33);
  - Sañjaya: "on you a fault would show like a drop of lamp-black on a white cloth" (5.25.6, sense); "I find no good at all, in victory or in defeat" (5.25.12);
  - Yudhiṣṭhira: "Not-war, my friend, is better than war; who, having got it, would ever fight?" (5.26.1, sense);
  - Sañjaya: "A bitter headache that comes from no illness: good men drink it, the bad cannot. Drink your anger, great king, and be at peace" (5.27.23, sense); "having killed these, what joy would that be?" (5.27.25, sense);
  - Kṛṣṇa: "You did not speak dharma in that hall, and you want to teach it to the Pāṇḍava" (5.29.35, sense); "I myself want to go there" (5.29.40, sense); the two trees (5.29.45–46);
  - Yudhiṣṭhira: "They saw me looking on, and Kṛṣṇā alone, come into the hall: that pain we bore" (5.31.13, sense); "To five brothers, Suyodhana, give five villages" (5.31.20, sense); "I am able for peace, Sañjaya, and for war as well; for the soft and for the terrible" (5.31.23, sense).
- **Beats:** QUIET@16: a king alone with his envoy admits what he fears.
- **HOOK@20:** the offer falls from half a kingdom to five villages. **Vāraṇāvata** is on the list (5.31.19). Nobody remarks on it; only the camera may: a second of fire from A16.
- **Said by himself:** at 5.31.13 he names his **own** silence in the dice hall. Hold on Draupadī, who hears it [BRIDGE].
- **Cut:** Sañjaya's horses, night, the inner door.

**C07 · The king cannot sleep (0:22–0:25)**
- **See:** Sañjaya at the door, tired; he says the worst and keeps the message for the morning (5.32). One lamp. Vidura is sent for. A night of talk in four breaths; the lamp is filled again three times [DESIGN].
- **Lines:**
  - Sañjaya: "So I blame you for the quarrel of the Bhāratas" (5.32.27, sense); "Shaken by the speed of the chariot, tired, I go to my bed" (5.32.30, sense);
  - Dhṛtarāṣṭra: "I lie awake, burning; tell me the good you see" (5.33.11, sense);
  - Vidura: "Sleeplessness comes to a weak man, without means, attacked by a strong one; to one who has lost what he had; to a lover; to a thief" (5.33.13); "I hope you do not burn with greed for another's wealth" (5.33.14, sense);
  - Vidura: "Give them their fitting share of the kingdom, father, and be glad" (5.33.104, sense);
  - Vidura: "Drink your anger, great king, and be at peace" (5.36.66cd): word for word what Sañjaya said to the other king (5.27.23cd);
  - Dhṛtarāṣṭra: "But I cannot leave my son. Where dharma is, there is victory" (5.39.7, sense);
  - Dhṛtarāṣṭra: "this understanding, made up though it is towards the Pāṇḍavas, turns round again when I meet Duryodhana" (5.40.29).
- **Beats:** QUIET@22: one lamp. HOOK@24: "I cannot leave my son."
- **Mention:** one thing Vidura will not say himself, because of his birth; a seer comes in his place (5.41.5–8). It is **his pain and the text's rule**, never approved by the camera. The teaching is S34.
- **Cut:** the lamp goes out by itself: morning.

**C08 · "Then he will repent of this war" (0:25–0:29)**
- **See:** the hall white with lime-wash, sprinkled with fine water, seats of gold, wood, stone and ivory (5.46.4–5). The Kurus enter like lions into a mountain cave (5.46.10). Sañjaya leaps down in his earrings. While he speaks, Arjuna's message becomes picture: the bow yawns, the string trembles, the arrows want to leave the quiver, the sword slides out like a snake from its old skin (5.47.96–97).
- **Lines:**
  - Sañjaya (Arjuna's words): "When he sees in the chariot the Gāṇḍīva, Vāsudeva, the divine conch Pāñcajanya, the horses, the two quivers that never empty, Devadatta and me …" (5.47.58): the sentence breaks off, for this verse has no refrain of its own. The refrain "then Dhṛtarāṣṭra's son will repent of this war" by voice with Yudhiṣṭhira and Bhīma (5.47.12, 14), the rest by picture;
  - "When Śaṃtanu's son is killed in battle by Śikhaṇḍin, our enemies will not hold" (5.47.35–36, sense), with Bhīṣma sitting there;
  - Bhīṣma: "Nārāyaṇa and Nara are one being, made two" (5.48.20, sense); "You alone follow the counsel of three" (5.48.27, sense);
  - Dhṛtarāṣṭra: "I lie awake all the nights, sighing long and hot, afraid of Wolf-belly, like some small deer of a lion" (5.50.3, sense); "They see the honey, my sons, they do not see the fall, though I cry out" (5.50.26, sense); "I shall hear the cry of the women when the hundred are killed" (5.50.60, sense).
- **Beats:** HOOK@27: Arjuna's refrain, in his own voice, over a hall that has gone still.
- **Silent beat:** the king passes over Bhīṣma and Droṇa and asks Sañjaya again; in that moment all the Kurus lose hope of life (5.48.47).
- **[BRIDGE]:** Sañjaya faints "without a cause" (5.49.9–10): the hall sees that the envoy is afraid.
- **Not CE:** Arjuna calling Karṇa foul-mouthed (*0307).

**C09 · Father and son: the consecrated beast (0:29–0:32)**
- **See:** Duryodhana comforts his frightened father, almost tenderly. The elders who once told him "do not fear" sit and hear their own words back (5.54.2–22). He asks about Arjuna's banner and horses with honest interest (5.55.6): a design insert (forms of no one colour, not caught by any tree, 5.55.7–10; seven horses of five colours, 5.55.12–16).
- **Lines:**
  - Dhṛtarāṣṭra: "Lightning, falling blazing on a head, might leave something; arrows sent by Kirīṭin leave nothing" (5.51.13, sense);
  - Sañjaya: "'This is won, this is got': hearing at the dice that they were beaten, king, you smiled at everything like a boy" (5.53.6–10, sense);
  - Duryodhana: "Do not be afraid, great king; you need not grieve for us" (5.54.1, sense); "Yudhiṣṭhira gives up the city and begs five villages, afraid of my army and of my power" (5.54.29, sense);
  - Dhṛtarāṣṭra: "Half the earth is enough for you and your ministers to live on" (5.57.3, sense);
  - Duryodhana: "I and Karṇa, father, have spread out the sacrifice of battle, and consecrated Yudhiṣṭhira as the beast" (5.57.12, sense); "I would never live together with the Pāṇḍavas" (5.57.17, sense).
- **Beats:** QUIET@29: a son comforts his father. HOOK@31: the war as a sacrifice, and what is to be offered in it (5.57.12).
- **DECISION (proposal):** the needle's point is spoken **once** at full size, to Kṛṣṇa in the hall (5.125.26, C16). Here, before his father, he stops at 5.57.17. The verse 5.57.18 is the same thought; the QR video shows both.
- **Cut:** the father's hand looks for his son's face and finds only the crown [DESIGN].

**C10 · The room of the two dark ones; Karṇa lays down his weapons (0:32–0:37)**
- **See:** Sañjaya tells of a room where not even Abhimanyu or the twins go: Kṛṣṇa and Arjuna on one golden seat, garlanded, at ease; Kṛṣṇā and Satyabhāmā with them; he looked at his own toes and sat on the ground (5.58.3–10). Then the hall: Karṇa and Bhīṣma. Bow, quiver and sword on the floor. Later a small room: Vyāsa, Gāndhārī, the king, the son.
- **Lines:**
  - Kṛṣṇa: "This debt has grown, and it does not leave my heart: that Kṛṣṇā cried 'Govinda!' to me, far away as I was" (5.58.21);
  - Duryodhana: "Over waters I have made stiff go chariots and foot-soldiers" (5.60.14, sense): **plant for 3A**;
  - Karṇa: "By a false claim I once got the weapon from Rāma" (5.61.2, sense); "the load is mine" (5.61.6, sense);
  - Bhīṣma: "Why do you boast, your mind struck by Time?" (5.61.7, sense); the snake-mouthed arrow (5.61.10): **plant for 3A**;
  - Karṇa: "I lay down my weapons. Never will the grandfather see me in battle; he will see me in the hall. When you have gone quiet, all the kings on earth will see my power" (5.61.13);
  - Vidura (honey on the cliff): "in his folly he sees the honey and does not look at the fall" (5.62.27, sense);
  - Sañjaya: "I will tell you nothing alone, king; envy might enter you" (5.65.6, sense);
  - Duryodhana: "I do not go to Keśava today" (5.67.7, sense);
  - Gāndhārī: "killed by Bhīmasena, you will remember your father's word" (5.67.10, sense);
  - Dhṛtarāṣṭra: "I envy those who have eyes, Sañjaya: they will look on Vāsudeva close by" (5.69.1, sense).
- **Beats:** QUIET@36: a mother speaks to her son; the CE gives him no answer.
- **TURN@34:** the vow that takes Karṇa out of the first ten days of the war.
- **KEY:** 5.58.21 is Kṛṣṇa's own word: a **debt**. No CE verse says he sent the cloth. Never imply it.
- **Pays the opening:** the king who envies those with eyes is the king of C01.
- **Not CE:** one bed, Kṛṣṇa's head on Satyabhāmā's lap (*0346–*0347); his tears.

### Act III · He goes himself (0:37–1:08)

**C11 · "The time for friends has come" (0:37–0:41)**
- **See:** the camp at Upaplavya in the evening. Dogs over a piece of meat at its edge: the tail, the growl, the teeth, the fight (5.70.70–72). One after another they speak, and each says what nobody expected: the gentle king describes war as dogs; Bhīma asks for peace; the youngest asks for war.
- **Lines:**
  - Yudhiṣṭhira: "The victor breeds enmity; the beaten man lies in pain; the man at peace sleeps well, having given up both victory and defeat" (5.70.59);
  - Kṛṣṇa: "For the good of you both I will go to the hall of the Kurus" (5.70.79, sense); "we shall be beyond blame before all the kings of the world" (5.70.85, sense);
  - Bhīma: "We will all go low, Kṛṣṇa, and follow Duryodhana; but let the Bharatas not be destroyed" (5.72.20, sense); Kṛṣṇa, laughing: "like a mountain gone light, like fire gone cold" (5.73.2, sense); Bhīma: "See these two, heaven and earth … if they rushed together in anger like two rocks, I would hold them apart with my arms" (5.74.7–8, sense);
  - Kṛṣṇa to Arjuna: "I will do all that a man's effort can do; but I can in no way do the work of fate" (5.77.5, sense);
  - Sahadeva: "act in such a way, tamer of foes, that there is war" (5.79.1, sense); "Having seen Pāñcālī brought so to the hall, how could my anger rest without Suyodhana's death?" (5.79.3, sense).
- **[BRIDGE]:** Kṛṣṇa's picture of Bhīma awake in the forest (5.73.5–11) is three silent frames from 1B.
- **HOOK@40:** the quietest brother breaks.
- **Care:** the word *klība* in 5.73.17 and 5.75.20 is not used as a joke.

**C12 · Draupadī: the hair in her left hand; the chariot leaves (0:41–0:45)**
- **See:** she walks to him with an elephant's step, her hair softly gathered in her left hand, deep blue-black, scented, bright as a great snake (5.80.33–35). Later, the end of autumn, the fields full (5.81.6–7): a chariot with two wheels like the sun and the moon and the king of birds on its banner (5.81.15–20). The clouds part, the dust lies down (5.81.22–26).
- **Lines:**
  - Draupadī: "I, that same woman, seized by the hair, was tormented in the hall while Pāṇḍu's sons looked on, and while you lived, Keśava" (5.80.24); "I longed for you in my mind: 'Save me, Govinda!'" (5.80.26, sense);
  - "This, lotus-eyed one, was dragged by Duḥśāsana's hand; remember it at every moment, when you wish for peace with the enemy" (5.80.36);
  - "If Bhīma and Arjuna are poor men, Kṛṣṇa, who long for peace, my old father will fight, with his sons" (5.80.37, sense); "Thirteen years have passed while I waited, holding my anger in my heart like a blazing fire" (5.80.40);
  - Kṛṣṇa: "Mount Himavat may move, the earth may split in a hundred pieces, the sky may fall with its stars: my word will not be empty" (5.80.48). **The last clause in the same Hindi as B05** (3.13.117: only its last quarter is the same);
  - Yudhiṣṭhira: "As we went out she ran after us, poor woman, wanting her sons" (5.81.44, sense);
  - Arjuna's last word to him (5.81.51–53, sense).
- **Beats:** HOOK@42: the hair.
- **KEY:** with 5.58.21 this is the CE's whole witness for her cry: "in my mind".
- **TURN@43:** Kṛṣṇa's promise. From here the embassy is honest and hopeless together.
- **Signs on the road (10 s):** thunder from a clear sky; rivers that turn back; where he passes, a kind wind and a road without thorns (5.82.4–12).
- **Not CE:** the hair loose for thirteen years, or to be bound only with blood.

**C13 · The red evening; "I will bind Janārdana"; a city without houses (0:45–0:47)**
- **See:** Vṛkasthala, one of the five villages, red with evening; he gets down to pray (5.82.20–22). The same night a blind king counts gifts and Vidura names their purpose (5.84–5.85). Duryodhana says his plan aloud. In the morning nobody stays at home, not a woman, an old man or a child; great houses sway with the weight of women on the balconies (5.87.7–9).
- **Lines:**
  - Kṛṣṇa: "For Yudhiṣṭhira's work we shall stay here tonight" (5.82.23, sense);
  - Vidura: "The five Pāṇḍavas want only five villages, king; and you do not want to give them those; who then will make peace?" (5.85.9, sense);
  - Duryodhana: "Hear this great work that I have resolved: I will bind Janārdana, the last refuge of the Pāṇḍavas" (5.86.13, sense);
  - Dhṛtarāṣṭra: "Hṛṣīkeśa is an envoy, and our kinsman, and dear to us" (5.86.18, sense).
- **HOOK@46:** the audience knows of the rope before he reaches the gate.
- **Care:** the slave women and men in the list of gifts (5.84) stay a line in a list.

**C14 · Kuntī; the refused meal; Vidura's clean food (0:47–0:51)**
- **See:** his father's sister takes him round the neck and cries aloud (5.88.2–4). Duryodhana's mansion like a cloud; a golden couch with many covers: he **sits**, and does not eat (5.89.8, 11). Then a small house and clean food; the brahmins are served first (5.89.39–41). Night, two friends awake.
- **Lines:**
  - Kuntī: "This is the fourteenth year, tamer of foes, that I have not seen Draupadī" (5.88.46, sense); "Draupadī is dearer to me than all my sons, Janārdana" (5.88.42);
  - Kuntī: "I was a child, playing, with a ball in my hand, when your grandfather gave me to Kuntibhoja" (5.88.62, sense);
  - Kuntī's message: "The time for which a kṣatriya woman gives birth has come" (5.88.74, sense);
  - Kṛṣṇa: "Food is to be eaten out of love, or in need; and you do not please us, king, nor are we in need" (5.89.25); "Who hates them hates me; who follows them follows me" (5.89.28, sense);
  - Vidura: "a wise man should not speak there, like a singer among the deaf" (5.90.12, sense);
  - Kṛṣṇa: "Let not the foolish and the unfriendly say: Kṛṣṇa could have held back the angry Kurus and Pāṇḍavas, and he did not" (5.91.16, sense).
- **Beats:** HOOK@50: he refuses the meal, and says why.
- **QUIET@47:** the ball is a one-second picture: a child's hand, and the hand of a grown man closing over it [BRIDGE].
- **Cut:** he lies down on a soft bed (5.91.22). In the dark, the empty hall with its thousands of seats [DESIGN].
- **Not CE:** greens, a banana peel, Vidura's wife; Kṛṣṇa refusing to sit.

**C15 · Into the hall: "peace lies in you, king, and in me" (0:51–0:55)**
- **See:** the hall of the dice game, thirteen years older. The blind king rises, and then thousands of kings on every side (5.92.34–36). Seers stand in the sky; no one can sit until they are seated (5.92.40–43). Karṇa and Duryodhana on **one** seat (5.92.47–50). He shines in yellow, dark as a flax flower, like a jewel set in gold (5.92.52). Then silence.
- **Lines:**
  - Kṛṣṇa: "Peace lies in you, king, and in me, lord of the earth. Set your sons in the way, Kauravya; I will set the others" (5.93.13, sense);
  - "If the Pāṇḍavas are killed in battle, or your own strong sons, what happiness will you find? Tell me that" (5.93.29, sense);
  - "They were children, without a father, and you raised them" (5.93.38, sense);
  - to the court: "Where dharma is killed by adharma, and truth by untruth, while they look on, there those who sit in the hall are killed" (5.93.48);
  - "The Pārthas stand ready to serve you; they stand ready to fight. Whatever is best for you, king, stand by that" (5.93.61, sense).
- **Beats:** HOOK@52: the hall honours the speech, and nobody stands up.
- **Staging:** at 5.93.48 he looks at the place on the floor where she stood (A33). Nobody else looks there [BRIDGE].
- **Silent beat:** all the kings honour it in their hearts; no one steps forward to speak (5.93.62).
- **Mirrors (inlay):** a king and a fistful of reeds that turn the sky white (5.94, 30 s); Garuḍa bent under one arm (5.103.17–24, 8 s); a king falling from heaven into a river of smoke, for pride (5.118–5.119, 8 s). The tales are S35 and S36.
- **HOOK@54:** he slaps his thigh, like an elephant's trunk (5.103.36–37), and says "what will talk do?" (5.103.38). Match cut to the same thigh in 2.63.

**C16 · The peace that never was; the needle's point (0:55–1:00)**
- **See:** the king says he is not his own man (5.122.1–4). Kṛṣṇa's soft voice. Then two old men, sharing one grief, describe a peace, gesture by gesture; the film shows it, warm and silent: Yudhiṣṭhira's arm on Duryodhana's shoulder, a hand stroking his back, Bhīma embracing him, the younger ones greeting him, kings in tears of joy (5.124.12–17). Cut back to a cold hall.
- **Lines:**
  - Kṛṣṇa: "give half to the Pārthas and win great Fortune" (5.122.60, sense); "let them not call you the killer of your house" (5.122.58, sense);
  - Vidura: "Duryodhana, I do not grieve for you; I grieve for these two old ones, Gāndhārī and your father" (5.123.19, sense);
  - Bhīṣma and Droṇa: the refrain "let the slaughter rest" (5.124.2–11);
  - Duryodhana: "I look, and I see no fault of my own, not even a very small one" (5.125.5, sense); "that we should lie in battle on a bed of arrows" (5.125.16, sense); "One should only stand up, never bend" (5.125.19);
  - Duryodhana: "As much of our ground, Mādhava, as the point of a sharp needle can pierce, even so much is not to be given up by us to the Pāṇḍavas" (5.125.26, sense). **Full size, once.**
  - Kṛṣṇa: "You will get the hero's bed, you will have that wish" (5.126.2, sense); the deeds, one by one: Vāraṇāvata, poison, snakes, the dice, the hall (5.126.4–15);
  - Bhīṣma: "This whole kṣatriya race, I think, Janārdana, is ripe for Time" (5.126.31, sense).
- **Plant:** "a bed of arrows" is said by Duryodhana in **Bhīṣma's** hearing. Cut to Bhīṣma's face, no reaction [BRIDGE].
- **TURN@58:** the needle. Then a sound we know from 1A: a hall full of men breathing out.
- **HOOK@59:** Duḥśāsana's warning, "the Kauravas will bind you" (5.126.22, sense). He walks out, and all the kings walk out after him (5.126.24–27).

**C17 · Gāndhārī; the rope; the laugh of lightning (1:00–1:06)**
- **See:** a half-empty hall. Kṛṣṇa names the elders' fault. A blindfolded queen is brought in, and she blames her husband first, then speaks to her son as a mother (5.127). He goes out to his three men in a side room. Sātyaki reads the faces. At the door, an army in mail. Then the envoy laughs.
- **Lines:**
  - Kṛṣṇa: "This is the great wrong of all the Kuru elders, that you do not hold down by force this fool of a king" (5.126.33, sense); "For the family one should give up one man, for the village a family; for the land a village, for the self one should give up the earth" (5.126.48; **the same Hindi** as 1.107.32 and 2.55.10);
  - Gāndhārī: "It is you who are much to blame here, Dhṛtarāṣṭra, fond of your son: you know his evil, and you follow his mind" (5.127.11);
  - Gāndhārī: "Desire and anger, king, like two big fish in a net of small holes, tear wisdom to pieces" (5.127.30, sense); "There is no good in war, child, no dharma and no gain; how then happiness?" (5.127.39, sense); "they will not be able to look king Yudhiṣṭhira in the face" (5.127.52, sense);
  - the four: "here itself we will bind this quick-acting Keśava, though Dhṛtarāṣṭra cries out" (5.128.8, sense);
  - Sātyaki: "as children and idiots would a blazing fire with a cloth" (5.128.16, sense);
  - Dhṛtarāṣṭra: "The wind is hard to seize with the hand, the moon hard to touch with the hand, the earth hard to carry on the head, Keśava hard to seize by force" (5.128.39);
  - Kṛṣṇa: "'I am alone': so you think in your folly, Suyodhana" (5.129.2, sense).
- **Beats:** HOOK@61: a blindfolded queen blames the blind king first; then four heads together in a side room (5.128.3 counts four, Duḥśāsana the fourth).
- **SET@64: the laugh.** Gods thumb-sized, like lightning; Brahmā on his forehead, Rudra on his chest; from his arms Balarāma with the plough and Arjuna with the bow (5.129.4–9). The kings shut their eyes. Droṇa, Bhīṣma, Vidura, Sañjaya and the seers see (5.129.12–13). The blind king hears the drums and feels the floor move [BRIDGE]. **Smaller than C31 on purpose:** it stays inside the hall and on his body.
- **QUIET@65:** he goes out holding Sātyaki and Kṛtavarman by the hand (5.129.17–20). Dhṛtarāṣṭra: "You have seen, Janārdana, how much power I have over my sons" (5.129.25, sense).
- **Remember:** Kṛtavarman stands mailed at Kṛṣṇa's door here, and on the other side in ten days.
- **Not CE:** ropes thrown on Kṛṣṇa (*0490); the king given sight (*0495–*0496); Karṇa named among those who saw.

**C18 · Kuntī's message; "we two have done our work" (1:06–1:08)**
- **See:** Vidura's house. A mother who has lived for thirteen years on another's rice. Flash (inlay, 6 s): a queen shakes a son who lies down after defeat (5.131). Then Duryodhana, looking sideways, silent, and two old men who look at each other (5.137.1–2).
- **Lines:**
  - Kuntī: "your dharma is growing much less; do not act in vain, little son" (5.130.5, sense); "What is more painful than this, that I, without kin, look to another's rice-ball, after bearing you, joy of your enemies?" (5.130.31);
  - Kuntī: "That the tall dark one, weeping in the hall, heard harsh words: that pains me more" (5.135.17, sense); "guard my sons" (5.135.22, sense);
  - Vidurā (told): "Flame up, even for a moment" (5.131.13, sense);
  - Bhīṣma: "true to his word: that Pārtha I shall fight against; what is more painful than this?" (5.137.3, sense);
  - Droṇa: "shame on the kṣatriya's living" (5.137.5, sense).
- **HOOK@67:** the two best men of the Kurus know the end, say it, and stay.
- **CE order:** 5.136–137 follows Kuntī's message; the hall is over.

### Act IV · Karṇa is asked twice; the march (1:08–1:36)

**C19 · Karṇa on Kṛṣṇa's chariot (1:08–1:14)**
- **See:** Kṛṣṇa lets the others go and takes Karṇa up on the chariot (5.135.24). Open country, early winter, ripe and clear (5.140.16–17). Two men, one seat. What is offered becomes picture: a tiger-skin, Yudhiṣṭhira with a white fan behind him, Bhīma holding the umbrella, Arjuna driving (5.138.16–24), in the same warm light as the peace in C16. Then it goes out.
- **Lines:**
  - Kṛṣṇa: "you are Pāṇḍu's son by dharma. Come, by the rule of the books of dharma you will be king" (5.138.9, sense); "let the Pāṇḍavas know you as Kuntī's son, born before Yudhiṣṭhira" (5.138.11, sense);
  - Karṇa: "I know it all" (5.139.2, sense); "Kuntī cast me out, as if I were not for good" (5.139.4, sense); "from love of me the milk came down in Rādhā at once" (5.139.6, sense); "How could one like me take away her rice-ball?" (5.139.7, sense); "Not for the whole earth, not for heaps of gold, not from joy or from fear, Govinda, could I make it untrue" (5.139.12, sense);
  - Karṇa: "If the king of dharma soul knows me as Kuntī's first-born son, he will not take the kingdom" (5.139.21, sense); "And if I got that great, rich kingdom, Madhusūdana, I would give it to Duryodhana" (5.139.22, sense); "keep this counsel hidden always" (5.139.57, sense);
  - Karṇa: "The bitter words I spoke to the Pāṇḍavas, Kṛṣṇa, to please Dhṛtarāṣṭra's son: for that deed I burn today" (5.139.45, sense); the sacrifice of weapons in five lines (5.139.46–51, sense);
  - Kṛṣṇa: "On the seventh day from now it will be new moon; let the battle be joined then" (5.140.18, sense);
  - Karṇa: "we shall see you again … or our meeting, Kṛṣṇa, is sure in heaven" (5.141.45–46, sense).
- **Beats:** HOOK@70: he knew.
- **The dream (20 s):** white turbans and red ones; the survivors are the ones in white (5.141.27–39). The audience does not get an explanation.
- **SET@72 (words, not action):** the sacrifice of weapons: the whole war told by a man who dies in it. Words only over the empty plain; no blood in the picture.
- **Cut:** he embraces him hard and gets down (5.141.47–48). Kṛṣṇa, again and again: "Go, go!" (5.141.49). The haste is the only sign he gives.
- **For the Captain:** 5.138.15 (the line about Draupadī) is CE. Proposal: leave it out of the film; the QR text gives it.

**C20 · The shadow of his upper cloth (1:14–1:18)**
- **See:** Kuntī awake. The bank of the Gaṅgā; she hears her son reciting before she sees him (5.142.26–27). He faces east, arms raised. She waits behind him in the shade of his upper cloth, withering like a garland of lotuses (5.142.28–29). **A full minute without a word.** He turns, sees her, bows (5.142.30).
- **Lines:**
  - Karṇa: "I am the son of Rādhā and of Adhiratha, Karṇa; I greet you" (5.143.1, sense);
  - Kuntī: "You are Kuntī's son, not Rādhā's" (5.143.2, sense); "born of me, a girl, before marriage, first" (5.143.3, sense);
  - the Sun: "Pṛthā has spoken the truth; Karṇa, do your mother's word" (5.144.2, sense);
  - Karṇa: "When it was the time to act, you did not show me this pity" (5.144.7, sense); "You never before did for my good what a mother does; and now you wake me, wanting only what is good for you" (5.144.8, sense);
  - Karṇa: "I will not kill your sons, though I could: Yudhiṣṭhira and Bhīma and the twins, all but Arjuna" (5.144.20–21, sense); "Never will your five sons be lost, famous lady: without Arjuna, but with Karṇa; or with Arjuna, and I killed" (5.144.22, sense);
  - Kuntī: "You have given safety to four brothers; keep that promise" (5.144.25, sense).
- **QUIET@74, TURN@77.** She embraces him, trembling (5.144.23). They go apart (5.144.26); the CE does not say what she did next, and the film does not either.
- **Not CE:** Karṇa smiling as he greets her (*0533).
- **Match:** her hand on his bare chest, where the armour was (B22) [BRIDGE].

**C21 · The fourth way; the army marches; "how can there be battle with those who must not be killed?" (1:18–1:21)**
- **See:** evening prayer at Upaplavya; Kṛṣṇa tells what was said. Flash: Vidura looks Bhīṣma in the face (5.146.17–26). Seven armies ask who will lead: four brothers, four names (5.149.8–32). The march is like the Gaṅgā in flood: wagons, stores, machines, physicians (5.149.47–54). **Draupadī turns back at Upaplavya with the women** (5.149.55). In Hāstinapura kings bind their turbans; the city is like the sea at moonrise (5.150.18–27).
- **Lines:**
  - Vidura: "You made me and Dhṛtarāṣṭra as a painter makes a picture; do not destroy it" (5.146.21–22, sense);
  - Kṛṣṇa: "I see only the fourth way, the rod, for these wicked men" (5.148.17, sense);
  - Yudhiṣṭhira: "That for which I took living in the forest, and pain: that great evil comes to us all the same" (5.151.20, sense); "how can there be battle with those who must not be killed? How, having killed gurus and the old, will victory be ours?" (5.151.22);
  - Arjuna: "it is not fit for us, Kaunteya, to turn back without fighting" (5.151.25, sense).
- **HOOK@80 (plant for the interval):** the Gītā's question is asked first by the elder brother. The one who answers "do not turn back" is the one who will sit down.
- **Mention:** the elders' long reports (5.145–5.147) are S38.
- **Not CE:** Kṛṣṇa naming Dhṛṣṭadyumna (*0541).

**C22 · Two commanders; the brother who will not watch (1:21–1:24)**
- **See:** eleven against seven, in pictures only: pots of snakes, bells, oil, an elephant with seven men (5.152). Duryodhana joins his palms before Bhīṣma (5.153.1). Water is poured for the consecration, and out of a cloudless sky comes a rain of blood and mud (5.153.28–30): red drops on the white cloth, once, no more [DESIGN]. Then blue silk, a playing lion's walk, eyes red with wine: Balarāma (5.154.15–18).
- **Lines:**
  - Duryodhana: "Without a leader of the army, even a very great army breaks like a nest of ants" (5.153.2, sense);
  - Bhīṣma: "as you are to me, so are the Pāṇḍavas" (5.153.16, sense); "I must not in any way root out Pāṇḍu's sons; so I shall kill ten thousand fighters, always" (5.153.21, sense); "Let Karṇa fight first, or I" (5.153.24, sense);
  - Karṇa: "While Gāṅgeya lives, king, I will not fight at all; when Bhīṣma is killed I shall fight, with the bearer of the Gāṇḍīva" (5.153.25). **The vow, once in full, here;**
  - Balarāma: "Both these heroes are my pupils, both skilled in the fight with the mace" (5.154.32, sense); "I shall go to serve the tīrthas of the Sarasvatī; I cannot look on while the Kauravas perish" (5.154.33, sense): **plant for 3A**;
  - Rukmin: "I am here to help you in battle, Pāṇḍava, if you are afraid" (5.155.21, sense); Arjuna, with a smile like a friend's: "who was my friend and helper then?" (5.155.25, sense);
  - Dhṛtarāṣṭra: "when it comes to Duryodhana it turns back again" (5.156.6, sense).
- **HOOK@82:** the rain of blood.
- **From here** Bhīṣma wears white war dress (BHS_D).

**C23 · Ulūka: "blameless Kṛṣṇā set you free" (1:24–1:27)**
- **See:** the gambler's son before armed men who cannot stay on their seats (5.159.1–3). Bhīma looks up at Keśava from under his brows (5.159.4). Kṛṣṇa smiles.
- **Lines:**
  - Yudhiṣṭhira: "You have nothing to fear, Ulūka; speak, free of worry" (5.158.3, sense);
  - Ulūka (Duryodhana's words): "I know there is no fighter like you; and knowing it, I take your kingdom" (5.158.25, sense); "Not by Bhīmasena with his mace, nor by Pārtha with the Gāṇḍīva, were you set free then, but by blameless Kṛṣṇā" (5.158.29, sense); "The time for which a kṣatriya woman bears a child has come" (5.157.7, sense): **Kuntī's message in the enemy's mouth; one Hindi with C14 and C18**;
  - Kṛṣṇa: "there and there, at dawn, you will see Arjuna's chariot before you" (5.159.11, sense);
  - Arjuna: "Him on whose strength you boast, Dhṛtarāṣṭra's son, Bhīṣma, I will kill first, while all the bowmen look on" (5.160.8, sense).
- **TURN@86:** Arjuna vows Bhīṣma's death in public. The interval lives on this.
- **Graphic (8 s):** each man gets his man (5.161.5–10).
- **Not CE:** the tale of the false-hearted cat (App. I no. 9); answers by the other brothers (App. I nos. 12–13).

**C24 · "Half a ratha"; Ambā (1:27–1:33)**
- **See:** Bhīṣma counts warriors, like a man counting coins that are not his. Karṇa hears his number. Then theirs; and the kings' thick arms with golden bands sink down (5.166.38–39). Then one name. Then a story, told by an old man against himself, before all the kings, in three and a half minutes of inlay and live flashes.
- **Lines:**
  - Bhīṣma on Aśvatthāman: "life is too dear to him" (5.164.7–8, sense): plant for 3A;
  - Bhīṣma: "half a ratha" (5.165.5–6, sense); Karṇa: "you cut me with arrows of words as you like, though I have done no wrong" (5.165.9, sense); "and I bear it all for Duryodhana's sake" (5.165.10, sense);
  - Bhīṣma: "Śikhaṇḍin I would not kill, though I see him with raised arrow" (5.169.16, sense);
  - Duryodhana: "Why, best of the Bhāratas, would you not kill Śikhaṇḍin?" (5.170.1, sense);
  - Ambā: "Before this I had chosen Śālva's lord in my mind" (5.171.6, sense); Śālva: "I am afraid of Bhīṣma, and you are Bhīṣma's taking" (5.172.22, sense); Ambā: "the mouth of this wrong is Bhīṣma" (5.173.7, sense); "Bhīṣma did not know, brahmin, that my mind had gone to Śālva" (5.176.5, sense);
  - Rāma: "The earth is my chariot, Bhīṣma" (5.180.3, sense); "I would have cursed you, if you had not come to me so" (5.180.16, sense);
  - Ambā: "I shall go there where I myself can bring Bhīṣma down in battle" (5.187.9, sense); "My vow is for his killing, not for worlds" (5.188.3, sense);
  - Śikhaṇḍin to the yakṣa: "I have come, lord" (5.193.49);
  - Bhīṣma: "The eldest daughter of the Kāśi king, known as Ambā, is born in Drupada's house: Śikhaṇḍin" (5.193.60, sense); "I would not look at him even for a moment, nor strike him" (5.193.61, sense).
- **Beats:** HOOK@88: "half a *ratha*". QUIET@91: a woman alone on a river bank.
- **The pictures of the tale, in CE order:** A05 again, with **her** face in the frame (5.170.6–22); the hall where she speaks; Śālva's gate; a dress of bark; Bhīṣma all in white on a silver car (5.179.10–14); a white-haired teacher on foot; a man who falls from a car and does not touch the ground, held by eight like fire (5.183.11–14): **plant for C45**; a river that turns crooked (5.187.33–40); light on water, no act shown (5.188.16–18); a child in a boy's dress; a house in the forest and honey-coloured eyes (5.192.19–23).
- **SET@90:** twenty-three days of battle with his own teacher, in twelve seconds.
- **HOOK@92:** he has said aloud, before every king, how he can be killed.
- **Care:** no slur, no mockery of the changed body; the method of her death is not shown or spoken. The whole story is S40, with a help-line card.
- **Not CE:** Bhīṣma turning her away with scorn; 5.178.21 is not spoken.

**C25 · "In the blink of an eye"; two marches (1:33–1:36)**
- **See:** dawn, the middle of the army: how long will it take you? A month, a month, two months, ten nights, five nights (5.194.14–19). Old Droṇa laughs. The other camp: a brother looks at Kṛṣṇa before he answers (5.195.8). Then white clothes, garlands, trust (5.196.1–4); people who have come to look on (5.196.19); thousands of drums and conches, full of joy (5.197.20–21).
- **Lines:**
  - Bhīṣma: "I would kill them in a month, Bhārata" (5.194.14, sense); Droṇa: "I am old, best of the Kurus, my breath and my movements are slow" (5.194.16, sense); Bhīṣma to Karṇa: "You have not yet met Pārtha in battle, Rādheya, … and Vāsudeva with him" (5.194.21, sense);
  - Arjuna: "in the blink of an eye: that is my mind" (5.195.11, sense); "But it is not right to kill common men in battle with divine weapons; we shall win over our enemies by plain fighting" (5.195.15).
- **HOOK@94:** the strongest weapon in the world, and the man who will not use it (pays B08; opens 7 and 10).
- **Geography:** the film follows Parva 6: Pāṇḍavas west, Kurus east (6.1.5; 6.20.5; 6.77.20). 5.196.11 says otherwise and is not shown on a map.

### Act V · The plain (1:36–1:47)

**C26 · The covenant; "I too am the world" (1:36–1:39)**
- **See:** the plain of C01 again, now with everyone on it. Both armies set the laws of the fight; one line each from both sides (6.1.26–32), and then they look at each other in wonder (6.1.33). The room of C01, from the moment after his answer. Signs, three only: a drum that sounds by itself, a chariot that rolls without horses (6.2.27), children in the palace yard who build a toy town and besiege it (6.3.9).
- **Lines:**
  - the covenant: "when the fight stops, let there be love between us, as before" (6.1.27, sense); "words against words"; "not drivers, not those who bring weapons, not the players of drum and conch" (6.1.28–32, sense);
  - Vyāsa: "This Saṃjaya will tell you the war, king" (6.2.9); "Weapons will not cut him; this son of Gavalgaṇa will come out of this war alive" (6.2.12, sense);
  - Vyāsa: "I do not know a dark night on the thirteenth" (6.3.28, sense);
  - Vyāsa: "This is Time, born to you in the shape of a son" (6.4.5); Dhṛtarāṣṭra: "know that I too am the world" (6.4.11, sense);
  - Vyāsa: "even those who win a battle have their losses" (6.4.35, sense);
  - Sañjaya: "Greedy for it, kings strike each other down" (6.5.21); "Kings want to tear at each other for her, as dogs for meat, and to this day no one has ever had enough" (6.10.71–72, sense).
- **Beats:** QUIET@96: the laws are agreed, and the two armies look at each other in wonder.
- **Picture (20 s):** the land of Bhārata from above, rivers and mountains of the CE's own list (6.10.10–35), told to a man who cannot see it; the moon with a hare in it, the earth looking at its own face (6.6.15–16). The rest is S41.
- **HOOK@98:** the one man who can still stop it asks how one wins (6.4.15).
- **Keep:** the covenant is the measuring stick for every wrong in 2A, 2B and 3A.

**C27 · The first morning; Yudhiṣṭhira loses heart (1:39–1:42)**
- **See:** "Yoke! Yoke!" (6.16.21–22). Ten leaders in black deerskins and grass girdles, dressed to die (6.16.37–38). Bhīṣma in white, like the risen moon (6.16.40). He and Droṇa rise and say a sentence that belongs to the other side. Six banners, six faces (6.17.18–36). The Vajra: Bhīma alone in front (6.19.7–20). Both armies at the same prayer, waiting for the same sun; a wind with drops of water (6.19.36). The light is in the Pāṇḍavas' eyes.
- **Lines:**
  - Bhīṣma and Droṇa: "Victory to the sons of Pāṇḍu!" (6.17.6, sense);
  - Duryodhana: "What I have thought of through heaps of years has come to me" (6.16.13, sense); "A wolf may kill even a strong lion, if he is not guarded" (6.16.18, sense);
  - Bhīṣma: "This, kṣatriyas, is the great open door to heaven" (6.17.8);
  - Yudhiṣṭhira: "how can we fight in battle with Dhṛtarāṣṭra's sons, whose fighter is the grandfather?" (6.21.3, sense);
  - Arjuna: "Giving up adharma and greed and delusion, fight without 'I'. Where dharma is, there is victory" (6.21.11, sense);
  - Kṛṣṇa: "he is Bhīṣma, the banner of the Kuru line" (6.22.15, sense).
- **HOOK@100, HOOK@101:** Arjuna comforts the brother who is afraid. A few minutes later the comforter sits down. No comment, only the two places on the plain.
- **Not CE:** Arjuna's hymn to Durgā (App. I no. 1); the ape on the banner stirring (*0074).

**C28 · Between the two armies; Arjuna sits down (1:42–1:47): INTERVAL**
- **See:** Duryodhana counts the armies to his teacher. Bhīṣma roars to cheer him and blows; then everything at once (6.23.12–13). Then one conch, one face, one tone each: Pāñcajanya, Devadatta, Pauṇḍra, Anantavijaya, Sughoṣa, Maṇipuṣpaka (6.23.14–16). The car with white horses rolls into the empty middle and stops **in front of Bhīṣma and Droṇa** (6.23.24–25). The wheels stop, and with them the sound of the film.
- **Lines:**
  - Dhṛtarāṣṭra: "On the field of dharma, on Kurukṣetra, come together and eager to fight, what did mine and Pāṇḍu's do, Saṃjaya?" (6.23.1);
  - Duryodhana: 6.23.10, said so that nobody, not even he, knows which he means;
  - Arjuna: "Between the two armies set my chariot, Acyuta" (6.23.21); Kṛṣṇa: "Pārtha, look at these Kurus come together" (6.23.25);
  - Arjuna: "my limbs give way, my mouth dries up, my body trembles" (6.23.29, sense); "Gāṇḍīva slips from my hand" (6.23.30, sense); "I do not want victory, Kṛṣṇa, nor the kingdom, nor joys" (6.23.32, sense); "If Dhṛtarāṣṭra's sons, weapon in hand, killed me in battle, unarmed and not resisting, that would be better for me" (6.23.46, sense).
- **Beats:** SET@103: the conches. HOOK@105: he asks to be driven into the middle.
- **INTERVAL@107:** "Having said this on the field Arjuna sat down on the seat of the chariot, letting go the bow with its arrow" (6.23.47). The bow slides; one string sounds; black. Matches the locked shot `P2C06S46-05`; the ride into the middle matches `P2C06S54-01`.
- **For the Captain:** 6.23.1 is the first verse of the Gītā. Proposal: the **only** Sanskrit spoken in 2A, by the blind king, then the Hindi. (1A has one such line, 1.94.88ab.)
- **Care:** 6.23.41 is not spoken.

### Act VI · The song (1:47–2:02)

**C29 · "Bhīṣma is killed" (1:47–1:50)**
- **See:** after the interval, black, and one breath. The blind king sits brooding. Sañjaya comes from the field, in a rush, in grief (6.14.1–2). Then the king's questions come like a rain; no one answers. A gaming cloth and a plain in one cut.
- **Lines:**
  - Sañjaya: "I am Saṃjaya, great king; I bow to you. Bhīṣma, Śaṃtanu's son, the grandfather of the Bharatas, is killed" (6.14.3, sense); "lies today on a bed of arrows" (6.14.4, sense); "Ten nights he guarded your army, and has gone down like the sun" (6.14.11, sense);
  - Dhṛtarāṣṭra: "Surely my heart is hard, of the very stuff of stone, that it does not break" (6.15.53, sense);
  - Dhṛtarāṣṭra: "into it the dull gamblers went, for the terrible stake of life. Who played there?" (6.15.66–67, sense); "Who won there, who was beaten?" (6.15.68, sense); "I will hear those griefs that Duryodhana made. So tell me everything that happened there" (6.15.72, sense);
  - Sañjaya: "The man who comes to harm by his own bad deed ought not to suspect another of that wrong" (6.16.2).
- **Beats:** QUIET@109: the king falls silent; the dice hall comes back to him.
- **HOOK@107:** the end first. From here to 6.114 the audience knows. The question is no longer **whether**, it is **who will do it, and at what price**.
- **CE order:** the CE tells this (6.14–6.16.10) before the Gītā, and so does the film; only the armies of C27 and C28 are seen before it.
- **Staging:** the same room, the same lamp as C01 and C07. "Killed" is Sañjaya's word; Bhīṣma lies alive until 13.154.
- **Not CE:** Sañjaya coming home every evening (*0059).

**C30 · "I will not fight"; worn clothes; the work alone (1:50–1:55)**
- **See:** the silence of C28 again: a man on the floor of a chariot, between two armies that wait. Time is **not** frozen: horses shift, an elephant sways, old men in new mail look at their hands [BRIDGE]. One friend sits; the other holds eight reins and speaks as if smiling (6.24.10).
- **Lines:**
  - Kṛṣṇa: "Do not give way to weakness, Pārtha; it does not suit you. Leave this small faintness of the heart and stand up" (6.24.3, sense);
  - Arjuna: "How shall I fight against Bhīṣma and Droṇa with arrows, who deserve my worship?" (6.24.4, sense); "I am your pupil: teach me, I have come to you" (6.24.7, sense); "I will not fight" (6.24.9);
  - Kṛṣṇa: "The wise grieve neither for the dead nor for the living" (6.24.11, sense); "As a man throws off worn clothes and takes others that are new, so the one in the body throws off worn bodies" (6.24.22, sense); "Weapons do not cut it, fire does not burn it, water does not wet it, wind does not dry it" (6.24.23);
  - Kṛṣṇa: "To the work alone you have a right, never to its fruits" (6.24.47, sense); "From anger comes confusion; from confusion, loss of memory; from loss of memory, the ruin of the mind" (6.24.63, sense);
  - Arjuna: "why do you set me to a terrible work, Keśava?" (6.25.1, sense); Kṛṣṇa: "There is nothing in the three worlds that I must do, Pārtha; and yet I am at work" (6.25.22, sense);
  - Arjuna: "Then by what is a man driven to do evil, even unwilling, as if set to it by force?" (6.25.36, sense); Kṛṣṇa: "It is desire, it is anger" (6.25.37, sense);
  - Kṛṣṇa: "Whenever dharma grows weak, bhārata, and adharma rises up, then I send myself out" (6.26.7; **the same Hindi** as 3.187.26); "age after age" (6.26.8, sense);
  - Arjuna: "The mind is restless, Kṛṣṇa … as difficult as to hold the wind" (6.28.34, sense); Kṛṣṇa: "All this is strung on me like pearls on a thread" (6.29.7, sense); "So at all times think of me, and fight" (6.30.7, sense); "A leaf, a flower, a fruit, water" (6.31.26, sense); "I am the dice game of cheaters" (6.32.36, sense).
- **Beats:** HOOK@111: "I will not fight." HOOK@113: who pushes a man to do what he does not want?
- **How five minutes hold:** it is a conversation, not a sermon: six questions of Arjuna's, each asked with the body (floor, knee, hand on the wheel, standing half up). Kṛṣṇa answers the **man**, never the camera. Every question is a hook.
- **One picture for each teaching, all from the field itself:** a dropped helmet cloth for the worn clothes, a horse's skin that shakes off a fly for the senses, a string of pearls at a king's neck [DESIGN].
- **Plant:** the bright road of the sun (6.30.24–26) is what Bhīṣma will wait for.
- **Care:** *klaibya* is "weakness", no slur. 6.31.32 is not spoken. The full Gītā is S42.

**C31 · Time (1:55–1:59)**
- **See:** "I give you a divine eye" (6.33.8). A blind king was offered eyes and refused (C01); in the Kuru hall four men and the seers were given a divine eye, and nothing changed (C17; 5.129.13); now one man asks to see. Light: "if the light of a thousand suns rose at once" (6.33.12). Many mouths and eyes, sun and moon among them, no end, no middle, no beginning (6.33.10–19). Then the worlds run into the mouths like rivers into a sea, like moths into a fire: Bhīṣma, Droṇa, Karṇa, and **our own** (6.33.26–29). The armies see only a car that stands still.
- **Lines:**
  - Arjuna: "Tell me who you are, with this terrible form" (6.33.31, sense);
  - Kṛṣṇa: "I am Time, who destroys the world, grown great, at work here to gather up the worlds" (6.33.32, sense); "By me they are already killed; be only the occasion, left-handed archer" (6.33.33, sense); "Droṇa and Bhīṣma and Jayadratha and Karṇa" (6.33.34, sense);
  - Arjuna: "'hey Kṛṣṇa, hey Yādava, hey friend' … at play, on the bed, on the seat, at the meal" (6.33.41–42, sense); "As a father with his son, a friend with a friend, a lover with his love, bear with me, god" (6.33.44, sense);
  - Kṛṣṇa: "Do not tremble, do not be bewildered" (6.33.49, sense); Arjuna: "Seeing this human form of yours, gentle, Janārdana, now I have come to my senses" (6.33.51).
- **Beats:** HOOK@115: "show me."
- **SET@117 (10):** the biggest picture of the film. Teeth as mountains, men as moths; no gore. The four names he says are the ends of 2A, 2B and 3A.
- **QUIET@118:** the most human verse of the Gītā: three silent seconds each of a boat, a meal, a joke (A24–A26). Then the friend again, dust on his lashes.
- **Scale rule:** the laugh of C17 fitted into a hall; this has no edge.

**C32 · "Do as you wish" (1:59–2:02)**
- **See:** noon light on a shoulder. Duryodhana far across the field, saying nothing. A man gets up from the floor of a chariot. The bow is where he dropped it.
- **Lines:**
  - Kṛṣṇa: "He from whom the world does not shrink and who does not shrink from the world, he is dear to me" (6.34.15, sense);
  - Kṛṣṇa: "'that enemy I have killed, and others too I shall kill; I am the lord'" (6.38.14, sense); "'who else is like me?'" (6.38.15, sense); "Three are the doors of hell that destroy a man: desire, anger and greed" (6.38.21, sense);
  - Kṛṣṇa: "Speech that does not hurt, that is true, kind and good" (6.39.15, sense);
  - Kṛṣṇa: "Think it over completely, and then do as you wish" (6.40.63, sense); "Leave all dharmas and come to me alone for shelter. I will free you from all sins; do not grieve" (6.40.66);
  - Arjuna: "My confusion is gone. I have my memory back, by your grace, Acyuta. I stand, my doubt is gone. I will do your word" (6.40.73);
  - Sañjaya: "Where Kṛṣṇa is, lord of yoga, where Pārtha is, the bowman, there is fortune, victory" (6.40.78, sense).
- **TURN@121:** the free choice is the climax, not the order.
- **Plant:** "I stand" (6.40.73) comes back from Bhīṣma's mouth to the swans (6.114.88–89). One Hindi word for both.
- **Cut:** the string sounds again (the note of C28, now upward).

### Act VII · The first seven days (2:02–2:35)

**C33 · He takes off his armour and walks to the enemy (2:02–2:07)**
- **See:** the army roars; the war should begin. The king unbuckles his mail, lays down his weapon, gets down and walks **east**, on foot, palms joined (6.41.6–8). Four brothers, four questions, no answer (6.41.11–15). The other side laughs and waves its cloths; then the cloths hang still (6.41.25–29).
- **Lines:**
  - Arjuna: "What have you decided, king, that you leave us and go on foot?" (6.41.11, sense); the brothers (6.41.12–14); Kṛṣṇa: "I know what he means" (6.41.16);
  - Yudhiṣṭhira: "I shall fight with you, father. Give me leave, father, and give your blessing" (6.41.32, sense);
  - Bhīṣma: "If you had not come to me so in the war, I would have cursed you" (6.41.33, sense; **the same Hindi and framing** as 5.180.16 in C24); "Man is the slave of wealth, but wealth is nobody's slave. I am bound by wealth to the Kauravas" (6.41.36, sense); "the time of my death has not come yet. Come again" (6.41.43, sense);
  - Droṇa: "I would lay down my weapon in battle if I heard something very bitter from a man whose word is to be trusted" (6.41.61, sense): **plant for 2B**, said to that very man;
  - Yudhiṣṭhira to Kṛpa: "Then I ask you, teacher, hear my word" (6.41.68), and his voice stops (6.41.69);
  - Śalya: "This wish of yours will be fulfilled" (6.41.82, sense);
  - Kṛṣṇa to Karṇa: "Choose us, Rādheya, as long as Bhīṣma is not killed" (6.41.85, sense); Karṇa: "Know that I have given up my life, wishing Duryodhana's good" (6.41.87, sense);
  - Yudhiṣṭhira: "Whoever chooses us, him I choose, to help us" (6.41.89); "In you we see Dhṛtarāṣṭra's rice-ball and his line" (6.41.93, sense).
- **HOOK@122:** the armour comes off. **HOOK@126:** one man crosses: Yuyutsu.
- **QUIET@123:** both armies fall silent: what will he say, what will Bhīṣma answer (6.41.27–29)?
- **Last image:** people who had come as enemies, Mlecchas and Āryas, weep, their voices choking (6.41.103). Then he puts on his bright mail again (6.41.96) and the drums begin (6.41.104).
- **Not CE:** barefoot.

**C34 · Day one: Uttara (2:07–2:11)**
- **See:** two armies like armies painted on a cloth (6.42.25): one second of stillness, then motion. Six fair pairs, five seconds each: "for a moment that fight was sweet to look at; then it was like madness" (6.43.78). The son does not know the father (6.44.2). Yokes locked, a name called, "water". Abhimanyu, great-grandson, cuts down the palm of his great-grandfather with nine arrows (6.45.24–25). A boy on an elephant.
- **Lines:** narration (6.42.25; 6.43.78; 6.44.2–3; 6.45.39: "entered the wide dark", sense).
- **SET@127** the clash, **SET@129** the palm falls. **TURN@130: Uttara**, the boy of 1B who ran, goes forward; an iron spear; the hook and the lance fall; the elephant stands alone (6.45.35–39). The first named dead of the war.
- **[BRIDGE]:** in the evening Abhimanyu finds the elephant hook with a thin strip of yellow cloth from Uttarā's doll (Karṇa's cloth, 4.61.13) [DESIGN].
- **Cut:** the first sunset. Nobody can look at Bhīṣma, like the noon sun (6.45.57).
- **Not CE:** Śveta, "commander of the first day" (App. I no. 4; Ganguli's own note calls it an interpolation).

**C35 · "I shall go to the forest"; day two: the friends (2:11–2:16)**
- **See:** night. Yudhiṣṭhira breaks; Arjuna is in the room and is not looked at (6.46.16). The heron at dawn; the banner that seems to dance on the sun's road (6.46.41–44). The palm and the ape: two white teams, two bows, nobody can tell them apart (6.48.57–60). Bhīma alone against a kingdom, with a sword and a shield set with stars (6.50.24–45). Three friends in the evening.
- **Lines:**
  - Yudhiṣṭhira: "So I am sunk in the deep water of Bhīṣma, without a boat" (6.46.8, sense); "I shall go to the forest, Govinda" (6.46.9, sense);
  - Kṛṣṇa: "Do not grieve, whose brothers are heroes" (6.46.27, sense); Dhṛṣṭadyumna: "I am the end of Droṇa, Pārtha, made so by Śambhu long ago" (6.46.36, sense);
  - Duryodhana: "Because of you this Karṇa too has laid down his weapon" (6.48.36, sense); Bhīṣma: "Shame on the law of the kṣatriya" (6.48.37);
  - Kṛṣṇa: "Take care, Dhanaṃjaya" (6.48.16, sense);
  - Sātyaki: "By the strength of your own arms the great array of the Kaliṅgas was crushed by you alone" (6.50.113, sense), running from car to car to embrace him (6.50.114);
  - Bhīṣma: "Our fighters are tired and afraid" (6.51.41, sense).
- **QUIET@131** the night council. **HOOK@132** the white teams. **SET@134** Kaliṅga, one minute, rhythm and shields. **QUIET@135** the friends.
- **Plant for 2B:** Lakṣmaṇa and Abhimanyu, brothers' sons (6.51.8–13).

**C36 · Day three: the wheel (2:16–2:22)**
- **See:** Duryodhana faints, wakes and accuses (6.54.15–37). Then one old man in white, in the east, in the west, in the north, in the south (6.55.23–24). "They saw only the arrows." He praises the boy he is killing. Kṛṣṇa sees the softness of Arjuna's hand (6.55.63). The reins drop. The yellow cloth shines like lightning in a cloud (6.55.88).
- **Lines:**
  - Duryodhana: "You should have told me, king, before" (6.54.36, sense); Bhīṣma: "what can be done by me, an old man, today, I will do as far as I am able" (6.54.41, sense);
  - Kṛṣṇa: "This is the time that has come, Pārtha, the one you longed for" (6.55.41, sense);
  - Bhīṣma: "Good, Pārtha, long-armed one! Good, joy of Pāṇḍu!" (6.55.55, sense); "I am well pleased, my son: fight with me" (6.55.56, sense);
  - Kṛṣṇa: "Those who go, let them go" (6.55.82, sense);
  - Bhīṣma: "Come, come, lord of gods, dwelling of the world! Honour to you" (6.55.94, sense); "If I am killed by you today, Kṛṣṇa, it is my good" (6.55.95, sense);
  - Arjuna: "You are the way of the Pāṇḍavas, Keśava" (6.55.99, sense); "I shall not fall short of the work I promised; I swear it by my sons, Keśava, and by my brothers" (6.55.100, sense).
- **HOOK@136** he faints and accuses; **HOOK@139** Kṛṣṇa sees the soft hand. **SET@140 (9):** the leap. Ten steps, counted by sound. The tenth step.
- **QUIET@141:** dust on the curled lashes of his eyes (6.55.103); a river of torches in the dark and voices (6.55.128–132).
- **Staging:** shoot this leap and the leap of C42 from the **same marks**.
- **Not CE:** a chariot wheel; the discus coming by a thought (*0201); an argument between the two (*0204); "you have broken your vow".

**C37 · Day four: the first eight brothers; "Make peace" (2:22–2:27)**
- **See:** Bhīma is struck, sinks, comes back; fourteen brothers at him together; eight helmets on the ground, one wide shot (6.60.24–33). Then the biggest picture of the day: Ghaṭotkaca on an Airāvata made by magic, and three elephants of the quarters over the evening clouds (6.60.48–54). Night. Duryodhana does all the duties of the camp, his face wet, eight empty beds (6.60.78–79). He goes to the old man with one lamp.
- **Lines:**
  - Dhṛtarāṣṭra: "Always, my child, you tell of mine as killed" (6.58.2, sense);
  - Bhīma: "Today I will kill them before your eyes, no doubt. So hold my horses well in the battle, driver" (6.60.10, sense);
  - Bhīṣma: "I do not like this fight with Hiḍimbā's evil-minded son" (6.60.67, sense);
  - Dhṛtarāṣṭra: "I see no shore of this grief at all, like a man who crosses the great ocean with his two arms" (6.61.8, sense);
  - Duryodhana: "on whom do Kuntī's sons lean, that they beat us at every step?" (6.61.29, sense); Bhīṣma: "Let peace be made with the Pāṇḍavas" (6.61.31, sense); "I think you are a cruel rākṣasa" (6.62.31, sense); "Where Kṛṣṇa is, there is dharma; where dharma is, there is victory" (6.62.34, sense); "let there be peace with the Pāṇḍavas" (6.64.15, sense).
- **SET@143** the elephants. **HOOK@145:** he understands, thinks highly of them, bows, and lies down on a white bed (6.64.11, 18). The CE gives no answer.
- **QUIET@144.** The first of **four nights** Duryodhana comes to Bhīṣma (days 4, 5, 8 and the last offer on the bed). Same lamp, same mat, the distance between them shorter each time [DESIGN].
- **Series:** the old song of Brahmā is S43; one image here.

**C38 · Days five and six: ten sons; the friend; the herb (2:27–2:32)**
- **See:** Bhīṣma meets Śikhaṇḍin for the first time and turns his car away; Arjuna sees it (6.65.28). Ten boys in bright mail ride out together (6.70.11–12); ten banners go down, one after the other, and no boy is shown dying. Bhīma's empty car (6.73.17). Red light: Bhīma answers Ulūka's message face to face (6.75.3–8). Yudhiṣṭhira smells two heads (6.75.59). Duryodhana, bleeding, and a herb: the arrow points drop into a bowl (6.77.10).
- **Lines:**
  - Sātyaki's sons: "Either you beat us and win fame in the battle, or we beat you and give joy to our father" (6.70.14);
  - Dhṛṣṭadyumna: "Where is Bhīma, dearer to me than my breath?" (6.73.19, sense); Viśoka: "Wait for me a moment, driver, and hold the horses" (6.73.22, sense);
  - Sañjaya: "a deed done by oneself is eaten by oneself" (6.73.3, sense);
  - Bhīma: "This is the time that has come, longed for through a heap of years" (6.75.3, sense);
  - Bhīṣma: "my life is not to be guarded now" (6.76.11, sense); "Either I shall beat the Pāṇḍavas in battle, or the Pāṇḍavas will beat me" (6.77.9, sense).
- **Beats:** HOOK@150: Bhīma answers the message of C23.
- **HOOK@148** the ten sons: **plant for 2B** (Bhūriśravas). **TURN@149:** the friendship of the war: **plant for 3A**, where nobody comes for Dhṛṣṭadyumna. **QUIET@151:** the herb, put on with the old man's own hand [DESIGN].
- **Plant:** the five sons of Draupadī, each with his face (four have a deed here, 6.75.33–49), for 3A.
- **Mention:** Arjuna spares his teacher's son (6.69.13–15): one look.

**C39 · Day seven: Yudhiṣṭhira's anger; the night of music (2:32–2:35)**
- **See:** the great circle from above, the widest top shot of the film (6.77.11–14). Virāṭa loses a second son beside him on one car (6.78.21–23). Mādrī's sons and Mādrī's brother shoot at each other, and are glad (6.79.44). Then Yudhiṣṭhira: the world loses its colour for four seconds; seers and gods pray for the peace of the worlds; and he breathes out (6.80.8–14).
- **Lines:**
  - narration: "In the mind of all beings: today this king in his anger will burn the three worlds" (6.80.10, sense);
  - Yudhiṣṭhira to Śikhaṇḍin: "Do not be a man of false promise, hero" (6.81.19, sense); "the colour of your face has no joy" (6.81.22, sense);
  - narration: "for there the great car-fighters spoke no word of the war" (6.82.55, sense).
- **HOOK@153** the anger under the patience. **QUIET@154:** they draw out the arrows, bathe, play and sing (6.82.53–54). **Music from both camps meets over the dark field. The still centre of the film.** No speech.
- **Plant:** Irāvat's face is seen here (6.79.12–22), one day before he dies.

### Act VIII · The eighth and ninth days; the tent (2:35–2:57)

**C40 · Day eight: Irāvat; Ghaṭotkaca's account (2:35–2:41)**
- **See:** two still armies that fight with their eyes first (6.83.24–25). Eight more brothers; "what he said in the hall is true" (6.84.29). A young man with horses of every colour. A light we know: Indra's palace, a boy bows to a father who has forgotten (6.86.10–13). Swans on the great sea (6.86.16). He pulls the lances out of his own body and fights with them (6.86.35). Snakes; then the shape of Suparṇa (6.86.66–69). One crown rolls. **Cut to Arjuna, fighting, a hundred cars away: he does not know** (6.86.75).
- **Lines:**
  - Duryodhana: "you always overlook us, as one who stands in the middle" (6.84.37, sense); Bhīṣma, his eyes full of tears: "you did not understand the truth, my child" (6.84.39, sense);
  - Irāvat: "I am Irāvat, good be with you; I am your son, lord" (6.86.11, sense); Arjuna: "In the time of war you must give us help" (6.86.14, sense);
  - Ghaṭotkaca: "that you beat the Pāṇḍavas in a false game of dice" (6.87.25, sense); "and that Draupadī Kṛṣṇā, in one cloth, in her month, was brought into the hall" (6.87.26, sense); "of these insults I will go to the end today" (6.87.28, sense);
  - Bhīṣma: "surely Hiḍimbā's son fights with king Duryodhana" (6.88.17, sense); Yudhiṣṭhira: "Go, guard Hiḍimbā's son" (6.89.10, sense);
  - Sañjaya and Bhīṣma: "Fight! Do not run! This is rākṣasa magic in the battle" (6.90.44, sense).
- **SET@157** snakes and Suparṇa; **HOOK@156** "I am your son"; **SET@159** Bhagadatta's Supratīka, and the spear broken over a knee (6.91.61–62). **TURN@160:** Bhīma walks to two men and tells them; we do not hear the words (6.91.81). **QUIET@160.**
- **Duryodhana's honour:** he stands like a hill when it was time to go (6.88.12). Play it straight.
- **Not CE:** Irāvat's offering of himself to a goddess, and any wedding night; the mother has no name here.

**C41 · "Shame on wealth"; golden lamps; "proof enough" (2:41–2:45)**
- **See:** Arjuna breathes like a snake (6.92.1). The Gītā's question over his own dead son, and this time **no one answers**. A field at night like a sky with stars (6.92.75). Then the grandest procession of the film: golden lamps with scented oil, sandal, a crown, people's hands (6.93.18–33): all this gold rides to take an old man's weapon away.
- **Lines:**
  - Arjuna: "Shame on wealth, for which such a killing of kinsmen is done!" (6.92.5, sense); "What shall we get, Kṛṣṇa, by killing the kinsmen who have come together?" (6.92.6, sense); "Shame on living by the kṣatriya's trade!" (6.92.9, sense);
  - Karṇa: "Let Bhīṣma go quickly from the great battle" (6.93.8, sense);
  - Duryodhana, in tears: "give leave to Karṇa, who shines in battle" (6.93.40, sense);
  - Bhīṣma: "Why, Duryodhana, do you pierce me so with word-arrows?" (6.94.4, sense); **"that is proof enough"** (6.94.5–10), six times; "For a man about to die sees all trees golden" (6.94.12, sense); "Sleep well, son of Gāndhārī" (6.94.18, sense).
- **HOOK@161; SET@163** the ride of lamps; **HOOK@164:** five scenes of 1A and 1B come back in one breath each (A26, B19, B35–B39, B16).
- **Care:** 6.94.16–17 is Bhīṣma's own rule; no sneer is added.

**C42 · Day nine: the whip (2:45–2:51)**
- **See:** a horse weeps (6.95.48). Many round one boy, and this once his father comes (6.97.29–33): **frame it so that 2B can repeat it without him.** Bhīṣma burns the army; a plain with thousands running and **no two together** (6.102.25). Kṛṣṇa says the words of day three again. Arjuna looks aside, his face down (6.102.35). The reins; the whip.
- **Lines:**
  - Duryodhana: "Let us not have the tiger killed by Śikhaṇḍin as by a wolf" (6.95.15, sense);
  - Kṣatriyas: "By Duryodhana's fault the Kauravas go to their end" (6.99.39, sense);
  - Kṛṣṇa: "This is the time that has come, Pārtha, the one you longed for" (6.102.31, sense);
  - Arjuna: "To kill those who should not be killed, and a kingdom with hell at its end; or the pains of life in the forest: which would be the good deed for me?" (6.102.36, sense);
  - Bhīṣma: "Come, come, lotus-eyed, god of gods, honour to you" (6.102.60, sense); "if I am killed by you in battle, god, it is my highest good" (6.102.61, sense);
  - Arjuna: "The world will call you a speaker of lies, Mādhava. For all this burden is mine. I will kill him of the firm vow" (6.102.67, sense).
- **QUIET@165** the horse. **HOOK@168** Arjuna looks aside. **SET@169 (9):** he runs, **whip in hand**, his arms his weapons (6.102.53–54). Same marks, same ten steps as C36; no wheel, no sky: a man. It must frighten more.
- **TURN@170:** then "his mind was glad" (6.55.101); now **he says nothing**, angry, and climbs the car again (6.102.70). That silence is the hinge of the film.
- **Not CE:** a chariot wheel; Bhīṣma boasting that he will make him take up a weapon.

**C43 · The tent (2:51–2:57): the heart of 2A**
- **See:** the king of dharma at the end of his strength. Kṛṣṇa sits, quiet now, and says why he ran. Six men cross the dark field without weapons or mail (6.103.53), the way the king crossed it on the first morning. One lamp. "Welcome", again and again, with love (6.103.55–57). An old man teaches his own death like a lesson in arrays. One of the six has stopped looking at him. Then a small boy grey with dust, and a white cloth.
- **Lines:**
  - Yudhiṣṭhira: "I have no love for war, Kṛṣṇa; for Bhīṣma kills us always" (6.103.19, sense);
  - Kṛṣṇa: "Your brother is my friend, my kinsman and my pupil. I would cut out my own flesh and give it for Arjuna's sake" (6.103.33, sense);
  - Yudhiṣṭhira: "Children we were and without a father, and he brought us up" (6.103.48, sense); "Shame on living by the kṣatriya's trade!" (6.103.49, sense);
  - Bhīṣma: "Welcome to you, Vārṣṇeya; welcome to you, Dhanaṃjaya; welcome to the son of Dharma, to Bhīma, and to the twins" (6.103.55, sense); Yudhiṣṭhira: "Tell us yourself the way to kill you" (6.103.59, sense);
  - Bhīṣma: "I give you leave, sons of Pṛthā: strike as you please" (6.103.66, sense); "Let Arjuna, brave in battle, put Śikhaṇḍin before him" (6.103.77, sense);
  - Arjuna: "Climbing on his lap as a child I called him 'Father'" (6.103.87, sense); "'I am not your father, bhārata, I am your father's father': he who said this to me in childhood, how am I to kill him?" (6.103.88, sense);
  - Kṛṣṇa: "This was seen long ago by the gods" (6.103.92, sense); Arjuna: "We will put Śikhaṇḍin before him" (6.103.98, sense).
- **QUIET@173; HOOK@175:** he gives the way. **TURN@176:** the plan is spoken by Arjuna's own mouth.
- **One prop:** a child's dusty handprint on white cloth [DESIGN]; the CE gives the dust and the lap (6.103.86–87). The print is on the same cloth in C45.
- **Care:** 6.103.72–74 and 6.103.78 are not spoken. "Śikhaṇḍin, brave, victor in the fight" (6.103.75) stays.
- **Not CE:** five golden arrows; the exchange of a crown; Draupadī at his feet.

### Act IX · Day ten; the bed of arrows (2:57–3:22)

**C44 · Śikhaṇḍin at the point (2:57–3:01)**
- **See:** conches white as curd (6.104.2–3); one figure in front of the whole army: an honour, shot as one. Two people look at each other. Bhīṣma pays a bill to Duryodhana. Droṇa's arrows leap by themselves (6.108.5). Duḥśāsana has his best hour (6.106.24–45). Then car beside car, the noise drops, two men.
- **Lines:**
  - Bhīṣma: "Shoot as you like, or do not; I will not fight you in any way" (6.104.41, sense); Śikhaṇḍin: "Shoot as you like, or do not: you will not get away from me alive. Look well at this world, Bhīṣma" (6.104.47, sense): **the same Hindi; the answer has the last word**;
  - Arjuna: "finish the grandfather" (6.104.53–58), three times, his eyes each time somewhere else;
  - Bhīṣma: "Today I shall free myself of my great debt to you, the debt of my master's rice-ball" (6.105.27, sense);
  - Droṇa: "For who would not wish that his dear son should live for endless years?" (6.108.40, sense): **plant for 2B**;
  - narration: "For your men Bhīṣma was the stake in the battle: there the dice game had come" (6.110.43, sense);
  - Bhīṣma: "I am very weary, my child, of this body; and my time has gone in killing very many living beings in war" (6.111.14, sense); "make your effort for my death, if you wish what is dear to me" (6.111.15, sense).
- **HOOK@177** the look; **HOOK@180** the second asking.
- **Close-up pair:** he does not strike, "and he did not understand it" (6.112.80): one long shot of each, no explanation.
- **Care:** 6.108.17–19 not spoken; the film adds nothing on Ambā: the CE lets Śikhaṇḍin say only "I have heard of your battle with Jāmadagnya" (6.104.43, sense).

**C45 · The fall (3:01–3:08)**
- **See:** "as a man hurt by heat takes streams of water" (6.112.100): one slow shot, his face up. A weapon like fire drawn back because one body stands in its way (6.112.136–137). Bow after bow is cut. The palm falls at last (6.114.23). He thinks; and in the sky stand **the seven he never met: the Vasus**, same faces, same light as A02 (6.114.34). Scented wind, drops of water (6.114.36). Only he and Sañjaya hear. Then the arrows whose hand he knows. Sword and shield; the shield goes into a hundred pieces (6.114.65). "A finger's breadth" (6.114.80). The car is empty.
- **Lines:**
  - Bhīṣma, thought: "So I think that my time of death has now come" (6.114.33, sense);
  - the Vasus: "What you have resolved, hero, is very dear to us" (6.114.35, sense);
  - Bhīṣma, smiling, to Duḥśāsana: **"these are not Śikhaṇḍin's arrows"** (6.114.55–60), six times, whole; "These are Arjuna's arrows" (6.114.60, sense);
  - narration: "with Bhīṣma fell the hearts of us all" (6.114.83, sense); "he did not touch the ground" (6.114.84, sense);
  - voices in the sky: "How will great-souled Gāṅgeya make his end, now the southern course has come?" (6.114.88, sense); Bhīṣma: "I am here" (6.114.89).
- **HOOK@182, SET@184 (10)** the ring of armies, **TURN@185** the smile, **SET@187 (10)** the fall. From the empty car **no music**; one voice, 6.114.83.
- **Recall:** held above the ground once before (C24; 5.183.11–14). "I stand" (6.40.73) and "I am here" (6.114.89): *sthito 'smi* both times; one Hindi verb.
- **No gore:** a hedge of shafts and light between them; the white cloth with the child's handprint is the last thing we see before the ground.
- **Not CE:** a crab cut open by its young in 6.114.60 (the CE has cows in the month of Māgha).

**C46 · Swans; they weep, they dance; the pillow (3:08–3:14)**
- **See:** swans over the red field: his mother does not come, she sends (6.114.90–93). One wide shot with everything in it: some weep, **Bhīma claps his arms and dances** (6.114.108), some blame the kṣatriya's order, some honour him (6.114.110). Droṇa hears and falls from his car (6.115.24). The war stops man by man. Kurus and Pāṇḍavas bow together. Three arrows; a white head comes to rest.
- **Lines:**
  - Bhīṣma to the swans: "I shall go to my own place, that was mine of old, when the sun has turned to the north. Swans, I tell you the truth" (6.114.97, sense);
  - Dhṛtarāṣṭra: "Surely my heart is made of stone, Saṃjaya" (6.115.4, sense; pair of 6.15.53 in C29);
  - Bhīṣma: "Welcome to you, you of great fortune" (6.115.31, sense); "My head hangs too much; let a pillow be given" (6.115.32, sense); "These are not fit for the beds of heroes, princes" (6.115.34, sense);
  - Arjuna, his two eyes full of tears: "I am your servant. What is to be done, grandfather?" (6.115.38, sense);
  - Bhīṣma: "You have brought me what suits my bed, Pāṇḍava" (6.115.45, sense); "Cease from the battle, kings, throw away your enmities" (6.115.50, sense); "Give them what is due, honour the healers, and let them go" (6.115.52, sense);
  - Kṛṣṇa: "By good fortune you win, Kauravya" (6.115.61, sense), and Yudhiṣṭhira hears it with 6.103.48 still on his face.
- **QUIET@190; TURN@191** the pillow.

**C47 · The whole family, one last time; "Let the war end with me" (3:14–3:18)**
- **See:** the next morning. Girls scatter sandal and grain; children, old people, players (6.116.3–4). Mail off, weapons down, **Kurus and Pāṇḍavas sit round him together, "loving each other, as before, each by his age"** (6.116.5–6): the schoolroom order of A11. The widest and quietest shot of the film. One arrow into the earth at his right side; clear cold water (6.116.22–24).
- **Lines:**
  - Bhīṣma: "Give me water, Arjuna, to cool my body" (6.116.18, sense);
  - Bhīṣma to Duryodhana: "so long, my child, let your peace be made" (6.116.41–44), the refrain; "**Let the war have its end in me, my child; make peace with the Pāṇḍavas**" (6.116.46, sense); "By my end let there be peace for the people" (6.116.49, sense).
- **Beats:** QUIET@194: girls with sandal and grain. HOOK@195: he asks for water, and refuses the kings' cool jars (6.116.10–13).
- **HOOK@197:** no answer. The CE gives none. Ten seconds on Duryodhana's face: he almost.
- **Not CE:** Gaṅgā rising to give him drink; any answer of Duryodhana (*0503).

**C48 · Karṇa (3:18–3:22): the end**
- **See:** the kings have gone; the old man's eyes are closed. A man comes in haste, a little afraid (6.117.2), and falls at his feet. The eyes open slowly. The guards are sent away. **One arm** (6.117.7).
- **Lines:**
  - Karṇa: "I am Rādheya, best of Kurus, who was always before your eyes, and wholly hated by you, though without fault" (6.117.5, sense);
  - Bhīṣma: "You are Kuntī's son, not Rādhā's" (6.117.9, sense); "I have no hate for you, my child, I tell you the truth" (6.117.10, sense); "Fearing a split in the family I always spoke hard words" (6.117.13, sense); "Go to them, long-armed one, if you wish what is dear to me" (6.117.19, sense);
  - Karṇa: "I know all this, very wise one, no doubt" (6.117.21, sense); "But Kuntī cast me off, and the sūta brought me up" (6.117.22, sense); "Who could turn fate back by man's work?" (6.117.24); "Give me leave, father" (6.117.27, sense);
  - Bhīṣma: "I give you leave, Karṇa: fight, wishing for heaven" (6.117.29, sense); "For a long, long time I made my effort for peace, and could not do it" (6.117.33, sense).
- **Beats:** TURN@200: Karṇa says that he knows it, and that he will not turn.
- **END@202:** he bows, asks his grace, gets on the car and drives to Duryodhana (6.117.34). The wheels go away over the plain; one lamp stays, and a white head on three arrows. Black. Then, over black, one more turn of a wheel: 2B.
- **The third time** he is told who he is (C19 Kṛṣṇa, C20 Kuntī, here). Only here does someone hold him.
- **Not CE:** Karṇa naming his wife among what he has given up.

## 5. Character introduction plan

These are the faces new in 2A, or seen here for the first time at full size. Those carded in 1A or 1B keep their card. The marker is a CE detail (or, where marked, a [DESIGN] sign from the registers) that makes the face easy to find again.

| Character | First on screen | Introducing deed | Name card | Marker |
|---|---|---|---|---|
| The old Vṛṣṇi | C02 · UD-01-01 | Sits in front with Virāṭa and Drupada | none: the CE gives no name (5.1.3) | Tiny in a big seat [DESIGN] |
| Drupada's priest | C02 · UD-01-07 | Is sent, because he is old and a brahmin (5.6.16) | द्रुपद के पुरोहित | A staff; dust to the knee [DESIGN] |
| Kṛtavarman | C05 · UD-03-01 | Comes to Duryodhana with the Bhojas | कृतवर्मा · भोज | Garlands of forest flowers (5.19) |
| Bhagadatta | C05 · UD-03-01; at full size C37, C40 | Holds Bhīma's side with one elephant | भगदत्त · प्राग्ज्योतिष | The elephant Supratīka |
| Bhūriśravas | C05 · UD-03-01; C38 · BH-09-04 | Meets ten boys alone | भूरिश्रवा · सौमदत्ति | The sacrificial post on his banner (6.70.9) |
| Satyabhāmā | C10 · UD-07-12 | Sits with Kṛṣṇa, Arjuna and Draupadī | (carded in 1B) | — |
| Dambhodbhava | C15 · UD-09-01 | "Is there anyone better than me?" | none: a told tale | Reeds in his soldiers' eyes (5.94) |
| Ulūka | C23 · UD-12-07 | Is sent with the message | उलूक · शकुनि-पुत्र | The gambler's son (5.157.3) |
| Rukmin | C22 · UD-12-05 | Offers help to a man who is not afraid | रुक्मी · भोजकट | The sun-coloured banner (5.155) |
| Ambā, grown in anger | C24 · UD-13-03 | Speaks; is sent away; is not taken back | (carded in 1A) | Her eyes: the same eyes as Śikhaṇḍin [DESIGN from 5.188.12] |
| Rāma Jāmadagnya | C15 · UD-09-01 (speaks in the hall); C24 · UD-13-09 (young Bhīṣma's teacher) | Tells the tale; fights his pupil | राम · जामदग्न्य | Matted hair, bow, sword, axe (5.176.16) |
| The Vasus as eight brahmins | C24 · UD-13-12 | Hold a falling man above the ground | none | Like fire (5.183.11) |
| Sthūṇa the yakṣa | C24 · UD-13-18 | Lends what should not be lent | स्थूणाकर्ण · यक्ष | Honey-coloured eyes (5.192.23) |
| The ten commanders | C27 · BH-03-06 | Dress to die | one caption for all ten | Black deerskins, muñja-grass garlands (6.16.37–38) |
| Yuyutsu | C33 · BH-05-08 | Crosses over with a drum | युयुत्सु | One Kuru cloth among white horses [DESIGN] |
| Uttara | C34 · BH-05-13 | Rides an elephant at Śalya | (carded in 1B) | Hook and lance |
| Viśoka | C37 · BH-08-04 | "Hold my horses" | विशोक · भीम का सारथि | A man beside an empty car |
| Lakṣmaṇa | C35 · BH-06-10 | Meets his cousin Abhimanyu | लक्ष्मण · दुर्योधन-पुत्र | Seen again in 2B |
| Sātyaki's ten sons | C38 · BH-09-04; seen earlier in C35 behind their father [BRIDGE] | "And give joy to our father" | one caption for all ten: the CE gives no names here | Ten banners |
| Draupadī's five sons | C38 · BH-09-11, one by one | Four of them are named here, each with a deed (6.75.33–49); the fifth rides beside them | one caption for all five, no single names (section 7) | Needed for 3A |
| Śaṅkha | C35 (beside Virāṭa); C39 · BH-09-15 | Fights on his father's car | शंख · विराट-पुत्र | Falls beside his father (6.78.22) |
| Irāvat | C39 · BH-09-16, then C40 · BH-10-05 | "I am your son, lord" | इरावान · अर्जुन-पुत्र | Horses of every colour (6.86.15) |
| Alambusa | C40 · BH-10-06 | Takes the shape of Suparṇa | अलम्बुस · राक्षस | — |
| The form of Time | C31 · BH-04-20 | Speaks | none | No edge to the frame |
| Śikhaṇḍin | (carded in 1B); at full size C38 · BH-09-01, C44 · BH-12-01 | Bhīṣma turns his car away | — | A plain dark banner with no sign [DESIGN]; the CE does not say what is on it |

Rules:
- Name cards appear in Devanagari, with one CE epithet and nothing else.
- A character seen only once (MENTION) gets a caption, not a card.
- **On the field a banner is a name card.** Each day opens with the banners of the men who matter that day, and nobody else's.
- 6.70 does not name Sātyaki's sons, so the film does not.

## 6. Told tales: mirrors in the film, full stories in the series

In the film a told tale appears only at the moment the CE tells it. Two styles are used:
- **inlay** (`STY_INLAY`) for tales about other people;
- **memory** (live action, memory grade) for what a person tells of their own life: Bhīṣma's telling in C24, Arjuna's lap in C43, Irāvat's meeting with his father in C40.

| Mirror in the film | Where | Length |
|---|---|---|
| Nahuṣa falls from the litter as a snake (Śalya's promise) | C04 | 15 s |
| Dambhodbhava and a fistful of reeds | C15 | 40 s |
| Garuḍa under one arm; Yayāti in the smoke | C15 | 20 s |
| Vidurā: one line | C18 | 10 s |
| Bhīṣma tells Ambā's story against himself (**memory**) | C24 | 3½ min |
| The hare in the moon; the land from above | C26 | 20 s |
| Irāvat before his father (**memory**) | C40 | 30 s |
| Six recalls in "that is proof enough" (shots of 1A and 1B) | C41 | 30 s |
| A child grey with dust on a white lap (**memory**) | C43 | 15 s |

### Series table (checked by the script)

These cards are not in the theatrical cut, or appear there only as a mirror. The episode numbers carry on from 1B (S16–S31). Their home is `03_Screenplays/Series_2A/`; which of them are written is in section 5 of the series bible there.

| Ep | Episode | Cards |
|---|---|---|
| S32 | The Victory of Indra: Triśiras, Vṛtra, Nahuṣa, Śacī | UD-02-03..UD-02-12 |
| S33 | Vidura's night | UD-05-02, UD-05-04..UD-05-09, UD-05-11, UD-05-12 |
| S34 | Sanatsujāta: "I call carelessness death" | UD-06-01..UD-06-05 |
| S35 | Mātali's son-in-law: Sumukha and Garuḍa | UD-09-02..UD-09-05 |
| S36 | Gālava, Mādhavī, Yayāti | UD-09-07..UD-09-13 |
| S37 | Vidurā and her son | UD-10-02..UD-10-04 |
| S38 | The Kuru line, as its elders told it in the hall | UD-11-11, UD-11-13 |
| S39 | Rukmin, whom nobody wants | UD-12-05 |
| S40 | Ambā and Śikhaṇḍin | UD-13-02..UD-13-19 |
| S41 | The map of the world | BH-02-02..BH-02-05, BH-02-07, BH-02-08 |
| S42 | The Gītā, whole (6.23–6.40) | BH-04-14..BH-04-16, BH-04-18, BH-04-25, BH-04-27, BH-04-28 |
| S43 | The old song: Brahmā on Gandhamādana | BH-08-09 |

- **S42** is different from the others: the CE's 700 verses, complete and in order, in the same place and light as C28 and C30–C32. The cards listed are only those that the film does not play in full.
- **S40** carries a help-line card, like the other episodes on this subject.

### Deferred table (checked by the script)

2A defers nothing and receives nothing.

## 7. CE knots: decisions to lock before the screenplay

| Where | The knot | Proposed staging |
|---|---|---|
| C04 · UD-02-12 | Nahuṣa: ten thousand years as a snake, then heaven (5.17.15), and freed by Yudhiṣṭhira (3.178.40) | Śalya tells his version; Yudhiṣṭhira listens; only his face |
| C09, C16 · UD-07-11, UD-09-18 | The needle's point is said to the father (5.57.18) and in the hall (5.125.26) | At full size once: in the hall |
| C15, C16 · UD-08-19, UD-09-15 | The offer in the hall is half the kingdom (5.122); Kṛṣṇa reports later a last offer of five villages (5.148.14–16) | The hall as spoken; the report as he tells it |
| C21 · UD-11-11, UD-11-14 | The elders' speeches in Kṛṣṇa's report (5.145–5.148) are not those of 5.123–5.127; Bhīṣma is already called the general (5.148.4–5) | The hall as spoken; Vidura's flash as reported; the consecration at its own place (5.153) |
| C23 · UD-12-10 | Who takes whom: 5.56.12–23 and 5.161.5–10 | 5.161 |
| C24 · UD-13-03 | Ambā: "this was my father's wish too" (1.96.48) and "not known to my father" (5.171.6) | 1A stays; in 2A Bhīṣma tells it as 5.171 |
| C25, C26 · UD-14-03, BH-01-01 | Which half of the field: 5.196.11, or 6.1.5; 6.20.5; 6.77.20 | Pāṇḍavas west, Kurus east, always. The morning sun is in the Pāṇḍavas' eyes, the evening sun in the Kurus' |
| C27 · BH-03-06 | Bhīṣma's palm: golden (6.16.41), silver (6.44.48), silver with gold (6.45.25) | A silver palm decked with gold, five stars |
| C28 · BH-04-01 | Duryodhana names Karṇa, who is not on the field (6.23.8) | As spoken; the camera finds the empty place |
| C29 · BH-03-01 | "Killed" (6.14.3), but he lives on until 13.154 | "Killed" is Sañjaya's word; never a caption |
| C29 · BH-03-01 | Sañjaya comes from the field (6.14.1); and sees all from where he sits (6.2.9–12) | He comes in once, with dust on him; after that he sits and sees |
| C30 · BH-04-06 | *arthakāmān* (6.24.5): "who want my good" or "who want wealth" | One Hindi word that can carry both |
| C35, C37 · BH-06-08, BH-08-04 | Bhīma's driver: Aśoka (6.50.64), Viśoka (6.60.8 and after) | Viśoka |
| C36, C42 · BH-07-08, BH-11-11 | *viṣṭabhya pādau*: he holds Kṛṣṇa's feet, or plants his own | Stage it so that both are true |
| C38 · BH-09-11 | Two of Draupadī's sons have two names. Arjuna's son is Śrutakarman in 1.213.72 and 3.224.10, Śrutakīrti in 1.90.82 and 3.13; Sahadeva's is Śrutasena in 1.213.73 and 3.224.10, Śrutakarman in 1.90.82. In the war (6.75; 8.9–10; 10.8.55–57) both Śrutakarman and Śrutakīrti fight, side by side | Each name as its own verse has it (the rule of B05 and B18). No single name on a caption for these two, so that the films never contradict each other |
| C40 · BH-10-05 | Irāvat's mother: a widow, no name (6.86.6–8); Ulūpī in 1.206 | One second of the face from 1A; no name spoken |
| C41 · BH-10-14 | 6.92.10: the e-text reads *mamaibhirucitaṃ*, which can be split in two ways | Look at the printed book before this half-line is locked; leave it out of the film |
| C45 · BH-12-17 | The boon: death at his own wish (1.94.94); also "not to be killed in battle" (6.114.33) | Each as it is said |
| C45 · BH-12-19 | Who shouts "Run at Gāṅgeya!" (6.114.66)? | The CE names nobody: a voice in the crowd |
| C48 · BH-13-11 | "Your brothers of one womb" (6.117.19) | Said to Karṇa alone, the guards sent away. Nobody else hears |

## 8. Deliberately not shown (for the QR verification video)

| Popular version | What the CE says | Card |
|---|---|---|
| Kṛṣṇa pretends to sleep | He is asleep; on waking he sees Arjuna first (5.7.8) | UD-01-08 |
| Kṛṣṇa eats Vidura's greens, or the banana peel | "Clean, good food" at Vidura's house (5.89.39–41, sense); no greens, no peel | UD-08-17 |
| The Kauravas throw ropes on Kṛṣṇa | Only the plan, read on their faces by Sātyaki (5.128) | UD-09-24, UD-09-26 |
| The blind king is given eyes in the hall | Droṇa, Bhīṣma, Vidura, Sañjaya and the seers see (5.129.13); *0495–*0496 for the king | UD-09-26 |
| Draupadī keeps her hair unbound for thirteen years | Her hair is softly gathered; she holds it in her left hand (5.80.33–36) | UD-08-07 |
| Kṛṣṇa sent the cloth in the dice hall | He says: a debt (5.58.21). She says: "in my mind" (5.80.26). No verse says he sent it | UD-07-12, UD-08-07 |
| Karṇa refuses only out of anger | He speaks of Rādhā's milk, of his wives and sons, and of his word (5.139) | UD-11-02 |
| Bhīṣma forbids Karṇa to fight | Karṇa lays down his own weapons (5.61.13; 5.153.25) | UD-07-14, UD-12-02 |
| Ulūka tells the tale of the cat and the mice | App. I no. 9 | UD-12-08 |
| Arjuna's hymn to Durgā before the battle | App. I no. 1 | BH-03-13 |
| Time stands still for the Gītā | Nothing of the kind is said; the armies see a car that stands | BH-04-05 |
| Yudhiṣṭhira walks barefoot | "On foot" (6.41.6–8, sense) | BH-05-01 |
| Śveta, commander of the first day | No Śveta in the CE's Bhīṣmaparvan (App. I no. 4) | BH-05-13 |
| Kṛṣṇa lifts a chariot wheel | The first time his discus, "with the fair navel" (6.55.86); the second time a whip (6.102.54) | BH-07-07, BH-11-10 |
| "You have broken your vow" on the third day | Not said there. On the ninth day Arjuna says: "you must not make false what you said" (6.102.66) | BH-07-08, BH-11-11 |
| Bhīṣma swears to make Kṛṣṇa take up a weapon | In no layer we read | BH-11-10 |
| Irāvat offers himself to a goddess; Kṛṣṇa marries him as a woman | In no layer we read | BH-10-05 |
| Five golden arrows; the exchange of the crown | In no layer we read | BH-11-15 |
| Draupadī comes veiled to Bhīṣma's feet | She is at Upaplavya (5.149.55) | BH-11-15 |
| Bhīṣma falls with "not two fingers' breadth" unpierced | Not one (6.114.80) | BH-12-19 |
| Bhīṣma falls at noon, or on a date | "When a little of the day was left" (6.114.81); the CE gives no date | BH-12-20 |
| Gaṅgā comes up to give her son water | "A stream of water, clean, cold" (6.116.23, sense), on the next morning | BH-13-08 |
| Duryodhana answers the last offer | The CE gives him no answer (*0503) | BH-13-09 |

## 9. If a shorter cut is needed (to 3h08)

These trims keep every MAIN card: a cut card becomes a line or a caption, and stays placed. Total: −14 min. Run the checker after any trim; the beat rules must still hold.

| Trim | Saves |
|---|---|
| C02: the council to Kṛṣṇa, Balarāma, Sātyaki, Drupada, one line each | 1 min |
| C06: Sañjaya at Upaplavya: the greetings of the road become one shot | 1 min |
| C08: Arjuna's message to two of its verses | 1 min |
| C11: Arjuna's and Nakula's speeches as one line each | 1 min |
| C15: Garuḍa and Yayāti as a caption; Dambhodbhava kept | 1 min |
| C16–C17: the elders' second round as faces only | 1 min |
| C21–C22: the lists of commanders as banners | 1 min |
| C24: Ambā from 3½ to 2½ minutes; the crooked river and the yakṣa as one shot each | 1 min |
| C30: two of the six questions as looks | 1 min |
| C35: Kaliṅga from one minute to 30 seconds; Droṇa and Dhṛṣṭadyumna as one shot | 1 min |
| C37: Bhagadatta's first charge as one shot | 1 min |
| C38: Duryodhana's fall and the herb kept; the sixth day's arrays go | 1 min |
| C40: the king of Vaṅga and Droṇa's faint go | 1 min |
| C44: Duḥśāsana's hour and the pairs to one minute | 1 min |

**Never trim:**
- the cold open;
- Karṇa laying down his weapons;
- Draupadī's hair;
- the needle, and the laugh;
- Karṇa with Kṛṣṇa, and with Kuntī;
- the interval;
- the form of Time, and "do as you wish";
- Yudhiṣṭhira's walk;
- the wheel, and the whip;
- the ten sons;
- the night of music;
- the tent;
- any minute of C45–C48.

## 10. Beat map

The minute-by-minute table, the hook list and the per-sequence continuity checklist (sets and characters from the 05 registers) are generated in `generated/BEAT_MAP_2A.md`.
