# Film 1A · प्रतिज्ञा (Ādi + Sabhā)

**Story Design Document · v1 · 19 Dec 2026.** This is the design of the theatrical film, sequence by sequence, built only from the scene spines in `01_Research/04_Scene_Spine_P01-04/` (BORI CE). The screenplay comes next and will follow this document.

- **Running time:** 3h15 (195 min), with the interval at 1:30.
- **How it is checked:** `python3 -I tools/check_story.py` reads the three tables in this file (sequences, series, deferred), then checks three things:
  - every card of the Ādi and Sabhā spines is placed;
  - the minutes add up;
  - the beat rules hold.
- **What the check writes:** the minute-by-minute map `generated/BEAT_MAP_1A.md` and the chart `generated/INTENSITY_1A.svg`.
- **Cards:** every scene names its spine card IDs. Only the "Lines (CE)" of those cards may be spoken. Anything written to join scenes is [सेतु]/[BRIDGE]: it adds no event, no result and no fact.

![1A beat/drop map](generated/INTENSITY_1A.svg)

---

## कैप्टन के लिए: एक नज़र में

**कहानी एक वाक्य में:** एक बेटा अपने पिता के लिए एक **वचन** देता है, और उसी वचन से निकली हर बात एक परिवार को उस सभा तक ले आती है जहाँ वही बेटा, अब पितामह, एक औरत के सवाल का जवाब नहीं दे पाता।

**फ़िल्म का धागा: "वचन जो बाँध लेता है"।** 1A का हर बड़ा मोड़ CE में किसी का बोला हुआ वचन है:
1. भीष्म की प्रतिज्ञा;
2. किंदम का शाप;
3. कुंती का मंत्र;
4. द्रोण की गुरु-दक्षिणा;
5. कुंती का "मिलकर भोगो";
6. नारद का नियम;
7. युधिष्ठिर का "बुलाए जाने पर मैं पीछे नहीं हटता" (2.52.16);
8. भीम की प्रतिज्ञाएँ;
9. नारद की भविष्यवाणी।

दर्शक हर बार देखेगा कि एक वचन ने किसी के हाथ बाँध दिए। यही 1A की रीढ़ है, और ये सब CE है।

**ढाँचा:**

| हिस्सा | समय | क्या होता है | ऊँचाई |
|---|---|---|---|
| शुरुआत | 0:00–0:17 | सर्प-यज्ञ की आग पर सवाल, गंगा, बाणों का बाँध, **भीष्म की प्रतिज्ञा, फूलों की बारिश, टाइटल** | पहले 17 मिनट में दो बड़े hook |
| अंक 1: वचन | 0:17–0:36 | काशी स्वयंवर में अकेला भीष्म, अम्बा, नियोग की रात, गांधारी की पट्टी, नदी में बहता कर्ण | |
| अंक 2: वारिस | 0:36–1:04 | किंदम का शाप; **एक ही दिन भीम और दुर्योधन का जन्म** (गीदड़ और फटती चट्टान, एक साथ कटते हुए); पांडु की मृत्यु; द्रोण; एकलव्य | |
| अंक 3: रंगभूमि और आग | 1:04–1:30 | **रंगभूमि में कर्ण** ("बाणों से बोलो", सूरज और बादल, कृप का सवाल); द्रुपद बंदी; लाक्षागृह | |
| **INTERVAL (1:30)** | | **लाक्षागृह जलता है। हस्तिनापुर रोता है "आज मेरा भाई पांडु मरा", और अँधेरे जंगल में भीम पाँचों को उठाए दक्षिण जाता है।** | 10 |
| अंक 4: द्रौपदी | 1:30–2:22 | हिडिम्ब, बक; **वेदी से द्रौपदी**; स्वयंवर (मछली नहीं, यंत्र और निशाना); पाँच पति; इंद्रप्रस्थ; सुभद्रा; **खाण्डव दहन** | |
| अंक 5: सभा | 2:22–3:15 | मय-सभा, जरासंध, शिशुपाल का सिर, स्फटिक का फ़र्श; **द्यूत: "पहले किसे हारा?", वस्त्र, जाँघ, चारों प्रतिज्ञाएँ, नारद: "चौदहवें वर्ष"** | आख़िरी 30 मिनट लगातार ऊपर |

**बोर न हो, इसके लिए जाँचे गए नियम** (script खुद जाँचता है):
- हर 12 मिनट के अंदर एक hook है। असल में हर 2–4 मिनट में एक है।
- हर बड़े action के बाद 8 मिनट के अंदर एक शांत पल आता है।
- इंटरवल 46% पर है।
- आख़िरी 30 मिनट में फ़िल्म की सबसे ऊँची तीव्रता आती है, और 4 मिनट से ज़्यादा ढील कहीं नहीं है।

**लंबाई पर मेरी साफ़ राय:**
- हमने 3h10 सोचा था। बिना कुछ छोड़े ये **3h15** बनती है।
- 10 मिनट कम करने हों, तो सेक्शन 9 में लिखा है कि कहाँ से कटें।
- मेरी सलाह है कि 3h15 ही रखें। ये RRR या Animal जितनी लंबी है, और हर मिनट में कुछ हो रहा है।

---

## 1. The central story

**Whose film:** Bhīṣma's word, carried by the Pāṇḍavas and Draupadī.

**The question the audience carries:** *Can anyone break what a word has bound?* Every turn of 1A is a spoken word that binds someone. Each one is a CE event:

| # | The word | Card |
|---|---|---|
| 1 | Devavrata's vow | AD-12-11 |
| 2 | Kiṃdama's curse | AD-13-11 |
| 3 | Kuntī's mantra | AD-13-04, AD-14-05 |
| 4 | Droṇa's fee | AD-15-15, AD-16-03 |
| 5 | Kuntī's "Enjoy it all together" | AD-17-26 |
| 6 | Nārada's rule | AD-18-16 |
| 7 | Yudhiṣṭhira's "Challenged, I never turn back" | SA-05-10 |
| 8 | Bhīma's vows | SA-06-16, SA-07-02, SA-07-11 |
| 9 | Nārada's prophecy | SA-07-15 |

**The arc:**
- A prince gives up the throne and marriage so that his father may marry (AD-12-11).
- From that one word comes everything that follows:
  - a regent holding a throne;
  - a blind elder king;
  - a younger king cursed to die in love;
  - five sons from gods, and a hundred from a ball of flesh;
  - the son of the blind king who will not accept second place;
  - the sūta's son who is turned away and finds a friend in him;
  - fire in the night;
  - a bride won with a bow;
  - a city and a burning forest;
  - a hall built by an asura.
- In the dice hall the same man, now the grandfather, is asked a question by Draupadī. His answer is "dharma is subtle" (SA-06-11).
- The film ends on four vows, the walk into exile, and Nārada's "in the fourteenth year" (SA-07-15).

