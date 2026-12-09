#!/usr/bin/env python3
"""Writes the Handoff-1 data files (CSV, screenplays, subtitles, capacity) from kit_*.py.
python3 make_kit.py            -> writes into ../HANDOFF1_TEASER_TRAILER/
Every CSV: UTF-8 with BOM; line 1 is a header comment '# id: ... · version · date · status'; line 2 the column names.
Readers skip line 1 (pandas: comment='#'; csv: next(f)). No secrets are read or written here."""
import csv, io, os, re, sys
from collections import defaultdict, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(os.path.dirname(HERE), 'HANDOFF1_TEASER_TRAILER')
DATE, VER = '2026-12-05', '1.0'

from kit_assets import A
from kit_lines import L, C
from kit_shots import S
from kit_edit import TEASER, TRAILER, TRAILER_ALT, CUTS, CUT_TARGET, VERTICAL_CUTS, SND, MUS, VOX, LEX, CONT, DAY0, GRADES
from kit_dubs import D
from kit_docs import SEQ_DOC, EDIT_DOC
from kit_assets import PHOTO
from kit_shots import FRAME_TAIL, LOOK
import kit_craft as CR
# B85: files the laptop edited by hand after generation (B83-B84). make_kit keeps them as they are; port the change into _gen, then remove the line.
_FZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frozen.txt')
FROZEN = set(l.strip() for l in open(_FZ, encoding='utf-8') if l.strip() and not l.startswith('#')) if os.path.exists(_FZ) else set()


def frozen_edit(rel):
    """B85: rows (src, start s, dur s) of an edit_plan the laptop owns (frozen), or None."""
    if rel not in FROZEN or not os.path.exists(os.path.join(OUT, rel)):
        return None
    with open(os.path.join(OUT, rel), encoding='utf-8-sig') as f:
        next(f)
        rows = [r for r in csv.DictReader(f) if r.get('kind') == 'shot']
    sec = lambda v: sum(float(x) * 60 ** i for i, x in enumerate(reversed(v.split(':'))))
    return [dict(src=r['src'], start=sec(r['start']), dur=float(r['dur']), order=r['order'], speed=r['speed'], trans=r['transition'],
                 lb=r['letterbox'], note=r['cut_rule']) for r in rows]
TEASER_FROZEN = frozen_edit('EDIT_TEASER/edit_plan.csv')

CRAFT_PROBLEMS = CR.apply_craft(S, A, PHOTO, FRAME_TAIL, LOOK, [[r['src'] for r in TEASER], [r['src'] for r in TRAILER]] +
                                [[r['src'] for r in v[1]] for v in CUTS.values()] + ([[x['src'] for x in TEASER_FROZEN]] if TEASER_FROZEN else []))

from kit_shots import VERTICAL, vertical_twin
S.extend(vertical_twin(next(x for x in S if x['shot'] == sid)) for sid in VERTICAL)   # Craft v2: reels
LINES = {x['id']: x for x in L}
CARDS = {x['id']: x for x in C}
SHOTS = {x['shot']: x for x in S}
ASSETS = {x['id']: x for x in A}
SEQS = OrderedDict([('SQ_HALL', 'SEQ_HALL'), ('SQ_FIELD', 'SEQ_FIELD'), ('SQ_NIGHT', 'SEQ_NIGHT'), ('SQ_RISE', 'SEQ_RISE'),
                    ('SQ_EXILE', 'SEQ_EXILE'), ('SQ_WAR', 'SEQ_WAR'), ('SQ_GFX', 'SEQ_GFX')])
WRITTEN = []
PROBLEMS = []



def words(t):
    t = re.sub(r'[—…?!।,;:"]', ' ', t)
    return [w for w in t.split() if w.strip()]


def est(lid):
    """Estimated spoken length (s): words / pace + pauses (0.3 per dash, 0.5 per ellipsis)."""
    x = LINES[lid]
    return round(len(words(x['text_hi'])) / x['pace'] + 0.3 * x['text_hi'].count('—') + 0.5 * x['text_hi'].count('…'), 2)


def wcsv(rel, cols, rows, fid):
    if rel.replace('\\', '/') in FROZEN:
        WRITTEN.append(rel); return
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    buf = io.StringIO()
    buf.write('# id: %s · version: %s · date: %s · status: READY\n' % (fid, VER, DATE))
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(cols)
    for r in rows:
        w.writerow([('' if r.get(c) is None else r.get(c)) for c in cols])
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        f.write(buf.getvalue())
    WRITTEN.append(rel)


def wtext(rel, text):
    if rel.replace('\\', '/') in FROZEN:
        WRITTEN.append(rel); return
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    WRITTEN.append(rel)


def tc(s):
    m, sec = divmod(s, 60)
    return '%d:%04.1f' % (m, sec)


def srt_tc(s):
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return '%02d:%02d:%02d,%03d' % (h, m, sec, ms)


# ---------------------------------------------------------------- timelines
JOINS = ('cut', 'flash', 'whip', 'wipe', 'dissolve')   # Craft v2; no dips to black (MB2 rule 8)
SPEED_MIN, SPEED_MAX = 0.87, 3.0                        # MB2: at most 1.15x slower, no frame blending


def speed_pair(sp):
    sp = str(sp).strip()
    a, b = sp.split('>', 1) if '>' in sp else (sp, sp)
    return float(a), float(b)


def covered(out, i):
    """Seconds of the take of row i that the cut plays: the row, its L-cut and a continued row right after the L-cut."""
    r = out[i]
    cover, cov, j = r['dur'] + r['lcut'], 0.0, i + 1
    while j < len(out) and cov < r['lcut'] - 1e-6:
        cov += out[j]['dur']; j += 1
    if r['lcut'] and j < len(out) and out[j]['src'] == r['src'] and out[j]['take'] == 'cont':
        cover += out[j]['dur']
    return cover


