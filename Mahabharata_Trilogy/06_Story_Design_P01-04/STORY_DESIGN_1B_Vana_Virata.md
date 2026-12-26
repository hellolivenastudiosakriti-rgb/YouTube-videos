# Film 1B · अज्ञातवास (Vana + Virāṭa)

**Story Design Document · v2 · 19 Dec 2026** (v2: the Nala and Rāma mirrors in their long form, +6 min, as the Captain chose). This is the design of the theatrical film, sequence by sequence, built only from the scene spines in `01_Research/04_Scene_Spine_P01-04/` (BORI CE). The screenplay comes next and will follow this document.

- **Running time:** 3h20 (200 min), with the interval at 1:45. The Captain confirmed this length on 19 Dec.
- **How it is checked:** `python3 -I tools/check_story.py` reads the three tables in this file (sequences, series, deferred), then checks three things:
  - every card of the Vana and Virāṭa spines is placed;
  - the minutes add up;
  - the beat rules hold.
- **What the check writes:** the minute-by-minute map `generated/BEAT_MAP_1B.md` and the chart `generated/INTENSITY_1B.svg`.
- **Cards:** every scene names its spine card IDs. Only the "Lines (CE)" of those cards may be spoken. Anything written to join scenes is [सेतु]/[BRIDGE]: it adds no event, no result and no fact.
- **From 1A:** 1A defers one card here, AD-13-05 (the Ādi's short telling of the armour). It is staged in B22, together with the full Āraṇyaka scene.

![1B beat/drop map](generated/INTENSITY_1B.svg)

---

## कैप्टन के लिए: एक नज़र में

**कहानी एक वाक्य में:** जुए में सब कुछ हार चुके पाँच भाई और द्रौपदी बारह साल जंगल में रहते हैं, जहाँ हर देवता भेस बदलकर उन्हें परखता है। फिर तेरहवें साल उन्हें ख़ुद भेस बदलकर ग़ायब होना है। फ़िल्म उस पल पर ख़त्म होती है जब भेस उतरते हैं और वचन पूरा होता है।

**फ़िल्म का धागा: "भेस और पहचान"।** 1B का हर बड़ा मोड़ CE में किसी का बदला हुआ रूप है, या किसी की पहचान:
1. इंद्र तपस्वी के भेस में: "धनुष फेंक दो" (VA-03-02);
2. शिव किरात के भेस में (VA-03-04);
3. हनुमान बूढ़े, बीमार बंदर के भेस में (VA-14-02);
4. जटासुर ब्राह्मण के भेस में (VA-16-01);
5. सूर्य सपने में ब्राह्मण बनकर, फिर इंद्र ब्राह्मण बनकर कर्ण का कवच माँगने (VA-32-01, VA-32-08);
6. धर्म हिरण, बगुले और यक्ष के रूप में (VA-33-01, VA-33-03, VA-33-06);
7. पाँचों भाई और द्रौपदी: कंक, बल्लव, बृहन्नडा, ग्रन्थिक, तंतिपाल, सैरंध्री (VI-01);
8. शमी पर "लाश" जो असल में हथियार हैं (VI-02-03);
9. "मैं अर्जुन हूँ" (VI-07-01) और "ये युधिष्ठिर हैं" (VI-11-08)।

एक पहचान जो **नहीं** होती, वो कर्ण की है। कुंती कहती है "दूर देश में मैं तुझे तेरे कवच से पहचान लूँगी" (3.292.15), और कर्ण वही कवच अपने शरीर से काटकर दे देता है। ये सब CE है।

**दूसरा धागा: गिनती।** CE साल गिनता रहता है: चार साल (3.155.3), दस साल (3.173.5), ग्यारहवाँ (3.173.6–16; 3.245.1), बारहवाँ (3.174.20), तेरहवाँ (4.1.5), दस महीने (4.13.1), "डेढ़ महीना" (4.20.13), "तेरह दिन" (4.23.27), और भीष्म का हिसाब "पाँच महीने बारह रातें" (4.47.4)। फ़िल्म यही गिनती परदे पर दिखाती है, हर बार CE के हवाले के साथ। आख़िर में दुर्योधन कहता है "साल पूरा नहीं हुआ", और भीष्म गिनकर जवाब देते हैं।

**ढाँचा:**

| हिस्सा | समय | क्या होता है | ऊँचाई |
|---|---|---|---|
| शुरुआत | 0:00–0:03 | श्मशान के पास शमी पर हथियार बँधते हैं और एक "लाश"; टाइटल | पहले 3 मिनट में सवाल |
| अंक 1: जंगल | 0:03–0:22 | वर्धमान द्वार, सूर्य का अन्न, कर्ण: "जंगल में मार डालो", मैत्रेय का शाप, किर्मीर, **कृष्ण का वचन**, द्वैतवन की बहस | |
| अंक 2: अस्त्र और चमत्कार | 0:22–1:07 | **किरात से युद्ध**, इंद्रलोक, **नल की कथा** (3½ मिनट), तीर्थ-यात्रा, तूफ़ान, घटोत्कच की उड़ान, **हनुमान की पूँछ**, मणिमान, अर्जुन की वापसी, रौद्र अस्त्र | |
| अंक 3: शत्रु की चाल | 1:07–1:45 | अजगर, सत्यभामा, घोष-यात्रा (**कर्ण भागता है**), **जयद्रथ**, **राम की कथा** (3 मिनट) और सावित्री, **कर्ण का कवच**, यक्ष का सरोवर | |
| **INTERVAL (1:45)** | | **सरोवर के किनारे चारों भाई मरे पड़े हैं। आवाज़ आती है: "मेरे सवालों का जवाब दो, नहीं तो तुम पाँचवें होगे।"** | 9 |
| अंक 4: अज्ञातवास | 1:45–2:26 | यक्ष के प्रश्न, "नकुल जिए", धर्म; पाँच भेस; विराट का दरबार; जीमूत; **कीचक की लात**, रसोई में रात, **नृत्यशाला**, 105 | |
| अंक 5: गो-ग्रहण | 2:26–3:13 | त्रिगर्त, उत्तर और बृहन्नडा, **शमी: "मैं अर्जुन हूँ", गाण्डीव**, गुरु के चरणों में दो बाण, द्रोण, अश्वत्थामा, **कर्ण दूसरी बार हारता है**, **भीष्म**, सम्मोहन, पासा | आख़िरी 30 मिनट लगातार ऊपर |
| अंक 6: भेस उतरते हैं | 3:13–3:20 | "ये युधिष्ठिर हैं", "वो मुझ पर पिता की तरह भरोसा करती थी", उपप्लव्य, अभिमन्यु–उत्तरा विवाह | |

**बोर न हो, इसके लिए जाँचे गए नियम** (script खुद जाँचता है):
- हर 12 मिनट के अंदर एक hook है। असल में हर 1–4 मिनट में एक है।
- हर बड़े action के बाद 8 मिनट के अंदर एक शांत पल आता है।
- इंटरवल 52% पर है।
- आख़िरी 30 मिनट में फ़िल्म की सबसे ऊँची तीव्रता आती है, और 4 मिनट से ज़्यादा ढील कहीं नहीं है।

**लंबाई (कैप्टन ने 19 Dec को तय की):**
- फ़िल्म **3h20** की है। इसमें नल और राम की कथाएँ लंबे रूप में हैं: नल 3½ मिनट, राम 3 मिनट, सावित्री 50 सेकंड।
- दोनों कथाएँ CE में ठीक उसी जगह आती हैं जहाँ पांडवों का अपना दुख है:
  - नल: जुए में हारा राजा, एक कपड़े में पत्नी, सैरंध्री का भेस, सारथी का भेस, और फिर पासे से राज्य वापस;
  - राम: जयद्रथ से द्रौपदी के छूटने के ठीक बाद, सीता का हरण।
- बाकी कथाएँ (सौभ, परशुराम, मार्कंडेय, मुद्गल) 10–30 सेकंड की हैं। पूरी कथाएँ series में हैं।
- कभी छोटा करना पड़े, तो सेक्शन 9 में 15 मिनट की कटौती लिखी है (3h05 तक)। उसमें दोनों लंबी कथाएँ सबसे आख़िर में कटती हैं।

---

## 1. The central story

**Whose film:** the Pāṇḍavas and Draupadī in hiding; the gods who test them in disguise; Karṇa, who gives away the one thing by which his mother could know him.

**The question the audience carries:** *Who is who, and when will the masks come off?* Every turn of 1B is a disguise or a recognition. Each one is a CE event:

| # | The disguise or the recognition | Card |
|---|---|---|
| 1 | Indra as an ascetic: "Throw away your bow" | VA-03-02 |
| 2 | Śiva as a golden Kirāta | VA-03-04, VA-03-05 |
| 3 | Hanumān as an old, sick monkey | VA-14-02, VA-14-03 |
| 4 | Jaṭāsura as a brāhmaṇa | VA-16-01 |
| 5 | Citrasena: an enemy, then Arjuna's friend | VA-27-08 |
| 6 | Mārkaṇḍeya: "That god is your kinsman Janārdana" | VA-23-11 |
| 7 | Sūrya and Indra, each as a brāhmaṇa, for Karṇa's armour | VA-32-01, VA-32-08 |
| 8 | Dharma as a deer, a crane and a yakṣa | VA-33-01, VA-33-03, VA-33-06 |
| 9 | Kaṅka, Ballava, Bṛhannaḍā, Granthika, Tantipāla, the sairandhrī | VI-01-02 to VI-01-07 |
| 10 | "I am Arjuna" | VI-07-01 |
| 11 | "This is Yudhiṣṭhira" | VI-11-08 |

**The arc:**
- The five walk out of the city with nothing (VA-01-01). The Sun feeds them (VA-01-03). In the city, Karṇa wants them killed in the forest (VA-01-07).
- In the forest the three questions of the exile are argued out by firelight (VA-02-12 to VA-02-21): anger or forgiveness; fate or action; wait or strike.
- The answer is to wait and to arm. Arjuna goes for the gods' weapons (VA-03). The others walk the tīrthas and the mountains (VA-05 to VA-18).
- Arjuna comes back with weapons that must not be shown (VA-20-07).
- The enemy moves three times: the cattle march (VA-27), Jayadratha (VA-29), and Indra at Karṇa's door (VA-32).
- Death at the lake (VA-33-02). Yudhiṣṭhira answers, and the father gives them the boon of the hidden year (VA-33-06).
- In Virāṭa's city each one serves in disguise. Draupadī is kicked in front of the king (VI-03-07). Bhīma kills Kīcaka in the dark (VI-04-06).
- The Kurus raid the cattle (VI-05-07). The prince who boasted runs, and the dance-master takes him by the hair (VI-06-08). At the śamī the masks start to fall (VI-07-01).
- One man on one chariot beats the Kuru army: Kṛpa, Droṇa, Aśvatthāman, Karṇa twice, Bhīṣma, Duryodhana (VI-08 to VI-10).
- On the third day the five sit on the royal seats (VI-11-08). The film ends at Upaplavya: the allies gather, and Abhimanyu marries Uttarā (VI-12-05).

**The bookend:**
- **Opening:** a corpse-bundle tied in a tree by a cremation ground (4.5.27–28). We do not know who the five armed men are.
- **Ending:** the same five, "like beings in the womb" for a year (4.66.10), are born again in their own names. Kṛṣṇā outshines every woman at the wedding (4.67.29–31); the last image is the army round the shining town.
- **The first big image** is a hidden bow. **The last** is a gathering army (4.67.13–24), which is where Part 2 begins.

**Karṇa's thread (1B half):**
- "Kill them in the forest" (VA-01-07).
- Draupadī: "because Karṇa laughed at me" (VA-02-02). Yudhiṣṭhira: "I cannot sleep for the sūta's son" (VA-02-21).
- Yama: "Karṇa, a portion of my father Sūrya, is to be killed by you" (VA-03-06). Indra: "I will take away your fear" (VA-06-01).
- He flees the gandharvas on Vikarṇa's chariot (VA-27-05). His vows: to kill Arjuna (VA-27-12) and no foot-washing (VA-27-15).
- The dream, the flashback of his birth, and the armour cut off smiling (VA-32).
- In the Virāṭa: Karṇa: "Arjuna isn't a sixteenth part of me" (VI-06-09); Kṛpa: "What have you ever done alone?" (VI-07-10); his brother falls and he runs (VI-08-06); "That moment is here, Karṇa" (VI-09-06); beaten a second time (VI-09-07).

Part 2 carries it on: Kṛṣṇa and Kuntī tell him who he is.

## 2. Act structure

| Act | Time | Sequences | Purpose | Ends on |
|---|---|---|---|---|
| Opening | 0:00–0:03 | B01 | Hook: the tree, the bundle; the title | Cut from the tree to the city gate, "twelve years earlier" |
| I · The forest | 0:03–0:22 | B02–B06 | Exile; the enemy's first move; Kṛṣṇa's promise; the great argument | Vyāsa's knowledge: Arjuna must go |
| II · Weapons and wonders | 0:22–1:07 | B07–B16 | Arjuna's quest, intercut with the brothers' pilgrimage and the mountain | Nārada stops the weapons: power that must not be shown |
| III · The enemy's turn | 1:07–1:45 | B17–B23 | The python; Kṛṣṇa again; the cattle march; Jayadratha; the armour; the lake | **INTERVAL**: four brothers dead; "you will be the fifth" |
| IV · The hidden year | 1:45–2:26 | B24–B31 | The questions; the boon; the disguises; Kīcaka; the Kuru council | Suśarman's two-wave plan |
| V · The cattle raid | 2:26–3:13 | B32–B40 | Trigarta; Uttara; the śamī; the battle; the return; the die | "A god's son did it" |
| VI · The masks come off | 3:13–3:20 | B41–B42 | The unmasking; Uttarā; Upaplavya; the wedding | Kṛṣṇā outshines them all; the army gathers |

## 3. Sequence table (checked by the script)

Intensity is one value per minute, 1–10. The beat types are:
- `HOOK`: a question or a shock that pulls the viewer forward;
- `SET`: an action or spectacle peak;
- `TURN`: a decision that changes the story;
- `QUIET`: a breath;
- `TITLE`, `INTERVAL`, `END`.

An ID written with `~` is an excerpt: B01 shows a piece of B26 in advance and is not counted twice.

| Seq | Start | End | Sequence | Cards | Intensity per minute | Beats |
|---|---|---|---|---|---|---|
| B01 | 0 | 3 | Cold open: a corpse in a tree | ~VI-02-02, ~VI-02-03 | 3 6 7 | HOOK@1, TITLE@2 |
| B02 | 3 | 6 | Out of the gate; the Sun's food | VA-01-01..VA-01-03 | 5 4 6 | QUIET@4, HOOK@5 |
| B03 | 6 | 10 | Hāstinapura: "kill them"; the thigh curse | VA-01-04..VA-01-09 | 5 6 7 8 | HOOK@7, HOOK@9 |
| B04 | 10 | 13 | Kirmīra | VA-01-10 | 6 8 5 | SET@11, QUIET@12 |
| B05 | 13 | 18 | Kṛṣṇa: "My word will not be empty" | VA-02-01..VA-02-04, VA-02-07, VA-02-08 | 6 7 8 9 7 | HOOK@13, HOOK@14, HOOK@15, TURN@16, HOOK@17 |
| B06 | 18 | 22 | Dvaitavana: anger and forgiveness | VA-02-09..VA-02-21 | 4 6 7 6 | QUIET@18, HOOK@19, HOOK@20, TURN@21 |
| B07 | 22 | 25 | Arjuna goes north | VA-03-01..VA-03-03 | 5 6 7 | HOOK@23, HOOK@24 |
| B08 | 25 | 30 | The Kirāta | VA-03-04..VA-03-06 | 6 8 9 7 6 | HOOK@25, SET@27, TURN@28, HOOK@29 |
| B09 | 30 | 33 | Indra's heaven | VA-03-07..VA-03-13 | 8 5 6 | SET@30, QUIET@31, HOOK@32 |
| B10 | 33 | 40 | Nala: a king who lost at dice | VA-03-14, VA-04-03, VA-04-05, VA-04-07, VA-04-08, VA-04-11, VA-04-12, VA-04-15..VA-04-18, VA-04-20..VA-04-22 | 5 4 6 7 6 8 7 | HOOK@33, QUIET@34, HOOK@35, HOOK@36, HOOK@37, HOOK@38, TURN@39 |
| B11 | 40 | 45 | The pilgrimage | VA-05-01, VA-05-03..VA-05-05, VA-06-01..VA-06-05, VA-06-11, VA-08-01..VA-08-03, VA-08-06, VA-08-07, VA-09-01..VA-09-04, VA-09-08, VA-10-03, VA-10-04, VA-12-01 | 5 7 6 5 7 | HOOK@41, QUIET@43, HOOK@44 |
| B12 | 45 | 49 | Gandhamādana: the storm; Ghaṭotkaca | VA-13-01..VA-13-06 | 6 8 5 8 | HOOK@45, SET@46, QUIET@47, SET@48 |
| B13 | 49 | 54 | Hanumān | VA-14-01..VA-14-05 | 4 6 8 9 6 | QUIET@49, HOOK@50, HOOK@51, SET@52, HOOK@53 |
| B14 | 54 | 58 | The lotus lake; Jaṭāsura | VA-15-01, VA-15-02, VA-16-01, VA-16-02 | 8 5 6 8 | SET@54, QUIET@55, HOOK@56, SET@57 |
| B15 | 58 | 62 | Maṇimat; Kubera | VA-17-01, VA-17-02, VA-18-01..VA-18-06 | 4 7 8 5 | QUIET@58, HOOK@59, SET@60, QUIET@61 |
| B16 | 62 | 67 | Arjuna comes down | VA-19-01..VA-19-03, VA-20-01..VA-20-07 | 6 8 7 9 6 | HOOK@62, HOOK@63, SET@65, TURN@66 |
| B17 | 67 | 70 | The python | VA-21-01, VA-21-02, VA-22-01..VA-22-03 | 4 7 6 | QUIET@67, HOOK@68, TURN@69 |
| B18 | 70 | 73 | Kṛṣṇa, Satyabhāmā, Mārkaṇḍeya | VA-23-01..VA-23-04, VA-23-10, VA-23-11, VA-26-01..VA-26-03 | 4 6 5 | QUIET@70, HOOK@71 |
| B19 | 73 | 82 | The cattle march (Ghoṣa-yātrā) | VA-27-01..VA-27-16, VA-28-01, VA-28-03 | 5 6 8 7 6 8 5 7 7 | HOOK@73, SET@75, HOOK@76, TURN@77, SET@78, QUIET@79, HOOK@80, TURN@81 |
| B20 | 82 | 90 | Jayadratha | VA-29-01..VA-29-09 | 4 6 7 8 7 9 8 5 | QUIET@82, HOOK@83, HOOK@84, SET@85, HOOK@86, HOOK@87, SET@88, QUIET@89 |
| B21 | 90 | 95 | Rāma and Sāvitrī: Mārkaṇḍeya's answer | VA-30-01, VA-30-02, VA-30-04..VA-30-11, VA-30-13, VA-31-01, VA-31-02, VA-31-04, VA-31-07 | 4 7 6 8 6 | QUIET@90, HOOK@91, HOOK@92, SET@93, TURN@94 |
| B22 | 95 | 101 | Karṇa's armour | VA-32-01..VA-32-08, AD-13-05 | 5 6 6 7 9 5 | HOOK@95, HOOK@97, HOOK@98, SET@99, QUIET@100 |
| B23 | 101 | 105 | The lake | VA-33-01..VA-33-03 | 5 6 8 9 | HOOK@101, HOOK@102, HOOK@103, TURN@104, INTERVAL@105 |
| B24 | 105 | 111 | The questions; Dharma | VA-33-04..VA-33-07 | 4 6 7 8 7 6 | QUIET@105, HOOK@106, HOOK@107, TURN@108, HOOK@109 |
| B25 | 111 | 115 | Five disguises | VI-01-01..VI-01-09 | 5 6 7 5 | HOOK@112, HOOK@113 |
| B26 | 115 | 121 | The śamī; into Virāṭa's hall | VI-02-01..VI-02-08, VI-03-01, VI-03-02 | 4 7 5 6 7 5 | QUIET@115, HOOK@116, HOOK@118, HOOK@119 |
| B27 | 121 | 124 | How they lived; Jīmūta | VI-03-03, VI-03-04 | 5 8 6 | SET@122, HOOK@123 |
| B28 | 124 | 129 | Kīcaka; the kick | VI-03-05..VI-03-08 | 4 6 7 9 7 | QUIET@124, HOOK@125, HOOK@126, SET@127, TURN@128 |
| B29 | 129 | 135 | Night: the kitchen | VI-03-09, VI-04-01..VI-04-04 | 4 7 6 6 7 8 | QUIET@129, HOOK@130, HOOK@133, TURN@134 |
| B30 | 135 | 142 | The dance hall; the hundred and five | VI-04-05..VI-04-10 | 5 6 9 7 8 9 4 | HOOK@135, SET@137, HOOK@138, HOOK@139, SET@140, QUIET@141 |
| B31 | 142 | 146 | The Kuru council | VI-05-01..VI-05-07 | 5 5 6 7 | HOOK@142, HOOK@144, TURN@145 |
| B32 | 146 | 151 | The Trigarta battle | VI-05-08..VI-05-13 | 6 7 8 7 9 | HOOK@146, HOOK@148, HOOK@149, SET@150 |
| B33 | 151 | 157 | Uttara and Bṛhannaḍā | VI-06-01..VI-06-08 | 5 6 5 6 7 6 | HOOK@151, HOOK@152, QUIET@153, HOOK@154, HOOK@155 |
| B34 | 157 | 164 | The śamī: "I am Arjuna" | VI-06-09..VI-06-11, VI-07-01..VI-07-06 | 6 6 7 9 7 10 9 | HOOK@157, HOOK@158, TURN@160, SET@162, HOOK@163 |
| B35 | 164 | 168 | The Kuru quarrel; the count | VI-07-07..VI-07-11, VI-08-01..VI-08-03 | 6 7 6 5 | HOOK@164, HOOK@165, QUIET@167 |
| B36 | 168 | 173 | Two arrows at the guru's feet | VI-08-04..VI-08-08 | 7 7 8 8 7 | HOOK@168, HOOK@169, SET@170, SET@171, HOOK@172 |
| B37 | 173 | 180 | Kṛpa, Droṇa, Aśvatthāman, Karṇa | VI-09-01..VI-09-07 | 7 5 8 9 5 8 9 | HOOK@173, QUIET@174, SET@176, QUIET@177, HOOK@178, SET@179 |
| B38 | 180 | 185 | Bhīṣma | VI-09-08..VI-09-10, VI-10-01..VI-10-03 | 7 8 8 9 10 | HOOK@180, HOOK@181, HOOK@182, SET@184 |
| B39 | 185 | 189 | The stupefier; the cloths | VI-10-04..VI-10-08 | 8 7 5 7 | HOOK@185, HOOK@186, QUIET@187, HOOK@188 |
| B40 | 189 | 193 | The return; the die | VI-10-09, VI-11-01..VI-11-07 | 5 6 8 6 | QUIET@189, HOOK@190, HOOK@191, HOOK@192 |
| B41 | 193 | 196 | "This is Yudhiṣṭhira" | VI-11-08, VI-12-01, VI-12-02 | 7 10 8 | HOOK@193, SET@194, HOOK@195 |
| B42 | 196 | 200 | Uttarā; Upaplavya; the wedding | VI-12-03..VI-12-05 | 5 6 7 8 | QUIET@196, HOOK@197, HOOK@199, END@200 |

<!-- chart-label 16 Kṛṣṇa's promise -->
<!-- chart-label 27 Kirāta -->
<!-- chart-label 38 Nala -->
<!-- chart-label 52 Hanumān -->
<!-- chart-label 65 Raudra weapon -->
<!-- chart-label 75 Karṇa flees -->
<!-- chart-label 87 Jayadratha -->
<!-- chart-label 93 Rāma -->
<!-- chart-label 99 Armour -->
<!-- chart-label 122 Jīmūta -->
<!-- chart-label 137 Kīcaka -->
<!-- chart-label 150 Trigarta -->
<!-- chart-label 162 Gāṇḍīva -->
<!-- chart-label 176 Droṇa -->
<!-- chart-label 184 Bhīṣma -->
<!-- chart-label 194 Unmasking -->

## 4. Sequence notes

How to read a note:
- **See:** what is on screen, in CE terms.
- **Lines:** CE lines to use, with the verse.
- **[BRIDGE]:** what the film must invent (craft only).
- **Cut:** how the sequence ends.

### Opening (0:00–0:03)

**B01 · Cold open: a corpse in a tree (0:00–0:03)**
- **See:** a hilltop śamī with fearsome branches, near a cremation ground, off the path (4.5.12–14). Five armed men unstring their bows. One climbs and ties the bundles where rain will not reach them (4.5.25–26). A corpse is tied to the tree (4.5.27). We see hands, bows and the tree; no faces.
- **Lines:**
  - Yudhiṣṭhira, unseen: "if even one of us is recognised, the forest again for twelve years: so we have pledged" (4.5.9–11);
  - Arjuna, unseen: "a great dense śamī, fearsome-branched, hard to climb, near the cremation ground" (4.5.12–14);
  - the narrator over Gāṇḍīva unstrung: "with which he conquered gods, men and snakes on a single chariot" (4.5.16–18);
  - a voice to passing cowherds: "This is our mother, 180 years old; this is our family custom, kept by our ancestors too" (4.5.28).
- **HOOK@1:** who are these men, and what is in the bundles?
- **TITLE@2:** the title over the tree at dusk.
- **[BRIDGE]:** this is an excerpt of B26, shot once and used twice. It shows nothing that B26 does not show.
- **Cut:** caption "बारह वर्ष पहले" (4.1.5: "these twelve years we have lived banished"), and the Vardhamāna gate.
- **Not CE:** worship of the śamī (App. 2); Sahadeva climbing (*0159, *0175). Nakula climbs. A figure of bones and hide (*0153); "Gāṇḍīva is known to all" (*0148); the weapons entrusted to the gods (App. 3).
- **Notes from the screenplay (22 Dec):**
  - Three scenes, 3:00. 5 spoken lines, 38 pādas checked. Speech is 42% of the time: this is a cold open of images, so the 60–73% rule is not applied.
  - The CE says "they" speak 4.5.28; the eldest's voice is [DESIGN]. Kṛṣṇā walks with them, far off (4.5.8, 29).
  - Card VI-02-03 gained the narrator's lines (4.5.16–23).
  - Production `P2C01`: the old sarpasattra frame (S01, marked CREATIVE) and the old title "भाग २: वन और शंख" (S03) are gone. New S01–S03 (3:00). Old S02 (Kirmīra) moves to its film place after Maitreya (S09; S10 once B02 added a scene), for B04. The chapter grows by 1:35 (≈0:00 – 19:05).
- **Screenplay:** `../03_Screenplays/1B/B01_Shami.md` (v1, 22 Dec).

### Act I · The forest (0:03–0:22)

**B02 · Out of the gate; the Sun's food (0:03–0:06)**
- **See:** they leave by the Vardhamāna gate, going north, armed, with Kṛṣṇā. Indrasena and about fourteen servants follow (3.1.9–10). The citizens blame the elders (3.1.11–30).
- **Lines:** Yudhiṣṭhira: "Go back and look after Bhīṣma, the king, Vidura, my mother and our friends" (3.1.31–36). They go back crying "hā rājan" (3.1.37–38).
- **QUIET@4:** the first night under the banyan Pramāṇa, with only water (3.1.39–40). The brāhmaṇas will not go home. One line: a householder owes "grass, ground, water and kind speech" (3.2.52).
- **HOOK@5:** Yudhiṣṭhira stands in the Gaṅgā and worships the Sun. The Sun appears, blazing: "I will give you food for twelve years; the four kinds of food… cooked in your kitchen will be inexhaustible" (3.4.1–3). He cooks with Draupadī. She eats last (3.4.5–7).
- **Not CE:** the copper vessel (*0021). There is no vessel word in the whole CE Vana. Also "in the fourteenth year you will regain your kingdom" (*0022); the long hymn (App. I No. 1); Dhaumya's eight-syllable mantra (*0015).
- **Notes from the screenplay (22 Dec):**
  - Three scenes, 3:00. 11 spoken lines, 54 pādas checked. No [BRIDGE].
  - The citizens speak first, at the gate (3.1.15, 18); the brāhmaṇas next morning, at the banyan (3.2.5). The old production mixed them.
  - The Sun gives food "for seven and five years" (3.4.2): the line keeps the CE's words.
  - Draupadī: DRP_C at the gate and the banyan (the same day as A36, 2.71.18); DRP_D from the kitchen [DESIGN]. Open for the Captain.
  - The 108 names and the night's Vedic sound are wordless music.
  - Production `P2C01`: old S04–S05 (3:15, all paraphrase) become S04–S06 (3:00). The chapter was then ≈0:00 – 18:50.
- **Screenplay:** `../03_Screenplays/1B/B02_Vardhaman_Dwar.md` (v1, 22 Dec).

**B03 · Hāstinapura: "kill them"; the thigh curse (0:06–0:10)**
- **See and lines:**
  - Vidura: "Duḥśāsana should beg pardon of Bhīma and of Drupada's daughter in the assembly" (3.5.14). Dhṛtarāṣṭra: "Go or stay as you like" (3.5.19).
  - At Kāmyaka, Yudhiṣṭhira sees Vidura's chariot: "Is he summoning us to dice again? I cannot refuse a challenge" (3.6.7–9). This echoes 1A's "challenged, I never turn back".
  - Dhṛtarāṣṭra faints at the hall door and calls him back: "Forgive what I said in anger" (3.7.20).
- **HOOK@7:** Karṇa: "Let us arm, take chariots and kill the Pāṇḍavas in the forest while they are weak and friendless" (3.8.15–19). They set out; Vyāsa sees it and stops them (3.8.22–23). Vyāsa: "a nature born with one does not leave until death" (3.9.11).
- **HOOK@9 · Maitreya:** Duryodhana strikes his thigh, smiles, and scratches the ground with his foot (3.11.28–29). Maitreya sips water: "A great war will arise from your treachery, in which mighty Bhīma will break your thigh with blows of his mace" (3.11.33–34).
- **Cut:** on the thigh, rhyming with 1A's mid-credit image.
- **Note:** Vyāsa's Surabhi tale (3.10.7–18) is one line here; it is told whole in the series.
- **Notes from the screenplay (22 Dec):**
  - Six scenes, 4:00. 12 spoken lines, 65 pādas checked. No [BRIDGE].
  - Karṇa's plot (3.8) and Vyāsa (3.9–3.10) were missing from the old production; both are in. HOOK@7 is Karṇa.
  - The king falls at the hall door before the kings (3.7.2); no night. At Maitreya's visit the CE names only the king, his son and Vidura (3.11.7, 38).
  - Kāmyaka is on the Sarasvatī by level desert land (3.6.3); the Location Bible is fixed.
  - Duryodhana's "poison, hanging, a weapon or fire" (3.8.6) is his own death, if they come back.
  - Dhṛtarāṣṭra and Duryodhana keep their A36 looks (DHR_B, DUR_C): the weeks after the dice.
  - Production `P2C01`: old S07–S09 (4:30, all paraphrase) become S07–S12 (4:00). The chapter was then ≈0:00 – 18:20; Kirmīra was S13.
- **Screenplay:** `../03_Screenplays/1B/B03_Van_Mein_Maar_Do.md` (v1, 22 Dec).

**B04 · Kirmīra (0:10–0:13)**
- **See:** midnight; a rākṣasa with a firebrand blocks the way. Kṛṣṇā shuts her eyes, "her hair still scattered from Duḥśāsana's hand" (3.12.16–17). Dhaumya breaks the illusion with mantras (3.12.19). Arjuna strings Gāṇḍīva in an instant; Bhīma stops him (3.12.40–41).
- **SET@11:** trees "like Vālin and Sugrīva" (3.12.47), a rock, wrestling. Bhīma's strength grows, "seen by Kṛṣṇā's eyes" (3.12.55).
- **Lines:** Bhīma: "You will not wipe away the tears of Hiḍimba and Baka" (3.12.66).
- **QUIET@12:** they put Kṛṣṇā in front and go on (3.12.68).
- **Notes from the screenplay (22 Dec):**
  - Five scenes, 3:00. 9 spoken lines, 43 pādas checked. No [BRIDGE].
  - Told by Vidura in the hall, straight after Maitreya (3.11.38; 3.12.1–2), and closed by him (3.12.73–75).
  - No rain in the CE: midnight, a fierce wind, dust hiding the stars (3.12.4, 13). Kirmīra did not know them (3.12.14). The night has only the five, Kṛṣṇā and Dhaumya.
  - The old CREATIVE line "बारह वर्ष… ऐसे ही कटेंगे" is gone.
  - A CE knot: 3.12.68 "to Dvaitavana" vs 3.12.70–72 "that forest". No place is shown.
  - Production `P2C01`: old S13 (2:15) becomes S13–S17 (3:00). The chapter was then ≈0:00 – 19:05; Kṛṣṇa was S18.
- **Screenplay:** `../03_Screenplays/1B/B04_Kirmira.md` (v1, 22 Dec).

**B05 · Kṛṣṇa: "My word will not be empty" (0:13–0:18)**
- **HOOK@13:** Kṛṣṇa arrives with the Bhojas, Vṛṣṇis, Pāñcāla heirs, Dhṛṣṭaketu and the Kekayas (3.13.1–4): "The earth will drink the blood of Duryodhana, Karṇa, Śakuni and Duḥśāsana" (3.13.5–6).
- **HOOK@14:** Arjuna calms him by reciting his past deeds. Kṛṣṇa: "You are mine, I am yours… you are Nara, I am Hari Nārāyaṇa" (3.13.38–40).
- **HOOK@15 · Draupadī:**
  - "dragged into the hall… in my period, trembling, blood-smeared, in one garment" (3.13.53–54);
  - "Seized by the hair while my five Indra-like husbands watched" (3.13.108);
  - she covers her face: "I have no husbands, no sons, no brothers, no father — nor you, Kṛṣṇa… because Karṇa laughed at me" (3.13.112–113).
- **TURN@16:** Kṛṣṇa: "The women of those you are angry with will weep like this" (3.13.114–115); "you will be queen of kings" (3.13.116); "my word will not be empty" (3.13.116–117). Dhṛṣṭadyumna: "I will kill Droṇa; Śikhaṇḍin the grandfather; Bhīma Duryodhana; Dhanaṃjaya Karṇa" (3.13.118–119).
- **HOOK@17:** "Had I been in Dvārakā…" (3.14), with the four vices (3.14.7). The Saubha mirror, 30 seconds (VA-02-07): Kṛṣṇa sees his father fall from the flying city and knows it is māyā; Sudarśana saws Saubha in two; "had I come, Suyodhana would not be alive" (3.23.41).
- **Cut:** the kin go home. Kṛṣṇa takes Subhadrā and Abhimanyu; Dhṛṣṭadyumna takes the Draupadeyas (3.23.42–48).
- **Not CE:** "for four reasons you must always protect me" (*0066); "the son of Mādrī will kill Śakuni" (*0071).
- **Notes from the screenplay (22 Dec):**
  - Seven scenes, 5:00. 15 spoken lines, 87 pādas checked. No [BRIDGE].
  - Arjuna's line at Badarī (3.13.12) and "no anger in you" (3.13.31–32) are spoken; the rest of his praise is images.
  - Saubha: the CE has a city in the sky shaped like Meru's peak (3.16.3; 3.23.39), not an "iron" city falling into the sea. Saubha's Śālva gets his own look (SBP_A).
  - New looks for the departure: the boy Abhimanyu (ABH_B), Subhadrā (SUB_D), Draupadī's five sons as children (GRP_UPAPANDAVA_BALA), Dhṛṣṭaketu (DKT_A), Kareṇuvatī (KRV_A); Vasudeva in the illusion (VSD_A).
  - The five sons' names differ between 3.13.65–66, 1.213 and 3.224: a CE knot; not spoken.
  - Production `P2C01`: old S18–S19 (5:30) become S18–S24 (5:00). The chapter was then ≈0:00 – 18:35; Dvaitavana was S25.
- **Screenplay:** `../03_Screenplays/1B/B05_Mera_Vachan.md` (v1, 22 Dec).

**B06 · Dvaitavana: anger and forgiveness (0:18–0:22)**
- **QUIET@18:** the people of Kurujāṅgala: "Hā nātha… where is Dharmarāja going?" (3.24.8–12). Dvaitavana lake; they settle under a great flowering tree (3.25.24–26). Mārkaṇḍeya smiles: "I remember Rāma Dāśarathi" (3.26.5–9). A caption for VA-02-11: the sound of the Veda and of bowstrings (3.27.1–4).
- **HOOK@19 · Draupadī, by the evening fire:** "only four shed no tears when you left" (3.28.7–8). The refrain: "why does your anger not grow?" (3.28.19–32). Prahlāda's teaching in one line: "Now is the time for force" (3.29). Yudhiṣṭhira: "forgiveness is dharma… truth" (3.30.35–44).
- **HOOK@20:** Draupadī: "the Ordainer plays with creatures like a child with toys" (3.31.36). Yudhiṣṭhira: "I do not seek the fruit of dharma" (3.32.2–4). Draupadī: "act; only the immovable live without acting" (3.33.3); "the farmer ploughs and sows, then the rain decides" (3.33.44–45).
- **TURN@21:**
  - Bhīma: "a jackal from lions" (3.34.4);
  - Yudhiṣṭhira: "It is my fault" (3.35.2–3), and "When you grabbed the iron bar in the hall… and Phalguna stopped you" (3.35.15);
  - Bhīma: "count the months as years" (3.36);
  - Yudhiṣṭhira: "I cannot sleep for the sūta's son" (3.37.16–18). Vyāsa comes and gives him the knowledge for Arjuna (VA-02-21).
- **[BRIDGE]:** one evening and one fire for the whole argument. Each speaker gets one or two CE lines.
- **Note:** the CE gives Draupadī both the education and the argument (3.33.56–58). Keep both.
- **Notes from the screenplay (22 Dec):**
  - Six scenes, 4:00. 18 spoken lines, 71 pādas checked. No [BRIDGE].
  - One evening for the whole argument is the CE's own: it begins *sāyāhne* (3.28.1) and Vyāsa comes "while the two were talking" (3.37.20). The fire is [DESIGN] light.
  - "I do not trade in dharma" comes from *0111 ("a trader in dharma"); the CE line is "I do not seek the fruit of dharma" (3.32.2). Card title fixed.
  - The peace-speakers (3.30.45–46) include the ācārya (with Vidura); no Kṛṣṇa (*0104). Card fixed.
  - The twenty servants go behind (*jaghanyam*, 3.24.3), not in front. Card fixed.
  - No child Draupadī for "on my father's lap" (3.33.58): she was born grown (1.155).
  - New look MRK_A (Mārkaṇḍeya, 3.26.4; 3.180.40) and voice VOX_U55; IDS_A (Indrasena).
  - Production: `P2C01` S25 (0:35) becomes S25–S26 (0:45); `P2C02` S01–S02 (5:45) become S01–S04 (3:15). `P2C01` is now ≈0:00 – 18:45; `P2C02` ≈18:45 – 35:00, and Arjuna's farewell is `P2C02` S05.
- **Screenplay:** `../03_Screenplays/1B/B06_Krodh_Aur_Kshama.md` (v1, 22 Dec).

### Act II · Weapons and wonders (0:22–1:07)

**B07 · Arjuna goes north (0:22–0:25)**
- **See:** Yudhiṣṭhira: "Go north, armed, as a muni; Indra holds all weapons" (3.38.9–13). Draupadī's farewell: "May none of us be born in a kṣatriya clan" (3.38.21). All creatures move from his path (3.38.26–27).
- **HOOK@23 · Indrakīla:** an ascetic tells him to throw away his bow. Arjuna: "I will not leave my brothers unavenged" (3.38.40–41). The ascetic is Śakra: "When you see Śiva, I will give you all the weapons" (3.38.43).
- **HOOK@24 · Four months of tapas:** fruit every three nights; then six; then a fortnight; then air only, arms raised, on his toe-tips (3.39.21–23). The ṛṣis: "He is making the directions smoke." Śiva: "I know his wish" (3.39.29).
- **Not CE:** "Suyodhana laughed and called me a cow" (*0146).
- **Notes from the screenplay (22 Dec):**
  - Three scenes, 3:00. 10 spoken lines, 56 pādas checked. No [BRIDGE].
  - The verse has no "again" (3.38.21a); the line above is fixed.
  - Indrakīla is reached "in one day" (3.38.28); "six days, on the seventh" is *0159.
  - The ascetic has no age in the CE (3.38.31). He says "I am Śakra" (3.38.36), but the CE shows no change of form, so the scene keeps one look (IND_A).
  - Arjuna asks twice: for the whole of the weapons (3.38.38), and not for worlds or godhood but against the ill fame of leaving his brothers unavenged (3.38.40–41). Both are spoken.
  - The fast has no water stage and no "one foot": fruit, fruit, fallen leaves, air; arms raised, on his toe-tips (3.39.21–23). Himavat's back is a flowering forest (3.39.17–19); `LOC_HIMALAYA` is fixed.
  - Mahādeva is seen only by his throat and Pināka (3.39.25) [DESIGN]; his full form waits for B08.
  - New looks ARJ_L (armed muni, 3.38.16) and ARJ_M (tapas, 3.39.21, 24); new SFX `SFX_AMB_HIMAVAT_FOREST`.
  - Production: `P2C02` S05–S07 (4:15) become S05–S07 (3:00). `P2C02` is now ≈18:45 – 33:45, and the Kirāta is `P2C02` S08.
- **Screenplay:** `../03_Screenplays/1B/B07_Uttar_Ki_Or.md` (v1, 22 Dec).

**B08 · The Kirāta (0:25–0:30)**
- **HOOK@25:** the forest falls silent. Śiva comes as a golden Kirāta, with Umā dressed the same and thousands of women (3.40.2–6). The dānava Mūka, as a boar, charges. Both shoot at the same instant (3.40.7–16).
- **Lines:** Arjuna: "This was my game; this is not the hunter's code" (3.40.19–20).
- **The fight:** his arrows are swallowed and his quivers run empty; the bow is swallowed; the sword shatters on the Kirāta's head (3.40.35–41). Then trees, rocks, fists, chest to chest. Arjuna's own telling adds that the hunter multiplies into thousands and changes size (3.163). Use both tellings in this fight.
- **SET@27:** Śiva crushes him "into a ball"; he falls senseless (3.40.49–51).
- **TURN@28:** Śiva: "Phalguna, I am pleased with your matchless deed… you were a ṛṣi before" (3.40.52–54). Gāṇḍīva and the quivers are returned (3.41.4). Arjuna asks for the Pāśupata to fight Bhīṣma, Droṇa, Kṛpa "and the ever harsh-speaking sūtaputra" (3.41.7–11). Śiva: "Never release it on a lesser foe — it would burn the world" (3.41.13–16). The earth quakes; the weapon stands beside him in a body (3.41.20–24).
- **HOOK@29:** the guardians come. Yama: "Karṇa, a portion of my father Sūrya, is to be killed by you" (3.42.20).
- **Not CE:** the clay altar and garland (*0171); Arjuna's long hymn (*0174).
- **Notes from the screenplay (22 Dec):**
  - Five scenes, 5:00. 14 spoken lines, 71 pādas checked. No [BRIDGE]. Speech 49%: the fight carries itself, with the CE's own sounds (the bowstring, the two arrows like thunder, "caṭa-caṭa").
  - No snow: the forest falls silent, "springs and birds" (3.40.6). The mountain Śiva leaves has white slopes (3.41.26), so snow only up high. The old "snowmelt fight" is gone.
  - Arjuna and the Kirāta say the same words, "you will not escape me alive" (3.40.20, 23). Both are spoken.
  - "Forgiven" is one word (*kṣāntam*, 3.40.61), and it is spoken.
  - The clay altar and garland (*0169–*0171), the hymn (*0174), the embrace and the Gaṅgā in the locks (*0175–*0176) are not CE.
  - **Both tellings:** B08 plays the narrator's telling (3.40) only. Arjuna's own (3.163: the hunter in thousands of forms, the brahmāstra) plays in B16 as his voice-over over new shots of this fight, so each scene keeps its own verses. The row in the told-twice table is updated.
  - Indrāṇī comes with Indra on Airāvata (3.42.13): new `CH_SHACI` (SHC_A) and `CR_AIRAVATA`; the Pitṛs with Yama (X_PITR). Yama holds the daṇḍa, not a noose, here (3.42.10).
  - Production: `P2C02` S08–S10 (8:45) become S08–S12 (5:00); Mātali's descent (3.43) stays as S13 (0:16), the old draft, for B09. `P2C02` is now ≈18:45 – 30:16. The trailer's Kirāta shots are now `P2C02S08-01` and `P2C02S09-05`.
- **Screenplay:** `../03_Screenplays/1B/B08_Kirat.md` (v1, 22 Dec).

**B09 · Indra's heaven (0:30–0:33)**
- **SET@30:** Mātali's chariot, 10,000 bay horses, the banner Vaijayanta. Arjuna has Mātali mount first. The stars are the radiant worlds of the righteous (3.43.29–35).
- **QUIET@31:** Indra seats him on his own throne, smells his head and strokes his bow-hardened arms (3.44.19–26). Apsarases dance, Urvaśī among them (3.44.29). Five years; the vajra; Indra: "learn dance and song from Citrasena" (3.45.6–7). Indra sends Lomaśa (3.45.9–38).
- **HOOK@32 · Hāstinapura:** Dhṛtarāṣṭra: "Karṇa is soft-hearted and careless; the teacher is old" (3.46.10). Saṃjaya recalls Bhīma's vow: "I will break your thighs with my mace at the end of thirteen years" (3.46.28–29). Saṃjaya: Kṛṣṇa has agreed to be Arjuna's charioteer (3.48.15).
- **Caption:** five years in Kāmyaka; Draupadī feeds everyone first, "like a mother" (3.47.10–12).
- **Not CE:** the whole Urvaśī episode, her curse included (App. 6). In the CE, Urvaśī only dances.
- **Notes from the screenplay (23 Dec):**
  - Six scenes, 3:00, 10 spoken lines, 48 pādas checked, no [BRIDGE]. Speech 56%.
  - The CE order makes the film cut heaven → Hāstinapura (3.46) → Kāmyaka (3.47) → Hāstinapura (3.48), and the screenplay keeps it.
  - Arjuna asks Mātali to mount first, because no one without tapas can even see the chariot (3.43.17–18); he takes leave of Mandara (3.43.24).
  - The "half seat" is the CE's own, seen through Lomaśa's eyes (3.45.10). Arjuna's later V.O. (3.164.52) stays in B16.
  - Urvaśī only dances (3.44.29); App. I No. 6 is not used. Citrasena's training (3.45.6–7) stands behind Bṛhannaḍā.
  - Airāvata is white and four-tusked (3.43.36): no longer [DESIGN].
  - Lomaśa's arrival in Kāmyaka (3.45.38) is one line here; it plays at 3.89 (B11).
  - Production: `P2C02` S13 now 0:45 from the CE; `P2C03` S01–S03 (5:15) become S01–S05 (2:15); old S04–S10 are now S06–S12. `P2C02` ≈18:45 – 30:45, `P2C03` ≈30:45 – 47:45. Part 2 is 176:35; the ad-break tool now finds 56 breaks (one fewer, because Part 2 is shorter).
- **Screenplay:** `../03_Screenplays/1B/B09_Indra_Ka_Svarg.md` (v1, 23 Dec).

**B10 · Nala: a king who lost at dice (0:33–0:40)**
- **HOOK@33:** Bhīma: "By the fault of your dicing we are all overwhelmed" (3.49.12); "a day and a night equals a year… after one day the thirteen years are complete" (3.49.21–23). Yudhiṣṭhira: "I cannot speak untruth" (3.49.26–28).
- **QUIET@34:** Bṛhadaśva arrives. Yudhiṣṭhira: "Is there a king on earth more unlucky than I? I think no man is more wretched" (3.49.34). Bṛhadaśva: "I will tell you of a king more wretched than you" (3.49.36).
- **The Nala mirror, 3:49** (the long form the Captain chose on 19 Dec). It is in the inlay style (`STY_INLAY`), carried by Bṛhadaśva's voice. Every beat is a CE beat, in the CE's order:
  - **HOOK@35 · Five Nalas:** at the svayaṃvara the four gods take Nala's form. Damayantī knows the man by what the gods lack: he has a shadow, a fading garland, dust and sweat, and he blinks (3.54.23–24). She garlands him. Years later Kali enters Nala through feet left unwashed (3.56.3) and himself becomes the die Vṛṣa (3.56.6). The game goes on "for many months" (3.56.18).
  - **HOOK@36 · One cloth:** he leaves the city in a single cloth, and she follows in one cloth (3.58.6–7). The dice come as golden birds and fly off with his garment: "We are the dice, fool; we came to take your cloth" (3.58.11–15). In a rest-hall he cuts her garment in half with a sword lying there and runs; he comes back, weeps over her, and goes again (3.59.16–21).
  - **HOOK@37 · Two disguises:** she enters the queen-mother's house at Cedi as a sairandhrī, on terms: no leftovers, no washing of feet, no talk with other men (3.62.26, 3.62.38–39). The nāga Karkoṭaka bites Nala at the tenth step, and his form vanishes "so that people may not know you" (3.63.11–13). "Go as the charioteer Bāhuka to Ṛtuparṇa; he will give you the heart of dice for the heart of horses" (3.63.19–20).
  - **HOOK@38 · The drive and the signs:** her verse goes out with the brāhmaṇas: "Where did you go, gambler, having cut away half my cloth?" (3.67.9). The "second svayaṃvara" is her test (3.68.21–23). Bāhuka drives Ṛtuparṇa to Vidarbha. The dice-lore is handed over, and Kali leaves Nala's body, vomiting the nāga's poison (3.70.26–27). At Kuṇḍina the signs give him away (3.73.8–17). Vāyu speaks from the sky: "She has done no wrong… we have guarded her for three years" (3.75.11–12).
  - **HOOK@38, its end · The second game:** Nala stakes Damayantī and all he has won against Puṣkara's kingdom, "in one throw, and our lives too" (3.77.5–6), and wins. He spares him: "Kali did it, not you" (3.77.21).
- **TURN@39, the frame:** Bṛhadaśva: "All alone Nala met that sorrow and rose again; and you, with your brothers and Kṛṣṇā… what lament is there?" (3.78.7–9). He gives Yudhiṣṭhira the secret of dice, so that he need not fear another summons to dice (3.78.14–17), and leaves. This pays off as Kaṅka in B26–B27.
- **The rhymes are the CE's own, not ours:**
  - a king who lost at dice;
  - a wife in one cloth;
  - a sairandhrī's terms (Draupadī sets the same terms at 4.8.29);
  - a king hidden as a charioteer (Arjuna drives Uttara's chariot, VI-06);
  - a recognition by signs;
  - a kingdom won back.
- **Cut:** Kāmyaka without Arjuna: one line each from Draupadī, Bhīma, Nakula and Sahadeva (3.79.11–29).
- **[BRIDGE]:** the inlay look and the narrator's voice. Nala and Damayantī speak only the CE lines above.
- **Not CE:** the swans as cursed gandharvas (*0212); Kali's description (App. 9).
- **Notes from the screenplay (23 Dec):**
  - Ten scenes, 7:00, 31 spoken lines, 145 pādas checked. Speech 68%. The mirror runs 0:34:36–0:38:25 (3:49); the frame holds the rest.
  - **"Thirteen days" was our own mistake.** The CE says one day (3.49.23). Card, research note, Bible and this file are corrected.
  - **The big leaf count is CE** (3.70.10): card VA-04-16 is corrected.
  - The fear of a second call to dice is in the CE only in Bṛhadaśva's mouth (3.78.14). Yudhiṣṭhira's long lament with it is *0203–*0204: not used.
  - When Puṣkara asks for Damayantī as the stake, Nala says nothing (3.58.4). One [BRIDGE] breath: Yudhiṣṭhira's face, and Draupadī's.
  - Nala "lived unrecognised" (*ajñātavāsa*) in Ṛtuparṇa's house: the CE uses the film's own title-word (3.64.19), and the narrator speaks it.
  - "So you too, soon" (3.78.5) has a verb that is not clear (*vakṣyase*); the spoken lesson is 3.78.7–9.
  - The secret of dice is given without a heard word (3.78.17): the CE does not say how.
  - The last image, Arjuna's empty seat of grass, is the CE's own (3.79.28).
  - The whole tale, verse by verse, is Series S17.
  - Production: `P2C03` S06 (2:30) becomes S06–S15 (7:00); old S07–S12 are now S16–S21; the trailer's Hanumān shot is `P2C03S20-02`. `P2C03` ≈30:45 – 52:15. Part 2 is 181:05.
- **Screenplay:** `../03_Screenplays/1B/B10_Nal.md` (v1, 23 Dec).

**B11 · The pilgrimage (0:40–0:45)**
- **See:** Nārada: "As Sāvitrī does not leave the Vedas, Yājñasenī did not leave the Pārthas" (3.80.4); "Lomaśa will come" (3.83.106).
- **HOOK@41:** Yudhiṣṭhira to Dhaumya: he fears Karṇa as a world-ending fire, and Arjuna is the cloud that will quench it (3.84.8–12). Lomaśa arrives with Indra's message: "I know Karṇa; he is not worth a sixteenth of Pārtha in battle. The fear of him that sits in your mind, I will take away" (3.89.19–20).
- **The look:** bark, deerskin and matted hair, in impenetrable armour, swords girt (3.91.26–28). "Travel light" (3.90.18). Lomaśa, one line: "they grow by adharma… then perish to the root" (3.92.4).
- **QUIET@43:** at the Vaitaraṇī: "I see all the worlds" (3.114.13–26); the earth-altar; Mahendra. A 15-second mirror (VA-08-06): Rāma Jāmadagnya shows himself on the fourteenth.
- **HOOK@44 · Prabhāsa:**
  - the Vṛṣṇis find them lying on the ground smeared with dirt (3.118.18–19);
  - Balarāma: "Fie on Bhīṣma…" (3.119.9);
  - Sātyaki: "Let the Daśārha army march today" (3.120.5), and "let Abhimanyu rule the earth while Yudhiṣṭhira completes his vow" (3.120.20);
  - Yudhiṣṭhira: "Truth is to be guarded by me, not the kingdom" (3.120.22–30).
- **Cut:** at the gate of Kurukṣetra: "from here I see Arjuna, the white-horsed one" (3.129.19).
- **Captions** for the MENTION places: VA-05-05, VA-06-05, VA-06-11, VA-08-01, VA-09-04, VA-09-08, VA-10-04, VA-12-01.
- **[BRIDGE]:** a route line on a map, with CE place names only.
- **Notes from the screenplay (24 Dec):**
  - Eight scenes, 5:00, 20 spoken lines, 86 pādas checked. Speech 62%.
  - The road is a red thread on a painted leather map (`LOC_TIRTHA_MAP`). Three told tales flash on it for two seconds each, where the CE tells them: Agastya and the sea (3.103.3–6), the Gaṅgā on Hara's forehead (3.108.8–9), the horned youth and the rain (3.113.8–10).
  - Akṛtavraṇa's "five lakes of blood at Samantapañcaka" (3.117.9) and the lakes seen at the gate of Kurukṣetra (3.129.6) are the CE's own link; the plate is the field of Film 3A.
  - Kali "entered" the Daityas too (3.92.10), as he entered Nala (3.56.3).
  - At Prabhāsa the armour is off: Balarāma sees bark, matted hair, dirt and "an ascetic's dress" (3.119.5, 18–19).
  - Rāma Jāmadagnya has no word in the CE here (3.117.16–18): the 15-second mirror is one line of Akṛtavraṇa and one silent image.
  - Sāmba's birth year on our clock was wrong (45); it is now 20, Pradyumna's 19 [DESIGN].
  - The frame verses of 3.80–3.139 are all placed; the tales are Series S18–S25.
  - Production: `P2C03` S16 (2:00) becomes S16–S23 (5:00); old S17–S21 are now S24–S28; the trailer's Hanumān shot is `P2C03S27-02`. `P2C03` ≈30:45 – 55:15. Part 2 is 184:05.
- **Screenplay:** `../03_Screenplays/1B/B11_Tirthayatra.md` (v1, 24 Dec).

**B12 · Gandhamādana: the storm; Ghaṭotkaca (0:45–0:49)**
- **HOOK@45:** Lomaśa's warning (3.140). Yudhiṣṭhira: "Guard Kṛṣṇā… without Arjuna, in hardships it is you who stand by Kṛṣṇā" (3.140.16). Bhīma: "I will carry Pāñcālī." Draupadī, smiling: "I will go; do not worry about me" (3.141.21). Yudhiṣṭhira: "For five years I have not seen that hero… by this I burn, Vṛkodara" (3.142.7–8).
- **SET@46 · The storm:** dust blots out sky and earth; Bhīma holds Kṛṣṇā against a tree; rain with stones (3.143).
- **QUIET@47:** Draupadī falls and Nakula catches her (3.144.1–5). Yudhiṣṭhira, with her on his lap: "What have I done, a fool for dice!" (3.144.9–14). The twins rub her red-soled feet with bow-calloused hands (3.144.20).
- **SET@48 · The flight:** Bhīma thinks of his son. Ghaṭotkaca: "Command me." Bhīma: "Your mother is exhausted; carry her… flying low" (3.145). Lomaśa flies "like a second sun"; Kailāsa; they alight at Badarī.
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 4:00, 15 spoken lines, 67 pādas checked. Speech 64%.
  - 3.140.16 was turned round in our card: the verb is Bhīma's. It is the thread of Bhīma and Draupadī through B13, B14 and B28–B30.
  - The storm has no thunder and no lightning (*0682 is a star passage): dust, dark, stones, water, and eight seconds of total silence for the narrator's question (3.143.11).
  - Ghaṭotkaca's promise in A17 (1.143.37) is paid with the same bow of the head.
  - Chariots, servants and Draupadī's goods stay with Subāhu of the Kuṇindas (3.141.28–29) until B17 (3.174.12–15).
  - Production: `P2C03` S24 (2:15) becomes S24–S30 (4:00); old S25–S28 are now S31–S34; the trailer's Hanumān shot is `P2C03S33-02`. `P2C03` ≈30:45 – 57:00. Part 2 is 185:50.
- **Screenplay:** `../03_Screenplays/1B/B12_Gandhamadana.md` (v1, 24 Dec).

**B13 · Hanumān (0:49–0:54)**
- **QUIET@49:** Badarī: no hunger, thirst or cold; "Kṛṣṇā's varied play" (3.145.43). A thousand-petalled saugandhika lotus comes on the north-east wind. Draupadī: "if I am dear to you, bring many more" (3.146.8–11).
- **HOOK@50:** Bhīma storms through the forest (3.146.35–58). An old monkey asleep in a plantain grove wakes and thumps his tail, and the mountain echoes (3.146.59–64): "Why wake me, sick as I am?" (3.146.74–81).
- **HOOK@51:** "Move my tail aside" (3.147.16). Bhīma fails with one hand, then both; he sweats and asks pardon (3.147.17–21). Hanumān's story in short, ending on his boon: "live as long as Rāma's story is told" (3.147.37).
- **SET@52 · The giant form:** "the times differ… Kali soon begins" (3.148.37). Hanumān swells; Bhīma shuts his eyes: "You can see only this much" (3.149.2–9).
- **HOOK@53:** the embrace. "When you roar in battle I will swell your roar; seated on Vijaya's banner I will utter cries that take the enemies' lives" (3.150.14–15). He vanishes. Bhīma goes on "with Draupadī's words as his provisions" (3.150.24).
- **Not CE:** "I have put my life-force in my tail" (*0753); Laṅkā and the bridge (*0733–*0735); Hanumān recognising Bhīma first and lying down to guard him (*0708). His reason for barring the way is CE, told afterwards (3.147.40).
- **Notes from the screenplay (24 Dec):**
  - Eight scenes, 5:00, 21 spoken lines, 56 pādas checked. Speech 69%.
  - The joke is the CE's own: Bhīma threatens Hanumān with Hanumān's name (3.147.9–11). Two sons of the Wind, and only one of them knows (3.147.4).
  - Bhīma does not step over the monkey because the supreme Self is in him (3.147.8): played straight.
  - "Do not pluck the flowers by force" (3.149.23) is spoken from the giant form, and planted for B14, where Bhīma does it (3.152).
  - Production: `P2C03` S31–S33 (6:00) become S31–S38 (5:00); old S34 is now S39; the trailer's Hanumān shot is `P2C03S37-06`. `P2C03` ≈30:45 – 56:00. Part 2 is 184:50.
- **Screenplay:** `../03_Screenplays/1B/B13_Hanuman.md` (v1, 24 Dec).

**B14 · The lotus lake; Jaṭāsura (0:54–0:58)**
- **SET@54:** Kubera's lake. Bhīma: "Kings do not beg; that is eternal dharma. This lake… belongs equally to all beings" (3.152.8–11). The rākṣasas: "let's cook and eat Bhīmasena" (3.152.14). With his gold-plated mace he kills more than a hundred (3.152.18). Kubera laughs: "I know it is for Kṛṣṇā" (3.152.24).
- **QUIET@55:** Yudhiṣṭhira: "Is he doing something rash?" Draupadī, smiling, tells of the lotus (3.153.12–15). They find him among the slain, mace raised. Yudhiṣṭhira embraces him: "Kaunteya, what have you done?" (3.153.26–27).
- **HOOK@56 · Jaṭāsura:** the "brāhmaṇa" who lived with them takes a huge form and seizes the weapons, Draupadī, Yudhiṣṭhira and the twins (3.154.3–6). Yudhiṣṭhira: "touching this woman you have drunk poison" (3.154.8–18). Sahadeva: "If the sun sets with this rākṣasa alive, I will never again call myself a kṣatriya" (3.154.23–27).
- **SET@57:** Bhīma, "like Indra with the vajra": "I swear by myself, my brothers, dharma… that I will kill him" (3.154.43–44). He cuts off the head with his forearm (3.154.56–60).
- **Not CE:** Sahadeva's sword "Kauśika" (*0777).
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 4:00, 14 spoken lines, 46 pādas checked. Speech 64%.
  - Bhīma wears gold armlets and a sword over his deerskin (3.151.11–12): new look `BHM_Q`, from 3.146.14 (B13's second scene).
  - Hanumān's "not by force" (B13) and "I cannot beg" (3.152.8) answer each other; the CE does not comment, and we show one look back.
  - Sahadeva is unarmed when he makes his oath on the sunset (3.154.6, 26–27): his first great moment. It rhymes with Arjuna's sunset oath in Film 2B.
  - Production: `P2C03` S39 (2:00) becomes S39–S45 (4:00). `P2C03` ≈30:45 – 58:00. Part 2 is 186:50.
- **Screenplay:** `../03_Screenplays/1B/B14_Kamal_Sarovar_Jatasur.md` (v1, 24 Dec).

**B15 · Maṇimat; Kubera (0:58–1:02)**
- **QUIET@58:** caption: "Four years have passed" (3.155.3–5). Ārṣṭiṣeṇa, "thin, all veins": "stay here… until you see Arjuna" (3.156.20–31). Ghaṭotkaca leaves: "I will be there when the time for action comes" (3.157.10).
- **HOOK@59 · Draupadī's dare,** alone with Bhīma: drive the rākṣasas off the peak; "I have long wanted to see it, relying on your arms" (3.157.18–25). He takes it "like a blow" (3.157.25).
- **SET@60:** Kubera's golden palace; the conch. Maṇimat: "What will you tell the Lord of Wealth — many beaten by one man?" (3.157.52–54). A flaming spear pierces Bhīma's right arm; he leaps into the sky and kills him with the thrown mace (3.157.61–69).
- **QUIET@61:**
  - Yudhiṣṭhira: "it does not suit you, like a lie in a muni" (3.158.10–12);
  - Kubera comes angry, and is pleased on seeing them: "they were killed by Time… I am freed from a terrible curse" (3.158.41–48);
  - "This Bhīmasena… discipline him" (3.159.9). Bhīma lays down spear, mace, sword and bow and bows (3.159.25). "Guḍākeśa… will soon come" (3.159.28).
- **Notes from the screenplay (24 Dec):**
  - Nine scenes, 4:00, 16 spoken lines, 48 pādas checked. Speech 67%.
  - The caption "four years have passed" is now Yudhiṣṭhira's own line by the fire (3.155.3).
  - Bhīma's armlets stay with Vṛṣaparvan (3.155.22); on the peak he has a garland of gold on his head (3.158.38). Looks `BHM_U` and `BHM_V` (the right arm pierced, 3.157.62).
  - The mace is thrown (3.157.67–68).
  - "Time had killed them already; your younger brother is the instrument" (3.158.42) prepares the Gītā line 6.33.33.
  - "Do not do it again if you wish to please me" (3.158.12) repeats B14's words (3.153.27) exactly.
  - Draupadī is not on the peak (3.158.3).
  - Production: new scenes `P2C03` S46–S54 (4:00). `P2C03` ≈30:45 – 62:00. Part 2 is 190:50.
- **Screenplay:** `../03_Screenplays/1B/B15_Maniman_Kubera.md` (v1, 24 Dec).

**B16 · Arjuna comes down (1:02–1:07)**
- **HOOK@62:** "a month passed with difficulty on that mountain" (3.161.13–16). Indra's chariot comes down out of the sky.
- **HOOK@63:** Arjuna, garlanded, in new ornaments. He bows first to Dhaumya, then to Yudhiṣṭhira, then to Bhīma; the twins bow to him; he consoles Kṛṣṇā (3.161.17–21). Indra's jewels go to "Sutasoma's mother" (3.161.26). Next morning Indra: "go back to Kāmyaka" (3.162.12–13).
- **Arjuna's account,** by the fire, as intercut flashbacks:
  - "I will not use divine weapons on humans except to counter weapons" (3.164.25–26);
  - "Citrasena… taught me the whole gāndharva" (3.164.54): his own account has no Urvaśī;
  - the crown tied on, the unwearing string, Devadatta (3.165.12–22);
  - the Nivātakavacas: Mātali drops his golden goad: "I never lost my senses before"; Arjuna: "Don't fear, sūta" (3.168.14–24); the vajra (3.169.12).
- **SET@65 · Hiraṇyapura:** the flying city; Arjuna is afraid (3.170.37). He says "svasti bhūtebhyaḥ" and releases the Raudra: a three-headed, nine-eyed, six-armed being (3.170.38–49). Indra: "not worth a sixteenth of you" (3.171.3).
- **TURN@66:** next morning he begins to show the weapons: the earth shakes, the sun dims, fire will not burn (3.172.4–14). Nārada: "Arjuna, Arjuna, don't use the divine weapons without a target… you will see them in battle" (3.172.17–22).
- **Caption:** VA-19-01 (Dhaumya shows the four directions).
- **Not CE:** the narrator's "five years in Indra's abode" list of weapons (*0832). The five years are CE in Arjuna's own words (3.171.9).
- **Notes from the screenplay (24 Dec):**
  - Nine scenes, 5:00, 26 spoken lines, 57 pādas checked. Speech 65%.
  - The caption VA-19-01 has one line now: the sun "does not stand still" (3.160.36), against "a day like a year" (3.161.13).
  - He comes back matted-haired under the diadem (3.162.10), without armour; he wears Indra's armour only in his tale and on the last morning (3.172.5). Looks `ARJ_F` and `ARJ_Y`.
  - The city of the Nivātakavacas is on the ground beyond the ocean (3.166.6–7), not under water.
  - "Do not be afraid" is said twice, first to Mātali, then by Mātali (3.168.24; 3.169.12). "Arjuna, Arjuna" is called twice, once for the weapons and once against them (3.169.12; 3.172.18).
  - Hiraṇyapura ends on the women and an empty sky (3.170.55–59), without a note of triumph.
  - Nārada's last words are for Yudhiṣṭhira (3.172.22): the king who thought the war was won (3.171.14) has the last face of Act II.
  - Production: `P2C04` S01–S09 (5:00) in place of two old scenes; the old S03–S13 are S10–S20. `P2C04` ≈62:00 – 88:05. Part 2 is 191:20.
- **Screenplay:** `../03_Screenplays/1B/B16_Arjuna_Ka_Lautna.md` (v1, 24 Dec).

### Act III · The enemy's turn (1:07–1:45)

**B17 · The python (1:07–1:10)**
- **QUIET@67:** caption: "with the earlier six, ten years passed" (3.173.5). The four brothers, privately: "this is the eleventh year; we will live the hidden year easily" (3.173.6–16). Yudhiṣṭhira to the mountain: "After I win the kingdom I will come back to you for tapas" (3.173.17–19). Lomaśa leaves for heaven (3.173.21).
- **HOOK@68:** a python seizes both of Bhīma's arms. He has the strength of ten thousand elephants and cannot move (3.175.12–21). "I am Nahuṣa, your ancestor" (3.176.13–24). Bhīma's lament: "I don't grieve for myself but for my brothers… my poor mother" (3.176.25–38).
- **TURN@69:** Yudhiṣṭhira follows the omens (3.176.40–45). "That śūdra is not a śūdra, that brāhmaṇa is not a brāhmaṇa; he in whom this conduct is seen…" (3.177.20–21). Nahuṣa is freed and goes to heaven (3.178.44–45). The brāhmaṇas scold Bhīma's rashness (3.178.48–49).
- **Caption:** "In the twelfth year… Dvaitavana" (3.174.20–24).
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 3:00, 17 spoken lines, 42 pādas checked. Speech 72%.
  - "A day like a year" (B16) is answered by "four years like one night" (3.173.5).
  - Bhīma does not ask for revenge first. He says that comfort destroys fame (3.173.11–12). Nahuṣa, who fell through prosperity (3.178.30), says it again; B19 shows Duryodhana's prosperity.
  - The python lets Bhīma's arms go after it has wound round him (3.176.9): free hands that can do nothing.
  - "By birth" is not in 3.177.20–21 (corrected here, in the card and in the notes).
  - The twelfth year (3.174.20–24) is shown at the end, in the order of time.
  - Production: `P2C04` S10–S16 (3:00) in place of the old S10; the old S11–S20 are S17–S26. `P2C04` ≈62:00 – 88:35. Part 2 is 191:50.
- **Screenplay:** `../03_Screenplays/1B/B17_Ajagar_Nahusha.md` (v1, 24 Dec).

**B18 · Kṛṣṇa, Satyabhāmā, Mārkaṇḍeya (1:10–1:13)**
- **QUIET@70:** autumn, back to Kāmyaka (VA-23-01). Kṛṣṇa arrives with Satyabhāmā "like Maghavan with Paulomī" (3.180.7). Arjuna: "How are Subhadrā and Abhimanyu?" (3.180.14). Kṛṣṇa: the sons are in Ānarta; Abhimanyu trains them in mace, sword and chariot (3.180.23–30).
- **HOOK@71:** Kṛṣṇa: "keep your vow, and the Dāśārha army will wait for you at Nāgapura" (3.180.31–35). Yudhiṣṭhira: "after the hidden year we are yours" (3.180.37–38).
- **Mārkaṇḍeya:** he arrives, then Nārada (3.180.39–46). A 20-second insert of his vision: the child on the banyan (VA-23-10). The child: "Whenever dharma declines and adharma rises, I create myself" (3.187.26). Mārkaṇḍeya: "That god is this Janārdana, your kinsman" (3.187.50–55).
- **Satyabhāmā and Draupadī:** "What charm do you use?" (3.222.4–7). Draupadī: "That is the conduct of bad women" (3.222.9). Her account of running Indraprastha's house and treasury (3.222.40–50). Satyabhāmā: "those who wronged you are already on the road to Yama" (3.224.7–9). The five sons are named (3.224.10). Kṛṣṇa smiles and drives away (3.224.17).
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 3:00, 14 spoken lines, 54 pādas checked. Speech 72%.
  - The chariot comes while the brāhmaṇa is still speaking (3.180.6): the cut is on his word.
  - One silence decides the scene: the army is ready today, and Yudhiṣṭhira joins his palms (3.180.36).
  - The child sits on a **couch** on the branch (3.186.82–83), not on a leaf. His voice is Kṛṣṇa's [DESIGN]; his mouth opens only to take the world in.
  - The verse "whenever dharma wanes" (3.187.26) has the same Hindi as in the Gītā (Film 2A).
  - Satyabhāmā is a friend who laughs, asks and says sorry (3.222.1, 59).
  - Production: new `P2C04` S17–S23 (3:00); the old S17–S26 are S24–S33. `P2C04` ≈62:00 – 91:35. Part 2 is 194:50.
- **Screenplay:** `../03_Screenplays/1B/B18_Krishna_Satyabhama_Markandeya.md` (v1, 24 Dec).

**B19 · The cattle march (Ghoṣa-yātrā) (1:13–1:22)**
- **HOOK@73:** Dhṛtarāṣṭra's unease (3.225). Karṇa: show your wealth so that Kṛṣṇā, in bark, sees your adorned wives (3.226). The ruse: a cattle-marking expedition (3.227). The king agrees unwillingly (3.228).
- **The lake:** Yudhiṣṭhira is holding a one-day royal sacrifice (3.229.14). Gandharvas under Citrasena block the lake and mock "slow-witted Suyodhana".
- **SET@75:** Karṇa fights well at first; then Citrasena's illusion. His chariot is cut to pieces; he jumps down with sword and shield and flees on Vikarṇa's chariot (3.230.29–31). Do not soften it.
- **HOOK@76:** Duryodhana taken alive, with Duḥśāsana and the royal women (3.231.6). Bhīma: "The gandharvas have done our work."
- **TURN@77:** Yudhiṣṭhira: "Freeing an enemy equals winning a kingdom or the birth of a son" (3.232.12).
- **SET@78:** Arjuna's net of arrows cages the gandharvas; Citrasena's mace is cut into seven; Arjuna shoots by sound. Citrasena reveals himself as his friend (3.234.25–26).
- **QUIET@79:** Yudhiṣṭhira frees them: "Never do such a rash thing again" (3.235.21). Karṇa, who knows nothing, congratulates Duryodhana on "beating the gandharvas" (3.236–3.237). The fast to death. Karṇa: "The Pāṇḍavas did not fast to death after the hall." Śakuni: "Give the Pārthas their father's kingdom" (3.239.7–8).
- **HOOK@80 · Rasātala:** a kṛtyā carries him down. The Dānavas: his upper body was made of vajra, his lower body of flowers (3.240.6–7); Dānavas will possess Bhīṣma, Droṇa and Kṛpa (3.240.11–14). Karṇa vows to kill Arjuna (3.240.38–39). He thinks it a dream and tells no one.
- **TURN@81:**
  - Bhīṣma: "Karṇa ran from the gandharvas… not worth a quarter of the Pāṇḍavas" (3.241.6–8). Duryodhana laughs and leaves.
  - The golden-plough sacrifice (3.241.28–33). Bhīma: "We will come when Yudhiṣṭhira pours the oblation of wrath" (3.242.13–15).
  - Karṇa: "I will not have my feet washed until Arjuna is killed" (3.243.15). Yudhiṣṭhira hears it and thinks of the armour (3.243.20).
  - The deer's dream: "a year and eight months we have been living off them" (3.244.12). "Eleven years passed" (3.245.1); the sleepless king.
- **Cut:** Vyāsa's closing line from the Mudgala tale, 10 seconds (VA-28-03): "You will get your father's kingdom after the thirteenth year" (3.247.46).
- **Not CE:** "against outsiders we are 105" (*1119, *1121, *1122); Citrasena tying Duryodhana with rope (*1114); Karṇa's world conquest (App. 24); Durvāsas and the one leaf (App. 25, App. 30).
- **Notes from the screenplay (24 Dec):**
  - Twenty scenes, 9:00, 48 spoken lines, 101 pādas checked. Speech 68%. Two scenes have no word at all (B19.6, B19.10).
  - One picture holds it: honey and the precipice (3.225.21); Karṇa "on a mountain" (3.226.17); then who falls.
  - The CE says the same verse first of Karṇa and then of Duryodhana, "he did not turn his back" (3.230.11; 3.231.2). Between the two, Karṇa has gone.
  - The line everybody expects, "we are a hundred and five", is a star passage. The scene stands on "the duty of kinsmen does not perish" (3.232.2) and on one that is equal to three (3.232.12).
  - Citrasena does not say "I am your friend" (*1129): Arjuna shoots at a breath with his eyes shut, and then knows the face (3.234.24–26).
  - Śakuni gives the best advice of the film: "give them their father's kingdom" (3.239.8).
  - Rasātala explains the thighs (3.240.6–7), and Duryodhana tells nobody (3.240.34); so he never warns Karṇa about the armour.
  - The fast is handled with care: no method, four people who argue for life, a help-line card for streaming.
  - Production: new `P2C04` S24–S43 (9:00) in place of the old S24–S29 (10:20); the old S30–S33 are S44–S47. `P2C04` ≈62:00 – 90:15. Part 2 is 193:30.
- **Screenplay:** `../03_Screenplays/1B/B19_Ghosha_Yatra.md` (v1, 24 Dec).

**B20 · Jayadratha (1:22–1:30)**
- **QUIET@82:** the brothers hunt in four directions; Draupadī stays at the hermitage with Dhaumya (3.248).
- **HOOK@83:** Jayadratha, on his way to seek a bride, sees her "like lightning against a dark cloud": "I want no wedding now. I will take her" (3.248.13). Koṭikāśya asks who she is (3.249). She answers only because she is alone, and invites them to wait as guests (3.250.7).
- **HOOK@84:** he enters "himself the seventh" (3.251.8). She offers foot-water, a seat and fifty deer for breakfast. Jayadratha: "Be my wife and have all Sindhu-Sauvīra." Draupadī: "Shame on you!"
- **SET@85:** Draupadī: "I have never strayed from my husbands even in mind. By that truth I will see you dragged by the Pārthas" (3.252.20). He grabs her upper garment; she shoves him and he falls like a tree cut at the root (3.252.23). Dragged again, she bows to Dhaumya's feet and climbs onto the chariot. Dhaumya: "You cannot take her without defeating them" (3.252.25–27). He follows on foot.
- **HOOK@86:** the weeping maid: "Jayadratha carried off Kṛṣṇā"; the tracks are fresh (3.253.15–16).
- **HOOK@87 · She names her husbands from his chariot** (3.254.4–20):
  - Yudhiṣṭhira, the drums Nanda and Upananda on his banner: "he gives life even to an enemy who seeks refuge; fold your hands";
  - Bhīma: "he never forgets a feud";
  - Sahadeva: "he would enter fire rather than speak against dharma".
- **SET@88 · The rescue:** Bhīma clubs an elephant; Yudhiṣṭhira kills the Trigarta king with a crescent arrow (3.255.12–14). Jayadratha sets her down and runs (3.255.32–33).
  - Yudhiṣṭhira: "Do not kill him; remember Duḥśalā and Gāndhārī" (3.255.43). Draupadī: "If you want to please me, he must be killed" (3.255.45–46).
  - Arjuna: "With this valour you seize women?" (3.255.58). Bhīma seizes him by the hair and shaves his head into five tufts: "say 'I am a slave' in every assembly" (3.256.2–12).
- **QUIET@89:** Yudhiṣṭhira laughs. Draupadī: "Release him… you have given him five tufts" (3.256.18). Yudhiṣṭhira: "Go free, no slave. Shame on you, lecher" (3.256.21). At Gaṅgādvāra, Śiva's boon: "You will hold back all the Pāṇḍavas in battle except Arjuna" (3.256.27–29). This is the plant for Abhimanyu's day in Film 2B.
- **Not CE:** "for one day only" (*1227–*1228); "remember, you are Duḥśalā's husband" (*1202).
- **Notes from the screenplay (24 Dec):**
  - Seventeen scenes, 8:00, 52 spoken lines, 127 pādas checked. Speech 71%. Nineteen of the lines are Draupadī's.
  - The centre is not the rescue but 3.254: she stands on her captor's chariot and introduces five men, and each portrait ends on "my husband". The camera follows her arm.
  - Two words come back from the dice hall: "slave" and "no slave" (2.63.28 → 3.256.21).
  - She asks for his death, Yudhiṣṭhira asks for his life (3.255.43–46). The film takes no side, and neither does the CE; on the fourteenth day she gets it.
  - He never says his own name; Koṭikāśya says it. A caption tells the audience that he is Duḥśalā's husband (1.108.18), because the CE never lets Draupadī say it (*1202).
  - Three trees and one lion: 3.252.6, 3.252.23, 3.255.14. A jackal on the left (3.253.7) after a jackal at the gate (3.248.17).
  - Production: new `P2C04` S44–S60 (8:00) in place of the old S44–S47 (8:15). `P2C04` ≈62:00 – 90:00, all new now. Part 2 is 193:15.
- **Screenplay:** `../03_Screenplays/1B/B20_Jayadratha.md` (v1, 24 Dec).

**B21 · Rāma and Sāvitrī: Mārkaṇḍeya's answer (1:30–1:35)**
- **QUIET@90:** Yudhiṣṭhira to Mārkaṇḍeya: "Is there anyone more unlucky than I?" (3.257). Mārkaṇḍeya gives the whole tale in one verse first: Rāma "built a bridge over the ocean and burned Laṅkā with sharp arrows" (3.258.3).
- **The Rāma mirror, about 3 minutes** (the Captain's long form, 19 Dec). It is in the inlay style, in Mārkaṇḍeya's voice. CE beats only, in order:
  - **HOOK@91 · The ascetic and the deer:** Rāvaṇa comes as a shaven ascetic with water-pot and triple staff, Mārīca as a deer (3.262.16). Rāvaṇa seizes Sītā by the hair and rises into the sky (3.262.40). Jaṭāyu: "Let go of Maithilī! While I live, how will you carry her off?" (3.263.3). Rāvaṇa cuts off his wings. Sītā drops her ornaments, and her yellow cloth falls among five monkeys on a hill (3.263.7–9). Jaṭāyu, dying, points with his head; Rāma reads it as south (3.263.20–21).
  - **HOOK@92 · The blade of grass:** in the aśoka grove Sītā puts a blade of grass between herself and Rāvaṇa and refuses him (3.265.17). Hanumān's report ends "and he burned the city" (3.266.68). The Ocean: "Nala, son of Viśvakarman, will build the bridge" (3.267.41–42). Vibhīṣaṇa is crowned king of the rākṣasas (3.267.49).
  - **SET@93 · The war:** Lakṣmaṇa kills Kumbhakarṇa (3.271). Indrajit, invisible, brings down both brothers; Kubera's water makes the invisible seen; Lakṣmaṇa's three arrows end him (3.272–3.273). Mātali brings Indra's chariot. Struck by the brahmāstra, Rāvaṇa burns with chariot, horses and charioteer: "not even ash was seen" (3.274.28–31).
  - **TURN@94 · No fire ordeal:** Rāma: "Go, Vaidehī, you are free… I cannot take back a woman who was in another's hands, like an oblation licked by a dog" (3.275.10–13). Sītā swears by the wind, fire, water, sky and earth (3.275.23–24). Vāyu speaks from the sky: "Maithilī is sinless; take her back" (3.275.26–28). In the CE the elements testify; there is no fire ordeal.
- **TURN@94, the frame:** Mārkaṇḍeya: Rāma won Vaidehī back with monkeys and bears for friends; "with these allies, why do you grieve?" (3.276.5–11). "See: Draupadī was brought back from the Saindhava" (3.276.8–9).
- **The Sāvitrī mirror, about 50 seconds:**
  - Yudhiṣṭhira: "Is there any woman, seen or heard of, as devoted as Drupada's daughter?" (3.277.2–3).
  - Sāvitrī to her father, after Nārada's warning: "Long-lived or short-lived… I have chosen my husband once; I will not choose a second" (3.278.26).
  - Yama draws out a thumb-sized person (3.281.16). The boons; then "may Satyavān live" (3.281.53).
  - Mārkaṇḍeya: "So Draupadī too will save you all, as Sāvitrī did" (3.283.15). Yudhiṣṭhira lives on in Kāmyaka free of grief (3.283.16).
- **Note:** a wife carried off, told just after Draupadī was carried off; the CE itself puts both tales here. Hanumān rhymes too: he told Bhīma Rāma's story at Gandhamādana (B13).
- **Not CE:** the line drawn on the ground (VA-30-04); the fire ordeal (App. 28); Yama's testimony (*1304); Garuḍa freeing the brothers (*1288–*1289); Hanumān fetching the herbs (*1290).
- **Notes from the screenplay (24 Dec):**
  - Ten scenes, 5:00, 26 spoken lines, 60 pādas checked. Speech 70%.
  - The question is asked for the second time; the CE repeats its own line (3.49.34; 3.257.10).
  - Rāvaṇa's "be my wife" (3.262.34) is the same half-verse as Jayadratha's (3.251.18), and Sītā's answer begins with Draupadī's word (3.262.35; 3.251.20).
  - One thread of grass runs through both tales, all of it CE: 3.265.17; 3.266.67; 3.267.32; 3.267.42.
  - The heart is the pair 3.274.30 and 3.275.24: the five elements leave Rāvaṇa and do not leave Sītā. No fire.
  - "Carried us across" (3.277.2), "will carry you all across" (3.283.15), and Karṇa's boat (2.64.3) use one Hindi word.
  - The Rāma mirror is 3:06, the Sāvitrī mirror 0:40.
  - Production: new `P2C05` S01–S10 (5:00); the old S01–S08 are now S11–S18. `P2C05` ≈90:00 – 112:30. Part 2 is 198:15.
- **Screenplay:** `../03_Screenplays/1B/B21_Rama_aur_Savitri.md` (v1, 24 Dec).

**B22 · Karṇa's armour (1:35–1:41)**
- **HOOK@95:** caption: "the thirteenth year" (3.284.5). At night Sūrya comes to Karṇa at the end of a dream, as a Veda-knowing brāhmaṇa: "Indra will come in brāhmaṇa guise for your earrings and armour; refuse him" (3.284). Karṇa: "fame is worth more than life" (3.284.24–39).
- **The argument:** Sūrya: "Fame for the dead is like a garland on a corpse (3.285.5–6). There is a divine secret you cannot know now" (3.285.9). Karṇa: "I fear untruth more than death" (3.286.6). Sūrya: "Then give them only in exchange for Indra's unfailing spear" (3.286.10–16).
- **HOOK@97 · The CE's own flashback** (3.287–3.291):
  - the fierce brāhmaṇa at Kuntibhoja's, and a year of service (3.289.12);
  - she watches the rising sun and calls him "out of curiosity" (3.290.7);
  - he threatens to curse her, her father and the brāhmaṇa (3.290.15–17);
  - "A maiden is free… you will be a virgin again" (3.291.13, 16); "Aditi's earrings… I will give him, and this armour" (3.291.21).
- **HOOK@98:** the wax-sealed basket on the Aśvanadī at midnight. Kuntī: "I will know you in a far land by your armour" (3.292.15). Adhiratha: "The gods gave a son to the childless" (3.293.9). He is named Vasuṣeṇa (3.293.12).
- **SET@99 · The cutting:**
  - Karṇa: "I knew you were Indra; give me a boon in exchange" (3.294.14–17);
  - Indra: "The spear will kill one powerful, roaring enemy and then return to me" (3.294.25);
  - Karṇa cuts all his limbs with a sharp weapon, smiling, showing no pain; gods and men cry out; drums and flowers (3.294.35–37);
  - he gives the armour still wet, and the earrings: "Vaikartana" (3.294.38);
  - Indra laughs, having cheated him while giving him fame, and flies up (3.294.39).
- **QUIET@100:** the Pāṇḍavas rejoice; the Dhārtarāṣṭras are crushed (3.294.40). Karṇa alone, his back to the sun.
- **AD-13-05, received from 1A:** the Ādi tells it briefly and differently: Karṇa dejected, Indra amazed (1.104.18–21). Stage it once, from 3.294, and show both verses in the QR video.
- **[BRIDGE]:** reuse 1A's river shot (A07) inside the flashback.
- **Not CE:** Kuntī on the palace terrace (*1339); Rādhā's milk (*1349); the name "Karṇa" from the earrings (*1350).
- **Notes from the screenplay (24 Dec):**
  - Eleven scenes, 6:00, 33 spoken lines, 67 pādas checked. Speech 67%; almost no words from the blade to the last drum.
  - The Sun and Indra are brothers, both sons of Aditi (1.59.14–15), and the earrings were hers (3.291.21). The film shows it and does not say it.
  - The armour is the Sun's own (3.290.5; 3.291.21): Pṛthā sees it on him, and we see it with her.
  - Indra is in Kuntī's prayer (3.292.14) and in the sky that smiles at her (3.290.18). He is the one who comes to beg.
  - A chain of smiles, all CE: 3.286.19; 3.290.18; 3.294.9, 13, 37, 39.
  - The spear comes first, the cutting second (3.294.35). "Roaring and burning" (3.294.25) is the enemy, not the spear.
  - Karṇa's bare ears end the sequence: Kuntī could now not know him by his armour (3.292.15).
  - Production: new `P2C05` S11–S21 (6:00) for the old S11–S13; the old S14–S18 are now S22–S26. `P2C05` ≈90:00 – 112:15. Part 2 is 198:00.
- **Screenplay:** `../03_Screenplays/1B/B22_Karna_ka_Kavach.md` (v1, 24 Dec).

**B23 · The lake (1:41–1:45)**
- **HOOK@101:** a brāhmaṇa's fire-drill catches on a deer's antlers and the deer runs off (3.295.8–10). Their arrows miss though it is near. Nakula, under a banyan: "Why have we, of all people, come to this?" (3.295.17).
- **HOOK@102 · Each brother's regret:**
  - Bhīma: "The usher brought Kṛṣṇā into the hall like a servant, and I did not kill him" (3.296.2);
  - Arjuna: "I bore the sūta's son's bone-piercing words" (3.296.3);
  - Sahadeva: "I did not kill Śakuni".
- **HOOK@103:** Nakula finds the water. A voice: "Don't be rash; this is mine; answer my questions, then drink" (3.296.12). He drinks and falls; then Sahadeva; Arjuna shoots at the sound (3.296.27–29) and falls; then Bhīma.
- **TURN@104:** Yudhiṣṭhira comes to the lake, ringed with golden nets (3.296.42). The four lie like fallen guardians of the world: no wounds, no footprints (3.297.4–9).
- **INTERVAL@105:** the voice: "I am a crane that eats moss and fish; I sent your brothers to the dead; you will be the fifth unless you answer" (3.297.11). Black.
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 4:00, 21 spoken lines, 43 pādas checked. Speech 65%.
  - The brothers go to the lake in the order in which they were staked: Nakula, Sahadeva, Arjuna, Bhīma, then "the fifth" (2.58.11–29; 3.297.11). The film gives each fall one clack of a die and says nothing.
  - One locked frame under the banyan, five times: five men, four, three, two, one. It is the frame that opens the second half of 1A (1.138.9–11: banyan, thirst, sārasas).
  - The lake is beautiful, not dead (3.296.40–43). He is amazed before he looks down.
  - They are in armour (3.295.12). Yudhiṣṭhira reasons like a detective and does not lament (3.297.3–9; the lament is App. 31).
  - Hidden until B24: the deer and the crane have the same eye.
  - Production: new `P2C05` S22–S28 (4:00) for the old S22–S23; the old S24–S26 are now S29–S31. `P2C05` ≈90:00 – 112:30. Part 2 is 198:15.
- **Screenplay:** `../03_Screenplays/1B/B23_Sarovar.md` (v1, 24 Dec).

### Act IV · The hidden year (1:45–2:26)

**B24 · The questions; Dharma (1:45–1:51)**
- **QUIET@105:** the second half opens on the rest of VA-33-03 (placed in B23): he sees the yakṣa, odd-eyed, tall as a palm tree, blazing, on the embankment (3.297.20–21). "I do not want what is yours; ask" (3.297.24–25).
- **HOOK@106:** the nineteen CE exchanges, in order (3.297.26–64): "Heavier than earth? The mother. Higher than the sky? The father. Faster than wind? The mind. What do men have most of? Worry" (3.297.40–41).
- **HOOK@107:** "One brother may live; choose" (3.297.65). "Nakula" (3.297.66).
- **TURN@108:** "Why not Bhīma, or Arjuna?" "Non-cruelty is the highest dharma; as Kuntī is, so is Mādrī; I want what is equal for both mothers" (3.297.71–73). "Then all your brothers live" (3.297.74).
- **HOOK@109:** they rise. "I am your father Dharma (3.298.6); I took the fire-drill as a deer, to test you" (3.298.13). The boon: in the thirteenth year no one will recognise them, in Virāṭa's city (3.298.15–19). "You are born of me, and Vidura is a portion of me" (3.298.21).
- **Into hiding:** Yudhiṣṭhira faints (3.299.7). Dhaumya: the gods too lived hidden (3.299). Bhīma: "Arjuna and I held back out of regard for you" (3.299.22–23). The seven (with Dhaumya) sit down one krośa away to plan (3.299.27–29).
- **Not CE:** "Who is happy?", "What is the greatest wonder?", "What is the path?", "What is the news?" (App. 32).
- **Notes from the screenplay (24 Dec):**
  - Six scenes, 6:00, 33 spoken lines, 66 pādas checked. Speech 75%. Six of the nineteen exchanges are spoken in the film; all are in the OTT version.
  - "Let Nakula live" repeats the words with which he staked him (3.297.66; 2.58.11). The yakṣa's question is Śakuni's taunt (3.297.67; 2.58.16). "No difference" answers Mādrī (3.297.73; 1.116.27).
  - The sun sets as he says "Dharma makes him set" to Dharma (3.297.27).
  - B22 and B24 are a pair: the Sun hides that he is the father, Dharma says it first (3.285.9; 3.298.6).
  - The father says "तुम", then "आप" (3.298.24).
  - No line of App. 32; no "grass"; no "two wives" (*1386); no "dharmo rakṣati rakṣitaḥ" (*1385).
  - The Vana Parva ends here.
  - Production: new `P2C05` S29–S34 (6:00) for the old S29; the old S30–S31 are now S35–S36. `P2C05` ≈90:00 – 114:30. Part 2 is 200:15.
- **Screenplay:** `../03_Screenplays/1B/B24_Yaksha_ke_Prashn.md` (v1, 24 Dec).

**B25 · Five disguises (1:51–1:55)**
- **See:** (The fire-sticks, 4.1.2–3, were given back in B24.) "This thirteenth, very hard to live through, has come" (4.1.5). Why Matsya: "He is righteous, generous, old and very wealthy" (4.1.13).
- **HOOK@112:** Arjuna: "how will you cross this?" (4.1.16–18). Yudhiṣṭhira: "a brāhmaṇa named Kaṅka, skilled at dice" (4.1.20). Bhīma: Ballava, head of the kitchen (4.2.1–4).
- **HOOK@113:** Arjuna: "I will declare 'I am a ṣaṇḍhaka', for these great bowstring scars of mine are hard to hide (4.2.21). With bright earrings and braided hair, named Bṛhannaḍā" (4.2.22). Nakula: Granthika; Sahadeva: Tantipāla (4.3.2–10).
- **The sairandhrī:** Yudhiṣṭhira: "What work will Kṛṣṇā do?" (4.3.13–15). Draupadī: "I will call myself a sairandhrī… and go about self-guarded" (4.3.17).
- **Cut:** Dhaumya's rules as a 30-second montage ("seek the seat no one else wants", 4.4.9). Indrasena goes to Dvāravatī with the empty chariots (4.4.3). "No one but our mother Kuntī and the wise Vidura would tell us this" (4.4.45). "Putting Yājñasenī in front, the six set out" (4.4.49).
- **Not CE:** Urvaśī's curse as his reason (*0053, *0062); bangles to hide the scars (*0055); Kaṅka as an astrologer (*0023).
- **Notes from the screenplay (24 Dec):**
  - Five scenes, 4:00, 20 spoken lines, 50 pādas checked. Speech 70%. The sequence is told through hands: two pebbles, two scars, a queen's hard palms.
  - The place: the clearing one krośa from the hermitage (3.299.28), at dawn; the ten lands lie "around the Kurus" (4.1.9): they hide next door.
  - "Like Nala" (4.2.27): dice, kitchen, horses, sairandhrī are the household of Nala, divided (3.62.26; 3.64.2–3; 3.70.26). The match is our observation; the CE names Nala only in Arjuna's line.
  - Every cover story says "I was Yudhiṣṭhira's" (4.1.22; 4.2.7, 26; 4.9.8; 4.11.6).
  - The queen who was dragged by the hair chooses to dress hair (4.3.17; 2.60.22; then 4.15.7).
  - The rules as a rehearsal [DESIGN]: he gets up from the stone that is the king's seat; pay-off in B42 (4.65.3–6).
  - Six set out, Draupadī in front (4.4.49); the mirror is 17.1.23–30.
  - Nobody laughs at the word *ṣaṇḍhaka*. The name is Bṛhannaḍā.
  - Production: new `P2C05` S35–S39 (4:00); the old S35–S36 are now S40–S41. `P2C05` ≈90:00 – 118:30. Part 2 is 204:15.
- **Screenplay:** `../03_Screenplays/1B/B25_Paanch_Bhes.md` (v1, 24 Dec).

**B26 · The śamī; into Virāṭa's hall (1:55–2:01)**
- **QUIET@115:** Draupadī: "my weariness is great." Yudhiṣṭhira: "Dhanaṃjaya, lift Pāñcālī and carry her" (4.5.5–8).
- **HOOK@116 · The śamī,** the full scene the cold open showed (4.5.9–29):
  - "If even one of us is recognised, we must go back to the forest for twelve years" (4.5.11);
  - each bow is unstrung with its line; Gāṇḍīva, "with which he conquered gods, men and snakes on a single chariot" (4.5.16–17);
  - Nakula climbs; the corpse; "our mother, 180 years old" (4.5.28).
  - The five secret names: Jaya, Jayanta, Vijaya, Jayatsena, Jayadbala (4.5.30). The CE does not say which is whose.
- **Kaṅka in the hall:** golden, beryl-like dice wrapped in cloth, "like fire covered by ash" (4.6.1–3). Virāṭa: "He is no brāhmaṇa… he shines like Indra" (4.6.4–6). Yudhiṣṭhira: "I was formerly Yudhiṣṭhira's friend" (4.6.10). Virāṭa: "Kaṅka is lord in this land as I am" (4.6.13).
- **HOOK@118:**
  - Ballava, in black, with a ladle, a spoon and a black sword, unsheathed, without a scratch (4.7.1–2): "I know the curries King Yudhiṣṭhira himself used to taste" (4.7.7);
  - the sairandhrī: one very dirty black garment, hair hidden on her right (4.8.1–2). Sudeṣṇā: "Even the trees in my house seem to bow to you… as the female crab conceives her own death" (4.8.21–26). Draupadī: "My husbands are five young gandharvas" (4.8.27–28);
  - Sahadeva as Ariṣṭanemi, in cowherd's dress (4.9).
- **HOOK@119:** Bṛhannaḍā arrives; the ground shakes as he walks (4.10.1–2). Virāṭa: "Such men are never eunuchs, I feel" (4.10.7). Arjuna: "Know me as Bṛhannaḍā, a son or daughter without father or mother" (4.10.9). He teaches Uttarā and her friends (4.10.12).
- **Cut:** Virāṭa to Granthika: "How does that blameless Pāṇḍava live in the forest without his servants?" (4.11.11).
- **Not CE:** the Durgā hymn on the way in (App. 4A–4G); "Valala, a śūdra" (*0188).
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 6:00, 26 spoken lines, 51 pādas checked. Speech 63%.
  - **The king guesses right every time:** a lord of the earth (4.6.5), "you deserve the ocean-rimmed earth" (4.7.9 = 4.10.10, the same half-line), the look of its lord (4.9.6), "like a king" (4.11.10). The narrator answers him with the same word: *samudranemīpatayo ’tiduḥkhitāḥ* (4.11.13). So the sequence ends there, not on 4.11.11.
  - They tell the truth: "one who has lost everything he had" (4.6.7). The twins give the same half-verse as a reference (4.9.8, 4.11.6).
  - The śamī repeats the frames of the cold open, now with faces; the same Hindi; new are Bhīma's bow (4.5.20–21) and the five names (4.5.30).
  - The CE order at the king's door: Kaṅka, Ballava, the sairandhrī, Tantipāla, Bṛhannaḍā, Granthika.
  - Planted: the crab (4.8.26) and "that very night" (4.8.30) for B29; the names for B30; the tree for B37; the king's question (4.11.11) for B42.
  - Kīcaka is not in B26: he sees her ten months later (4.13.1–3).
  - Production: `P2C05` S40–S46 (6:00) replace the old S40–S41 (3:30). `P2C05` ≈90:00 – 121:00. Part 2 is 206:45.
- **Screenplay:** `../03_Screenplays/1B/B26_Virata_ki_Sabha.md` (v1, 24 Dec).

**B27 · How they lived; Jīmūta (2:01–2:04)**
- **See:** Kaṅka makes the courtiers play "like birds tied on a string" (4.12.4) and shares the winnings. Bhīma sells him the meats; Arjuna sells the worn clothes (4.12.5–9).
- **SET@122 · Jīmūta:** "in the fourth month", Brahmā's festival; one wrestler challenges all; Virāṭa makes his cook fight. Bhīma whirls him a hundred times and crushes him on the ground (4.12.12–24).
- **HOOK@123:** Virāṭa makes him fight tigers, lions and elephants, even among the women (4.12.27–28). Draupadī watches; this is set up for 4.18.2.
- **Not CE:** a festival of Paśupati (*0247); Kaṅka volunteering Ballava (App. 10).
- **Notes from the screenplay (24 Dec):**
  - Three scenes, 3:00, 11 spoken lines, 22 pādas checked. Speech 45%. Nobody on screen speaks: 4.12 has no conversation.
  - Birds and dice: 4.12.4 answers 3.58.13–15 (B10); the heart of the dice is Bṛhadaśva's gift (3.78.17).
  - "Whirled a hundred times": the same words for Jarāsaṃdha (2.22.6) and Jīmūta (4.12.23), so the same frame from above.
  - Bhīma's promise not to kill (4.2.6) breaks here, "only with pain" (4.12.17).
  - The market in the lane: they sell to one another, because they may not give (4.12.6–9).
  - The queen looks at the sairandhrī and not at the lion: from 4.18.2–6; the words come in B29.
  - A device for the months: charcoal strokes on the kitchen wall [DESIGN]: four here, ten in B28.
  - Production: new `P2C05` S47–S49 (3:00). `P2C05` ≈90:00 – 124:00. Part 2 is 209:45.
- **Screenplay:** `../03_Screenplays/1B/B27_Jimuta.md` (v1, 24 Dec).

**B28 · Kīcaka; the kick (2:04–2:09)**
- **QUIET@124:** "Ten months passed" (4.13.1). Kīcaka, the army commander, sees her (4.13.3–4).
- **HOOK@125:** Kīcaka: "She maddens me like wine by her scent" (4.13.5–9). Draupadī: "I am another man's wife… gandharvas are my husbands" (4.13.14–18).
- **HOOK@126:** Sudeṣṇā: "Go to Kīcaka's house and bring drink" (4.14.10). "I won't go" (4.14.11–15). The golden covered vessel (4.14.17). Her truth-oath (4.14.18). Sūrya sends an invisible rākṣasa to guard her (4.14.19–20).
- **SET@127 · The kick:**
  - Kīcaka seizes her right hand; she throws him down and runs to the hall (4.15.6);
  - he seizes her by the hair, throws her down and kicks her in front of the king (4.15.7); the rākṣasa hurls him away;
  - Bhīma grinds his teeth; Yudhiṣṭhira presses Bhīma's thumb with his own (4.15.10–12);
  - Draupadī: "bound by the noose of dharma… How can they bear it like eunuchs?" (4.15.15–22). Virāṭa: "what can I do?" (4.15.27).
- **TURN@128:** sweat on Yudhiṣṭhira's forehead (4.15.30). Kaṅka: "you run about like an actress" (4.15.33–34). Draupadī: "I am all too dharmic for those soft-hearted ones whose eldest is a dice-player" (4.15.35). Sudeṣṇā: "I will have Kīcaka killed if you wish." Draupadī: "Others will kill him" (4.15.40–41).
- **Not CE:** blood from her mouth (*0309); Kaṅka's "tree" line here (*0315, *0317). The CE "tree" line is in B32.
- **Notes from the screenplay (24 Dec):**
  - Six scenes, 5:00, 29 spoken lines, 58 pādas checked. Speech 79%.
  - Draupadī's refrain in Virāṭa's hall uses Bhīma's own words from the dice hall: 4.15.15 = 2.62.34; 4.15.19 = 2.62.36. The Hindi repeats A33. That she is answering him is our reading.
  - "As the king watched" (4.15.7) and the king's "out of my sight" (4.15.27).
  - Kaṅka's speech is a coded message: "your husbands do not see this as a time for anger"; it ends in a promise (4.15.33–34).
  - The kick is not shown: a shadow, a die, the faces. The Sun, who sent her guard (4.14.20), stands in the east door.
  - "This very day" (4.15.41): he dies in the night of the next day (4.21.7).
  - Production: `P2C06` S01–S02 (4:00) become S01–S06 (5:00); old S03–S15 are now S07–S19. `P2C06` ≈124:00 – 155:45. Part 2 is 210:45. "बृहन्नला" is now "बृहन्नडा" in `P2C06`.
- **Screenplay:** `../03_Screenplays/1B/B28_Kichaka.md` (v1, 24 Dec).

**B29 · Night: the kitchen (2:09–2:15)**
- **QUIET@129:** she bathes and weeps: "No one but Bhīma will do my heart's wish today" (4.16.1–4).
- **HOOK@130:** at night she wakes him "like a lioness waking a sleeping lion" (4.16.7): "Get up! Get up! Why do you lie there like a dead man, Bhīmasena?" (4.16.9). Bhīma: "I alone am to be trusted by you in all things" (4.16.15).
- **Her accusation:** "That the usher dragged me into the hall… that burns me" (4.17.2). "Blame your eldest brother, the evil gambler" (4.17.10); "now he calls himself Kaṅka" (4.17.22). The queen's gossip about the cook (4.18.3–7). Arjuna braided among the girls (4.18). Kuntī's words: "Look after Sahadeva… even at night" (4.18.28–29).
- **HOOK@133 · The hands:** "In sairandhrī's dress I am Sudeṣṇā's toilet-attendant" (4.19.1). She shows her two callused hands (4.19.23): "the Matsya likes no sandal ground by anyone else" (4.19.25). Bhīma takes them to his face and weeps (4.19.29–30).
- **TURN@134:** Bhīma: "Shame on my arm-strength… Dharmarāja stopped me with a sidelong glance (4.20.1–2). Bear it a month and a half more" (4.20.13). Draupadī: "If the sun rises on him alive, I will mix poison and drink it" (4.20.33). Bhīma embraces her and thinks of Kīcaka, licking the corners of his mouth (4.20.34).
- **Not CE:** "may no woman bear such a son" and "the eldest is the disgrace of the family" (*0358, *0359).
- **Notes from the screenplay (24 Dec):**
  - Six scenes, 6:00, 33 spoken lines, 66 pādas checked. Speech 74%; seventeen seconds without a word at the hands.
  - Bhīma's first line (4.20.1) is Draupadī's own reproach from Kāmyaka (3.13.59, 70; B05). In B28 she gave him back his words; here he gives back hers. The link is our reading.
  - Kuntī's words about Sahadeva (4.18.29) were really said at the farewell (2.70.8, A35).
  - The usher (4.17.2) against Duḥśāsana (2.60.22): a CE knot; *0354 repairs it.
  - What the queen said behind her hand in B27 is heard now (4.18.5).
  - Memories are finished shots, not new pictures (Continuity Bible 07, R1).
  - Not CE as well: "I have five husbands, so my grief has no end" (*0386); "I had looked at a tree" (*0394); Sāvitrī and Damayantī in Bhīma's list (*0401, *0402).
  - Bhīma's plan for the dance hall (4.21.1–5) belongs to B30.
  - Production: `P2C06` old S07 (3:00) becomes S07–S12 (6:00); old S08–S19 are now S13–S24. `P2C06` ≈124:00 – 158:45. Part 2 is 213:45.
- **Screenplay:** `../03_Screenplays/1B/B29_Rasoi_Ki_Raat.md` (v1, 24 Dec).

**B30 · The dance hall; the hundred and five (2:15–2:22)**
- **HOOK@135:** Bhīma: "In the dance hall… there I will show him his dead forefathers" (4.21.2–4). Next morning Kīcaka: "He is king of the Matsyas only in name; I am the real king" (4.21.7–9). Draupadī: "go to the dance hall in the dark" (4.21.16–17).
- **The waiting:** half a day feels like a month (4.21.18). Kīcaka adorns himself, his beauty blazing "like a lamp's wick just before it goes out" (4.21.19–23). Bhīma: "I will kill Kīcaka as Indra killed Vṛtra" (4.21.32).
- **SET@137 · The fight:**
  - Bhīma waits "like a lion waiting for a deer" (4.21.38); "the sūta touched Death lying on the bed" (4.21.42);
  - Kīcaka: "no man is as handsome as you." Bhīma: "But a touch like this you have never felt before" (4.21.43–46);
  - Kīcaka throws Bhīma down with his knees; Bhīma springs up "like a snake struck with a stick" (4.21.50–51). Give Kīcaka his real moment.
- **HOOK@138:** "Come, Pāñcālī, see what has become of this lecher" (4.21.60–61). The torches: "Where is his neck, his feet, his hands, his head?" (4.21.65–67).
- **HOOK@139:** they bind her for his pyre. Draupadī: "Jaya, Jayanta, Vijaya, Jayatsena, Jayadbala — let them hear my voice" (4.22.11–14). This pays off the secret names.
- **SET@140:** he leaps out, not by the door, tears up a tree from beside the rampart and charges (4.22.17–19). "The gandharva comes with a tree raised!" (4.22.21). He sends 105 of them to Yama's house (4.22.25).
- **QUIET@141:** the city is afraid. Virāṭa: "Tell the sairandhrī from me: go wherever you like" (4.23.8–10). At the kitchen door: "Homage to the gandharva king who freed me" (4.23.14–15). Bṛhannaḍā: "How were you freed?" (4.23.20). Draupadī: "Let the king bear with me for just thirteen days" (4.23.27).
- **Not CE:** strangling or a fist-blow (App. 24, App. 25); a fire lit to show the body (*0449).
- **Notes from the screenplay (24 Dec):**
  - Nine scenes, 7:00, 35 spoken lines, 69 pādas checked. Speech 66%; thirty-seven seconds without a word in the fight.
  - *Parāmr̥śat*, "touched, seized": her hand, her hair, Death (4.15.6; 4.15.7; 4.21.42).
  - Bhīma and Kīcaka both say "so I will do, as you say" (4.21.1, 14, 36), and Draupadī traps Kīcaka with Bhīma's own sentence (4.21.3 = 4.21.16).
  - "Lord of the army" (4.21.9) becomes the king's title only after Kīcaka is dead (4.23.6).
  - She washes with the same half-verse after the kick and after the pyre (4.16.2 = 4.23.12). The dance hall of the night is the dance hall of the morning (4.23.17).
  - The body is never shown: a wall of ankle-bells [DESIGN], her face, the torches.
  - Not CE as well: Virāṭa's warning (App. 22); a white cloth (*0436); a woman's dress; a drum to cover the noise; the queen's reproach (*0490–*0491).
  - Bhīma changes his dress before the tree (4.22.17): new look BHM_W.
  - Production: `P2C06` old S13–S14 (4:15) become S13–S21 (7:00); old S15–S24 are now S22–S31. `P2C06` ≈124:00 – 161:30. Part 2 is 216:30.
- **Screenplay:** `../03_Screenplays/1B/B30_Nrityashala.md` (v1, 24 Dec).

**B31 · The Kuru council (2:22–2:26)**
- **HOOK@142:** the spies: "they have vanished" (4.24.9–13), "and good news: Kīcaka… is dead". The caption for VI-05-01: "killed by gandharvas".
- **The council:** Duryodhana: "Little of the time is left" (4.25.2–3). Karṇa: sharper spies (4.25.8–12). Droṇa: "Such men do not perish" (4.26.1–6).
- **HOOK@144:** Bhīṣma: "Where King Yudhiṣṭhira is, the people will be without envy… the rain-god will rain well" (4.27.12–25). He describes the Matsya land without naming it. Kṛpa: "Know your own strength" (4.28).
- **TURN@145:** Suśarman of Trigarta: "With Kīcaka dead, Virāṭa is without support; let us take his cattle" (4.29.1–6). Karṇa: "They are lost, or gone to Yama's house" (4.29.14–19). Duryodhana: "Suśarman goes first; we follow a day later" (4.29.20–26).
- **Not CE:** Duryodhana working out that the sairandhrī is Draupadī (App. 27–28).
- **Notes from the screenplay (24 Dec):**
  - Four scenes, 4:00, 24 spoken lines, 54 pādas checked. Speech 81%: so Bhīṣma's speech is laid over the land he describes.
  - *Yatra rājā yudhiṣṭhiraḥ*, "where King Yudhiṣṭhira is": six times in 4.27; before that only in 4.15.6, when Draupadī runs to the hall. On "fear will not enter there" (4.27.17) the film shows that run again.
  - The land Bhīṣma describes (crops, cows) is the land Suśarman and Duryodhana want to rob (4.29.8, 10, 24, 26). Nobody in the hall notices.
  - Droṇa's "waiting for the rising of their time" (4.26.6) is Draupadī's word in the kitchen (4.19.7).
  - The empty chariots of B25 have misled the spies (4.4.3; 4.24.15).
  - Not CE as well: Bhīṣma's "where dharma is, there is victory" (*0532); "kings see by their spies" (*0522).
  - [DESIGN]: a map of sand; a sinking-bowl clock, which comes back in B36 (4.47).
  - Production: `P2C06` old S22 (1:00) becomes S22–S25 (4:00); old S23–S31 are now S26–S34. `P2C06` ≈124:00 – 164:30. Part 2 is 219:30.
- **Screenplay:** `../03_Screenplays/1B/B31_Kuru_Sabha.md` (v1, 24 Dec).

### Act V · The cattle raid (2:26–3:13)

**B32 · The Trigarta battle (2:26–2:31)**
- **HOOK@146:** a cowherd in the hall: "The Trigartas are driving off hundreds of thousands of your cattle" (4.30.4–7). The armour roll-call (4.30.10–14). Virāṭa: "Men with such limbs surely fight" (4.30.19–21). Arjuna stays behind (4.30.25).
- **The battle at sunset:** arrows hide the sun; blood settles the dust (4.31.2–14).
- **HOOK@148:** moonrise. Suśarman takes Virāṭa alive and carries him off "like a weeping bride" (4.32.4–9).
- **HOOK@149 · "Let the tree be":** Yudhiṣṭhira: "Free him, Bhīma." Bhīma: "This great tree stands like a mace; I'll tear it up" (4.32.16). Yudhiṣṭhira: "If you do superhuman deeds with a tree, people will know: 'that is Bhīma'. Take a human weapon" (4.32.17–19).
- **SET@150:** Bhīma pulls Suśarman's charioteer down (4.32.28–29). Virāṭa jumps down, grabs Suśarman's own mace and strikes him: "though old, he moved about, mace in hand, like a young man" (4.32.31). Bhīma seizes Suśarman "like a lion seizing a small deer" (4.32.32). Virāṭa: "you are all lords of the Matsyas" (4.32.36–39).
- **Not CE:** Bhīma kicking Suśarman's head (*0602–*0606); Suśarman's release (App. 32). The CE does not tell the release.
- **Notes from the screenplay (24 Dec):**
  - Six scenes, 5:00, 16 spoken lines, 44 pādas checked. Speech 52%: it is a battle.
  - *Rudatī*, "weeping", stands five times in the Virāṭa Parva: four times for Draupadī, once for this king, who had not helped her (4.15.13; 4.32.9). *Parāmr̥ṣṭaḥ* (4.32.12) is the word for Kīcaka's hand. The film uses the frame of the kick again, against the moon, and says nothing.
  - "We lived happily… the debt of that stay… nothing rash… people will know" (4.32.13, 18) is the talk of Ekacakrā over again (1.150.5, 13, 20, 27), with Yudhiṣṭhira in his mother's place.
  - Superhuman deeds are forbidden (4.32.18) and praised the same night (4.32.36).
  - The only advice he gives the king: freedom from cruelty (4.32.47), the answer of the lake (3.297.55, 71).
  - The victory is proclaimed towards the same sunrise that the Kurus had fixed for their raid (4.32.50; 4.42.11).
  - Not CE as well: Kaṅka's "fourfold weapon" (*0559); headless fighters (App. 30); "a śūdra has saved me" (App. 33).
  - Production: `P2C06` old S26 (1:15) becomes S26–S31 (5:00); old S27–S34 are now S32–S39. `P2C06` ≈124:00 – 168:15. Part 2 is 223:15.
- **Screenplay:** `../03_Screenplays/1B/B32_Trigarta_Yuddh.md` (v1, 24 Dec).

**B33 · Uttara and Bṛhannaḍā (2:31–2:37)**
- **HOOK@151:** the Kuru raid from the north. The herdsman finds Prince Bhūmiṃjaya among the women: "The king left you as guardian of the empty city" (4.33.10–11).
- **HOOK@152:** Uttara: "I'd follow the cattle today — if only I had a charioteer" (4.34.1–2). Draupadī cannot bear it and comes forward, as if shy (4.34.10–11): "That young man known as Bṛhannaḍā was Pārtha's charioteer" (4.34.12–15). In the CE she acts on her own.
- **QUIET@153 · The comedy:** Uttarā: "Be my brother's charioteer" (4.35.1–7). Bṛhannaḍā throws the armour upward and pulls it on as if he did not know how; the girls laugh (4.35.17–19). The girls: "Bring us fine colourful cloths for our dolls" (4.35.22–23).
- **HOOK@154:** near the cremation ground they see the Kuru army, roaring like the sea (4.36.4–8). Uttara: "my hair is standing on end… turn back, Bṛhannaḍā" (4.36.9–16).
- **HOOK@155:** he jumps down and runs (4.36.25). Arjuna runs after him, shaking his long braid and two red garments (4.36.27). The Kurus: "Something like a man, something like a woman… This is none but Dhanaṃjaya" (4.36.29–32).
- **Cut:** after a hundred paces Arjuna catches him by the hair (4.36.37). Uttara: "a hundred niṣkas of gold… let me go!" (4.36.38–40). Arjuna, laughing: "If you don't dare fight, hold my horses" (4.36.42–45).
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 6:00, 30 spoken lines, 81 pādas checked. Speech 80%: it is a comedy of talk.
  - The verb "to laugh" runs through 4.35–4.36 seven times: Arjuna laughs three times, is laughed at twice, and twice laughter is what the prince fears.
  - Uttara wants the Kurus to ask, "is this not Arjuna himself?" (4.34.9). They do, about the man running behind him (4.36.30–32).
  - Draupadī tells the plain truth (4.34.12–15). At Khāṇḍava the CE names no charioteer (1.217.1).
  - *Keśapakṣe parāmr̥śat* (4.36.37) is Kīcaka's act (4.15.7) with the opposite end: "do not be afraid" (4.36.44).
  - The month-long war (4.34.3) is a duration, not a date.
  - Not CE as well: "I will not speak to a klība" (*0626–*0628); Droṇa, Karṇa, Duryodhana speaking here (*0660–*0666).
  - Production: `P2C06` old S32–S33 (3:15) become S32–S38 (6:00); old S34–S39 are now S39–S44. `P2C06` ≈124:00 – 171:00. Part 2 is 226:00.
- **Screenplay:** `../03_Screenplays/1B/B33_Uttar_aur_Brihannada.md` (v1, 24 Dec).

**B34 · The śamī: "I am Arjuna" (2:37–2:44)**
- **HOOK@157:** Droṇa reads the omens: "This is the great archer in a eunuch's dress — Pārtha, no doubt" (4.37.3–8). Karṇa: "Arjuna isn't a sixteenth part of me" (4.37.13). Duryodhana: "If this is Pārtha… they will wander twelve more years" (4.37.14–15).
- **HOOK@158:** the cold-open tree returns. Uttara: "We've heard a corpse is tied in this tree" (4.38.9–11). He climbs; a radiance comes out of the bows "like planets rising" (4.38.17–18).
- **"This is Gāṇḍīva":** "Brahmā held it a thousand years… and Pārtha sixty-five years" (4.38.41). Sixty-five years is Gāṇḍīva's time with Pārtha in all, not his age now.
- **TURN@160:** "I am Arjuna Pārtha. The courtier is Yudhiṣṭhira. Ballava… is Bhīmasena…" (4.39.1–6).
- **The ten names, and the vow:** "Tell me Pārtha's ten names" (4.39.7). Uttara: "I think you are the trident-bearer in a klība's dress" (4.40.9–11). Arjuna: "By order of my eldest brother I am keeping this vow for a year — brahmacarya. I am not a klība" (4.40.12–13).
- **SET@162 (10) · Gāṇḍīva strung:** he takes off the bracelets, puts on arm-guards, ties up his curly black hair with a white cloth, strings Gāṇḍīva and twangs it (4.40.23–24).
- **HOOK@163:** the lion banner comes down; the golden banner marked with a monkey goes up (4.41.1–4). He blows his great conch: the horses sink to their knees, and Uttara sits down on the floor (4.41.7–8). "Don't be afraid — you are a kṣatriya" (4.41.9–10).
- **Not CE:** Urvaśī's curse (*0757–*0758); the weapons appearing in person (*0764–*0766); the conch named here (*0783); Hanumān named on the banner.
- **Notes from the screenplay (24 Dec):**
  - Eight scenes, 7:00, 28 spoken lines, 91 pādas checked. B34 ends with 4.41.18; Droṇa's "no other than Savyasācin" (4.41.19–23) opens B35.
  - **A small Gītā before the Gītā, with the places changed:** *visr̥jya saśaraṁ* (4.36.25; 6.23.47: only these two in the CE), *rathopastha upāviśat* (4.41.8; 6.23.47), *viṣīdasi* (4.41.10; 6.24.1), "forgive what I said in ignorance" (4.39.22; 6.33.41–42), *klībatvam* and *klaibyam* (4.40.10; 6.24.3). Locked for Film 2A: `P2C06S46-05`, and the Hindi words "रथ की गोद" and "विषाद".
  - "I am not a klība" (4.40.13) answers Duḥśāsana (2.68.10, A35) and Draupadī (4.15.21, B28). What Virāṭa asked for on the first day (4.10.5–7) happens in 4.40.23–4.41.6.
  - "There is no body here" (4.38.12): the ropes on the trunk are empty [DESIGN]; the CE does not say what became of the body of 4.5.27.
  - Not CE as well: the vow about Yudhiṣṭhira's blood here (*0741); an eleventh name (App. I No. 37); earrings taken off or put on (*0763).
  - Production: `P2C06` old S39 (2:45) becomes S39–S46 (7:00); old S40–S44 are now S47–S51. `P2C06` ≈124:00 – 175:15. Part 2 is 230:15.
- **Screenplay:** `../03_Screenplays/1B/B34_Main_Arjun_Hoon.md` (v1, 24 Dec).

**B35 · The Kuru quarrel; the count (2:44–2:48)**
- **HOOK@164:** Droṇa: "this is no other than Savyasācin" (4.41.19). Duryodhana: "The thirteenth year is not yet complete" (4.42.1–5), and "put the ācārya at the back" (4.42.18–19).
- **HOOK@165:**
  - Karṇa: "I'll hold him back as the shore holds the sea" (4.43.1–2);
  - Kṛpa: "What have you ever done alone, Karṇa?" (4.44);
  - Aśvatthāman: "Fire cooks without speaking… Gāṇḍīva does not throw dice" (4.45).
- **The peace:** Bhīṣma makes peace among them (4.46.1–6). Droṇa: "If the forest term were not complete, Dhanaṃjaya would not show himself" (4.46.16).
- **QUIET@167 · The count:** Bhīṣma: "For the thirteen years the excess is five months and twelve nights" (4.47.4). "They have done exactly what they promised" (4.47.5). Duryodhana: "I will not give the kingdom" (4.47.15). Bhīṣma divides the army (4.47.16–17).
- **Not CE:** Karṇa as the one who attacks Droṇa (*0810). In the CE it is Duryodhana.
- **Notes from the screenplay (24 Dec):**
  - Six scenes, 4:00, 17 spoken lines, 59 pādas checked. Speech 81%: a quarrel, with a dot of gold growing in the dust behind it [BRIDGE].
  - "Gāṇḍīva does not throw dice, no kṛta and no dvāpara" (4.45.23) answers Śakuni (2.51.3, A31) and comes back in 5.140.7–15.
  - *Ṣaḍ rathāḥ* (4.44.21) are the same words as for the six round Abhimanyu (7.45.19): `P2C06S49-05` is locked for Film 2B.
  - Kṛpa's list is what the two films have shown; "a fire in a well" is Draupadī's image (4.18.10, B29).
  - The narrator had already said that the thirteenth year was over (4.30.2–3).
  - Not CE as well: Karṇa's insult to Kṛpa (App. I No. 41), the drawn swords (App. I No. 42), "not even a village" (*0859).
  - Production: `P2C06` old S47 (1:30) becomes S47–S52 (4:00) and S53 (0:30, the salute, kept for B36); old S48–S51 are now S54–S57. `P2C06` ≈124:00 – 178:15. Part 2 is 233:15.
- **Screenplay:** `../03_Screenplays/1B/B35_Kuru_Ka_Jhagda.md` (v1, 24 Dec).

**B36 · Two arrows at the guru's feet (2:48–2:53)**
- **HOOK@168:** the chariot's roar; the banner-top; Gāṇḍīva's sound (4.48.1–2).
- **HOOK@169:** Droṇa: "These two arrows have landed together at my feet, and two more have passed me, brushing my ears" (4.48.6–7). The salute goes to Droṇa only.
- **SET@170:** Arjuna: "there is no fight without the prize" (4.48.12). He blows the conch and twangs the bow; the cows raise their tails, bellow, turn back and head south (4.48.21–23). The sound alone turns them.
- **SET@171:** Arjuna kills the red horses of Karṇa's brother and cuts off Saṃgrāmajit's head with one arrow (4.49.18). Karṇa strikes back and is pierced; he leaves the field (4.49.19–23). This is his first defeat.
- **HOOK@172:** Arjuna names the banners: "The golden water-pot on the banner is the ācārya Droṇa: go round him keeping him on your right" (4.50.6–7). Śakra arrives on the vimāna Sudarśana with the gods to watch (4.51.3–5).
- **Not CE:** arrow-salutes to Bhīṣma and Kṛpa too (*0871–*0872); Pāṇḍu watching from a vimāna (*0917).
- **Notes from the screenplay (24 Dec):**
  - Six scenes, 5:00, 13 spoken lines, 56 pādas checked. Speech 62%: action, with one quiet human thing in each scene. CE 4.48.1–4.51.17: the gods close the sequence.
  - "Hold the horses… while I look" (4.48.8) is the seed of 6.23.21–22: `P2C06S54-01` is locked for Film 2A.
  - "Go round him" (4.50.7) comes back in 7.66.31–33.
  - The dead young men (4.49.15) are in the narrator's words, without music and without a wound; Uttara sees them.
  - "Like a boat" is spoken by Droṇa (4.48.17); Ganguli gives the speech to Kṛpa.
  - *Kirīṭin* is a name here; no crown on ARJ_X. Vikarṇa: look VIK_Z again.
  - Production: `P2C06` old S53 (0:30) and the first two shots of old S54 become S53–S58 (5:00); the rest of old S54 is S59 (3:15, for B37 and B38); old S55–S57 are now S60–S62. `P2C06` ≈124:00 – 182:30. Part 2 is 237:30.
- **Screenplay:** `../03_Screenplays/1B/B36_Do_Baan.md` (v1, 24 Dec).

**B37 · Kṛpa, Droṇa, Aśvatthāman, Karṇa (2:53–3:00)**
- **HOOK@173 · Kṛpa:** thrown from his place by his rearing horses; Arjuna does not strike him (4.52.8–10). His armour is broken without hurting his body, "like a snake that has shed its skin" (4.52.11–14). The thirteen arrows (4.52.18–23).
- **QUIET@174:** Arjuna, smiling, brings his chariot up to Droṇa and salutes him: "Don't be angry with us. I will strike you only after you strike first" (4.53.14–17).
- **SET@176 · Guru and pupil:** "Who but Phalguna could fight Droṇa? Terrible is this kṣatriya dharma — he fought his own guru!" (4.53.23). A voice in the sky: "Droṇa has done something hard — he has fought Arjuna" (4.53.55–56).
- **QUIET@177:** Arjuna turns towards Aśvatthāman and leaves Droṇa a gap to withdraw (4.53.68–69).
- **HOOK@178:** Aśvatthāman cuts Gāṇḍīva's string with a razor-arrow; the gods praise the feat (4.54.6). Arjuna laughs aloud and strings a new one (4.54.8).
- **SET@179 · Karṇa, the second time:**
  - Arjuna: "Karṇa, what you boasted so much in the hall… that moment is here" (4.55.1); "Because you watched Pāñcālī tormented in the hall… take the full fruit of it today" (4.55.4);
  - Karṇa: "Do in deeds what you say in words" (4.55.7); "If you really lived in the forest as agreed… you now want to break the agreement" (4.55.10);
  - Arjuna: "Just now you ran from battle with me… your younger brother was killed" (4.55.13–14);
  - Karṇa hits Arjuna in the hand and his grip loosens (4.55.19). A blazing arrow breaks Karṇa's armour and enters his chest; he leaves the battle (4.55.23–25).
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 7:00, 11 spoken lines, 36 pādas checked. Speech 34%. Four duels, four different Arjunas: respect (Kṛpa), love (Droṇa), joy (Aśvatthāman), thirteen years (Karṇa).
  - The string of Gāṇḍīva is cut three times in the epic (4.54.6; 7.66.12; 8.66.53): `P2C06S63-04` is locked for Film 3A. "You first" comes back in 7.66.1–5.
  - Kṛpa without his armour is a new look, KRP_X. The voices in the sky praise Droṇa (VOX_24).
  - 4.55.17 does not say whose horses and arms are hit; both sides are shown.
  - Karṇa's boast "in the middle of the hall" (4.55.1) has no line of its own in 2.61–2.64: no flashback.
  - Production: `P2C06` old S59 (3:15) becomes S59–S65 (7:00) and S66 (1:00: Bhīṣma, Duryodhana, until B38); old S60–S62 are now S67–S69. `P2C06` ≈124:00 – 187:15. Part 2 is 242:15.
- **Screenplay:** `../03_Screenplays/1B/B37_Pehle_Aap.md` (v1, 24 Dec).

**B38 · Bhīṣma (3:00–3:05)**
- **HOOK@180:** Arjuna: "Take me to the division where the golden palm stands… they will wonder: 'Is he shooting with the right hand or the left?'" (4.56.1–4). Duḥśāsana, Vikarṇa, Duḥsaha and Viviṃśati are routed (4.56.18–27).
- **HOOK@181:** "Held back for ten years and three, the Pāṇḍava released the terrible fire of his anger" (4.57.14). The river of blood (4.57.17–18).
- **HOOK@182:** they surround him; he laughs and fits the aindra weapon to Gāṇḍīva (4.58.8).
- **Bhīṣma and Arjuna:** the white umbrella; Bhīṣma's eight arrows strike the monkey on the banner (4.59.6–7); the umbrella is cut (4.59.8). "The Pāṇḍava outdid Bhīṣma and Bhīṣma outdid the Pāṇḍava" (4.59.26–29). Citrasena to Indra: "Men would not believe this" (4.59.33–36).
- **SET@184 (10):** Bhīṣma strikes him in the left side (4.59.40). Bībhatsu laughs, cuts Bhīṣma's bow and pierces his chest with ten arrows (4.59.41–42). Bhīṣma holds on to the chariot-pole a long time; his charioteer carries him away (4.59.43–44).
- **Not CE:** an arrow in Bhīṣma's forehead (*1028); Vṛṣasena attacking first (App. 50).
- **Notes from the screenplay (24 Dec):**
  - Six scenes, 5:00, 10 spoken lines, 27 pādas checked. Speech 37%. The question of the first scene ("right hand or left?", 4.56.4) is answered in the last one: Bhīṣma hits the left side of Savyasācin (4.59.40).
  - "Well done, Pārtha!" (4.59.22) and the bow strung in the blink of an eye (4.59.25) come back in 6.55.52–55 and 6.102.43–46: `P2C06S70-09` and `-10` are locked for Film 2A.
  - Only peace (*śāntiparāḥ*): 4.57.15, 4.58.12, 4.61.11.
  - Ganguli has no text for 4.58, and leaves out the thirteen years of 4.57.14: the QR video must show the Sanskrit.
  - Duryodhana's own duel (4.60) belongs to B39; `00_STORY_YEARS.md` is corrected.
  - Production: `P2C06` old S66 (1:00) becomes S66–S71 (5:00) and S72 (0:30: Duryodhana, until B39); old S67–S69 are now S73–S75. `P2C06` ≈124:00 – 191:45. Part 2 is 246:45.
- **Screenplay:** `../03_Screenplays/1B/B38_Dahine_Ya_Bayen.md` (v1, 24 Dec).

**B39 · The stupefier; the cloths (3:05–3:09)**
- **HOOK@185:** Duryodhana shoots Arjuna in the middle of the forehead; the blood streams like a garland of golden flowers (4.60.2–4). Arjuna pierces his chest; he flees (4.60.12–15). "No drums beat for you as you leave the field" (4.60.16).
- **HOOK@186:** stung, Duryodhana turns back; Karṇa, wounded, comes up on his right; Bhīṣma guards him (4.61.1–4).
- **QUIET@187:** Arjuna blows the conch with the saṃmohana weapon; the Kuru heroes drop their bows and fall still (4.61.8–11). In the silence: "Take the white cloths of the ācārya and Śāradvata, Karṇa's yellow cloth, and the blue cloths of Drauṇi and the king… Keep Bhīṣma's horses on your left" (4.61.12–14).
- **HOOK@188:** Duryodhana: "Tie him up!" Bhīṣma, laughing: "Bībhatsu does no cruel deed… that is why we were not all killed" (4.61.19–22). Arjuna bows his head to Bhīṣma and Droṇa (4.61.26), cuts Duryodhana's jewelled crown (4.61.27) and blows Devadatta (4.61.28).
- **Not CE:** shaving heads and beards, stripping the warriors (App. 56, *1037, *1038). The CE has five cloths, colour by colour.
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 4:00, 9 spoken lines, 40 pādas checked. Speech 45%.
  - The five cloths come back twice in the war: Bhīṣma (6.94.9) and Karṇa himself (8.57.46). `P2C06S76-06` is locked for that.
  - The sleeping enemy: here Aśvatthāman stands senseless and loses one cloth; in Parva 10 he kills sleeping men, against Kṛpa's words (10.5.9). `P2C06S76-07` is locked.
  - Two names in one hour: "Duryodhana" is empty (4.60.18), "Bībhatsu" is true (4.61.21; 4.39.16).
  - Bhīṣma knows the counter because he has such weapons himself (5.184.11–15; 5.186.1–7: Film 2A).
  - In the morning the boy ran away with *praskandya* (4.36.25), and Arjuna jumped after him with *avaplutya* (4.36.27); now the boy has Arjuna's verb (4.61.15).
  - Production: `P2C06` old S72 (0:30) and S73 (2:00) become S72–S78 (4:00); old S74, S75 are now S79, S80. `P2C06` ≈124:00 – 193:15. Part 2 is 248:15.
- **Screenplay:** `../03_Screenplays/1B/B39_Paanch_Vastra.md` (v1, 24 Dec).

**B40 · The return; the die (3:09–3:13)**
- **QUIET@189:** Kuru soldiers come out of the forest, hair loose, hands folded. Arjuna: "Go safely; don't be afraid at all" (4.62.5). Rest the horses; go home in the afternoon (4.62.9).
- **HOOK@190:** Virāṭa is back with the four. "With a eunuch for his charioteer…" (4.63.9–13). Yudhiṣṭhira, laughing: "If Bṛhannaḍā is his charioteer, the enemy won't take your cows today" (4.63.15–16).
- **HOOK@191 · The die:**
  - Virāṭa: "Bring the dice, sairandhrī!" (4.63.29). Kaṅka: "You have heard of Yudhiṣṭhira… That's why I don't like dicing" (4.63.33–35);
  - "See — my son beat such Kurus!" "How could he not win, whose charioteer is Bṛhannaḍā?" (4.63.36–37);
  - Virāṭa strikes him in the face with a die: "Not so!" (4.63.44). Blood comes from his nose; he catches it in his two hands before it can reach the ground (4.63.45); Draupadī brings a vessel (4.63.47).
- **HOOK@192:** Yudhiṣṭhira whispers: "Let Uttara come in alone. Bṛhannaḍā must not be let in" (4.63.52). Uttara: "King, who struck him?" (4.64.3). Yudhiṣṭhira: "If this blood from my nose had fallen on the ground, you would surely have perished" (4.64.8). Uttara: "A god's son did it all" (4.64.19); "I think he'll appear tomorrow or the day after" (4.64.32). The cloths go to Uttarā (4.64.34–35).
- **[BRIDGE]:** how Arjuna becomes Bṛhannaḍā again before 4.64.10 is not told. Show only a cut. The weapons going back to the śamī is not CE (*1059).
- **Not CE:** "twelve years of drought for each drop" (*1091, App. 58).
- **Notes from the screenplay (24 Dec):**
  - Eight scenes, 4:00, 22 short lines, 81 pādas checked. Speech 64%.
  - "To play" (*devitavyam*) stands in the CE only twice, both times in Yudhiṣṭhira's mouth: before the second game (2.67.3) and here with "not" (4.63.30).
  - Four times "Bṛhannaḍā" (4.63.15, 21, 37, 42); the fifth time "she must not be let in" (4.63.52).
  - The same words for two victories: Yudhiṣṭhira to Virāṭa (4.32.47), Arjuna to Uttara (4.62.10).
  - The king strikes the man whom he wanted to consecrate the day before (4.32.42).
  - `P2C06S83-02` (the look) is locked.
  - Production: `P2C06` old S79 (2:15) becomes S79–S86 (4:00); old S80 is now S87. `P2C06` ≈124:00 – 195:00. Part 2 is 250:00.
- **Screenplay:** `../03_Screenplays/1B/B40_Khoon_Ki_Boond.md` (v1, 24 Dec).

### Act VI · The masks come off (3:13–3:20)

**B41 · "This is Yudhiṣṭhira" (3:13–3:16)**
- **HOOK@193:** on the third day the five, bathed, in white, their vow completed, sit on the seats of kings "like fires on their altars" (4.65.1–3). Virāṭa: "You — a dice-thrower I made my courtier — why are you sitting on the royal throne?" (4.65.4–6).
- **SET@194 (10):** Arjuna, smiling: "He deserves to sit even on Indra's throne. This is the bull of the Kurus, Kuntī's son Yudhiṣṭhira" (4.65.8–10).
- **HOOK@195:** Arjuna names them all (4.66.3–9): "This sairandhrī is Draupadī, for whose sake the Kīcakas were killed. We lived happily in your house, our unknown dwelling, like beings in the womb" (4.66.8–10). Virāṭa hands over the kingdom, the rod and the treasury (4.66.21). Arjuna: "I accept your daughter as my daughter-in-law" (4.66.29).
- **Notes from the screenplay (24 Dec):**
  - Seven scenes, 3:00, 17 lines, 68 pādas checked. Speech 72%.
  - Arjuna's list in the hall (4.65.9–20) is Draupadī's list in the kitchen (4.17.15–25, B29), said aloud. The shadows of elephants come back (`P2C06S09-07` → `P2C06S88-05`).
  - He who says "even on Indra's seat" has sat on it (3.44.22, B09).
  - Yudhiṣṭhira does not speak: 4.64.9 is his last line in the parvan. He looks once (4.66.28).
  - All five in white (4.65.1): four new looks for this morning.
  - Production: `P2C06` old S87 (2:00) becomes S87–S93 (3:00); S94 (0:40) keeps the rest of the old scene for B42. `P2C06` ≈124:00 – 196:40. Part 2 is 251:40.
- **Screenplay:** `../03_Screenplays/1B/B41_Ye_Yudhishthira_Hain.md` (v1, 24 Dec).

**B42 · Uttarā; Upaplavya; the wedding (3:16–3:20)**
- **QUIET@196:** Virāṭa: "Why don't you want to take my daughter as your wife?" (4.67.1). Arjuna: "in private and in public she trusted me as a father… I fear slander. I take Uttarā as my daughter-in-law" (4.67.2–7).
- **HOOK@197 · Upaplavya:** the allies gather (4.67.13–18): Kāśi and Śaibya, Drupada, Draupadī's sons, Śikhaṇḍin, Dhṛṣṭadyumna. Kṛṣṇa comes in a forest garland with Balarāma, bringing Abhimanyu with his mother (4.67.20–21). Indrasena comes with the chariots (4.67.22).
- **HOOK@199 · The wedding:** conches and drums (4.67.26). The Matsya ladies come, led by Sudeṣṇā, but Kṛṣṇā outshines them all (4.67.29–31). Dhanaṃjaya accepts Uttarā for his son Saubhadra (4.67.32).
- **END@200:** the Matsya city shines like a great festival (4.67.38). The last image: the gathered army.
- **Not CE:** Duryodhana's messenger, "Pārtha was seen — go back to the forest" (App. 60); Virāṭa pouring water into Pārtha's hand (*1161).
- **Notes from the screenplay (24 Dec):**
  - Six scenes, 4:00, 18 lines, 95 pādas checked. Speech 70%.
  - "Ten thousand elephants" for the third time: pots (4.17.15, B29), shadows (4.65.11, B41), the elephants themselves (4.67.23).
  - The last word of the parvan, *bharatarṣabha*, is said to Janamejaya, the grandson of Abhimanyu and Uttarā (1.90.90–93): one shot of his face.
  - Two children: no touch, no glance. Kṛṣṇa's eyes know (11.20.26: "six months").
  - Production: `P2C06` S94–S99. The old wedding scene has left `P2C07`; its S01 is now "four dawns later" (5.1.1), 0:20. **`P2C01`–`P2C06` = 200:00 = Film 1B.** Part 2 is 253:20.
- **Screenplay:** `../03_Screenplays/1B/B42_Uttara_Ka_Vivah.md` (v1, 24 Dec). **Film 1B is written.**

## 5. Character introduction plan

These are the faces new in 1B. Those carded in 1A keep their 1A card. Each name card appears the first time the character is seen as an adult or on a speaking entrance. The marker is a CE detail that makes the face easy to find again.

| Character | First on screen | Introducing deed | Name card | CE marker |
|---|---|---|---|---|
| Sūrya | B02 · VA-01-03 | Appears to Yudhiṣṭhira in the Gaṅgā | सूर्य | Blazing (3.4.1); as a brāhmaṇa in Karṇa's dream (3.284) |
| Maitreya | B03 · VA-01-09 | The thigh curse | मैत्रेय | Sips water before he curses (3.11.33) |
| Kirmīra | B04 · VA-01-10 | Blocks the way at midnight | caption only | The firebrand |
| Mārkaṇḍeya | B06 · VA-02-10 | Smiles at them | मार्कण्डेय | The smile (3.26.5) |
| Indra (as ascetic) | B07 · VA-03-02 | "Throw away your bow" | (carded in 1A) | — |
| Śiva as the Kirāta; Umā | B08 · VA-03-04 | The golden hunter | किरात · महादेव | Golden; Umā dressed the same (3.40.2–6) |
| Yama, Varuṇa, Kubera | B08 · VA-03-06 | The guardians give weapons | यम / वरुण / कुबेर | Indra on Airāvata (3.42) |
| Mātali | B09 · VA-03-07 | Drives Indra's chariot | मातलि | 10,000 bays; the banner Vaijayanta (3.43) |
| Citrasena (gandharva) | B09 · VA-03-09 | Teaches Arjuna song and dance | चित्रसेन · गंधर्व | Later at the lake (3.234.25) |
| Lomaśa | B11 · VA-06-01 | Brings Indra's message | लोमश | His third round of the tīrthas (3.90) |
| Bṛhadaśva | B10 · VA-03-14 | Tells of Nala | बृहदश्व | Teaches the secret of dice (3.78.14–17) |
| Balarāma, Sātyaki | B11 · VA-09-01, VA-09-02 | "Fie on Bhīṣma"; "Let the army march" | (Balarāma carded in 1A) / सात्यकि | — |
| Hanumān | B13 · VA-14-02 | Asleep in a plantain grove; thumps his tail | हनुमान · वायुपुत्र | The tail across the path (3.146.59–64) |
| Jaṭāsura | B14 · VA-16-01 | Lived with them as a brāhmaṇa | जटासुर | — |
| Ārṣṭiṣeṇa | B15 · VA-17-02 | Keeps them till Arjuna comes | आर्ष्टिषेण | "Thin, all veins" (3.155) |
| Maṇimat | B15 · VA-18-03 | Fights Bhīma on the peak | मणिमान | The flaming spear (3.157.61) |
| Nahuṣa (the python) | B17 · VA-22-01 | Seizes Bhīma | नहुष | — |
| Satyabhāmā | B18 · VA-23-02 | Arrives with Kṛṣṇa | सत्यभामा | "Like Paulomī with Maghavan" (3.180.7) |
| Jayadratha | B20 · VA-29-01 | Sees Draupadī | जयद्रथ · सिंधुराज | Later: five tufts (3.256.9–12) |
| Koṭikāśya | B20 · VA-29-02 | Asks who she is | caption only | — |
| Rādhā, Adhiratha | B22 · VA-32-07 | Find the basket | राधा / अधिरथ | — |
| The yakṣa, then Dharma | B23 · VA-33-02; B24 · VA-33-06 | The voice at the lake | यक्ष → धर्म | Odd-eyed, tall as a palm, on the embankment (3.297.20–21) |
| Virāṭa | B26 · VI-02-05 | Meets Kaṅka | विराट · मत्स्यराज | Old (4.1.13; 4.10.7) |
| Kaṅka, Ballava, Bṛhannaḍā, Granthika, Tantipāla, the sairandhrī | B26 · VI-02-05 to VI-03-02 | Each enters the hall | कंक / बल्लव / बृहन्नडा / ग्रन्थिक / तंतिपाल / सैरंध्री | Beryl dice; ladle and black-hilted sword; conch bracelets and braid; the dirty black garment |
| Sudeṣṇā | B26 · VI-02-07 | Sees the sairandhrī from the terrace | सुदेष्णा · कैकेयी | The Kekaya princess (4.8.6) |
| Uttarā | B26 · VI-03-01 | Bṛhannaḍā's pupil | उत्तरा | Later: the dolls' cloths (4.35.22) |
| Kīcaka | B28 · VI-03-05 | Sees her | कीचक · सेनापति | Perfumed hair (4.21.47) |
| Suśarman | B31 · VI-05-07 | Proposes the raid | सुशर्मा · त्रिगर्त | — |
| Uttara (Bhūmiṃjaya) | B33 · VI-06-01 | Boasts among the women | उत्तर · भूमिंजय | Earrings swinging as he runs (4.36.25) |
| Abhimanyu | B42 · VI-12-04 | Comes with his mother | अभिमन्यु · सौभद्र | — |
| Śikhaṇḍin | B42 · VI-12-04 | Comes with Drupada | शिखण्डी | — |

Rules:
- Name cards appear in Devanagari, with one CE epithet and nothing else.
- The disguise names get a second card in the hall (कंक etc.). The audience always knows who is who; the court does not.
- A character seen only once (MENTION) gets a caption, not a card.
- The figures inside the told tales are inlay figures (`STY_INLAY`), with no name cards; the narrator names them:
  - Nala, Damayantī, Puṣkara, Karkoṭaka and Ṛtuparṇa (B10);
  - Rāma, Sītā, Lakṣmaṇa, Rāvaṇa, Jaṭāyu, Vibhīṣaṇa and the Hanumān of Rāma's war (B21). This is the same Hanumān Bhīma meets in B13, drawn in the inlay style;
  - Sāvitrī, Satyavān and Yama (B21).

## 6. Told tales: mirrors in the film, full stories in the series

In the film, a told tale appears only at the moment the CE tells it, in the inlay style (`STY_INLAY`). In the series it is told whole.

- **Nala and Rāma** are in the long form, 3–3½ minutes each (the Captain's choice, 19 Dec). The CE tells each of them as a mirror of the Pāṇḍavas' own grief, and each one is shown in its CE beats only.
- **The others** stay 10–50 seconds.

| Mirror in the film | Where | Length |
|---|---|---|
| Saubha: Kṛṣṇa against the flying city (why he was not at the dice) | B05 | 30 s |
| Nala: five Nalas, the dice, one cloth, two disguises, the signs, the second game | B10 | 3½ min |
| Rāma Jāmadagnya shows himself on Mahendra | B11 | 15 s |
| The child on the banyan (Mārkaṇḍeya's vision) | B18 | 20 s |
| Mudgala: Vyāsa's closing line | B19 | 10 s |
| Rāma: the abduction, the blade of grass, the bridge, the war, the elements testify | B21 | 3 min |
| Sāvitrī: "I have chosen once"; Yama; "Draupadī will save you all" | B21 | 50 s |

### Series table (checked by the script)

These cards are not in the theatrical cut, or appear there only as a mirror. The episode numbers carry on from 1A (S01–S15). Written so far (`03_Screenplays/Series_1B/`, lengths in its series bible): S16, S17, S18, S19, S20, S21, S22, S23, S24, S25, S26, S27, S28, S29, S30, S31 (all sixteen).

| Ep | Episode | Cards |
|---|---|---|
| S16 | Saubha: Śālva attacks Dvārakā; Pradyumna; the flying city | VA-02-05..VA-02-07 |
| S17 | Nala and Damayantī | VA-04-01..VA-04-20 |
| S18 | Pulastya's tīrthas, as taught to Bhīṣma | VA-05-02 |
| S19 | Agastya and Lopāmudrā; Vṛtra; the Vindhya; Sagara; Bhagīratha | VA-06-06..VA-06-10 |
| S20 | Ṛśyaśṛṅga | VA-07-01..VA-07-05 |
| S21 | Paraśurāma: Ṛcīka, Reṇukā, twenty-one times | VA-08-04..VA-08-06 |
| S22 | Cyavana and Sukanyā; the Aśvins; Mada | VA-09-05..VA-09-07 |
| S23 | Māndhātṛ; Somaka and Jantu; the hawk and the dove | VA-10-01, VA-10-02, VA-10-05 |
| S24 | Aṣṭāvakra | VA-11-01..VA-11-03 |
| S25 | Yavakrīta and Raibhya | VA-12-02..VA-12-06 |
| S26 | Mārkaṇḍeya I: deeds, kings and the end of the age | VA-23-05..VA-23-10, VA-23-12 |
| S27 | Mārkaṇḍeya II: Parīkṣit, Indradyumna, Dhundhumāra, the hunter of Mithilā | VA-24-01..VA-24-05 |
| S28 | Skanda | VA-25-01..VA-25-08 |
| S29 | Mudgala | VA-28-02, VA-28-03 |
| S30 | Rāma | VA-30-02..VA-30-12 |
| S31 | Sāvitrī | VA-31-01..VA-31-07 |

### Deferred table (checked by the script)

1B defers nothing. It receives AD-13-05 from 1A (1A's D01) and stages it in B22.

## 7. CE knots: decisions to lock before the screenplay

| Where | The knot | Proposed staging |
|---|---|---|
| B08 · VA-03-04, VA-20-01 | The Kirāta is told twice: the narrator (3.40) and Arjuna (3.163, with the multiplying hunter) | B08 plays 3.40 only; in B16 Arjuna's account (3.163) is his voice-over over new shots of the same fight |
| B09 · VA-03-09 | No Urvaśī curse in the CE | Urvaśī only dances (3.44.29). Bṛhannaḍā rests on the scars (4.2.21) and the vow (4.40.12–13) |
| B22 · AD-13-05, VA-32-08 | Two tellings: dejected and bleeding with Indra amazed (Ādi), against smiling with Indra laughing (Āraṇyaka) | Stage the Āraṇyaka; cite both in the QR video |
| B02 · VA-01-03 | No vessel for the Sun's food | Food from their own kitchen, inexhaustible; no pot |
| B26 · VI-02-04 | The five secret names are not assigned | Never assign them; B30 calls all five together |
| B28–B29 · VI-03-07, VI-04-04 | Two tellings of the restraint: the thumb-press (4.15.12) and Bhīma's "sidelong glance" (4.20.2) | Show the thumb-press; the glance is in Bhīma's words |
| B29–B30 · VI-04-04, VI-04-10 | "A month and a half" (4.20.13) against "thirteen days" two days later (4.23.27) | Keep both as spoken; add no caption that reconciles them |
| B35 · VI-07-08, VI-08-02 | Was the year complete? | Duryodhana says no (4.42.1–5); Bhīṣma (4.47.4–5) and Droṇa (4.46.16) say yes. The film shows the count and takes no side beyond the CE |
| B40 · VI-10-09 | How Arjuna is Bṛhannaḍā again by 4.64.10 | A cut, marked [BRIDGE]; no śamī return scene |
| B18 · VA-26-03 | The names of Draupadī's sons differ inside the CE | Use 3.224.10, which matches 1.213 and 1A's captions; note 3.13.65–66 |

## 8. Deliberately not shown (for the QR verification video)

| Popular version | What the CE says | Card |
|---|---|---|
| The akṣaya-pātra, a vessel from the Sun | Inexhaustible food from their own kitchen; no vessel | VA-01-03 |
| Urvaśī's curse makes Arjuna a eunuch | Urvaśī only dances; the bowstring scars and a year's vow | VA-03-09, VI-01-05, VI-07-04 |
| Durvāsas and his disciples; Kṛṣṇa eats one leaf | Not CE (App. 25, App. 30) | VA-28-03, VA-33-01 |
| Hanumān's life-force in his tail | Not CE (*0753) | VA-14-03 |
| The Lakṣmaṇa line | No such line | VA-30-04 |
| Karṇa's world conquest | Karṇa conquers nothing in the CE (App. 24) | VA-27-13 |
| "Against outsiders we are 105" | Not CE (*1119) | VA-27-07 |
| Jayadratha's boon "for one day" | "All the Pāṇḍavas except Arjuna" | VA-29-09 |
| The Yakṣa's "greatest wonder" | Not among the nineteen CE questions (App. 32) | VA-33-04 |
| The Durgā hymn on entering Virāṭa | Not CE (App. 4A–4G) | VI-02-04 |
| Bhīma as "Valala, a śūdra" | Ballava; no varṇa given | VI-02-06 |
| Kaṅka's "cut a tree outside" in the Kīcaka hall | The CE "tree" line is in the Trigarta battle | VI-03-07, VI-05-11 |
| Kīcaka strangled, or killed with a fist | Limbs pushed into his body (4.21) | VI-04-06 |
| Duryodhana works out the sairandhrī's identity | Not CE (App. 27–28) | VI-05-03 |
| Hanumān named on the Virāṭa banner | A monkey mark, not named; the seed is Hanumān's promise in the Vana (3.150.14–15) | VI-07-06, VA-14-05 |
| Arjuna shaves and strips the Kurus | Five cloths, colour by colour | VI-10-06 |
| Twelve years of drought for each drop of blood | "you would surely have perished, king, with your kingdom" (4.64.8) | VI-11-03, VI-11-05 |
| An eleventh name, "Pārtha" | Ten names | VI-07-02 |

## 9. If a shorter cut is needed (to 3h05)

These trims keep every MAIN card: a cut card becomes a line or a caption, and stays placed. Total: −15 min. Cut the two long mirrors last: they are the Captain's choice. Run the checker after any trim; the beat rules must still hold.

| Trim | Saves |
|---|---|
| B06: the debate to one line each for Prahlāda, forgiveness and fate | 1 min |
| B10: Bhīma's "one day is a year" argument as a line (1 min); last of all, the Nala mirror back to 40 seconds (3 min) | 4 min |
| B11: the pilgrimage to 3 minutes; Prabhāsa kept | 2 min |
| B15: Ārṣṭiṣeṇa and Kubera's speech as captions | 1 min |
| B16: the Nivātakavacas as a 30-second voice-over; Hiraṇyapura kept | 1 min |
| B18: Satyabhāmā and Draupadī to one exchange | 1 min |
| B21: last of all, the Rāma mirror back to 20 seconds and Sāvitrī to 15 seconds | 3 min |
| B25: Dhaumya's rules to 20 seconds | 1 min |
| B31: the council to Bhīṣma's speech and Suśarman's plan | 1 min |

**Never trim:**
- the Kirāta;
- Hanumān;
- Karṇa fleeing the gandharvas;
- Draupadī naming her husbands;
- the armour;
- the lake;
- the kick, the kitchen and the dance hall;
- the śamī;
- any minute of B36–B42.

## 10. Beat map

The minute-by-minute table, the hook list and the per-sequence continuity checklist (sets and characters from the 05 registers) are generated in `generated/BEAT_MAP_1B.md`.
