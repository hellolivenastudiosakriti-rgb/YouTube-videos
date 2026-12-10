"""Build the B94 prompt book: audit every prompt (manual §7) and write the HTML page.
usage: python3 build_book_b94.py OUT.html   (env STUDIO = studio name shown on the logo rows)"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book_b94 as B

NEG = re.compile(r"\b(no|not|never|without|zero|none|avoid|don't|ban|free of|nobody|nothing|cannot)\b|n't\b", re.I)
TAG = re.compile(r"\[[A-Z][A-Z0-9_]{2,}\]")
DEV = re.compile(r"[ऀ-ॿ]")
QUOTED = re.compile(r'"[^"]*"')

def words(t): return len(t.split())

def audit_still(t):
    out = []
    w, c = words(t), len(t)
    if not (100 <= w <= 220): out.append(f"still {w} words (100-220)")
    if not (600 <= c <= 1400): out.append(f"still {c} chars (600-1400)")
    if NEG.search(t): out.append("negative word: " + NEG.search(t).group(0))
    if TAG.search(t): out.append("bracket tag")
    if DEV.search(t): out.append("Devanagari in still")
    return out

def audit_motion(t, clip, spoken):
    out = []
    w, c = words(t), len(t)
    if not (60 <= w <= 150): out.append(f"motion {w} words (60-150)")
    if not (350 <= c <= 900): out.append(f"motion {c} chars (350-900)")
    bare = QUOTED.sub("", t)
    if NEG.search(bare): out.append("negative word: " + NEG.search(bare).group(0))
    if TAG.search(t): out.append("bracket tag")
    if DEV.search(bare): out.append("Devanagari outside quotes")
    if not (3 <= clip <= 15): out.append("clip length")
    if spoken and clip < 4: out.append("dialogue clip under 4 s")
    return out

def still_text(s): return B.STILL_OPEN + s["still"] + B.STILL_CLOSE
def motion_text(s): return B.MOTION_OPEN + s["motion"] + " Pure diegetic sound exclusively: " + s["sound"] + "."

def build():
    studio = os.environ.get("STUDIO", "{STUDIO}")
    problems, shots = [], {}
    for sid, s in B.SHOTS.items():
        st, mo = still_text(s), motion_text(s)
        spoken = bool(QUOTED.search(s["motion"]))
        a = audit_still(st) + audit_motion(mo, s["clip"], spoken)
        if len(s["refs"]) > 8: a.append("refs over 8")
        problems += [f"{sid}: {x}" for x in a]
        shots[sid] = dict(id=sid, kahani=s["kahani"], ce=s["ce"], clip=s["clip"], refs=s["refs"], still=st, motion=mo,
                          sw=words(st), mw=words(mo), ok=not a, issues=a)
    chars = []
    for c in B.CHARS:
        plates = []
        for lab, p in B.PLATES:
            t = p + c["d"][0].upper() + c["d"][1:] + B.CHAR_CLOSE
            a = audit_still(t); problems += [f"{c['id']} {lab}: {x}" for x in a]
            plates.append(dict(label=lab, text=t, w=words(t), ok=not a))
        chars.append(dict(id=c["id"], name=c["name"], attach=c["attach"], plates=plates))
    places = []
    for c in B.PLACES:
        plates = []
        for lab, p in B.PLACE_PLATES:
            t = B.STILL_OPEN + p + c["d"] + B.STILL_CLOSE
            a = audit_still(t); problems += [f"{c['id']} {lab}: {x}" for x in a]
            plates.append(dict(label=lab, text=t, w=words(t), ok=not a))
        places.append(dict(id=c["id"], name=c["name"], plates=plates))
    props = []
    for pid, name, d in B.PROPS:
        t = B.STILL_OPEN + d + " " + B.PROP_EXTRA + B.STILL_CLOSE
        a = audit_still(t); problems += [f"{pid}: {x}" for x in a]
        props.append(dict(id=pid, name=name, text=t, w=words(t), ok=not a))

    def timeline(rows, acts):
        t, out = 0.0, []
        for r in rows:
            act, src, dur, note = (r[0], r[2], r[3], r[4]) if acts else (None, r[1], r[2], r[3])
            m, s = divmod(t, 60)
            out.append(dict(act=act, t=f"{int(m)}:{s:05.2f}", src=src, dur=dur, note=note.replace("{STUDIO}", studio),
                            shot=src if src in shots else None))
            if src != "DISC": t += dur
        return out, t
    teaser, tl = timeline(B.TEASER, False)
    trailer, rl = timeline(B.TRAILER, True)
    for r in teaser + trailer:
        if r["src"].startswith("T") and r["src"] not in ("TITLE",) and r["shot"] is None:
            problems.append("missing shot " + r["src"])
    data = dict(shots=shots, chars=chars, places=places, props=props, teaser=teaser, trailer=trailer,
                teaser_len=round(tl, 2), trailer_len=round(rl, 2), problems=problems)
    return data

if __name__ == "__main__":
    d = build()
    print("teaser", d["teaser_len"], "s · trailer", d["trailer_len"], "s · shots", len(d["shots"]),
          "· chars", len(d["chars"]), "· problems", len(d["problems"]))
    for p in d["problems"]: print("  ", p)
    if len(sys.argv) > 1:
        tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "book_b94_page.html"), encoding="utf-8").read()
        open(sys.argv[1], "w", encoding="utf-8").write(tpl.replace("/*DATA*/null", json.dumps(d, ensure_ascii=False)))
        print("wrote", sys.argv[1])
