#!/usr/bin/env python3
"""Build and check the film screenplays from 2A on.

  python3 -I tools/build_film.py 2A [C01 C02 ...]        (no sequence = every one in 2A/src/)

2A/src/C01.md is written by hand; this script writes 2A/<file> from it. It adds:
  - the clock of every scene, and the beats and intensities of the Story Design's sequence table
  - section 4 (every verse, and where it is) and section 5 (every spoken line with verse, pāda, gloss)
It then checks:
  1. every verse in "ranges" is heard, seen, or named in an OTT line with its reason (an excerpt is excused)
  2. every cited verse exists in the BORI e-text, and the scenes follow the CE order
     (a scene marked "order free" in its slug is excused)
  3. every spoken line has a CE verse, an English gloss, and stands under "Lines (CE)" or "Narration (CE)" of a card
  4. ACTION never quotes: no quotation marks, no first person, no direct imperative outside [...] and **...**
  5. every LOOK, LOC_, CR_ and X_ is in the bibles or registers; every [RECALL shot] is a finished shot
  6. the scenes add up to the sequence's length, and every scene has room for its words (138 a minute)
Verses are read from the e-text in the folder given by BORI_CE (default /opt/bori_ce).
"""
import re, os, sys, glob, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__)); SCR = os.path.dirname(HERE); ROOT = os.path.dirname(SCR)
FILM = sys.argv[1]; ARGS = sys.argv[2:]
SER = os.path.join(SCR, FILM); BORI = os.environ.get('BORI_CE', '/opt/bori_ce')
PARVAS = {'2A': (5, 6), '2B': (7,), '3A': (8, 9, 10), '3B': tuple(range(11, 19))}[FILM]
SEQ = {'2A': 'C', '2B': 'E', '3A': 'F', '3B': 'G'}[FILM]
WPS = 2.3
rd = lambda p: open(p, encoding='utf-8').read()
CE = collections.OrderedDict()
for pv in range(1, 19):
    for l in open(os.path.join(BORI, f'MBh{pv:02d}_UR.txt'), encoding='utf-8'):
        m = re.match(r'^(\d\d)(\d{3})(\d{3})([a-zA-Z]?)\s+(.*)$', l.rstrip('\n'))
        if m and m[4]: CE.setdefault((int(m[1]), int(m[2]), int(m[3])), {})[m[4].lower()] = m[5]
LAST = {}
for p, a, v in CE: LAST[(p, a)] = max(v, LAST.get((p, a), 0))
known = ''.join(rd(p) for p in [os.path.join(ROOT, '04_Production', '01_Cast_and_Look_Bible.md'), os.path.join(ROOT, '04_Production', '02_Location_Bible.md')]
                + glob.glob(os.path.join(ROOT, '05_Design_Registers_P05-18', '0*.md')) + glob.glob(os.path.join(ROOT, '07_Continuity_Bible', '0*.md')))
IDP = r'\b(?:[A-Z]{3}_[A-Z]|LOC_[A-Z0-9_]+|CR_[A-Z0-9_]+|X_[A-Z0-9_]+)\b'
IDS = set(re.findall(IDP, known))
SHOT = {}
for f in glob.glob(os.path.join(ROOT, '04_Production', 'build', 'P[123]C*_shots.csv')):
    for r in csv.reader(open(f, encoding='utf-8')): SHOT.setdefault(re.sub(r'\.\w+$', '', r[0]), r[5].strip())
