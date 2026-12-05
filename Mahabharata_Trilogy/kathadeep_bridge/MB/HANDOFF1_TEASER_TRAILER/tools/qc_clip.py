#!/usr/bin/env python3
"""qc_clip.py: automatic checks on downloaded clips and builds, so the owner only looks at flagged ones (QC_SPEC.md).
id: HT1-TOOL-QC · version: 1.0 · date: 2026-12-05 · status: READY

  python qc_clip.py <media>/clips/TT-HALL-06.mp4 --shot TT-HALL-06 [--stt <media>/stt/TT-HALL-06.json] [--sheet]
  python qc_clip.py <media>/clips/*.mp4 --log <media>/qc_log.csv          (shot id taken from the file name)
  python qc_clip.py TEASER_draft.mp4 --build TEASER                        (runtime, loudness, black, freeze of a build)
Checks: resolution 1920x1080 and duration; black frames; frozen picture; hidden cuts or jumps; audio loudness (info);
words: speech-to-text of the STS voice against lines.csv (lexicon respellings allowed); a 3x3 contact sheet of the
first, middle and LAST third (MB2 §8). Result per file: PASS or FLAG with reasons. Needs ffmpeg/ffprobe; no network.
"""
import argparse, csv, glob, io, json, os, re, subprocess, sys
from pathlib import Path


def read_csv(path):
    with open(path, encoding='utf-8-sig') as f:
        text = f.read()
    if text.startswith('#'):
        text = text.split('\n', 1)[1]
    return list(csv.DictReader(io.StringIO(text)))


def ff(args):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats'] + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8', errors='replace')
    return p.stderr


def probe(f):
    p = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration', '-of', 'json', str(f)],
                       stdout=subprocess.PIPE, text=True)
    j = json.loads(p.stdout or '{}')
    v = next((s for s in j.get('streams', []) if s.get('codec_type') == 'video'), {})
    a = any(s.get('codec_type') == 'audio' for s in j.get('streams', []))
    num, den = (v.get('r_frame_rate') or '0/1').split('/')
    return dict(w=v.get('width', 0), h=v.get('height', 0), fps=round(float(num) / float(den or 1), 2), dur=float(j.get('format', {}).get('duration', 0)), audio=a)


def norm(w):
    w = re.sub(r'[\s\.,;:!?\'"“”‘’।॥—–…\-\u200c\u200d]', '', w)
    return w.replace('ँ', 'ं').replace('़', '')


def close(a, b):
    if a == b:
        return True
    if min(len(a), len(b)) < 4:
        return False
    # one edit (STT spelling variants such as पांचाली / पाँचाली)
    if abs(len(a) - len(b)) > 1:
        return False
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    return a[i + 1:] == b[i + 1:] or a[i + 1:] == b[i:] or a[i:] == b[i + 1:]


def word_check(stt_file, line_text, lex):
    j = json.loads(Path(stt_file).read_text(encoding='utf-8'))
    heard = j.get('text') or ' '.join(s.get('text', '') for s in j.get('segments', []))
    want = [norm(w) for w in line_text.split() if norm(w)]
    got = [norm(w) for w in heard.split() if norm(w)]
    alt = {norm(k): norm(v) for k, v in lex.items()}
    missing = []
    pos = 0
    for w in want:
        k = next((i for i in range(pos, len(got)) if close(got[i], w) or close(got[i], alt.get(w, '#'))), None)
        if k is None:
            missing.append(w)
        else:
            pos = k + 1
    extra = max(0, len(got) - (len(want) - len(missing)))
    return heard.strip(), missing, extra


def sheet(f, dur, out):
    ts = [dur * x for x in (0.05, 0.2, 0.33, 0.45, 0.55, 0.67, 0.78, 0.88, 0.97)]
    tiles = []
    for i, t in enumerate(ts):
        p = Path(out).with_name('_tile%d.png' % i)
        ff(['-y', '-ss', '%.2f' % t, '-i', str(f), '-frames:v', '1', '-vf', 'scale=480:-2', str(p)])
        tiles.append(p)
    inputs = sum((['-i', str(p)] for p in tiles), [])
    ff(['-y'] + inputs + ['-filter_complex', 'xstack=inputs=9:layout=0_0|w0_0|w0+w1_0|0_h0|w0_h0|w0+w1_h0|0_h0+h1|w0_h0+h1|w0+w1_h0+h1', str(out)])
    for p in tiles:
        p.unlink(missing_ok=True)


