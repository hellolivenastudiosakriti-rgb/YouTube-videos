#!/usr/bin/env python3
"""review_pack.py: Phase 1 (S3 references) bookkeeping: what to make next, review packs for the owner and the Brain, picks, locks.
id: HT1-TOOL-REVIEW · version: 1.3 · date: 2026-12-05 · status: READY

  python review_pack.py next                      -> the steps whose needs are LOCKED and that are not LOCKED yet (by batch)
  python review_pack.py next --tier TEASER        -> the same, only the rows the teaser needs (v1.3; tiers TEASER, DAY0, TRAILER)
  python review_pack.py pack B01                  -> <media>/review/B01/: one 2x2 grid JPG per step (A top-left, B top-right,
                                                     C bottom-left, D bottom-right; the owner's pick framed in gold), the pick at
                                                     full size, a lineup of the picks (faces), REVIEW_B01.md. Send this folder to the Brain.
  python review_pack.py pick B01 ARJ_D=B BHM_D=C  -> the owner's picks (latest round) into <media>/refs/picks.csv
  python review_pack.py apply B01 VERDICT.txt     -> applies the Brain's verdict: LOCK copies the chosen take to its lock path and
                                                     marks LOCKED in <media>/status.csv; REDO writes the next round's prompt file
  python review_pack.py status                    -> counts per batch: made, picked, locked, redo

Takes live in <media>/refs/<asset>/<view>_r<round>_<A-D>.png (A-D = the order Flow shows the four variants; round 0 = an existing
candidate image). The exact prompt of each round is saved beside them as <view>_r<round>_prompt.txt.
Verdict lines (the Brain writes them; the owner pastes them):
  LOCK ARJ_D:portrait=B          (latest round)      LOCK OBJ_GANDIVA:main=r0A      (a given round)
  REDO DRP_C:portrait :: <the exact new prompt>      REDO X_KINGS:main              (same prompt, new round)
  REDO ARJ_D:portrait +attach owner_refs\\ARJ_D.png :: <prompt>   (v1.2: what to attach in that round, paths inside <media>,
                                                                   several joined by "; "; `next` and `pack` show it)
Needs ffmpeg for the JPGs. No network, no keys. The DIRECTOR never picks: picks come from the owner, locks from the verdict.
"""
import argparse, csv, datetime, io, re, shutil, subprocess, sys
from pathlib import Path

EXTS = ('.png', '.jpg', '.jpeg', '.webp')
GOLD = '0xE0B000'
PRIMARY = ('portrait', 'main', 'sheet')


def read_csv(path):
    with open(path, encoding='utf-8-sig') as f:
        text = f.read()
    if text.startswith('#'):
        text = text.split('\n', 1)[1]
    return list(csv.DictReader(io.StringIO(text)))


def key(asset, view):
    return asset if view in PRIMARY else '%s:%s' % (asset, view)


