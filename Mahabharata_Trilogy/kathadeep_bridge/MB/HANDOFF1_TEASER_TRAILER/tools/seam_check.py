#!/usr/bin/env python3
"""seam_check.py: is every cut seamless?
id: HT1-TOOL-SEAM · version: 1.0 · date: 2026-12-05 · status: READY

For each cut of an edit (teaser, trailer or a cut-down) it takes the LAST frame of the outgoing clip and the FIRST frame
of the incoming clip (the exact in-points build_edit.py uses), puts them side by side, measures brightness, warmth and
saturation, and flags jumps inside the same scene (same scene DNA). It writes:
  <out>/<EDIT>_seams.html        one page with every seam, its flags and the eye checklist (open it on the phone)
  <out>/<EDIT>_seam_NN.png       outgoing | incoming pairs
  <out>/<EDIT>_seams.csv         numbers and flags
  <media>/grade_trims.csv        with --write-trims: suggested per-shot trims, approved = empty until EDITORIAL says yes
build_edit.py applies only approved trims. Python 3.9+ standard library; ffmpeg on PATH.

  python tools\\seam_check.py TEASER
  python tools\\seam_check.py TEASER --write-trims
  python tools\\seam_check.py TEASER --selftest
"""
import argparse, csv, html, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_edit as B  # noqa: E402

CHECKS = ['same faces (identity, age, skin tone)', 'same costume, hair, ornaments, tilak', 'props in the same place and state',
          'light from the same side, same time of day', 'screen direction kept (Pandavas left facing right)',
          'eyelines meet', 'no modern object, no text', 'the action continues in the same phase (J2 joins)']