def timeline(name, rows, target=None):
    t, out, spoken = 0.0, [], []
    names = [r['item'] for r in rows]
    if len(set(names)) != len(names):
        PROBLEMS.append('%s: item names not unique' % name)
    for i, r in enumerate(rows):
        r = dict(r); r['start'] = round(t, 2); r['end'] = round(t + r['dur'], 2); r['order'] = i + 1
        r.setdefault('take', 'new'); r.setdefault('lcut', 0.0); r.setdefault('over', '-')
        src = r['src']
        r['kind'] = 'shot' if src in SHOTS else ('card' if src in CARDS or src in ('TITLE', 'DISC') else 'black')
        out.append(r)
        if r['src'] != 'DISC':
            t += r['dur']
    last = {}
    for i, r in enumerate(out):
        src, tag = r['src'], '%s %s' % (name, r['item'])
        if r['trans'] not in JOINS:
            PROBLEMS.append('%s: join "%s" is not one of %s' % (tag, r['trans'], ', '.join(JOINS)))
        if r['trans'] in ('wipe', 'dissolve') and (r['kind'] != 'shot' or i == 0 or out[i - 1]['kind'] != 'shot'):
            PROBLEMS.append('%s: a %s joins two shots only' % (tag, r['trans']))
        try:
            s0, s1 = speed_pair(r['speed'])
        except ValueError:
            PROBLEMS.append('%s: speed "%s" is not a number or a ramp a>b' % (tag, r['speed'])); s0 = s1 = 1.0
        if min(s0, s1) < SPEED_MIN - 1e-9 or max(s0, s1) > SPEED_MAX + 1e-9:
            PROBLEMS.append('%s: speed %s outside %.2f-%.1f (never slower than 1.15x, no frame blending)' % (tag, r['speed'], SPEED_MIN, SPEED_MAX))
        on = [l for l, off in r['lines'] if LINES[l]['kind'] == 'ON']
        if (on or r['take'] == 'cont' or r['lcut']) and (abs(s0 - 1) > 1e-9 or abs(s1 - 1) > 1e-9):
            PROBLEMS.append('%s: speed must be 1.0 on a row with an ON line, an L-cut or a continued take' % tag)
        if r['lcut']:
            if not on:
                PROBLEMS.append('%s: an L-cut needs an ON line on the row' % tag)
            cov, j = 0.0, i + 1
            while j < len(out) and cov < r['lcut'] - 1e-6:
                if any(LINES[l]['kind'] == 'ON' for l, _ in out[j]['lines']):
                    PROBLEMS.append('%s: its L-cut runs under the ON line of %s' % (tag, out[j]['item']))
                cov += out[j]['dur']; j += 1
            if cov < r['lcut'] - 1e-6:
                PROBLEMS.append('%s: the L-cut runs past the end' % tag)
        span = r['dur'] * (s0 + s1) / 2
        if r['take'] == 'cont':
            p = last.get(src)
            if p is None:
                PROBLEMS.append('%s: a continued take needs an earlier row of %s' % (tag, src))
            else:
                gap = sum(x['dur'] for x in out[p + 1:i])
                if abs(gap - out[p]['lcut']) > 0.011:
                    PROBLEMS.append('%s: the cutaway is %.2f s but the L-cut of %s is %.2f s' % (tag, gap, out[p]['item'], out[p]['lcut']))
                span = r['end'] - out[p]['start']
        if r['kind'] == 'shot':
            last[src] = i
        for lid, off in r['lines']:
            a = round(r['start'] + off, 2); b = round(a + est(lid), 2)
            spoken.append((a, b, lid, r['item'], src))
            if LINES[lid]['kind'] == 'ON':
                if src not in SHOTS or SHOTS[src]['line'] not in (lid, lid[:3]):
                    PROBLEMS.append('%s: ON line %s is not the line of %s' % (tag, lid, src))
                cover = covered(out, i)
                if off + est(lid) > cover - 0.35 + 1e-6:
                    PROBLEMS.append('%s: ON %s needs %.2f s, the take plays %.2f (rule: voice + 0.35)' % (tag, lid, off + est(lid) + 0.35, cover))
        if src in SHOTS:
            raw = SHOTS[src]['sec']
            if span > raw - 0.6 + 1e-6:
                PROBLEMS.append('%s: %.1f s used from a %d s clip (keep 0.3 s handles)' % (tag, span, raw))
    spoken.sort()
    for (a1, b1, l1, i1, _), (a2, b2, l2, i2, _) in zip(spoken, spoken[1:]):
        if a2 < b1 + 0.2:
            PROBLEMS.append('%s: %s (%s) overlaps %s (%s) by %.2f s' % (name, l1, i1, l2, i2, b1 + 0.2 - a2))
    end_pic = sum(r['dur'] for r in rows if r['src'] != 'DISC')
    for a, b, lid, item, _ in spoken:
        if b > end_pic + 0.01:
            PROBLEMS.append('%s: %s runs past the end' % (name, lid))
    if target is not None and abs(end_pic - target) > 0.01:
        PROBLEMS.append('%s: runtime %.2f s, target %.1f' % (name, end_pic, target))
    return out, spoken, round(end_pic, 2)


def cut_rule(rows, k):
    """How EDITORIAL picks the in-point of row k (build_edit reads the first words)."""
    r = rows[k]
    s = SHOTS[r['src']]
    s0, s1 = speed_pair(r['speed'])
    join_out = s['transition'].startswith('out:')
    nxt = rows[k + 1] if k + 1 < len(rows) else None
    ln = [l for l, off in r['lines'] if LINES[l]['kind'] == 'ON']
    if r['take'] == 'cont':
        p = max(j for j in range(k) if rows[j]['src'] == r['src'])
        return 'continue the take of row %d: in = its in + %.2f s' % (rows[p]['order'], r['start'] - rows[p]['start'])
    if ln:
        tail = '; the take runs on %.2f s under the next rows (L-cut)' % r['lcut'] if r['lcut'] else ''
        return 'word-led around %s: start 0.3 s before its first word%s' % (ln[0], tail)
    if join_out and nxt is not None and nxt['trans'] in ('wipe', 'flash', 'dissolve'):
        return 'end on the join out (%s): the last %.1f s of the clip, out 0.25 s before its end' % (s['transition'][5:], r['dur'] * (s0 + s1) / 2)
    lim = s['sec'] - (1.2 if join_out else 0.3)
    return 'best %.1f s inside 0.3-%.1f (avoid the last %s s%s)' % (r['dur'] * (s0 + s1) / 2, lim, '1.2' if join_out else '0.3', ': the join-out fill' if join_out else '')


EDITS = OrderedDict()
EDITS['TEASER'] = timeline('TEASER', TEASER, 90.0)
EDITS['TRAILER'] = timeline('TRAILER', TRAILER)
for k, (title, rows) in CUTS.items():
    EDITS[k] = timeline(k, rows, CUT_TARGET[k])

usage = defaultdict(list)   # shot -> [(edit, start, dur)]
for en, (rows, _, _) in EDITS.items():
    for r in rows:
        if r['kind'] == 'shot':
            usage[r['src']].append((en, r['start'], r['dur']))
if TEASER_FROZEN:   # B85: the teaser the laptop cut is the real one
    for k in list(usage):
        usage[k] = [u for u in usage[k] if u[0] != 'TEASER']
    for x in TEASER_FROZEN:
        usage[x['src']].append(('TEASER', x['start'], x['dur']))


