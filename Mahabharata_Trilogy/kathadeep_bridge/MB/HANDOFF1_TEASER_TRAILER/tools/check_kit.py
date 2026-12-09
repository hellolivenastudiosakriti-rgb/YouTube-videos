#!/usr/bin/env python3
"""check_kit.py: the execution-readiness test (MB2 §6) re-run from the files on disk, plus a secrets scan and the manifest.
id: HT1-TOOL-CHECK · version: 1.2 · date: 2026-12-06 · status: READY

  python check_kit.py              -> CHECK_REPORT.md and MANIFEST.csv in the kit folder; exit 1 if any FAIL
Run it after every edit of the kit (by hand or by an agent). Needs only Python.
v1.1 (Craft v2): joins, speeds, continued takes, L-cuts, overlays, native 9:16 twins, the slow-motion list, reel targets.
"""
import csv, io, os, re, sys
from collections import Counter
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
FRAME_TAIL = 'Ancient royal India, no modern objects.'
MOTION_HEAD = 'Start from this exact picture'
JOINS = ('cut', 'flash', 'whip', 'wipe', 'dissolve')   # Craft v2; no dips to black (MB2: shots blend, no black blinks)
SPEED_MIN, SPEED_MAX = 0.87, 3.0                        # MB2: slow a clip at most 1.15x; no frame blending
PLACEHOLDER = re.compile(r'\b(TBD|TODO|FIXME|XXX|placeholder|same as before|as above|lorem)\b|\?\?\?', re.I)
SECRET = [('api key', re.compile(r'\bsk_[A-Za-z0-9]{20,}')), ('key header', re.compile(r'xi-api-key\s*[:=]\s*[A-Za-z0-9]{16,}', re.I)),
          ('e-mail', re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}')),
          ('voice or device id', re.compile(r'\b(?=[A-Za-z0-9]{20}\b)(?=[^\s]*[0-9])(?=[^\s]*[a-z])(?=[^\s]*[A-Z])[A-Za-z0-9]{20}\b'))]
ALLOWED_EMAIL = ('noreply@anthropic.com',)
N_AGENTS = 11
AGENT_DOCS = ('00_ROSTER.md', '00_DIRECTOR.md', 'BRAIN_PROTOCOL.md', 'SPAWN_BRIEFS.md', 'AGENT_TASK_MAP.csv')
BRAIN_FILES = ('INDEX.md', 'STATE.md', 'DECISIONS.md', 'CANON.md', 'ASSETS.csv', 'LESSONS.md', 'GLOSSARY.csv', 'CHANGELOG.md', 'DIARY.md', 'INBOX.md')
CRAFT_COLS = ('dna', 'camera', 'light', 'make_order', 'chain', 'anchor', 'ref_stack_frame', 'ref_stack_motion', 'design_why')
SHOT_COLS = ['shot', 'seq', 'scene', 'kind', 'speaker', 'text_hi', 'source', 'frame_id', 'refs', 'frame_prompt', 'motion_prompt', 'sec', 'takes',
             'platform_hint', 'sound_amb', 'sound_fx', 'music_cue', 'cut', 'speed', 'transition', 'grade_tag', 'continuity', 'qc', 'est_s', 'start', 'risk', 'notes']
