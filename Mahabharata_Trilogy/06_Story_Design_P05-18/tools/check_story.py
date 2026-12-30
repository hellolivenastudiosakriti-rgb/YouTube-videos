#!/usr/bin/env python3
"""Check the Story Design Documents of Films 2A-3B and build the beat/drop maps.

Run from 06_Story_Design_P05-18/:  python3 -I tools/check_story.py

Same checker as 06_Story_Design_P01-04/tools/check_story.py, for the later films.
Reads STORY_DESIGN_<film>_*.md for every film in FILMS (their sequence, series
and deferred tables), the scene spines of its parvas, and the generated character
and set registers. Writes, for each film:
  generated/BEAT_MAP_<film>.md     minute-by-minute intensity, beats, continuity
  generated/INTENSITY_<film>.svg   the beat/drop chart

Checks (each failure is printed and counted):
  cards     every MAIN, MENTION and FRAME card of the film's parvas is placed
            exactly once (a sequence, the series table or the deferred table;
            MAIN never series-only); every EXT card is in the series table exactly
            once and in at most one sequence (as a short mirror); no unknown IDs.
            A deferred card must be staged in exactly one sequence of the film
            its row names ("staged in" starts with the film, e.g. 2B); no other card of
            the other film may appear. A card deferred to a film in PLANNED is accepted
            and printed as waiting; it is checked once that film is in FILMS.
            An ID written ~XX-00-00 is an excerpt (a flash-forward) and is not counted.
  time      sequences run back to back from minute 0; one intensity value per
            minute, each 1-10; at most four 10s per film.
  beats     types are HOOK, SET, TURN, QUIET, TITLE, INTERVAL, END; one TITLE,
            one INTERVAL, one END; every beat lies inside its sequence;
            no gap longer than 12 minutes between hook-class beats
            (HOOK, SET, TURN, TITLE, INTERVAL, END);
            every SET is followed by a QUIET within 8 minutes;
            a SET minute has intensity 7 or more, a QUIET minute 5 or less;
            the interval falls between 45% and 55% of the running time.
  climax    in the last 30 minutes before the coda (the minutes after the last
            SET): the film's highest intensity occurs; no run of 4 or more
            minutes below 6; the peak of the last third is at least the peak of
            the first third.
"""
import glob
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, '..'))
ROOT = os.path.abspath(os.path.join(BASE, '..'))
SPINE = os.path.join(ROOT, '01_Research', '07_Scene_Spine_P05-18')
REG = os.path.join(ROOT, '05_Design_Registers_P05-18', 'generated')
OUT = os.path.join(BASE, 'generated')

CARD = re.compile(r'^\*\*([A-Z]{2}-\d\d-\d\d) · (.*?)\*\* · `([^`]*)`')
ID = re.compile(r'~?[A-Z]{2}-\d\d-\d\d(?:\.\.[A-Z]{2}-\d\d-\d\d)?')
HOOKISH = {'HOOK', 'SET', 'TURN', 'TITLE', 'INTERVAL', 'END'}
TYPES = HOOKISH | {'QUIET'}
# Add a film here when its design is written (3B: Strī to the end).
FILMS = {'2A': ('UD', 'BH'), '2B': ('DR',), '3A': ('KA', 'SH', 'SP')}
# Films planned but not designed yet: a card may be deferred to one. Move it to FILMS when its design is written.
PLANNED = ('3B',)

problems = []


def problem(film, msg):
    problems.append(f'{film}: {msg}')


def load_spine():
    cards, order = {}, []
    for f in sorted(glob.glob(os.path.join(SPINE, 'SCENE_SPINE_P*.md'))):
        for line in open(f, encoding='utf-8'):
            m = CARD.match(line)
            if m:
                cards[m.group(1)] = (m.group(2), m.group(3))
                order.append(m.group(1))
    return cards, order


CARDS, ORDER = load_spine()
POS = {c: i for i, c in enumerate(ORDER)}