def cue_times(edit):
    rows = {r['item']: r for r in EDITS[edit][0]}
    out = []
    for m in MUS:
        if m['edit'] != edit:
            continue
        a = rows[m['in_item']]['start'] + m['in_off']; b = rows[m['out_item']]['start'] + m['out_off']
        out.append(dict(m, t_in=round(a, 2), t_out=round(b, 2), length=round(b - a, 2)))
        n = re.findall(r'; (\d+) seconds; ', m['prompt'])
        if not n or abs(int(n[-1]) - (b - a)) > 1.5:
            PROBLEMS.append('%s: cue %s spans %.1f s but its prompt asks for %s s' % (edit, m['id'], b - a, n[-1] if n else '?'))
    return out


CUES = {e: cue_times(e) for e in ('TEASER', 'TRAILER')}


def cues_for_shot(sid):
    res = []
    for e, cl in CUES.items():
        for r in EDITS[e][0]:
            if r['src'] != sid:
                continue
            for c in cl:
                if c['t_in'] < r['end'] and c['t_out'] > r['start']:
                    res.append('%s %s-%s' % (c['id'], tc(c['t_in']), tc(c['t_out'])))
    return '; '.join(sorted(set(res))) or 'none (silence or sound only)'


# ---------------------------------------------------------------- global CSVs
def assets_csv():
    cols = ['id', 'type', 'name_en', 'name_hi', 'visual_spec', 'prompt', 'prompt_full', 'variants', 'status', 'used_in', 'notes']
    used = defaultdict(set)
    for s in S:
        for a in s['refs'].split(';') + s.get('ref_stack_frame', '').split(';'):
            used[a].add(s['shot'])
    rows = []
    for a in A:
        r = dict(a); r['used_in'] = ' '.join(sorted(used.get(a['id'], []))) or ('voice' if a['type'] == 'voice' else '-')
        rows.append(r)
    wcsv('assets.csv', cols, rows, 'HT1-ASSETS')
    for s in S:
        for a in s['refs'].split(';'):
            if a not in ASSETS:
                PROBLEMS.append('%s: ref %s not in assets.csv' % (s['shot'], a))
        for tag in re.findall(r'\[([A-Z0-9_]+)\]', s['frame_prompt']):
            if tag not in ASSETS:
                PROBLEMS.append('%s: tag [%s] not in assets.csv' % (s['shot'], tag))
            if tag not in s['refs'].split(';'):
                PROBLEMS.append('%s: tag [%s] missing from refs' % (s['shot'], tag))


EN_SUB = {'L01': 'Won.', 'L03': 'Won!', 'L08': '"Kālo\'smi lokakṣayakṛt pravṛddhaḥ."', 'L10': 'On the field of dharma, on Kurukshetra… what did they do, Sanjaya?', 'W01': 'Shame… shame…'}


def en_sub(lid):
    t = D[lid][0]
    return EN_SUB.get(lid, t) if t.startswith('[') else t


def lines_csv():
    cols = ['id', 'speaker', 'kind', 'text_hi', 'source', 'flag', 'delivery', 'est_s', 'words', 'subtitle', 'subtitle_en', 'tts_text', 'tts_v3', 'used_in', 'notes']
    rows = []
    lexmap = {x[1]: x[2] for x in LEX}
    v3_voices = {v[0] for v in VOX if 'eleven_v3' in v[-1]}   # B44: LOCKED voices that run on eleven_v3

    def v3_tag(d):   # the delivery column as one v3 direction tag: no refrain mark, no CE note, no Hindi
        d = re.sub(r'\s*\([^)]*\)', '', re.sub(r'^R\d+:\s*', '', d)).replace(';', ',')
        return ', '.join(p.strip() for p in d.split(',') if p.strip() and not re.search('[\u0900-\u097F]', p))
    for x in L:
        r = dict(x); r['est_s'] = est(x['id']); r['words'] = len(words(x['text_hi'])); r['subtitle_en'] = en_sub(x['id'])
        t = x['text_hi']
        for k, v in lexmap.items():
            if k in t and x['kind'] in ('OFF', 'WALLA'):
                t = t.replace(k, v)
        r['tts_text'] = t if x['kind'] in ('OFF', 'WALLA') else '(ON: model speech, then STS)'
        v3 = ''
        if (x['kind'] == 'OFF' and x['speaker'] in v3_voices) or (x['kind'] == 'ON' and x.get('v3')):
            # B69: an ON line may carry a v3 direction for its temp take (el_capped 1.7, a v3 cast row)
            v3 = x.get('v3') or '[%s] %s' % (v3_tag(x['delivery']), x['text_hi'])
            for k, v in lexmap.items():
                v3 = v3.replace(k, v)
        r['tts_v3'] = v3
        u = sorted({'%s %s' % (en, tc(a)) for en, (_, sp, _) in EDITS.items() for a, b, lid, i, s in sp if lid == x['id']})
        r['used_in'] = '; '.join(u) or 'ALT / spare'
        rows.append(r)
        if r['words'] > 15:
            PROBLEMS.append('%s: %d words (>15)' % (x['id'], r['words']))
    wcsv('lines.csv', cols, rows, 'HT1-LINES')
    cols = ['id', 'text', 'source', 'flag', 'en', 'te', 'ta', 'notes']
    wcsv('cards.csv', cols, [dict(c, en=D.get(c['id'], ('', '', ''))[0], te=D.get(c['id'], ('', '', ''))[1], ta=D.get(c['id'], ('', '', ''))[2]) for c in C], 'HT1-CARDS')


def voices_csv():
    cols = ['id', 'character', 'age', 'timbre', 'pace', 'emotional_range', 'divine_or_human', 'family', 'processing', 'candidates', 'status', 'settings', 'lines']
    rows = []
    for v in VOX:
        r = dict(zip(cols[:-1], v)); r['lines'] = ' '.join(x['id'] for x in L if x['speaker'] == v[0]) or '-'
        rows.append(r)
    wcsv('voices.csv', cols, rows, 'HT1-VOICES')
    spk = {x['speaker'] for x in L}
    for s_ in spk:
        if s_ not in {v[0] for v in VOX}:
            PROBLEMS.append('speaker %s has no voices.csv row' % s_)


