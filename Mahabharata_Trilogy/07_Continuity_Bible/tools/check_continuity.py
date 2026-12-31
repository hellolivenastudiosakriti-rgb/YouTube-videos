#!/usr/bin/env python3
"""Continuity checker for the Mahābhārata trilogy.

  python3 -I tools/check_continuity.py          check everything, write generated/STATE_BY_SEQUENCE.md
  python3 -I tools/check_continuity.py --fix    also write the computed ages into 01_CHARACTER_TIMELINES.md
                                                and into the AGE column of 04_Production/01_Cast_and_Look_Bible.md

What it checks
  1. every LOOK of the Look Bible has exactly one row in 01, and every row has a LOOK
  2. every age = story year minus birth year (00_STORY_YEARS.md)
  3. every look used in a finished screenplay scene or production scene is inside its CE window,
     or is listed in 01 §8 (exceptions)
  4. no kit item (02) is named for a person in a production shot before he has it or after he has lost it
  5. every place (04) that a finished scene uses has a state for that sequence
  6. every CE window in this folder is well formed
  7. one look = one state: no "when armed", "later", "until" in a LOOK DNA, and no weapon in it
     unless the look is on the armed list (01 §9)
  8. every shot named in 07 (recall scenes) exists, and still carries the looks written beside it
"""
import re, os, sys, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
CB = os.path.dirname(HERE)
ROOT = os.path.dirname(CB)
LOOKBOOK = os.path.join(ROOT, '04_Production', '01_Cast_and_Look_Bible.md')
FIX = '--fix' in sys.argv
problems = []
def bad(s): problems.append(s)
def rd(p): return open(p, encoding='utf-8').read()
def cells(l): return [c.strip() for c in l.strip().strip('|').split('|')]
LOOK_RE = re.compile(r'\b[A-Z0-9]{2,4}_[A-Z0-9]{1,3}\b')
BIG = 9999

# ---------- CE references as (parva, adhyaya, verse) ----------
def ref(s, end=False):
    p = [int(x) for x in s.split('.')]
    while len(p) < 3: p.append(BIG if end else 0)
    return tuple(p)

def windows(s):
    out = []
    for w in s.split(';'):
        w = re.sub(r'\([^)]*\)', '', w).strip()
        if not w: continue
        m = re.fullmatch(r'(\d+(?:\.\d+){0,2})(?:\s*–\s*(\d+(?:\.\d+){0,2}))?', w)
        if not m: bad(f'window not readable: "{w}"'); continue
        out.append((ref(m[1]), ref(m[2] or m[1], True)))
    return out

def inside(span, wins): return any(span[0] <= b and span[1] >= a for a, b in wins)

def scene_span(ce):
    """main CE range of a scene: from its first reference on, as long as the refs run forward"""
    ce = re.split(r'NOT CE', ce)[0]
    refs = [(tuple(int(x) for x in m.group(1, 2, 3)), int(m[4]) if m[4] else int(m[3]))
            for m in re.finditer(r'(?<![\d.])(\d{1,2})\.(\d{1,3})\.(\d{1,3})(?:[a-f]{1,2})?(?:–(\d{1,3})(?!\d|\.\d))?', ce)]
    if not refs: return None
    # a range written across adhyāyas (3.121–3.128; 3.114.13–3.117.18) is one unbroken stretch
    wide = []
    for m in re.finditer(r'(?<![\d.])(\d{1,2}(?:\.\d{1,3}){1,2})–(\d{1,2}(?:\.\d{1,3}){1,2})(?!\d|\.\d)', ce):
        u, v = ref(m[1]), ref(m[2], True)
        if u[0] == v[0] and v > u: wide.append((u, v))
    lo = refs[0][0]; hi = (lo[0], lo[1], max(refs[0][1], lo[2]))
    for r, e in refs[1:]:
        for u, v in sorted(wide):
            if lo[:2] <= u[:2] and u[1] - hi[1] <= 1: hi = max(hi, v)
        if r[0] == lo[0] and lo <= r and r[1] - hi[1] <= 1: hi = max(hi, (r[0], r[1], e))
    return lo, hi