class Phase1:
    def __init__(self, kit, media):
        self.kit, self.media = Path(kit), Path(media)
        self.rows = read_csv(self.kit / 'PHASE1_BATCHES.csv')
        self.assets = {a['id']: a for a in read_csv(self.kit / 'assets.csv')}
        self.refs = self.media / 'refs'
        self.status_file = self.media / 'status.csv'
        self.picks_file = self.refs / 'picks.csv'

    # ---------------------------------------------------------------- state
    def takes(self, asset, view):
        """{round: {letter: path}} for the takes on disk."""
        out = {}
        d = self.refs / asset
        if d.is_dir():
            for p in d.iterdir():
                m = re.fullmatch(r'%s_r(\d+)_([A-Da-d])' % re.escape(view), p.stem, re.I)
                if m and p.suffix.lower() in EXTS:
                    out.setdefault(int(m.group(1)), {})[m.group(2).upper()] = p
        return out

    def status(self):
        st = {}
        if self.status_file.exists():
            for r in read_csv(self.status_file):
                st[r['shot']] = r
        return st

    def write_status(self, updates):
        st = self.status()
        st.update(updates)
        self.media.mkdir(parents=True, exist_ok=True)
        with open(self.status_file, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['shot', 'status', 'note'])
            w.writeheader()
            for k in sorted(st):
                w.writerow({'shot': k, 'status': st[k].get('status', ''), 'note': st[k].get('note', '')})

    def picks(self):
        pk = {}
        if self.picks_file.exists():
            for r in read_csv(self.picks_file):
                pk[(r['asset'], r['view'], int(r['round']))] = r['pick']
        return pk

    def batch(self, b):
        rows = [r for r in self.rows if r['batch'] == b.upper()]
        if not rows:
            sys.exit('no batch %s in PHASE1_BATCHES.csv' % b)
        return rows

    def locked(self, need, st):
        asset, view = need.split(':')
        return st.get(key(asset, view), {}).get('status') == 'LOCKED'

    # ---------------------------------------------------------------- commands
    def redo_round(self, k, st):
        m = re.match(r'round (\d+)', st.get(k, {}).get('note', '')) if st.get(k, {}).get('status') == 'REDO' else None
        return int(m.group(1)) if m else None

    def cmd_next(self, a):
        st = self.status()
        make, wait = [], []
        for r in self.rows:
            k = key(r['asset'], r['view'])
            if st.get(k, {}).get('status') == 'LOCKED' or (r['tier'] == 'ALT' and not a.alt):
                continue
            if getattr(a, 'tier', None) and r['tier'] not in a.tier.upper().split(','):
                continue
            if not all(self.locked(n, st) for n in r['needs'].split(',') if n and n != '-'):
                continue
            tk = self.takes(r['asset'], r['view'])
            rr = self.redo_round(k, st)
            if rr is not None and (not tk or max(tk) < rr):
                make.append((r, rr))
            elif tk and (rr is None or max(tk) >= rr):
                wait.append((r, max(tk)))
            else:
                make.append((r, 0 if r['attach'].startswith('existing candidate') else 1))
        cur = None
        for r, rnd in make:
            af = self.refs / r['asset'] / ('%s_r%d_attach.txt' % (r['view'], rnd))
            if r['batch'] != cur:
                cur = r['batch']
                print('\nMAKE %s (%s)' % (cur, r['group']))
            pf = self.refs / r['asset'] / ('%s_r%d_prompt.txt' % (r['view'], rnd))
            print('  %s %-22s %-11s round %d  prompt: %s  attach: %s' % (
                r['step'], r['asset'], r['view'], rnd,
                ('copy the existing candidate image as %s_r0_A' % r['view']) if rnd == 0 else
                ('Brain file ' + str(pf)) if pf.exists() else 'assets.csv column ' + r['prompt_col'],
                ('Brain: ' + af.read_text(encoding='utf-8').strip()) if af.exists() else
                '-' if rnd >= 1 and r['attach'].startswith('existing candidate') else r['attach']))
        if wait:
            print('\nWAITING for the owner\'s pick and the Brain\'s verdict: ' + ', '.join(
                '%s %s:%s r%d' % (r['batch'], r['asset'], r['view'], n) for r, n in wait))
        if not make and not wait:
            print('nothing to make: all of Phase 1 is LOCKED, or the next steps wait for locks (see status)')
        elif make:
            print('\nSave takes as refs\\<asset>\\<view>_r<round>_<A-D>.png and the exact prompt as <view>_r<round>_prompt.txt.')
        return 0

    def grid(self, files, pick, out, w=1280, h=720, cols=2):
        """files: list of paths or None (missing); pick: index framed in gold or None."""
        args, fil = ['ffmpeg', '-y', '-v', 'error'], []
        n = len(files)
        while n % cols:
            files = files + [None]; n += 1
        for i, p in enumerate(files):
            if p is None:
                args += ['-f', 'lavfi', '-i', 'color=c=0x181818:s=%dx%d:d=1' % (w, h)]
                fil.append('[%d:v]trim=end_frame=1,setsar=1[v%d]' % (i, i))
            else:
                args += ['-i', str(p)]
                box = ',drawbox=x=0:y=0:w=iw:h=ih:color=%s@1:t=14' % GOLD if pick == i else ''
                fil.append('[%d:v]scale=%d:%d:force_original_aspect_ratio=decrease,pad=%d:%d:(ow-iw)/2:(oh-ih)/2:color=0x181818,setsar=1%s[v%d]' % (
                    i, w, h, w, h, box, i))
        if n == 1:
            fil.append('[v0]null[out]')
        else:
            lay = '|'.join('%d_%d' % ((i % cols) * w, (i // cols) * h) for i in range(n))
            fil.append('%sxstack=inputs=%d:layout=%s[out]' % (''.join('[v%d]' % i for i in range(n)), n, lay))
        out.parent.mkdir(parents=True, exist_ok=True)
        args += ['-filter_complex', ';'.join(fil), '-map', '[out]', '-frames:v', '1', '-q:v', '3', str(out)]
        r = subprocess.run(args, capture_output=True, text=True)
        if r.returncode:
            print('ffmpeg failed for %s: %s' % (out.name, r.stderr.strip()[-300:]))
        return out.exists()

    def cmd_pack(self, a):
        rows = self.batch(a.batch)
        st, pk = self.status(), self.picks()
        folder = self.media / 'review' / a.batch.upper()
        folder.mkdir(parents=True, exist_ok=True)
        for old in folder.glob('*.jpg'):
            old.unlink()
        md = ['# REVIEW %s (%s)' % (a.batch.upper(), rows[0]['group']), 'id: HT1-REVIEW-%s · date: %s · status: FOR THE BRAIN' % (
            a.batch.upper(), datetime.date.today().isoformat()), '',
              'Grid: A top-left, B top-right, C bottom-left, D bottom-right; the owner\'s pick is framed in gold. Lineup order = table order.', '',
              '| step | asset | view | round | takes | pick | status | prompt | attached | note |', '|---|---|---|---|---|---|---|---|---|---|']
        lineup, missing = [], []
        for r in rows:
            tk = self.takes(r['asset'], r['view'])
            if not tk:
                missing.append(r['step'])
                md.append('| %s | %s | %s | - | 0 | - | %s | - | - | not made yet |' % (r['step'], r['asset'], r['view'], st.get(key(r['asset'], r['view']), {}).get('status', 'TODO')))
                continue
            rnd = max(tk)
            letters = 'ABCD'
            pick = pk.get((r['asset'], r['view'], rnd))
            files = [tk[rnd].get(x) for x in letters]
            stem = '%s__%s__r%d' % (r['asset'], r['view'], rnd)
            self.grid(files, letters.index(pick) if pick and pick in letters and tk[rnd].get(pick) else None, folder / (stem + '_grid.jpg'))
            if pick and tk[rnd].get(pick):
                self.grid([tk[rnd][pick]], None, folder / (stem + '_pick_%s.jpg' % pick), w=1920, h=1080, cols=1)
                lineup.append(tk[rnd][pick])
            pf = self.refs / r['asset'] / ('%s_r%d_prompt.txt' % (r['view'], rnd))
            kit_prompt = self.assets.get(r['asset'], {}).get(r['prompt_col'], '').strip()
            used = pf.read_text(encoding='utf-8').strip() if pf.exists() else None
            af = self.refs / r['asset'] / ('%s_r%d_attach.txt' % (r['view'], rnd))
            att = ('Brain: ' + af.read_text(encoding='utf-8').strip()) if af.exists() else r['attach']
            ptxt = 'candidate image' if rnd == 0 else ('MISSING prompt file' if used is None else ('= assets.csv ' + r['prompt_col'] if used == kit_prompt else 'CHANGED: ' + used.replace('|', '/')))
            md.append('| %s | %s | %s | %d | %d | %s | %s | %s | %s | %s |' % (
                r['step'], r['asset'], r['view'], rnd, len(tk[rnd]), pick or '-', st.get(key(r['asset'], r['view']), {}).get('status', 'TODO'),
                ptxt, att.replace('|', '/'), r['note'].replace('|', '/')))
        if lineup and len(lineup) > 1:
            self.grid(lineup, None, folder / ('%s_lineup.jpg' % a.batch.upper()), w=640, h=360, cols=4)
        md += ['', 'Missing: %s' % (', '.join(missing) if missing else 'none'), '',
               'Brain: answer with verdict lines (LOCK asset:view=letter, REDO asset:view [+attach paths] :: new prompt). Owner: paste them to the DIRECTOR.']
        (folder / ('REVIEW_%s.md' % a.batch.upper())).write_text('\n'.join(md) + '\n', encoding='utf-8')
        n = len(list(folder.glob('*.jpg')))
        print('wrote %s: %d JPGs + REVIEW_%s.md; %d of %d steps made%s' % (folder, n, a.batch.upper(), len(rows) - len(missing), len(rows),
                                                                    ('; missing ' + ', '.join(missing)) if missing else ''))
        return 0

    def cmd_pick(self, a):
        rows = {r['asset']: r for r in self.batch(a.batch)}
        pk = []
        if self.picks_file.exists():
            pk = read_csv(self.picks_file)
        for item in a.items:
            m = re.fullmatch(r'([A-Z0-9_]+)=([A-D])', item.strip().upper())
            if not m or m.group(1) not in rows:
                sys.exit('bad pick "%s" (use ASSET=A..D for an asset of batch %s)' % (item, a.batch.upper()))
            r = rows[m.group(1)]
            tk = self.takes(r['asset'], r['view'])
            if not tk or m.group(2) not in tk[max(tk)]:
                sys.exit('%s: no take %s in the latest round' % (r['asset'], m.group(2)))
            rnd = max(tk)
            pk = [x for x in pk if not (x['asset'] == r['asset'] and x['view'] == r['view'] and int(x['round']) == rnd)]
            pk.append({'asset': r['asset'], 'view': r['view'], 'round': rnd, 'pick': m.group(2), 'date': datetime.date.today().isoformat()})
            print('pick %s:%s r%d = %s' % (r['asset'], r['view'], rnd, m.group(2)))
        self.refs.mkdir(parents=True, exist_ok=True)
        with open(self.picks_file, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['asset', 'view', 'round', 'pick', 'date'])
            w.writeheader(); w.writerows(pk)
        return 0

    def cmd_apply(self, a):
        rows = {(r['asset'], r['view']): r for r in self.batch(a.batch)}
        text = Path(a.verdict).read_text(encoding='utf-8')
        updates, done, bad = {}, [], []
        for line in text.splitlines():
            line = line.split('#', 1)[0].strip()
            if not line:
                continue
            m = re.fullmatch(r'LOCK\s+([A-Z0-9_]+):([a-z_]+)\s*=\s*(?:r(\d+))?([A-D])', line)
            n = re.fullmatch(r'REDO\s+([A-Z0-9_]+):([a-z_]+)(?:\s+\+attach\s+(.+?))?(?:\s*::\s*(.+))?', line)
            if m:
                asset, view, rnd, letter = m.group(1), m.group(2), m.group(3), m.group(4)
                if (asset, view) not in rows:
                    bad.append(line + '  (not in this batch)'); continue
                tk = self.takes(asset, view)
                rnd = int(rnd) if rnd else (max(tk) if tk else None)
                src = tk.get(rnd, {}).get(letter) if rnd is not None else None
                if not src:
                    bad.append(line + '  (no such take on disk)'); continue
                dst = self.media / rows[(asset, view)]['lock_as'].replace('\\', '/')
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst.with_suffix(src.suffix.lower()))
                updates[key(asset, view)] = {'status': 'LOCKED', 'note': 'r%d%s → %s' % (rnd, letter, dst.with_suffix(src.suffix.lower()).name)}
                done.append('LOCKED %s:%s r%d%s' % (asset, view, rnd, letter))
            elif n:
                asset, view, att, prompt = n.group(1), n.group(2), (n.group(3) or '').strip(), (n.group(4) or '').strip()
                if (asset, view) not in rows:
                    bad.append(line + '  (not in this batch)'); continue
                tk = self.takes(asset, view)
                nxt = (max(tk) + 1) if tk else 1
                d = self.refs / asset
                d.mkdir(parents=True, exist_ok=True)
                if prompt:
                    (d / ('%s_r%d_prompt.txt' % (view, nxt))).write_text(prompt + '\n', encoding='utf-8')
                if att:
                    (d / ('%s_r%d_attach.txt' % (view, nxt))).write_text(att + '\n', encoding='utf-8')
                updates[key(asset, view)] = {'status': 'REDO', 'note': 'round %d: %s' % (nxt, 'new prompt from the Brain' if prompt else 'same prompt')}
                done.append('REDO %s:%s → round %d%s%s' % (asset, view, nxt, ' (new prompt file)' if prompt else '', ' (attach: %s)' % att if att else ''))
            else:
                bad.append(line + '  (not a verdict line)')
        if updates:
            self.write_status(updates)
        stamp = datetime.datetime.now().strftime('%Y%m%d_%H%M')
        dest = self.media / 'review' / a.batch.upper() / ('VERDICT_%s.txt' % stamp)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if Path(a.verdict).resolve() != dest.resolve():
            shutil.copy2(a.verdict, dest)
        print('\n'.join(done) or 'nothing applied')
        if bad:
            print('NOT APPLIED (ask the Brain):\n  ' + '\n  '.join(bad))
            return 1
        return 0

    def cmd_status(self, a):
        st, pk = self.status(), self.picks()
        tot = {'made': 0, 'picked': 0, 'locked': 0, 'redo': 0}
        print('batch  group                 steps made picked locked redo')
        for b in sorted({r['batch'] for r in self.rows}):
            rows = [r for r in self.rows if r['batch'] == b]
            made = picked = locked = redo = 0
            for r in rows:
                tk = self.takes(r['asset'], r['view'])
                s = st.get(key(r['asset'], r['view']), {}).get('status')
                made += bool(tk)
                picked += bool(tk) and (r['asset'], r['view'], max(tk)) in pk
                locked += s == 'LOCKED'
                redo += s == 'REDO'
            for k, v in zip(('made', 'picked', 'locked', 'redo'), (made, picked, locked, redo)):
                tot[k] += v
            print('%-6s %-21s %5d %4d %6d %6d %4d' % (b, rows[0]['group'], len(rows), made, picked, locked, redo))
        print('total  %-21s %5d %4d %6d %6d %4d' % ('', len(self.rows), tot['made'], tot['picked'], tot['locked'], tot['redo']))
        return 0


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--kit', default=str(here.parent))
    ap.add_argument('--media', default=None, help='media folder (default: <kit>/../media)')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('next'); p.add_argument('--alt', action='store_true', help='include ALT rows (only when the owner says)')
    p.add_argument('--tier', default=None, help='only these tiers, e.g. TEASER or TEASER,DAY0')
    p = sub.add_parser('pack'); p.add_argument('batch')
    p = sub.add_parser('pick'); p.add_argument('batch'); p.add_argument('items', nargs='+')
    p = sub.add_parser('apply'); p.add_argument('batch'); p.add_argument('verdict')
    sub.add_parser('status')
    a = ap.parse_args()
    ph = Phase1(a.kit, a.media or Path(a.kit).resolve().parent / 'media')
    return getattr(ph, 'cmd_' + a.cmd)(a)


if __name__ == '__main__':
    sys.exit(main())