def misc_csv():
    wcsv('sounds.csv', ['id', 'type', 'prompt', 'sec', 'loop', 'reuse', 'level_lufs', 'seqs', 'notes'], SND, 'HT1-SOUNDS')
    wcsv('lexicon.csv', ['key', 'devanagari', 'respelling', 'notes'], [dict(zip(['key', 'devanagari', 'respelling', 'notes'], x)) for x in LEX], 'HT1-LEXICON')
    cols = ['scene', 'place', 'time', 'light', 'weather', 'cast', 'screen_direction', 'props_counts', 'grade_tag', 'grade_look']
    wcsv('continuity.csv', cols, [dict(zip(cols[:-1], x), grade_look=GRADES.get(x[8], '')) for x in CONT], 'HT1-CONTINUITY')
    cols = ['test', 'platform', 'account', 'shot', 'tests', 'pass_condition', 'if_pass', 'if_fail', 'updates', 'sec', 'frame_prompt', 'motion_prompt', 'refs']
    rows = []
    for t in DAY0:
        r = dict(zip(cols[:9], t)); s = SHOTS[t[3]]
        r.update(sec=s['sec'], frame_prompt=s['frame_prompt'], motion_prompt=s['motion_prompt'], refs=s['refs'])
        rows.append(r)
    wcsv('DAY0_TESTS.csv', cols, rows, 'HT1-DAY0')
    cols = ['id', 'hi', 'en', 'te', 'te_status', 'ta', 'ta_status', 'source', 'kind']
    rows = []
    for x in L:
        en, te, ta = D.get(x['id'], ('MISSING', 'MISSING', 'MISSING'))
        if 'MISSING' in (en, te, ta):
            PROBLEMS.append('dub missing for %s' % x['id'])
        rows.append(dict(id=x['id'], hi=x['text_hi'], en=en, te=te, te_status='NATIVE_CHECK', ta=ta, ta_status='NATIVE_CHECK', source=x['source'], kind=x['kind']))
    for c in C:
        if c['id'] == 'DISC':
            continue
        en, te, ta = D.get(c['id'], ('MISSING', 'MISSING', 'MISSING'))
        rows.append(dict(id=c['id'], hi=c['text'], en=en, te=te, te_status='NATIVE_CHECK', ta=ta, ta_status='NATIVE_CHECK', source=c['source'], kind='CARD'))
    wcsv('DUBS/dub_script.csv', cols, rows, 'HT1-DUBS')


# ---------------------------------------------------------------- SEQ packs
SHOT_COLS = ['shot', 'seq', 'scene', 'kind', 'speaker', 'text_hi', 'source', 'frame_id', 'refs', 'frame_prompt', 'motion_prompt', 'sec',
             'takes', 'platform_hint', 'sound_amb', 'sound_fx', 'music_cue', 'cut', 'speed', 'transition', 'grade_tag', 'continuity',
             'qc', 'est_s', 'start', 'risk', 'notes', 'line_id', 'priority', 'used_in', 'dna', 'camera', 'light', 'make_order', 'chain',
             'anchor', 'ref_stack_frame', 'ref_stack_motion', 'design_why']


def shot_row(s):
    r = dict(s)
    if s['line'] != '-':
        r['text_hi'] = LINES[s['line']]['text_hi']; r['source'] = LINES[s['line']]['source']
    else:
        r['text_hi'] = '-'; r['source'] = '-'
    r['line_id'] = s['line']
    r['music_cue'] = cues_for_shot(s['shot'])
    us = usage.get(s['shot'], [])
    r['est_s'] = max([u[2] for u in us], default=0) or s['sec'] - 0.6
    r['start'] = '; '.join('%s %s' % (e, tc(a)) for e, a, d in us) or ('behind every card' if s['seq'] == 'SQ_GFX' else 'ALT')
    r['used_in'] = ' '.join(sorted({e for e, a, d in us})) or ('every card (plate)' if s['seq'] == 'SQ_GFX' else 'ALT')
    r['priority'] = 'ALT' if s['alt'] else ('HERO' if s['hero'] else 'SUPPORT')
    if not (s.get('notes') or '').strip():
        r['notes'] = 'Scene "%s"; %s.' % (s['scene'], ('line %s, CE %s' % (s['line'], LINES[s['line']]['source'])) if s['line'] != '-' else 'picture and sound only')
    if s['kind'] == 'ON':
        r['cut'] = 'word-led: from 0.3 s before the first word to 0.35-0.5 s after the last (STT timings); tails per edit_plan'
    if not s['alt'] and not us and s['seq'] != 'SQ_GFX':
        PROBLEMS.append('%s is not ALT but no edit uses it' % s['shot'])
    return r


def qc_rows(s):
    rows = []
    base = [('ID', 'identity matches the attached plates (face, skin tone, beard, costume)', 'no visible drift in any third'),
            ('BODY', 'no morphing, extra or missing limbs, fingers or heads', 'clean in every frame'),
            ('LAST', 'last third of the clip is as clean as the first', 'no melt, no sudden change'),
            ('MATCH', 'light, place, costume and screen direction match continuity.csv', 'matches neighbours'),
            ('TEXT', 'no letters, logos or modern objects anywhere', 'none visible')]
    if s['kind'] == 'ON':
        base += [('WORDS', 'speech-to-text of the STS output equals the line', 'every word exact (lexicon respellings allowed)'),
                 ('LIPS', 'lips match the STS voice', 'no visible slip > 2 frames'),
                 ('SILENT', 'everyone else keeps lips closed', 'yes')]
    if 'slow motion' in s['motion_prompt']:
        base.append(('FREEZE', 'slow motion is motion, not a freeze', 'no frozen frames > 0.3 s'))
    for i, c in enumerate([q.strip() for q in s['qc'].split(';') if q.strip()]):
        base.append(('S%d' % (i + 1), c, 'true in the chosen take'))
    for cid, chk, cond in base:
        rows.append(dict(shot=s['shot'], check_id=cid, check=chk, pass_condition=cond))
    return rows