DESIGN = {}
for f in glob.glob(os.path.join(ROOT, '06_Story_Design_P05-18', f'STORY_DESIGN_{FILM}_*.md')):
    for l in open(f, encoding='utf-8'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if re.fullmatch(SEQ + r'\d\d', c[0]) and len(c) >= 7:
            DESIGN[c[0]] = dict(start=int(c[1]), end=int(c[2]), title=c[3], cards=c[4], inten=[int(x) for x in c[5].split()],
                                beats=[(b.split('@')[0], int(b.split('@')[1])) for b in c[6].split(', ')])

def refs(s):
    """'1.1.1–3, 5ab; 1.2.4' -> [((1,1,1),'') ...]; keeps the half-verse letters"""
    out, cur = [], None
    for part in re.split(r'[;,]', s):
        part = part.strip()
        if re.match(r'(DESIGN|BRIDGE)\b', part): continue
        m = re.fullmatch(r'(\d+)\.(\d+)(?:–(\d+))?', part)
        if m and not (cur and '.' not in part):
            for a in range(int(m[2]), int(m[3] or m[2]) + 1):
                cur = (int(m[1]), a); out += [((*cur, v), '') for v in range(1, LAST.get(cur, 0) + 1)]
            continue
        m = re.fullmatch(r'(?:(\d+)\.(\d+)\.)?(\d+)([a-h]*)(?:–(?:(\d+)\.(\d+)\.)?(\d+)([a-h]*))?', part)
        if not m: raise ValueError(f'reference not readable: "{part}" in "{s}"')
        if m[1]: cur = (int(m[1]), int(m[2]))
        a = (*cur, int(m[3])); b = (int(m[5]), int(m[6]), int(m[7])) if m[5] else (*cur, int(m[7] or m[3]))
        for k in [(cur[0], x, v) for x in range(a[1], b[1] + 1) for v in range(a[2] if x == a[1] else 1, (b[2] if x == b[1] else LAST[(cur[0], x)]) + 1)]:
            out.append((k, m[4] if k == a else (m[8] or '') if k == b else ''))
        cur = b[:2]
    return out

def pada(k, let):
    d = CE[k]; key = (let or 'a')[0]
    line = d.get(key) or d.get({'b': 'a', 'd': 'c', 'f': 'e', 'h': 'g'}.get(key, 'a')) or next(iter(d.values()))
    w, n = [], 0
    for x in line.split(';')[0].split():
        w.append(x); n += len(re.findall(r'ai|au|[aāiīuūeo]|r̥̄?|l̥', x))
        if n >= 8 or len(w) >= 7: break
    return ' '.join(w).rstrip('/ ')

def short(ks):
    out = []
    for k in ks:
        if out and out[-1][1][:2] == k[:2] and k[2] == out[-1][1][2] + 1: out[-1][1] = k
        else: out.append([k, k])
    s, cur = [], None
    for a, b in out:
        h = f'{a[2]}' if cur == a[:2] else f'{a[0]}.{a[1]}.{a[2]}'
        s.append(h + (f'–{b[2]}' if b != a else '')); cur = a[:2]
    return ', '.join(s)

def card_lines():
    """verses that stand under Lines (CE) / Narration (CE) in the spines: {card: set of verses}"""
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, '01_Research', '07_Scene_Spine_P05-18', 'SCENE_SPINE_P*.md'))):
        pv = int(re.search(r'_P(\d\d)_', f)[1]); cid = None
        for l in open(f, encoding='utf-8'):
            m = re.match(r'\*\*([A-Z]{2}-\d\d-\d\d) ·', l)
            if m: cid = m[1]; out[cid] = set(); continue
            i = min([l.find(x) for x in ('Lines (CE)', 'Narration (CE)') if x in l] or [-1])
            if cid and i >= 0:
                cur = None
                rest = l[i:]
                head = re.match(r'(?:Lines|Narration) \(CE\)([^:]*):', rest)
                # "exact" and "added" bullets are plain lists of verses; the others carry each verse in brackets after its quote
                src = rest[head.end():] if head and re.search('exact|added', head[1]) else ' ; '.join(re.findall(r'\(([^()]*\d[^()]*)\)', rest))
                for m in re.finditer(r'(?:(?:(\d+)\.)?(\d+)\.)?(\d+)[a-h]*(?:–(?:(\d+)\.)?(\d+)[a-h]*)?', src):
                    if m[2]: cur = int(m[2])
                    if cur is None: continue
                    a, b = int(m[3]), int(m[5] or m[3])
                    if m[4] and int(m[4]) != cur:
                        for v in range(a, LAST.get((pv, cur), a) + 1): out[cid].add((pv, cur, v))
                        cur = int(m[4]); a = 1
                    for v in range(a, min(b, 400) + 1): out[cid].add((pv, cur, v))
    return out
