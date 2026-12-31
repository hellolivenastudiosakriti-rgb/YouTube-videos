#!/usr/bin/env python3
"""Build and check the side-story series of Films 1A, 1B, 2A, 2B and 3A.

  python3 -I tools/build_series.py S01 [S02 ...]              (no name = every episode in Series_1A/src/)
  python3 -I tools/build_series.py --series 1B [S16 ...]      (the same for ../Series_1B/)
  python3 -I tools/build_series.py --series 2A [S32 ...]      (the same for ../Series_2A/)
  python3 -I tools/build_series.py --series 2B [S44 ...]      (the same for ../Series_2B/)
  python3 -I tools/build_series.py --series 3A [S50 ...]      (the same for ../Series_3A/)

src/S01.md is written by hand; this script writes S01_*.md next to it:
  - the clock of every scene: spoken words at 138 a minute, plus the seconds of pure picture ("pic")
  - section 4 (every verse, and where it is) and section 5 (every spoken line with verse, pāda, gloss)
It then checks:
  1. every verse of the episode's cards is used, in a spoken line or an ACTION
  2. every cited verse exists in the BORI e-text, and the scenes follow the CE order
  3. ACTION never quotes: no quotation marks, no first person, no direct imperative
  4. every spoken line has a CE verse and an English gloss
  5. every LOOK, LOC_, CR_ and X_ is in the film's bibles or in 00_SERIES_BIBLE.md (a later series may also use the bibles of the earlier ones)
  5b. no LOOK has two rows: one ID is one picture, in the films and in every series together
  6. every [RECALL shot] is a finished shot of the films (1A; for the 1B series also 1B; for the 2A series also 2A; for the 2B series also 2B; for the 3A series also 3A); its description is written in from 04_Production/build
Verses are read from the e-text in the folder given by BORI_CE (default /opt/bori_ce).
"""
import re, os, sys, glob, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ARGS = sys.argv[1:]
SET = ARGS[1] if ARGS[:1] == ['--series'] else '1A'; ARGS = ARGS[2:] if ARGS[:1] == ['--series'] else ARGS
SER = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'Series_' + SET); ROOT = os.path.dirname(os.path.dirname(SER))
BORI = os.environ.get('BORI_CE', '/opt/bori_ce')
WPS = 2.3
rd = lambda p: open(p, encoding='utf-8').read()
ORDER = ['1A', '1B', '2A', '2B', '3A']; UPTO = ORDER[:ORDER.index(SET) + 1]
CE = collections.OrderedDict()
for pv in {'2A': (1, 2, 3, 5, 6), '2B': (1, 2, 3, 5, 6, 7), '3A': (1, 2, 3, 5, 6, 7, 8, 9, 10)}.get(SET, (1, 2, 3)):
    for l in open(os.path.join(BORI, f'MBh{pv:02d}_UR.txt'), encoding='utf-8'):
        m = re.match(r'^(\d\d)(\d{3})(\d{3})([a-zA-Z]?)\s+(.*)$', l.rstrip('\n'))
        if m: CE.setdefault((int(m[1]), int(m[2]), int(m[3])), {})[(m[4] or 'a').lower()] = m[5]
LAST = {}
for p, a, v in CE: LAST[(p, a)] = max(v, LAST.get((p, a), 0))
known = rd(os.path.join(ROOT, '04_Production', '01_Cast_and_Look_Bible.md')) + rd(os.path.join(ROOT, '04_Production', '02_Location_Bible.md'))
SB = os.path.join(SER, '00_SERIES_BIBLE.md')
for b in [os.path.join(os.path.dirname(SER), 'Series_' + s, '00_SERIES_BIBLE.md') for s in UPTO]:
    if os.path.exists(b): known += rd(b)
IDS = set(re.findall(r'\b(?:[A-Z]{3}_[A-Z]|LOC_[A-Z0-9_]+|CR_[A-Z0-9_]+|X_[A-Z0-9_]+)\b', known))