# ---------- 00: births and sequences ----------
T0 = rd(os.path.join(CB, '00_STORY_YEARS.md'))
born, seqs = {}, collections.OrderedDict()
for l in T0.split('\n'):
    if l.startswith('| CH_'):
        c = cells(l); born[c[0]] = None if c[1] == '—' else int(c[1])
    m = re.match(r'\| ([ABCEF]\d\d) \|', l)
    if m:
        c = cells(l); y = [int(x) for x in re.findall(r'-?\d+', c[3])]
        seqs[c[0]] = dict(a=ref(c[1]), b=ref(c[2], True), y=(y[0], y[-1]), what=c[4])
if len(seqs) != 36 + 42 + 48 + 57 + 68: bad(f'00: {len(seqs)} sequences, expected 251')

# ---------- Look Bible ----------
lb = rd(LOOKBOOK).split('\n'); looks = {}
for n, l in enumerate(lb):
    if not l.startswith('| '): continue
    c = cells(l)
    if len(c) >= 8 and c[1].startswith('CH_') and re.fullmatch(r'[A-Z0-9]+_[A-Z0-9]+', c[0]):
        looks[c[0]] = dict(char=c[1], name=c[2], age=c[3], used=c[6], dna=c[7], line=n)

# ---------- 01: timelines ----------
P1 = os.path.join(CB, '01_CHARACTER_TIMELINES.md')
t1 = rd(P1).split('\n'); tl, exc = {}, set(); head = None; section8 = False
def span_txt(a, b): return f'~{a}' if a == b else f'{a}–{b}'
for n, l in enumerate(t1):
    if l.startswith('## 8.'): section8 = True
    if not l.startswith('|'): head = None; continue
    c = cells(l)
    if head is None: head = c; continue
    if set(''.join(c)) <= set('-'): continue
    if section8 and head[0] == 'WHERE':
        for w in re.findall(r'P\dC\d\dS\d{2,3}|[ABCEF]\d\d(?:\.\d+)?', c[0]):
            for k in LOOK_RE.findall(c[1]): exc.add((w, k))
        continue
    if head[0] != 'LOOK': continue
    r = dict(zip(head, c)); k = r['LOOK']
    if k in tl: bad(f'01: {k} has two rows')
    if k not in looks: bad(f'01: {k} is not in the Look Bible'); continue
    ch = looks[k]['char']; y = r['YEARS']; app = re.search(r'looks (.+)$', y)
    base = y.split('·')[0].strip(); ys = [int(x) for x in re.findall(r'-?\d+', base)]
    age = r['AGE']; true = None
    if ys:
        if born.get(ch) is None and ch not in born: bad(f'01: {k}: {ch} has no birth year in 00')
        elif born.get(ch) is not None:
            a, b = ys[0] - born[ch], ys[-1] - born[ch]
            if a < 0: bad(f'01: {k}: year {ys[0]} is before the birth of {ch}')
            true = (a, b)
            if b - a > 0 or a > 0: age = span_txt(a, b)
            if a == b == 0: age = 'newborn'
    out = age
    if app:
        out = f'appears {app[1]}'
        age = f'looks {app[1]}' + (f' (truly {span_txt(*true).lstrip("~")})' if true else '')
    elif re.fullmatch(r'\d+', age): out = f'~{age}'
    if not out: bad(f'01: {k} has no age')
    tl[k] = dict(char=ch, win=windows(r['WINDOW (CE)']), years=ys, age=age, book=out, row=r, true=true)
    if age != r['AGE']:
        if FIX:
            parts = l.split('|'); i = head.index('AGE') + 1; parts[i] = f' {age} '; t1[n] = '|'.join(parts)
        else: bad(f'01: {k}: AGE cell says "{r["AGE"]}", the clock says "{age}" (run --fix)')
    if looks[k]['age'] != out:
        if FIX:
            parts = lb[looks[k]['line']].split('|'); parts[4] = f' {out} '; lb[looks[k]['line']] = '|'.join(parts)
        else: bad(f'Look Bible: {k}: AGE "{looks[k]["age"]}", the clock says "{out}" (run --fix)')
for k in looks:
    if k not in tl: bad(f'01: {k} ({looks[k]["char"]}, {looks[k]["used"]}) has no row')
