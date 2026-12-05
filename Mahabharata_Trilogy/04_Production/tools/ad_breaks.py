#!/usr/bin/env python3
"""ad_breaks.py: mid-roll ad-break plan for the 25 chapters (YouTube episodes), from 05_Scene_Index_GENERATED.md (stdlib only).

  python3 tools/ad_breaks.py   -> 06_Ad_Breaks_GENERATED.md

A break may sit only on a scene cut, never inside a scene. It goes at the scene end nearest to evenly spaced targets, about one break
per 8 minutes. There is no break in the first 4 minutes or the last 3, and breaks are at least 4 minutes apart. The scene's hook is
why the viewer waits through the ad. Re-run it after `mbx.py compile`.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEAD = re.compile(r'^## (P\dC\d\d) · (.+?) — .* — (\d+):(\d\d) ·')


def secs(s):
    m, s = s.strip().split(':')
    return int(m) * 60 + int(s)


def mmss(t):
    return '%d:%02d' % (t // 60, t % 60)


def chapters():
    ch = None
    for ln in (ROOT / '05_Scene_Index_GENERATED.md').read_text(encoding='utf-8').splitlines():
        m = HEAD.match(ln)
        if m:
            ch = {'id': m.group(1), 'title': m.group(2), 'scenes': []}
            yield ch
            continue
        if ch and re.match(r'^\| P\dC\d\dS', ln):
            c = [x.strip() for x in ln.strip().strip('|').split('|')]
            ch['scenes'].append({'id': c[0], 'head': c[1], 'dur': secs(c[2]), 'hook': c[-1]})


def plan(ch):
    t, ends = 0, []
    for i, s in enumerate(ch['scenes']):
        t += s['dur']
        ends.append((t, i))
    total = t
    n = max(1, int((total / 60 - 3) // 8))
    cands = [(e, i) for e, i in ends[:-1] if 240 <= e <= total - 180]
    picks, last = [], -10 ** 9
    for k in range(1, n + 1):
        target = total * k / (n + 1)
        ok = [(abs(e - target), e, i) for e, i in cands if e - last >= 240 and all(e != p[0] for p in picks)]
        if ok:
            _, e, i = min(ok)
            picks.append((e, i))
            last = e
    return total, picks


def main():
    out = ['# AD BREAKS — AUTO-GENERATED from `05_Scene_Index_GENERATED.md` (`tools/ad_breaks.py`)', '',
           '**YouTube facts (checked 5 Dec 2026):**',
           '- Mid-rolls are possible only on monetized videos of 8 minutes or more. Every chapter qualifies (17:30–32:15).',
           '- YouTube places mid-rolls automatically by default, and creators may also set them by hand. Since 2025 both can run together. '
           'YouTube reported about 5% more ad revenue in its own tests of the two together.',
           '- YouTube advises against breaks mid-sentence or mid-action, and flags manual slots that look interruptive. '
           'A slot only marks where an ad may run.',
           '- Source: https://support.google.com/youtube/answer/6175006 and https://blog.youtube/creator-and-artist-stories/mid-roll-ads-updates-explained/', '',
           '**Our rules (B37):**',
           '1. A break sits only on a scene cut that ends on a hook (the right-hand column says why the viewer waits).',
           '2. Hold about 1 s before the cut: picture held, ambience only, the music resolved or on a stinger. This also lets the automatic system read it as a natural break.',
           '3. The first shot after the break pulls the viewer straight back in.',
           '4. No break in the first 4 minutes or the last 3. The chapter\'s end hook is for the next episode, not for an ad.',
           '5. About one break per 8 minutes. This is a rule of thumb, not a YouTube rule.',
           '6. Upload with these manual slots and automatic slots on.', '']
    total_b = 0
    for ch in list(chapters()):
        total, picks = plan(ch)
        total_b += len(picks)
        out += ['## %s · %s (%s) — %d break%s' % (ch['id'], ch['title'], mmss(total), len(picks), '' if len(picks) == 1 else 's'), '',
                '| # | at | after scene | why they wait (hook) | back with |', '|---|---|---|---|---|']
        for k, (e, i) in enumerate(picks, 1):
            s, nx = ch['scenes'][i], ch['scenes'][i + 1]
            out.append('| %d | %s | %s %s | %s | %s %s |' % (k, mmss(e), s['id'], s['head'], s['hook'], nx['id'], nx['head']))
        out.append('')
    out.insert(2, '**%d breaks in 25 chapters.** Placed by rule; the Brain strengthens any weak hook in the script pass.' % total_b)
    out.insert(3, '')
    (ROOT / '06_Ad_Breaks_GENERATED.md').write_text('\n'.join(out), encoding='utf-8')
    print('06_Ad_Breaks_GENERATED.md:', total_b, 'breaks')


if __name__ == '__main__':
    main()