ROWS = collections.Counter(re.findall(r'(?m)^\| ([A-Z]{3}_[A-Z]) \| CH_', rd(os.path.join(ROOT, '04_Production', '01_Cast_and_Look_Bible.md')) + ''.join(rd(b) for b in sorted(glob.glob(os.path.join(os.path.dirname(SER), 'Series_*', '00_SERIES_BIBLE.md'))))))
TWICE = sorted(i for i, n in ROWS.items() if n > 1)

SHOT = {}
for f in glob.glob(os.path.join(ROOT, '04_Production', 'build', {'1A': 'P1C*', '1B': 'P[12]C*', '2A': 'P[123]C*', '2B': 'P[123]C*', '3A': 'P[123]C*'}[SET] + '_shots.csv')):
    for r in csv.reader(open(f, encoding='utf-8')): SHOT.setdefault(re.sub(r'\.\w+$', '', r[0]), r[5].strip())

def refs(s):
    """'1.1.1–3, 5ab; 1.2.4' -> [((1,1,1),'') ...]; keeps the half-verse letters"""
    out, cur = [], None
    for part in re.split(r'[;,]', s):
        part = part.strip()
        m = re.fullmatch(r'(\d+)\.(\d+)(?:–(\d+))?', part)
        if m and not (cur and '.' not in part):                    # whole adhyāya(s)
            for a in range(int(m[2]), int(m[3] or m[2]) + 1):
                cur = (int(m[1]), a); out += [((*cur, v), '') for v in range(1, LAST.get(cur, 0) + 1)]
            continue
        m = re.fullmatch(r'(?:(\d+)\.(\d+)\.)?(\d+)([a-h]*)(?:–(?:(\d+)\.(\d+)\.)?(\d+)([a-h]*))?', part)
        if not m: raise ValueError(f'reference not readable: "{part}" in "{s}"')
        if m[1]: cur = (int(m[1]), int(m[2]))
        a = (*cur, int(m[3])); b = (int(m[5]), int(m[6]), int(m[7])) if m[5] else (*cur, int(m[7] or m[3]))
        ks = [(cur[0], x, v) for x in range(a[1], b[1] + 1) for v in range(a[2] if x == a[1] else 1, (b[2] if x == b[1] else LAST[(cur[0], x)]) + 1)]
        for k in ks: out.append((k, m[4] if k == a else (m[8] or '') if k == b else ''))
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

HOW = '''

**Scene lengths**

{{SCENES}}

---

## 2. How to read the screenplay

The rules are in `<S01>`, section 2, and in the series bible: the CE sets the length; every verse is heard or seen; **[RECALL P…]** is a finished shot of <FILMS>; **[BRIDGE]** is only camera, light, sound, a face or a silence; **[DESIGN]** is where the CE is silent.

## 3. Screenplay

'''
AFTER = '''
---

## 4. Every verse, and where it is

"Spoken" = the verse is heard, in full or in the part named in the scene. "Seen" = it is in an ACTION block.

{{VERSES}}

## 5. Fact-check index (for the QR video)

Every spoken line with its verse. The Sanskrit gives only the first words of each verse, for finding it, from the BORI e-text.

{{INDEX}}

'''
TOP = '''# Series {set} · {ep} · {title}

**Screenplay · v1 · {date} · register B (locked)**

- **Series:** {series}. **Length:** {{{{LENGTH}}}}. The CE sets it.
- **Cards:** {cards}.
- **CE:** {ce}, every verse. **Ganguli:** {ganguli}.
- **Source of every line:** the BORI e-text, read verse by verse for this episode, with the star passages {stars}.

---
'''

mmss = lambda t: f'{int(t) // 60}:{int(t) % 60:02d}'
SPEAK = re.compile(r'^([^\n\[]+?)(?: \(([^)]*)\))? \[CE ([^\]]+)\]:\n"([^"]+)"\n= (.+)$', re.M)
FIRST = re.compile(r'(?<![\u0900-\u097F])(मैं|मैंने|मुझे|मुझसे|मेरा|मेरी|मेरे|हम|हमें|हमने|हमारा|हमारी|हमारे)(?![\u0900-\u097F])')
IMPER = re.compile(r'(?<![\u0900-\u097F])(करो|जाओ|ठहरो|सुनो|आओ|दो|लो|मारो|बताओ|कहो|देखो|मत|दीजिए|कीजिए|सुनिए|बताइए|जाइए)(?![\u0900-\u097F])')