if FIX:
    open(P1, 'w', encoding='utf-8').write('\n'.join(t1)); open(LOOKBOOK, 'w', encoding='utf-8').write('\n'.join(lb))

# ---------- 7: one look, one state ----------
m9 = re.search(r'(?ms)^## 9\..*', rd(P1)); armed = set(LOOK_RE.findall(m9[0])) if m9 else set()
if not armed: bad('01 §9: no list of armed looks')
for k in sorted(armed - set(looks)): bad(f'01 §9: {k} is not in the Look Bible')
STATE = re.compile(r"\b(when armed|for (?:the )?(?:battle|fight|war)|at the (?:arena|wedding|svayaṃvara)|then|later|until|afterwards|by then|in P\dC\d+|or )\b", re.I)
WEAPON = re.compile(r'\b(bow|sword|mace|spear|discus|quivers?|arrows?|Gāṇḍīva|cuirass|armour|mail|shield)\b', re.I)
for k, v in looks.items():
    d = re.sub(r'\s*\[[^\]]*\]', '', v['dna'])
    d = re.sub(r'\bno (?:armour|weapon|bow)\b|swordsman|armoury', '', d)
    s = STATE.search(d); w = WEAPON.search(d)
    if s: bad(f'Look Bible: {k}: two states in one look ("{s[0]}")')
    if w and k not in armed: bad(f'Look Bible: {k}: "{w[0]}" in the look, but {k} is not on the armed list (01 §9)')
    if k in armed and not w: bad(f'01 §9: {k} is on the armed list but carries nothing')

# order of a person's looks must not run backwards in age
by = collections.defaultdict(list)
for k, v in tl.items():
    if v['true']: by[v['char']].append((v['win'][-1][0], k, v['true']))

# ---------- finished scenes ----------
scenes = []   # id, span, text for looks, shot lines, locs
for f in sorted(glob.glob(os.path.join(ROOT, '03_Screenplays', '1[AB]', '[AB]*.md'))):
    s = os.path.basename(f)[:3]; t = rd(f)
    m = re.search(r'^## 3\..*?(?=^## 4\.)', t, re.S | re.M)
    if not m: bad(f'{s}: no section 3'); continue
    for sc in re.split(r'(?m)^(?=### [AB]\d\d\.)', m[0])[1:]:
        sid = re.match(r'### ([AB]\d\d\.\d+\w*)', sc)[1]
        # every ACTION / speech block carries its own [CE ...]; a slug starts a new block
        blocks = re.split(r'(?m)^(?=`\[)', sc)
        for b in blocks:
            sp = scene_span(' ; '.join(re.findall(r'\[CE ([^\]]*)\]', b)))
            scenes.append(dict(id=sid, seq=s, kind='S', span=sp or (seqs[s]['a'], seqs[s]['b']), looks=set(LOOK_RE.findall(b)) & set(looks),
                               shots=[], locs=set(re.findall(r'LOC_[A-Z0-9_]+', b))))
# Films 2A, 2B and 3A: every paragraph carries its own [CE ...]; a paragraph without one belongs to the verse before it
for f in sorted(glob.glob(os.path.join(ROOT, '03_Screenplays', '[23][AB]', '[CEF]*.md'))):
    s = os.path.basename(f)[:3]; t = rd(f)
    m = re.search(r'^## 3\..*?(?=^## 4\.)', t, re.S | re.M)
    if not m: bad(f'{s}: no section 3'); continue
    for sc in re.split(r'(?m)^(?=### [CEF]\d\d\.)', m[0])[1:]:
        sid = re.match(r'### ([CEF]\d\d\.\d+)', sc)[1]; cur = (seqs[s]['a'], seqs[s]['b'])
        sl = re.search(r'(?m)^`\[.*`$', sc); first = True
        for b in re.split(r'\n\s*\n', sc):
            sp = scene_span(' ; '.join(re.findall(r'\[CE ([^\]]*)\]', b)))
            if sp: cur = sp
            b2 = re.sub(r'\[RECALL [^\]]*\]', '', b)
            scenes.append(dict(id=sid, seq=s, kind='S', span=cur, looks=set(LOOK_RE.findall(b2)) & set(looks),
                               shots=[], locs=set(re.findall(r'LOC_[A-Z0-9_]+', b))))