PURPOSE = [('PHASE1_', 'Phase 1 references: runbook and batch list', 'T3'), ('START_HERE.md', 'first actions of the DIRECTOR', 'T3'), ('MANIFEST.csv', 'this list', 'T4'), ('CHECK_REPORT.md', 'readiness test result', 'T4'),
           ('GATES_REPORT.md', 'MB1 §10 quality gates', 'T4'), ('CANON_POLICY.md', 'canon, flags, guardrails', 'T1'), ('LOOK_BIBLE.md', 'look, grades, type', 'T1'),
           ('SOUND_BIBLE.md', 'voices, sound, music, mix', 'T1'), ('ACTION_BIBLE.md', 'action grammar and set-pieces', 'T1'), ('DAY0_TESTS', 'Day-0 tests', 'T3'),
           ('QC_SPEC.md', 'acceptance checks', 'T1'), ('BUILD_SPEC.md', 'edit, titles, subtitles, masters', 'T1'), ('RISK_REGISTER.md', 'risks and pre-mortem', 'T1'),
           ('RELEASE.md', 'publishing plan', 'T4'), ('CAPACITY_T.md', 'seconds and credits', 'T1'), ('CUTDOWNS', 'cut-downs', 'T4'), ('DUBS', 'dub scripts', 'T4'),
           ('assets.csv', 'cast, objects, places (prompts)', 'T1'), ('lines.csv', 'every spoken line', 'T1'), ('cards.csv', 'card texts', 'T1'),
           ('voices.csv', 'voice casting', 'T1'), ('lexicon.csv', 'TTS respellings', 'T1'), ('continuity.csv', 'continuity per scene', 'T1'),
           ('shots.csv', 'shot rows with final prompts', 'T4'), ('assets_needed.csv', 'plates to attach', 'T4'), ('sound.csv', 'sounds', 'T4'),
           ('music.csv', 'music cues', 'T4'), ('edit_plan.csv', 'edit rows', 'T4'), ('qc.csv', 'checks', 'T4'), ('screenplay.md', 'script', 'T4'),
           ('README.md', 'unit summary', 'T4'), ('.srt', 'subtitles', 'T4'), ('AGENTS/', 'agent crew', 'T2'), ('BRAIN_SEED/', 'shared memory seed', 'T2'),
           ('tools/', 'scripts', 'T4')]


def read_csv(path):
    with open(path, encoding='utf-8-sig') as f:
        text = f.read()
    head = text.split('\n', 1)[0]
    body = text.split('\n', 1)[1] if head.startswith('#') else text
    return head, list(csv.DictReader(io.StringIO(body)))


class R:
    def __init__(self):
        self.res = []

    def add(self, name, problems, warn=False):
        self.res.append((name, 'PASS' if not problems else ('WARN' if warn else 'FAIL'), problems[:12], len(problems)))