def seq_packs():
    for sq, folder in SEQS.items():
        shots = [s for s in S if s['seq'] == sq]
        rows = [shot_row(s) for s in shots]
        wcsv(folder + '/shots.csv', SHOT_COLS, rows, 'HT1-%s-SHOTS' % sq)
        need = OrderedDict()
        for s in shots:
            for a in s['refs'].split(';'):
                need.setdefault(a, []).append(s['shot'])
        wcsv(folder + '/assets_needed.csv', ['asset', 'type', 'status', 'name_en', 'shots'],
             [dict(asset=a, type=ASSETS[a]['type'], status=ASSETS[a]['status'], name_en=ASSETS[a]['name_en'], shots=' '.join(v)) for a, v in need.items() if a in ASSETS],
             'HT1-%s-ASSETS' % sq)
        snd = []
        ids = set()
        for s in shots:
            for f in s['sound_fx'].split(';') + [s['sound_amb']]:
                f = f.split('@')[0].strip()
                if f and f != '-':
                    ids.add(f)
        for x in SND:
            if x['id'] in ids or sq in x['seqs']:
                at = ['%s@%s' % (s['shot'], f.split('@')[1]) for s in shots for f in s['sound_fx'].split(';') if f.split('@')[0] == x['id'] and '@' in f]
                at += [s['shot'] for s in shots if s['sound_amb'] == x['id']]
                snd.append(dict(x, used_at=' '.join(at) or 'edit only'))
        for i in ids:
            if i not in {x['id'] for x in SND}:
                PROBLEMS.append('%s: sound %s has no sound row' % (sq, i))
        wcsv(folder + '/sound.csv', ['id', 'type', 'prompt', 'sec', 'loop', 'reuse', 'level_lufs', 'used_at', 'notes'], snd, 'HT1-%s-SOUND' % sq)
        mus = []
        for e, cl in CUES.items():
            for c in cl:
                touch = [s['shot'] for s in shots for r in EDITS[e][0] if r['src'] == s['shot'] and c['t_in'] < r['end'] and c['t_out'] > r['start']]
                if touch:
                    mus.append(dict(cue=c['id'], edit=e, t_in=tc(c['t_in']), t_out=tc(c['t_out']), length=c['length'], shots=' '.join(sorted(set(touch))), prompt=c['prompt']))
        if not mus:
            mus.append(dict(cue='none', edit='-', t_in='-', t_out='-', length=0, shots='-', prompt='No music cue touches this unit (sound only).'))
        wcsv(folder + '/music.csv', ['cue', 'edit', 't_in', 't_out', 'length', 'shots', 'prompt'], mus, 'HT1-%s-MUSIC' % sq)
        ep = []
        for s in shots:
            for e, a, d in usage.get(s['shot'], []):
                er = TEASER_FROZEN if (e == 'TEASER' and TEASER_FROZEN) else EDITS[e][0]
                r = next(r for r in er if r['src'] == s['shot'] and abs(r['start'] - a) < 1e-6)
                ep.append(dict(shot=s['shot'], edit=e, order=r['order'], start=tc(a), dur=d, speed=r['speed'], transition=r['trans'], letterbox=r['lb'], grade_tag=s['grade_tag'], note=r['note']))
        if not ep:
            ep.append(dict(shot='-', edit='-', order='-', start='-', dur=0, speed='-', transition='-', letterbox='-', grade_tag='-', note='ALT unit'))
        wcsv(folder + '/edit_plan.csv', ['shot', 'edit', 'order', 'start', 'dur', 'speed', 'transition', 'letterbox', 'grade_tag', 'note'], ep, 'HT1-%s-EDIT' % sq)
        q = []
        for s in shots:
            q += qc_rows(s)
        wcsv(folder + '/qc.csv', ['shot', 'check_id', 'check', 'pass_condition'], q, 'HT1-%s-QC' % sq)
        # screenplay
        md = ['# %s screenplay' % folder, 'id: HT1-%s-SP · version: %s · date: %s · status: READY' % (sq, VER, DATE), '']
        md.append('Shoot unit: every shot below is generated once and used by the teaser, trailer and cut-downs (see edit_plan.csv). '
                  'Spoken lines are Devanagari with speaker, CE source and delivery.')
        twins = {s['shot'][:-1]: s for s in shots if s['platform_hint'].endswith(' 9:16')}
        body = [s for s in shots if not s['platform_hint'].endswith(' 9:16')]
        scenes = []
        for s in body:
            if s['scene'] not in scenes:
                scenes.append(s['scene'])
        scenes.sort(key=lambda sc: int(re.match(r'S(\d+)', sc).group(1)) if re.match(r'S(\d+)', sc) else 99)
        for sc in scenes:              # one heading per scene; story order inside it; a 9:16 twin right under its source
            md += ['', '## %s' % sc]
            for s in [x for x in body if x['scene'] == sc]:
                pr = '' if not s['alt'] else ' (ALT)'
                md.append('')
                md.append('**%s**%s · %s · %d s × %d · %s' % (s['shot'], pr, s['kind'], s['sec'], s['takes'], s['platform_hint']))
                fp = s['frame_prompt'].split(' The shot as it must look: ', 1)[-1]   # B64-B65: an in-place edit reads as the shot itself
                desc = re.sub(r'\s*\[[A-Z0-9_]+\]', '', fp.split('. One single continuous shot')[0])
                md.append('%s.' % desc.rstrip('.'))
                if s['line'] != '-':
                    x = LINES[s['line']]
                    md.append('> **%s** (%s, CE %s, %s): "%s"  \n> *Delivery:* %s' % (x['speaker'], s['line'], x['source'], x['flag'], x['text_hi'], x['delivery']))
                v = twins.get(s['shot'])
                if v:
                    md += ['', '**%s** · %s · %d s × %d · %s' % (v['shot'], v['kind'], v['sec'], v['takes'], v['platform_hint']),
                           'Native 9:16 twin of %s: the same action%s, composed for the full vertical frame (prompts in shots.csv). '
                           'Made only after %s is approved; used only by the reels.' % (s['shot'], ' and line' if s['line'] != '-' else '', s['shot'])]
        wtext(folder + '/screenplay.md', '\n'.join(md) + '\n')