CARD = card_lines()

def cards_of(s):
    out = []
    for m in re.finditer(r'~?([A-Z]{2})-(\d\d)-(\d\d)(?:\.\.[A-Z]{2}-\d\d-(\d\d))?', s):
        out += [f'{m[1]}-{m[2]}-{n:02d}' for n in range(int(m[3]), int(m[4] or m[3]) + 1)]
    return out

mmss = lambda t: f'{int(t) // 60}:{int(t) % 60:02d}'
hms = lambda t: f'{int(t) // 3600}:{int(t) // 60 % 60:02d}:{int(t) % 60:02d}'
SPEAK = re.compile(r'^([^\n\[]+?)(?: \(([^)]*)\))? \[CE ([^\]]+)\]:\n"([^"]+)"\n= (.+)$', re.M)
FIRST = re.compile(r'(?<![\u0900-\u097F])(मैं|मैंने|मुझे|मुझसे|मेरा|मेरी|मेरे|हम|हमें|हमने|हमारा|हमारी|हमारे)(?![\u0900-\u097F])')
IMPER = re.compile(r'(?<![\u0900-\u097F])(करो|जाओ|ठहरो|सुनो|आओ|लो|मारो|बताओ|कहो|देखो|दीजिए|कीजिए|सुनिए|बताइए|जाइए)(?![\u0900-\u097F])')
TOP = '''# Film {film} · {ep} · {title}

**Screenplay · v1 · {date} · register B (locked)**

- **Film:** {filmname}. **Sequence:** {ep}, {st}–{en} ({n} minutes).
- **Cards:** {cards}.
- **CE:** {ce}. **Ganguli:** {ganguli}.
- **Beats from the Story Design:** intensity per minute {inten}; {beats}.
- **Speech:** {{{{SPEECH}}}}.
- **Source of every line:** the BORI e-text, read verse by verse for this draft, with the star passages {stars}. Section 4 shows where each verse is used; section 5 lists every spoken line with its verse.

---

'''
NAME = {'2A': '2A धर्मक्षेत्र (working title)', '2B': '2B निमित्त (working title)', '3A': '3A शेष (working title)'}