def expand(tok, film):
    excerpt = tok.startswith('~')
    tok = tok.lstrip('~')
    if '..' in tok:
        a, b = tok.split('..')
        if a not in POS or b not in POS or POS[a] > POS[b]:
            problem(film, f'bad range {tok}')
            return excerpt, []
        return excerpt, ORDER[POS[a]:POS[b] + 1]
    if tok not in POS:
        problem(film, f'unknown card {tok}')
        return excerpt, []
    return excerpt, [tok]


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def parse_doc(path, film):
    seqs, series, deferred = [], [], []
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            continue
        c = cells(line)
        if re.fullmatch(r'[CEFG]\d\d', c[0]) and len(c) >= 7:
            ids = []
            for tok in ID.findall(c[4]):
                ex, lst = expand(tok, film)
                if not ex:
                    ids += lst
            try:
                start, end = int(c[1]), int(c[2])
                vals = [int(v) for v in c[5].split()]
            except ValueError:
                problem(film, f'{c[0]}: start, end and intensity must be integers')
                continue
            beats = []
            for b in re.findall(r'([A-Z]+)@(\d+)', c[6]):
                beats.append((b[0], int(b[1])))
            seqs.append(dict(id=c[0], start=start, end=end, title=c[3],
                             cards=ids, vals=vals, beats=beats))
        elif re.fullmatch(r'S\d\d', c[0]) and len(c) >= 3:
            ids = []
            for tok in ID.findall(c[2]):
                ids += expand(tok, film)[1]
            series.append(dict(id=c[0], title=c[1], cards=ids))
        elif re.fullmatch(r'D\d\d', c[0]) and len(c) >= 3:
            ids = []
            for tok in ID.findall(c[1]):
                ids += expand(tok, film)[1]
            deferred.append(dict(id=c[0], cards=ids, where=c[2]))
    return seqs, series, deferred


def check_cards(film, seqs, series, deferred, received=()):
    own = [c for c in ORDER if c[:2] in FILMS[film]]
    in_seq, in_ser, in_def = {}, {}, {}
    for s in seqs:
        for c in s['cards']:
            in_seq.setdefault(c, []).append(s['id'])
    for s in series:
        for c in s['cards']:
            in_ser.setdefault(c, []).append(s['id'])
    for d in deferred:
        for c in d['cards']:
            in_def.setdefault(c, []).append(d['id'])
    for c in dict.fromkeys(list(in_seq) + list(in_ser) + list(in_def)):
        if c[:2] in FILMS[film]:
            continue
        if c not in received:
            problem(film, f'{c} belongs to the other film, which does not defer it here')
        elif len(in_seq.get(c, [])) != 1 or c in in_ser or c in in_def:
            problem(film, f'{c} is deferred here from the other film: stage it in exactly one sequence')
    for c in own:
        tag = CARDS[c][1]
        a, b, d = len(in_seq.get(c, [])), len(in_ser.get(c, [])), len(in_def.get(c, []))
        if tag == 'EXT':
            if b != 1:
                problem(film, f'EXT {c} must be in the series table once (found {b})')
            if a > 1 or d:
                problem(film, f'EXT {c} is placed {a}x in sequences / {d}x deferred')
        else:
            if a + b + d != 1:
                problem(film, f'{tag} {c} placed {a + b + d} times '
                              f'(seq {in_seq.get(c)}, series {in_ser.get(c)}, deferred {in_def.get(c)})')
            if tag == 'MAIN' and b and not a:
                problem(film, f'MAIN {c} is only in the series table')
    return own, in_seq, in_ser, in_def


def check_time(film, seqs):
    t = 0
    curve = []
    for s in seqs:
        if s['start'] != t:
            problem(film, f"{s['id']} starts at {s['start']}, expected {t}")
        n = s['end'] - s['start']
        if n <= 0:
            problem(film, f"{s['id']} has no length")
        if len(s['vals']) != n:
            problem(film, f"{s['id']} has {len(s['vals'])} intensity values for {n} minutes")
        for v in s['vals']:
            if not 1 <= v <= 10:
                problem(film, f"{s['id']} intensity {v} is outside 1-10")
        curve += [(s['start'] + i, v, s['id']) for i, v in enumerate(s['vals'])]
        t = s['end']
    tens = sum(1 for _, v, _ in curve if v == 10)
    if tens > 4:
        problem(film, f'{tens} minutes at intensity 10 (max 4)')
    return t, curve