**The bookend:**
- **Opening:** a fire, and a question about how the breach came about (1.54.19).
- **Ending:** the same Kuru elders "left the hall" (2.72.24, in Dhṛtarāṣṭra's memory) while Saṃjaya says "Time does not raise a stick" (2.72.11).
- **The first big image** is Bhīṣma under falling flowers (1.94.90). **The last** is Bhīṣma walking out of an empty hall.

**Karṇa's thread (1A half):**
- The child on the river (AD-13-04).
- At Droṇa's school (AD-15-13).
- The arena: the arm-slap, "speak with arrows", the Sun and the clouds, Kṛpa's question, Aṅga, and looking at the Sun (AD-15-22 to AD-16-01).
- "Strike now" (AD-18-05).
- The duel with the "brāhmaṇa" (AD-17-24).
- "Strip them" (SA-06-14).
- "Draupadī became their boat" (SA-07-06).

1B carries it on: the armour, and two defeats.

## 2. Act structure

| Act | Time | Sequences | Purpose | Ends on |
|---|---|---|---|---|
| Opening | 0:00–0:17 | A01–A04 | Hook; set the frame; the vow | Flowers: "This one is Bhīṣma!"; the title |
| I · The word | 0:17–0:36 | A05–A07 | Bhīṣma holds the throne alone; three princes; the brides; Karṇa set adrift | Pāṇḍu leaves the palace for the forest |
| II · The heirs | 0:36–1:04 | A08–A12 | Curse, births, Pāṇḍu's death, the boys, Droṇa, the school | Arjuna alone frees the guru from the crocodile |
| III · The arena and the fire | 1:04–1:30 | A13–A16 | Karṇa enters; Droṇa's revenge; the plot; the lac house | **INTERVAL**: the fire; "Today my brother Pāṇḍu has died" |
| IV · Draupadī | 1:30–2:22 | A17–A26 | Forest heroism; Draupadī's birth and choice; five husbands; Indraprastha; Subhadrā; Khāṇḍava | Three on the riverbank, the forest smoking behind them |
| V · The hall | 2:22–3:15 | A27–A36 | The hall, Jarāsaṃdha, the Rājasūya, Śiśupāla, the illusions, the dice, the vows, the exile | Nārada's prophecy; Droṇa; Dhṛtarāṣṭra and Saṃjaya; the empty hall |

## 3. Sequence table (checked by the script)

Intensity is one value per minute, 1–10. The beat types are:
- `HOOK`: a question or a shock that pulls the viewer forward;
- `SET`: an action or spectacle peak;
- `TURN`: a decision that changes the story;
- `QUIET`: a breath;
- `TITLE`, `INTERVAL`, `END`.

| Seq | Start | End | Sequence | Cards | Intensity per minute | Beats |
|---|---|---|---|---|---|---|
| A01 | 0 | 2 | Cold open: the snake-sacrifice fire | AD-08-08, AD-09-01, AD-09-03 | 3 5 | HOOK@1 |
| A02 | 2 | 8 | Gaṅgā and the seven sons | AD-12-01..AD-12-06 | 4 5 5 6 8 6 | HOOK@6 |
| A03 | 8 | 10 | The arrow dam | AD-12-07, AD-12-08 | 6 8 | SET@9 |
| A04 | 10 | 17 | The price and the vow | AD-12-09..AD-12-11 | 5 3 4 5 6 9 8 | QUIET@11, TURN@15, TITLE@16 |
| A05 | 17 | 24 | One against all; Ambā | AD-12-12..AD-12-15 | 5 6 8 7 4 3 6 | SET@19, QUIET@22, HOOK@23 |
| A06 | 24 | 30 | The niyoga night | AD-12-16, AD-12-17, AD-12-18, AD-09-06, AD-12-19, AD-13-01 | 4 5 5 7 6 5 | HOOK@27 |
| A07 | 30 | 36 | The brides; the child on the river | AD-13-02, AD-13-03, AD-13-04, AD-13-06, AD-13-07 | 5 6 7 6 5 4 | HOOK@31, HOOK@32, QUIET@35 |
| A08 | 36 | 44 | The curse and the births | AD-13-11, AD-13-12, AD-14-01, AD-14-02, AD-14-04, AD-14-05, AD-14-06, AD-13-08, AD-13-09, AD-13-10, AD-14-07, AD-14-08, AD-14-09, AD-14-10 | 7 4 5 6 7 8 8 7 | HOOK@36, QUIET@37, SET@41, HOOK@43 |
| A09 | 44 | 49 | Spring: Pāṇḍu dies | AD-14-11..AD-14-14 | 4 8 7 5 3 | QUIET@44, TURN@45, HOOK@46, QUIET@48 |
| A10 | 49 | 53 | The boys; the river | AD-15-01..AD-15-05 | 4 5 7 6 | HOOK@51 |
| A11 | 53 | 58 | Droṇa | AD-15-06..AD-15-12 | 4 5 7 5 6 | HOOK@55, HOOK@57 |
| A12 | 58 | 64 | The school | AD-15-13..AD-15-18 | 5 6 7 5 6 8 | HOOK@60, SET@63 |
| A13 | 64 | 74 | The arena: Karṇa | AD-15-19..AD-15-24, AD-16-01, AD-16-02 | 4 6 7 8 9 9 8 7 6 4 | QUIET@64, SET@67, TURN@68, SET@69, HOOK@70, HOOK@72, QUIET@73 |
| A14 | 74 | 76 | Drupada captured | AD-16-03 | 6 8 | SET@75 |
| A15 | 76 | 81 | The poison in the court | AD-16-04..AD-16-08 | 4 4 5 6 7 | QUIET@76, HOOK@79, HOOK@80 |
| A16 | 81 | 90 | The lac house | AD-16-09..AD-16-14 | 5 6 5 6 7 10 9 8 7 | HOOK@82, HOOK@84, SET@86, HOOK@88, INTERVAL@90 |
| A17 | 90 | 95 | Hiḍimba | AD-16-15..AD-16-20 | 3 5 7 8 4 | QUIET@90, HOOK@92, SET@93, QUIET@94 |
| A18 | 95 | 100 | Ekacakrā: Baka | AD-16-21..AD-16-27 | 4 6 5 8 4 | HOOK@96, SET@98, QUIET@99 |
| A19 | 100 | 104 | Born from the fire | AD-17-01..AD-17-06 | 4 6 9 5 | SET@102, QUIET@103 |
| A20 | 104 | 107 | The road north | AD-17-07..AD-17-10, AD-17-15 | 5 7 4 | SET@105, QUIET@106 |
| A21 | 107 | 116 | The svayaṃvara | AD-17-16..AD-17-25 | 4 6 7 6 8 9 8 9 7 | QUIET@107, HOOK@109, HOOK@110, SET@112, SET@114 |
| A22 | 116 | 121 | Five husbands | AD-17-26..AD-17-36 | 7 4 6 5 4 | TURN@116, QUIET@117, HOOK@118, HOOK@119, QUIET@120 |
| A23 | 121 | 126 | Hāstinapura reacts; Indraprastha rises | AD-18-01..AD-18-16 | 5 6 7 5 7 | HOOK@122, HOOK@123, SET@125 |
| A24 | 126 | 131 | Arjuna's twelve years; Subhadrā | AD-19-01..AD-19-13, AD-20-01, AD-20-02 | 6 4 6 7 8 | TURN@126, QUIET@127, HOOK@128, SET@130 |
| A25 | 131 | 133 | A breath of joy | AD-20-03..AD-20-09 | 3 5 | QUIET@131, HOOK@132 |
| A26 | 133 | 142 | Khāṇḍava | AD-21-01..AD-21-14, AD-21-19, AD-21-20 | 6 7 8 9 8 9 9 8 4 | HOOK@133, SET@135, SET@136, SET@138, QUIET@141 |
| A27 | 142 | 146 | Maya's hall; the Rājasūya plan | SA-01-01..SA-01-05, SA-01-07, SA-02-01..SA-02-04 | 4 5 7 6 | QUIET@142, SET@144, HOOK@145 |
| A28 | 146 | 151 | Jarāsaṃdha | SA-02-05..SA-02-10 | 5 6 7 9 5 | HOOK@147, SET@149, QUIET@150 |
| A29 | 151 | 153 | The four quarters | SA-03-01..SA-03-06, SA-04-01..SA-04-03 | 6 7 | HOOK@152 |
| A30 | 153 | 158 | Śiśupāla | SA-04-04..SA-04-12 | 5 6 7 8 9 | HOOK@154, HOOK@155, SET@157 |
| A31 | 158 | 163 | The hall of illusions; the plot | SA-05-01..SA-05-10 | 4 5 6 6 7 | QUIET@158, HOOK@159, TURN@162 |
| A32 | 163 | 170 | The game | SA-06-01..SA-06-07 | 6 6 7 7 8 8 9 | HOOK@163, HOOK@165, HOOK@167, TURN@169 |
| A33 | 170 | 180 | Draupadī in the hall | SA-06-08..SA-06-19 | 7 8 9 8 9 9 9 10 9 7 | HOOK@170, HOOK@171, HOOK@172, HOOK@173, HOOK@174, HOOK@175, SET@177, TURN@178 |
| A34 | 180 | 185 | The thigh; the boons | SA-07-01..SA-07-07 | 8 10 7 5 6 | HOOK@180, SET@181, HOOK@182, QUIET@183, HOOK@184 |
| A35 | 185 | 190 | The second game; the four vows | SA-07-08..SA-07-13 | 6 7 8 8 9 | TURN@185, HOOK@186, HOOK@187, SET@189 |
| A36 | 190 | 195 | The walk-out; Nārada | SA-07-14..SA-07-17 | 9 9 10 6 3 | SET@190, SET@192, HOOK@193, QUIET@194, END@195 |

<!-- chart-label 15 The vow -->
<!-- chart-label 41 The hundred pots · the rock -->
<!-- chart-label 69 Karṇa -->
<!-- chart-label 86 Lac house -->
<!-- chart-label 102 Draupadī -->
<!-- chart-label 112 The bow -->
<!-- chart-label 138 Khāṇḍava -->
<!-- chart-label 157 Śiśupāla -->
<!-- chart-label 177 The garment -->
<!-- chart-label 192 Nārada -->

## 4. Sequence notes

How to read a note:
- **See:** what is on screen, in CE terms.
- **Lines:** CE lines to use, with the verse.
- **[BRIDGE]:** what the film must invent (craft only).
- **Cut:** how the sequence ends.

### Opening (0:00–0:17)

**A01 · Cold open: the snake-sacrifice fire (0:00–0:02)**
- **See:** black, with the first line of the BORI text written on screen (1.1.0, "…then let the Jaya be recited"); a fire roars; snakes fall into it (1.47.18–22, image only). Janamejaya rises and gives Vyāsa a golden seat (1.54.10–11, AD-09-01).
- **Lines:** Janamejaya: "How did the breach among them come about, and how was that world-ending war fought?" (1.54.18–20). Vyāsa, to Vaiśaṃpāyana: "Tell him all you heard from me" (1.54.22). Janamejaya's statement and six questions (1.56.4–10). Vaiśaṃpāyana: "This history is called Jaya" (1.56.19); "what is here is elsewhere; what is not here is nowhere" (1.56.33).
- **[BRIDGE]:** Vaiśaṃpāyana's voice may carry later time-jumps as MENTION captions. It says no more than the cards say.
- **Cut:** on 1.56.33, from the fire to water. (v1 of this note had the cut on "Jaya"; the screenplay keeps the CE order, in which 1.56.33 ends the same speech.)
- **Screenplay:** `../03_Screenplays/1A/A01_Sarpasatra.md` (v1, 19 Dec).

**A02 · Gaṅgā and the seven sons (0:02–0:08)**
- **See:** Brahmā's court: the wind lifts Gaṅgā's garment and Mahābhiṣa stares (1.91.4–5). The Vasus' pact (1.91.14–21). Gaṅgā on Pratīpa's right thigh (1.92.9–11). Śaṃtanu meets her on the bank (1.92.26–31).
- **The newborns:** seven are thrown into the river, each with "I gladden you" (1.92.43–44). They are drowned, never strangled (the strangling is *0946).
- **Lines:** at the eighth: "Do not kill! … Child-killer, stop!" (1.92.46–47). Gaṅgā: "I do not kill your son; but my stay with you is over" (1.92.48).
- **HOOK@6:** the eighth child.
- **[BRIDGE]:** the passing years as river-light; no words.
- **Gaṅgā's telling (1.93):** Vasiṣṭha's cow, in the inlay style, about 40 seconds. Vasiṣṭha's curse sets up the vow: Dyaus "will have no offspring… devoted to his father's good… will give up women" (1.93.38–39).
- **Cut:** Gaṅgā vanishes, taking the child (1.93.43).
- **Screenplay:** `../03_Screenplays/1A/A02_Ganga_aur_Vasu.md` (v1, 19 Dec).

**A03 · The arrow dam (0:08–0:10)**
- **See:** the Gaṅgā runs shallow. A tall youth has dammed it with arrows (1.94.21–25). He vanishes by māyā. Gaṅgā brings him back by the right hand (1.94.28–30).
- **The youth's training, one line:** Vasiṣṭha, Uśanas, Bṛhaspati, Rāma Jāmadagnya (1.94.31–36).
- **SET@9.** AD-12-07 (the 36 lonely years) is a single caption.
- **Cut:** Śaṃtanu makes him yuvarāja (1.94.38); the caption "four years" (1.94.40).
- **Screenplay:** `../03_Screenplays/1A/A03_Baan_ka_Baandh.md` (v1, 19 Dec).

**A04 · The price and the vow (0:10–0:17)**
- **The fragrance:** Śaṃtanu follows it to the fisher-girl (1.94.41–44). QUIET@11.
- **Lines:**
  - The fisher-chief: "The son born of her must be king after you" (1.94.51).
  - Śaṃtanu's half-truth to his son (1.94.55–63).
  - The vow: "Her son will be our king" (1.94.78–79). Then: "from today I shall be a brahmacārin. Sonless, I will still have imperishable worlds" (1.94.86–88).
- **The turn:** the chief's hair stands on end: "I give her" (1.94.89). Flowers fall: "This one is Bhīṣma!" (1.94.90). TURN@15.
- **Lines:** "Mother, get into the chariot; let us go home" (1.94.91).
- **TITLE@16:** Hāstinapura: the kings say "This is Bhīṣma!" (1.94.93); Śaṃtanu, pleased, gives him death at his own will (1.94.94), in Vaiśaṃpāyana's narration because the CE gives Śaṃtanu no words here. The title rises over the chariot.
- **Not CE (do not use):**
  - the long vow "as long as I breathe…" (*0988);
  - "one eye and one son" (*0980);
  - the spoken boon "death will not touch you while you wish to live" (*0991–*0993);
  - the charioteer telling Devavrata the truth (App. 54). The CE has the old minister.
- **Screenplay:** `../03_Screenplays/1A/A04_Pratigya_Bhishma.md` (v2, 19 Dec).

### Act I · The word (0:17–0:36)

**A05 · One against all; Ambā (0:17–0:24)**
- **See:**
  - Citrāṅgada killed by the gandharva of the same name, by māyā (1.95.6–10), in one beat.
  - Bhīṣma alone, on one chariot, at Kāśi: "The bride taken by force is the best… fight me" (1.96.8–12).
  - He cuts 10,000 arrows (1.96.19–22).
  - Śālva: "Woman-chaser, stop!" Bhīṣma turns "like a smokeless fire" and spares him (1.96.25–39). SET@19.
- **QUIET@22:** Ambā: "I had chosen the lord of Saubha in my heart… do dharma" (1.96.47–49). He lets her go.
- **HOOK@23:** Vicitravīrya "setting like the sun" (1.96.57–58).
- **Note:** Śālva, not Śalya. Ambā's later story is CE only in the Udyoga, not here.
- **Śālva's taunt and the narrator's answer:** "Lustful one, stop!" (1.96.27); later, "like daughters-in-law, younger sisters, daughters" (1.96.44). Both are CE; the film only places them close together.
- **Cut:** the empty throne after Vicitravīrya's rites (1.96.59), into A06.
- **Screenplay:** `../03_Screenplays/1A/A05_Kashi_aur_Amba.md` (v1, 19 Dec).

**A06 · The niyoga night (0:24–0:30)**
- **Bhīṣma refuses Satyavatī** (AD-12-16): "Earth may give up its smell… I will not give up truth" (1.97.15–18). AD-12-17 is a single line about the precedents.
- **Satyavatī's secret** (AD-12-18), with AD-09-06 as her memory:
  - the ferry and the fog (1.57.56–68);
  - "Remember me when there is need and I will come" (1.57.70).
  - Both tellings are CE: in 1.57 she objects twice and goes "pleased"; in 1.99 she tells Bhīṣma she could not refuse, for fear of a curse and of her father. The inlay shows 1.57 under her 1.99 voice.
  - Vyāsa appears, reciting; she bathes him with her milk and weeps (1.99.22–23).
- **The niyoga** (AD-12-19):
  - lamps; tawny matted hair, blazing eyes; Ambikā shuts her eyes (1.100.4–6). HOOK@27.
  - "Strength of ten thousand elephants… but blind" (1.100.9–10).
  - Ambālikā turns pale (1.100.15–18).
  - the slave-girl: "your son will be the wisest of men" (1.100.24–26).
- **AD-13-01:** a 30-second mirror: Māṇḍavya on the stake, and Dharma born as Vidura.
- **Not CE:** Vyāsa telling his mother of the deceit (*1087).
- **Length:** 1.97–1.99 are almost all speech. The screenplay cuts the lines to about 690 words; the extended cut keeps every verse.
- **Screenplay:** `../03_Screenplays/1A/A06_Niyoga_ki_Raat.md` (v1, 20 Dec).

**A07 · The brides; the child on the river (0:30–0:36)**
- **The regency montage** (AD-13-02). It ends on Pāṇḍu as king. The CE gives no coronation and no handing-over (1.102.23), so none is shown (changed 20 Dec). The only speech is the people's "Let it be given! Let it be eaten!" (1.102.14) and the saying of 1.102.22, in narration.
- **HOOK@31 · Gāndhārī:** she folds a cloth many times and binds her own eyes (1.103.13). Śakuni brings his sister: his first entrance (1.103.14).
- **HOOK@32 · The child on the river** (AD-13-04): the girl Pṛthā calls the Sun "out of curiosity" (1.104.8–9). The child is born with armour and earrings. She casts him into the water (1.104.13). The sūta and Rādhā take him (1.104.14–15).
  - The full scene (Sūrya's dialogue, the basket) is held for 1B, VA-32-04 to VA-32-07, where the CE tells it.
  - AD-13-05, the armour cut away, is deferred to 1B (see the deferred table).
- **Pāṇḍu:**
  - Kuntī chooses him; Mādrī "bought with great wealth" (1.105.5);
  - his conquest; Bhīṣma weeps for joy (1.105.26).
- **QUIET@35:** Pāṇḍu leaves for the Himālaya slopes with both wives (1.106.6–11).
- **Notes from the screenplay (20 Dec):**
  - Gāndhārī's "I will not surpass my husband" is a resolve (*iti kṛtaniścayā*, 1.103.13), so it is her thought, not speech. She binds her eyes in Gāndhāra; Śakuni brings her and goes home (1.103.15).
  - Karṇa: the Ādi summary only (about 1:50). The basket, midnight and the nurse are cited to 3.292.7, 23. Who names him differs between the tellings (1.104.15: the couple; 3.293.12: the twice-born); the narration says only "he was named".
  - No garland at Kuntī's svayaṃvara (*1131); no Śalya at Madra (App. 61).
- **Screenplay:** `../03_Screenplays/1A/A07_Patt_aur_Nadi.md` (v1, 20 Dec).

### Act II · The heirs (0:36–1:04)

**A08 · The curse and the births (0:36–0:44)**

This sequence is an intercut, in this order:
1. **HOOK@36 · Kiṃdama:** Pāṇḍu shoots the mating deer. The curse: "you will die in union with your beloved, and she will follow you into death" (1.109.28–29).
2. **QUIET@37:** Pāṇḍu renounces (1.110).
3. **No door to heaven for the sonless** (1.111). Kuntī refuses (1.112), then reveals the mantra (1.113.30–43).
4. **Yudhiṣṭhira is born** (1.114.1–7).
5. **Hāstinapura:** Gāndhārī hears the news and, without her husband's knowledge, with great effort makes her womb fall (*pātayām āsa*; changed 20 Dec from "strikes", which is Ganguli's word). A lump "like an iron ball" comes out (1.107.10–12). Vyāsa: a hundred pots for a hundred and one embryos (1.107.18–22).
6. **The day Bhīma is born, the day Duryodhana is born** (1.114.14), cut against each other:
   - the baby falls from Kuntī's lap and the rock shatters into a hundred pieces (1.114.11–13);
   - Dhṛtarāṣṭra asks "will this son of mine reign after him?", and **the jackals howl** at the end of his words (1.107.26–28).
   - Vidura: "Give up one for the sake of the family" (1.107.32). He refuses from love. **SET@41.**
7. **HOOK@43 · Arjuna:** the sky-voice (1.114.15–63). This is a trailer line.
8. **The rest:** "Not a fourth" (1.114.64–66). The twins: "I was cheated" (AD-14-10). AD-13-10 (Yuyutsu, Duḥśalā, the hundred names) is a caption.

- **Not CE:** the newborn braying, the blood-rain (*1142, *1143).
- **Notes from the screenplay (20 Dec):**
  - In the screenplay the cut runs Hāstinapura first (the pot, the question, the jackals, Vidura, the refusal at SET@41), then Śataśṛṅga (the tiger, the rock), then the narration "the same day" (1.114.14).
  - Vyāsa's first words are "what is this you wish to do?" (*cikīrṣitam*, 1.107.14), because she was about to throw the lump away (1.107.12). Ganguli's "What hast thou done?" is not the CE.
  - The tiger only frightens Kuntī (1.114.12); Pāṇḍu shooting it is *1209, and Pāṇḍu "always bow in hand" is *1210. The look PAN_B no longer carries a bow (1.110.30–31, 36).
  - The two told tales, Vyuṣitāśva (1.112.6–33) and Śvetaketu (1.113.2–22), are extended cut. The screenplay is dense with CE speech (about 770 words in 8 minutes); the table-read will set the final cut.
- **Screenplay:** `../03_Screenplays/1A/A08_Shaap_aur_Janm.md` (v1, 20 Dec).

**A09 · Spring: Pāṇḍu dies (0:44–0:49)**
- **QUIET@44:** spring. Mādrī alone follows him (1.116.5–6).
- **TURN@45:** he seizes her while she resists; he dies (1.116.8–12).
- **HOOK@46:** the two wives at the body (1.116.15–29). Mādrī: "I resisted again and again… you treat mine as yours." She mounts the pyre (1.116.31).
- **QUIET@48:** the sages bring the orphans home; the state funeral (AD-14-13, AD-14-14).
- **[BRIDGE] needed:** a CE knot. 1.116.31 burns Mādrī at Śataśṛṅga, but 1.117 brings "two bodies" to Hāstinapura. Proposed staging: the remains are carried home and the full rites are held at the Gaṅgā. Mark it [BRIDGE] in the screenplay.
- **Notes from the screenplay (20 Dec):**
  - The knot is staged without an urn: 1.118.18–20 washes and dresses the body, which "shone as if alive", so an urn would contradict the CE. The film shows each verse as it stands: a cut on the flame as Mādrī climbs (1.116.31) [BRIDGE], two covered bodies on the road (1.117.6, 30), the rites at the Gaṅgā (1.118). See section 7.
  - Mādrī says nothing while she resists (1.116.8); the death is a cut, nothing explicit. Pāṇḍu does not remember the curse (1.116.9), so only Kiṃdama's music returns.
  - Kuntī's first words are "I am lost!" (*hatāham*, 1.116.16). Mādrī's honesty stays whole: "I could not treat your sons as my own" (1.116.27).
  - At the gate the hundred are "adorned with varied ornaments" (1.117.15); one silent frame of the hundred and the five [BRIDGE].
  - The funeral (1.118) was missing from the old draft; it is now A09.5, with Kausalyā's "hā putra!" (1.118.23) and the twelve nights (1.118.30).
- **Screenplay:** `../03_Screenplays/1A/A09_Vasant_aur_Chita.md` (v1, 20 Dec).

**A10 · The boys; the river (0:49–0:53)**
- **Satyavatī** leaves for the forest with Ambikā and Ambālikā (1.119.11–12), after Vyāsa's "Go to the forest; don't watch your line destroyed" (1.119.8). All three women leave the story here.
- **Bhīma the bully:** "out of childishness, not malice" (1.119.23).
- **HOOK@51 · Pramāṇakoṭi:** Bhīma, asleep "like one dead", is tied with creepers and thrown into the river. He breaks the bonds and comes out (1.119.33–35). Then the snakes, then the poison (AD-15-04, AD-15-05): Yuyutsu warns, Bhīma digests it, and on Vidura's advice the Pāṇḍavas say nothing (1.119.39–43).
- **Not CE:** Nāgaloka and the nectar (App. 72–73). His strength is his own: see the rock in A08.
- **Notes from the screenplay (21 Dec):**
  - The CE's three attempts come in this order: the river, the snakes, the poison (1.119.34–41). 1.55.9–12 and 3.13.72–76 tell them as poison, river, snakes; the film follows 1.119.
  - The feast has no poison (that is App. 71), and there is no wine: Bhīma sleeps *madavimohita* (1.119.33), and the CE does not say from what. Duryodhana binds him alone (1.119.34). The river is the Gaṅgā (1.55.10; 3.13.74).
  - Duryodhana's plan is a thought (*niścaya*, 1.119.28), heard "मन में". Yuyutsu and Vidura have no CE words here; the film gives them none (1.119.40, 43).
  - The snakes are black (*kṛṣṇasarpa*, 1.55.12); no hands are shown letting them loose. The charioteer killed with a backhand is Duryodhana's (1.119.38).
  - Karṇa is named among the plotters (1.119.42), seen only as a shadow; his face is held for A12.
  - Satyavatī's words to Ambikā ("your son's bad policy", 1.119.9) and Ambikā's "so be it" (1.119.11) were missing from the old draft; the śrāddha (1.119.1–4) too.
- **Screenplay:** `../03_Screenplays/1A/A10_Pramanakoti.md` (v1, 21 Dec).

**A11 · Droṇa (0:53–0:58)**
- **AD-15-06:** Kṛpa, a 15-second mirror (born in the reeds).
- **Droṇa and Drupada as boys**; Rāma Jāmadagnya gives him his weapons (AD-15-07, AD-15-08).
- **HOOK@55 · The insult:** "Friendships wear out with time… a non-king is no friend of a king" (1.122.2–9). Not the milk story: the CE grievance is the broken friendship (App. 75 is not CE).
- **HOOK@57 · The ball in the well:** "Shame on your kṣatriya strength", and reed on reed (1.122.15–17). Then "Who will give me what is in my heart?" (AD-15-12).
- **Notes from the screenplay (21 Dec):**
  - The film keeps the CE order. The insult (1.122.1–11) comes before the well; the oath (1.122.28–30) is heard only when Droṇa tells Bhīṣma, after the insult, as the CE tells it. It lands as a reveal.
  - Drupada's words are the CE's (1.122.2–9, cut): "friendship and marriage" between equals (1.122.8). The old "half the kingdom" and "a king's friend is never poor" were not CE lines.
  - The well is outside the city (1.122.12). Droṇa speaks "smiling gently, with courtesy" (1.122.14). No ring, no meal, no dry well (*1365, *1368); no thin grey look (*1362). The vīṭā is shown as a small wooden ball.
  - Kṛpa's birth is a 15-second inlay; Droṇa's birth and the Āgneya weapon are inlay too. The CE does not say who made Kṛpa the teacher (*1328 is star).
  - The voice from the sky names Aśvatthāman: his *sthāma* (strength) reached the quarters (1.121.14).
  - Bhīṣma's "the fitting guru" is a thought (1.122.22). Arjuna promises without words (1.122.43). The task in Droṇa's heart is not named until 1.128.2 (A14).
  - Drupada's city is not named at 1.122; the caption says "उत्तर पांचाल" (1.121.10). 1.128.18 names the northern city Ahicchatrā: set `LOC_AHICCHATRA` (`_NEW` until A14). Kāmpilya is where Drupada lives after his defeat (1.128.15).
- **Screenplay:** `../03_Screenplays/1A/A11_Drona.md` (v1, 21 Dec).

**A12 · The school (0:58–1:04)**
- **Karṇa among the pupils** (AD-15-13). Plant him early: the rivalry starts here.
- **Arjuna eating in the dark** (AD-15-14).
- **HOOK@60 · Ekalavya:**
  - seven arrows into the dog's mouth (1.123.15–19);
  - Arjuna's private complaint (1.123.26–28), unsoftened;
  - "Your right thumb" (1.123.35).
- **The bird:** Arjuna sees "its head", not the eye (1.123.62–64).
- **SET@63 · The crocodile:** Arjuna's five arrows (1.123.68–73); the Brahmaśiras given (1.123.74–77).
- **Notes from the screenplay (21 Dec):**
  - Karṇa's face is first seen here, as a youth with his innate armour and earrings (1.104.11); the voice-over names him "Rādheya, the sūta's son" (1.122.47). His name card stays for his entrance in A13. Look `KRN_Y` is new (screenplay only for now).
  - The dark: Droṇa's order to the cook is spoken (1.123.2); the CE gives no reason, and the film gives none. "Do not tell Arjuna" is star (*1384). The montage of 1.123.7–8 is where the boys grow into youths (looks _A to _B).
  - Ekalavya: Droṇa's refusal has no words (1.123.11, narration). No blindfold (App. 77), no blood, no "two fingers" (*1395 has both thumbs). The seven arrows are the CE's "hitting by sound" (*śabdavedhitva*, 1.123.21). The Pāṇḍavas do not know him: "his look had changed" (1.123.23). Droṇa's fee is *vetana* (1.123.33). Arjuna is glad when it is done (1.123.39): no guilt is added.
  - The bird: Droṇa asks "do you see this bhāsa… the tree, me, your brothers?" (1.123.52–53, 61), not "what do you see?". Arjuna: "its head, not its body" (1.123.64). "Drupada is beaten" is a thought (1.123.67), shown as a flash of A11.4.
  - The crocodile: Droṇa could free himself (1.123.70); the others "go this way and that" (1.123.71). The Brahmaśiras is for a non-human foe only (1.123.77); Arjuna says "So be it" (1.123.78).
- **Screenplay:** `../03_Screenplays/1A/A12_Pathshala.md` (v1, 21 Dec).

### Act III · The arena and the fire (1:04–1:30)

**A13 · The arena: Karṇa (1:04–1:14)**
- **QUIET@64:** Dhṛtarāṣṭra: "Today I envy men who have eyes" (1.124.6). Droṇa all in white with his son (1.124.17–18).
- **The maces:** Duryodhana and Bhīma (AD-15-20); Aśvatthāman parts them.
- **SET@67 · Arjuna:** "See Pārtha, dearer to me than my son" (1.125.6–7). Golden *kavaca* (1.125.9). The boar's mouth and the cow's horn (1.125.23–24).
- **TURN@68 · The arm-slap at the gate:** Karṇa "like a walking mountain" (1.126.1–2): "Pārtha, whatever you did, I will do better" (1.126.9).
- **SET@69:**
  - Karṇa: "I choose your friendship — and a duel with Pārtha" (1.126.15);
  - "Speak with arrows" (1.126.19–20);
  - clouds hide Arjuna in shadow as Indra watches; the Sun breaks the clouds that come near and Karṇa stands in its light (1.126.23–25);
  - Kuntī knows him and faints (1.126.27–29).
- **HOOK@70 · Kṛpa:** "Tell us your mother, father and line" (1.126.30–32). Karṇa's face droops "like a lotus beaten by rain" (1.126.33). Duryodhana has him consecrated king of Aṅga on the spot (1.126.34–39).
- **HOOK@72 · Adhiratha** enters. Bhīma: "you no more deserve Aṅga than a dog deserves the sacrificial cake" (1.127.6–7). Karṇa looks up at the Sun, without words (1.127.8). Duryodhana: "The origins of heroes and of rivers are hard to know" (1.127.11).
- **QUIET@73:** Kuntī's secret joy (1.127.22). Yudhiṣṭhira comes to believe no archer equals Karṇa (1.127.24). This pays off in 1B (3.37.18).
- **Notes from the screenplay (21 Dec):**
  - The arena is the CE's: level, treeless ground sloping north (1.124.8), a golden hall for the king and one for the women (1.124.10, 13). The targets are a moving iron boar and a cow's horn on a swinging rope (1.125.23–24): no iron ring. Droṇa's white hair and white beard are in the CE (1.124.17). Aśvatthāman is "like the Sun with Mars" (1.124.18), not the Moon.
  - The crowd speaks only its CE words: "Sādhu, sādhu!" (1.124.26), "hā" as "आहा" (1.125.2), "who is this?" (1.126.7). Vidura tells Dhṛtarāṣṭra, and Kuntī tells Gāndhārī, all that the princes do (1.124.33); Vidura names the great roar for Arjuna (1.125.16). The princes enter by age, Yudhiṣṭhira first (1.124.22), with name cards.
  - Karṇa: "do not be amazed at yourself" (1.126.9). Kṛpa calls Arjuna "Pṛthā's younger son" (*kanīyān*, 1.126.31). *1422 is not used. The consecration is CE (1.126.36–37); the crown and ornaments are star (*1425) and are not shown. Karṇa says "So be it" (*tatheti*, 1.126.39).
  - Adhiratha covers "the feet" (1.127.3); whose feet is a design reading (his own). Bhīma's "whip" (*pratoda*) and "the cake at the rite" (*puroḍāśa*, 1.127.6–7) stay. Duryodhana: "mount a chariot, or on foot" (1.127.17). No Viśvāmitra (*1428).
  - Yudhiṣṭhira's belief (1.127.24) is a thought, given as voice-over. Kuntī's joy is hidden: her face gives nothing away (1.127.22).
  - Trims for time (1.126.14, 16 shortened; 1.127.12–13 cut) are kept whole for the OTT version.
- **Screenplay:** `../03_Screenplays/1A/A13_Rangabhumi.md` (v1, 21 Dec).

**A14 · Drupada captured (1:14–1:16)**
- **The fee:** "Seize Drupada at the head of the battle and bring him" (1.128.1–2); "So be it" (1.128.3).
- **SET@75 · Droṇa's answer:** "Alive, in your enemy's power… the old friendship?" (1.128.7); "take half the kingdom" (1.128.10); "You are king south of the Bhāgīrathī, I north" (1.128.11–12). Drupada: "I want a lasting affection" (1.128.13).
- **[BRIDGE]:** a short battle may be staged, with no named feats. The feats in App. 78 are not CE.
- **Cut:** "Drupada never ceased to remember the enmity… he sought the birth of a son" (1.128.16–17). This plants A19.
- **Notes from the screenplay (21 Dec):**
  - Droṇa throws Drupada's own words back: *sakhipūrvaṃ kim iṣyate* (1.128.7) is Drupada's pāda at 1.122.7 and 9, and "a non-king cannot be a king's friend", "they say" (*kila*, 1.128.11), is his 1.122.9. The Hindi repeats A11.4's words.
  - The half kingdom is given to Drupada as a boon (1.128.10, 14); "I keep half" was Ganguli's "I retain half thy kingdom". Drupada answers (1.128.13) and lives downcast at Kāmpilya (1.128.15); the old "his eyes don't smile" went.
  - The son is only "wished for" here (1.128.17); "a son to kill Droṇa" waits for A19. The city Pārtha wins is Ahicchatrā (1.128.18), so the battle is at `LOC_AHICCHATRA` and the last shot at `LOC_KAMPILYA`. Who seizes Drupada, the CE does not say (*te*, 1.128.5): many hands.
  - New extra `X_KAURAVA_YOUTHS` for Duryodhana's grown brothers (A12 after the montage, A13, A14).
- **Screenplay:** `../03_Screenplays/1A/A14_Gurudakshina.md` (v1, 21 Dec).

**A15 · The poison in the court (1:16–1:21)**
- **QUIET@76:** the citizens want Yudhiṣṭhira (AD-16-04).
- **The key line for Dhṛtarāṣṭra:** "This same thing turns in my own heart, but I don't reveal it because it is sinful" (1.130.12).
- **Duryodhana reads the court** (1.130.16–18).
- **HOOK@79 · Purocana's brief:** hemp, resin, clay mixed with ghee, oil and lac; "set fire at the door while they sleep in trust" (1.132.7–16).
- **HOOK@80 · Vidura's riddle,** in riddling speech, "as if not saying it" (*pralāpajñaḥ*, 1.133.18; 1.133.26). It must be spoken exactly (1.133.19–23), and the audience decodes it with Kuntī (1.133.26–29). The CE calls the same words "mleccha speech" later, in the digger's mouth (1.135.6, A16).
- **Notes from the screenplay (21 Dec):**
  - Karṇa and Śakuni's "many means" (1.129.2) are narration only: no plotting scene. Duryodhana's words to his father are 1.129.12–17 ("his son after him… we, living on others' food"); "Father, what will become of us?" was not in any text.
  - The invitation is the CE's: counsellors set on by Dhṛtarāṣṭra speak of the festival of Paśupati (1.131.2–4); Dhṛtarāṣṭra invites; Yudhiṣṭhira, knowing the king's wish and his own want of allies, says "So be it" (1.131.11). Dhṛtarāṣṭra's assent to Duryodhana has no words in the CE: he is silent, then acts.
  - The farewell list is the CE's (1.131.12–13): Bhīṣma, Vidura, Droṇa, Bāhlika, Somadatta, Kṛpa, Aśvatthāman, Gāndhārī. Bhūriśravas is star *1450.
  - Purocana is taken aside by the right hand (1.132.2), goes in a cart yoked with asses (*rāsabha*, 1.132.7, 18), and says "So be it". Ganguli's "mules" and "accidental" (1.132.17) are his.
  - The riddle's shelter is a porcupine's (*śvāvit*, 1.133.22), not a jackal's hole "with many outlets". Yudhiṣṭhira says "So be it" to Vidura (reported by Kuntī, 1.133.26) and tells Kuntī he said "It is understood" (1.133.29); a direct "it is known" is star *1459. Kuntī hears: poison and fire; no path unknown; master of the senses, the earth (1.133.28–29).
  - The date is "the eighth day of Phālguna, under Rohiṇī" (1.133.30); the CE names no tithi or fortnight.
  - Duryodhana stays `DUR_B`. Five production scenes, one location each (`P1C04` S13–S17).
  - Trims for time (1.129.13–14, 16, 18; 1.130.2, 5–6, 11, 14–15, 17, 20; 1.131.7, 9, 14–15; 1.132.4–6, 11–15, 17; 1.133.7–12, 14–16, 27) are kept whole for the OTT version.
- **Screenplay:** `../03_Screenplays/1A/A15_Sabha_ka_Vish.md` (v1, 21 Dec).

**A16 · The lac house (1:21–1:30) → INTERVAL**
- **HOOK@82:** the house "named Śiva, not auspicious" (1.134.11). Yudhiṣṭhira smells fat, and ghee mixed with lac (1.134.13–15). Bhīma: "let us go back" (1.134.18). Yudhiṣṭhira: stay, show no sign; "he has a place, we have none; he has allies, we have none; his treasury is great, ours is small" (1.134.19–28).
- **HOOK@84:** Vidura's digger, and the date: the fourteenth night of the dark fortnight (1.135.4). The token: "mleccha speech… 'So be it'" (1.135.6). The burrow, its door level with the floor; Purocana lives at the door (1.135.16–18).
- **A full year passes** (1.136.1). Yudhiṣṭhira: "Set fire to the armoury, burn Purocana, place six living beings here, and run unseen" (1.136.4). The Niṣāda woman and her five sons come by chance, "driven by time", and sleep "like the dead" (1.136.7–8).
  - The CE makes this deliberate and does not comment. The film must not soften it, and must not add a motive.
- **SET@86 (10):** a fierce wind at night (no storm). Bhīma sets fire where Purocana sleeps (1.136.9–10). The town wakes: "fie on Dhṛtarāṣṭra's mind" (1.136.11–13). The burrow; Bhīma carries all five and his mother (1.136.15–19).
- **HOOK@88:** dawn ashes (1.137.1–9): the town curses Duryodhana, Dhṛtarāṣṭra, and Bhīṣma, Droṇa, Vidura and Kṛpa; six bodies; the digger covers the burrow. Dhṛtarāṣṭra weeps: "Today King Pāṇḍu has died" (1.137.11).
- **INTERVAL@90:** Vidura "grieved only a little, for he knew more" (1.137.16); then, in the CE's order, the march south by the stars (1.137.17–1.138.8), to a dreadful forest where they cannot go on. The banyan (1.138.9) opens A17.
- **Not CE:** "the door, then all round" (*1477); the boatman and the Gaṅgā crossing (App. 85, *1494); Dhṛtarāṣṭra "inwardly glad" (*1488); Bhīṣma told by Vidura (App. 86); Kuntī's "mother of five, yet thirst" (*1503).
- **Notes from the screenplay (21 Dec):**
  - Nine scenes, one location each, in the CE's order: the welcome (a new set, `LOC_VARANAVATA_TOWN`), the house, the digger, the six, the town wakes, the run, the ashes, Hāstinapura, south. No intercut: Hāstinapura (1.137.10–16) comes before the march (1.137.17), as in the text.
  - Bhīma sets one fire, where Purocana sleeps, who lives at the door (1.136.9; 1.135.18). The armoury fire is in the plan only (1.136.4). "The door, then all round, then the tunnel" is star *1477.
  - The six: the film shows the plan (1.136.4), the chance (1.136.7) and the bodies (1.137.7), and no reaction from anyone. Ganguli's "let us, six persons, fly" misreads 1.136.4.
  - "Mleccha speech" is the CE's word at 1.135.6, in the digger's mouth; what speech it was, the CE does not say (a CE knot; A15 gives the riddle in Hindi).
  - Bhīma carries his mother on his shoulder in the run (1.136.18) and on his back over the banks (1.138.5); he breaks trees "with force" (1.136.19), not "with his breast" (Ganguli).
  - No boat, no Gaṅgā, no banyan at the tunnel's end (App. 85; *1494; *1483). The CE does not say where the burrow opens.
  - Duryodhana is among the crying Kauravas (`DUR_B`, no close-up); "mourning on the outside" is not in the CE. The tawny-yellow eyes are moved out (Hiḍimba comes after 1.138.9).
  - Production `P1C04` S18–S21 become S18–S26; the chapter grows by two minutes, so P1C05–P1C07 shift by 2:00.
  - Trims for time (1.134.15ab, 16–17, 21–22, 25; 1.135.3, 5, 9–12, 14; 1.137.13cd–14, 21) are kept whole for the OTT version.
- **Screenplay:** `../03_Screenplays/1A/A16_Lakshagriha.md` (v1, 21 Dec).

### Act IV · Draupadī (1:30–2:22)

**A17 · Hiḍimba (1:30–1:35)**
- **QUIET@90:** the banyan. Bhīma brings water in his upper cloth (1.138.9–14). The lament over the sleepers: "like a lone tree in a village" (1.138.24); "exiled… and somehow not burned" (1.138.28); "they sleep where one must wake: I will wake myself" (1.138.30–31).
- **Hiḍimba on the *śāla* tree** (1.139.1–10): tawny-eyed, gaping; "my eight sharp teeth… hot, frothy blood"; he sends his sister.
- **HOOK@92:** Hiḍimbā sees Bhīma awake and desires him: "a husband's love is very strong, a brother's friendship not so" (1.139.15). She takes the finest human form: "be my husband… we will live in mountain fastnesses" (1.139.25). Bhīma: "What man like me would go, giving his sleeping brothers and mother as a rākṣasa's food?" (1.139.28). Hiḍimba comes down from the tree: red-eyed, a body like a mass of clouds (1.140.1–2). "Do not despise me, thinking me only a man" (1.140.10).
- **SET@93:** Hiḍimba turns on his sister: "Fie on you, unchaste!" (1.140.18). Bhīma: "Stop! Stop!" (1.140.21); "You may not kill a woman, above all one who has done no wrong" (1.141.3). He drags him "eight bow-lengths away, as a lion drags a small beast", so the sleepers are not woken (1.141.19, 21). Trees break: "two maddened elephants, sixty years old" (1.141.23). The family wakes; Kuntī: "Are you the goddess of this forest, or an apsaras?" (1.142.4). Arjuna: "At the fierce hour rākṣasas grow strong… do not play" (1.142.22–23). "Vain… you deserve a vain death" (1.142.25). Broken in the middle (1.142.28–30).
- **QUIET@94:** Bhīma: "go the way your brother went" (1.143.1). Yudhiṣṭhira: "Even in anger, never kill a woman; guard dharma above guarding the body" (1.143.2). Hiḍimbā's plea to Kuntī (1.143.4–15). Yudhiṣṭhira's terms: by day, until sunset; "always bring Bhīmasena back at night" (1.143.16–18). The flight (1.143.20–26). Ghaṭotkaca: bald, he takes his parents' feet; the name (1.143.33–34); "When there is work, I will come to my fathers"; north (1.143.37). Indra made him for the śakti, for Karṇa's destruction (1.143.38).
- **Not CE:** the threat to Dhṛtarāṣṭra (*1515); water given to the sleepers (*1510); "I will save you alone" (*1525); Hiḍimbā dark and full-breasted (*1522); trees hurled and named, Garuḍa and the snake (*1536–*1537); Vāyu's strength (*1546); the head cut off (*1550); **Bhīma's "until a son is born"** (*1561, App. 88); Śālihotra's lake (App. 87–88); "seven months" (*1566); Kuntī and Ghaṭotkaca (*1569); "when you remember me" (*1572).
- **Notes from the screenplay (22 Dec):**
  - Five scenes in the CE's order: the banyan, the *śāla* tree, Hiḍimbā, the fight, by day only. Four at `LOC_FOREST_NIGHT`; the last at `LOC_SAL_FOREST` (the dawn walk, the flight over aerial plates, Ghaṭotkaca).
  - The terms are Yudhiṣṭhira's (1.143.16–18); Bhīma says nothing after 1.143.1. "Until a son is born" is *1561 (Ganguli prints it).
  - Hiḍimbā's human form is the CE's: a face like the full moon, fine brows, delicate nails and skin, garlands in her crest, the finest cloth (1.140.13–14). "Tall and dark" (*bṛhatī śyāmā*) is Kuntī (1.139.20); *śyāma* is Bhīma (1.139.14). The Look Bible changed (`CH_HIDIMBI`, `HDB_A`).
  - Ghaṭotkaca: "though a child, he reached youth" (1.143.31); the CE gives no time ("seven months" is *1566; Ganguli's "the very hour" is his). The name: "he said to his mother" (1.143.34); Ganguli has the mother say it.
  - Hiḍimba is crushed to the ground and broken in the middle (1.142.28–30), not over a knee (that is Baka, 1.151) and not beheaded (*1550).
  - The Pāṇḍavas stay in their B looks: the ascetics' dress begins at 1.144.3 (A18).
  - Production `P1C05` S01–S03 become S01–S05; the chapter grows by 0:15, so P1C06–P1C07 shift by 0:15. Later P1C05 scenes are renumbered (+2); the trailer's pulls are updated.
  - Trims for time (most of the lament, 1.138.15–18, 20–23, 25–27, 29; 1.139.8, 16, 19–20, 24, 26–27, 29–32; 1.140.5, 8–9, 11, 17; 1.141.4–16; 1.142.5, 7–8, 10–11, 18–21, 26–27, 33; 1.143.3, 5–6, 8–9, 11–15) are kept whole for the OTT version.
- **Screenplay:** `../03_Screenplays/1A/A17_Hidimba.md` (v1, 22 Dec).

**A18 · Ekacakrā: Baka (1:35–1:40)**
- **The ascetics' dress** (1.144.3): matted locks, bark and skins; the Pāṇḍavas' C looks begin. They recite the Veda as they go (1.144.5). Vyāsa: "They and you are all equal to me; but kin show more love to the poor and the young" (1.144.9); "live here in hiding, waiting for my coming" (1.144.11). To Kuntī: "Mother of living sons… Yudhiṣṭhira will rule all the kings of the earth" (1.144.13). Half of all the alms Bhīma eats (1.145.6). Kuntī: "That much is a man, in whom a kindness done is not lost" (1.145.14).
- **HOOK@96 · The wailing house:**
  - the brāhmaṇa: "Fie on this life: pithless as a reed" (1.145.20); he cannot give up his wife, or his daughter, "a child not yet of age" (1.145.33–34);
  - the wife: "I will go there myself" (1.146.3); "women are not to be killed… and rākṣasas know dharma" (1.146.29); "many wives are no adharma for men" (1.146.34);
  - the daughter: "Cross over by me, as by a raft" (1.147.4);
  - the small boy: "Don't cry, father! Don't, mother! Don't, sister!"; a blade of grass: "With this I will kill that man-eating rākṣasa!" (1.147.21–22). A great joy rises in them (1.147.23).
- **Five, and one:** Baka's wage, "the food of a cartload of rice, two buffaloes, and one man" (1.148.6). Kuntī: "I have five sons; one of them will go" (1.149.3); "my son is mighty, *mantrasiddha*" (1.149.14). Yudhiṣṭhira: "He on whose arms we all sleep happily" (1.150.7). Kuntī: "ten thousand elephants" (1.150.15). "The townspeople must not know" (1.150.27).
- **SET@98:** Bhīma calls Baka by name and eats his food (1.151.2). Baka: "Who is this, eating the food made ready for me while I look on?" (1.151.6). Baka strikes his back with both hands; Bhīma does not even look at him (1.151.10–11). He touches water, catches the tree in his left hand (1.151.13–14); the tree-fight (1.151.16–20). His knee pressing the back, he folds Baka double (1.151.22–24). The compact with Baka's people: "Never again harm humans here" (1.152.3–4).
- **QUIET@99:** at daybreak the town finds him "like a mountain peak" (1.152.9). The brāhmaṇa guards the secret: "a *mantrasiddha* brāhmaṇa… 'do not fear for me'" (1.152.14–16). The festival; "the Pārthas lived on there" (1.152.18–19).
- **Not CE:** Vyāsa "on the road" (*1574); Śālihotra's lake, six months (*1579); "daughter-in-law, do not weep" (*1580); Kamalapālikā (*1585); Hiḍimbā at Kuntī's side at night (App. 89); Bhīma thin and pale, the potter's pot (*1591–*1595); "smiling through tears"; "thirteen years", the cave by the Yamunā (*1626–*1627); the two black bullocks, meat and wine (App. 91); Kuntī's dream (*1643); red eyes and spike ears (*1648); **"back on his knee, broken with a crack"** (*1656); **the tree of bones, the cart with music, the following crowd** (App. 92); Baka's kin take refuge, or flee (*1658–*1660; Ganguli).
- **Notes from the screenplay (22 Dec):**
  - Six scenes, one location each, in the CE's order: the road and Vyāsa (`LOC_SAL_FOREST`), the house and the alms, the wailing house, five and one (`LOC_EKACHAKRA`), the meal and the fight (a new set, `LOC_BAKA_FOREST`, the CE's *bakavana*, 1.152.17), the festival (`LOC_EKACHAKRA`).
  - "Brahmacārins" is not the CE's word here; the CE has the ascetics' form (*tāpasaṁ vapuḥ*, 1.144.3).
  - Ganguli gives 1.145.34 to the son; the CE line is the daughter's ("a child not yet of age"). Ganguli's "almost suicide… against the Vedas" (1.150.5–6) is his; the CE says "rash and harsh", "against the way of the world". The old card's "near suicide" came from Ganguli.
  - The cart is [DESIGN] on the wage (1.148.6); who pulls it, the CE does not say. No bones, no music, no crowd (App. 92). The body is left "at a gate" (*dvāradeśe*, 1.152.6); which gate, the CE does not say.
  - The boy is a new speaking part (`CH_EKACHAKRA_SON`, `EKS_A`, `VOX_U47`). Baka's look is the CE's (1.151.4; 1.152.9), not *1648. The C looks were changed to matted locks, bark and black deerskin (1.144.3).
  - Production `P1C05` S06–S07 become S06–S11; the chapter grows by 1:30, so P1C06–P1C07 shift by 1:30. Later P1C05 scenes are renumbered (+4); the trailer's pulls are updated. App. 94–95 (Jñānasāgara, Phālguna, the fish-machine) moved from the Baka card to AD-17-06.
  - Trims for time (Vyāsa 1.144.8, 10, 14–15, 17; most of the family's speeches, 1.145.21–32, 35–40; 1.146.1–2, 4–28, 30–33, 35; 1.147.5–18; the brāhmaṇa 1.148.4–5, 7–13, 15–16; 1.149.5–12; Kuntī 1.149.1–2, 13, 15–18; 1.150.4, 12–14, 16–25; Yudhiṣṭhira 1.150.3, 6, 8–10) are kept whole for the OTT version.
- **Screenplay:** `../03_Screenplays/1A/A18_Ekachakra.md` (v1, 22 Dec).

**A19 · Born from the fire (1:40–1:44)**
- **The guest (AD-17-01):** a brāhmaṇa of strict vows lodges with their host (1.153.3–4) and tells of lands and tīrthas; at the end, of Pañcāla: Yājñasenī's svayaṃvara, the births of Dhṛṣṭadyumna and Śikhaṇḍin, Kṛṣṇā "not born of a womb" (1.153.7–8). "How were those two dear friends parted?" (1.153.11). From 1.154.1 to the end of 1.155 the speaker is the guest (*brāhmaṇa uvāca*). Not knowing who listens, he says: "the five sons of Pāṇḍu defeated Drupada, bound him and showed him to Droṇa" (1.154.22). The dishonour never left Drupada's heart (1.154.25).
- **Drupada (AD-17-02):** wrathful and sighing, he roams the brāhmaṇas' dwellings (1.155.1–4); by the Kalmāṣī on the Gaṅgā he finds Yāja and Upayāja (1.155.5–7). To the younger: "a son for Droṇa's death… an *arbuda* of cows" (1.155.11). "Not I" (1.155.13). After a year: "my elder brother picked up a fruit fallen on ground whose cleanness he did not know… I think he wants the fruit" (1.155.15, 19). Drupada to Yāja: "eight *ayuta* of cows… a son, unconquerable, Droṇa's end" (1.155.21, 29). "So be it" (1.155.30).
- **"Come, or stay" (AD-17-03):** "Come to me, queen Pṛṣatī: a pair has come to you" (1.155.34). "My mouth is still anointed… wait, Yāja" (1.155.35). "Come, or stay" (1.155.36).
- **SET@102:**
  - Dhṛṣṭadyumna rises from the fire: flame-coloured, terrible, with a diadem, armour, sword, arrows and bow, roaring; he mounts a chariot; "Good! Good!" (1.155.37–39). The voice: "born for Droṇa's death" (AD-17-04; 1.155.40);
  - then Kṛṣṇā from the middle of the altar: dark, lotus-eyed, blue curling hair, fragrant like a blue lotus for a krośa (1.155.41–43);
  - the voice: "Best of all women, Kṛṣṇā will bring the kṣatra to destruction… a great fear for the kṣatriyas" (1.155.44–45). The Pāñcālas roar like lions (1.155.46).
- **QUIET@103:** "Let these two know no mother but me" (1.155.47). The brāhmaṇas name them (1.155.48–50). Droṇa takes his own killer as a pupil: "what is fated cannot be escaped… to guard his own fame" (AD-17-06; 1.155.51–52).
- **Not CE:** brahmacārins with matted hair (*1674); "friendship only between equals" (*1677); Karṇa and Duryodhana beaten first, Arjuna alone (*1682–*1683); "friendship for ever" (*1686; Ganguli prints it); **"or a wife for Arjuna"** (*1689); "a daughter for Pāṇḍu's daughter-in-law" (*1691); "a boy and a girl" (*1694); the earth shaking after the chariot (*1696); **copper nails, fine brows, full breasts** (*1697); "wanted by gods, dānavas, yakṣas" (*1698); "a match for Arjuna"; Drupada weeping, "Pāṇḍu's daughter-in-law" (*1699–*1700); the palanquin (*1703); Drupada hands his son to Droṇa (*1705); Jñānasāgara, Phālguna, the fish-machine (App. 94); the lac-house news reaching Drupada (App. 95). Ganguli's "ten thousand kine" (CE: an *arbuda*), "danger for the Kauravas" (CE: the kṣatriyas, 1.155.45) and "in requital of half the kingdom" (1.155.52) are his.
- **Notes from the screenplay (22 Dec):**
  - Four scenes, one location each: the guest at night (`LOC_EKACHAKRA`), Yāja's hermitage (a new set, `LOC_YAJA_ASHRAMA`, 1.155.5), the altar (`LOC_DRUPADA_ALTAR`), Droṇa's house (`LOC_DRONA_ASHRAMA`).
  - The narration in A19.2–A19.4 is the guest's voice, not Vaiśaṃpāyana's: the CE frame.
  - The queen was not at the altar when the oblation went in (1.155.35–37); she comes after (1.155.47).
  - One pāda of the naming (*dharmād dyutsaṁbhavād api*, 1.155.49) is a knot; the film does not speak it.
  - New speaking parts: the guest (`CH_GUEST_BRAHMIN`, `GBR_A`, `VOX_U48`), the queen (`CH_PRISHATI`, `PRS_A`, `VOX_U49`), Yāja (`VOX_U50`), Upayāja (`VOX_U51`).
  - Production `P1C05` S12 (the old tale, 2:45, 1.153–1.157) becomes S12–S15 (4:00) plus S16 (the old 1.156–1.157 lines, 0:30) until A20; the chapter grows by 1:45, so P1C06–P1C07 shift by 1:45. Later P1C05 scenes are renumbered (+4); the trailer's Kṛṣṇā pull is now `P1C05S14-08`, its sky voice `P1C05S14 L08`.
  - Trims for time (the guest's retelling 1.154.1–21, 23–24, already shown in A11–A14; Drupada 1.155.12, 22–28; Upayāja 1.155.16–18, 32; 1.153.11ab) are kept whole for the OTT version.
- **Screenplay:** `../03_Screenplays/1A/A19_Agni_se_Janm.md` (v1, 22 Dec).

**A20 · The road north (1:44–1:47)**
- **Kuntī (AD-17-07):** after the guest's tale the five are "as if pierced by a stake" (1.156.1). Kuntī: "the woods here we have seen again and again, and alms are not got as they were… the Pāñcālas have plenty of alms, and King Yajñasena is devoted to brāhmaṇas" (1.156.4–7). Yudhiṣṭhira: "What you think is our highest good" (1.156.9). They take leave of the brāhmaṇa (1.156.11).
- **Vyāsa (AD-17-07):** "a ṛṣi's daughter, unlucky by her own deeds… again and again: 'I want a husband with every virtue'… 'Five times you said, "Give me a husband"; in another body it will be so'… Kṛṣṇā Pārṣatī is designated as your wife" (1.157.6–15).
- **SET@105 · Night on the Gaṅgā (AD-17-08):** north, day and night, to the tīrtha Somaśravāyaṇa; Arjuna ahead with a firebrand (1.158.1–3). Aṅgāraparṇa in the water with women: "the terrible twilight is the hour of yakṣas, gandharvas and rākṣasas… stand far off!" (1.158.7–11). Arjuna: "the river of the gods is unbarred: how can you wish to bar her?" (1.158.20). Arrows like snakes; the firebrand and a shield (1.158.22–23). "A divine weapon, not māyā" (1.158.25). The Āgneya burns the chariot; the gandharva dragged by his garlanded hair (1.158.28–30). Kumbhīnasī; Yudhiṣṭhira: "Beaten, stripped of fame, protected by a woman: who would kill such a foe?" (1.158.31–33). "I was Citraratha; now I am Dagdharatha" (1.158.37).
- **QUIET@106 (AD-17-09, AD-17-10, AD-17-15):** the gifts and the exchange (1.158.38–55). "No fire, no oblation, no brāhmaṇa before you… brahmacarya is the highest dharma, and it is fixed in you: that is why I was beaten… *Tāpatya*, set purohitas to the work" (1.159.2, 13, 16). Dhaumya at the Utkocaka tīrtha (1.174.2); "they held the kingdom as already won, and the Pāñcālī's svayaṃvara too" (1.174.8).
- **The four told tales** of the Gandharva (AD-17-11 to AD-17-14) go to the series.
- **Not CE:** "pained by Kāma's arrows" (*1707); Vyāsa at the house, then the farewell (*1710–*1711; Ganguli's order); "empty or full stomach" (*1713) and the seven rivers named (*1714), both printed by Ganguli; *1719–*1720; "Dhaumya Bṛhaspati's equal" (*1802); the brāhmaṇas on the road (App. 96, a repeat of 1.175). Ganguli's "shrine of Śiva", "brightest jewel" of Kubera, **"without wives… without an āśrama"** (CE 1.159.2: without fires, without oblations) and **"a married kṣatriya"** (CE 1.159.14–15: *kāmavṛtta*) are his.
- **Notes from the screenplay (22 Dec):**
  - Five scenes, one location each: the house (`LOC_EKACHAKRA`), a halt on the road (`LOC_SAL_FOREST`, [DESIGN]), the Gaṅgā (`LOC_GANGA_NIGHT`, twice), Dhaumya's āśrama (`LOC_TAPOVANA`, now also in Part 1).
  - Where Vyāsa came is a CE knot: the CE has the farewell (1.156.11) before Vyāsa (1.157.1) and "they set out north as directed" after (1.158.1). The film keeps the CE's order. On the "Abhi dekhte hai" list.
  - The old cards AD-17-08 and AD-17-10 had Ganguli's readings ("Somāśrayāyaṇa"; "no wife, no āśrama"; "a married kṣatriya"); the cards now carry the CE words.
  - Kumbhīnasī is a new voice (`VOX_U52`). `LOC_GANGA_NIGHT` lost "a gandharva chariot on the water" and `LOC_SAL_FOREST` lost "Ekalavya's clearing", because both went into other scenes' prompts.
  - Production `P1C05` S16 (0:30) and S17 (1:00) become S16–S20 (3:00); the chapter grows by 1:30, so P1C06–P1C07 shift by 1:30. Later P1C05 scenes are renumbered (+3); the trailer's svayaṃvara pull is now `P1C05S21-04`.
  - Trims for time (Kuntī 1.156.3, 6, 8; Vyāsa 1.157.8–9, 11–12; the gandharva 1.158.9–10, 13–14, 36, 38–51, 53–54; 1.159.3–12, 14–15, 17–22; Arjuna 1.158.16–19, 21, 52, 55; 1.159.1; 1.174.1, 4) are kept whole for the OTT version.
- **Screenplay:** `../03_Screenplays/1A/A20_Uttar_ki_Raah.md` (v1, 22 Dec).

**A21 · The svayaṃvara (1:47–1:56)**
- **QUIET@107 (AD-17-16):** the brāhmaṇas on the road: "Kṛṣṇā may by chance choose one of you; and this mighty brother of yours may win much wealth wrestling" (1.175.18–19). Vyāsa again on the road (1.176.2–3). The potter's workshop; "no one knew those heroes" (1.176.6–7).
- **HOOK@109 (AD-17-17, AD-17-18):** Drupada's unspoken wish, "Kṛṣṇā for Kirīṭin" (1.176.8); the hard bow, the aerial device, the golden target (1.176.9–11). No fish, no water, no turning. Day sixteen: Draupadī with the golden *vīrakāṁsya* (1.176.30); the purohita stops every instrument; Dhṛṣṭadyumna: "This is the bow, this the target, these the arrows… I do not speak false" (1.176.34–35). AD-17-19, the names (1.177): Duryodhana with Karṇa, Śakuni, Aśvatthāman, Virāṭa, Śalya, Somadatta's sons, Saṃkarṣaṇa and Vāsudeva, Sātyaki, Kṛtavarman, Jayadratha: each a face.
- **HOOK@110 (AD-17-20):** "Kṛṣṇā is mine!" (1.178.3); the gods in the sky (1.178.6–7); Kṛṣṇa sees the five "like fires covered with ash" and tells Rāma (1.178.9–10, narration). The kings fail; **Karṇa and Śalya among them**, as the brāhmaṇas say (1.179.4). No refusal of a sūta: that is star *1827.
- **SET@112 (AD-17-21, AD-17-22):** "how will this mere boy string it?" / "arms like a king-elephant's trunk… a brāhmaṇa is not to be despised" (1.179.4–13). The bow strung "in the blink of an eye"; the target falls through the opening (1.179.16). Flowers (1.179.17). Yudhiṣṭhira slips away with the twins (1.179.21). The white garland; she goes to him smiling (1.179.22): cut before the garland is placed (*1850 not CE).
- **SET@114 (AD-17-23, AD-17-24):**
  - "The svayaṃvara is for kṣatriyas… throw her in the fire" (1.180.6–7); Bhīma's tree (1.180.15–16);
  - Kṛṣṇa to Balarāma: "That is Arjuna, if I am Vāsudeva" (1.180.18–21). This is Kṛṣṇa's first spoken line in the film;
  - **Karṇa against the "brāhmaṇa":** "Are you the Dhanurveda in person…? None but Śacī's lord or Kirīṭin can fight me" / "I am not the Dhanurveda, Karṇa… stand firm" (1.181.15–20). Bhīma throws Śalya and does not kill him (1.181.24–25). The kings: "who but… Phalguna could fight Karṇa?" (1.181.28–29). Kṛṣṇa: "She has been won by dharma" (1.181.32).
- **Cut (AD-17-25):** Kuntī alone: "Has even great Vyāsa's word turned out contrary?" (1.181.39). Jiṣṇu comes in, late afternoon (1.181.40).
- **Not CE:** Karṇa stringing the bow and Draupadī's "I will not choose a sūta" (*1827); the named list of those who tried, and Śiśupāla, Jarāsaṃdha and Śalya falling (*1824, *1828–*1834); Rāma Jāmadagnya and Agastya (*1841); "bowing to Īśāna, thinking of Kṛṣṇa" (*1846); the garland on his neck (*1850, *1852–*1854); "he plants the tree and cuts it when it fruits" (*1856); Bhīma's taunt (*1859); Dhṛṣṭadyumna taking her arm (*1813); Draupadī's toilette (App. 98); Yudhiṣṭhira against Duryodhana (*1866, App. 99). Ganguli's "seven-storied houses", "white robe", "four cubits", "Brahmanas should ever be protected", "returned to their kingdoms" are his.
- **Notes from the screenplay (22 Dec):**
  - Ten scenes, one location each: the road (`LOC_SAL_FOREST`), the potter's workshop (`LOC_POTTER_HUT`, twice), Drupada's hall (`LOC_KAMPILYA`), the arena (`LOC_SVAYAMVARA_ARENA`, six scenes).
  - The old card AD-17-20 and this entry said "Karṇa does not try the bow". The CE's brāhmaṇas say kings "led by Karṇa and Śalya" could not bend it (1.179.4); Ganguli drops Karṇa from that verse. Now Karṇa fails with the rest.
  - The old cards had stars and Ganguli as CE: Rāma and Agastya (*1841, AD-17-21), the tree that fruits (*1856, AD-17-23), "brāhmaṇas must be protected" (AD-17-24), "seven-storeyed" (AD-17-17), Suśarman in the list (AD-17-19). All now CE.
  - Uttara is named among the suitors (1.177.8) but is a youth in the Virāṭa: a new knot in §7; the film says "Virāṭa" only.
  - `LOC_SVAYAMVARA_ARENA` lost "rotating"; `LOC_POTTER_HUT` is the potter's workshop, by day too. `DRP_A` at the svayaṃvara from the CE; `DUR_C` now in `P1C05`.
  - Production `P1C05` S21–S23 (6:00) become S21–S30 (9:00); the chapter grows by 3:00, so P1C06–P1C07 shift by 3:00. Later P1C05 scenes are renumbered (+7); the trailer's "fires under ash" pull is now `P1C05S25-04`.
  - Trims for time (the brāhmaṇas 1.175.6, 8–9, 11–17; most of the names in 1.177; 1.179.8; the kings 1.180.3–5, 8–10; 1.181.6, 17, 30) are kept whole for the OTT version.
- **Screenplay:** `../03_Screenplays/1A/A21_Svayamvar.md` (v1, 22 Dec).

**A22 · Five husbands (1:56–2:01)**
- **TURN@116 (AD-17-26):** the two bring her: "Alms!" (1.182.1). Kuntī, inside, not looking: "Enjoy it all together"; then "What a wrong thing I have said!" (1.182.2). "How may my word not be a lie?" (1.182.4–5). Yudhiṣṭhira: "You won her: take her hand"; Arjuna: "Do not make me a sharer in adharma" (1.182.7–10).
  - All five look at Draupadī, and at one another; love rises in all (1.182.11–13). Yudhiṣṭhira remembers Vyāsa's word and, **for fear of division** (*mithobhedabhayāt*), decides: "Draupadī will be the wife of us all" (1.182.14–15). Play the look.
- **QUIET@117 (AD-17-27, AD-17-28):** Kṛṣṇa's first meeting with the Pāṇḍavas: "I am Kṛṣṇa"; "Fire, even hidden, is known" (1.183.4–9). Night: Kuntī divides the alms, "half to Bhīma" (1.184.4–6); the kuśa bed; Draupadī across their feet, "a foot-pillow; she felt no sorrow" (1.184.9–10); Dhṛṣṭadyumna listens outside (1.184.12).
- **HOOK@118 (AD-17-29, AD-17-30):** Drupada's fear: "A śūdra? …Has my garland fallen on a cremation ground?" (1.184.15). Dhṛṣṭadyumna: "Surely the Pārthas in disguise" (1.185.13). The purohita; Yudhiṣṭhira: "No condition of varṇa, livelihood, family or gotra" (1.185.23).
- **HOOK@119 (AD-17-31, AD-17-32):** the weapons test: the five pass every other good and go to the gear of war (1.186.14). "We are kṣatriyas… like a lotus from one lake to another" (1.187.9–10). "The queen of us all; our rule is to share a jewel" (1.187.22, 24). Drupada: "Many husbands for one woman, never" (1.187.26). "Dharma is subtle" (1.187.28). Vyāsa arrives (1.187.32).
  - AD-17-33: Dhṛṣṭadyumna's question; "the mother is the highest guru"; Kuntī: "I fear a lie" (1.188.10–17). Vyāsa takes Drupada by the hand into the king's house (1.188.20).
- **QUIET@120 (AD-17-34 to AD-17-36):** AD-17-34, the five Indras, is a 20-second shadow-play mirror; then Drupada's divine sight, the five "palm-tree tall", golden-crowned (1.189.35–39), and "five times you said, 'Give me a husband'" (1.189.46). Drupada: "dharma or adharma, the fault is not mine"; Vyāsa: "the moon is in Puṣya: you first" (1.190.4–5). Five weddings, one a day (1.190.13); the dowry. Kuntī's blessing: "As Indrāṇī to Indra… Lakṣmī to Nārāyaṇa" (1.191.5–6); Kṛṣṇa's gifts.
- **Not CE:** "Mother, we have brought this alms" (*1887); why Kṛṣṇa did not string the bow (*1891); Dhṛṣṭadyumna's "Arjuna fought the sūta's son; Bhīma threw Śalya" (*1898–*1899); Vārkṣī and the ten Pracetases (*1910); the names of the former Indras (*1916); the "eldest as father-in-law" śloka (*1929); Sītā, Pārvatī and Lopāmudrā in Kuntī's blessing (*1934–*1936); the Nāḷāyanī and Bhaumāśvī tales (App. I Nos. 100–102). Ganguli's "seeds", "golden standards", "elephants of Madra", "celestial Rishi" are his.
- **Notes from the screenplay (22 Dec):**
  - Ten scenes, one location each: the potter's workshop (`LOC_POTTER_HUT`: late afternoon, night, day) and Drupada's hall and palace (`LOC_KAMPILYA`: night, day).
  - **Draupadī has no line in 1.182–1.191.** The film gives her none; her face carries A22.
  - The Pāṇḍavas keep the C look (deerskin upper cloth, 1.186.10) until the weddings, then the D look (1.190.9).
  - Old cards had Ganguli as CE: "seeds" (AD-17-31), "golden standards" (AD-17-35), "Madra elephants" (AD-17-36), "divine ṛṣi" (AD-17-35), "a private room" (AD-17-33), "tears become golden lotuses" (AD-17-34). All now CE.
  - Production `P1C05` S31–S32 (3:00) become S31–S40 (5:00); the chapter grows by 2:00, so P1C06–P1C07 shift by 2:00. Later P1C05 scenes are renumbered (+8). New cue `MUS_P1C05_O`; the purohita's voice `VOX_U53`.
  - Trims for time (most of the speeches in 1.185, 1.187, 1.188; Vyāsa's tale 1.189.1–34 and 41–49 in words; Drupada 1.190.1–3; "a virgin again each day" 1.190.14; Kuntī 1.191.7–12) are kept whole for the OTT version.
- **Screenplay:** `../03_Screenplays/1A/A22_Panch_Pati.md` (v1, 22 Dec).

**A23 · Hāstinapura reacts; Indraprastha rises (2:01–2:06)**
- **Opening (AD-18-01):** spies tell the kings who won; the kings say "fie on Bhīṣma and Dhṛtarāṣṭra" and go home (1.192.1–8). Duḥśāsana, ashamed: "Fate is supreme… fie on our effort, the Pāṇḍavas are alive!" (1.192.12).
- **HOOK@122 (AD-18-02):** Vidura: "By luck the Kurus prosper!" The blind king thinks Duryodhana has won her: "What luck! What luck!… ornaments for Draupadī" (1.192.17–20). Then the truth, and his smooth turn: "As Pāṇḍu's sons, so mine, and more" (1.192.22). His face is the scene.
- **The mask slips (AD-18-03, AD-18-04):** in private, "I do not want to show my face to Vidura; so I praise their virtues" (1.193.1–2). Duryodhana's list, with "turn Kṛṣṇā against them: with many husbands it is easy" and "Bhīmasena's death" (1.193.9–10).
- **HOOK@123 (AD-18-05):** Karṇa: "Their wings have grown… strike before they take root… by valour alone" (1.194.4, 11, 20).
- **The council (AD-18-06 to AD-18-09):** Bhīṣma: "Give them half sweetly… since I heard of Kuntī I could not look any being in the face" (1.195.8, 14). Karṇa against the elders; Droṇa: "the Kurus will perish" (1.196.13, 28). Vidura: "Where Kṛṣṇa is, there is victory" (1.197.25). Dhṛtarāṣṭra yields: "Go, bring them" (1.198.4).
- **The return and the land (AD-18-09 to AD-18-12):** at Kāmpilya, Drupada: "Yudhiṣṭhira does not think of their good as Keśava does" (1.199.9). The city "bursts with curiosity": "as if Pāṇḍu has come back from the forest" (1.199.15, 18). "Go to Khāṇḍavaprastha… take half the kingdom" (1.199.24–25); "that terrible forest" (1.199.26).
- **SET@125 · Indraprastha rises (AD-18-13):** a rite of peace, the city measured with Dvaipāyana (1.199.28); moats like the sea, a wall to the sky, gates like Garuḍa's wings; "it shone like heaven" (1.199.29–35); brāhmaṇas, merchants and craftsmen come (1.199.37–38).
- **Nārada (AD-18-14 to AD-18-16):** Draupadī greets him and goes (1.200.13–15). "Pāñcālī is the one lawful wife of you all: make a rule" (1.200.17). Sunda and Upasunda as a 10-second shadow-play mirror (1.201–1.204.25): "I first! I first!" (1.204.18). The five make the compact together: whoever sees another sitting with Draupadī lives twelve years in the forest as a brahmacārin (1.204.27–28).
- **Not CE:** the battle at Kāmpilya (App. I No. 103); "both Draupadī and Duryodhana to be brought" (Ganguli); Vidura goes home (*1957); Bhīṣma's "you are the cause of everything" (*1966–*1967); Gāndhārī's "Pāñcālī is death to my sons" (App. I No. 107); the coronation at Hāstinapura (App. I No. 108); Khāṇḍavaprastha as a "barren plain" or "desert" (Ganguli); Viśvakarman builds Indraprastha and Indra names it (*1987–*1989; App. I Nos. 109–110); "like Amarāvatī" (Ganguli); "Brahmā and Viṣṇu stood unmoved" (*2006); "sister-in-law" (Ganguli); **one year with each husband** (*2012).
- **Notes from the screenplay (22 Dec):**
  - Ten scenes, one location each: the kings' camps at Kāmpilya, the Hāstinapura hall (four scenes), Drupada's palace, the city streets, Khāṇḍavaprastha, the Indraprastha hall.
  - **Old production had no 1.192–1.198:** S41 claimed "CE 1.192–1.199" but showed only Khāṇḍavaprastha. The Hāstinapura reaction is now A23.1–A23.5.
  - The council's long speeches (Bhīṣma's fame, Karṇa's Ambuvīca, Vidura's list of allies) are cut to one or two lines each and kept whole for the OTT version; in the film, reported speech plays under music.
  - The Sunda–Upasunda tale shrinks from the planned 40 seconds to about 10 seconds of shadow play; the whole tale stays in the OTT version (and in S13 of the extended list).
  - The compact is spoken by all five together [DESIGN]: the CE says "they made a compact with one another" (1.204.27).
  - Production `P1C05` S41–S42 (2:30) become S41–S50 (5:00); the chapter grows by 2:30, so P1C06–P1C07 shift by 2:30. Later P1C05 scenes are renumbered (+8). New cue `MUS_P1C05_P`; `LOC_KHANDAVAPRASTHA` rewritten from the CE.
- **Screenplay:** `../03_Screenplays/1A/A23_Hastinapura_aur_Indraprastha.md` (v1, 22 Dec).

**A24 · Arjuna's twelve years; Subhadrā (2:06–2:11)**
- **TURN@126 (AD-19-01, AD-19-02):** "A low jackal touches the empty cave of a tiger" (1.205.8). The weapons are in the room where Yudhiṣṭhira sits with Kṛṣṇā (1.205.11). Arjuna, to himself: "dharma stands higher, even at the cost of the body" (1.205.17). He goes in, takes the king's leave, brings back the cows (1.205.18–22). "By seeing you I broke the compact." Yudhiṣṭhira: "How?" (1.205.24–25). "One must not practise dharma by pretext" (1.205.29).
- **QUIET@127 · Ulūpī (AD-19-03):** the agnihotras at Gaṅgādvāra; pulled under; a fire burning in the nāga's house, and he makes his offering there (1.206.8–15). "I have never lied." "If you will not, count me dead" (1.206.22, 29). One night; at sunrise he leaves (1.206.34).
- **The journey (AD-19-04 to AD-19-07):** the brāhmaṇas turn back at Kaliṅga (1.207.10); Citravāhana: "She is my son: a *putrikā*… let her son carry on my line; that is her bride-price" (1.207.21–22); three years. The water-beast that becomes the apsaras Vargā (1.208.9–11), wordless; her tale in the series. Babhruvāhana (1.209.24).
- **Prabhāsa (AD-19-08):** "they were dear friends: the seers Nara and Nārāyaṇa" (1.210.5); Raivataka; the Dvārakā welcome (1.210.15–21).
- **HOOK@128 (AD-19-09, AD-19-10):** the Raivataka festival; Bhadrā among her friends. Kṛṣṇa, laughing: "a forest-wanderer's mind churned by desire?" (1.211.16). "Taking by force is praised for heroes… carry off my sister" (1.211.22–23). Yudhiṣṭhira consents (1.211.25).
- **The abduction (AD-19-11):** the golden chariot, Sainya and Sugrīva, "on the pretext of hunting" (1.212.3–5). **Arjuna lifts her onto the chariot by force** (1.212.7) and goes. She does not drive: Subhadrā at the reins is App. I Nos. 114–115.
- **SET@130 (AD-19-12, AD-19-13):** the war-drum; lion-thrones by the hundred; "Yoke the chariots! Bring lances!" (1.212.17). Balarāma, garlanded, blue-clad, like a peak of Kailāsa: "Who eats from a dish and then breaks it?… Today, alone, I will rid the earth of Kauravas" (1.212.27, 31).
- **Kṛṣṇa's answer; the wedding (AD-20-01, AD-20-02):** "Who would give a girl away like an animal?… such is the chariot, and those horses are mine… in conciliation there is no defeat" (1.213.4, 9, 11). The wedding; Puṣkara; the twelfth year (1.213.12–13).
- **Not CE:** "a king who takes a sixth and does not protect is all sin" (*2015); Arjuna covering his face (*2017); "one year split five ways" (*2023); Irāvat (*2025); Ulūpī's water-boon (*2029); the thirteenth month, Arjuna naming himself, the son born before he leaves (*2032, *2035, *2037–*2038); Babhruvāhana as the bride-price (App. I No. 112); the yati romance (App. I Nos. 113–114); "her name is Subhadrā" (*2050); Bhīma's delight (*2054); **Subhadrā at the reins** (App. I Nos. 114–115); "I will kill him with his brothers" (*2063); "except Śiva" (*2065).
- **Notes from the screenplay (22 Dec):**
  - Ten scenes; A24.3 goes under the water and back; A24.4 and A24.5 are montages.
  - **Old card and this entry said "Subhadrā drives: *2056".** *2056 is only an army escort for Mādhavī (S recension). Subhadrā at the reins is App. I No. 114 (lines 354–356) and No. 115 (lines 20, 42). Fixed.
  - Vargā is in the film after all, as a five-second action beat (AD-19-06): the water-beast becomes a woman. The tale stays for the series (S14).
  - Kauravya is never on screen: the CE gives only his house (1.206.14). The look `KRV_A` is removed.
  - Production `P1C05` S51–S54 (7:15) become S51–S60 (5:00); the chapter shrinks by 2:15, so P1C06–P1C07 move back by 2:15. The old S55 becomes S61.
- **Screenplay:** `../03_Screenplays/1A/A24_Arjun_ke_Barah_Varsh.md` (v1, 22 Dec).

**A25 · A breath of joy (2:11–2:13)**
- **QUIET@131 (AD-20-03):** Draupadī: "Go there, Kaunteya, where the Sātvata girl is. Even of a well-tied load the first binding loosens" (1.213.15); he asks forgiveness again and again (1.213.16). Subhadrā in red silk, in a cowherd girl's form, bows to Pṛthā: "I am your servant." Draupadī rises and embraces her: "May your husband have no rival!" "So be it" (1.213.17–20).
- **The family grows (AD-20-04 to AD-20-07):** the Vṛṣṇis come with the bride-gifts; Balarāma, who wanted to rid the earth of Kauravas, gives Arjuna a greeting gift (1.213.49); "that great river of wealth… brought grief to their enemies" (1.213.50–51). Abhimanyu: "fearless, and full of *manyu*" (1.213.60). Draupadī's five sons (1.213.72–73). "So all the Pāṇḍavas lived glad and free from care" (1.214.13).
- **HOOK@132 (AD-20-08, AD-20-09):** "It's hot, Kṛṣṇa: let's go to the Yamunā" (1.214.14). The pleasure-ground; Draupadī and Subhadrā giving out clothes and jewels (1.214.22). The two friends alone; a brāhmaṇa like a great śāla tree, bright as molten gold, dark-clothed, blazing (1.214.29–31). They spring to their feet.
- **Not CE:** "dressed not as a queen" (Ganguli); Kuntī smelling Subhadrā's head (*2070); Draupadī's lap and the Ānarta warriors (App. I No. 116); a seven-night feast, palanquins, Bāhlika horses, the drinking (*2078, *2084, *2087, *2092–*2093); the elephants as Balarāma's gift (Ganguli); hunting (*2097); Kṛṣṇa surveying Khāṇḍava (App. I No. 117); Satyabhāmā (*2102); Kṛṣṇa knowing at sight that it is Agni (*2106).
- **Notes from the screenplay (22 Dec):**
  - Seven scenes, 2:00. No [BRIDGE].
  - New look `SUB_C` (red silk, a cowherd girl's form). `AGN_A` was "red-gold cotton"; the CE has dark clothes (*kṛṣṇavāsā*, 1.214.31). Fixed.
  - Draupadī's sons are named from 1.213.72–73 (Arjuna's son Śrutakarman), as the table below says.
  - Production `P1C05` S61 (1:00) becomes S61–S67 (2:00). Agni's first words (1.215.2–3) moved out of P1C05: they open A26 (`P1C06` S01).
- **Screenplay:** `../03_Screenplays/1A/A25_Ek_Saans_Bhar_Sukh.md` (v1, 22 Dec).

**A26 · Khāṇḍava (2:13–2:22)**
- **HOOK@133 (AD-21-01):** "I am a brāhmaṇa who eats much… give me one full meal" (1.215.2). "With what food?" (1.215.3). "I do not want food: know me as Pāvaka" (1.215.5). Indra guards the forest for his friend Takṣaka and rains whenever Agni blazes (1.215.6–9). The CE gives no reason for Agni's hunger; App. I No. 118 is not CE.
- **"No bow equal to my arm" (AD-21-02):** divine weapons enough for many vajra-holders, but no bow, no inexhaustible arrows, no white horses, no chariot that roars like clouds; "what manhood must do, we two will do" (1.215.13–19).
- **SET@135 (AD-21-03):**
  - Agni thinks of Varuṇa, who shows himself (1.216.1–2): "The bow and the two quivers King Soma gave you: give both quickly." Varuṇa: "I give" (1.216.3–4).
  - Gāṇḍīva, "alone equal to a hundred thousand", worshipped for endless years (1.216.6–7); the chariot with silver-white horses and a golden flagstaff; the monkey with lion and tiger marks, "as if roaring", unnamed in the CE (1.216.8–14);
  - Arjuna strings the bow himself: "those who heard its sound trembled in their minds" (1.216.18–19).
  - Then the discus with a vajra hub and Kaumodakī (AD-21-04): "how much more one vajra-holder who wants to fight for a snake!" (1.216.27).
- **SET@136 (AD-21-05, AD-21-06):**
  - seven flames ring the forest "as if showing the end of an age" (1.216.32);
  - "two chariots, on both sides of the forest" (1.217.1); "some clasped their sons, others their fathers and mothers; out of love they could not let go, and so they died" (1.217.6);
  - Arjuna, laughing, throws the flyers into the fire (1.217.11). The gods: "Has the destruction of the worlds come?" (1.217.16).
  - The horror is CE and is not softened. Kṛṣṇa is not Arjuna's charioteer here.
- **Indra and Aśvasena (AD-21-07, AD-21-08):** the streams "as thick as an axle" dry in the sky (1.217.19–20). Takṣaka is at Kurukṣetra (1.218.4). The mother who swallows her son, head first, then the tail; her head cut off; Indra's wind frees him; the curse "May he be without a foothold!" (1.218.5–11).
- **SET@138 (AD-21-09 to AD-21-11):**
  - the Vāyavya clears the sky (1.218.15–17); Garuḍa-birds, nāgas, gods, yakṣas, rākṣasas attack;
  - Indra on his white elephant: "These two are slain!" (1.218.28–29); "Yama the staff of Time, Kubera the śibikā, Varuṇa the noose, Śiva the vicakra" (1.218.31); the two stand unafraid (1.218.39);
  - Indra "very pleased" fights on; Arjuna melts the rain of rocks "delighting his father" (1.218.43–46); the Mandara peak in a thousand pieces "like the sky falling apart" (1.218.47–49).
- **The voice (AD-21-12):** "These two are the gods Nara and Nārāyaṇa… see this destruction of Khāṇḍava as fated" (1.219.13–18). Indra goes; the two roar like lions (1.219.19–22).
- **Agni satisfied; Maya (AD-21-13, AD-21-14):** "one with a hundred, and a hundred with one" (1.219.26); the smokeless fire in the sky, satisfied (1.219.32–34). Maya: "Run to me, Arjuna!" Arjuna: "Do not be afraid" (1.219.37–38). "The fire did not burn six" (1.219.40).
- **The four Śārṅgaka bird tales** (AD-21-15 to AD-21-18, 1.220–1.225.4) go to the series (mirror S14). The film shows the four chicks once, on 1.219.40.
- **Indra's boons; six days (AD-21-19):** "When the blessed Mahādeva is pleased, I will give you all the weapons" (1.225.10); Kṛṣṇa's boon is everlasting friendship with Pārtha (1.225.13); "five days and one" (1.225.15). This pays off in 1B: the Pāśupata (3.40–3.41), Indra's heaven.
- **QUIET@141 (AD-21-20):** Arjuna, Vāsudeva and the dānava Maya walk round and sit together on a lovely riverbank (1.225.18–19), the forest smoking behind them [BRIDGE]. This is the end of the Ādi.
- **Not CE:** the reason for Agni's hunger (App. I No. 118; Śveta and Śvetaketu, Nos. 120–121); Hanūmān (*2114–*2115); the ape "bent upon burning everything it beheld" (Ganguli); "by Viṣṇu's command" (*2116); "Sudarśana" (*2117); Kṛṣṇa as charioteer and stringing Gāṇḍīva (App. I No. 119); Skanda (*2130–*2131); fifteen days (*2138; Ganguli too); the Pāśupata request (*2159); "Madhava" for *mahādevo* (Ganguli, 1.225.10); the bow and chariot "yours to keep" (*2160); Maya offering here to build (*2161).
- **Notes from the screenplay (22 Dec):**
  - Thirteen scenes, 9:00. 41 spoken lines, 195 pādas checked. One [BRIDGE] (the smoke behind the three on the riverbank).
  - Looks: `IND_B` and `VRN_A` now in Part 1 (P1C06). New: `X_DEVA_HOST` (the gods in arms), `CR_GARUDA_BIRDS`, `CR_ELEPHANT_INDRA`, `CR_ASHVASENA_MOTHER`; voice `VOX_73` (Varuṇa). `CR_APE_BANNER` now from the CE ("marks of a lion and a tiger", 1.216.13; the old "lion's tail" is not CE). `CR_GARUDA_BANNER` on Kṛṣṇa's chariot stays as [DESIGN]. `LOC_KHANDAVA` rewritten from the CE.
  - Cue `MUS_P1C06_B` was "Gāṇḍīva rises from the water": the CE has Varuṇa show himself and give the bow (1.216.2–7). Renamed "Varuṇa's gifts". `MUS_P1C06_D` is now "The fire ends".
  - Production `P1C06` S01–S04 (8:00) become S01–S13 (9:00). The old S04 (the chicks' hymn, a paraphrase of 1.222–1.223) is gone: the bird tales are the series mirror. The chapter grows by 1:00; P1C07 moves on by 1:00. Old S05 onward are now S14 onward.
- **Screenplay:** `../03_Screenplays/1A/A26_Khandav.md` (v1, 22 Dec).

### Act V · The hall (2:22–3:15)

**A27 · Maya's hall; the Rājasūya plan (2:22–2:26)**
- **QUIET@142:** Maya's offer. Kṛṣṇa: "Build a sabhā for Dharmarāja that men cannot copy" (SA-01-01). Yudhiṣṭhira pushes Dāruka aside and drives Kṛṣṇa's chariot himself (2.2.14).
- **SET@144 · The hall:**
  - the mace for Bhīma; Devadatta for Arjuna (2.3.5–6);
  - 8,000 Kiṃkaras;
  - **the pond of lapis and jewels that kings mistake for floor** (2.3.27–30). Plant it here.
- **The opening:** Nārada's questions, two or three only (SA-01-05). Pāṇḍu's message from the world of the fathers: "perform the Rājasūya" (2.11.65–66). Nārada's warning: a war can follow from a small cause (2.11.68–69). The halls of the gods (SA-01-06) go to the series.
- **HOOK@145:** Kṛṣṇa on Jarāsaṃdha: 86 kings held (2.14.19). Bhīma: "Policy in Kṛṣṇa, strength in me, victory in Arjuna" (2.14.7–9). Arjuna: "The ochre robe is easy to take later" (2.15.16).
- **Not CE:** Arjuna's "vow" never to take a return (*0010); Maya asking Kṛṣṇa directly (*0012); the mace "of a thousand loads of gold" (*0030); "at Devadatta's sound all beings trembled" (*0034); Maya giving Arjuna a māyā ape banner with Kiṃkaras on it (*0038–*0039); meat at the feast (*0040–*0041); Pāṇḍu "in Indra's world" (old production; CE: the world of the fathers, 2.11.50); "eighteen battles" (*0158); "a thousand and eight kings" (*0162–*0164); Virāṭa and Drupada at the council (*0149–*0150); Ganguli's "five thousand cubits" and "arrowy ears".
- **Notes from the screenplay (22 Dec):**
  - Eight scenes, 4:00. 19 spoken lines, 90 pādas checked. No [BRIDGE].
  - The SET@144 lands on the pond (2.3.30), at 2:24. Of Nārada's questions the film keeps one: the widows of the men who died for the king (2.5.44). The pay question (2.5.38) is in the OTT version.
  - Nārada's warning, "some small cause brings destruction" (2.11.69), is spoken: it is the CE's own foreshadowing of the dice.
  - Plants for later: the crystal (2.3.16), the pond (2.3.27–30), the Kiṃkaras (2.3.25), who laugh at Duryodhana in 2.43.6 (A33); Śiśupāla with his son in the hall (2.4.25; A30).
  - Looks: new extra `X_KIMKARA` (2.3.25–26). `DRK_A` (Dāruka) now in Part 1 (2.2.14). `KUN_C`, `SUB_A`, `DHM_A`, `VYA_B` now in P1C06. `LOC_MAYA_SABHA` rewritten from the CE (2.3.19–33; 2.43.3–10). Cue `MUS_P1C06_E` is now "Maya's hall" (3:00).
  - Production `P1C06` S14–S16 (4:15) become S14–S21 (4:00) and S22, Jarāsaṃdha's birth, a 0:15 placeholder with no spoken line until A28. The chapter length is unchanged. Old S17 onward are now S23 onward; the trailer refs move to S26 (the pool) and S27 (Śakuni).
- **Screenplay:** `../03_Screenplays/1A/A27_Maya_ki_Sabha.md` (v1, 22 Dec).

**A28 · Jarāsaṃdha (2:26–2:31)**
- **SA-02-05:** a 30-second mirror: the two halves joined by Jarā.
- **HOOK@147:** three snātakas at Girivraja. They break the Caitya peak and enter "by no door" (2.19). "Snātakas don't wear garlands; you have bowstring scars; who are you?" Kṛṣṇa: "An enemy's house by no door, a friend's by the door."
- **The challenge:** "Human sacrifice has never been seen" (2.20). Fourteen days and nights (2.21.17–18). Kṛṣṇa: "A tired enemy should not be pressed fully" (2.21.20–21).
- **SET@149:** Bhīma lifts him, whirls him a hundred times, breaks his back (2.22.5–6). A broken back, not a body torn in two: the tearing is *0256–*0258 and App. 8.
- **QUIET@150:** the freed kings. Kṛṣṇa leaves in Jarāsaṃdha's Indra-chariot, Garuḍa on the banner (2.22).
- **Not CE:** the eight boons (*0180); Jarā as house-goddess (*0185); the mace thrown to Mathurā (*0197–*0198); the drums broken (*0207–*0208); "silent till midnight" (*0221); maces and taunts (*0241–*0245); wrestling holds (App. I No. 7); fifteen days (*0249–*0250); Vāyu's help (*0251); a twig or reed split as a sign (*0252–*0253; App. I No. 8); the body torn in two and Bhīma's knee (*0256–*0258; Ganguli); the cremation (App. I No. 9).
- **Notes from the screenplay (22 Dec):**
  - Eight scenes, 5:00. 21 spoken lines, 103 pādas checked. No [BRIDGE].
  - The birth is told by Kṛṣṇa as a 40-second shadow-play (`STY_INLAY`); Kṛṣṇa's voice also speaks Jarā's line inside his telling (2.17.3).
  - In the CE the sign to Bhīma is in Kṛṣṇa's words, spoken "as if to rouse him" (2.21.19–21); Bhīma hears the opening (2.21.22). There is no twig.
  - Kṛṣṇa drives the Pāṇḍavas out of Girivraja (*kṛṣṇasārathi*, 2.22.14–15): in the film, the first time he is their charioteer.
  - Looks: `JRS_A` and `CH_JARASANDHA` lose the "seam" and "scars"; `JRK_A` is now in human form, bright as new gold (2.16.50). New looks `KRS_E`, `BHM_J`, `ARJ_K` (snātaka dress); new creatures `CR_INDRA_CHARIOT`, `CR_GARUDA`. `LOC_GIRIVRAJA` rewritten from the CE. Cue `MUS_P1C06_F` is now "Jarāsaṃdha" (2:30).
  - Production `P1C06` S22–S23 (3:15) become S22–S29 (5:00). Old S24 onward are now S30 onward; the chapter grows by 1:45 and P1C07 moves on by 1:45. The trailer refs move to S32 (the pool) and S33 (Śakuni).
- **Screenplay:** `../03_Screenplays/1A/A28_Jarasandha.md` (v1, 22 Dec).

**A29 · The four quarters (2:31–2:33)**
- **The conquest montage:**
  - Arjuna north, to the land no one may see;
  - **Bhīma east**, where Śiśupāla welcomes him for thirty nights (a contrast for A30). HOOK@152: Bhīma defeats Karṇa (2.27.16–18);
  - Sahadeva south;
  - Vibhīṣaṇa's tribute;
  - Nakula west.
- **The arrival:** Kṛṣṇa arrives; guests and duties (SA-04-01 to SA-04-03). Duryodhana receives every gift with his own hands: the root of his burning.
- **Not CE:** Vyāsa assigning the quarters (App. I No. 11); Hemakūṭa and the lands round Meru (App. I No. 12); Karṇa beaten with Śiśupāla's help (*0291); Nīla's daughter (*0299–*0301); Agni's hymn (App. I No. 14); Kiṣkindhā (App. I No. 13); Ghaṭotkaca to Laṅkā (*0309–*0314; App. I No. 15); Kṛṣṇa washing the feet (App. I No. 17; *0347); Karṇa as treasurer (*0348).
- **Notes from the screenplay (22 Dec):**
  - Six scenes, 2:00. 12 spoken lines, 44 pādas checked. One [BRIDGE]: Duryodhana's face over the gifts (2.32.8).
  - The conquests are a montage: each quarter has one CE line at its heart (Bhagadatta 2.23.22; the gatekeepers of the Northern Kurus 2.25.9–12; Śiśupāla 2.26.14; the V.O. of Karṇa's defeat 2.27.17–18; Sahadeva and Agni 2.28.27–34). The lists of peoples are shown, not named aloud.
  - "Antioch and Rome" are not captioned: 2.28.49 gives only the names *antākhī* and *romā*.
  - Looks: new `BGD_B` (Bhagadatta in this era); `KRN_C` and `SHL_A` now also in P1C06. New extras `X_UTTARAKURU_GUARD`, `X_ENVOY`; new creature `CR_CAMEL`; new set `LOC_DIGVIJAYA`. Cue `MUS_P1C06_G` is now 2:00.
  - Production `P1C06` S30 (0:40) becomes S30–S35 (2:00). Old S31 onward are now S36 onward; the chapter grows by 1:20 and P1C07 moves on by 1:20. The trailer refs move to S37 (the pool) and S38 (Śakuni).
  - Fixed on the way: A28 placed *0265–*0291 after 2.22.53; only *0265 is there (*0266–*0294 sit inside 2.23–2.27). SA-04-01 named App. 17 as Ghaṭotkaca's journey; that is App. 15, and App. 17 is Kṛṣṇa washing the feet.
- **Screenplay:** `../03_Screenplays/1A/A29_Char_Dishayen.md` (v1, 22 Dec).

**A30 · Śiśupāla (2:33–2:38)**
- **The first honour:** Bhīṣma names Kṛṣṇa for the first honour, and Sahadeva offers it (2.33).
- **HOOK@154:** Śiśupāla: "A dog eating the oblation" (2.34.19); he walks out.
- **Sahadeva's foot** (2.36.2–3).
- **HOOK@155 · The insults:** "the third nature", Ambā, the haṃsa (2.38). Bhīṣma holds Bhīma back (2.39.10–15).
- **SA-04-09:** a 30-second mirror of the hundred offences.
- **SET@157:** the charge-sheet (2.42.5–14). Śiśupāla laughs. **He is still speaking when the discus takes his head** (2.42.21). His radiance enters Kṛṣṇa (2.42.22–24). There is no counting aloud and no duel: those are *0397–*0401 and App. 28.
- **The sacrifice completed;** Duryodhana stays on (SA-04-12).
- **Not CE:** the cow and madhuparka (*0349–*0350); Bhīṣma, Aśvatthāman, Duryodhana and Kṛpa in Śiśupāla's list (App. I Nos. 19–20); Bhīṣma's long account of Kṛṣṇa (App. I No. 21); Sahadeva's "he will be killed by me" (*0360–*0362); Nārada's speech (*0363); more of the haṃsa fable (*0374–*0378; App. I No. 22); Karṇa's earrings in Śiśupāla's praise (*0392); the kings marching out to battle (App. I No. 24); the chariot duel (*0396; App. I No. 28); the count of the hundred and the discus called (*0397–*0401); "hā hā" (*0400); Karṇa staying with Duryodhana (*0419); Vyāsa's thirteen-year prophecy (App. I No. 30).
- **Notes from the screenplay (22 Dec):**
  - Nine scenes, 5:00. 21 spoken lines, 102 pādas checked. One [BRIDGE]: Kṛṣṇa's silent face after the promise (2.40.22–23).
  - The place: the arghya is given in the inner altar on the day of consecration (2.33.1–9) and Śiśupāla walks out of the sadas (2.34.23). New set `LOC_RAJASUYA`. A29.6 and production S35 move there too (2.30.37–2.32); only the last shot (2.42.60) is in Maya's hall.
  - Nārada's thought (2.33.19) and Bhīṣma's "the energy that is in Śiśupāla" (2.37.11; 2.41.33) set up the radiance entering Kṛṣṇa (2.42.22–23). Śiśupāla's last line is cut off mid-word (2.42.21).
  - Śiśupāla's mother and son are not named in this part of the CE; the film leaves them unnamed. `sātvatīputra` is used of both Kṛṣṇa (2.35.8) and Śiśupāla (2.42.6), so neither verse is spoken.
  - The two told tales (the haṃsa, 2.38.29–40; the birth, 2.40) are shadow-plays (`STY_INLAY`); voices inside Bhīṣma's tale are in Bhīṣma's voice, as in A28.
  - Looks: `DRO_C` now also in P1C06. Cue `MUS_P1C06_H` is now 5:00; new `SFX_RAIN_CLEAR_SKY` (2.42.25); `SFX_HAHAKARA` leaves the scene (*0400).
  - Production `P1C06` S36 (3:15) becomes S36–S44 (5:00). Old S37 onward are now S45 onward; the chapter grows by 1:45 and P1C07 moves on by 1:45. The trailer refs move to S45 (the pool) and S46 (Śakuni). The old scene's lines were paraphrase and its hook ("a hundred insults forgiven, the discus at a hundred and one") was the star count.
- **Screenplay:** `../03_Screenplays/1A/A30_Shishupal.md` (v1, 22 Dec).

**A31 · The hall of illusions; the plot (2:38–2:43)**
- **QUIET@158:** the crystal floor, then the real pool, then the door (2.43.1–12). The servants laugh. Bhīma, Arjuna and the twins laugh.
  - **Draupadī is not among those who laugh** in the CE account. "The son of a blind man is blind" is in no layer of the text.
- **HOOK@159:** "fire, poison or water" (2.43.27). (Moved from @160 on 22 Dec: the line lands at 2:39 in the screenplay.)
- **The plot:** Śakuni's plan (SA-05-03). The son threatens to kill himself; the hall is ordered (SA-05-04).
  - Duryodhana's own telling of who laughed (2.46.30) is his memory. If shown, it must look like his memory. The tribute and the consecration are as he saw them (SA-05-06, SA-05-07): Ekalavya, thumbless, brings sandals.
  - "The dice are my arrows" (2.51.3).
- **TURN@162 · Yudhiṣṭhira's vow:** "In dice there is quarrel for us", then "Challenged, I never turn back" (2.52.16). Dhṛtarāṣṭra's daughters-in-law are not pleased to see Draupadī's splendour (2.52.32).
- **Not CE:** more tricks of the hall and the Pāṇḍavas laughing again (*0420–*0424); "victory by trickery" (*0434); Dhṛtarāṣṭra's longer speech (App. I No. 31); another version of Duryodhana's account (App. I No. 32); more tribute (*0460–*0478; App. I Nos. 33–34); the women, the hall-keepers and the servants laughing in his telling, and Bhīma's "son of Dhṛtarāṣṭra, this way" (*0454–*0458); "fire or the ocean" again (*0459); the twins with the fans (*0481); "do not cut off your arms" (*0488–*0491); Vidura wiser than Kṛṣṇa (*0495); the thirteen-year prophecy and the vow never to speak harshly (App. I No. 30).
- **Notes from the screenplay (22 Dec):**
  - Seven scenes, 5:00. 21 spoken lines, 92 pādas checked. Two [BRIDGE]s: Dhṛtarāṣṭra's face on "blind" (2.49.24); the daughters-in-law's faces (2.52.32).
  - The narrator names the laughers (2.43.7–8, spoken as V.O.). Draupadī is seen laughing only inside Duryodhana's own telling (2.46.30), in his memory's colour grade. "Kṛṣṇa" in 2.46.30 may be Arjuna, and Vāsudeva had left (2.42.58–60): no face is shown on that word.
  - The CE tells the plot twice: 2.43–2.45, then again in full after Janamejaya asks (2.46–2.51). The film keeps both, so the father wavers twice and the hall is ordered twice (2.45.46; 2.51.17). Janamejaya's question (2.46.1–5) is OTT only.
  - Śakuni says Yudhiṣṭhira cannot turn back if challenged (2.44.18) before Yudhiṣṭhira says it as his vow (2.52.16): the plan rests on the vow.
  - Ekalavya is seen only as a hand without its thumb, setting down sandals (2.49.8; 1.123.35). Sātyaki is seen from behind.
  - The invitation is by day in the palace, with no Draupadī or Bhīma watching; she leads the women the next day (2.52.17).
  - Looks: new `EKL_B`; new extra `X_KURU_BRIDE`; `DHD_A`, `GAN_B`, `KRP_A` now also in P1C06. `LOC_DYUTA_SABHA` described from the CE (2.51.17–19). Cues `MUS_P1C06_I` 0:35, `MUS_P1C06_J` 3:47, `MUS_P1C06_K` 0:38.
  - Production `P1C06` S45–S47 (6:15) become S45–S51 (5:00); the chapter shrinks by 1:15 and P1C07 moves back by 1:15. The old lines were paraphrase; the trailer's Śakuni line is now 2.51.3 (S50 L02), and its pool shots point to the new S45.
- **Screenplay:** `../03_Screenplays/1A/A31_Maya_Sabha_ka_Bhram.md` (v1, 22 Dec).

**A32 · The game (2:43–2:50)**
- **HOOK@163:** "My uncle plays for me" (2.53.15). Yudhiṣṭhira objects, but lets it go on.
- **Stakes one to ten,** each answered by "Won!" (SA-06-02). Cut it like a drum.
- **HOOK@165:** Vidura: "Let Śakuni go back where he came from" (SA-06-03).
- **Wealth, cattle, kingdom** (SA-06-04).
- **HOOK@167:** Nakula, Sahadeva, Arjuna, Bhīma, himself (2.58.11–27). Śakuni: "This was the worst thing you did, to lose yourself" (2.58.29).
- **TURN@169:**
  - "Stake Kṛṣṇā and win yourself back" (2.58.31);
  - **Yudhiṣṭhira describes her with love as he stakes her** (2.58.32–37);
  - "Won." Vidura holds his head; Dhṛtarāṣṭra keeps asking "what's won?" (2.58.40–41).
- **Not CE:** the Pāṇḍavas greeting the kings (*0501); "the armed beat the unarmed" (*0502–*0504); more "won" lines (*0505–*0510); Citraratha beaten in battle (*0511); the stars of Vidura's and Duryodhana's speeches (*0514–*0522); more numbers (*0523–*0524); the clothes "all but the weapons" (*0525); "endowed with every virtue" (*0526); Bāhlika, Somadatta and Saṃjaya named (*0527).
- **Notes from the screenplay (22 Dec):**
  - Seven scenes, 7:00. 39 spoken lines, 135 pādas checked. [BRIDGE]s: the brothers' faces as each is staked (2.54.22; 2.58.11–24).
  - The narrator's refrain, fourteen times, says Śakuni cheats: "determined, resorting to deceit" (2.54.7 and on). The film speaks it once, as V.O.
  - Yudhiṣṭhira calls dice "deceit, sinful" before he plays (2.53.2), and calls the proxy "unequal" but lets it go on (2.53.16).
  - Vidura speaks in the middle of the game, after the ten stakes and before the kingdom (2.55–2.57). His "cried like a jackal at birth" (2.55.2) is spoken only, as his claim: the Ādi CE has the jackals howl at Dhṛtarāṣṭra's question (1.107.28). His "give up one for the family" (2.55.10) is the verse he said at the birth (1.107.32).
  - 2.56.6 is a hard verse; its sense is uncertain. It stays in ACTION, marked so.
  - Draupadī is not in the hall. While Yudhiṣṭhira describes her (2.58.32–37), she is seen only in his memory's grade [DESIGN].
  - Karṇa exults with Duḥśāsana; the other members of the hall weep (2.58.42). There is no Duryodhana leaping up and no loud laugh.
  - Looks: new extra `X_GAMBLER` (2.52.37). Cue `MUS_P1C07_A` now 7:00.
  - Production `P1C07` S01 (3:45) becomes S01–S07 (7:00); old S02–S12 become S08–S18; the chapter grows by 3:15 (≈170:55 – 202:55). The old lines were paraphrase. The trailer's dice, "जितम्", "…स्वयं", "your beloved queen", "such a Pāñcālī", "what is won?" and the last "जितम्!" now point to the new S01–S07, with words taken from the CE lines.
- **Screenplay:** `../03_Screenplays/1A/A32_Pehla_Dyuta.md` (v1, 22 Dec).

**A33 · Draupadī in the hall (2:50–3:00)**
- **HOOK@170:** "Bring Draupadī to sweep the house" (2.59). Vidura: "staked by a king who was no longer his own master" (2.59.4).
- **HOOK@171:** "Go to the hall and ask the gambler: whom did you lose first — yourself or me?" (2.60.7).
- **HOOK@172 · Dragged by the hair** (2.60.20–29): "I am in my period; I have one garment." Karṇa laughs aloud (2.60.38).
  - **[BRIDGE] needed:** a CE knot. 2.60.15 brings her to the hall after a message, but 2.60.16–24 has her dragged there. Proposed staging: 2.60.15 is her state as she arrives, dragged. Mark it [BRIDGE].
- **HOOK@173:** Bhīṣma: "Because dharma is subtle I cannot answer your question properly" (2.60.40). This is the payoff of the film's spine.
- **HOOK@174:** Bhīma: "Sahadeva, bring fire" (2.61.4–6). Arjuna holds him (2.61.7–9).
- **HOOK@175:** Vikarṇa: "I hold her not won" (2.61.11–24). Karṇa: "a bandhakī… Duḥśāsana, bring the clothes of the Pāṇḍavas, and of Draupadī too" (2.61.35–38). The Pāṇḍavas throw off their upper garments (2.61.39).
- **SET@177 (10) · The garment:** as it is pulled, another of the same kind appears, many times (2.61.40–41).
  - **The CE names no agent and no prayer.** Keep the image; leave the cause unshown. There is no Kṛṣṇa, no prayer, and no 108 (*0542–*0553).
- **TURN@178:** Bhīma's blood vow (2.61.43–46). Duḥśāsana sits down, tired and ashamed (2.61.48).
- **Vidura's appeal** (SA-06-17; Prahlāda is a 20-second mirror).
- **"Take the slave home"** (2.61.81).
- Draupadī: "wife of the Pāṇḍavas, sister of Pārṣata (Dhṛṣṭadyumna), friend of Vāsudeva" (2.62.10). Bhīṣma: "As a strong man sees dharma, so it is called dharma" (2.62.15); "Yudhiṣṭhira is the authority" (2.62.21).
- **Not CE:** "knowing the king's intent" (*0528); *0529–*0530; the members looking down (*0531); condemning Duryodhana in their hearts (*0532); **what Yudhiṣṭhira's messenger said** (*0533); the Pāṇḍavas "bound by truth" (*0534); **"Govinda, dweller in Dvārakā"** (*0535, *0542); "won or not won?" added (*0536, *0539); *0537–*0538; **"that is no assembly where there are no elders"** (*0540); *0541; **her prayer, Kṛṣṇa leaving his bed, Dharma covering her** (*0543–*0550); "by his grace" (*0551); **"108"** (*0552); **garments of many colours** (*0553); the hall praising her, "fie, fie" (*0554–*0555); *0556–*0559; **"wait, Duḥśāsana"** (*0560); *0561–*0566.
- **Notes from the screenplay (22 Dec):**
  - Ten scenes, 10:00. 46 spoken lines, 185 pādas checked. [BRIDGE]: 2.60.15 heard at her entry (the knot below). [DESIGN]: Prahlāda's tale as a 20-second shadow play (`STY_INLAY`), as with Jarā in A28.
  - Vidura answers her question before she asks it: "staked by a king who was no longer his own master" (2.59.4).
  - "Dharma is subtle" is first Draupadī's word (2.60.31), then Bhīṣma's (2.60.40).
  - The hair Duḥśāsana drags is the hair sprinkled at the Rājasūya's final bath (2.60.23): a one-bar insert; the bath itself is in A30 (2.42.35).
  - Draupadī calls on no one. "Cry out to Kṛṣṇa, Jiṣṇu, Hari and Nara" is Duḥśāsana's taunt (2.60.26). She names Kṛṣṇa only as "friend of Vāsudeva" (2.62.10).
  - Karṇa's "bandhakī" (2.61.35) is the word Bhīma used of gamblers' women a moment before (2.61.1).
  - The garment: no music, only the cloth; no light, no face (2.61.41). Ganguli's text has the prayer and Dharma (Vulgate stars); the CE does not.
  - The old production's crowd line "आश्चर्य!" and Draupadī's "कहो — सब सच" were not CE; they are gone.
  - Yudhiṣṭhira does not answer in 2.62. The kings look at him (2.62.29–30); the camera holds on his silence [DESIGN].
  - Production `P1C07` S08–S12 (11:30) become S08–S17 (10:00); old S13–S18 become S18–S23; the chapter shrinks by 1:30 (≈170:55 – 201:25). The trailer's question, Yudhiṣṭhira's stillness, the garment shots and Bhīma's vow now point to the new scenes, with words cut from the CE lines.
- **Screenplay:** `../03_Screenplays/1A/A33_Draupadi_Sabha_Mein.md` (v1, 22 Dec).

**A34 · The thigh; the boons (3:00–3:05)**
- **HOOK@180:** Karṇa: "three own nothing: a slave, a student, and a woman not her own mistress" (2.63.1); "choose another husband quickly, one through whom gambling will not bring you slavery" (2.63.3). Bhīma, to Yudhiṣṭhira: "if you had not played with her, would enemies hold me back today?" (2.63.7).
- **SET@181 (10):** Duryodhana bares his left thigh (2.63.10–12). Bhīma: "May I not reach my fathers' world if I do not break that thigh with my mace in battle" (2.63.14). Flames from every opening of his body (2.63.15).
  - There is no crown trampled and no vows of the other brothers here. Those are *0568 and App. 38; the four vows come at the exit (A35).
- **HOOK@182:** Vidura: "wealth won in a dream" (2.63.19). Arjuna: "Whose master is a man who has lost himself?" (2.63.21). **The jackal howls in the fire-chamber** (2.63.22).
- **QUIET@183:** the boons. Draupadī asks for Yudhiṣṭhira "so that my son Prativindhya is not called a slave's son", then the four, and refuses a third (2.63.27–36). Her dignity is the breath.
  - This is a designed false relief: 2–3 minutes before the second blow.
- **HOOK@184:** Karṇa: "Draupadī became the boat for the drowning Pāṇḍavas" (2.64.1–3). Smoke from Bhīma's ears; Yudhiṣṭhira: "Not so; sit still" (2.64.10–16). Dhṛtarāṣṭra gives it all back (SA-07-07).
- **Not CE:** "three in this hall are wealthy" (*0567); **Bhīma trampling the crown** (*0568); the king's "so be it" to each boon (*0569–*0572); the three lights as battle virtues (*0573); Bhīma asking leave (*0574); *0575–*0576; **App. I No. 38** (S manuscripts, after 2.63.21): the thighs shown again and again, Draupadī's curse, the four vows in the hall, the flower shower, Arjuna: "I will kill them all today".
- **Notes from the screenplay (22 Dec):**
  - Seven scenes, 5:00. 22 spoken lines, 85 pādas checked. No [BRIDGE]. [DESIGN]: the fire-chamber as a room of Dhṛtarāṣṭra's palace; the chariots leaving by the gate.
  - Bhīma's anger is at Yudhiṣṭhira, not at Karṇa: "this is truly the slave's dharma" (2.63.7).
  - Duryodhana only shows his thigh (2.63.12); the old production's thigh-slap sound is gone.
  - "Svasti, svasti" is Bhīṣma's, Droṇa's and Kṛpa's (2.63.23), now a spoken CE line, not a crowd cry.
  - Draupadī's first boon is for her son: "so that children do not call Prativindhya a slave's son" (2.63.29).
  - Karṇa's "boat" (2.64.3) is the image of the Ādi's table of contents (1.2.102).
  - "The Pārtha" who soothes Bhīma (2.64.13) is staged as Arjuna, as Ganguli reads it.
  - Dhṛtarāṣṭra admits he let the game happen "to see our friends and my sons' strength" (2.65.12); he sends them to "Khāṇḍavaprastha" (2.65.15), and they leave for Indraprastha (2.65.17).
  - Production `P1C07` S18–S19 (4:30) become S18–S24 (5:00); old S20–S23 become S25–S28; the chapter grows by 0:30 (≈170:55 – 201:55). The trailer uses none of these scenes.
- **Screenplay:** `../03_Screenplays/1A/A34_Jaangh_Aur_Vardaan.md` (v1, 22 Dec).

**A35 · The second game; the four vows (3:05–3:10)**
- **TURN@185:** "The old man threw away what we won." The new stake (2.66.17–20). Everyone says "no more dice" (2.66.25–26). Gāndhārī: "he howled like a jackal" (2.66.28–35). Dhṛtarāṣṭra: "If the family ends, it ends."
- **HOOK@186:** the usher on the road (2.67.3–4). One throw: "Won" (2.67.21).
- **HOOK@187:** deerskins. "Seedless sesame." "Cow! cow!" (2.68.19). Bhīma, half turned back: "This is not the end of it" (2.68.24).
- **SET@189 · The four vows,** at the exit, not in the hall (2.68.26–46):
  - Bhīma: mace, foot on the head, Duḥśāsana's blood;
  - Arjuna: "Himavat may move… my word will not";
  - Sahadeva: "These dice are arrows you chose";
  - Nakula.
- **Farewells** (SA-07-12, SA-07-13):
  - Kuntī stays with Vidura;
  - Kuntī to Draupadī: "The Kurus are lucky you did not burn them" (2.70.6);
  - Draupadī leaves in a single blood-stained garment, hair loose (2.70.9).
- **Not CE:** "they left with weapons and chariots" (*0577); "Arjuna will destroy us" (*0578); **Kārtavīrya and Paraśurāma; "I see the Pārtha everywhere"** (App. I No. 39); *0579–*0582; **Rāma and the golden deer** (*0583); *0585; **Kali entering Yudhiṣṭhira** (App. I No. 40); *0587–*0590; **Nakula's vow on Ulūka** (*0591); *0592–*0597; citizens on the rooftops (App. I No. 41); **Kuntī's "Kṛṣṇa, dweller in Dvārakā"** (App. I No. 42); *0598–*0601; the Rāma/Ayodhyā comparison (App. I No. 43).
- **Notes from the screenplay (22 Dec):**
  - Seven scenes, 5:00. 26 spoken lines, 94 pādas checked. No [BRIDGE]. [DESIGN]: 2.66 in the emptying hall (the CE names no place); the chariots stopped on the road.
  - The new stake is Duryodhana's (2.66.17–23); Śakuni repeats it in the hall and adds "with Kṛṣṇā" (2.67.11).
  - Every elder says "no dice; let there be peace" (2.66.26), now a spoken CE line.
  - Gāndhārī remembers the baby howling "like a jackal" (2.66.30); in the Ādi CE it is the jackals that cry, at Dhṛtarāṣṭra's question (1.107.28).
  - The CE gives no time of day: the old "night road" and "dead of night" are gone.
  - The vows are spoken "while going out" (2.68.25), at the door. Bhīma will "stand with his foot on" the head (2.68.28), not crush it. SET@189 lands on Arjuna's "Himavat would move" (2.68.35).
  - Draupadī goes out as she was dragged in: one garment, blood-stained, hair loose (2.70.9); DRP_C, not the forest look.
  - Production `P1C07` S25–S26 (4:15) and the first shot of old S27 (Kuntī at Vidura's door) become S25–S31 (5:00); old S27–S28 become S32–S33; the chapter grows by 0:37 (≈170:55 – 202:32).
- **Screenplay:** `../03_Screenplays/1A/A35_Phir_Se_Dyuta.md` (v1, 22 Dec).

**A36 · The walk-out; Nārada (3:10–3:15)**
- **SET@190 · How they walked out,** in Vidura's words over the images (2.71.1–24):
  - Yudhiṣṭhira covers his face: "I would not burn the people" (2.71.11);
  - Bhīma spreads his arms (2.71.13);
  - Arjuna scatters sand, as he will loose his shafts (2.71.15);
  - Sahadeva smears his face; Nakula is covered with dust (2.71.16–17);
  - Draupadī, in her one blood-stained garment: "in the fourteenth year their women…" (2.71.18–20);
  - Dhaumya sings the sāmans of Yama (2.71.21–22); the citizens: "our masters are going!" (2.71.23);
  - omens: lightning from a clear sky, Rāhu, the meteor (2.71.25–28).
- **SET@192 (10):** Nārada, standing in the hall: "In the fourteenth year from now the Kauravas will perish here, by Duryodhana's fault and the strength of Bhīma and Arjuna" (2.71.29–31). He rises into the sky.
- **HOOK@193:** Droṇa: "he was born to kill me" (2.71.42); "your joy is like the shade of a palm in winter" (2.71.43–44). The king: "bring them back; or let them go honoured" (2.71.46–47).
- **QUIET@194:** Dhṛtarāṣṭra and Saṃjaya. Saṃjaya: "why do you grieve?" (2.72.3). Dhṛtarāṣṭra: "Time does not raise a stick" (2.72.11).
  - **In his memory:** the women's cry; the omens; Bhīṣma, Droṇa and Kṛpa set out (2.72.19–24); Vidura: "this is your end" (2.72.27).
- **END@195:** Dhṛtarāṣṭra: "I did not take them, wishing my son's good" (2.72.36). Black. Mid-credit sting (optional, [DESIGN], for the trailer too): A34's shot of Duryodhana's bared thigh, under Bhīma's vow (2.63.11–14).
- **Not CE:** *0602–*0604 (the king "as if afraid"; Dhaumya's "nothing left"; "shame on the Kuru elders"); *0605–*0606 (a narrator's link before Nārada); *0607–*0610; *0611–*0619; the colophons *0620–*0630; **App. I No. 44** (the citizens like cows without calves; Hāstinapura like Ayodhyā). Old production: "pre-dawn"; Draupadī in the forest look; her words as "a curse"; the meteor "on the left"; **"the empty hall at night", the lamp going out, the far conch "across thirteen years"**.
- **Notes from the screenplay (22 Dec):**
  - Four scenes, 5:00. 23 spoken lines, 98 pādas checked. No [BRIDGE]. [DESIGN]: Vidura tells the king in the emptying hall, cut against the walk-out in the streets; 2.72 in the king's rooms, "later" (the CE gives no place or time); the memory images; the title card.
  - 2.72.8–36 is Dhṛtarāṣṭra speaking, not Saṃjaya (card SA-07-17 fixed).
  - Draupadī leaves in her hall look (DRP_C: one garment, blood-stained, 2.71.18); DRP_D starts in 1B.
  - Droṇa's speech (2.71.32–47) was missing from the old production; it now carries HOOK@193.
  - Dhaumya's chant is wordless: the only Sanskrit spoken in 1A is 1.94.88ab and "जितम्!".
  - Production `P1C07` S32–S33 (4:37) become S32–S35 (5:00); the chapter grows by 0:23 (≈170:55 – 202:55).
- **Screenplay:** `../03_Screenplays/1A/A36_Ve_Kaise_Gaye.md` (v1, 22 Dec).

## 5. Character introduction plan

Each name card appears the first time the character is seen as an adult or on a speaking entrance. The marker is a CE detail that makes the face easy to find again.

| Character | First on screen | Introducing deed | Name card | CE marker |
|---|---|---|---|---|
| Vyāsa (old) | A01 · AD-09-01 | Comes to the snake sacrifice | व्यास · कृष्ण द्वैपायन | Tawny matted hair, blazing eyes (1.100.4–6) |
| Gaṅgā | A02 · AD-12-01 | The wind lifts her garment | गंगा | Moon-white garment (1.91.4) |
| Śaṃtanu | A02 · AD-12-04 | Meets her on the bank | शांतनु · हस्तिनापुर नरेश | The hunter on the river bank (AD-12-04) |
| Bhīṣma (Devavrata) | A03 · AD-12-08 | The arrow dam | देवव्रत · गांगेय | The arrows across the river; later the flowers of the vow |
| Satyavatī | A04 · AD-12-09 | The fragrance on the Yamunā | सत्यवती | The fragrance (1.94.41) |
| Śālva | A05 · AD-12-13 | Strikes Bhīṣma from behind | शाल्व · सौभ का राजा | "Lord of Saubha" (1.96.48); the man Ambā chose |
| Ambā | A05 · AD-12-14 | Speaks before the brāhmaṇas | अम्बा · काशी की राजकुमारी | Her own words (1.96.47–49) |
| Dhṛtarāṣṭra, Pāṇḍu, Vidura | A06 · AD-12-19 | The three births | (as adults, in A07) | Blind; pale; the slave-girl's son |
| Gāndhārī | A07 · AD-13-03 | Binds her own eyes | गांधारी | The folded cloth, always on (1.103.13) |
| Śakuni | A07 · AD-13-03 | Brings his sister | शकुनि · गांधार | Later: "the dice are my arrows" (2.51.3) |
| Kuntī (Pṛthā) | A07 · AD-13-04 | Calls the Sun | पृथा · कुंती | The mantra |
| Mādrī | A07 · AD-13-06 | Bought for Pāṇḍu | माद्री · मद्र | — |
| Karṇa | A07 baby; A12 · AD-15-13 youth; **A13 · AD-15-22 entrance** | The arm-slap at the gate | कर्ण · राधेय | Innate armour and earrings; tall like a golden palm (1.126.2–5); looks at the Sun (1.127.8) |
| Yudhiṣṭhira, Bhīma, Arjuna, the twins | A08 births; A10 boys | — | (adult name cards in A13, at the arena entry by age, 1.124.22) | Bhīma: the shattered rock. Arjuna: the bird's head. Yudhiṣṭhira: "the lotus-eyed one" (1.180.21) |
| Duryodhana | A08 · AD-13-08 (the pot) | The jackals at his father's question | दुर्योधन | The mace, from the arena on |
| Droṇa | A11 · AD-15-07 | The ball in the well | द्रोण · भारद्वाज | All in white, with his son (1.124.17–18) |
| Aśvatthāman, Kṛpa | A11 | — | अश्वत्थामा · कृप | — |
| Drupada | A11 young; A14 king | The insult; then captured | द्रुपद · पांचाल | — |
| Ekalavya | A12 · AD-15-15 | Seven arrows in the dog's mouth | एकलव्य · निषाद | Black deerskin, dirt-smeared (1.123.15–19) |
| Purocana | A15 · AD-16-07 | Takes the brief, by the right hand (1.132.2) | पुरोचन | The cart yoked with asses (1.132.7, 18) |
| Vidura's digger | A16 · AD-16-10 | "I am sent by Vidura" (1.135.2) | खनक · विदुर का मित्र | Earth-caked hands; the token: "mleccha speech… 'So be it'" (1.135.6) |
| The Niṣāda woman and her five sons | A16 · AD-16-11 | Come to the feast by chance, "driven by time" (1.136.7) | — (no name card: the CE gives no name) | — |
| Hiḍimba, Hiḍimbā, Ghaṭotkaca | A17 · AD-16-16, AD-16-20 | Hiḍimba yawning on the *śāla* tree (1.139.3); Hiḍimbā "like a shy creeper" (1.139.18); Ghaṭotkaca taking his parents' feet (1.143.33) | हिडिम्ब / हिडिम्बा / घटोत्कच | Hiḍimba: tawny-eyed, then red-eyed (1.139.2; 1.140.2). Hiḍimbā: the finest human form (1.139.17; 1.140.13–14). Ghaṭotkaca: bald, spike-eared, a great archer (1.143.28–33) |
| The brāhmaṇa of Ekacakrā, his wife, daughter and small son; Baka | A18 · AD-16-22, AD-16-23, AD-16-26 | The boy's blade of grass (1.147.22); Bhīma eating while Baka beats his back (1.151.10–11) | बक (the town: एकचक्रा) | The family: the father's face twisted with grief (1.145.19). Baka: huge, as if splitting the earth, a three-furrowed brow (1.151.4); like a mountain peak (1.152.9) |
| The guest brāhmaṇa; Drupada's queen Pṛṣatī; Yāja and Upayāja | A19 · AD-17-01, AD-17-02, AD-17-03 | The guest's "the five sons of Pāṇḍu… bound him" to the five (1.154.22); Upayāja's "Not I" (1.155.13); the queen's "wait, Yāja" (1.155.35) | याज / उपयाज (no name card for the guest: the CE gives no name) | The guest: of strict vows (1.153.3). Yāja and Upayāja: calm brahmarṣis of the Kāśyapa line (1.155.7). The queen: her mouth anointed, bearing holy scents (1.155.35) |
| Draupadī, Dhṛṣṭadyumna | A19 · AD-17-04/05 | Rise from the fire and the altar | कृष्णा · याज्ञसेनी / धृष्टद्युम्न | Dark, lotus-eyed; blue curling hair; blue-lotus fragrance for a krośa (1.155.42–43) / flame-coloured, with a diadem, the finest armour, sword, arrows and bow (1.155.38) |
| Aṅgāraparṇa (Citraratha), Kumbhīnasī | A20 · AD-17-08 | In the water with women, twanging his bow at the torch (1.158.4–6); she runs to Yudhiṣṭhira for refuge (1.158.31) | अंगारपर्ण · चित्ररथ / कुम्भीनसी | Proud and jealous, Kubera's friend (1.158.12); garlanded hair (1.158.30); "I was Citraratha, now Dagdharatha" (1.158.37) |
| Dhaumya | A20 · AD-17-15 | Becomes the priest | धौम्य | Later: the kuśa and the sāmans of Yama (2.71.7) |
| Kṛṣṇa, Balarāma | A21 · AD-17-23 | Recognises Arjuna in disguise | वासुदेव कृष्ण / बलराम | Later: the discus and Kaumodakī (1.216.21–25). Balarāma: garlanded, in blue (AD-19-13) |
| Śalya | A21 · AD-17-24 | Thrown by Bhīma | शल्य · मद्रराज | — |
| Nārada | A23 · AD-18-14 | The warning and the rule | नारद | The black deerskin he shakes (SA-04-07) |
| Ulūpī, Citrāṅgadā, Subhadrā | A24 | — | उलूपी / चित्रांगदा / सुभद्रा | Subhadrā: red silk, as a cowherd woman (1.213.17) |
| Agni, Varuṇa, Indra, Maya | A26 | — | अग्नि / वरुण / इंद्र / मय | Agni as a brāhmaṇa; Maya fleeing Takṣaka's house |
| Jarāsaṃdha | A28 · SA-02-07 | Rises to honour snātakas at midnight | जरासंध · मगध | The bull-hide drums of Girivraja |
| Śiśupāla | A29 (warm host); A30 | Walks out | शिशुपाल · चेदि | — |
| Duḥśāsana, Vikarṇa | A33 | Drags her / answers her | दुःशासन / विकर्ण | — |
| Saṃjaya | A36 · SA-07-17 | Speaks to the king | संजय | — |

Rules:
- Name cards appear in Devanagari, with one CE epithet and nothing else.
- A character seen only once (MENTION) gets a caption, not a card.

## 6. Told tales: mirrors in the film, full stories in the series

In the film, a told tale appears only at the moment the CE tells it, for 15–40 seconds, in the inlay style (`STY_INLAY`). In the series it is told whole.

| Mirror in the film | Where | Length |
|---|---|---|
| Māṇḍavya on the stake (Vidura's origin) | A06 | 30 s |
| Kṛpa and Kṛpī, born in the reeds | A11 | 15 s |
| The five Indras | A22 | 20 s |
| Sunda and Upasunda (Nārada's warning) | A23 | 40 s |
| Jarāsaṃdha's two halves | A28 | 30 s |
| Śiśupāla's hundred offences | A30 | 30 s |
| Prahlāda and Sudhanvan (Vidura's appeal) | A33 | 20 s |

### Series table (checked by the script)

These cards are not in the theatrical cut, or appear there only as a mirror.

| Ep | Episode | Cards |
|---|---|---|
| S01 | The frame: Sauti at Naimiṣa; what the Bhārata holds | AD-01-01..AD-01-07, AD-02-01..AD-02-04, AD-04-01 |
| S02 | Pauṣya: the three pupils; Uttaṅka and the earrings | AD-03-01..AD-03-11 |
| S03 | Pauloma: Pulomā, Cyavana, Ruru and Pramadvarā | AD-04-02..AD-04-05 |
| S04 | Kadrū and Vinatā; the churning of the ocean | AD-05-01..AD-05-04, AD-06-01, AD-06-02 |
| S05 | Garuḍa and the amṛta | AD-06-03..AD-06-09, AD-07-01 |
| S06 | Parikṣit and Takṣaka; Jaratkāru; Āstīka | AD-07-02..AD-07-08, AD-08-01 |
| S07 | The snake sacrifice; the births and portions | AD-08-02..AD-08-07, AD-09-02, AD-09-04, AD-09-05, AD-09-07..AD-09-10 |
| S08 | Śakuntalā | AD-10-01..AD-10-08 |
| S09 | Kaca, Devayānī, Śarmiṣṭhā, Yayāti | AD-11-01..AD-11-14 |
| S10 | Bhīṣma's precedents; Aṇī-Māṇḍavya | AD-12-17, AD-13-01 |
| S11 | Vyuṣitāśva and Bhadrā; Kṛpa and Kṛpī | AD-14-03, AD-15-06 |
| S12 | The Gandharva's tales: Tapatī, Vasiṣṭha and Viśvāmitra, Kalmāṣapāda, Parāśara and Aurva | AD-17-11..AD-17-14 |
| S13 | The five Indras; Sunda and Upasunda | AD-17-34, AD-18-15 |
| S14 | Vargā and the five crocodiles; the Śārṅgaka birds | AD-19-06, AD-21-15..AD-21-18 |
| S15 | Sabhā tales: the halls of the gods; Jarāsaṃdha's birth; Śiśupāla's birth; Prahlāda and Sudhanvan | SA-01-06, SA-02-05, SA-04-09, SA-06-17 |

### Deferred table (checked by the script)

| No. | Cards | Staged in | Why |
|---|---|---|---|
| D01 | AD-13-05 | 1B, sequence B22 (VA-32-08) | The CE tells the armour gift twice. The Ādi summary differs from the full Āraṇyaka scene, so stage it once, from the Āraṇyaka, and cite both |

## 7. CE knots: decisions to lock before the screenplay

| Where | The knot | Proposed staging |
|---|---|---|
| A05 · AD-12-14 | Ambā: "this was my father's wish too" (1.96.48); in the Udyoga, Śālva chose her "in secret, unknown to my father" (5.171.6) | 1A follows the Ādi. Decide when Ambā's story is written for Part 2 |
| A07 · AD-13-04 | Who names the boy Vasuṣeṇa: the couple (1.104.15) or the twice-born (3.293.12) (added 20 Dec) | A07's narration says only "he was named". Decide in 1B when VA-32-07 is written |
| A09 · AD-14-13 | Mādrī burns at Śataśṛṅga (1.116.31), yet "two bodies" come home (1.117) | **Staged 20 Dec (A09):** no urn, because 1.118.18–20 washes and dresses the body. A cut on the flame as she climbs [BRIDGE]; two covered bodies on the road (1.117.6, 30); the rites at the Gaṅgā (1.118). The film explains nothing; the knot goes in the QR video. The Captain can still choose another staging |
| A16 · AD-16-11 | The decoy family is deliberate, and the CE does not comment | Play it straight; add no motive and no apology |
| A19 · AD-17-05 | One pāda of Dhṛṣṭadyumna's naming, *dharmād dyutsaṁbhavād api* (1.155.49b), has no clear sense (added 22 Dec) | **Staged 22 Dec (A19):** not spoken; the line is "धृष्ट होने से, अति-साहसी होने से… यह धृष्टद्युम्न हो" |
| A21 · AD-17-19 | Virāṭa comes "with his two sons, Śaṅkha and Uttara" (1.177.8); in the Virāṭa Parva Uttara is a youth (4.34), many years later (added 22 Dec) | **Staged 22 Dec (A21):** Dhṛṣṭadyumna says "Virāṭa" only; the sons stay in the OTT version. Decide when 1B's Matsya court is cast |
| A20 · AD-17-07 | Kuntī takes leave and sets out (1.156.11) before Vyāsa comes "while they live in disguise" (1.157.1); then "they set out north as directed" (1.158.1). The CE does not say where Vyāsa came (added 22 Dec) | **Staged 22 Dec (A20):** the CE order, with Vyāsa at a halt on the road [DESIGN]. Ganguli and *1710–*1711 put him in the house |
| A33 · SA-06-10 | Brought after a message (2.60.15), yet dragged (2.60.16–24) | **Staged 22 Dec (A33):** the messenger is sent (2.60.14), unheard; 2.60.15 is spoken as V.O. when she is dragged in and stands before Dhṛtarāṣṭra [BRIDGE]. No event is added. The Captain can still choose another staging |
| A33 · SA-06-15 | The garment multiplies with no named agent | **Staged 22 Dec (A33):** the image only: the cloth comes away, another of the same kind is on her, again and again; no music, no light, no face, no prayer |
| A31 · SA-05-05 | Draupadī laughs only in Duryodhana's later claim (2.46.30) | **Staged 22 Dec (A31):** as his memory, in his colour grade, on his word "द्रौपदी"; no face on "कृष्ण" |
| A25 · AD-20-06 | The names of Draupadī's sons differ inside the CE | Use 1.213.71–82 for the captions in 1A; note the variant |

## 8. Deliberately not shown (for the QR verification video)

| Popular version | What the CE says | Card |
|---|---|---|
| Gaṇeśa writes the Bhārata | The frame is Vyāsa's Bhārata, told in the breaks of the snake sacrifice | AD-08-08 |
| Gaṅgā strangles the babies | She drowns them | AD-12-05 |
| The long "as long as I breathe" vow | The short CE vow | AD-12-11 |
| The kings mock Bhīṣma at Kāśi as an old, false-vowed brahmacārin | Star *0998. Bhīṣma chooses the girls and speaks first | AD-12-13 |
| Bhīṣma kills Śālva's horses with the "Aindra" weapon; "king Salya" | The Vāruṇa weapon (1.96.37); Śālva of Saubha. Both slips are Ganguli's | AD-12-13 |
| Bhīma in Nāgaloka drinking nectar | Tied, thrown, he breaks free by his own strength | AD-15-03 |
| Aśvatthāman's flour milk | Droṇa's grievance is the broken friendship | AD-15-09 |
| Arjuna sees the bird's eye | He sees its head | AD-15-17 |
| A boatman takes them over the Gaṅgā | Bhīma carries them; they swim | AD-16-12, AD-16-14 |
| Draupadī born with copper nails, fine brows, full breasts | Star *1697. The CE: dark, lotus-eyed, blue curling hair, the blue-lotus scent for a krośa (1.155.42–43) | AD-17-05 |
| Danger "for the Kauravas" from Draupadī | The CE: a great fear for the kṣatriyas (1.155.45); "Kauravas" is Ganguli's | AD-17-05 |
| The gandharva says the Pāṇḍavas had "no wives, no āśrama" | The CE: no fires, no oblations, no brāhmaṇa before them (1.159.2); Ganguli's reading | AD-17-10 |
| A fish and its reflection in water; a turning device | A hard bow, an aerial device with an opening, a golden target (1.176.9–10, 34) | AD-17-17 |
| Karṇa strings the bow; "I will not marry a sūta" | Star *1827. In the CE Karṇa, like Śalya, cannot bend it (1.179.4); his moment is the duel | AD-17-20, AD-17-24 |
| "Mother, we have brought alms"; Kuntī kneading, her back turned | Star *1887. The CE: "Alms!"; Kuntī inside, not looking (1.182.1–2) | AD-17-26 |
| "The eldest as father-in-law, the younger as brother-in-law" | Star *1929. The CE: one brother each day, and "a virgin again each day" (1.190.13–14) | AD-17-35 |
| Khāṇḍavaprastha a "barren plain", an "unreclaimed desert" | Ganguli. The CE: "that terrible forest" (1.199.26) | AD-18-12 |
| Viśvakarman builds Indraprastha; Indra names it | Stars *1987–*1989; App. I Nos. 109–110. The Pāṇḍavas, Kṛṣṇa at their head, measure it with Dvaipāyana (1.199.27–28) | AD-18-13 |
| A year with each husband | No rotation; only the twelve-year rule | AD-18-16 |
| Subhadrā drives the chariot | App. I Nos. 114–115 (not *2056, which is only an army escort). The CE: Arjuna lifts her onto the chariot by force and goes (1.212.7–8) | AD-19-11 |
| Ulūpī bears Irāvat here; her boon of invincibility in water | Stars *2025, *2029. The CE: one night; at sunrise he leaves (1.206.34) | AD-19-03 |
| Kuntī smells Subhadrā's head and blesses her | Star *2070 (Ganguli). The CE: Subhadrā bows to Pṛthā; Kuntī is very pleased (1.213.18, 21) | AD-20-03 |
| Hanumān on the Khāṇḍava banner; "Sudarśana" at Khāṇḍava; Kṛṣṇa as charioteer | An unnamed monkey; the discus is not named; two chariots | AD-21-03, AD-21-06 |
| The reason for Agni's hunger (Śvetaki, Durvāsā, twelve years of ghee) | App. I No. 118 (Ganguli tells it in full); Nos. 120–121. The CE: "know me as Pāvaka"; no reason (1.215.5–11) | AD-21-01 |
| Indra: "when Mādhava is pleased" | Ganguli (CCXXXVI). The CE: "when Mahādeva is pleased" (*mahādevo*, 1.225.10) | AD-21-19 |
| Pāṇḍu sends his message from Indra's world | Old production. The CE: Nārada met him in the world of the fathers (*pitr̥loka*, 2.11.50) | SA-01-07 |
| Kṛṣṇa fought Jarāsaṃdha eighteen times | *0158. The CE: "we could not destroy his army in three hundred years" (2.13.35) | SA-02-02 |
| Khāṇḍava burns fifteen days | Six days | AD-21-19 |
| Jarāsaṃdha torn into two halves | His back is broken | SA-02-10 |
| Kṛṣṇa splits a twig or blade of grass as a sign to Bhīma | *0252–*0253; App. I No. 8. The CE: his words, "as if to rouse him" (2.21.19–21) | SA-02-09 |
| The fight lasts fifteen days | *0249–*0250. The CE: from the first of Kārttika to the night of the fourteenth (2.21.17–18) | SA-02-09 |
| The three break Girivraja's drums | *0207–*0208. The CE: the drums sound; they break the Caitya peak (2.19.15–19) | SA-02-07 |
| Vyāsa assigns the four quarters | App. I No. 11. The CE: Arjuna proposes the conquest (2.23.2–4) | SA-03-01 |
| Ghaṭotkaca goes to Laṅkā for Vibhīṣaṇa's tribute | *0309–*0314; App. I No. 15. The CE: envoys from Bharukaccha (2.28.50) | SA-03-05 |
| Karṇa as treasurer at the Rājasūya | *0348. The CE: Vidura spends; Duryodhana receives the gifts (2.32.8) | SA-04-03 |
| Kṛṣṇa counting a hundred offences aloud; "the hundred are full" | *0397–*0401 (Ganguli XLIV). The CE: "this offence I cannot forgive today" (2.42.14); he kills mid-sentence (2.42.21) | SA-04-11 |
| Śiśupāla fights Kṛṣṇa from a chariot; the kings march out | *0396; App. I Nos. 24, 28. The CE: words, then the discus (2.42.1–21) | SA-04-11 |
| The first honour given in Maya's hall | Old production. The CE: the inner altar on the day of consecration (2.33.1–9) | SA-04-04 |
| Nārada speaks for Kṛṣṇa after Sahadeva's challenge | *0363. The CE: he shakes his black deerskin (2.36.7) | SA-04-07 |
| Karṇa stays behind with Duryodhana and Śakuni | *0419. The CE: Duryodhana alone, and Śakuni (2.42.60) | SA-04-12 |
| "The son of a blind man is blind" | In no layer of the text. The nearest is *0458: Bhīma, laughing, "son of Dhṛtarāṣṭra, this way is the door" | SA-05-01 |
| Draupadī laughs at Duryodhana in the pool | The narrator names Bhīma, Arjuna and the twins (2.43.7). Draupadī only in Duryodhana's telling (2.46.30) | SA-05-01, SA-05-05 |
| Yudhiṣṭhira himself sends Duryodhana fresh clothes | "On the king's order" (2.43.6; 2.46.31); which king is not said | SA-05-01 |
| Śakuni: "victory is possible only by trickery" | *0434. The CE: Yudhiṣṭhira loves dice and cannot play; I have no equal (2.44.18–19) | SA-05-03 |
| The invitation at night, with Draupadī and Bhīma watching | Old production. The CE: Vidura at the palace; Draupadī leads the women the next day (2.52.3–17) | SA-05-10 |
| Duryodhana leaps up; Karṇa laughs out loud at the stake of Draupadī | Old production. The CE: Karṇa rejoices with Duḥśāsana and the others; tears in the others' eyes (2.58.42) | SA-06-07 |
| The dice hall built of timber, smoke hanging in the lamplight | Old production. The CE: a thousand pillars worked with gold and beryl, crystal-crowned gateways (2.51.17) | SA-06-01 |
| The newborn Duryodhana crying, shown | *1142 in the Ādi (he brays like a donkey). The CE: jackals howl at Dhṛtarāṣṭra's question (1.107.28); in the Sabhā the cry is Vidura's claim, spoken (2.55.2) | SA-06-03 |
| The princes stake their clothes, "all but their weapons" | *0525. The CE: their ornaments (2.58.9) | SA-06-04 |
| Bāhlika, Somadatta and Saṃjaya sweating among the elders | *0527. The CE: Bhīṣma, Droṇa, Kṛpa "and the others" (2.58.39) | SA-06-07 |
| Kṛṣṇa sends the saris; 108 saris; her prayer | The garment multiplies; no agent is named | SA-06-15 |
| Dharma covers her with garments of many colours | *0544, *0553 (Ganguli prints it). The CE: "another garment of the same kind" (2.61.41) | SA-06-15 |
| What Yudhiṣṭhira's messenger told her | *0533. The CE: he sent a messenger she trusts (2.60.14) | SA-06-10 |
| "That is no assembly where there are no elders" | *0540 (S manuscripts) | SA-06-11 |
| The hall cries "wonder!" at the garment | Old production. The CE: a terrible uproar (2.61.42) | SA-06-15 |
| Draupadī: "Speak — all of it, the truth" | Old production (a creative beat). The CE: 2.60.5–7 | SA-06-09 |
| Vidura called a slave-woman's son in the hall | Old production guardrail. The CE: "Kṣattṛ"; "fie on the Kṣattṛ" (2.59.1; 2.60.1) | SA-06-08 |
| Bhīma vows to trample Duryodhana's crown | *0568. The CE: the thigh vow only (2.63.14) | SA-07-02 |
| Duryodhana slaps his thigh | Old production (a sound effect). The CE: he shows his left thigh (2.63.12) | SA-07-02 |
| The thighs shown again and again; flowers rain on Draupadī; Arjuna: "I will kill them all today" | App. I No. 38 (S manuscripts) | SA-07-02, SA-07-06 |
| The crowd cries "svasti, svasti" | Old production. The CE: Bhīṣma, Droṇa and Kṛpa (2.63.23) | SA-07-04 |
| The three lights as "not turning back in battle, answering a challenge, guarding one's wife" | *0573. The CE: offspring, deeds, learning (2.64.5) | SA-07-06 |
| The Pāṇḍavas walk out into the night | Old production. The CE: chariots like clouds, for Indraprastha; no time given (2.65.17) | SA-07-07 |
| All four vows in the hall; Draupadī's thigh curse | The thigh vow in the hall; the four vows at the exit | SA-07-02, SA-07-11 |
| Kali enters Yudhiṣṭhira before the second game | App. I No. 40 (S manuscripts). The CE: out of shame and dharma he plays, knowing (2.67.15–17) | SA-07-09 |
| The second game at night; a rider gallops after them | Old production. The CE: the usher speaks to him on the road; no time given (2.67.1–2) | SA-07-09 |
| Bhīma "crushes" Duryodhana's head | Old production. The CE: "I will stand with my foot on his head" (2.68.28) | SA-07-11 |
| Nakula vows to kill Ulūka | *0591. The CE: "following Draupadī's path, I will empty the earth of Dhārtarāṣṭras" (2.68.45) | SA-07-11 |
| Kuntī: "Kṛṣṇa, dweller in Dvārakā, where are you?" | App. I No. 42. The CE: her lament (2.70.12–20) | SA-07-13 |
| Draupadī's words at the gate are "a curse" | The CE: she "spoke a sentence" (2.71.18–20), a sign of what will come | SA-07-14 |
| The 2.72 talk is Saṃjaya's | The CE: Saṃjaya asks (2.72.3, 5); Dhṛtarāṣṭra speaks 2.72.8–36 | SA-07-17 |
| The empty hall at night; a lamp goes out; a far conch | Old production. The CE gives no place or time for 2.72 | SA-07-17 |
| The citizens like cows without calves; Hāstinapura like Ayodhyā | App. I No. 44 (T1 G3.5) | SA-07-15 |
| Vyāsa's prophecy at the end | Nārada's | SA-07-15 |

## 9. If a shorter cut is needed (to 3h05)

These trims keep every MAIN card: a cut card becomes a line or a caption, and stays placed. Total: −10 min.

| Trim | Saves |
|---|---|
| A05: Citrāṅgada as a caption only; Vicitravīrya's decline in one shot | 1 min |
| A07: Pāṇḍu's conquest as a caption | 1 min |
| A11 + A12: the ball in the well and the crocodile kept; "eating in the dark" and "who is best at what" as captions | 2 min |
| A20: the Gandharva fight shortened to its climax | 1 min |
| A23: the council (Bhīṣma, Droṇa, Vidura) to one exchange each | 2 min |
| A24: the pilgrimage and Citrāṅgadā as a montage | 1 min |
| A27: Nārada's questions to one; the Rājasūya plan in one scene | 1 min |
| A29: the conquest montage to 60 seconds | 1 min |

**Never trim:**
- the vow;
- Karṇa in the arena;
- the lac house;
- the svayaṃvara;
- Khāṇḍava;
- Śiśupāla;
- any minute of A32–A36.

## 10. Beat map

The minute-by-minute table, the hook list and the per-sequence continuity checklist (sets and characters from the 05 registers) are generated in `generated/BEAT_MAP_1A.md`.
