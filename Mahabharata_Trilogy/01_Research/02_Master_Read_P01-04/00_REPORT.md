# Report: Parvas 1–4 read in full, and the five Gemini bibles audited

**Asked:** read Ādi, Sabhā, Vana and Virāṭa in the master files "word by word, line by line", go through the Gemini story bibles for these four parvas, skip nothing, and report what was done.

**Short answer:**
- The **BORI Sanskrit layer (L1)** and **Ganguli's English (L2)** of all four parvas were read in full, block by block, with notes written after each block.
- Every claim in the **five Gemini bibles** was checked against those notes. Every verse they quote and every star or appendix number they give was looked up again in a separate copy of the BORI e-text.
- The **Kumbhakonam layer (L3)** was **not** read line by line. Its OCR is too damaged for that. It got a structural pass and targeted searches (section 6).
- No internet source was used for any of this.

All files are in this folder:
- `notes_P01_Adi.md`, `notes_P02_Sabha.md`, `notes_P03_Vana.md`, `notes_P04_Virata.md`: what the CE says, what is not CE, Ganguli against the CE, and notes for the film.
- `audit_P01_Adi_Part0_bible.md`, `audit_P01_Adi_bible.md`, `audit_P02_Sabha_bible.md`, `audit_P03_Vana_bible.md`, `audit_P04_Virata_bible.md`: the bible audits.
- `PROGRESS.md`: the reading log, with the exact line ranges of every block.

## 1. Coverage

| Parva | L1 lines read (C / S / \* / @) | L2 Ganguli | L3 Kumbhakonam (non-blank lines) |
|---|---|---|---|
| Ādi (1.1–1.225) | 26,294 (14,926 / 859 / 5,481 / 5,028) | Sections I–CCXXXVI + front matter, in full | 26,379: structure + targeted searches |
| Sabhā (2.1–2.72) | 10,511 (4,863 / 286 / 1,431 / 3,931) | I–LXXX, in full | 9,926: structure + targeted searches |
| Vana (3.1–3.299) | 27,215 (21,388 / 1,076 / 2,721 / 2,030) | I–CCCXIII + end footnotes, in full | 30,384: structure + targeted searches |
| Virāṭa (4.1–4.67) | 10,262 (3,758 / 239 / 3,998 / 2,267) | I–LXXII + end footnotes, in full | 8,619: structure + targeted searches |
| **Total** | **74,282 lines** | **701 sections** | **75,308 lines** |

C = constituted text, S = speaker lines, \* = star passages, @ = Appendix I.

**How it was read, and the one correction:**
- L1 was read from a compact copy of the master (one line per master line, nothing dropped), in 69 blocks (`PROGRESS.md`). Ganguli was read against the CE adhyāya by adhyāya, and each section was mapped to its CE number.
- **Star passages:** in Ādi, Sabhā, Virāṭa and Vana 3.257 onward they were shown in full in the main pass. **In Vana 3.1–3.256 my reading script first showed only the first line of each star passage.** I found this, re-read all 2,395 of those star lines (1,232 passages) in full as a separate pass, and recorded it (`PROGRESS.md` row 57). No verdict changed.
- In Virāṭa a display command clipped two long star passages (\*0047, \*0120). Their remainders were read separately.
- Appendix I passages were always read in full on their own.
- One Vana line is tagged `[RAW]` in the master (\*0954, 3.188.90b). My copy dropped it, so it was read from the master afterwards.

## 2. Integrity of the master files

- **L1 against the independent BORI e-text** (every constituted line of all four parvas, about 44,900 lines): **139 lines differ.**
  - 48 differ only in word division.
  - **91 differ in letters**: Ādi 33, Sabhā 3, Vana 51, Virāṭa 4.
  - The differences are small spelling variants and typos, e.g. Ādi 1.150.14 *bhīṣmasya* where the e-text and the context need *bhīmasya*.
  - The list is kept outside the repo, because it contains BORI text.