# ---------------------------------------------------------------- EDIT packs
def edit_pack(name, folder, label):
    rows, spoken, runtime = EDITS[name]
    cols = ['order', 'item', 'src', 'kind', 'start', 'dur', 'end', 'cut_rule', 'speed', 'transition', 'take', 'lcut', 'over', 'letterbox', 'grade_tag', 'lines', 'fx', 'music', 'card_text', 'note']
    out = []
    cl = CUES.get(name, [])
    for k, r in enumerate(rows):
        src = r['src']
        o = dict(order=r['order'], item=r['item'], src=src, kind=r['kind'], start=tc(r['start']), dur=r['dur'], end=tc(r['end']),
                 speed=r['speed'], transition=r['trans'], take=r['take'], lcut=r['lcut'] or '-', over=r['over'], letterbox=r['lb'], note=r['note'])
        if src in SHOTS:
            s = SHOTS[src]; o['grade_tag'] = s['grade_tag']
            o['cut_rule'] = cut_rule(rows, k)
        else:
            o['grade_tag'] = 'TITLE_GOLD' if r['kind'] == 'card' else '-'
            o['cut_rule'] = 'ember plate TT-GFX-01 behind the type' if r['kind'] == 'card' else 'pure black'
        o['card_text'] = CARDS[src]['text'] if src in CARDS else '-'
        o['lines'] = ' '.join('%s@%s' % (l, tc(r['start'] + off)) for l, off in r['lines']) or '-'
        o['fx'] = ' '.join('%s@%s' % (f, tc(r['start'] + off)) for f, off in r['fx']) or '-'
        o['music'] = ' '.join(c['id'] for c in cl if c['t_in'] < r['end'] and c['t_out'] > r['start']) or 'silence'
        out.append(o)
    wcsv(folder + '/edit_plan.csv', cols, out, 'HT1-%s-EDIT' % name)
    # sound spotting
    sp = []
    for a, b, lid, item, src in spoken:
        x = LINES[lid]
        sp.append(dict(t=tc(a), t_s=a, type='LINE-' + x['kind'], id=lid, speaker=x['speaker'], what=x['text_hi'], length=round(b - a, 2), level='-17 LUFS (narration above all)', note=x['delivery']))
    for r in rows:
        for f, off in r['fx']:
            row = next((x for x in SND if x['id'] == f), None)
            sp.append(dict(t=tc(r['start'] + off), t_s=r['start'] + off, type=(row or {}).get('type', 'SFX'), id=f, speaker='-', what=(row or {}).get('prompt', 'TTS walla, see lines.csv')[:140],
                           length=(row or {}).get('sec', ''), level=(row or {}).get('level_lufs', '-24'), note=r['item']))
        if r['src'] in SHOTS and SHOTS[r['src']]['sound_amb'] not in ('-', ''):
            a = SHOTS[r['src']]['sound_amb']
            sp.append(dict(t=tc(r['start']), t_s=r['start'], type='AMB', id=a, speaker='-', what='bed under %s for %.1f s' % (r['src'], r['dur']), length=r['dur'], level='-30', note='crossfade 0.3 s'))
    sp.sort(key=lambda x: x['t_s'])
    wcsv(folder + '/sound.csv', ['t', 'type', 'id', 'speaker', 'what', 'length', 'level', 'note'], sp, 'HT1-%s-SOUND' % name)
    if cl:
        wcsv(folder + '/music.csv', ['cue', 't_in', 't_out', 'length', 'fade_in', 'fade_out', 'duck', 'prompt', 'notes'],
             [dict(cue=c['id'], t_in=tc(c['t_in']), t_out=tc(c['t_out']), length=c['length'], fade_in='2.0 s (0 at a hard stop)', fade_out='2.5 s (0 at a hard stop)',
                   duck='-25 LUFS, ducked 6 dB under voice', prompt=c['prompt'], notes=c['notes']) for c in cl], 'HT1-%s-MUSIC' % name)
    # qc
    q = [('RUN', 'runtime of the master (without disclaimer)', '%s s ± 0.04' % runtime),
         ('LUFS', 'integrated loudness', '-14 LUFS ± 0.5; true peak ≤ -1 dBTP'),
         ('VOICE', 'every line audible over music', 'voice about -17 LUFS short-term; music ducked'),
         ('BLACK', 'black frames', 'only at the open and after the last frame'),
         ('JOIN', 'every flash, whip, wipe and dissolve (Craft v2)', 'on the row the plan names, its planned frames; never a black frame between shots (MB2)'),
         ('FREEZE', 'no frozen picture', 'none > 0.3 s except title holds'),
         ('WORDS', 'every spoken line matches lines.csv', 'STT of the final mix'),
         ('CARDS', 'card spelling and Devanagari shaping', 'matches cards.csv; no broken conjuncts'),
         ('HITS', 'the title hits land on the letters (five; the teaser\'s sung title four, र and त on the last, B68)', 'within 1 frame'),
         ('DIR', 'screen direction', 'Pandavas left facing right; Kauravas right facing left'),
         ('DISC', 'disclaimer card', 'present, 5 s, text verbatim from DISCLAIMERS.md §1'),
         ('SUBS', 'Hindi and English subtitles', 'in sync; Sanskrit lines carry the Hindi meaning'),
         ('CANON', 'CANON_KEEPER sign-off on lines.csv flags T and NR', 'signed in BRAIN_SEED/DECISIONS.md'),
         ('FAITH', 'RED_TEAM faith and policy pass', 'no deity mockery, no gore, dignity rules kept')]
    wcsv(folder + '/qc.csv', ['check_id', 'check', 'pass_condition'], [dict(check_id=a, check=b, pass_condition=c) for a, b, c in q], 'HT1-%s-QC' % name)
    # screenplay with timecodes
    md = ['# %s — %s' % (folder, label), 'id: HT1-%s-SP · version: %s · date: %s · status: READY' % (name, VER, DATE), '',
          'Runtime %s (%.1f s) + 5 s disclaimer. Time = start of the row. **[flash] [whip] [wipe]** = the join into that row (Craft v2); '
          '"same take" = back on the take after a cutaway; L-cut = the voice runs on under the next rows.' % (tc(runtime), runtime), '']
    md.append('| time | picture | sound and words |'); md.append('|---|---|---|')
    for r in rows:
        if r['src'] in SHOTS:
            pic = '%s · %s' % (r['src'], r['item'])
            if r['take'] == 'cont':
                pic += ' (same take)'
            if str(r['speed']) not in ('1.0', '1'):
                pic += ' · speed %s' % r['speed']
        elif r['src'] in CARDS:
            pic = 'CARD "%s"' % CARDS[r['src']]['text']
        else:
            pic = r['src'].lower()
        bits = []
        for l, off in r['lines']:
            x = LINES[l]
            bits.append('**%s** %s "%s"' % (x['speaker'], x['kind'], x['text_hi']))
        if r['fx']:
            bits.append('fx: ' + ', '.join(f for f, o in r['fx']))
        if r['note']:
            bits.append('*' + r['note'] + '*')
        if r['lcut']:
            bits.append('*L-cut %.2f s*' % r['lcut'])
        if r['trans'] != 'cut':
            pic = '**[%s]** %s' % (r['trans'], pic)
        md.append('| %s | %s | %s |' % (tc(r['start']), pic, ' · '.join(bits) or '-'))
    if name == 'TRAILER':
        md += ['', '## ALT inserts (only if Day-0 passes and the runtime allows)', '']
        md += ['- %s: %s' % a for a in TRAILER_ALT]
    wtext(folder + '/screenplay.md', '\n'.join(md) + '\n')
    # subtitles
    for lang in ('hi', 'en'):
        srt, n = [], 0
        for a, b, lid, item, src in spoken:
            x = LINES[lid]
            if lang == 'hi':
                text = x['subtitle'] or x['text_hi']
            else:
                text = en_sub(lid)
            n += 1
            srt.append('%d\n%s --> %s\n%s\n' % (n, srt_tc(a), srt_tc(max(b, a + 1.0)), text))
        wtext('%s/subtitles_%s.srt' % (folder, lang), '\n'.join(srt))


def cutdowns():
    rows = []
    for k, (title, rs) in CUTS.items():
        tl, sp, rt = EDITS[k]
        for r in tl:
            rows.append(dict(cut=k, title=title, order=r['order'], item=r['item'], src=r['src'], start=tc(r['start']), dur=r['dur'],
                             speed=r['speed'], transition=r['trans'], take=r['take'], lcut=r['lcut'] or '-', over=r['over'],
                             vertical='yes' if k in VERTICAL_CUTS else '-',
                             lines=' '.join('%s@%s' % (l, tc(r['start'] + o)) for l, o in r['lines']) or '-',
                             fx=' '.join('%s@%s' % (f, tc(r['start'] + o)) for f, o in r['fx']) or '-', letterbox=r['lb'], v_crop_x=r.get('vx', 0.5),
                             card_text=CARDS[r['src']]['text'] if r['src'] in CARDS else '-', runtime=rt, target=CUT_TARGET[k]))
    wcsv('CUTDOWNS/cutdowns.csv', ['cut', 'title', 'order', 'item', 'src', 'start', 'dur', 'speed', 'transition', 'take', 'lcut', 'over', 'vertical', 'lines', 'fx', 'letterbox', 'v_crop_x', 'card_text', 'runtime', 'target'], rows, 'HT1-CUTDOWNS')


