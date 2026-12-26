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

**Parva 5 (Udyoga, Film 2A)** ki halat, cheezein, kasam aur yaadein pehle se likhi hui hain: `02` (5.x wali rows), `03` §4A, `04` §3A aur §2.2, `05` §3A, `06` §1A, `07` §4A. Shots abhi nahi likhe gaye.

Screenplay A01–A36 aur B01–B42 poore (Film 1A aur 1B poori). Production Part 1 (P1C01–P1C07) aur Part 2 ke P2C01 – P2C06S99 tak jaancha jaata hai. Uske aage ka production abhi purana design hai; jaise jaise Film 2A likhi jayegi, checker ki seema (`P2C06S99`) aage badhani hogi.