- **Data glitches in the uploaded masters** (each checked against the upload, not just my copy):
  - Vana: one star line appears twice with a wrong ID, \*0044 for \*1144 (at 3.238.37d).
  - Vana: \*0954 is tagged `[RAW]` instead of `[STAR_VARIANT]`.
  - Virāṭa: L1 line 4096 is tagged `*0457-04` instead of `*0457_004`.
- **Gaps and splices in the Ganguli layer:**
  - Sabhā: the Prāgjyotiṣa battle of Section XXV is missing (L2 2393→2394).
  - Vana: a gap at L2 4216–4217, which Ganguli's e-text itself marks ("Some text is obviously missing here").
  - Ādi: the "Section CLXXVII" header is out of order, and L2 15595–15651 are spliced: the end of the Tapatī story is pasted into the Viśvāmitra story.
  - Virāṭa: "SECTION XXII" is printed twice; the second should be XXIII.
  - These are defects of the public-domain Ganguli e-text or of the merge, not of the CE.

## 3. The five Gemini bibles

| Bible | Claims | ✗ wrong | ◐ partly right | Audit |
|---|---|---|---|---|
| Ādi Part 0 (1.1–1.90) | 60 | 2 | 12 | `audit_P01_Adi_Part0_bible.md` |
| Ādi Parts 1–2 (1.91–1.225) | 163 | 10 | 22 | `audit_P01_Adi_bible.md` |
| Sabhā | 102 | 0 | 19 | `audit_P02_Sabha_bible.md` |
| Vana | 99 | 2 | 5 | `audit_P03_Vana_bible.md` |
| Virāṭa | 72 | 5 (+ the wrong half of 2 more) | 12 | `audit_P04_Virata_bible.md` |
| **Total** | **496** | **19 (+2 halves)** | **70** | |

The rest (about 400 claims) are correct as stated. Claims about parvas outside 1–4 (Udyoga, Bhīṣma, Karṇa, Śānti) were marked "not checked".

**Every ✗, in one list.** Almost all are star or appendix text presented as `[BORI CANON]`:
- **Ādi Part 0:**
  - Kaṃsa = Kālanemi (\*0559; CE 1.61.44 gives Krodhavardhana);
  - the verse *na jātu kāmaḥ kāmānām…* (\*0693 / \*0840; not CE anywhere in Parvas 1–4).
- **Ādi:**
  - Gaṅgā sentenced to marry and wrong Mahābhiṣa (\*0911);
  - Duryodhana braying at birth (\*1142);
  - Aśvatthāman's milk and flour-water (App. 75);
  - the two-wave battle for Drupada (App. 78);
  - Yudhiṣṭhira made yuvarāja (App. 80);
  - Vidura's boatman with the password (App. 85);
  - Viśvakarman building Indraprastha (\*1987 / \*1989);
  - Ulūpī's boon of invincibility in water (\*2029);
  - Agni's indigestion from Śvetaki's sacrifice (App. 118);
  - Khāṇḍava burning "15 days" (\*2138; the CE says six days, 1.225.15).
- **Vana:**
  - Ilvala burned (\*0493; in CE 3.97 he pays and lives);
  - Jayadratha's boon limited to "one day" (\*1227 / \*1228).
- **Virāṭa:**
  - Kaṅka's "tree" line in the Kīcaka hall;
  - Suśarman's plan;
  - the "slave" release;
  - Devadatta named at 4.41;
  - who cut whose bowstring;
  - and the wrong halves of two more claims: Karṇa as Droṇa's critic, and the śamī return.

**What the audits show about Gemini's bibles:**
- They are **strong on the headline "myth-busting" points.** These were all confirmed:
  - Arjuna sees the bird's **head**, not its eye;
  - Karṇa **was** Droṇa's pupil (1.122.47);
  - the Niṣāda woman was not a spy;
  - Draupadī's "I will not choose a sūta" is star \*1827;
  - Nāgaloka, Kaṇika, Gaṇeśa, the copper vessel, Urvaśī's curse, Durvāsas's visit and the Durgā hymn are not CE.