def check_beats(film, seqs, runtime, curve):
    val = {m: v for m, v, _ in curve}
    beats = []
    for s in seqs:
        for typ, m in s['beats']:
            if typ not in TYPES:
                problem(film, f"{s['id']}: unknown beat type {typ}")
            if not s['start'] <= m <= s['end']:
                problem(film, f"{s['id']}: beat {typ}@{m} outside {s['start']}-{s['end']}")
            beats.append((m, typ, s['id']))
    beats.sort()
    for typ in ('TITLE', 'INTERVAL', 'END'):
        n = sum(1 for b in beats if b[1] == typ)
        if n != 1:
            problem(film, f'{n} {typ} beats (need exactly one)')
    hk = [0] + [m for m, t, _ in beats if t in HOOKISH] + [runtime]
    gaps = [(b - a, a, b) for a, b in zip(hk, hk[1:])]
    worst = max(gaps)
    if worst[0] > 12:
        problem(film, f'{worst[0]} minutes without a hook ({worst[1]}-{worst[2]})')
    for m, t, sid in beats:
        v = val.get(min(m, runtime - 1))
        if t == 'SET':
            if v is not None and v < 7:
                problem(film, f'{sid}: SET@{m} has intensity {v}')
            if not any(t2 == 'QUIET' and m < m2 <= m + 8 for m2, t2, _ in beats):
                problem(film, f'{sid}: no QUIET within 8 minutes after SET@{m}')
        if t == 'QUIET' and v is not None and v > 5:
            problem(film, f'{sid}: QUIET@{m} has intensity {v}')
    iv = [m for m, t, _ in beats if t == 'INTERVAL']
    if iv and not 0.45 <= iv[0] / runtime <= 0.55:
        problem(film, f'interval at {iv[0]} is {iv[0] / runtime:.0%} of the running time')
    last_set = max([m for m, t, _ in beats if t == 'SET'] or [runtime])
    lo, hi = runtime - 30, last_set + 1
    win = [(m, v) for m, v, _ in curve if lo <= m < hi]
    top = max(v for _, v, _ in curve)
    if not any(v == top for _, v in win):
        problem(film, f'the top intensity {top} is not in the last 30 minutes')
    run = 0
    for m, v in win:
        run = run + 1 if v < 6 else 0
        if run >= 4:
            problem(film, f'{run} minutes below 6 at {m} in the final rise')
            break
    third = max(1, len(win) // 3)
    if win and max(v for _, v in win[-third:]) < max(v for _, v in win[:third]):
        problem(film, 'the final rise does not end higher than it starts')
    return beats, worst[0], iv[0] if iv else None


def load_registers():
    chars, sets = {}, {}
    def lines(name):
        for path in sorted(glob.glob(os.path.join(REG, f'P*_{name}.md'))):
            yield from open(path, encoding='utf-8')
    for line in lines('G1_CHARACTER_APPEARANCES'):
        m = re.match(r'^- `([A-Z_0-9]+)` \(\d+\): (.*)$', line)
        if m:
            for c in re.findall(r'[A-Z]{2}-\d\d-\d\d', m.group(2)):
                chars.setdefault(c, []).append(m.group(1))
    for line in lines('G2_SET_REUSE'):
        m = re.match(r'^\| `((?:LOC|INL)_[A-Z_0-9]+)` \|', line)
        if m:
            for c in re.findall(r'[A-Z]{2}-\d\d-\d\d', line):
                sets.setdefault(c, []).append(m.group(1))
    return chars, sets


def hm(m):
    return f'{m // 60}:{m % 60:02d}'


def write_svg(film, title, runtime, curve, beats, labels, path):
    W, H = 1200, 450
    L, R, T, B = 56, 24, 100, 64
    pw, ph = W - L - R, H - T - B
    x = lambda m: L + pw * m / runtime
    y = lambda v: T + ph * (1 - v / 10)
    pts = [(x(m + 0.5), y(v)) for m, v, _ in curve]
    line = ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    area = f'M{x(0):.1f},{y(0):.1f} ' + ' '.join(f'L{a:.1f},{b:.1f}' for a, b in pts) + \
           f' L{x(runtime):.1f},{y(0):.1f} Z'
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="Noto Sans, Noto Sans Devanagari, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="{L}" y="30" font-size="20" font-weight="600" fill="#191919">{html.escape(title)}</text>',
         f'<text x="{L}" y="52" font-size="13" fill="#666666">Intensity 1–10, minute by minute '
         f'· {hm(runtime)} running time · dots = set pieces · dashed line = interval</text>']
    for v in (0, 5, 10):
        o.append(f'<line x1="{L}" x2="{L + pw}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#e6e6e6" stroke-width="1"/>')
        o.append(f'<text x="{L - 10}" y="{y(v) + 4:.1f}" font-size="12" fill="#666666" text-anchor="end">{v}</text>')
    for m in range(0, runtime + 1, 15):
        o.append(f'<text x="{x(m):.1f}" y="{T + ph + 20}" font-size="12" fill="#666666" text-anchor="middle">{hm(m)}</text>')
    o.append(f'<path d="{area}" fill="#257de0" fill-opacity="0.10"/>')
    o.append(f'<polyline points="{line}" fill="none" stroke="#257de0" stroke-width="2" '
             f'stroke-linejoin="round" stroke-linecap="round"/>')
    for m, t, _ in beats:
        if t == 'INTERVAL':
            o.append(f'<line x1="{x(m):.1f}" x2="{x(m):.1f}" y1="{T - 6}" y2="{T + ph}" stroke="#666666" '
                     f'stroke-width="1.5" stroke-dasharray="6 4"/>')
            o.append(f'<text x="{x(m) + 6:.1f}" y="{T + ph - 8}" font-size="12" fill="#666666">Interval {hm(m)}</text>')
    val = {m: v for m, v, _ in curve}
    for m, t, _ in beats:
        if t == 'SET':
            v = val[min(m, runtime - 1)]
            o.append(f'<circle cx="{x(m + 0.5):.1f}" cy="{y(v):.1f}" r="4" fill="#257de0" stroke="#ffffff" stroke-width="2"/>')
    for m, text in labels:
        v = val[min(m, runtime - 1)]
        o.append(f'<line x1="{x(m + 0.5):.1f}" x2="{x(m + 0.5):.1f}" y1="{y(v) - 7:.1f}" y2="{y(v) - 16:.1f}" '
                 f'stroke="#666666" stroke-width="1"/>')
        o.append(f'<text x="{x(m + 0.5):.1f}" y="{y(v) - 20:.1f}" font-size="11" fill="#191919" '
                 f'text-anchor="middle">{html.escape(text)}</text>')
    o.append(f'<text x="{L + pw}" y="{H - 14}" font-size="12" fill="#666666" text-anchor="end">'
             f'Minutes from the start (h:mm). Table view: BEAT_MAP_{film}.md</text>')
    o.append('</svg>')
    open(path, 'w', encoding='utf-8').write('\n'.join(o) + '\n')