def build(ep):
    src = rd(os.path.join(SER, 'src', ep + '.md')); bad = []
    head, src = src.split('\n---\n', 1); meta = dict(re.findall(r'^(\w+): (.*)$', head, re.M))
    want = [k for k, _ in refs(meta['ranges'])]; pre, rest = src.split('{{SCREENPLAY}}', 1); play, post = rest.split('{{END}}', 1)
    if 'title' in meta: pre = TOP.format(ep=ep, set=SET, series=meta.get('series', 'the side stories of Film ' + SET).rstrip('.'), **{k: meta[k] for k in ('title', 'date', 'cards', 'ce', 'ganguli', 'stars')}) + pre.rstrip() + HOW; post = AFTER + post.lstrip()
    scenes = re.split(r'(?m)^(?=### )', play)[1:]
    t = 0; out, rows, idx, tab = [], collections.OrderedDict(), [], []; prev = None; words_all = 0
    for sc in scenes:
        title, slug, body = sc.split('\n', 2); sid = re.match(r'### (S\d\d\.\d+)', title)[1]
        m = re.fullmatch(r'@ (.*?) · pic (\d+)(?: · (.*))?', slug.strip())
        if not m: bad.append(f'{sid}: slug not readable'); continue
        speeches = SPEAK.findall(body); n = sum(len(x[3].split()) for x in speeches)
        dur = max(5, round((n / WPS + int(m[2])) / 5) * 5); words_all += n
        order = []
        for tag in re.finditer(r'(?m)^(ACTION|[^\n\[]+?) \[CE ([^\]]+)\]', body):
            who = tag[1]
            try: ks = refs(tag[2])
            except (ValueError, KeyError) as e: bad.append(f'{sid}: {e}'); continue
            for k, _ in ks:
                if k not in CE: bad.append(f'{sid}: {k} is not in the CE')
                rows.setdefault(k, []).append((sid, 'seen' if who.startswith('ACTION') else 'spoken'))
            order += [ks[0][0]]
        for k in order:
            if prev and k < prev and k[:2] == prev[:2] and prev[2] - k[2] > 0: bad.append(f'{sid}: {short([k])} comes after {short([prev])}')
            if prev and k[:2] < prev[:2]: bad.append(f'{sid}: {short([k])} comes after {short([prev])}')
            prev = k
        nsp = len(re.findall(r'(?m)^"', body))
        if nsp != len(speeches): bad.append(f'{sid}: {nsp} quoted lines, {len(speeches)} well formed (verse and gloss)')
        for a in re.findall(r'(?m)^ACTION.*$', body):
            x = re.sub(r'\[[^\]]*\]|\*\*[^*]*\*\*', '', a)
            if re.search(r'["“”]', x): bad.append(f'{sid}: quotation mark in ACTION: {a[:90]}')
            for q in FIRST.findall(x): bad.append(f'{sid}: first person "{q}" in ACTION: {a[:90]}')
            for q in IMPER.findall(x):
                if q not in ('दो', 'मत'): bad.append(f'{sid}: imperative "{q}" in ACTION: {a[:90]}')
        for i in set(re.findall(r'\b(?:[A-Z]{3}_[A-Z]|LOC_[A-Z0-9_]+|CR_[A-Z0-9_]+|X_[A-Z0-9_]+)\b', sc)) - IDS: bad.append(f'{sid}: {i} is in no bible')
        ces = short(sorted({k for tag in re.findall(r'\[CE ([^\]]+)\]', body) for k, _ in refs(tag)}))
        for who, look, ce, hi, en in speeches:
            idx.append(f"| {len(idx) + 1} | {who.strip().title()} | \"{' '.join(hi.split()[:5])}…\" | {ce} | {'; '.join('*' + pada(k, l) + '*' for k, l in refs(ce))} | {en} |")
        body = re.sub(r'(?m)^= .*\n?', '', body)
        for r in set(re.findall(r'\[RECALL ([^\]]+)\]', body)):
            if r not in SHOT: bad.append(f'{sid}: recall {r} is not a finished shot')
            else: body = body.replace(f'[RECALL {r}]', f'[RECALL {r}: {SHOT[r]}]')
        cards, place = re.match(r'((?:\[[A-Z]{2}-\d\d-\d\d\] ?)+)(.*)', m[1]).groups()
        out.append(f"{title}\n\n`{cards.strip()} [CE {ces}] {place} · {mmss(t)}`\n\n**⏱ {mmss(dur)}{' · ' + m[3] if m[3] else ''}**\n{body.rstrip()}\n")
        tab.append(f"| {sid} | {title.split('· ', 1)[1]} | {mmss(t)} | {mmss(dur)} | {n} |"); t += dur
    miss = [k for k in want if k not in rows]; extra = [k for k in rows if k not in set(want)]
    if miss: bad.append('verses not used: ' + short(miss))
    if extra: bad.append('verses outside the cards: ' + short(sorted(extra)))
    # section 4: runs of verses with the same place and use
    v4, run = [], None
    for k in sorted(rows):
        use = tuple(rows[k]); 
        if run and run[1] == use and run[0][-1][:2] == k[:2] and k[2] == run[0][-1][2] + 1: run[0].append(k)
        else:
            run = ([k], use); v4.append(run)
    sec4 = '| Verses | Where |\n|---|---|\n' + '\n'.join(
        f"| {short(ks)} | {'; '.join(dict.fromkeys(f'{s}, {u}' for s, u in use))} |" for ks, use in v4)
    sec5 = '| # | Speaker | Hindi (start) | CE | Sanskrit (first words of each verse) | English gloss |\n|---|---|---|---|---|---|\n' + '\n'.join(idx)
    sp = sum(1 for k in rows if any(u == 'spoken' for _, u in rows[k]))
    length = f"{mmss(t)} ({len(scenes)} scenes, {len(idx)} spoken lines, {words_all} words; {sp} of {len(want)} verses are heard in full or in part, all {len(want)} are used)"
    times = '| Scene | Title | Starts | Length | Words |\n|---|---|---|---|---|\n' + '\n'.join(tab)
    full = (pre + '\n'.join(out) + post).replace('{{LENGTH}}', length).replace('{{SCENES}}', times).replace('{{VERSES}}', sec4).replace('{{INDEX}}', sec5)
    full = full.replace('<S01>', 'S01_Naimisha.md' if SET == '1A' else '../Series_1A/S01_Naimisha.md').replace('<FILMS>', {'1A': 'Film 1A', '1B': 'the films (P1C… = 1A, P2C… = 1B)', '2A': 'the films (P1C… = 1A; P2C01–P2C06 = 1B; P2C07–P2C08 and P3C01–P3C03 = 2A)', '2B': 'the films (P1C… = 1A; P2C01–P2C06 = 1B; P2C07–P2C08 and P3C01–P3C03 = 2A; P3C04–P3C05 = 2B)', '3A': 'the films (P1C… = 1A; P2C01–P2C06 = 1B; P2C07–P2C08 and P3C01–P3C03 = 2A; P3C04–P3C05 = 2B; P3C06–P3C08 = 3A)'}[SET])
    if '{{' in full: bad.append('unfilled marker')
    open(os.path.join(SER, meta['file']), 'w', encoding='utf-8').write(full.lstrip('\n'))
    b = rd(SB); nb = re.sub(rf'(?m)^(\| {ep} \|.*\| )[\d:]+ \|$', lambda m: m[1] + mmss(t) + ' |', b)
    if f'| {ep} |' not in b: bad.append('no row in the series bible, section 5')
    if nb != b: open(SB, 'w', encoding='utf-8').write(nb)
    print(ep, length); print('  problems:', len(bad) or 'none')
    for b in bad: print('   -', b)
    return len(bad)

eps = ARGS or sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(SER, 'src', 'S*.md')))
if TWICE: print('one look ID, two pictures:', ', '.join(TWICE))
sys.exit(1 if sum([build(e) for e in eps]) or TWICE else 0)