- **The weakness is in the smaller narrative beats.** There the bibles repeat details from the vulgate (the popular later text) under a `[BORI CANON]` tag. Most of these are passages Ganguli prints as main text. Under the project rule that the film shows only CE events, each ✗ item has to be dropped or marked as non-CE.
- **Sanskrit quotes:** every quote attributed to the CE matched the e-text, except the Yayāti verse above.
- **Wrong numbers:** a few star and appendix numbers are wrong. For example, Nāgaloka is App. 72–73, not 71. Gaṇeśa is not in App. 1, and not in the BORI apparatus at all; in the BORI layer he appears only as a salutation (\*0006, \*0009).

## 4. Ganguli: where he misleads

Ganguli translates the vulgate, so he prints many non-CE passages as main text. Examples:
- **Ādi:** Śvetaki (App. 118), the boatman (App. 85), the Drupada battle (App. 78), Kaṇika (App. 81) and Nāgaloka (App. 72–73).
- **Sabhā:** the Govinda prayer and Kṛṣṇa's garments (\*0543, \*0544).
- **Vana:** the copper vessel (\*0021), Durvāsas (App. 25) and the Yakṣa's extra questions (App. 32).

He also has outright mistranslations. The ones that matter:
- **"Salya" for Śālva throughout the Kāśi svayaṃvara.** Śalya is a different man (the Madra king, Mādrī's brother).
- **1.136.4: Yudhiṣṭhira's plan to "leave six living beings here" turned into a head-count of the escapees.**
- **Madhava for Mahādeva at 1.225.10.** That breaks the link to the Kirāta episode.
- **"Shiva" for Brahmā as Gāṇḍīva's first holder (4.38.39).**
- The fire lasting "five and ten days" where the CE has six.

**Any script drafted from Ganguli needs a CE check line by line.** The notes files list his deviations section by section.

## 5. The trilogy split: a discrepancy to settle

- **The project README** has: Part I "प्रतिज्ञा और सभा" (Ādi + Sabhā); Part II "वन और शंख"; Part III Kurukṣetra to Svargārohaṇa. Part I runs 180:35 in the current scripts.
- **Gemini's plan, which this read followed,** puts Parvas 1–4 (Ādi, Sabhā, Vana, Virāṭa) in Part I.
- The two plans differ by the whole of Vana and Virāṭa. Vana alone is longer than Ādi in the CE (21,388 constituted lines against 14,926).
- **I have not changed the README.** Which split you use is your decision.

## 6. Kumbhakonam (L3): what was checked, and how far to trust it

- **Not read line by line.** The OCR is badly broken: wrong conjuncts, merged columns, and verse numbers run into the text. A word-by-word reading would not be reliable, so I did not claim one.
- **Done:** a structural pass (line counts, adhyāya headings), and targeted searches for passages that BORI excludes from the CE. Each hit was read in its surrounding lines.
- **Result:** Kumbhakonam, a southern edition, prints most of the famous non-CE passages as main text:

| Passage (BORI status) | In Kumbhakonam? |
|---|---|
| Gaṇeśa as Vyāsa's scribe (not in the BORI apparatus) | **Yes**, Ādi L3 ≈ 337–350 |
| Vasiṣṭha's cow named Nandinī at the Vasu story (unnamed in CE 1.93) | **Yes**, L3 11552 |
| Duryodhana braying at birth (\*1142) | **Yes**, L3 13896 |
| Bhīma in Nāgaloka with Vāsuki and Āryaka (App. 72–73) | **Yes**, L3 14985–14995 |
| Kaṇika's statecraft and the jackal fable (App. 81) | **Yes**, chapter summary at L3 16634 |
| Vidura's boatman (App. 85) | **Yes**, L3 17474–17478 |
| Svayaṃvara: Karṇa fails "by a hair", then Śiśupāla and Jarāsaṃdha (\*1833 / \*1834 family) | **Yes**, L3 21236–21262 |
| Draupadī's "I will not choose a sūta" (\*1827) | **No.** The only *varayāmi* in Ādi L3 is in the Tapatī story |
| Viśvakarman building Indraprastha (\*1987 / \*1989) | **Yes**, L3 23391 |
| Śvetaki's 12-year sacrifice and Agni's surfeit (App. 118) | **Yes**, a full adhyāya from L3 25414 |
| Draupadī's prayer "Govinda, dweller in Dvārakā, dear to the gopīs" (Sabhā star) | **Yes**, Sabhā L3 8405–8407 |
| "Son of a blind man" (*andhasya putra*) taunt | **No** (4 hits for *andh-*, none of them this line) |
| Urvaśī's curse (App. 6) | **Yes**, Vana L3 4717 |
| Durvāsas's visit (App. 25) | **Yes**, but Kumbhakonam's own note before it appears to say these two chapters are found **in only one manuscript** (L3 25310; OCR-damaged) |
| Durgā hymn in Virāṭa (App. 4) | **Yes**, Virāṭa L3 876–913 |

**What this means:**
- Many of Gemini's non-CE items, and many TV versions, match the southern and vulgate text, which Kumbhakonam and Ganguli print.
- They are real Mahābhārata tradition, but they are not the Critical Edition.
- For a CE-only film, BORI's constituted text decides. Kumbhakonam is useful to show where a popular scene comes from, not as an authority.

## 7. The most useful findings for the script

Full lists are in each notes file, under "For the film" and the "results that matter most" tables. The headline items:

**Ādi**
- **CE, and missing from the Gemini bible:**
  - Karṇa cuts off his armour for Indra (1.104.18–21);
  - Indra's promise of weapons "when Mahādeva is pleased with you" and Kṛṣṇa's boon of friendship (1.225.7–14);
  - Ghaṭotkaca created as the counter to Karṇa's Śakti (1.143.38).
- **CE, against popular versions:**
  - Bhīṣma's vow is short and in two steps (1.94.87–88);
  - Ambā only speaks and is released in Ādi;
  - **Drupada's broken oath, not the milk scene, is Droṇa's motive**;
  - the CE never shows Karṇa at the svayaṃvara bow;
  - two chariots at Khāṇḍava, not Kṛṣṇa driving Arjuna;
  - the discus and the monkey on the banner are unnamed (not "Sudarśana", not "Hanumān");
  - the burning lasts six days.

**Sabhā**
- Draupadī's laugh exists only in Duryodhana's own claim (2.46.30).
- No "son of a blind man" line in the CE or in Kumbhakonam.
- **The garments multiply with no named agent (2.61.40–41).** Kṛṣṇa, the prayer and "Dharma covered her" are star \*0542–\*0553.
- Draupadī's question "whom did he lose first — himself or me?" is CE (2.60.7).

**Vana**
- Not CE: the copper vessel's "until Pāñcālī eats", Urvaśī's curse, Durvāsas's visit, Jayadratha's "one day", Sītā's fire ordeal and the Yakṣa's "greatest wonder".
- CE, and easy to miss: **Lakṣmaṇa kills Kumbhakarṇa** (3.271.16); Dharma himself names Virāṭa's city (3.298.18).

**Virāṭa**
- Not CE: Urvaśī's curse as the reason for Bṛhannaḍā (CE: a vow of brahmacarya, 4.40.12–13); the Durgā hymn; "Valala the śūdra"; Kīcaka killed by a punch to the head; Bhīma making Suśarman say "I am a slave"; **Karṇa as the one who attacks Droṇa** (in the CE it is Duryodhana, 4.42.20–31).

## 8. Limits

- **L3:** targeted only, as described in section 6.
- **Spot-checks against the e-text:** every quoted or disputed verse was looked up in the separate BORI e-text, and all constituted lines were compared mechanically (section 2). Ordinary narrative lines were read in the master copy only.
- **Other parvas:** claims that depend on Udyoga or later parvas were marked "not checked". Ambā's later story, the Brahmāstra refusal to Karṇa, Irāvat in Bhīṣma-parvan and Aśvasena in Karṇa-parvan are all examples.
- **Copyright:** no BORI text is stored here beyond short quotations with citations, as `SOURCES.md` requires.