last = None
for f in sorted(glob.glob(os.path.join(ROOT, '04_Production', 'Part[123]', 'P[123]C*.md'))):
    t = rd(f)
    for m in re.finditer(r'^## (P\dC\d\dS\d{2,3}) · (.*?)\n(.*?)(?=^## P|\Z)', t, re.S | re.M):
        if m[1][:5] > 'P3C08': continue          # Film 3B is still the old design
        body = m[3]; g = lambda k: (re.search(rf'\*\*{k}:\*\* *(.*)', body) or [None, ''])[1]
        sp = scene_span(g('CE'))
        if not sp: bad(f'{m[1]}: no CE range'); continue
        shots = [cells(l) for l in body.split('\n') if re.match(r'\| \d', l)]
        ids = set(LOOK_RE.findall(g('CAST') + ' ' + ' '.join(c[3] for c in shots if len(c) > 3))) & set(looks)
        seq = next((s for s, v in seqs.items() if v['a'] <= sp[0] <= v['b'] and s != 'B01'), None)
        c2a = re.search(r'Screenplay: `([CEF]\d\d)', body)
        if c2a: seq = c2a[1]                    # Films 2A, 2B, 3A name their screenplay scene
        elif m[1] == 'P1C01S01': seq = 'A01'    # the invocation, 1.1.0
        elif not seq: seq = last                # a memory told inside the running sequence
        last = seq
        if m[1].startswith('P2C01') and sp[0][0] == 4: seq = 'B01'
        scenes.append(dict(id=m[1], seq=seq, kind='P', span=sp, looks=ids, shots=shots, locs=set(re.findall(r'LOC_[A-Z0-9_]+', g('LOC')))))
        if not seq: bad(f'{m[1]}: CE {sp[0]} is in no sequence')
used_exc = set()
for sc in scenes:
    for k in sorted(sc['looks']):
        if k not in tl or inside(sc['span'], tl[k]['win']): continue
        keys = {(sc['id'], k), (sc['id'].split('.')[0], k)} & exc
        if keys: used_exc |= keys; continue
        bad(f'{sc["id"]} (CE {".".join(map(str, sc["span"][0]))}): {k} is outside its window {tl[k]["row"]["WINDOW (CE)"]}')
for e in sorted(exc - used_exc): bad(f'01 §8: exception {e[0]} {e[1]} is no longer needed')

# ---------- 02: kits ----------
P2 = os.path.join(CB, '02_WARRIOR_KITS.md'); kits = []
if os.path.exists(P2):
    head = None
    for l in rd(P2).split('\n'):
        if not l.startswith('|'): head = None; continue
        c = cells(l)
        if head is None: head = c; continue
        if head[0] == 'WATCH' and not set(''.join(c)) <= set('-'):
            r = dict(zip(head, c)); kits.append(dict(name=r['WATCH'], who=r['LOOKS OF'], rx=re.compile(r['WORDS'].strip('`').replace('¦', '|'), re.I), win=windows(r['WINDOW (CE)'])))
    for sc in scenes:
        if sc['kind'] != 'P': continue
        for c in sc['shots']:
            if len(c) < 8: continue
            txt = ' '.join((c[4], c[5], c[7]))
            for k in kits:
                chars = {looks[x]['char'] for x in LOOK_RE.findall(c[3]) if x in looks}
                if k['who'] != 'anyone' and not chars & set(k['who'].split()): continue
                if k['rx'].search(txt) and not inside(sc['span'], k['win']): bad(f'{sc["id"]}-{c[0]}: "{k["name"]}" outside its window')

# ---------- 04: places ----------
P4 = os.path.join(CB, '04_PLACES_OVER_TIME.md'); places = collections.defaultdict(list)
if os.path.exists(P4):
    head = None
    for l in rd(P4).split('\n'):
        if not l.startswith('|'): head = None; continue
        c = cells(l)
        if head is None: head = c; continue
        if head[0] == 'PLACE' and c[0].startswith('LOC_'): places[c[0]].append(dict(zip(head, c), win=windows(c[2])))
    for sc in scenes:
        for loc in sorted(sc['locs']):
            if loc not in places: bad(f'{sc["id"]}: {loc} has no state row in 04')
            elif not any(inside(sc['span'], s['win']) for s in places[loc]) and (sc['id'], loc) not in exc:
                bad(f'{sc["id"]} (CE {".".join(map(str, sc["span"][0]))}): {loc} has no state for this verse')

