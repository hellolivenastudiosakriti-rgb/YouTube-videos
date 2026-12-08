#!/usr/bin/env python3
"""storyboard.py: one phone page per gate (S5 frames, S7 clips) from the kit's shots.csv files.
id: HT1-TOOL-SB · version: 1.3 · date: 2026-12-08 · status: READY

  python storyboard.py --seq SEQ_HALL                     -> <media>/pages/SEQ_HALL.html (frames, lines, status)
  python storyboard.py --seq all --embed                  -> one self-contained page (thumbnails inlined) to publish
  python storyboard.py --assets char --embed              -> portrait/sheet approval page (S3); also sheet, place, object, all
  python storyboard.py --cut TEASER --embed               -> the cut in edit order: time, frame, line, card, music (S5-S6 gate)
  python storyboard.py --audit TEASER --embed              -> v1.3 (B82): the inspector's bench: per shot the master, the shot before,
                                                             this frame and the shot after side by side, with STORY_STATE.csv's must / must-not lines
  python storyboard.py --vids TEASER --embed              -> v1.2: clips by hand on Vids: per shot the frame to upload, the account,
                                                             the motion prompt with a Copy button and the name to save the clip as
Status comes from <media>/status.csv (shot,status,note; status = TODO / FRAME OK / CLIP OK / REDO / LOCKED) and the
latest qc_log.csv row per shot. The owner answers with shot ids ("TT-HALL-06 redo: eyes"). Needs ffmpeg for --embed.
"""
import argparse, base64, csv, html, io, subprocess, sys, tempfile
from pathlib import Path


def read_csv(path):
    with open(path, encoding='utf-8-sig') as f:
        text = f.read()
    if text.startswith('#'):
        text = text.split('\n', 1)[1]
    return list(csv.DictReader(io.StringIO(text)))


def thumb(p, embed):
    if not p:
        return ''
    if not embed:
        return p.as_uri()
    out = Path(tempfile.gettempdir()) / ('sb_' + p.stem + '.jpg')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(p), '-vf', 'scale=640:-2', '-q:v', '5', str(out)])
    return 'data:image/jpeg;base64,' + base64.b64encode(out.read_bytes()).decode() if out.exists() else ''


CSS = ('<style>body{margin:0;background:#111;color:#eee;font:15px/1.45 "Noto Sans","Nirmala UI",sans-serif}h1{font-size:18px;padding:12px 16px;margin:0}'
       'section{margin:10px 12px 18px;background:#1c1c1c;border-radius:10px;overflow:hidden}.img img{width:100%;display:block}'
       '.nf{padding:40px;text-align:center;color:#888;background:#222}.b{padding:10px 12px}.m{color:#9a9a9a;font-size:12.5px;margin:4px 0}'
       '.st{padding:1px 8px;border-radius:9px;font-size:12px;color:#fff}.d{color:#cfcfcf;margin:6px 0}</style>')


def assets_page(a, kit, media):
    rows = read_csv(kit / 'assets.csv')
    want = a.assets
    status = {r['shot']: r for r in read_csv(media / 'status.csv')} if (media / 'status.csv').exists() else {}
    cards = []
    for r in rows:
        if r['type'] == 'voice' or (want != 'all' and r['type'] != want):
            continue
        pic = None
        for folder in ('portraits', 'sheets', 'plates', 'plate', 'frames'):
            for ext in ('.png', '.jpg', '.jpeg', '.webp'):
                p = media / folder / (r['id'] + ext)
                if p.exists():
                    pic = p; break
            if pic:
                break
        st = status.get(r['id'], {}).get('status') or r['status']
        col = {'LOCKED': '#2e7d32', 'REDO': '#c62828'}.get(st, '#616161')
        img = thumb(pic, a.embed)
        cards.append('<section><div class="img">%s</div><div class="b"><b>%s</b> <span class="st" style="background:%s">%s</span> %s · %s'
                     '<p class="d">%s</p><p class="m">used in: %s</p><p class="m">%s</p></div></section>' % (
                         '<img src="%s" loading="lazy">' % img if img else '<div class="nf">not made yet</div>', html.escape(r['id']), col,
                         html.escape(st), html.escape(r['name_hi']), html.escape(r['name_en']), html.escape(r['visual_spec']),
                         html.escape(r['used_in']), html.escape(r['notes'])))
    title = 'Assets %s' % want
    page = ('<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title>%s</head><body><h1>%s · %d · answer with ids ("SHEET_DRP_C redo: earrings")</h1>%s</body></html>') % (
        html.escape(title), CSS, html.escape(title), len(cards), ''.join(cards))
    out = Path(a.out) if a.out else media / 'pages' / ('ASSETS_%s.html' % want)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    print('wrote %s (%d assets, %.0f KB)' % (out, len(cards), out.stat().st_size / 1024))


