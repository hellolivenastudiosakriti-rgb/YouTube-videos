#!/usr/bin/env python3
"""mbx.py — Mahabharata Trilogy production compiler (stdlib only).

Single source of truth = the Markdown bibles in 04_Production/.
Commands (run from anywhere):
  python3 tools/mbx.py census     -> 01b_Cast_Census_GENERATED.md + build/cast_looks.csv
  python3 tools/mbx.py locations  -> build/locations.csv (validates 02_Location_Bible.md)
  python3 tools/mbx.py compile    -> parses Part*/P*C*.md shooting scripts and writes
                                     build/<chapter>_prompts.md, build/<chapter>_shots.csv,
                                     build/<chapter>_vo.csv, build/cue_sheet.csv,
                                     build/sfx_usage.csv, 05_Scene_Index_GENERATED.md
  python3 tools/mbx.py check      -> validation only (unknown IDs, missing DNA, timing)
  python3 tools/mbx.py audit [--fix] -> build/usage_audit.md: unused looks/locations/cues, PARTS and USED IN drift
  python3 tools/mbx.py all        -> census + locations + compile
"""
import csv, os, re, sys
from collections import OrderedDict, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # 04_Production
BUILD = os.path.join(ROOT, 'build')
CAST_MD = os.path.join(ROOT, '01_Cast_and_Look_Bible.md')
LOC_MD = os.path.join(ROOT, '02_Location_Bible.md')
AUDIO_MD = os.path.join(ROOT, '03_Audio_Bible.md')
PARTS = ('P1', 'P2', 'P3')
PART_NAME = {'P1': 'भाग १ — प्रतिज्ञा और सभा', 'P2': 'भाग २ — वन और शंख',
             'P3': 'भाग ३ — कुरुक्षेत्र और स्वर्गारोहण'}
ID_RE = re.compile(r'^[A-Z][A-Z0-9]*_[A-Z0-9_]+$')


def cells(line):
    line = line.strip()
    if not line.startswith('|') or set(line) <= set('|-: '):
        return None
    parts = [c.strip() for c in line.strip('|').split('|')]
    return parts


def read_tables(path):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, encoding='utf-8') as f:
        for ln in f:
            c = cells(ln)
            if c:
                rows.append(c)
    return rows


def parts_of(s):
    return [p for p in PARTS if p in s]


def prompt_text(s):
    """What an image or video model may read: the picture only.
    Research notes stay in the bibles and never reach a prompt: [square-bracket notes] and
    (brackets that hold a CE verse number) are dropped here."""
    s = re.sub(r'\s*\[[^\[\]]*\]', '', s)
    s = re.sub(r'\s*\((?:[^()]*?\b)?\d{1,2}\.\d{1,3}(?!\d*[ ]?(?:m|cm|mm|kg|s)\b)[^()]*\)', '', s)
    s = re.sub(r'\s+([;,.])', r'\1', s)
    s = re.sub(r'([;,])(?:\s*[;,.])+', r'\1', s)
    return re.sub(r'\s{2,}', ' ', s).strip(' ;,')


# ---------------------------------------------------------------- cast
def load_cast():
    chars, looks, groups, extras, creatures = OrderedDict(), OrderedDict(), OrderedDict(), OrderedDict(), OrderedDict()
    for c in read_tables(CAST_MD):
        k = c[0]
        if k.startswith('CH_') and len(c) >= 7:
            chars[k] = dict(id=k, name=c[1], tier=c[2], face=prompt_text(c[3]), never=c[4], ce=c[5], vox=c[6])
        elif len(c) >= 8 and c[1].startswith('CH_') and ID_RE.match(k):
            looks[k] = dict(id=k, char=c[1], name=c[2], age=c[3], parts=parts_of(c[4]),
                            sheet=c[5], used=c[6], dna=prompt_text(c[7]))
        elif k.startswith('GRP_') and len(c) >= 4:
            groups[k] = dict(id=k, members=[m.strip() for m in c[1].split(',')], parts=parts_of(c[2]), comp=c[3])
        elif k.startswith('X_') and len(c) >= 4:
            extras[k] = dict(id=k, type=c[1], parts=parts_of(c[2]), dna=prompt_text(c[3]))
        elif k.startswith('CR_') and len(c) >= 4:
            creatures[k] = dict(id=k, name=c[1], parts=parts_of(c[2]), dna=prompt_text(c[3]))
    return chars, looks, groups, extras, creatures


def look_dna(look, chars):
    ch = chars.get(look['char'], {})
    face = ch.get('face', '')
    return f"{face}; {look['dna']}" if face else look['dna']


def sheet_unit(look):
    s = look['sheet']
    if s.startswith('group:'):
        return s.split(':', 1)[1]
    if s == 'vfx':
        return None
    return look['id']


STYLE_SHEET = ("photoreal character reference sheet, 65mm large-format film still look, Iron Age India c. 1000 BCE "
               "(hand-loom cotton, wild silk, deerskin, bark cloth, bronze and iron, gold worked by hand), "
               "real skin texture with pores, natural soft studio light, plain mid-grey seamless background")
SHEET_LAYOUT = ("layout: full-body front, three-quarter, profile and back views in one row; below them head close-ups "
                "with neutral, rage and grief expressions; identical face, body and costume in every view")
SHEET_NEG = "text, captions, watermark, logo, modern clothing, plastic jewellery, glowing aura, halo, fantasy armour"