def main():
    chars, sets = load_registers()
    summary = []
    parsed = {}
    for film in FILMS:
        docs = glob.glob(os.path.join(BASE, f'STORY_DESIGN_{film}_*.md'))
        if len(docs) != 1:
            problem(film, f'expected one STORY_DESIGN_{film}_*.md, found {len(docs)}')
            continue
        parsed[film] = (docs[0],) + parse_doc(docs[0], film)
    # A card one film defers must be staged by another film, in exactly one sequence.
    received = {film: set() for film in FILMS}
    waiting = []
    for film, (_, _, _, deferred) in parsed.items():
        for d in deferred:
            to = re.match(r'\s*([1-3][AB])\b', d['where'])
            if to and to.group(1) in PLANNED:
                waiting.append(f"{film} {d['id']}: {len(d['cards'])} cards wait for {to.group(1)}")
                continue
            if not to or to.group(1) == film or to.group(1) not in FILMS:
                problem(film, f"{d['id']}: 'staged in' must start with the other film (one of FILMS or PLANNED)")
                continue
            received[to.group(1)].update(d['cards'])
            if to.group(1) in parsed:
                staged = [s['id'] for s in parsed[to.group(1)][1] for c in s['cards'] if c in d['cards']]
                if len(staged) != len(d['cards']):
                    problem(film, f"{d['id']}: deferred cards not staged once in {to.group(1)} (found {staged})")
    for film in FILMS:
        if film not in parsed:
            continue
        doc, seqs, series, deferred = parsed[film]
        own, in_seq, in_ser, in_def = check_cards(film, seqs, series, deferred, received[film])
        runtime, curve = check_time(film, seqs)
        beats, worst, interval = check_beats(film, seqs, runtime, curve)
        title = 'Film ' + film
        labels = []
        for line in open(doc, encoding='utf-8'):
            m = re.match(r'^# (.+)$', line)
            if m and title == 'Film ' + film:
                title = m.group(1).strip()
            m = re.match(r'^<!-- chart-label (\d+) (.+?) -->$', line.strip())
            if m:
                labels.append((int(m.group(1)), m.group(2)))
        write_svg(film, title + ' · beat/drop map', runtime, curve, beats, labels,
                  os.path.join(OUT, f'INTENSITY_{film}.svg'))
        bmap = {}
        for m, t, sid in beats:
            bmap.setdefault(m, []).append(t)
        seqt = {s['id']: s['title'] for s in seqs}
        o = [f'# Beat/drop map · {title}', '',
             f'Generated by `tools/check_story.py` from `{os.path.basename(doc)}`. Do not edit by hand.', '',
             f'![Intensity chart](INTENSITY_{film}.svg)', '',
             f'- Running time **{hm(runtime)}** ({runtime} min); interval at **{hm(interval)}** '
             f'({interval / runtime:.0%}).',
             f'- {len(seqs)} sequences; {sum(len(s["cards"]) for s in seqs)} cards placed in sequences, '
             f'{sum(len(s["cards"]) for s in series)} in the series table, '
             f'{sum(len(d["cards"]) for d in deferred)} deferred.',
             f'- Longest gap between hooks: **{worst} min** (rule: 12 or less).', '',
             '## Minute by minute', '',
             '| Min | Time | Seq | Intensity | | Beat |', '|---|---|---|---|---|---|']
        for m, v, sid in curve:
            b = ', '.join(bmap.get(m, []))
            o.append(f'| {m} | {hm(m)} | {sid} | {v} | {"█" * v} | {b} |')
        end_b = ', '.join(bmap.get(runtime, []))
        o.append(f'| {runtime} | {hm(runtime)} | — | — | | {end_b} |')
        o += ['', '## Continuity checklist per sequence', '',
              'Sets (`LOC_`, `INL_`) and characters (`CH_`, `GRP_`, `X_`) come from the 05 design registers '
              '(G2 and G1), for the cards of each sequence. Pick each character\'s LOOK from '
              '`05_Design_Registers_P05-18/01_CHARACTERS_AND_AGES.md` §4 and §11 by card ID.', '',
              '| Seq | Time | Sequence | Sets | Characters |', '|---|---|---|---|---|']
        for s in seqs:
            ss, cs = [], []
            for c in s['cards']:
                for z in sets.get(c, []):
                    if z not in ss:
                        ss.append(z)
                for z in chars.get(c, []):
                    if z not in cs:
                        cs.append(z)
            o.append(f"| {s['id']} | {hm(s['start'])}–{hm(s['end'])} | {s['title']} | "
                     f"{', '.join('`%s`' % z for z in ss)} | {', '.join('`%s`' % z for z in cs)} |")
        open(os.path.join(OUT, f'BEAT_MAP_{film}.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
        tags = {}
        for c in own:
            tags[CARDS[c][1]] = tags.get(CARDS[c][1], 0) + 1
        summary.append(f'{film}: {runtime} min ({hm(runtime)}) | interval {hm(interval) if interval else "?"} | '
                       f'{len(seqs)} sequences | own cards {len(own)} {tags} | longest hook gap {worst}')
    for s in summary + waiting:
        print(s)
    for p in problems:
        print('PROBLEM', p)
    print('problems:', len(problems) if problems else 'none')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
