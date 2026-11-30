# SOURCES — is project ka ek hi praman: BORI Critical Edition

## 1. Kya hai
**The Mahābhārata, Critical Edition** — Bhandarkar Oriental Research Institute (BORI), Pune. Sanskrit ka "constituted text" (sab pandulipiyon ki tulna se bana) + star passages (`*`) + Appendix I.
* Electronic text: © BORI, Pune.
* Typed by the BORI team, collated by Prof. John D. Smith.
* Is project ki har dialogue line, har card aur har "NOT-CE" guardrail isi text se jaanchi gayi hai.

## 2. Kahan se (online, free to read)
| Kya | URL |
|---|---|
| Project ka ghar | https://indology.info/bombay/mahabharata/ |
| Constituted text, parva 01–18 (romanised Unicode) | `https://indology.info/bombay/mahabharata/text/UR/MBh01.txt` … `MBh18.txt` |
| Star passages + Appendix I (supplements 00–18) | `https://indology.info/bombay/mahabharata/apps/UR/Supp00.txt` … `Supp18.txt` |

## 3. Text is project / zip mein kyun NAHI hai
BORI ka electronic text copyright (© BORI) hai, isliye yahan **sirf link aur lookup tool** hain, text nahi. Scripts mein jo Sanskrit pankti hain (jaise 6.23.1, 1.94.88, 6.33.32), woh film ke dialogue ke roop mein chhote uddharan hain, poora text nahi.

## 4. Apne computer par lookup (5 minute)
```bash
mkdir -p /opt/bori_ce && cd /opt/bori_ce
for i in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18; do
  [ -s "MBh${i}_UR.txt" ] || curl -sSfL -o "MBh${i}_UR.txt" "https://indology.info/bombay/mahabharata/text/UR/MBh${i}.txt"
done
for i in 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18; do
  [ -s "Supp${i}_UR.txt" ] || curl -sSfL -o "Supp${i}_UR.txt" "https://indology.info/bombay/mahabharata/apps/UR/Supp${i}.txt"
done
cd <project>/Mahabharata_Trilogy/04_Production
python3 tools/mbh.py v 6.23.1          # ek shlok
python3 tools/mbh.py v 2.58.41-43      # range
python3 tools/mbh.py ch 2.60           # poora adhyāya
python3 tools/mbh.py g 'kalidvāpara' 1 # regex search, parva 1
python3 tools/mbh.py star 2 544        # star passage 2.544*
```
(Cloud environment "Mahabharata-Trilogy" ki setup script yahi download har naye session mein apne-aap karti hai.)

## 5. Citation format (scripts mein)
* `{CE 2.60.7}` = parva 2, adhyāya 60, shlok 7.
* `{CE 2.58.26–27}` = range.
* `{CE 6.15.1, 6.15.4, 6.15.72}` = kai shlok.
* Gītā = CE **6.23–6.40**. Gītā ka adhyāya n = CE 6.(22+n), shlok-sankhya wahi — jaise Gītā 11.32 = CE 6.33.32.
* `{CREATIVE — …}` = film ka apna jod (koi tathya nahi badalta). `NOT CE` = jo popular hai par CE mein nahi — screen par mana.
* **Trailer:** `{CE … · VO = P1C07S02 L05}` = shlok + film ki woh line jisse trailer ka shabd kaata gaya.
* Star passage `2.544*` aur Appendix I ki koi bhi baat **constituted text nahi** — isliye guardrails mein "NOT CE".

## 6. Aur kuch use nahi hua
Koi TV serial, koi baad ka retelling, koi Gemini/AI output praman nahi maana gaya. Woh sirf `01_Research/01_BORI_FactCheck_CrossMatch_Report.md` mein **jaanch ke liye** aaye — aur jahan CE se alag the, wahan CE maana gaya.
