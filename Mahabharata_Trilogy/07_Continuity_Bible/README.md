# 07 · Continuity Bible

**Kaam ek hi hai:** Part 1, Part 2 aur Part 3 mein koi bhi cheez apne aap badal na jaye. Umar, kapde, hathiyaar, astra, rath, sabha, chhoti se chhoti cheez, kasam, raaz, ghaav: sab yahan ek jagah likha hai, CE verse ke saath.

## Kaunsi file kab kholni hai

| Sawaal | File |
|---|---|
| Is scene mein kahani ka kaunsa saal chal raha hai? Kaun kitne saal ka hai? | `00_STORY_YEARS.md` |
| Is umar mein yeh kirdaar kaisa dikhega? Kaunsa LOOK lagega? | `01_CHARACTER_TIMELINES.md` |
| Uske haath mein kya hai? Kab mila, kisne diya, kab gaya? Rath, ghode, jhanda, shankh? | `02_WARRIOR_KITS.md` |
| Yeh astra kaisa dikhta hai, kaisa sunai deta hai? | `03_ASTRAS.md` |
| Yeh sabha, shehar, jungle is samay kis haal mein hai? Kaun kahan baitha hai? | `04_PLACES_OVER_TIME.md` |
| Paase, kapda, tokri, mani: yeh cheez pehle kahan dikhi thi? | `05_PROPS_CHAIN.md` |
| Kisne kya kasam khayi, kaun kya jaanta hai, kiske kahan ghaav hai? | `06_VOWS_SECRETS_WOUNDS.md` |
| Yeh pal hum pehle dikha chuke hain. Kaunsa shot wapas lagana hai? | `07_RECALL_SCENES.md` |
| Ek sequence ke saare looks, umar aur jagah ek nazar mein | `generated/STATE_BY_SEQUENCE.md` (khud banti hai, haath se mat badlo) |

## Checker

```
python3 -I tools/check_continuity.py          # sab jaancho
python3 -I tools/check_continuity.py --fix    # umar ke khaane khud bhar do
```

"problems: none" aana chahiye. Yeh pakadta hai:

1. look bina timeline ke, ya timeline bina look ke
2. galat umar (saal minus janm ka saal)
3. kisi scene mein galat samay ka look (jaise rangabhumi mein bina kavach ka Karṇa)
4. hathiyaar milne se pehle, ya jaane ke baad (jaise Khāṇḍava se pehle Gāṇḍīva)
5. jagah jiska us samay ka haal likha hi nahi
6. ek look mein do haalat ("baad mein", "yuddh mein")
7. Part 1 ka locked shot jo badal gaya ho

Yeh **nahi** pakadta: rang, chehra, baithne ki jagah, roshni. Woh aankh se dekhna hoga, `04` §2 ke naksho aur `07` §5 ki list se.

## Nishaan

- **CE x.y.z** = BORI Critical Edition mein likha hai.
- **[DESIGN]** = CE chup hai, humne tay kiya. Ek baar tay, phir teeno films mein wahi.
- **WAR SLOT** = Parva 5–18 ki cheez. Jo verse likha hai woh dekha hua hai, par poora parva padhkar hi scene banega. Tab tak CE ke bahar se kuch nahi bharna.

## Naya scene likhte samay

1. Pehle `00` se saal, `01` se look, `04` se jagah.
2. Naya look, nayi cheez ya nayi jagah chahiye? Pehle yahan row, phir scene.
3. Checker chalao. "problems: none" ke bina commit nahi.

## Abhi kahan tak

**Film 1A, 1B, 2A, 2B aur 3A poori jaanchi hui hain:** screenplay A01–A36, B01–B42, C01–C48, E01–E57, F01–F68; production `P1C01`–`P1C07`, `P2C01`–`P2C08`, `P3C01`–`P3C08`.

Parva 5 aur 6 kahan hain: `00` (C01–C48 ki rows), `01` (saare looks ki CE window; jaan-boojh kar rakhe apvaad §8 mein), `02` (5.x aur 6.x wali rows), `03` §4A–§4B, `04` §3A–§3B, `05` §3A–§3B, `06` §1A–§1B aur §4A, `07` §2.4 (agli filmon ke liye LOCKED shots), §3 (2A mein kaunsa purana shot kahan laga), §4A–§4B (plan).

**Parva 7 (Film 2B) kahan hai:** `00` (E01–E57 ki rows), `01` (naye looks; jaan-boojh kar rakhe apvaad §8), `02` (Karṇa, Droṇa din 14, bandha hua kavach, Ghaṭotkaca ki aakhri raat), `03` §4C, `04` §3C, `05` §3C, `06` §1C aur §4B, `07` §2.5 (3A aur 3B ke liye 33 LOCKED shots), §3 "Film 2B" (kaunsa purana shot kahan laga), §4C (plan).

**Parva 8 (Film 3A ka pehla hissa) kahan hai:** `00` (din 16–17, naye janm-varsh, §5 mein chaar nayi gaanthein), `01` (naye looks: KRN_R, KRN_NM, KRN_S, KRN_X, ARJ_WC, YUD_BD, SHN_K, STS_K, PNY_A, CBR_A), `02` (Karṇa ka rath, dhanush Vijaya, sone ki nali wala baan, khaali rath), `03` §4D, `04` §3D, `05` §3D, `06` §1D aur §4C, `07` §4D (plan).

**Parva 9 (Film 3A ka doosra hissa) kahan hai:** `00` (din 18, §5 mein aath nayi gaanthein), `01` (naye looks: DUR_L jheel se bahar, DUR_G dushman ke sone mein, DUR_X dhool mein, SHL_S, SNJ_W, SNJ_X; Arjuna din 18 bhar ARJ_WC mein), `02` (teen gadaayein, Tvaṣṭṛ ka bhaala, Khāṇḍava wale rath ka ant), `03` §4E, `04` §3E, `05` §3E, `06` §1E aur §4D, `07` §4E (plan).

**Parva 10 (Film 3A ka teesra hissa) kahan hai:** `00` (raat aur subah, §5 mein gyarah nayi gaanthein), `01` (raat ke looks bina kavach ke: DHD_N, SKH_N, UTM_N, YDM_N, UPN_*; DRP_N, YUD_MN, ASW_S, DSU_A; ASW_D theek kiya gaya: maathe par koi ghaav nahi), `02` (Aśvatthāman ke haath se kya gaya aur kya mila; Kṛṣṇa ka apna rath), `03` §4F (do Brahmaśiras aamne-saamne), `04` §3F, `05` §3F (mani ka raasta), `06` §1F, §3, §4E, `07` §4F (plan).

**Film 3A ke scenes kahan hain:** `00` (F01–F68 ki rows), `01` §8 (3A ke 11 naye apvaad, har ek ki wajah ke saath), `04` (jagahon ki nayi haalat), `07` §2.6 (3B aur series ke liye LOCKED shots), §3 "Film 3A" (kaunsa purana shot kahan laga).

`P3C09` aur `P3C10` abhi purane draft hain (CE se dobara likhe jayenge: Film 3B). Tab `tools/check_continuity.py` ki seema (`P3C08`) aage badhani hogi.