def tc(s):
    m, _, x = (s or '').partition(':')
    try:
        return int(m) * 60 + float(x)
    except ValueError:
        return 0.0


def cut_page(a, kit, media):
    plan = read_csv(kit / ('EDIT_%s' % a.cut) / 'edit_plan.csv')
    shots = {}
    for p in kit.glob('SEQ_*/shots.csv'):
        shots.update({r['shot']: r for r in read_csv(p)})
    lines = {r['id']: r for r in read_csv(kit / 'lines.csv')}
    status = {r['shot']: r for r in read_csv(media / 'status.csv')} if (media / 'status.csv').exists() else {}
    cards, made, total = [], 0, 0.0
    for r in plan:
        total = max(total, tc(r['end']))
        head = '<b>%s</b> %s–%s · %s s · %s' % (html.escape(r['order']), html.escape(r['start']), html.escape(r['end']), html.escape(r['dur']), html.escape(r['item']))
        extra = ' · join: %s' % html.escape(r['transition']) if r['transition'] not in ('', '-', 'cut') else ''
        extra += ' · speed %s' % html.escape(r['speed']) if r['speed'] not in ('', '-', '1.0') else ''
        if r['kind'] == 'shot':
            s = shots.get(r['src'], {})
            fr = None
            for stem in (s.get('frame_id'), r['src']):
                for ext in ('.png', '.jpg', '.jpeg', '.webp'):
                    p = media / 'frames' / ('%s%s' % (stem, ext))
                    if stem and p.exists():
                        fr = p; break
                if fr:
                    break
            made += bool(fr)
            img = thumb(fr, a.embed)
            pic = '<img src="%s" loading="lazy">' % img if img else '<div class="nf">%s · frame not made yet</div>' % html.escape(r['src'])
            st = status.get(r['src'], {}).get('status', 'TODO')
            head += ' · %s <span class="st" style="background:%s">%s</span>' % (html.escape(r['src']), {'FRAME OK': '#1565c0', 'CLIP OK': '#2e7d32', 'LOCKED': '#2e7d32', 'REDO': '#c62828'}.get(st, '#616161'), html.escape(st))
        elif r['kind'] == 'card':
            pic = '<div class="card">%s</div>' % html.escape(r['card_text'])
        else:
            pic = '<div class="nf" style="background:#000">black</div>'
        said = []
        for x in (r['lines'] or '').split(';'):
            lid, _, at = x.strip().partition('@')
            ln = lines.get(lid)
            if ln:
                said.append('<p class="ln">%s <span class="m">%s · %s · %s · CE %s</span></p>' % (html.escape(ln['text_hi']), html.escape(ln['speaker']), html.escape(ln['kind']), html.escape(at), html.escape(ln['source'])))
        if r['kind'] == 'shot' and r.get('over') not in (None, '', '-'):
            said.append('<p class="m">card over the picture: %s</p>' % html.escape(r['over']))
        cue = 'music: %s · sound: %s%s' % (html.escape(r['music'] or '-'), html.escape(r['fx'] or '-'), extra)
        cards.append('<section><div class="img">%s</div><div class="b"><div class="h">%s</div>%s<p class="m">%s</p><p class="d">%s</p></div></section>' % (
            pic, head, ''.join(said), cue, html.escape(r['note'] or '')))
    n = sum(1 for r in plan if r['kind'] == 'shot')
    title = 'Storyboard %s' % a.cut
    page = ('<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>'
            '<style>body{margin:0;background:#111;color:#eee;font:15px/1.45 "Noto Sans","Nirmala UI",sans-serif}h1{font-size:18px;padding:12px 16px 4px;margin:0}'
            '.sub{padding:0 16px;color:#9a9a9a;font-size:13px}section{margin:10px 12px 18px;background:#1c1c1c;border-radius:10px;overflow:hidden}'
            '.img img{width:100%%;display:block}.nf{padding:40px 12px;text-align:center;color:#888;background:#222}'
            '.card{padding:34px 16px;text-align:center;background:#0d0b08;color:#f3d28a;font-size:20px}.b{padding:10px 12px}'
            '.h{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.st{padding:1px 8px;border-radius:9px;font-size:12px;color:#fff}'
            '.m{color:#9a9a9a;font-size:12.5px;margin:4px 0}.ln{font-size:18px;color:#f3d28a;margin:8px 0}.d{color:#cfcfcf;margin:6px 0}</style></head>'
            '<body><h1>%s · %d:%04.1f</h1><p class="sub">%d rows · %d shots, %d with a frame · answer by row or shot id ("TT-HALL-06 redo: eyes")</p>%s</body></html>') % (
        html.escape(title), html.escape(title), int(total // 60), total % 60, len(plan), n, made, ''.join(cards))
    out = Path(a.out) if a.out else media / 'pages' / ('STORYBOARD_%s.html' % a.cut)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    print('wrote %s (%d rows, %d of %d frames, %.0f KB)' % (out, len(plan), made, n, out.stat().st_size / 1024))


def find_frame(media, s, sid):
    for stem in (s.get('frame_id'), sid):
        for ext in ('.png', '.jpg', '.jpeg', '.webp'):
            p = media / 'frames' / ('%s%s' % (stem, ext))
            if stem and p.exists():
                return p
    return None


def audit_page(a, kit, media):
    """B82: the frame inspector's bench. A frame passes only if every must line is true, no must-not line is, and it matches its neighbours."""
    plan = [r for r in read_csv(kit / ('EDIT_%s' % a.audit) / 'edit_plan.csv') if r['kind'] == 'shot']
    shots = {}
    for p in kit.glob('SEQ_*/shots.csv'):
        shots.update({r['shot']: r for r in read_csv(p)})
    state = {r['shot']: r for r in read_csv(kit / 'CINEMA_CRAFT' / 'STORY_STATE.csv')}
    cache = {}
    def pic(sid, label):
        if sid not in cache:
            cache[sid] = thumb(find_frame(media, shots.get(sid, {}), sid), a.embed)
        img = cache[sid]
        body = '<img src="%s">' % img if img else '<div class="nf">no frame</div>'
        return '<figure>%s<figcaption>%s · %s</figcaption></figure>' % (body, label, html.escape(sid))
    out_rows = []
    for i, r in enumerate(plan):
        sid = r['src']; st = state.get(sid, {})
        prev = plan[i - 1]['src'] if i else None
        nxt = plan[i + 1]['src'] if i + 1 < len(plan) else None
        figs = ''.join([pic(st['master'], 'master')] if st.get('master') and st['master'] != sid else [])
        figs += (pic(prev, 'before') if prev else '') + pic(sid, '<b>THIS · row %s</b>' % html.escape(r['order'])) + (pic(nxt, 'after') if nxt else '')
        must = ''.join('<li>%s</li>' % html.escape(x.strip()) for x in (st.get('must_show') or '').split(';') if x.strip() and x.strip() != '-')
        mnot = ''.join('<li>%s</li>' % html.escape(x.strip()) for x in (st.get('must_not_show') or '').split(';') if x.strip() and x.strip() != '-')
        out_rows.append('<section><h2>row %s · %s · %s</h2><div class="g">%s</div><div class="b"><p class="m">moment: %s</p>'
                        '<p>Must show:</p><ul>%s</ul><p>Must NOT show:</p><ul class="no">%s</ul>'
                        '<p class="m">Also: same hall plan, seats, floor, light from screen-right, screen direction and costumes as its neighbours and the master; '
                        'real human proportions and hands; nothing pasted in. One NO = REDO.</p></div></section>' % (
                            html.escape(r['order']), html.escape(sid), html.escape(r['item']), figs, html.escape(st.get('moment', '-')),
                            must or '<li>-</li>', mnot or '<li>-</li>'))
    page = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Frame audit %s</title>'
            '<style>body{margin:0;background:#111;color:#eee;font:15px/1.45 "Noto Sans",sans-serif}h1{font-size:18px;padding:12px 16px;margin:0}'
            'h2{font-size:15px;margin:0;padding:10px 12px}section{margin:10px 12px 18px;background:#1c1c1c;border-radius:10px;overflow:hidden}'
            '.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:6px;padding:0 6px}figure{margin:0}figure img{width:100%%;display:block}'
            'figcaption{font-size:12px;color:#aaa;padding:3px 2px}.nf{padding:30px 8px;text-align:center;color:#888;background:#222}.b{padding:6px 12px 10px}'
            '.m{color:#9a9a9a;font-size:12.5px}ul{margin:4px 0 8px 18px;padding:0}.no li{color:#ff9e9e}</style></head><body>'
            '<h1>Frame audit %s · %d shots</h1>%s</body></html>') % (html.escape(a.audit), html.escape(a.audit), len(plan), ''.join(out_rows))
    out = Path(a.out) if a.out else media / 'pages' / ('AUDIT_%s.html' % a.audit)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    print('wrote %s (%d shots, %d without a STORY_STATE row)' % (out, len(plan), sum(1 for r in plan if r['src'] not in state)))


VIDS_FIRST = ['TT-HALL-06', 'TT-HALL-08', 'TT-FLD-05', 'TT-FLD-07', 'TT-FLD-08', 'TT-WAR-14', 'TT-HALL-05', 'TT-HALL-07', 'TT-FLD-01',
              'TT-FLD-11', 'TT-NGT-03']   # the most screen time and the hero beats first (B67)


def vids_page(a, kit, media):
    """One card per shot of the cut: what a person needs to make its clip on Vids by hand, most valuable shots first."""
    plan = read_csv(kit / ('EDIT_%s' % a.vids) / 'edit_plan.csv')
    shots = {}
    for p in kit.glob('SEQ_*/shots.csv'):
        shots.update({r['shot']: r for r in read_csv(p)})
    order = []
    for r in plan:
        if r['kind'] == 'shot' and r['src'] not in order:
            order.append(r['src'])
    order = [x for x in VIDS_FIRST if x in order] + [x for x in order if x not in VIDS_FIRST]
    cards, done = [], 0
    for k, sid in enumerate(order, 1):
        s = shots.get(sid, {})
        fr = None
        for stem in (s.get('frame_id'), sid):
            for ext in ('.png', '.jpg', '.jpeg', '.webp'):
                p = media / 'frames' / ('%s%s' % (stem, ext))
                if stem and p.exists():
                    fr = p; break
            if fr:
                break
        clip = any((media / 'clips' / (sid + e)).exists() for e in ('.mp4', '.mov'))
        done += clip
        acct = 'W3' if '-WAR-' in sid else ('W1' if '-HALL-' in sid else 'W2')
        img = thumb(fr, a.embed)
        pic = '<img src="%s" loading="lazy">' % img if img else '<div class="nf">frame not made yet</div>'
        cards.append('<section><div class="img">%s</div><div class="b"><div class="h"><b>%d. %s</b> <span class="st" style="background:%s">%s</span></div>'
                     '<p class="m">account %s · 1080p · Omni 1.2 · %s s · upload <code>media\\frames\\%s</code></p>'
                     '<textarea id="t%d" readonly>%s</textarea><button onclick="cp(%d,this)">Copy prompt</button>'
                     '<p class="m">save the picked take as <code>media\\clips\\%s.mp4</code> (the others as %s_t2.mp4 …)</p></div></section>' % (
                         pic, k, html.escape(sid), '#2e7d32' if clip else '#616161', 'clip saved' if clip else 'to make', acct, html.escape(s.get('sec', '')),
                         html.escape(fr.name if fr else (s.get('frame_id') or sid) + '.png'), k, html.escape(s.get('motion_prompt', '')), k, html.escape(sid), html.escape(sid)))
    title = 'Vids by hand %s' % a.vids
    page = ('<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>'
            '<style>body{margin:0;background:#111;color:#eee;font:15px/1.45 "Noto Sans","Nirmala UI",sans-serif}h1{font-size:18px;padding:12px 16px 4px;margin:0}'
            '.sub{padding:0 16px;color:#9a9a9a;font-size:13px}section{margin:10px 12px 18px;background:#1c1c1c;border-radius:10px;overflow:hidden}'
            '.img img{width:100%%;display:block}.nf{padding:40px 12px;text-align:center;color:#888;background:#222}.b{padding:10px 12px}'
            '.h{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.st{padding:1px 8px;border-radius:9px;font-size:12px;color:#fff}'
            '.m{color:#9a9a9a;font-size:12.5px;margin:6px 0}code{color:#f3d28a}textarea{width:100%%;box-sizing:border-box;height:150px;background:#0d0d0d;'
            'color:#ddd;border:1px solid #333;border-radius:6px;font:13px/1.4 monospace;padding:8px}button{margin-top:6px;padding:8px 14px;border:0;'
            'border-radius:6px;background:#f3d28a;color:#111;font-weight:600}</style>'
            '<script>function cp(k,b){var t=document.getElementById("t"+k);(navigator.clipboard?navigator.clipboard.writeText(t.value):Promise.reject())'
            '.then(function(){b.textContent="Copied"},function(){t.select();document.execCommand("copy");b.textContent="Copied"})}</script></head>'
            '<body><h1>%s</h1><p class="sub">%d shots, %d clips saved. Per shot: the frame as the start image, the prompt exactly, one take first. '
            'Then <code>python tools\\build_edit.py %s --mode draft --finish film</code> shows the whole cut with every clip made so far.</p>%s</body></html>') % (
        html.escape(title), html.escape(title), len(order), done, html.escape(a.vids), ''.join(cards))
    out = Path(a.out) if a.out else media / 'pages' / ('VIDS_%s.html' % a.vids)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    print('wrote %s (%d shots, %d clips saved, %.0f KB)' % (out, len(order), done, out.stat().st_size / 1024))


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--seq', default='all')
    ap.add_argument('--kit', default=str(here.parent))
    ap.add_argument('--media', default=None)
    ap.add_argument('--embed', action='store_true')
    ap.add_argument('--out', default=None)
    ap.add_argument('--assets', default=None, help='asset approval page: char, sheet, place, object, weapon, vehicle, animal, crowd or all')
    ap.add_argument('--cut', default=None, choices=['TEASER', 'TRAILER'], help='the cut in edit order (storyboard gate)')
    ap.add_argument('--vids', default=None, choices=['TEASER', 'TRAILER'], help='clips by hand on Vids: frame, account, prompt with Copy, save-as name')
    ap.add_argument('--audit', default=None, choices=['TEASER', 'TRAILER'], help='B82: the inspector\'s bench (master, before, this, after, must / must-not)')
    a = ap.parse_args()
    kit = Path(a.kit); media = Path(a.media or kit.resolve().parent / 'media')
    if a.assets:
        return assets_page(a, kit, media)
    if a.audit:
        return audit_page(a, kit, media)
    if a.cut:
        return cut_page(a, kit, media)
    if a.vids:
        return vids_page(a, kit, media)
    seqs = sorted(kit.glob('SEQ_*')) if a.seq == 'all' else [kit / a.seq]
    lines = {r['id']: r for r in read_csv(kit / 'lines.csv')}
    status = {r['shot']: r for r in read_csv(media / 'status.csv')} if (media / 'status.csv').exists() else {}
    qc = {}
    if (media / 'qc_log.csv').exists():
        with open(media / 'qc_log.csv', encoding='utf-8') as f:
            for r in csv.DictReader(f):
                qc[r['shot']] = r
    cards = []
    for sq in seqs:
        for s in read_csv(sq / 'shots.csv'):
            fr = None
            for stem in (s['frame_id'], s['shot']):
                for ext in ('.png', '.jpg', '.jpeg', '.webp'):
                    p = media / 'frames' / (stem + ext)
                    if p.exists():
                        fr = p; break
                if fr:
                    break
            st = status.get(s['shot'], {})
            q = qc.get(s['shot'], {})
            ln = lines.get(s['line_id']) if s.get('line_id') and s['line_id'] != '-' else None
            col = {'LOCKED': '#2e7d32', 'CLIP OK': '#2e7d32', 'FRAME OK': '#1565c0', 'REDO': '#c62828'}.get(st.get('status', ''), '#616161')
            img = thumb(fr, a.embed)
            cards.append(
                '<section><div class="img">%s</div><div class="b"><div class="h"><b>%s</b> <span class="st" style="background:%s">%s</span> '
                '<span class="m">%s · %s s × %s · %s · %s</span></div>%s<p class="d">%s</p>%s<p class="m">qc: %s %s</p><p class="m">%s</p></div></section>' % (
                    '<img src="%s" loading="lazy">' % img if img else '<div class="nf">frame not made yet</div>',
                    html.escape(s['shot']), col, html.escape(st.get('status', 'TODO')), html.escape(s['kind']), s['sec'], s['takes'],
                    html.escape(s['platform_hint']), html.escape(s['priority']),
                    ('<p class="ln">%s <span class="m">(%s · CE %s · %s)</span></p>' % (html.escape(ln['text_hi']), html.escape(ln['speaker']), ln['source'], ln['flag'])) if ln else '',
                    html.escape(s['frame_prompt'].split('. One single continuous shot')[0])[:420] + ('<br><span class="m">camera: %s · light: %s · %s · %s</span>' % (
                        html.escape(s.get('camera', '-')), html.escape(s.get('light', '-')), html.escape(s.get('chain', '-')), html.escape(s.get('make_order', '-'))) if s.get('camera') else ''),
                    ('<p class="m">note: %s</p>' % html.escape(st['note'])) if st.get('note') else '',
                    html.escape(q.get('result', '-')), html.escape(q.get('flags', '')), html.escape('used in: ' + s['used_in'])))
    title = 'Storyboard %s' % (a.seq if a.seq != 'all' else 'Handoff 1')
    page = ('<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>'
            '<style>body{margin:0;background:#111;color:#eee;font:15px/1.45 "Noto Sans","Nirmala UI",sans-serif}h1{font-size:18px;padding:12px 16px;margin:0}'
            'section{margin:10px 12px 18px;background:#1c1c1c;border-radius:10px;overflow:hidden}.img img{width:100%%;display:block}'
            '.nf{padding:40px;text-align:center;color:#888;background:#222}.b{padding:10px 12px}.h{display:flex;flex-wrap:wrap;gap:6px;align-items:center}'
            '.st{padding:1px 8px;border-radius:9px;font-size:12px;color:#fff}.m{color:#9a9a9a;font-size:12.5px;margin:4px 0}'
            '.ln{font-size:18px;color:#f3d28a;margin:8px 0}.d{color:#cfcfcf;margin:6px 0}</style></head><body><h1>%s · %d shots</h1>%s</body></html>') % (
        html.escape(title), html.escape(title), len(cards), ''.join(cards))
    out = Path(a.out) if a.out else media / 'pages' / ('%s.html' % (a.seq if a.seq != 'all' else 'HANDOFF1'))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    print('wrote %s (%d shots, %.0f KB)' % (out, len(cards), out.stat().st_size / 1024))


if __name__ == '__main__':
    sys.exit(main())