def stats(clip, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % max(0.0, t), '-i', str(clip), '-frames:v', '1',
                          '-vf', 'scale=64:36', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    if len(raw) < 64 * 36 * 3:
        return None
    n = len(raw) // 3
    r = sum(raw[0::3]) / n / 255; g = sum(raw[1::3]) / n / 255; b = sum(raw[2::3]) / n / 255
    sat = sum(max(raw[i:i + 3]) - min(raw[i:i + 3]) for i in range(0, n * 3, 3)) / n / 255
    return dict(y=0.2126 * r + 0.7152 * g + 0.0722 * b, warm=r - b, sat=sat)


def pair_png(a, ta, b, tb, out):
    fc = '[0:v]scale=640:360,setsar=1[a];[1:v]scale=640:360,setsar=1[b];[a][b]hstack=inputs=2'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % max(0.0, ta), '-i', str(a), '-ss', '%.3f' % max(0.0, tb), '-i', str(b),
                    '-filter_complex', fc, '-frames:v', '1', str(out)], check=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('edit', choices=B.EDITS)
    ap.add_argument('--kit', default=str(HERE.parent))
    ap.add_argument('--media', default=None)
    ap.add_argument('--out', default=None, help='default: <media>/seams')
    ap.add_argument('--thr-y', type=float, default=0.06, help='brightness jump that flags a same-scene seam (share of full range)')
    ap.add_argument('--thr-warm', type=float, default=0.04)
    ap.add_argument('--thr-sat', type=float, default=0.05)
    ap.add_argument('--write-trims', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    kit = Path(a.kit)
    if a.selftest:
        folder = Path(tempfile.gettempdir()) / 'ht1_selftest_media'
        B.selftest_media(kit, a.edit, folder)
        a.media = str(folder)
    media = Path(a.media or (kit.parent / 'media'))
    out = Path(a.out or (media / 'seams')); out.mkdir(parents=True, exist_ok=True)
    K = B.Kit(kit); M = B.Media(media, a.edit)
    plan, _ = K.plan(a.edit)
    shots = [r for r in plan if r['kind'] == 'shot']
    rows, trims = [], {}
    for i, (p, q) in enumerate(zip(shots, shots[1:]), 1):
        ca, ia = M.clip(p['src'], p['item']); cb, ib = M.clip(q['src'], q['item'])
        sa, sb = K.shots.get(p['src'], {}), K.shots.get(q['src'], {})
        same = sa.get('dna') and sa.get('dna') == sb.get('dna')
        adjacent = abs(p['start'] + p['dur'] - q['start']) < 1e-3
        row = dict(n=i, out_item=p['item'], out_shot=p['src'], in_item=q['item'], in_shot=q['src'], cut_at='%d:%04.1f' % divmod(q['start'], 60),
                   scene='same scene ' + sa.get('dna', '') if same else 'scene change', chain=sb.get('chain', ''),
                   adjacent='yes' if adjacent else 'card between', dy='', dwarm='', dsat='', flag='', png='')
        if not (ca and cb):
            row['flag'] = 'clip missing'
            rows.append(row); continue
        ia = 0.3 if ia is None else ia; ib = 0.3 if ib is None else ib
        ta = ia + p['dur'] * p.get('speed', 1.0) - 1.0 / B.FPS
        A_, B_ = stats(ca, ta), stats(cb, ib)
        png = out / ('%s_seam_%02d.png' % (a.edit, i))
        pair_png(ca, ta, cb, ib, png); row['png'] = png.name
        if A_ and B_:
            dy, dw, ds = B_['y'] - A_['y'], B_['warm'] - A_['warm'], B_['sat'] - A_['sat']
            row.update(dy='%+.3f' % dy, dwarm='%+.3f' % dw, dsat='%+.3f' % ds)
            fl = []
            if same and abs(dy) > a.thr_y: fl.append('BRIGHTNESS')
            if same and abs(dw) > a.thr_warm: fl.append('WARMTH')
            if same and abs(ds) > a.thr_sat: fl.append('SATURATION')
            row['flag'] = ' '.join(fl) or ('ok' if same else 'scene change (no match needed)')
            if fl:
                sat = max(0.8, min(1.25, (A_['sat'] / B_['sat']) if B_['sat'] > 1e-3 else 1.0))
                trims[q['src']] = dict(shot=q['src'], brightness='%.3f' % max(-0.15, min(0.15, -dy)), contrast='1.000', saturation='%.3f' % sat,
                                       gamma='1.000', warmth='%.3f' % max(-0.08, min(0.08, -dw / 2)), approved='',
                                       note='match to %s (seam %d of %s)' % (p['src'], i, a.edit))
        rows.append(row)
    cols = list(rows[0]) if rows else ['n']
    with open(out / ('%s_seams.csv' % a.edit), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    if a.write_trims and trims:
        tp = media / 'grade_trims.csv'
        old = {r['shot']: r for r in B.read_csv(tp)} if tp.exists() else {}
        for k, v in trims.items():
            if (old.get(k, {}).get('approved') or '').strip():
                continue  # never overwrite an approved trim
            old[k] = v
        tc = ['shot', 'brightness', 'contrast', 'saturation', 'gamma', 'warmth', 'approved', 'note']
        with open(tp, 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=tc); w.writeheader(); w.writerows(old.values())
    body = ['<h1>%s · seams</h1><p>Left: last frame out · Right: first frame in. Flags are measured; the checklist is for the eye.</p>'
            '<ul>%s</ul>' % (html.escape(a.edit), ''.join('<li>%s</li>' % html.escape(c) for c in CHECKS))]
    for r in rows:
        col = '#b00' if r['flag'] not in ('ok', 'scene change (no match needed)') else '#264'
        body.append('<div class=s><b>%d · %s → %s</b> (%s → %s) · %s · %s<br><span style="color:%s">%s</span> ΔY %s Δwarm %s Δsat %s%s</div>' % (
            r['n'], html.escape(r['out_item']), html.escape(r['in_item']), r['out_shot'], r['in_shot'], html.escape(r['scene']),
            html.escape(r['chain'] or ''), col, html.escape(r['flag']), r['dy'], r['dwarm'], r['dsat'],
            ('<br><img src="%s">' % r['png']) if r['png'] else ''))
    page = ('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>%s seams</title>'
            '<style>body{font:15px system-ui;margin:12px;background:#111;color:#eee}img{width:100%%;max-width:1280px}'
            '.s{margin:14px 0;padding-bottom:10px;border-bottom:1px solid #333}</style>%s' % (a.edit, ''.join(body)))
    (out / ('%s_seams.html' % a.edit)).write_text(page, encoding='utf-8')
    nflag = sum(1 for r in rows if r['flag'] not in ('ok', 'scene change (no match needed)', 'clip missing'))
    print('%s: %d seams, %d flagged, %d with missing clips -> %s' % (a.edit, len(rows), nflag, sum(1 for r in rows if r['flag'] == 'clip missing'),
                                                                   out / ('%s_seams.html' % a.edit)))
    if a.write_trims:
        print('trims suggested for %d shots in %s (set approved = yes after looking)' % (len(trims), media / 'grade_trims.csv'))


if __name__ == '__main__':
    main()
