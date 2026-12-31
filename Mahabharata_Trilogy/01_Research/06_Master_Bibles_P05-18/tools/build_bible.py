"""Build a CE-only master bible from the reading notes and two hand-written front files.

Run from anywhere:  python3 -I build_bible.py 05
Part C and Part D are copied from the notes, never edited here: to correct the
story, correct the notes and build again.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
NOTES = HERE.parent / "05_Master_Read_P05-18"
P = {
    "05": dict(lab="Udyoga", name="Udyoga Parva", film="Film 2A (Parvas 5–6)",
               ce="CE 5.1–5.197 (197 adhyāyas, 6,063 verses)", gg="Ganguli Sections I–CXCIX"),
    "06": dict(lab="Bhishma", name="Bhīṣma Parva", film="Film 2A (Parvas 5–6)",
               ce="CE 6.1–6.117 (117 adhyāyas, 5,406 verses)", gg="Ganguli Sections I–CXXIV"),
    # skip: blocks of the notes that are not CE (they go beside the "NOT in the CE" list);
    # read: how much of Ganguli was read, where it was not all of it.
    "07": dict(lab="Drona", name="Droṇa Parva", film="Film 2B (Parva 7)",
               ce="CE 7.1–7.173 (173 adhyāyas, 8,152 verses)", gg="Ganguli Sections I–CCIII", skip=30,
               read="48 of his 203 sections and all his footnotes read whole, the rest matched by names; Part D says which"),
    "08": dict(lab="Karna", name="Karṇa Parva", film="Film 3A (Parvas 8–10)",
               ce="CE 8.1–8.69 (69 adhyāyas, 3,871 verses)", gg="Ganguli Sections I–XCVI",
               read="9 of his 96 sections read whole and 4 in large part, the rest matched by names; Part D says which"),
    "09": dict(lab="Shalya", name="Śalya Parva", film="Film 3A (Parvas 8–10)",
               ce="CE 9.1–9.64 (64 adhyāyas, 3,315 verses)", gg="Ganguli Sections I–LXV",
               read="8 of his 65 sections read whole and 3 in part, the rest matched by names; Part D says which"),
    "10": dict(lab="Sauptika", name="Sauptika Parva", film="Film 3A (Parvas 8–10)",
               ce="CE 10.1–10.18 (18 adhyāyas, 772 verses)", gg="Ganguli Sections I–XVIII"),
    "11": dict(lab="Stri", name="Strī Parva", film="Film 3B (Parvas 11–18)",
               ce="CE 11.1–11.27 (27 adhyāyas, 730 verses)", gg="Ganguli Sections I–XXVII"),
}


def rd(p):
    return Path(p).read_text(encoding="utf-8")


def build(n):
    c = P[n]
    notes = rd(NOTES / f"notes_P{n}_{c['lab']}.md")
    m = re.search(r"^## Running table: NOT in the CE[^\n]*\n(.*?)^---\s*$", notes, re.S | re.M)
    notce = m.group(1).strip()
    body, gang = notes.split("\n# Part A ·", 1)[1].split("\n# Part B ·", 1)
    extra = ""
    if c.get("skip"):
        body, tail = re.split(rf"^## Block {c['skip']} · ", body, maxsplit=1, flags=re.M)
        head, tail = tail.split("\n", 1)
        extra = f"\n\n### {head}\n\n" + tail.replace("\n---", "").strip()
        body = "\n" + body
    common = rd(HERE / "front/common.md").strip()
    if c.get("read"):
        assert "Ganguli in full" in common
        common = common.replace("Ganguli in full", "Ganguli: " + c["read"])
    acts, out = [], []
    for ln in body.split("\n")[1:]:
        h = re.match(r"^## Block (\d+) · (.*)$", ln)
        if h:
            acts.append(f"| {h[1]} | {h[2]} |")
            ln = f"## Act {h[1]} · {h[2]}"
        elif ln.strip() == "---":
            continue
        out.append(re.sub(r"\b([Bb])lock (\d+)\b", lambda k: ("A" if k[1] == "B" else "a") + f"ct {k[2]}", ln))
    assert [a.split("|")[1].strip() for a in acts] == [str(i + 1) for i in range(len(acts))]
    gang = "\n".join(gang.split("\n")[1:]).strip()
    doc = f"""# MASTER BIBLE · Parva {int(n)} · {c['name']}

**Mahābhārata film series, {c['film']} · CE-only story bible**

- **Scope:** {c['ce']}. {c['gg']} (for cross-reference only).
- **Source of truth:** BORI Critical Edition constituted text.
- **Built from:** the full line-by-line reading notes `../05_Master_Read_P05-18/notes_P{n}_{c['lab']}.md`, by `tools/build_bible.py`. Part C and Part D are copied from those notes, not rewritten.

{common}

---

# Part A · Before you write a scene

## Act map

| Act | Title and CE range |
|---|---|
""" + "\n".join(acts) + f"""

## Not CE vs CE

### NOT in the CE (star or Appendix I), although widely told

{notce}{extra}

{rd(HERE / f'front/P{n}_front.md').strip()}

---

# Part B · Corrections to the earlier bible and drafts

{rd(HERE / f'front/P{n}_audit.md').strip()}

---

# Part C · The story, act by act (CE only)

""" + "\n".join(out).strip() + f"""

---

# Part D · Appendix: Ganguli compared with the CE

Use this only to answer "but Ganguli says…". Ganguli is **not** the film's source.

{gang}
"""
    doc = re.sub(r"\n{3,}", "\n\n", doc)
    f = HERE / f"MASTER_BIBLE_P{n}_{c['lab']}.md"
    f.write_text(doc, encoding="utf-8")
    bad = [i for i, l in enumerate(doc.split("\n"), 1) if l.count("**") % 2]
    print(f.name, len(acts), "acts,", len(doc.split("\n")), "lines; lines with an odd number of **:", bad or "none")


for a in sys.argv[1:] or sorted(P):
    build(a)