def check(f, a, shots, lines, lex):
    f = Path(f)
    shot = a.shot or f.stem.split('_')[0]
    flags, info = [], []
    pr = probe(f)
    info.append('%dx%d %.2f fps %.2f s' % (pr['w'], pr['h'], pr['fps'], pr['dur']))
    if (pr['w'], pr['h']) != (1920, 1080) and not a.vertical:
        flags.append('RES %dx%d (kept clips are 1080p: download the 1080p upscale)' % (pr['w'], pr['h']))
    s = shots.get(shot)
    if s and not a.build:
        if abs(pr['dur'] - float(s['sec'])) > 0.6:
            flags.append('DUR %.2f s, planned %s s' % (pr['dur'], s['sec']))
    err = ff(['-i', str(f), '-vf', 'blackdetect=d=0.08:pix_th=0.10,freezedetect=n=0.003:d=%s' % ('0.3' if not a.build else '0.6'), '-an', '-f', 'null', '-'])
    blacks = re.findall(r'black_start:([\d\.]+) black_end:([\d\.]+)', err)
    for b0, b1 in blacks:
        if a.build and (float(b0) < 0.05 or float(b1) > pr['dur'] - 8):
            continue   # planned black at the open and around the disclaimer
        flags.append('BLACK %.2f-%.2f s' % (float(b0), float(b1)))
    still = []
    if a.build:
        plan = Path(a.kit) / ('EDIT_%s' % a.build) / 'edit_plan.csv'
        t = 0.0
        for r in (read_csv(plan) if plan.exists() else []):
            if r['kind'] in ('card', 'black'):
                still.append((t - 0.1, t + float(r['dur']) + 0.1))
            t += float(r['dur'])
    starts = [float(x) for x in re.findall(r'freeze_start: ([\d\.]+)', err)]
    ends = [float(x) for x in re.findall(r'freeze_end: ([\d\.]+)', err)] + [pr['dur']] * len(starts)
    for f0, f1 in zip(starts, ends):
        if any(a0 <= f0 and f1 <= a1 for a0, a1 in still):
            continue   # cards and black are meant to hold
        flags.append('FREEZE %.2f-%.2f s' % (f0, f1))
    if not a.build:
        sc = ff(['-i', str(f), '-vf', "select='gt(scene,0.42)',metadata=print", '-an', '-f', 'null', '-'])
        cuts = re.findall(r'pts_time:([\d\.]+)', sc)
        if cuts:
            flags.append('JUMP or hidden cut at %s s (one shot must be one continuous take)' % ', '.join('%.2f' % float(c) for c in cuts[:4]))
    if pr['audio']:
        e = ff(['-i', str(f), '-filter_complex', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'])
        I = re.findall(r'I:\s+(-?[\d\.]+|-inf) LUFS', e)
        tp = re.findall(r'Peak:\s+(-?[\d\.]+|-inf) dBFS', e)
        if I:
            info.append('audio %s LUFS, peak %s dBTP' % (I[-1], tp[-1] if tp else '?'))
            if a.build and I[-1] != '-inf' and abs(float(I[-1]) + 14) > 0.5:
                flags.append('LUFS %s (target -14 +/- 0.5)' % I[-1])
            if a.build and tp and tp[-1] != '-inf' and float(tp[-1]) > -1.0:
                flags.append('TRUE PEAK %s dBTP (max -1)' % tp[-1])
    if a.build:
        plan = Path(a.kit) / ('EDIT_%s' % a.build) / 'edit_plan.csv'
        if plan.exists():
            rows = read_csv(plan)
            total = sum(float(r['dur']) for r in rows)
            if abs(pr['dur'] - total) > 0.1:
                flags.append('RUNTIME %.2f s, plan %.2f s (with disclaimer)' % (pr['dur'], total))
    if a.stt or (s and s.get('kind') == 'ON' and (Path(a.media) / 'stt' / (shot + '.json')).exists()):
        sf = a.stt or str(Path(a.media) / 'stt' / (shot + '.json'))
        lid = s.get('line_id') if s else None
        if lid and lid in lines:
            heard, miss, extra = word_check(sf, lines[lid]['text_hi'], lex)
            info.append('heard: %s' % heard[:120])
            if miss:
                flags.append('WORDS missing or changed: %s' % ' '.join(miss))
            if extra > 1:
                flags.append('WORDS %d extra (repeat or ad-lib?)' % extra)
    if a.sheet:
        out = f.with_name(f.stem + '_sheet.png')
        sheet(f, pr['dur'], out)
        info.append('sheet %s' % out.name)
    return shot, ('FLAG' if flags else 'PASS'), flags, info


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='+')
    ap.add_argument('--shot', default=None)
    ap.add_argument('--stt', default=None)
    ap.add_argument('--build', default=None, help='edit name when checking a built master (TEASER, TRAILER, ...)')
    ap.add_argument('--vertical', action='store_true')
    ap.add_argument('--sheet', action='store_true', help='write a 3x3 contact sheet next to each clip')
    ap.add_argument('--log', default=None, help='append results to this CSV')
    ap.add_argument('--kit', default=str(here.parent))
    ap.add_argument('--media', default=None)
    a = ap.parse_args()
    a.media = a.media or str(Path(a.kit).resolve().parent / 'media')
    kit = Path(a.kit)
    shots = {}
    for p in kit.glob('SEQ_*/shots.csv'):
        shots.update({r['shot']: r for r in read_csv(p)})
    lines = {r['id']: r for r in read_csv(kit / 'lines.csv')}
    lex = {r['devanagari']: r['respelling'] for r in read_csv(kit / 'lexicon.csv')} if (kit / 'lexicon.csv').exists() else {}
    files = [g for f in a.files for g in (glob.glob(f) or [f])]
    bad = 0
    rows = []
    for f in files:
        shot, res, flags, info = check(f, a, shots, lines, lex)
        bad += res == 'FLAG'
        print('%-12s %-4s %s%s' % (shot, res, ' | '.join(info), ('\n    - ' + '\n    - '.join(flags)) if flags else ''))
        rows.append(dict(file=Path(f).name, shot=shot, result=res, flags=' ; '.join(flags), info=' ; '.join(info)))
    if a.log:
        new = not Path(a.log).exists()
        with open(a.log, 'a', encoding='utf-8', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=['file', 'shot', 'result', 'flags', 'info'])
            if new:
                w.writeheader()
            w.writerows(rows)
    print('%d files: %d PASS, %d FLAG' % (len(files), len(files) - bad, bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