def cmd_census():
    chars, looks, groups, extras, creatures = load_cast()
    os.makedirs(BUILD, exist_ok=True)
    errors = []
    for l in looks.values():
        if l['char'] not in chars:
            errors.append(f"LOOK {l['id']}: unknown CHAR {l['char']}")
        if not l['parts']:
            errors.append(f"LOOK {l['id']}: no PARTS")
        s = l['sheet']
        if s.startswith('group:') and s.split(':', 1)[1] not in groups:
            errors.append(f"LOOK {l['id']}: unknown group {s}")
    for g in groups.values():
        for m in g['members']:
            if m not in looks:
                errors.append(f"GROUP {g['id']}: unknown member {m}")
    used_chars = OrderedDict()
    for l in looks.values():
        used_chars.setdefault(l['char'], []).append(l['id'])

    def char_parts(cid):
        ps = set()
        for lid in used_chars.get(cid, []):
            ps.update(looks[lid]['parts'])
        return [p for p in PARTS if p in ps]

    # who actually speaks in each part — counted from the dialogue lines of the scripts
    # (a character with a voice who never speaks in a part needs no voice work there)
    spoken = defaultdict(set)
    vox2char = {c['vox']: cid for cid, c in chars.items() if c['vox'] not in ('—', '')}
    for ch in all_chapters():
        for sc in ch['scenes']:
            for ln in sc['lines'].values():
                if ln['vox'] == '—':
                    continue
                if ln['who'] in looks:
                    spoken[ch['id'][:2]].add(looks[ln['who']]['char'])
                elif ln['vox'] in vox2char:
                    spoken[ch['id'][:2]].add(vox2char[ln['vox']])
    spoken['ALL'] = set().union(*[spoken[p] for p in PARTS])

    stats = {}
    for p in PARTS + ('ALL',):
        sel = [l for l in looks.values() if p == 'ALL' or p in l['parts']]
        cset = OrderedDict((l['char'], 1) for l in sel)
        speaking = sorted(spoken[p])
        tiers = defaultdict(int)
        for c in cset:
            tiers[chars[c]['tier']] += 1
        units = OrderedDict()
        vfx = 0
        for l in sel:
            u = sheet_unit(l)
            if u is None:
                vfx += 1
            else:
                units[u] = 1
        ex = [x for x in extras.values() if p == 'ALL' or p in x['parts']]
        cr = [x for x in creatures.values() if p == 'ALL' or p in x['parts']]
        stats[p] = dict(chars=len(cset), speaking=len(speaking), tiers=dict(tiers), looks=len(sel),
                        sheets=len(units), vfx=vfx, extras=len(ex), creatures=len(cr), char_ids=list(cset))

    # sheets first needed in each part (production order)
    first_need = OrderedDict((p, []) for p in PARTS)
    seen = set()
    for p in PARTS:
        for l in looks.values():
            if p in l['parts']:
                u = sheet_unit(l)
                if u and u not in seen:
                    seen.add(u)
                    first_need[p].append(u)

    out = []
    w = out.append
    w('# CAST CENSUS — AUTO-GENERATED (do not edit by hand)')
    w(f'Source: `01_Cast_and_Look_Bible.md` · generator: `tools/mbx.py census`\n')
    w('## 1. Kitne characters lagenge — summary\n')
    w('| | भाग १ | भाग २ | भाग ३ | **पूरी त्रयी (unique)** |')
    w('|---|---|---|---|---|')
    def row(label, key):
        w(f"| {label} | {stats['P1'][key]} | {stats['P2'][key]} | {stats['P3'][key]} | **{stats['ALL'][key]}** |")
    row('Named characters / beings (on screen)', 'chars')
    row('…of which speaking (own voice ID)', 'speaking')
    row('Looks (age + costume states)', 'looks')
    row('**Reference sheets to make** (group sheet = 1)', 'sheets')
    row('VFX design boards (no face sheet)', 'vfx')
    row('Extras crowd-type sheets', 'extras')
    row('Creature / animal / emblem sheets', 'creatures')
    for t in ('T1', 'T2', 'T3'):
        w(f"| Tier {t} characters | {stats['P1']['tiers'].get(t,0)} | {stats['P2']['tiers'].get(t,0)} | {stats['P3']['tiers'].get(t,0)} | **{stats['ALL']['tiers'].get(t,0)}** |")
    total_sheets = stats['ALL']['sheets'] + stats['ALL']['extras'] + stats['ALL']['creatures']
    w(f"\n**Grand total reference images (characters + extras + creatures): {total_sheets}** "
      f"(+ {stats['ALL']['vfx']} VFX design boards).\n")
    w('## 2. Production order — sheets that must exist BEFORE each part starts\n')
    w('| Part | New character sheets | Carried over from earlier parts |')
    w('|---|---|---|')
    carried = 0
    for p in PARTS:
        need_here = OrderedDict()
        for l in looks.values():
            if p in l['parts']:
                u = sheet_unit(l)
                if u:
                    need_here[u] = 1
        new = len(first_need[p])
        w(f"| {PART_NAME[p]} | **{new}** | {len(need_here) - new} |")
    w('\nTier key: **T1** hero (full turnaround + expressions, every look) · **T2** supporting (full sheet) · **T3** cameo (single sheet or group sheet).\n')

    w('## 3. Part-wise cast list (CHAR → looks used in that part)\n')
    for p in PARTS:
        w(f'### {PART_NAME[p]} — {stats[p]["chars"]} characters · {stats[p]["looks"]} looks · {stats[p]["sheets"]} sheets\n')
        w('| Tier | CHAR | नाम | Looks in this part | Voice |')
        w('|---|---|---|---|---|')
        for cid in sorted(stats[p]['char_ids'], key=lambda c: (chars[c]['tier'], list(chars).index(c))):
            ls = [lid for lid in used_chars[cid] if p in looks[lid]['parts']]
            w(f"| {chars[cid]['tier']} | `{cid}` | {chars[cid]['name']} | {' · '.join('`'+x+'`' for x in ls)} | {chars[cid]['vox']} |")
        w('')
    w('## 4. Group sheets\n')
    for g in groups.values():
        w(f"* `{g['id']}` ({', '.join(g['parts'])}): {', '.join(g['members'])} — {g['comp']}")
    w('\n## 5. Sheet-generation prompts (copy-paste; one per sheet)\n')
    w('Use the same image model for every sheet; for every later look of a character, attach that character\'s FIRST approved sheet as the face reference.\n')
    for cid, lids in used_chars.items():
        ch = chars[cid]
        w(f"<details><summary><b>{cid}</b> — {ch['name']} ({ch['tier']}, {len(lids)} looks)</summary>\n")
        for lid in lids:
            l = looks[lid]
            if l['sheet'] == 'vfx':
                w(f"**{lid} · {l['name']}** — VFX design board (no face sheet): {l['dna']}\n")
                continue
            if l['sheet'].startswith('group:'):
                w(f"**{lid} · {l['name']}** — part of group sheet `{l['sheet'][6:]}`\n")
                continue
            w(f"**{lid} · {l['name']} · age {l['age']} · {', '.join(l['parts'])}**")
            w('```text')
            w(f"{STYLE_SHEET}. Subject: {look_dna(l, chars)}. {SHEET_LAYOUT}.")
            w(f"Avoid: {SHEET_NEG}{'; ' + ch['never'] if ch['never'] not in ('—', '') else ''}.")
            w('```')
        w('</details>\n')
    for gid, g in groups.items():
        w(f"<details><summary><b>{gid}</b> — group sheet</summary>\n")
        w('```text')
        mem = '; '.join(f"{m}: {look_dna(looks[m], chars)}" for m in g['members'] if m in looks)
        w(f"{STYLE_SHEET}. Group reference sheet — {g['comp']}. Characters: {mem}. Each figure full-body front and 3/4, face close-up; same lighting.")
        w(f"Avoid: {SHEET_NEG}.")
        w('```\n</details>\n')
    w('## 6. Extras & creatures (one sheet each)\n')
    for x in extras.values():
        w(f"* `{x['id']}` ({', '.join(x['parts'])}) — {x['type']}: `{STYLE_SHEET}. Crowd type sheet: {x['dna']}; six varied individuals, full body.`")
    for x in creatures.values():
        w(f"* `{x['id']}` ({', '.join(x['parts'])}) — {x['name']}: `photoreal wildlife reference, natural light: {x['dna']}; side, front and 3/4 views.`")
    if errors:
        w('\n## ⚠ VALIDATION ERRORS\n')
        for e in errors:
            w(f'* {e}')
    with open(os.path.join(ROOT, '01b_Cast_Census_GENERATED.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    with open(os.path.join(BUILD, 'cast_looks.csv'), 'w', encoding='utf-8', newline='') as f:
        cw = csv.writer(f)
        cw.writerow(['LOOK', 'CHAR', 'NAME', 'LOOK_NAME', 'AGE', 'PARTS', 'SHEET', 'USED_IN', 'VOX', 'FULL_DNA', 'NEVER'])
        for l in looks.values():
            ch = chars.get(l['char'], {})
            cw.writerow([l['id'], l['char'], ch.get('name', ''), l['name'], l['age'], ' '.join(l['parts']),
                         l['sheet'], l['used'], ch.get('vox', ''), look_dna(l, chars), ch.get('never', '')])
    print('census:', {p: {k: v for k, v in stats[p].items() if k != 'char_ids'} for p in stats})
    if errors:
        print('ERRORS:', *errors, sep='\n  ')
    return stats, errors


# ---------------------------------------------------------------- locations
def load_locations():
    locs = OrderedDict()
    for c in read_tables(LOC_MD):
        if c[0].startswith('LOC_') and len(c) >= 5:
            locs[c[0]] = dict(id=c[0], name=c[1], parts=parts_of(c[2]), dna=prompt_text(c[3]), light=c[4])
    return locs


def load_style():
    style = OrderedDict()
    for c in read_tables(LOC_MD):
        if c[0].startswith('STY_') and len(c) >= 2:
            style[c[0]] = c[1]
    return style


def cmd_locations():
    locs = load_locations()
    os.makedirs(BUILD, exist_ok=True)
    with open(os.path.join(BUILD, 'locations.csv'), 'w', encoding='utf-8', newline='') as f:
        cw = csv.writer(f)
        cw.writerow(['LOC', 'NAME', 'PARTS', 'DNA', 'LIGHT_VARIANTS'])
        for l in locs.values():
            cw.writerow([l['id'], l['name'], ' '.join(l['parts']), l['dna'], l['light']])
    print('locations:', len(locs), {p: sum(1 for l in locs.values() if p in l['parts']) for p in PARTS})
    return locs


# ---------------------------------------------------------------- audio
def mmss(x):
    m = re.match(r'^(\d+):(\d\d)$', (x or '').strip())
    return int(m.group(1)) * 60 + int(m.group(2)) if m else 0


def audio_totals(cues, sfx, vox):
    t = defaultdict(lambda: [0, 0])
    for c in cues.values():
        key = ('THEME-' if c['id'].startswith('THM_') else 'TRAILER-' if c['id'].startswith('MUS_TRL_') else '') + c['tool']
        t[key][0] += 1
        t[key][1] += mmss(c['dur'])
    loops = sum(1 for x in sfx.values() if 'LOOP' in x.get('len', ''))
    return t, len(sfx), loops, len(vox)


def load_audio():
    cues, sfx, vox = OrderedDict(), OrderedDict(), OrderedDict()
    for c in read_tables(AUDIO_MD):
        k = c[0]
        if k.startswith('SFX_') and len(c) >= 4:
            sfx[k] = dict(id=k, name=c[1], tool=c[2], prompt=c[3], len=(c[4] if len(c) > 4 else ''))
        elif re.match(r'^VOX_', k) and len(c) >= 4:
            vox[k] = dict(id=k, who=c[1], design=c[2], settings=c[3])
        elif re.match(r'^(MUS|THM)_', k) and len(c) >= 4:
            cues[k] = dict(id=k, name=c[1], tool=c[2], prompt=c[3], dur=(c[4] if len(c) > 4 else ''))
    return cues, sfx, vox


# ---------------------------------------------------------------- shooting scripts
SCENE_RE = re.compile(r'^##\s+((?:P[123]C|TRL)\d\dS\d{2,3})\s*·\s*(.+?)\s*·\s*⏱\s*(\d+):(\d\d)\s*$')
CH_RE = re.compile(r'^#\s+((?:P[123]C|TRL)\d\d)\s*·\s*(.+)$')
LINE_RE = re.compile(r'^-\s*(L\d{2,3})\s*·\s*([A-Z0-9_]+|VO|SFX)\s*(?:\(([^)]*)\))?\s*·\s*(VOX_[A-Z0-9_]+|—)\s*·\s*((?:\[[^\]]*\]\s*)*)(.*)$')
META_RE = re.compile(r'^-\s*\*\*(LOC|CAST|CE|HOOK|MUSIC|AMB|SFX|NOTE|BEAT|NOT CE)\s*:?\s*\*\*\s*:?\s*(.*)$')
CE_TAG_RE = re.compile(r'\s*\{((?:CE|CREATIVE|NOT CE)[^}]*)\}\s*$')
SUB_RE = re.compile(r'^-\s*(L\d{2,3})\s*·\s*(EN|HI)\s*·\s*(.+)$')
VO_REF_RE = re.compile(r'VO\s*=\s*(P[123]C\d\dS\d{2,3})\s+(L\d{2,3})')
TC_RE = re.compile(r'^(\d+):(\d\d(?:\.\d+)?)\s*[–-]\s*(\d+):(\d\d(?:\.\d+)?)$')
SHOT_HDR = ['SHOT', 'SEC', 'MODE', 'CAST', 'CAMERA', 'ACTION', 'LINES', 'SOUND']


def parse_chapter(path):
    ch = dict(id=None, title='', scenes=[], path=path)
    sc = None
    with open(path, encoding='utf-8') as f:
        for raw in f:
            ln = raw.rstrip('\n')
            m = CH_RE.match(ln)
            if m and not ch['id']:
                ch['id'], ch['title'] = m.group(1), m.group(2).strip()
                continue
            m = SCENE_RE.match(ln)
            if m:
                sc = dict(id=m.group(1), head=m.group(2), dur=int(m.group(3)) * 60 + int(m.group(4)),
                          meta=defaultdict(str), shots=[], lines=OrderedDict(), subs={})
                ch['scenes'].append(sc)
                continue
            if sc is None:
                continue
            m = META_RE.match(ln)
            if m:
                sc['meta'][m.group(1)] += (' ' if sc['meta'][m.group(1)] else '') + m.group(2).strip()
                continue
            m = SUB_RE.match(ln)
            if m:
                sc['subs'][(m.group(1), m.group(2))] = m.group(3).strip()
                continue
            m = LINE_RE.match(ln)
            if m:
                text = m.group(6).strip()
                ce = ''
                mt = CE_TAG_RE.search(text)
                if mt:
                    ce, text = mt.group(1), text[:mt.start()].strip()
                sc['lines'][m.group(1)] = dict(id=m.group(1), who=m.group(2), mod=m.group(3) or '',
                                               vox=m.group(4), tag=(m.group(5) or '').strip(), text=text, ce=ce)
                continue
            c = cells(ln)
            if c and len(c) >= 8 and re.match(r'^\d{2}[a-z]?$', c[0]):
                sh = dict(zip(SHOT_HDR, c[:8]))
                # trailer tables carry two more columns: TC (screen in–out) and SOURCE (film clip)
                sh['TC'] = c[8] if len(c) > 8 else ''
                sh['SRC'] = c[9] if len(c) > 9 else ''
                sc['shots'].append(sh)
    return ch


def expand_secs(sec):
    m = re.match(r'^(\d+)\s*[x×]\s*(\d+)$', sec.strip())
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.match(r'^(\d+)$', sec.strip())
    if m:
        return int(m.group(1)), 1
    return 8, 1


def line_ids(spec, scene_lines):
    spec = spec.strip()
    if not spec or spec == '—':
        return []
    ids = []
    for part in re.split(r'[,\s]+', spec):
        m = re.match(r'^L(\d{2,3})[–-]L?(\d{2,3})$', part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            width = len(m.group(1))
            ids += [f'L{n:0{width}d}' for n in range(a, b + 1)]
        elif re.match(r'^L\d{2,3}$', part):
            ids.append(part)
    return ids


# ---------------------------------------------------------------- trailer (TRL##): every frame and every word is the film's own
def on_camera(sc, lid):
    ln_ = sc['lines'].get(lid)
    return (bool(ln_) and ln_['who'] not in ('VO', 'SFX') and ln_['mod'].strip().upper() not in ('V.O.', 'VO', 'O.S.')
            and ln_['vox'] != '—' and not ln_['who'].startswith('X_'))


def film_tables(chapters):
    shots, lines = {}, {}
    for c_ in chapters:
        if c_['id'] and not c_['id'].startswith('TRL'):
            for s_ in c_['scenes']:
                for h_ in s_['shots']:
                    shots[f"{s_['id']}-{h_['SHOT']}"] = (s_, h_)
                for l_, ln_ in s_['lines'].items():
                    lines[(s_['id'], l_)] = ln_
    return shots, lines


def tc_secs(m, s):
    return int(m) * 60 + float(s)


def fmt_tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def srt_tc(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def words(s):
    return re.sub(r'[…—–\-,।॥!?;:"\'“”‘’()\[\]{}.]', ' ', s).split()


def is_excerpt(part, whole):
    it = iter(words(whole))
    return all(w in it for w in words(part))


def trailer_row(sc, sh, film_shots, problems):
    clip = f"{sc['id']}-{sh['SHOT']}"
    mode = sh['MODE'].strip().upper()
    tc = sh['TC'].strip()
    row = dict(clip=clip, scene=sc['id'], tc=tc, tin=None, tout=None, mode=mode, src='', cast='', picture='',
               lines=line_ids(sh['LINES'], sc['lines']), sound=sh['SOUND'], card='', card_en='', note=sh['CAMERA'],
               film_secs=0)
    if tc.lower() != 'layer':
        m = TC_RE.match(tc)
        if not m:
            problems.append(f"{clip}: TC '{tc}' is not 'm:ss.s–m:ss.s'")
        else:
            row['tin'], row['tout'] = tc_secs(m.group(1), m.group(2)), tc_secs(m.group(3), m.group(4))
            if row['tout'] <= row['tin']:
                problems.append(f"{clip}: TC ends before it starts")
    cam = [l for l in row['lines'] if on_camera(sc, l)]
    if mode == 'PULL':
        src = sh['SRC'].strip()
        fs = film_shots.get(src)
        if not fs:
            problems.append(f"{clip}: PULL source '{src}' is not a shot in any chapter")
            return row
        fsc, fsh = fs
        fcam = [l for l in line_ids(fsh['LINES'], fsc['lines']) if on_camera(fsc, l)]
        fsec, fn = expand_secs(fsh['SEC'])
        takes = max(fn, len(fcam))
        take = ''
        for l in cam:
            mm = VO_REF_RE.search(sc['lines'][l]['ce'])
            if not mm or mm.group(1) != fsc['id'] or mm.group(2) not in fcam:
                problems.append(f"{clip}: on-camera line {l} is not the line spoken in film clip {src} — lips would not match")
            else:
                take = f".{fcam.index(mm.group(2)) + 1}" if takes > 1 else ''
        if not cam and fcam:
            problems.append(f"{clip}: film clip {src} is a lip-sync take ({', '.join(fcam)}) but the trailer plays no line on it")
        act = fsh['ACTION'].strip()
        row.update(src=src + take, cast=fsh['CAST'], film_secs=fsec, loc=' '.join(re.findall(r'LOC_[A-Z0-9_]+', fsc['meta']['LOC'])),
                   picture=fsh['CAMERA'] + (f" — {act}" if act not in ('', '—') else ''))
    elif mode == 'GFX':
        m = re.search(r'CARD\s*“([^”]*)”(?:\s*‖\s*EN\s*“([^”]*)”)?', sh['ACTION'])
        if m:
            row['card'], row['card_en'] = m.group(1), (m.group(2) or '')
        row.update(src='GFX', picture=sh['CAMERA'])
        if cam:
            problems.append(f"{clip}: on-camera line on a graphics card")
    else:
        row.update(src='NEW', cast=sh['CAST'], picture=sh['CAMERA'], loc=' '.join(re.findall(r'LOC_[A-Z0-9_]+', sc['meta']['LOC'])))
        if cam:
            problems.append(f"{clip}: on-camera line {', '.join(cam)} in a newly generated shot — PULL the film clip that speaks it")
    return row


def trailer_outputs(ch, rows, film_lines, problems, check_only):
    cid = ch['id']
    t, acc, ends = 0.0, 0, {}
    for sc in ch['scenes']:
        acc += sc['dur']
        ends[sc['id']] = acc
    for r in rows:
        if r['tin'] is None:
            continue
        if abs(r['tin'] - t) > 0.01:
            problems.append(f"{r['clip']}: starts at {fmt_tc(r['tin'])} but the previous shot ends at {fmt_tc(t)}")
        t = r['tout']
    for sc in ch['scenes']:
        last = [r['tout'] for r in rows if r['scene'] == sc['id'] and r['tin'] is not None]
        if last and abs(max(last) - ends[sc['id']]) > 0.01:
            problems.append(f"{sc['id']}: last shot ends at {fmt_tc(max(last))}, ⏱ puts the scene end at {fmt_tc(ends[sc['id']])}")
    en, hi = [], []
    for sc in ch['scenes']:
        for lid, ln in sc['lines'].items():
            m = VO_REF_RE.search(ln['ce'])
            if not m:
                problems.append(f"{sc['id']} {lid}: no 'VO = <scene> <line>' source — the trailer would need a new voice take")
            else:
                fl = film_lines.get((m.group(1), m.group(2)))
                if not fl:
                    problems.append(f"{sc['id']} {lid}: VO source {m.group(1)} {m.group(2)} does not exist")
                elif fl['vox'] != ln['vox'] or fl['who'] != ln['who']:
                    problems.append(f"{sc['id']} {lid}: {ln['who']}/{ln['vox']} but the film line is {fl['who']}/{fl['vox']}")
                elif not is_excerpt(ln['text'], fl['text']):
                    problems.append(f"{sc['id']} {lid}: not an excerpt of {m.group(1)} {m.group(2)} — the film take cannot be cut to it")
            span = [r for r in rows if r['scene'] == sc['id'] and lid in r['lines'] and r['tin'] is not None]
            if not span:
                problems.append(f"{sc['id']} {lid}: not placed on any shot")
                continue
            a, b = min(r['tin'] for r in span), max(r['tout'] for r in span)
            if (lid, 'EN') in sc['subs']:
                en.append((a, b, sc['subs'][(lid, 'EN')]))
            else:
                problems.append(f"{sc['id']} {lid}: no EN subtitle")
            if (lid, 'HI') in sc['subs']:
                hi.append((a, b, sc['subs'][(lid, 'HI')]))
    for r in rows:
        if r['mode'] == 'GFX' and r['card']:
            if r['card_en']:
                en.append((r['tin'], r['tout'], r['card_en']))
            else:
                problems.append(f"{r['clip']}: card has no EN text")
    # cut-downs: Trailer/TRL_CUTDOWNS.md — every row must be a trailer shot, every cut must add up
    cut_rows = []
    cpath = os.path.join(ROOT, 'Trailer', 'TRL_CUTDOWNS.md')
    by_clip = {r['clip']: r for r in rows}
    if os.path.exists(cpath):
        cut, target, t = None, 0, 0.0
        def close():
            if cut and abs(t - target) > 0.01:
                problems.append(f"{cut}: adds up to {t:.1f} s, target {target} s")
        for ln in open(cpath, encoding='utf-8'):
            m = re.match(r'^##\s+(CUT_\d+)\s*·.*⏲\s*(\d+)', ln)
            if m:
                close()
                cut, target, t = m.group(1), int(m.group(2)), 0.0
                continue
            c = cells(ln.rstrip('\n'))
            if cut and c and len(c) >= 4 and re.match(r'^\d{2}$', c[0]):
                if c[1] not in by_clip:
                    problems.append(f"{cut} row {c[0]}: {c[1]} is not a trailer shot")
                    continue
                try:
                    d = float(c[2])
                except ValueError:
                    problems.append(f"{cut} row {c[0]}: DUR '{c[2]}' is not a number")
                    continue
                r = by_clip[c[1]]
                cut_rows.append([cut, c[0], c[1], r['src'], fmt_tc(t), fmt_tc(t + d), f'{d:.1f}', c[3]])
                t += d
        close()
    if check_only:
        return
    def srt(items):
        return '\n'.join(f"{i}\n{srt_tc(a)} --> {srt_tc(b)}\n{txt}\n" for i, (a, b, txt) in enumerate(sorted(items), 1))
    with open(os.path.join(BUILD, f'{cid}_subtitles_en.srt'), 'w', encoding='utf-8') as f:
        f.write(srt(en))
    with open(os.path.join(BUILD, f'{cid}_subtitles_hi.srt'), 'w', encoding='utf-8') as f:
        f.write(srt(hi))
    sc_of = {sc['id']: sc for sc in ch['scenes']}
    def say(r):
        sc = sc_of[r['scene']]
        return ' / '.join(f"{l} {sc['lines'][l]['who']}: {sc['lines'][l]['text']}" for l in r['lines'] if l in sc['lines'])
    with open(os.path.join(BUILD, f'{cid}_EDL.csv'), 'w', encoding='utf-8', newline='') as f:
        cw = csv.writer(f)
        cw.writerow(['CLIP', 'TC_IN', 'TC_OUT', 'DUR', 'MODE', 'SOURCE', 'CAST', 'PICTURE', 'TRAILER_USE', 'LINES', 'SOUND', 'MUSIC'])
        for r in rows:
            cw.writerow([r['clip'], fmt_tc(r['tin']) if r['tin'] is not None else 'layer',
                         fmt_tc(r['tout']) if r['tout'] is not None else 'layer',
                         f"{r['tout'] - r['tin']:.1f}" if r['tin'] is not None else '', r['mode'], r['src'], r['cast'],
                         r['picture'], r['note'] if r['mode'] == 'PULL' else (r['card'] or ''), say(r), r['sound'],
                         sc_of[r['scene']]['meta']['MUSIC']])
    md = [f"# {cid} · {ch['title']} — EDL (auto-generated by `tools/mbx.py compile`)\n",
          'Har PULL row film ka asli clip hai (SOURCE = film clip ID + take). Trailer ke liye dobara generate NAHI hota — '
          'pehle film ka wahi clip banaiye (`build/<chapter>_prompts.md`), phir yahan cut kijiye. GFX = edit mein bana title card.\n']
    for sc in ch['scenes']:
        md.append(f"\n## {sc['id']} · {sc['head']} · ⏱ {sc['dur']//60}:{sc['dur']%60:02d} · MUSIC {sc['meta']['MUSIC']}\n")
        md.append('| TC | DUR | CLIP | SOURCE | PICTURE | LINE | SOUND |')
        md.append('|---|---|---|---|---|---|---|')
        for r in rows:
            if r['scene'] != sc['id']:
                continue
            tc = f"{fmt_tc(r['tin'])}–{fmt_tc(r['tout'])}" if r['tin'] is not None else 'layer'
            dur = f"{r['tout'] - r['tin']:.1f}" if r['tin'] is not None else '—'
            pic = r['picture'] + (f" · **use:** {r['note']}" if r['mode'] == 'PULL' and r['note'].strip() not in ('', '—', '=') else '')
            if r['card']:
                pic = f"**{r['card']}** · {r['card_en']}"
            md.append(f"| {tc} | {dur} | {r['clip']} | `{r['src']}` | {pic} | {say(r) or '—'} | {r['sound']} |")
    with open(os.path.join(BUILD, f'{cid}_EDL.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(md) + '\n')
    pulls = sorted({r['src'] for r in rows if r['mode'] == 'PULL'})
    with open(os.path.join(BUILD, f'{cid}_pull_list.csv'), 'w', encoding='utf-8', newline='') as f:
        cw = csv.writer(f)
        cw.writerow(['FILM_CLIP', 'PROMPT_FILE', 'TRAILER_CLIPS', 'TRAILER_TC', 'CAST', 'FILM_SHOT'])
        for src in pulls:
            us = [r for r in rows if r['src'] == src]
            cw.writerow([src, f"build/{src[:5]}_prompts.md", ' '.join(r['clip'] for r in us),
                         ' '.join(r['tc'] for r in us), us[0]['cast'], us[0]['picture']])
    with open(os.path.join(BUILD, f'{cid}_vo_pull.csv'), 'w', encoding='utf-8', newline='') as f:
        cw = csv.writer(f)
        cw.writerow(['TRAILER_SCENE', 'TRAILER_LINE', 'TC', 'FILM_SCENE', 'FILM_LINE', 'WHO', 'VOX', 'CUT_TO', 'FULL_FILM_LINE'])
        for sc in ch['scenes']:
            for lid, ln in sc['lines'].items():
                m = VO_REF_RE.search(ln['ce'])
                fl = film_lines.get((m.group(1), m.group(2))) if m else None
                span = [r for r in rows if r['scene'] == sc['id'] and lid in r['lines'] and r['tin'] is not None]
                tc = f"{fmt_tc(min(r['tin'] for r in span))}–{fmt_tc(max(r['tout'] for r in span))}" if span else ''
                cw.writerow([sc['id'], lid, tc, m.group(1) if m else '', m.group(2) if m else '', ln['who'], ln['vox'],
                             ln['text'], fl['text'] if fl else ''])
    # CE source sheet: every word and every card on screen, with its verse and the film take it is cut from
    ce = [f"# {cid} — CE SOURCES (auto-generated) · har shabd aur har card ka shlok\n",
          '| TC | Kaun | Trailer mein | English subtitle | CE | Film take |', '|---|---|---|---|---|---|']
    items = []
    for sc in ch['scenes']:
        for lid, ln in sc['lines'].items():
            span = [r for r in rows if r['scene'] == sc['id'] and lid in r['lines'] and r['tin'] is not None]
            if not span:
                continue
            m = VO_REF_RE.search(ln['ce'])
            cites = re.sub(r'\s*·\s*VO\s*=.*$', '', ln['ce'])
            items.append((min(r['tin'] for r in span), f"| {fmt_tc(min(r['tin'] for r in span))} | {ln['who']}"
                          + (f" ({ln['mod']})" if ln['mod'] else '') + f" | {ln['text']} | {sc['subs'].get((lid, 'EN'), '')} | "
                          f"{cites} | {m.group(1) + ' ' + m.group(2) if m else '—'} |"))
    for r in rows:
        if r['card']:
            items.append((r['tin'], f"| {fmt_tc(r['tin'])} | card | **{r['card']}** | {r['card_en']} | see TRAILER_BIBLE §6 | — |"))
    ce += [t for _, t in sorted(items)]
    with open(os.path.join(BUILD, f'{cid}_CE_sources.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(ce) + '\n')
    if cut_rows:
        with open(os.path.join(BUILD, f'{cid}_cutdowns.csv'), 'w', encoding='utf-8', newline='') as f:
            cw = csv.writer(f)
            cw.writerow(['CUT', 'ROW', 'TRAILER_CLIP', 'SOURCE', 'TC_IN', 'TC_OUT', 'DUR', 'NOTE'])
            cw.writerows(cut_rows)
    # every sheet and plate the trailer's clips need, in the order the trailer first needs them
    chars, looks, groups, extras, creatures = load_cast()
    locs = load_locations()
    need, where = [], defaultdict(list)
    for r in rows:
        for xid in CAST_ID_RE.findall(r.get('cast', '')):
            unit = sheet_unit(looks[xid]) if xid in looks else xid
            if unit and unit not in need:
                need.append(unit)
            if unit:
                where[unit].append(r['clip'])
        for lid in r.get('loc', '').split():
            if lid not in need:
                need.append(lid)
            where[lid].append(r['clip'])
    md = [f"# {cid} — SHEETS & PLATES NEEDED (auto-generated) · pehle yeh images, phir clips\n",
          'Har character look ki **pehli approved sheet** ko us character ki baaki sheets mein face-reference banaiye '
          '(00_PRODUCTION_WORKFLOW.md niyam 2–3). Ek bhi sheet badli to uske saare clips dobara.\n']
    nl = sum(1 for u in need if u in looks or u in groups)
    md.append(f"**{nl} character / group sheets · {sum(1 for u in need if u in extras)} extras · "
              f"{sum(1 for u in need if u in creatures)} creatures · {sum(1 for u in need if u in locs)} location plates**\n")
    for u in need:
        if u in looks:
            l = looks[u]
            md.append(f"\n### `{u}` — {chars.get(l['char'], {}).get('name', l['char'])} · {l['name']} · {l['age']}\n"
                      f"Trailer: {', '.join(where[u])}\n```text\n{STYLE_SHEET}. Subject: {look_dna(l, chars)}. {SHEET_LAYOUT}.\n"
                      f"Avoid: {SHEET_NEG}.\n```")
        elif u in groups:
            md.append(f"\n### `{u}` — group sheet\nTrailer: {', '.join(where[u])} · prompt: `01b_Cast_Census_GENERATED.md` §5")
        elif u in extras:
            md.append(f"\n### `{u}` — extras\nTrailer: {', '.join(where[u])}\n```text\n{STYLE_SHEET}. Crowd type sheet: "
                      f"{extras[u]['dna']}; six varied individuals, full body.\n```")
        elif u in creatures:
            md.append(f"\n### `{u}` — creature\nTrailer: {', '.join(where[u])}\n```text\n{STYLE_SHEET}. Creature sheet: "
                      f"{creatures[u]['dna']}.\n```")
        elif u in locs:
            md.append(f"\n### `{u}` — location plate\nTrailer: {', '.join(where[u])}\n```text\n{locs[u]['dna']}\n```")
    with open(os.path.join(BUILD, f'{cid}_sheets_needed.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(md) + '\n')
    ch['pulls'] = len(pulls)


def cmd_compile(check_only=False):
    chars, looks, groups, extras, creatures = load_cast()
    locs = load_locations()
    style = load_style()
    cues, sfx, vox = load_audio()
    os.makedirs(BUILD, exist_ok=True)
    chapters = []
    for part_dir in ('Part1', 'Part2', 'Part3', 'Trailer'):
        d = os.path.join(ROOT, part_dir)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if re.match(r'^(P[123]C|TRL)\d\d.*\.md$', fn):
                chapters.append(parse_chapter(os.path.join(d, fn)))
    film_shots, film_lines = film_tables(chapters)
    trailer_rows = defaultdict(list)
    problems = []
    index = []
    cue_rows, sfx_use, vo_all = [], defaultdict(list), []
    look_use = defaultdict(set)
    loc_use = defaultdict(set)
    style_master = style.get('STY_MASTER', '')
    neg_master = style.get('STY_NEGATIVE', '')
    for ch in chapters:
        if not ch['id']:
            problems.append(f"{ch['path']}: missing '# P#C## · title' header")
            continue
        is_trl = ch['id'].startswith('TRL')
        prompts_md, shots_csv, vo_csv = [], [], []
        prompts_md.append(f"# {ch['id']} · {ch['title']} — COMPILED CLIP PROMPTS (auto-generated)\n")
        prompts_md.append("Paste each block into Google Flow. Attach the listed reference sheets as Ingredients. "
                          "Line text is for lip-shape only; final voice = ElevenLabs (see _vo.csv).\n")
        t_ch = 0
        for sc in ch['scenes']:
            t_ch += sc['dur']
            loc_ids = re.findall(r'LOC_[A-Z0-9_]+', sc['meta']['LOC'])
            for lid in loc_ids:
                if lid not in locs:
                    problems.append(f"{sc['id']}: unknown location {lid}")
                else:
                    loc_use[lid].add(ch['id'][:2]) if ch['id'][:2] in PARTS else None
            cast_ids = re.findall(r'\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b', sc['meta']['CAST'])
            for cid in cast_ids:
                if cid not in looks and cid not in extras and cid not in creatures:
                    problems.append(f"{sc['id']}: unknown cast id {cid}")
                else:
                    look_use[cid].add(ch['id'][:2]) if ch['id'][:2] in PARTS else None
            for k in ('MUSIC',):
                for cue in re.findall(r'\b(?:MUS|THM)_[A-Z0-9_]+\b', sc['meta'][k]):
                    if cue not in cues:
                        problems.append(f"{sc['id']}: unknown music cue {cue}")
                    cue_rows.append([ch['id'], sc['id'], cue, cues.get(cue, {}).get('tool', '?'), sc['meta'][k]])
            for s_id in re.findall(r'\bSFX_[A-Z0-9_]+\b', sc['meta']['SFX'] + ' ' + sc['meta']['AMB']):
                sfx_use[s_id].append(sc['id'])
            index.append([ch['id'], sc['id'], sc['head'], sc['dur'], ' '.join(loc_ids), ' '.join(cast_ids),
                          sc['meta']['CE'], sc['meta']['HOOK']])
            shot_secs = 0
            loc_dna = ' '.join(f"{locs[l]['dna']}." for l in loc_ids if l in locs)
            mlight = re.search(r'\(([^)]*)\)', sc['meta']['LOC'])
            if mlight:
                loc_dna += f" LIGHT/STATE: {prompt_text(mlight.group(1))}."
            prompts_md.append(f"\n## {sc['id']} · {sc['head']} · {sc['dur']//60}:{sc['dur']%60:02d}\n")
            def on_cam_s(l):
                ln_ = sc['lines'].get(l)
                return bool(ln_) and ln_['who'] not in ('VO', 'SFX') and ln_['mod'].strip().upper() not in ('V.O.', 'VO', 'O.S.') and ln_['vox'] != '—' and not ln_['who'].startswith('X_')
            base_secs = 0
            for sh in sc['shots']:
                s0, n0 = expand_secs(sh['SEC'])
                c0 = [l for l in line_ids(sh['LINES'], sc['lines']) if on_cam_s(l)]
                base_secs += s0 * max(n0, len(c0))
            # auto-coverage: alternate takes until generated footage >= 1.25 x screen time
            alt = defaultdict(int)
            elig = [i for i, sh in enumerate(sc['shots']) if sh['MODE'].strip().upper() not in ('INS', 'PULL', 'GFX')]
            deficit = int(1.25 * sc['dur']) - base_secs
            ai = 0
            while deficit > 0 and elig:
                j = elig[ai % len(elig)]
                alt[j] += 1
                deficit -= expand_secs(sc['shots'][j]['SEC'])[0]
                ai += 1
            ch['alts'] = ch.get('alts', 0) + sum(alt.values())
            for idx, sh in enumerate(sc['shots']):
                secs, n = expand_secs(sh['SEC'])
                if is_trl:
                    row = trailer_row(sc, sh, film_shots, problems)
                    trailer_rows[ch['id']].append(row)
                    if row['mode'] in ('PULL', 'GFX'):
                        for lid in row['lines']:
                            if lid not in sc['lines']:
                                problems.append(f"{sc['id']}-{sh['SHOT']}: line {lid} not defined in scene")
                        if row['mode'] == 'PULL':
                            prompts_md.append(f"**{row['clip']}** · PULL ← `{row['src'] or '?'}` · screen {row['tc']} · "
                                              f"generate it from `build/{row['src'][:5]}_prompts.md`, do not regenerate here"
                                              + (f" · use: {sh['CAMERA']}" if sh['CAMERA'].strip() not in ('', '—', '=') else ''))
                            shot_secs += row['film_secs']
                        else:
                            prompts_md.append(f"**{row['clip']}** · GFX card — made in the edit over the title plate, not generated · "
                                              f"screen {row['tc']}" + (f" · “{row['card']}” / {row['card_en']}" if row['card'] else ''))
                            if row['tin'] is not None:
                                shot_secs += row['tout'] - row['tin']
                        continue
                sh_cast = re.findall(r'\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b', sh['CAST'])
                dna_parts, refs = [], []
                for cid in sh_cast:
                    if cid in looks:
                        lk = looks[cid]
                        dna_parts.append(f"[{cid}] {look_dna(lk, chars)}")
                        refs.append(cid if not lk['sheet'].startswith('group:') else lk['sheet'][6:])
                        look_use[cid].add(ch['id'][:2]) if ch['id'][:2] in PARTS else None
                    elif cid in extras:
                        dna_parts.append(f"[{cid}] {extras[cid]['dna']}")
                        refs.append(cid)
                        look_use[cid].add(ch['id'][:2]) if ch['id'][:2] in PARTS else None
                    elif cid in creatures:
                        dna_parts.append(f"[{cid}] {creatures[cid]['dna']}")
                        refs.append(cid)
                        look_use[cid].add(ch['id'][:2]) if ch['id'][:2] in PARTS else None
                    else:
                        problems.append(f"{sc['id']}-{sh['SHOT']}: unknown cast id {cid}")
                lids = line_ids(sh['LINES'], sc['lines'])
                for lid in lids:
                    if lid not in sc['lines']:
                        problems.append(f"{sc['id']}-{sh['SHOT']}: line {lid} not defined in scene")
                for s_id in re.findall(r'\bSFX_[A-Z0-9_]+\b', sh['SOUND']):
                    sfx_use[s_id].append(f"{sc['id']}-{sh['SHOT']}")
                def on_cam(l):
                    ln_ = sc['lines'].get(l)
                    return bool(ln_) and ln_['who'] not in ('VO', 'SFX') and ln_['mod'].strip().upper() not in ('V.O.', 'VO', 'O.S.') and ln_['vox'] != '—' and not ln_['who'].startswith('X_')
                cam_lines = [l for l in lids if on_cam(l)]
                takes = max(n, len(cam_lines))
                for k in range(takes):
                    lid = cam_lines[k] if k < len(cam_lines) else (lids[0] if (k == 0 and lids and not cam_lines) else None)
                    ln = sc['lines'].get(lid) if lid else None
                    clip_id = f"{sc['id']}-{sh['SHOT']}" + (f".{k+1}" if takes > 1 else '')
                    speak = ''
                    if ln and on_cam(lid):
                        speak = f" The character [{ln['who']}] speaks in Hindi, lips clearly visible: \"{ln['text']}\""
                    cam = re.sub(r'\bSTY_[A-Z]+\b', lambda m: style.get(m.group(0), m.group(0)), prompt_text(sh['CAMERA']))
                    act = re.sub(r'\bSTY_[A-Z]+\b', lambda m: style.get(m.group(0), m.group(0)), prompt_text(sh['ACTION']))
                    prompt = (f"{style_master} LOCATION: {loc_dna} CAST: {' | '.join(dna_parts) if dna_parts else 'no characters'}. "
                              f"SHOT: {cam}. ACTION: {act}.{speak}"
                              + (f" AUDIO: {sh['SOUND']}." if sh['SOUND'].strip() not in ('', '—') else '')).strip()
                    prompts_md.append(f"**{clip_id}** · {secs}s · mode `{sh['MODE']}` · refs: {', '.join(refs) or '—'}"
                                      + (f" · line {lid}" if lid else ''))
                    prompts_md.append('```text\n' + prompt + f"\nAVOID: {neg_master}\n```")
                    shots_csv.append([clip_id, secs, sh['MODE'], ' '.join(refs), ' '.join(loc_ids), sh['CAMERA'],
                                      sh['ACTION'], lid or '', sh['SOUND'], prompt])
                    shot_secs += secs
                for a in range(alt[idx]):
                    clip_id = f"{sc['id']}-{sh['SHOT']}.alt{a+1}"
                    cam = re.sub(r'\bSTY_[A-Z]+\b', lambda m: style.get(m.group(0), m.group(0)), prompt_text(sh['CAMERA']))
                    act = re.sub(r'\bSTY_[A-Z]+\b', lambda m: style.get(m.group(0), m.group(0)), prompt_text(sh['ACTION']))
                    prompt = (f"{style_master} LOCATION: {loc_dna} CAST: {' | '.join(dna_parts) if dna_parts else 'no characters'}. "
                              f"SHOT: {cam}. ACTION: {act}. ALT TAKE: same setup and composition; vary timing, "
                              f"performance and micro camera movement for editorial choice.").strip()
                    prompts_md.append(f"**{clip_id}** · {secs}s · mode `{sh['MODE']}` · refs: {', '.join(refs) or '—'} · auto-coverage")
                    prompts_md.append('```text\n' + prompt + f"\nAVOID: {neg_master}\n```")
                    shots_csv.append([clip_id, secs, sh['MODE'], ' '.join(refs), ' '.join(loc_ids), sh['CAMERA'],
                                      sh['ACTION'], 'ALT', sh['SOUND'], prompt])
                    shot_secs += secs
            if sc['shots'] and shot_secs < 0.8 * sc['dur']:
                problems.append(f"{sc['id']}: only {shot_secs}s generated for a {sc['dur']}s scene and no eligible setups for alt takes")
            for ln in sc['lines'].values():
                if ln['vox'] != '—' and ln['vox'] not in vox:
                    problems.append(f"{sc['id']} {ln['id']}: unknown voice {ln['vox']}")
                vo_csv.append([sc['id'], ln['id'], ln['who'], ln['mod'], ln['vox'], ln['tag'], ln['text'], ln['ce']])
                if not (is_trl and VO_REF_RE.search(ln['ce'])):   # trailer lines cut from the film's own takes are not new TTS
                    vo_all.append([ch['id'], sc['id'], ln['id'], ln['who'], ln['vox'], ln['tag'], ln['text'], ln['ce']])
        if not check_only:
            with open(os.path.join(BUILD, f"{ch['id']}_prompts.md"), 'w', encoding='utf-8') as f:
                f.write('\n'.join(prompts_md) + '\n')
            with open(os.path.join(BUILD, f"{ch['id']}_shots.csv"), 'w', encoding='utf-8', newline='') as f:
                cw = csv.writer(f); cw.writerow(['CLIP', 'SEC', 'MODE', 'REFS', 'LOC', 'CAMERA', 'ACTION', 'LINE', 'SOUND', 'PROMPT'])
                cw.writerows(shots_csv)
            with open(os.path.join(BUILD, f"{ch['id']}_vo.csv"), 'w', encoding='utf-8', newline='') as f:
                cw = csv.writer(f); cw.writerow(['SCENE', 'LINE', 'WHO', 'MOD', 'VOX', 'TAGS', 'TEXT', 'SOURCE'])
                cw.writerows(vo_csv)
        ch['runtime'] = t_ch
        ch['clips'] = len(shots_csv)
        ch['vo_chars'] = sum(len(r[6]) for r in vo_csv if not (is_trl and VO_REF_RE.search(r[7])))
        ch['vo_reuse'] = sum(1 for r in vo_csv if is_trl and VO_REF_RE.search(r[7]))
    for ch in chapters:
        if ch['id'] and ch['id'].startswith('TRL'):
            trailer_outputs(ch, trailer_rows[ch['id']], film_lines, problems, check_only)
    for k in sorted(sfx_use):
        if k not in sfx:
            problems.append(f"SFX {k}: used in {', '.join(sfx_use[k][:5])} but not defined in 03_Audio_Bible.md")
    for lid in sorted(loc_use):
        missing = sorted(p for p in loc_use[lid] if p not in locs[lid]['parts'])
        if missing:
            problems.append(f"LOC {lid}: used in {', '.join(missing)} but PARTS="
                            f"{','.join(locs[lid]['parts']) or '—'} in 02_Location_Bible.md")
    # zero-drift census guard: every LOOK used in a part must list that part in the
    # Cast & Look Bible, otherwise the census under-counts the sheets that part needs
    for lid in sorted(look_use):
        for kind, table in (('LOOK', looks), ('EXTRA', extras), ('CREATURE', creatures)):
            if lid in table:
                missing = sorted(p for p in look_use[lid] if p not in table[lid]['parts'])
                if missing:
                    problems.append(f"{kind} {lid}: used in {', '.join(missing)} but PARTS="
                                    f"{','.join(table[lid]['parts']) or '—'} in 01_Cast_and_Look_Bible.md")
    if not check_only:
        with open(os.path.join(BUILD, 'cue_sheet.csv'), 'w', encoding='utf-8', newline='') as f:
            cw = csv.writer(f); cw.writerow(['CHAPTER', 'SCENE', 'CUE', 'TOOL', 'NOTE']); cw.writerows(cue_rows)
        with open(os.path.join(BUILD, 'sfx_usage.csv'), 'w', encoding='utf-8', newline='') as f:
            cw = csv.writer(f); cw.writerow(['SFX', 'DEFINED', 'USES', 'WHERE'])
            for k in sorted(sfx_use):
                cw.writerow([k, 'yes' if k in sfx else 'NO', len(sfx_use[k]), ' '.join(sfx_use[k][:40])])
        with open(os.path.join(BUILD, 'vo_all.csv'), 'w', encoding='utf-8', newline='') as f:
            cw = csv.writer(f); cw.writerow(['CHAPTER', 'SCENE', 'LINE', 'WHO', 'VOX', 'TAGS', 'TEXT', 'SOURCE']); cw.writerows(vo_all)
        # scene index
        out = ['# SCENE INDEX — AUTO-GENERATED from the shooting scripts (`tools/mbx.py compile`)\n']
        tot = defaultdict(int)
        for ch in chapters:
            if ch['id']:
                tot[ch['id'][:2]] += ch.get('runtime', 0)
        out.append('| Part | Chapters | Runtime | Clips to generate (incl. auto alt-takes) | VO characters (ElevenLabs) |')
        out.append('|---|---|---|---|---|')
        trl = [c for c in chapters if c['id'] and c['id'].startswith('TRL')]
        for p in PARTS + (('TRL',) if trl else ()):
            chs = [c for c in chapters if c['id'] and c['id'].startswith(p)]
            if p == 'TRL':
                rt = sum(c.get('runtime', 0) for c in chs)
                out.append(f"| ट्रेलर (Trailer) | {len(chs)} | {rt//60} min {rt%60:02d} s | "
                           f"{sum(c['clips'] for c in chs)} new + {sum(c.get('pulls', 0) for c in chs)} film clips pulled | "
                           f"{sum(c['vo_chars'] for c in chs):,} new ({sum(c.get('vo_reuse', 0) for c in chs)} lines cut from film takes) |")
                continue
            if chs:
                out.append(f"| {PART_NAME[p]} | {len(chs)} | {tot[p]//60} min {tot[p]%60:02d} s | "
                           f"{sum(c['clips'] for c in chs)} | {sum(c['vo_chars'] for c in chs):,} |")
        for ch in chapters:
            if not ch['id']:
                continue
            out.append(f"\n## {ch['id']} · {ch['title']} — {ch['runtime']//60}:{ch['runtime']%60:02d} · {ch['clips']} clips ({ch.get('alts',0)} auto alt-takes)\n")
            out.append('| Scene | Heading | Dur | LOC | Cast | CE | Hook |')
            out.append('|---|---|---|---|---|---|---|')
            for r in index:
                if r[0] == ch['id']:
                    out.append(f"| {r[1]} | {r[2]} | {r[3]//60}:{r[3]%60:02d} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |")
        t, nsfx, nloop, nvox = audio_totals(cues, sfx, vox)
        out.append('\n## Audio totals (from 03_Audio_Bible.md + scripts)\n')
        out.append('| Item | Count | Minutes |')
        out.append('|---|---|---|')
        for key in sorted(t):
            out.append(f"| {key} | {t[key][0]} | {t[key][1]//60}:{t[key][1]%60:02d} |")
        out.append(f"| ElevenLabs SFX defined (of which seamless loops) | {nsfx} ({nloop}) | — |")
        out.append(f"| Voices defined (VOX) | {nvox} | — |")
        vo_chars = sum(len(r[6]) for r in vo_all)
        out.append(f"| Dialogue + narration lines | {len(vo_all)} | {vo_chars:,} characters for TTS/STS |")
        undefined = sorted(k for k in sfx_use if k not in sfx)
        if undefined:
            problems += [f"SFX used but not defined in 03_Audio_Bible.md: {k}" for k in undefined]
        if problems:
            out.append('\n## ⚠ VALIDATION\n')
            out += [f'* {p}' for p in problems]
        with open(os.path.join(ROOT, '05_Scene_Index_GENERATED.md'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(out) + '\n')
    print('chapters:', len(chapters), 'scenes:', len(index), 'problems:', len(problems))
    for p in problems[:60]:
        print('  -', p)
    return problems



# ---------------------------------------------------------------- audit (zero drift)
CAST_ID_RE = re.compile(r'\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b')


def all_chapters():
    chapters = []
    for part_dir in ('Part1', 'Part2', 'Part3'):
        d = os.path.join(ROOT, part_dir)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if re.match(r'^P[123]C\d\d.*\.md$', fn):
                chapters.append(parse_chapter(os.path.join(d, fn)))
    return [c for c in chapters if c['id']]


def compact_chapters(chs):
    chs = sorted(set(chs))
    out, i = [], 0
    while i < len(chs):
        j = i
        while j + 1 < len(chs) and chs[j + 1][:3] == chs[i][:3] and int(chs[j + 1][3:]) == int(chs[j][3:]) + 1:
            j += 1
        out.append(chs[i] if i == j else f'{chs[i]}–{chs[j]}')
        i = j + 1
    return ', '.join(out)


def expand_used(s):
    res = set()
    for a, b in re.findall(r'(P[123]C\d\d)(?:\s*[–-]\s*(P[123]C\d\d))?', s):
        if b and a[:3] == b[:3]:
            for n in range(int(a[3:]), int(b[3:]) + 1):
                res.add(f'{a[:3]}{n:02d}')
        else:
            res.add(a)
    return res


def cmd_audit(fix=False):
    """Every look / extra / creature / location must be used where the bibles say it is —
    no more, no less — so the census counts exactly the sheets production needs."""
    chars, looks, groups, extras, creatures = load_cast()
    locs = load_locations()
    cues, sfx, vox = load_audio()
    use, voice, loc_use, cue_use, sfx_use, vox_use = (defaultdict(set) for _ in range(6))
    for ch in all_chapters():
        for sc in ch['scenes']:
            for cid in CAST_ID_RE.findall(sc['meta']['CAST']):
                use[cid].add(ch['id'])
            for sh in sc['shots']:
                for cid in CAST_ID_RE.findall(sh['CAST']):
                    use[cid].add(ch['id'])
                for k in re.findall(r'\bSFX_[A-Z0-9_]+\b', sh['SOUND']):
                    sfx_use[k].add(ch['id'])
            for lid in re.findall(r'LOC_[A-Z0-9_]+', sc['meta']['LOC']):
                loc_use[lid].add(ch['id'])
            for k in re.findall(r'\b(?:MUS|THM)_[A-Z0-9_]+\b', sc['meta']['MUSIC']):
                cue_use[k].add(ch['id'])
            for k in re.findall(r'\bSFX_[A-Z0-9_]+\b', sc['meta']['SFX'] + ' ' + sc['meta']['AMB']):
                sfx_use[k].add(ch['id'])
            for ln in sc['lines'].values():
                voice[ln['who']].add(ch['id'])
                vox_use[ln['vox']].add(ch['id'])
    # the trailer may only show faces, creatures and places the film itself shows
    trl_problems = []
    tdir = os.path.join(ROOT, 'Trailer')
    if os.path.isdir(tdir):
        for fn in sorted(os.listdir(tdir)):
            if re.match(r'^TRL\d\d.*\.md$', fn):
                tch = parse_chapter(os.path.join(tdir, fn))
                for sc in tch['scenes']:
                    # trailer-only music, SFX and voices count as used — they are generated for the trailer
                    for k in re.findall(r'\b(?:MUS|THM)_[A-Z0-9_]+\b', sc['meta']['MUSIC']):
                        cue_use[k].add(tch['id'])
                    for k in re.findall(r'\bSFX_[A-Z0-9_]+\b', sc['meta']['SFX'] + ' ' + sc['meta']['AMB']):
                        sfx_use[k].add(tch['id'])
                    for ln in sc['lines'].values():
                        vox_use[ln['vox']].add(tch['id'])
                    ids = set(CAST_ID_RE.findall(sc['meta']['CAST']))
                    for sh in sc['shots']:
                        ids |= set(CAST_ID_RE.findall(sh['CAST']))
                        for k in re.findall(r'\bSFX_[A-Z0-9_]+\b', sh['SOUND']):
                            sfx_use[k].add(tch['id'])
                    for cid in sorted(ids):
                        if (cid in looks or cid in extras or cid in creatures) and not use.get(cid):
                            trl_problems.append(f"{sc['id']}: `{cid}` appears in no chapter — the trailer would need a sheet the film does not")
                    for lid in re.findall(r'LOC_[A-Z0-9_]+', sc['meta']['LOC']):
                        if lid in locs and not loc_use.get(lid):
                            trl_problems.append(f"{sc['id']}: `{lid}` appears in no chapter")
    rep, edits = [], {}
    w = rep.append
    w('# ZERO-DRIFT AUDIT — AUTO-GENERATED (`tools/mbx.py audit`)\n')
    w('Har look / extra / creature / location ka asli istemaal (CAST + shot tables) vs bible ke PARTS aur USED IN.\n')
    # looks
    waiting = [l for l in looks if not use.get(l) and looks[l]['used'].startswith('Film ')]
    unused = [l for l in looks if not use.get(l) and l not in waiting]
    w(f'## 0. Looks that wait for a film not yet in production: {len(waiting)}\n')
    for l in waiting:
        w(f"* `{l}` ({looks[l]['char']}) — {looks[l]['used']}")
    w('')
    w(f'## 1. Looks never on screen: {len(unused)}\n')
    for l in unused:
        vo = sorted(voice.get(l, ()))
        w(f"* `{l}` ({looks[l]['char']}) — PARTS {','.join(looks[l]['parts'])}"
          + (f" — voice only in {compact_chapters(vo)}" if vo else ' — not used at all'))
    drift = []
    for l, lk in looks.items():
        act = use.get(l)
        if not act:
            continue
        act_parts = [p for p in PARTS if any(c.startswith(p) for c in act)]
        if expand_used(lk['used']) != act or act_parts != lk['parts']:
            drift.append((l, lk, act, act_parts))
    w(f'\n## 2. Looks whose PARTS / USED IN differ from the scripts: {len(drift)}\n')
    for l, lk, act, act_parts in drift:
        w(f"* `{l}` PARTS {','.join(lk['parts'])} → {','.join(act_parts)} · USED IN `{lk['used']}` → `{compact_chapters(act)}`")
        edits[l] = (','.join(act_parts), compact_chapters(act))
    # extras / creatures / locations
    for title, table in (('Extras', extras), ('Creatures', creatures), ('Locations', locs)):
        src = loc_use if title == 'Locations' else use
        un = [k for k in table if not src.get(k)]
        dr = []
        for k, v in table.items():
            act = src.get(k)
            if act:
                ap = [p for p in PARTS if any(c.startswith(p) for c in act)]
                if ap != v['parts']:
                    dr.append((k, v['parts'], ap))
                    edits[k] = (','.join(ap), None)
        w(f'\n## {title}: {len(un)} never used, {len(dr)} with wrong PARTS\n')
        for k in un:
            w(f"* unused `{k}` — PARTS {','.join(table[k]['parts'])}")
        for k, old, new in dr:
            w(f"* `{k}` PARTS {','.join(old)} → {','.join(new)}")
    # audio
    w(f"\n## Audio: {len([k for k in cues if k.startswith('MUS_') and not cue_use.get(k)])} scene cues never placed · "
      f"{len([k for k in sfx if not sfx_use.get(k)])} SFX never used · {len([k for k in vox if not vox_use.get(k)])} voices never used\n")
    for k in cues:
        if k.startswith('MUS_') and not cue_use.get(k):
            w(f'* cue `{k}` not placed in any scene')
    for k in sfx:
        if not sfx_use.get(k):
            w(f'* SFX `{k}` not used')
    for k in vox:
        if not vox_use.get(k):
            w(f'* voice `{k}` ({vox[k]["who"]}) not used')
    w(f'\n## Trailer: {len(trl_problems)} sheets or places the film itself does not use\n')
    rep.extend(f'* {t}' for t in trl_problems)
    os.makedirs(BUILD, exist_ok=True)
    with open(os.path.join(BUILD, 'usage_audit.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(rep) + '\n')
    print(f'audit: {len(waiting)} looks wait for a later film, {len(unused)} looks never on screen, {len(drift)} look rows drifted, '
          f'{sum(1 for v in edits.values() if v[1] is None)} extra/creature/location PARTS drifted, '
          f'{len(trl_problems)} trailer-only sheets -> build/usage_audit.md')
    if fix and edits:
        for path, kinds in ((CAST_MD, 'cast'), (LOC_MD, 'loc')):
            lines = open(path, encoding='utf-8').read().split('\n')
            for i, ln in enumerate(lines):
                c = ln.split('|')
                if len(c) < 5:
                    continue
                k = c[1].strip()
                if k not in edits:
                    continue
                parts, used = edits[k]
                if k in looks and kinds == 'cast':
                    c[5] = f' {parts} '
                    notes = dict(re.findall(r'(P[123]C\d\d)\s*(\([^)]*\))', lk_used := looks[k]['used']))
                    toks = [t + (' ' + notes[t] if t in notes else '') for t in used.split(', ')]
                    c[7] = f" {', '.join(toks)} "
                elif (k in extras or k in creatures) and kinds == 'cast':
                    c[3] = f' {parts} '
                elif k in locs and kinds == 'loc':
                    c[3] = f' {parts} '
                else:
                    continue
                lines[i] = '|'.join(c)
            open(path, 'w', encoding='utf-8').write('\n'.join(lines))
        print('fixed PARTS / USED IN in the bibles')

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd == 'census':
        cmd_census()
    elif cmd == 'locations':
        cmd_locations()
    elif cmd == 'compile':
        cmd_compile()
    elif cmd == 'check':
        cmd_compile(check_only=True)
    elif cmd == 'audit':
        cmd_audit(fix='--fix' in sys.argv)
    elif cmd == 'all':
        cmd_census(); cmd_locations(); cmd_compile()
    else:
        print(__doc__)