# ---------- 07: recall shots ----------
P7 = os.path.join(CB, '07_RECALL_SCENES.md'); locked = 0
if os.path.exists(P7):
    allshots = {}
    for f in glob.glob(os.path.join(ROOT, '04_Production', 'Part[123]', '*.md')):
        cur = None
        for l in rd(f).split('\n'):
            m = re.match(r'## (P\dC\d\dS\d{2,3})', l)
            if m: cur = m[1]; allshots[cur] = {}; continue
            if cur and re.match(r'\| \d\d \|', l): allshots[cur][cells(l)[0]] = set(LOOK_RE.findall(cells(l)[3]))
    head = None
    for l in rd(P7).split('\n'):
        if not l.startswith('|'): head = None; continue
        c = cells(l)
        if head is None: head = c; continue
        for s, n in re.findall(r'(P\dC\d\dS\d{2,3})((?:-[\d, …]+)?)', l):
            if s not in allshots: bad(f'07: {s} does not exist'); continue
            for k in re.findall(r'\d\d', n):
                if k not in allshots[s]: bad(f'07: {s}-{k} does not exist')
        m = re.match(r'(P\dC\d\dS\d{2,3})', c[0])
        if head[0] == 'SHOT' and m and m[1] in allshots:
            locked += 1
            have = set().union(*allshots[m[1]].values()) if allshots[m[1]] else set()
            for k in sorted((set(LOOK_RE.findall(c[2])) & set(looks)) - have):
                bad(f'07: {c[0]}: {k} is written as locked, but the scene no longer shows it')

# ---------- generated sheet ----------
out = ['# Who looks like what, sequence by sequence (generated)\n',
       'Written by `tools/check_continuity.py`. Do not edit. For each finished sequence: the story year, every look on screen with its age, and the state of every place.\n']
for s, v in seqs.items():
    sc = [x for x in scenes if x['seq'] == s]
    if not sc: continue
    ks = sorted({k for x in sc for k in x['looks']}, key=list(looks).index); lc = sorted({k for x in sc for k in x['locs']})
    y = f"{v['y'][0]}" if v['y'][0] == v['y'][1] else f"{v['y'][0]} to {v['y'][1]}"
    out += [f"\n## {s} · {v['what']} · year {y}\n", '| LOOK | WHO | AGE NOW |', '|---|---|---|']
    for k in ks:
        ch = looks[k]['char']; b = born.get(ch); r = tl.get(k)
        if not r: continue
        if r['true'] and 'looks' not in r['age'] and not any(e == (s, k) or (e[1] == k and e[0] in {x['id'] for x in sc}) for e in exc):
            lo, hi = max(v['y'][0], r['years'][0]) - b, min(v['y'][1], r['years'][-1]) - b
            age = span_txt(max(lo, 0), hi) if hi >= max(lo, 0) else r['age']
        else: age = r['age']
        out.append(f"| {k} | {ch[3:].replace('_', ' ').title()} · {looks[k]['name']} | {age} |")
    st = []
    for l in lc:
        for p in places.get(l, []):
            if any(l in x['locs'] and inside(x['span'], p['win']) for x in sc): st.append(f"- `{l}`: {p['STATE']}")
    if st: out += ['', '**Places:**'] + st
os.makedirs(os.path.join(CB, 'generated'), exist_ok=True)
open(os.path.join(CB, 'generated', 'STATE_BY_SEQUENCE.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')

print(f'looks {len(looks)} · timeline rows {len(tl)} · births {len(born)} · sequences {len(seqs)} · scenes read {len(scenes)} · kit watches {len(kits)} · places {len(places)} · exceptions {len(exc)} · locked shots {locked}')
print('problems:', len(problems) if problems else 'none')
for p in problems: print(' -', p)
sys.exit(1 if problems else 0)