def main():
    r = R()
    files = sorted(p for p in KIT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
    # 1 headers
    bad = []
    for p in files:
        rel = p.relative_to(KIT).as_posix()
        if p.suffix == '.csv':
            h, _ = read_csv(p)
            if not re.match(r'# id: \S+ · version: [\d\.]+ · date: \d{4}-\d\d-\d\d · status: (READY|DRAFT|OBSOLETE)', h):
                bad.append(rel)
        elif p.suffix == '.md':
            top = p.read_text(encoding='utf-8')[:600]
            if 'id:' not in top or 'status:' not in top:
                bad.append(rel)
        elif p.suffix == '.py':
            if 'id: ' not in p.read_text(encoding='utf-8')[:900]:
                bad.append(rel)
    r.add('every file has an id/version/date/status header', bad)
    # 2 data
    _, assets = read_csv(KIT / 'assets.csv'); A = {x['id']: x for x in assets}
    _, lines = read_csv(KIT / 'lines.csv'); L = {x['id']: x for x in lines}
    _, voices = read_csv(KIT / 'voices.csv'); V = {x['id'] for x in voices}
    shots, sounds = [], {}
    for p in sorted(KIT.glob('SEQ_*/shots.csv')):
        shots += read_csv(p)[1]
    sounds.update({x['id']: x for x in read_csv(KIT / 'sounds.csv')[1]})
    S = {x['shot']: x for x in shots}
    p1, p2, p3, p4, p5 = [], [], [], [], []
    for s in shots:
        for c in SHOT_COLS:
            if c not in s or str(s[c]).strip() == '':
                p1.append('%s: column %s empty' % (s['shot'], c))
        for c in ('frame_prompt', 'motion_prompt', 'qc', 'risk', 'notes', 'continuity'):
            if PLACEHOLDER.search(s.get(c, '')):
                p2.append('%s: placeholder word in %s' % (s['shot'], c))
        if not s['frame_prompt'].rstrip().endswith(FRAME_TAIL):
            p2.append('%s: frame prompt lacks the MB2 tail' % s['shot'])
        if not s['motion_prompt'].startswith(MOTION_HEAD):
            p2.append('%s: motion prompt lacks the MB2 opening' % s['shot'])
        for w in set(re.findall(r'\b(tripod|locked[- ]?off|blood\w*|gore)\b', s['motion_prompt'] + ' ' + s['frame_prompt'], re.I)):
            p2.append('%s: banned word "%s" (MB2 §8, CANON_POLICY §4)' % (s['shot'], w))
        refs = [x for x in s['refs'].split(';') if x]
        for a in refs:
            if a not in A:
                p3.append('%s: ref %s not in assets.csv' % (s['shot'], a))
        for t in set(re.findall(r'\[([A-Z][A-Z0-9_]+)\]', s['frame_prompt'])):
            if t not in refs:
                p3.append('%s: tag [%s] not in refs' % (s['shot'], t))
        sec = int(float(s['sec']))
        if s['platform_hint'].startswith('Flow') and sec not in (4, 6, 8, 10):
            p4.append('%s: Flow sec %d' % (s['shot'], sec))
        if s['platform_hint'].startswith('Vids') and not 3 <= sec <= 15:
            p4.append('%s: Vids sec %d' % (s['shot'], sec))
        if s['kind'] == 'ON':
            x = L.get(s['line_id'])
            if not x:
                p4.append('%s: ON line %s missing' % (s['shot'], s['line_id']))
            else:
                if int(x['words']) > 15:
                    p4.append('%s: %s words > 15' % (s['shot'], x['words']))
                if float(x['est_s']) + 0.3 + 0.35 > sec:
                    p4.append('%s: line %.2f s does not fit a %d s clip' % (s['shot'], float(x['est_s']), sec))
                if x['text_hi'] not in s['motion_prompt']:
                    p4.append('%s: the line text is not in the dialogue prompt' % s['shot'])
            if s['speaker'] not in V:
                p4.append('%s: speaker %s has no voices.csv row' % (s['shot'], s['speaker']))
        for f in [x.split('@')[0] for x in s['sound_fx'].split(';') if x and x != '-'] + ([s['sound_amb']] if s['sound_amb'] != '-' else []):
            if f not in sounds:
                p5.append('%s: sound %s has no row' % (s['shot'], f))
    r.add('all MB2 columns filled in every shot row', p1)
    r.add('prompts are final (MB2 grammar, no placeholders, no banned words)', p2)
    r.add('every ref and [TAG] exists in assets.csv', p3)
    r.add('clip lengths legal; ON lines fit their clips; speakers cast', p4)
    r.add('every sound id has a sound row', p5)
    p6 = []
    for x in lines:
        if not x['source'] or x['flag'] not in ('V', 'T', 'NR', 'M', 'मान्यता'):
            p6.append('%s: source or flag missing' % x['id'])
        if x['flag'] == 'M':
            p6.append('%s: flag M is never shipped' % x['id'])
    r.add('every line carries a CE source and a flag (no M)', p6)
    # 3 edits
    p7 = []
    for ed, target in (('TEASER', 90.0), ('TRAILER', None)):
        _, rows = read_csv(KIT / ('EDIT_%s' % ed) / 'edit_plan.csv')
        pic = sum(float(x['dur']) for x in rows if x['src'] != 'DISC')
        if target and not (target - 5.0 - 0.01 <= pic <= target + 0.01):   # B90: a fast teaser may run 85-90 s
            p7.append('%s runtime %.2f' % (ed, pic))
        for x in rows:
            if x['kind'] == 'shot' and x['src'] not in S:
                p7.append('%s: %s not a shot' % (ed, x['src']))
            for tok in x['lines'].split():
                if tok != '-' and tok.split('@')[0] not in L:
                    p7.append('%s: line %s unknown' % (ed, tok))
            for tok in x['fx'].split():
                i = tok.split('@')[0]
                if tok != '-' and i not in sounds and i not in L:
                    p7.append('%s: fx %s unknown' % (ed, i))
    _, cut = read_csv(KIT / 'CUTDOWNS' / 'cutdowns.csv')
    tot = Counter()
    for x in cut:
        tot[x['cut']] += float(x['dur'])
    for k, v in tot.items():
        tg = next((x.get('target') for x in cut if x['cut'] == k and x.get('target')), None)
        want = float(tg) if tg else int(re.sub(r'\D', '', k.split('_')[1]) or 0)
        if abs(v - want) > 0.01:
            p7.append('%s runtime %.2f, target %d' % (k, v, want))
    r.add('edit plans and cut-downs add up; every line and sound exists', p7)
    # 4 secrets and sizes
    p8, p9 = [], []
    for p in files:
        if p.suffix not in ('.md', '.csv', '.py', '.srt', '.txt', '.json'):
            continue
        rel = p.relative_to(KIT).as_posix()
        t = p.read_text(encoding='utf-8', errors='replace')
        for name, rx in SECRET:
            for m in rx.findall(t):
                m = m if isinstance(m, str) else m[0]
                if name == 'e-mail' and m in ALLOWED_EMAIL:
                    continue
                p8.append('%s: %s pattern' % (rel, name))
        if p.suffix == '.md' and p.stat().st_size > 12288:
            p9.append('%s %.1f KB' % (rel, p.stat().st_size / 1024))
    r.add('no key, e-mail, voice id or device id in any file', p8)
    r.add('markdown files under 12 KB (data CSVs may be larger)', p9, warn=True)
    # 5 agents
    p10 = []
    for p in sorted((KIT / 'AGENTS' / 'subagents').glob('*.md')):
        t = p.read_text(encoding='utf-8')
        m = re.match(r'---\n(.*?)\n---\n', t, re.S)
        if not m:
            p10.append('%s: no YAML frontmatter' % p.name); continue
        fm = dict(re.findall(r'^(\w+):\s*(.*)$', m.group(1), re.M))
        if not re.fullmatch(r'[a-z][a-z0-9-]+', fm.get('name', '')):
            p10.append('%s: name' % p.name)
        if len(fm.get('description', '')) < 40:
            p10.append('%s: description too short' % p.name)
        tools = fm.get('tools', '')
        if not tools or re.search(r'chrome|browser|computer|WebFetch|WebSearch|Artifact', tools, re.I):
            p10.append('%s: tools missing or not least-privilege' % p.name)
        if fm.get('model') not in ('opus', 'sonnet', 'haiku'):
            p10.append('%s: model' % p.name)
        for sec in ('Mission', 'Reading list', 'Outputs', 'SOP', 'Definition of done', 'Smoke test', 'Reply'):
            if sec.lower() not in t.lower():
                p10.append('%s: section %s missing' % (p.name, sec))
    r.add('agent files are valid subagents (frontmatter, least privilege, sections)', p10)
    # 6 crew and memory
    p11 = []
    subs = sorted((KIT / 'AGENTS' / 'subagents').glob('*.md'))
    names = []
    for i, p in enumerate(subs, 1):
        m = re.match(r'(\d\d)_([a-z0-9-]+)\.md$', p.name)
        fm = re.search(r'^name:\s*(\S+)', p.read_text(encoding='utf-8'), re.M)
        if not m or int(m.group(1)) != i or not fm or fm.group(1) != m.group(2):
            p11.append('%s: file number or name does not match' % p.name)
        names.append(m.group(2) if m else p.stem)
    if len(subs) != N_AGENTS:
        p11.append('%d agent files, expected %d' % (len(subs), N_AGENTS))
    for f in AGENT_DOCS:
        if not (KIT / 'AGENTS' / f).is_file():
            p11.append('AGENTS/%s missing' % f)
    if (KIT / 'AGENTS' / '00_ROSTER.md').is_file():
        roster = (KIT / 'AGENTS' / '00_ROSTER.md').read_text(encoding='utf-8')
        p11 += ['00_ROSTER.md: %s missing' % n for n in names if n not in roster]
    if (KIT / 'AGENTS' / 'AGENT_TASK_MAP.csv').is_file():
        for x in read_csv(KIT / 'AGENTS' / 'AGENT_TASK_MAP.csv')[1]:
            for n in x['maker'].split() + x['checker'].split():
                if n not in names and n not in ('DIRECTOR', 'OWNER', '-'):
                    p11.append('AGENT_TASK_MAP %s: unknown agent %s' % (x['task'], n))
    for f in BRAIN_FILES:
        if not (KIT / 'BRAIN_SEED' / f).is_file():
            p11.append('BRAIN_SEED/%s missing' % f)
    st = KIT / 'BRAIN_SEED' / 'STATE.md'
    if st.is_file() and st.stat().st_size > 3072:
        p11.append('BRAIN_SEED/STATE.md %.1f KB > 3 KB' % (st.stat().st_size / 1024))
    for f in ('START_HERE.md', 'GATES_REPORT.md'):
        if not (KIT / f).is_file():
            p11.append('%s missing' % f)
    r.add('crew complete (%d agents, roster, task map) and BRAIN seed present' % N_AGENTS, p11)
    # 7 cinema craft
    p12 = []
    cc = KIT / 'CINEMA_CRAFT'
    cam = {x['id'] for x in read_csv(cc / 'camera_library.csv')[1]}
    lit = {x['id'] for x in read_csv(cc / 'lighting_library.csv')[1]}
    dna = {x['dna']: x for x in read_csv(cc / 'scene_dna.csv')[1]}
    grades = {x['grade'] for x in read_csv(cc / 'grades.csv')[1]}
    design = {x['shot']: x for x in read_csv(cc / 'shot_design.csv')[1]}
    order, twin_of = {}, {}
    for s in shots:
        m = re.match(r'(\S+) (\d+)/(\d+)(?: twin \(after (\S+)\))?$', s.get('make_order', ''))
        order[s['shot']] = (m.group(1), int(m.group(2))) if m else None
        if m and m.group(4):
            twin_of[s['shot']] = m.group(4)
    for s in shots:
        sid = s['shot']
        for c in CRAFT_COLS:
            if str(s.get(c, '')).strip() == '':
                p12.append('%s: craft column %s empty' % (sid, c))
        if sid not in design:
            p12.append('%s: no shot_design row' % sid)
        if s.get('dna') not in dna:
            p12.append('%s: DNA %s unknown' % (sid, s.get('dna')))
        if not order[sid] or order[sid][0] != s.get('dna'):
            p12.append('%s: make_order %s does not match DNA' % (sid, s.get('make_order')))
        for t in re.findall(r'\b[A-Z]{2}_[A-Z0-9_]+\b', s.get('camera', '')):
            if t not in cam:
                p12.append('%s: camera term %s not in the library' % (sid, t))
        for t in s.get('light', '').split():
            if t != '-' and t not in lit:
                p12.append('%s: light %s not in the library' % (sid, t))
        if s.get('grade_tag') not in grades:
            p12.append('%s: grade %s has no chain in grades.csv' % (sid, s.get('grade_tag')))
        stack = [x for x in s.get('ref_stack_frame', '').split(';') if x]
        if len(stack) > 14:
            p12.append('%s: frame stack %d > 14 images' % (sid, len(stack)))
        for x in stack:
            if x.startswith('F-'):
                src = x[2:]
                if src not in S:
                    p12.append('%s: stack frame %s is not a shot' % (sid, x))
                elif src not in (sid, twin_of.get(sid)) and order[src] and order[sid] and (order[src][0] != order[sid][0] or order[src][1] >= order[sid][1]):
                    p12.append('%s: stack frame %s is not made earlier in the same scene' % (sid, x))
            elif x not in A and not (x.endswith(':full_length') and x.split(':')[0] in A):   # v1.2: <id>:full_length (B50)
                p12.append('%s: stack image %s not in assets.csv' % (sid, x))
        if not s.get('ref_stack_motion', '').startswith('START=F-%s' % sid):
            p12.append('%s: motion stack does not start from its own frame' % sid)
        m = re.match(r'J2 continuous action from (\S+)', s.get('chain', ''))
        if m and m.group(1) not in S:
            p12.append('%s: chain source %s is not a shot' % (sid, m.group(1)))
    for d, x in dna.items():
        ms = x['master_shot'].split()[0] if x['master_shot'] else ''
        if ms not in S:
            p12.append('DNA %s: master shot %s missing' % (d, ms))
        elif not S[ms].get('chain', '').startswith('M') or order[ms] != (d, 1):
            p12.append('DNA %s: master %s is not made first' % (d, ms))
    r.add('cinema craft: camera, light, DNA, grade, make order and reference stacks resolve', p12)
    # 8 phase 1 references (v1.1)
    p8 = []
    pb = read_csv(KIT / 'PHASE1_BATCHES.csv')[1] if (KIT / 'PHASE1_BATCHES.csv').exists() else []
    for f in ('PHASE1_REFERENCES.md', 'PHASE1_BATCHES.csv', 'tools/review_pack.py'):
        if not (KIT / f).exists():
            p8.append('missing ' + f)
    want = set()
    for x in assets:
        if x['type'] == 'voice' or x['status'].startswith('LOCKED') or x['id'] == 'GFX_PLATE':
            continue
        two = x['prompt_full'].strip() not in ('', '-')
        if x['type'] == 'char':
            want |= {(x['id'], 'portrait')} | ({(x['id'], 'full_length')} if two else set())
        elif x['type'] == 'sheet':
            want.add((x['id'], 'sheet'))
        else:
            want |= {(x['id'], 'main')} | ({(x['id'], 'second_view')} if two else set())
    got = [(x['asset'], x['view']) for x in pb]
    p8 += ['twice: %s:%s' % g for g in sorted({g for g in got if got.count(g) > 1})]
    p8 += ['not planned: %s:%s' % g for g in sorted(want - set(got))]
    p8 += ['unknown: %s:%s' % g for g in sorted(set(got) - want)]
    pos = {g: i for i, g in enumerate(got)}
    for i, x in enumerate(pb):
        for n in x['needs'].split(','):
            if n not in ('', '-') and (tuple(n.split(':')) not in pos or pos[tuple(n.split(':'))] >= i):
                p8.append('%s needs %s before it' % (x['step'], n))
        if A.get(x['asset'], {}).get(x['prompt_col'], '-').strip() in ('', '-'):
            p8.append('%s: empty %s' % (x['step'], x['prompt_col']))
    for b in sorted({x['batch'] for x in pb}):
        ids = [x['asset'] for x in pb if x['batch'] == b]
        if len(ids) > 8 or len(ids) != len(set(ids)):
            p8.append('%s: %d rows or an asset twice' % (b, len(ids)))
    locks = [x['lock_as'] for x in pb]
    p8 += ['lock path twice: ' + l for l in sorted({l for l in locks if locks.count(l) > 1})]
    r.add('Phase 1: every reference once, in dependency order (%d prompts, %d batches)' % (len(pb), len({x['batch'] for x in pb})), p8)
    # 9 craft v2: joins, speeds, continued takes, L-cuts, overlays, 9:16 twins, slow motion (v1.1)
    p13 = []
    cards = {x['id'] for x in read_csv(KIT / 'cards.csv')[1]}
    vert = {x['cut'] for x in cut if x.get('vertical') == 'yes'}
    twin = {s['shot'] for s in shots if s['platform_hint'].endswith(' 9:16')}
    plans = [('EDIT_' + ed, read_csv(KIT / ('EDIT_%s' % ed) / 'edit_plan.csv')[1]) for ed in ('TEASER', 'TRAILER')]
    plans += [(k, [x for x in cut if x['cut'] == k]) for k in sorted(tot)]

    def num(v):
        v = str(v).strip()
        return 0.0 if v in ('', '-') else float(v)
    for name, rows in plans:
        last = {}
        for i, x in enumerate(rows):
            tag, src, j = '%s %s' % (name, x['item']), x['src'], x.get('transition', 'cut')
            on = [t for t in x['lines'].split() if t != '-' and L.get(t.split('@')[0], {}).get('kind') == 'ON']
            if j not in JOINS:
                p13.append('%s: join "%s" is not one of %s' % (tag, j, ', '.join(JOINS)))
            elif j in ('wipe', 'dissolve') and (src not in S or i == 0 or rows[i - 1]['src'] not in S):
                p13.append('%s: a %s joins two shots only' % (tag, j))
            try:
                sp = [float(v) for v in str(x.get('speed') or '1.0').split('>')]
                if len(sp) > 2 or min(sp) < SPEED_MIN - 1e-9 or max(sp) > SPEED_MAX + 1e-9:
                    p13.append('%s: speed %s outside %.2f-%.1f' % (tag, x['speed'], SPEED_MIN, SPEED_MAX))
            except ValueError:
                p13.append('%s: speed "%s" is not a number or a ramp a>b' % (tag, x.get('speed'))); sp = [1.0]
            try:
                lc = num(x.get('lcut', '-'))
            except ValueError:
                p13.append('%s: lcut "%s"' % (tag, x.get('lcut'))); lc = 0.0
            take = x.get('take') or 'new'
            if take not in ('new', 'cont'):
                p13.append('%s: take "%s" is not new or cont' % (tag, take))
            if (on or lc or take == 'cont') and any(abs(v - 1) > 1e-9 for v in sp):
                p13.append('%s: speed must be 1.0 with an ON line, an L-cut or a continued take' % tag)
            if lc and not on:
                p13.append('%s: an L-cut needs an ON line on the row' % tag)
            if take == 'cont':
                p = last.get(src)
                if p is None:
                    p13.append('%s: a continued take needs an earlier row of %s' % (tag, src))
                elif abs(sum(float(y['dur']) for y in rows[p + 1:i]) - num(rows[p].get('lcut', '-'))) > 0.011:
                    p13.append('%s: the cutaway does not match the L-cut of %s' % (tag, rows[p]['item']))
            if src in S:
                last[src] = i
            if (x.get('over') or '-') != '-' and x['over'] not in cards:
                p13.append('%s: overlay %s is not a card' % (tag, x['over']))
            if src in twin and name not in vert:
                p13.append('%s: the 9:16 twin %s is in a 16:9 cut' % (tag, src))
    slow = set()
    for x in read_csv(cc / 'camera_library.csv')[1]:
        if x['id'] == 'SP_SLOWMO':
            slow = set(re.findall(r'\b([A-Z]{2,4}-\d\d)\b', ' '.join(x.values())))
    if not slow:
        p13.append('camera_library.csv: SP_SLOWMO lists no shots')
    for s in shots:
        sid = s['shot']
        m = re.match(r'TT-([A-Z]+-\d\d)V?$', sid)
        if re.search(r'slow[- ]motion', s['motion_prompt'], re.I):
            if s['kind'] == 'ON':
                p13.append('%s: slow motion in a dialogue (ON) shot' % sid)
            elif slow and (not m or m.group(1) not in slow):
                p13.append('%s: slow motion outside the SP_SLOWMO list' % sid)
        if sid in twin:
            src = twin_of.get(sid)
            if not src or src not in S or sid != src + 'V':
                p13.append('%s: a 9:16 twin needs its 16:9 source (make_order "... twin (after X)")' % sid)
            elif s['refs'] != S[src]['refs'] or s['kind'] != S[src]['kind'] or 'F-' + src not in s['ref_stack_frame'].split(';'):
                p13.append('%s: refs, kind or anchor frame differ from %s' % (sid, src))
            if '9:16' not in s['frame_prompt']:
                p13.append('%s: the twin frame prompt does not ask for 9:16' % sid)
    r.add('craft v2: joins, speeds, continued takes, L-cuts, overlays, 9:16 twins and slow motion follow the rules', p13)
    # report
    fails = sum(1 for x in r.res if x[1] == 'FAIL')
    md = ['# CHECK_REPORT: execution-readiness test of Handoff 1', 'id: HT1-CHECK · version: 1.1 · date: 2026-12-05 · status: READY', '',
          'Written by `tools/check_kit.py` from the files on disk. %d files; %d shots, %d lines, %d assets, %d sounds.' % (len(files), len(shots), len(lines), len(assets), len(sounds)), '',
          '| check | result | problems |', '|---|---|---|']
    for name, res, probs, n in r.res:
        md.append('| %s | **%s** | %s |' % (name, res, ('%d: ' % n + '; '.join(probs)) if probs else '-'))
    md += ['', 'Verdict: **%s**' % ('READY' if not fails else 'NOT READY (%d failing checks)' % fails)]
    (KIT / 'CHECK_REPORT.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    # manifest
    rows = []
    for p in sorted(p for p in KIT.rglob('*') if p.is_file() and '__pycache__' not in p.parts):
        rel = p.relative_to(KIT).as_posix()
        purpose, stage = next(((pu, st) for k, pu, st in PURPOSE if k in rel), ('kit file', 'T4'))
        ver, status = '1.0', 'READY'
        try:
            top = p.read_text(encoding='utf-8')[:900]
            m = re.search(r'version: ([\d\.]+)', top); ver = m.group(1) if m else ver
            m = re.search(r'status: (READY|DRAFT|OBSOLETE)', top); status = m.group(1) if m else status
        except UnicodeDecodeError:
            pass
        rows.append([rel, purpose, stage, ver, status, p.stat().st_size])
    buf = io.StringIO()
    buf.write('# id: HT1-MANIFEST · version: 1.0 · date: 2026-12-05 · status: READY\n')
    w = csv.writer(buf, lineterminator='\n'); w.writerow(['file', 'purpose', 'stage', 'version', 'status', 'bytes']); w.writerows(rows)
    (KIT / 'MANIFEST.csv').write_text('﻿' + buf.getvalue(), encoding='utf-8')
    for name, res, probs, n in r.res:
        print('%-4s %s%s' % (res, name, (' (%d)' % n) if n else ''))
    print('verdict:', 'READY' if not fails else 'NOT READY')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