# ---------------------------------------------------------------- capacity
def capacity():
    acc = defaultdict(lambda: [0, 0]); seq = OrderedDict()
    for s in S:
        k = s['platform_hint'].replace(' 9:16', ''); cost = s['sec'] * s['takes']
        acc[k][1 if s['alt'] else 0] += cost
        d = seq.setdefault(s['seq'], [0, 0, 0, 0]); d[0] += 1; d[1 if not s['alt'] else 2] += cost; d[3] += s['sec']
    c_tests = sum(SHOTS[t[3]]['sec'] for t in DAY0 if t[1].startswith('Flow'))
    v_extra = sum(SHOTS[t[3]]['sec'] for t in DAY0 if t[0].endswith('v'))
    on_rows = [s for s in S if s['kind'] == 'ON' and s['seq'] in ('SQ_HALL', 'SQ_FIELD', 'SQ_NIGHT', 'SQ_EXILE') and not s['alt']]
    on_fallback = sum(s['sec'] * s['takes'] for s in on_rows) * 3
    war_fallback = sum(s['sec'] * s['takes'] for s in S if s['seq'] == 'SQ_WAR' and not s['alt']) * 3
    lines = ['# CAPACITY_T — seconds and credits for Handoff 1', 'id: HT1-CAP · version: %s · date: %s · status: READY' % (VER, DATE), '',
             'Generated by `_gen/make_kit.py` from shots.csv. Planned = sec × takes (upper bound; most hero shots need 2 of 3 takes) [E].', '',
             '| Unit | Shots | Main s (sec×takes) | ALT s | Platform / account |', '|---|---|---|---|---|']
    tot_main = tot_alt = 0
    for sq, (n, main, alt, _) in seq.items():
        plat = sorted({s['platform_hint'] for s in S if s['seq'] == sq})
        lines.append('| %s | %d | %d | %d | %s |' % (sq, n, main, alt, ', '.join(plat)))
        tot_main += main; tot_alt += alt
    lines += ['| **Total (Vids + Flow)** | %d | **%d** | %d | |' % (len(S), tot_main, tot_alt), '']
    lines += ['## Per account (Vids, 500 s each this month)', '', '| Account | Main s | ALT s | Left of 500 s |', '|---|---|---|---|']
    vids_total = 0
    for k in sorted(acc):
        if k.startswith('Vids'):
            m, a = acc[k]; extra = v_extra if k == 'Vids W3' else 0
            vids_total += m + extra
            lines.append('| %s | %d%s | %d | %d |' % (k, m + extra, ' (+%d Day-0 re-runs)' % extra if extra else '', a, 500 - m - extra - a))
            if m + extra + a > 500:
                PROBLEMS.append('%s over 500 s (%d)' % (k, m + extra + a))
    gfx = acc['Flow (Omni 1.2)'][0]
    lines += ['', '**Vids total:** %d s main of 2,000 s (%.0f%%). ALT adds %d s. Expected real use at about 2.2 takes per hero shot: about %d s [E].' % (
        vids_total, 100.0 * vids_total / 2000, sum(v[1] for k, v in acc.items() if k.startswith('Vids')), int(vids_total * 0.75)), '',
        '## Flow credits (about 3 credits per second on Omni 1.2 [E])', '',
        '| Item | Seconds | Credits [E] |', '|---|---|---|',
        '| GFX ember plate (2 takes) | %d | %d |' % (gfx, gfx * 3),
        '| Day-0 C1-C18 and K1-K%d (one take each) | %d | %d |' % (max(int(t[0][1:]) for t in DAY0 if re.match(r'K\d+$', t[0])), c_tests, c_tests * 3),
        '| Fallback if V3 fails: all ON rows of HALL, FIELD, NIGHT, EXILE on Flow | %d | %d |' % (on_fallback // 3, on_fallback),
        '| Fallback if V5 fails: SQ_WAR on Flow | %d | %d |' % (war_fallback // 3, war_fallback),
        '', 'Worst case (both fallbacks): about %d credits of about 4,000 a month (Google AI Pro gives 1,000 Flow credits a month per account; W1-W4 make 4,000) [V plan terms]. Unused credits do not roll over. Frames in Flow image mode are free (4 variants per prompt).' % (gfx * 3 + c_tests * 3 + on_fallback + war_fallback), '',
        '## Voice and sound (ElevenLabs Creator, 222,669 characters a month, resets 29 Dec)', '',
        '- OFF lines (TTS, 3 candidates for the pick + 2 retakes): about %d characters.' % (sum(len(x['text_hi']) for x in L if x['kind'] in ('OFF', 'WALLA')) * 5),
        '- Auditions: 12 characters × 3 voices × their own line: about 3,000 characters.',
        '- STS for %d ON lines × 2 takes and STT readbacks: billed by audio length (a few thousand credits) [E].' % len([x for x in L if x['kind'] == 'ON']),
        '- New sounds: %d (reuse %d made on 30 Nov). About %d s of generation [E].' % (len([x for x in SND if x['reuse'].startswith('NEW')]), len([x for x in SND if not x['reuse'].startswith('NEW')]), int(sum(float(x['sec']) for x in SND if x['reuse'].startswith('NEW')))),
        '', 'Music: our own AI music, %d cues (teaser %d, trailer %d): Flow Music first; ElevenLabs Music as the option, made by hand in its app '
        '(el_capped.py has no music command). Never another creator\'s music.' % (len(MUS), len(CUES['TEASER']), len(CUES['TRAILER']))]
    wtext('CAPACITY_T.md', '\n'.join(lines) + '\n')
    return tot_main, vids_total


def readmes():
    for sq, folder in SEQS.items():
        d = SEQ_DOC[sq]; shots = [s for s in S if s['seq'] == sq]
        main = [s for s in shots if not s['alt']]; alt = [s for s in shots if s['alt']]
        plat = ', '.join(sorted({s['platform_hint'] for s in shots}))
        used = sorted({e for s in shots for e, a, dd in usage.get(s['shot'], [])}, key=list(EDITS).index)
        md = ['# %s — %s' % (folder, d['title']), 'id: HT1-%s-README · version: %s · date: %s · status: READY' % (sq, VER, DATE), '',
              '**Purpose.** ' + d['purpose'], '',
              '| | |', '|---|---|',
              '| Production order | %d (0 = first, made with the Day-0 tests; 6 = last) |' % d['order'],
              '| Platform and account | %s (one sequence = one platform + one account) |' % plat,
              '| Shots | %d main + %d ALT; HERO: %s |' % (len(main), len(alt), ' '.join(s['shot'] for s in main if s['hero']) or '-'),
              '| Raw seconds | %d main + %d ALT (sec × takes, upper bound) |' % (sum(s['sec'] * s['takes'] for s in main), sum(s['sec'] * s['takes'] for s in alt)),
              '| Spectacle level | %d of 5 |' % d['spectacle'],
              '| Used in | %s |' % (', '.join(used) or 'every card'), '',
              '## What the owner looks for on the phone page', ''] + ['- ' + x for x in d['look']] + [
              '', '## Risks and fallbacks (from shots.csv)', '']
        rk = [(s['shot'], s['risk']) for s in shots if s['risk'] not in ('low', 'none', '-')]
        md += ['- **%s**: %s' % x for x in rk] or ['- none above low']
        md += ['', '## Files', '',
               '- `shots.csv`: one row per shot with final frame and motion prompts (MB2 §6 columns + line_id, priority, used_in).',
               '- `assets_needed.csv`: plates to attach; `sound.csv` and `music.csv`: what this unit needs; `edit_plan.csv`: where each shot lands.',
               '- `qc.csv`: checks per shot; `screenplay.md`: scenes and lines in Devanagari with CE source and delivery.',
               '', 'Run order: START_HERE.md step 6. Prompts are final: paste them as they are; map [TAGS] to the locked plates (BUILD_SPEC §1).']
        wtext(folder + '/README.md', '\n'.join(md) + '\n')
    for name, folder in (('TEASER', 'EDIT_TEASER'), ('TRAILER', 'EDIT_TRAILER')):
        d = EDIT_DOC[name]; rows, spoken, rt = EDITS[name]
        md = ['# %s — %s' % (folder, d['title']), 'id: HT1-%s-README · version: %s · date: %s · status: READY' % (name, VER, DATE), '',
              '**Concept.** ' + d['concept'], '',
              '| | |', '|---|---|',
              '| Runtime | %s (%.1f s) + 5 s disclaimer |' % (tc(rt), rt),
              '| Rows | %d (%d shots, %d cards) |' % (len(rows), sum(1 for r in rows if r['kind'] == 'shot'), sum(1 for r in rows if r['kind'] == 'card')),
              '| Spoken lines | %d (%s) |' % (len(spoken), ' '.join(x[2] for x in spoken)),
              '| Music cues | %s |' % ' '.join(c['id'] for c in CUES[name]),
              '| Spectacle level | %d of 5 |' % d['spectacle'], '',
              '## Beats (times computed from edit_plan.csv)', ''] + ['- %s %s' % (tc(rows[[r['item'] for r in rows].index(it)]['start']), b) for it, b in d['beats']] + ['', '## The owner checks', ''] + ['- ' + x for x in d['look']] + [
              '', '## Files', '',
              '- `edit_plan.csv`: the cut, row by row (start, dur, cut rule, letterbox, lines, fx, music, card text). `tools/build_edit.py` builds from it.',
              '- `sound.csv`: spotting list (every line, sfx and ambience bed with its time and level). `music.csv`: cue times, fades, ducking, prompts.',
              '- `screenplay.md`: the timecoded script. `subtitles_hi.srt`, `subtitles_en.srt`: sidecar subtitles. `qc.csv`: build checks.']
        wtext(folder + '/README.md', '\n'.join(md) + '\n')


def craft_files():
    cam, lit, dna = CR.library_rows(S)
    wcsv('CINEMA_CRAFT/camera_library.csv', list(cam[0]), cam, 'HT1-CAMERA-LIBRARY')
    wcsv('CINEMA_CRAFT/lighting_library.csv', list(lit[0]), lit, 'HT1-LIGHTING-LIBRARY')
    wcsv('CINEMA_CRAFT/scene_dna.csv', CR.DNA_COLS, dna, 'HT1-SCENE-DNA')
    cols = ['shot', 'seq', 'dna', 'make_order', 'chain', 'priority', 'used_in', 'camera', 'light', 'anchor', 'ref_stack_frame',
            'ref_stack_motion', 'design_why']
    rows = []
    for s in sorted(S, key=lambda s: (list(CR.DNA).index(s['dna']), int(s['make_order'].split()[1].split('/')[0]))):
        us = usage.get(s['shot'], [])
        rows.append(dict(s, priority='ALT' if s['alt'] else ('HERO' if s['hero'] else 'SUPPORT'),
                         used_in=' '.join(sorted({e for e, a, d in us})) or ('every card' if s['seq'] == 'SQ_GFX' else 'ALT')))
    wcsv('CINEMA_CRAFT/shot_design.csv', cols, rows, 'HT1-SHOT-DESIGN')
    g = [dict(grade=k, look=GRADES.get(k, ''), ffmpeg_vf=v or '-', finish=CR.FINISH_VF) for k, v in CR.GRADE_VF.items()]
    wcsv('CINEMA_CRAFT/grades.csv', ['grade', 'look', 'ffmpeg_vf', 'finish'], g, 'HT1-GRADES')
    for s in S:
        if s['seq'] != 'SQ_GFX' and s['grade_tag'] not in CR.GRADE_VF:
            PROBLEMS.append('%s: grade %s has no ffmpeg chain' % (s['shot'], s['grade_tag']))


def brain_assets():
    src = os.path.join(OUT, 'assets.csv')
    with open(src, encoding='utf-8-sig') as f:
        body = f.read().split('\n', 1)[1]
    wtext('BRAIN_SEED/ASSETS.csv', '\ufeff# id: HT1-BRAIN-ASSETS · version: %s · date: %s · status: READY (copy of assets.csv)\n' % (VER, DATE) + body)


def run():
    os.makedirs(OUT, exist_ok=True)
    assets_csv(); lines_csv(); voices_csv(); misc_csv(); seq_packs()
    edit_pack('TEASER', 'EDIT_TEASER', 'TEASER "प्रश्न"')
    edit_pack('TRAILER', 'EDIT_TRAILER', 'TRAILER "यदाश्रौषम्"')
    PROBLEMS.extend(CRAFT_PROBLEMS)
    cutdowns(); readmes(); craft_files(); brain_assets()
    tm, vt = capacity()
    print('wrote %d files; teaser %.1f s; trailer %.1f s; Vids main %d s' % (len(WRITTEN), EDITS['TEASER'][2], EDITS['TRAILER'][2], vt))
    for k in CUTS:
        print('  %s %.1f s' % (k, EDITS[k][2]))
    with open(os.path.join(HERE, 'last_problems.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(PROBLEMS))
    print('%d problems' % len(PROBLEMS))
    for p in PROBLEMS:
        print('  -', p)


if __name__ == '__main__':
    run()