def build(ep):
    src = rd(os.path.join(SER, 'src', ep + '.md')); bad = []; d = DESIGN[ep]
    head, src = src.split('\n---\n', 1); meta = dict(re.findall(r'^(\w+): (.*)$', head, re.M))
    want = [k for k, _ in refs(meta['ranges'])]; excerpt = meta.get('excerpt', '')
    pre, rest = src.split('{{SCREENPLAY}}', 1); play, post = rest.split('{{END}}', 1)
    own = cards_of(d['cards']); ok = set().union(*(CARD.get(c, set()) for c in own))
    otts = []
    def take(m):
        otts.append((m[1], m[2])); return ''
    play = re.sub(r'(?m)^OTT \[CE ([^\]]+)\]: (.*)\n?', take, play)
    scenes = re.split(r'(?m)^(?=### )', play)[1:]
    T0 = d['start'] * 60; t = T0; out, rows, idx = [], collections.OrderedDict(), []; prev = None; words_all = 0; used_beats = []
    for sc in scenes:
        title, slug, body = sc.split('\n', 2); sid = re.match(r'### (\w\d\d\.\d+)', title)[1]
        m = re.fullmatch(r'@ (.*?) · (\d+)s(?: · beats ([A-Z@\d, -]+))?(?: · (order free))?', slug.strip())
        if not m: bad.append(f'{sid}: slug not readable'); continue
        dur = int(m[2]); speeches = SPEAK.findall(body); n = sum(len(x[3].split()) for x in speeches); words_all += n
        if n / WPS > dur: bad.append(f'{sid}: {n} words need {n / WPS:.0f} s, the scene has {dur}')
        for tag in re.finditer(r'(?m)^(ACTION|[^\n\[]+?) \[CE ([^\]]+)\]', body):
            who = tag[1]
            try: ks = refs(tag[2])
            except (ValueError, KeyError) as e: bad.append(f'{sid}: {e}'); continue
            for k, _ in ks:
                if k not in CE: bad.append(f'{sid}: {k} is not in the CE')
                rows.setdefault(k, []).append((sid, 'seen' if who.startswith('ACTION') else 'spoken'))
                if not who.startswith('ACTION') and k not in ok: bad.append(f'{sid}: {short([k])} is spoken but stands under no Lines/Narration (CE) of {d["cards"]}')
            k = ks[0][0]
            if prev and k < prev and not m[4]: bad.append(f'{sid}: {short([k])} comes after {short([prev])}')
            prev = k
        nsp = len(re.findall(r'(?m)^"', body))
        if nsp != len(speeches): bad.append(f'{sid}: {nsp} quoted lines, {len(speeches)} well formed (verse and gloss)')
        for a in re.findall(r'(?m)^ACTION.*$', body):
            x = re.sub(r'\[[^\]]*\]|\*\*[^*]*\*\*', '', a)
            if re.search(r'["“”]', x): bad.append(f'{sid}: quotation mark in ACTION: {a[:90]}')
            for q in FIRST.findall(x): bad.append(f'{sid}: first person "{q}" in ACTION: {a[:90]}')
            for q in IMPER.findall(x): bad.append(f'{sid}: imperative "{q}" in ACTION: {a[:90]}')
        for i in set(re.findall(IDP, sc)) - IDS: bad.append(f'{sid}: {i} is in no bible')
        ces = short(sorted({k for tag in re.findall(r'(?m)^[^\n\[]+? \[CE ([^\]]+)\]', body) for k, _ in refs(tag)}))
        for who, look, ce, hi, en in speeches:
            idx.append(f"| {len(idx) + 1} | {who.strip().title()} | \"{' '.join(hi.split()[:5])}…\" | {ce} | {'; '.join('*' + pada(k, l) + '*' for k, l in refs(ce))} | {en} |")
        body = re.sub(r'(?m)^= .*\n?', '', body)
        for r in set(re.findall(r'\[RECALL (P[^\]:]+)\]', body)):
            if r not in SHOT: bad.append(f'{sid}: recall {r} is not a finished shot')
            else: body = body.replace(f'[RECALL {r}]', f'[RECALL {r}: {SHOT[r]}]')
        mins = range(t // 60, max(t // 60 + 1, -(-(t + dur) // 60)))
        inten = [d['inten'][x - d['start']] for x in mins if d['start'] <= x < d['end']]
        last = sc is scenes[-1]
        bts = [f'{b}@{x}' for b, x in d['beats'] if (t <= x * 60 < t + dur or (last and x == d['end'])) ]
        if m[3] is not None: bts = [x.strip() for x in m[3].split(',') if x.strip(' -')]
        used_beats += bts
        cards, place = re.match(r'((?:\[[A-Z]{2}-\d\d-\d\d\] ?)+)(.*)', m[1]).groups()
        for c in re.findall(r'[A-Z]{2}-\d\d-\d\d', cards):
            if c not in own: bad.append(f'{sid}: card {c} is not in the sequence')
        out.append(f"{title}\n\n`{cards.strip()}{' [CE ' + ces + ']' if ces else ''} {place} · {hms(t)}`\n\n**⏱ {mmss(dur)}{''.join(' · ' + b for b in bts)} · इंटेंसिटी {'–'.join(dict.fromkeys(str(x) for x in inten))}**\n{body.rstrip()}\n"); t += dur
    if t != d['end'] * 60: bad.append(f'the scenes end at {hms(t)}, the sequence at {hms(d["end"] * 60)}')
    for b, x in d['beats']:
        if f'{b}@{x}' not in used_beats: bad.append(f'beat {b}@{x} lies in no scene')
    for b in used_beats:
        if b not in [f'{x}@{y}' for x, y in d['beats']] or used_beats.count(b) > 1: bad.append(f'beat {b} is unknown or named twice')
    for r, why in otts:
        for k, _ in refs(r):
            if k not in CE: bad.append(f'OTT: {k} is not in the CE')
            rows.setdefault(k, []).append(('OTT', why))
    shown = {c for sc in scenes for c in re.findall(r'\[([A-Z]{2}-\d\d-\d\d)\]', sc.split('\n', 2)[1])}
    for c in own:
        if c not in shown and c not in play and c not in ' '.join(w for _, w in otts): bad.append(f'card {c} is in no scene')
    miss = [k for k in want if k not in rows]; extra = [k for k in rows if k not in set(want)]
    if miss and not excerpt: bad.append('verses not used: ' + short(miss))
    if extra: bad.append('verses outside the ranges: ' + short(sorted(extra)))
    v4, run = [], None
    for k in sorted(rows):
        use = tuple(rows[k])
        if run and run[1] == use and run[0][-1][:2] == k[:2] and k[2] == run[0][-1][2] + 1: run[0].append(k)
        else: run = ([k], use); v4.append(run)
    cell = lambda use: '; '.join(dict.fromkeys(f'OTT: {u}' if s == 'OTT' else f'{s}, {u}' for s, u in use))
    sec4 = '| Verses | Where |\n|---|---|\n' + '\n'.join(f'| {short(ks)} | {cell(use)} |' for ks, use in v4)
    if excerpt: sec4 += f'\n\n{excerpt}'
    sec5 = '| # | Speaker | Hindi (start) | CE | Sanskrit (first words of each verse) | English gloss |\n|---|---|---|---|---|---|\n' + '\n'.join(idx)
    sp = sum(1 for k in rows if any(u == 'spoken' for _, u in rows[k])); total = (d['end'] - d['start']) * 60
    speech = f'{len(scenes)} scenes, {len(idx)} spoken lines, {words_all} words: about {words_all / WPS / total * 100:.0f}% of the time ({sp} verses heard in full or in part)'
    top = TOP.format(film=FILM, ep=ep, title=meta['title'], date=meta['date'], filmname=NAME[FILM], st=mmss(d['start']), en=mmss(d['end']), n=d['end'] - d['start'],
        cards=d['cards'], ce=meta['ce'], ganguli=meta['ganguli'], stars=meta['stars'], inten=' '.join(map(str, d['inten'])), beats=', '.join(f'{b}@{x}' for b, x in d['beats']))
    mid = '''
---

## 4. Every verse, and where it is

"Spoken" = the verse is heard, in full or in the part named in the scene. "Seen" = it is in an ACTION block. "OTT" = the film has no room for it; the long version has the words.

''' + sec4 + '''

## 5. Fact-check index (for the QR video)

Every spoken line with its verse. The Sanskrit gives only the first words of each verse, for finding it, from the BORI e-text. The English is a close gloss of what is spoken; "…" marks a cut.

''' + sec5 + '\n\n'
    full = (top.replace('{{SPEECH}}', speech) + pre.strip() + '\n\n## 3. Screenplay\n\n' + '\n'.join(out) + mid + post.strip() + '\n')
    if '{{' in full: bad.append('unfilled marker')
    open(os.path.join(SER, meta['file']), 'w', encoding='utf-8').write(full)
    print(ep, meta['file'], '·', speech); print('  problems:', len(bad) or 'none')
    for b in bad: print('   -', b)
    return len(bad)

eps = ARGS or sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(SER, 'src', SEQ + '*.md')))
sys.exit(1 if sum(build(e) for e in eps) else 0)
