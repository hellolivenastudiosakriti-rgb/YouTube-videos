#!/usr/bin/env python3
"""Proof-of-origin ledger for files made in the browser (Google Flow video, Flow Music).

  python3 tools/provenance.py DOWNLOAD_DIR --tool "Google Flow (Veo 3.1)" --plan "<plan name>" [--account "<account label>"]
  python3 tools/provenance.py DOWNLOAD_DIR --tool "Google Flow Music (Lyria 3.5)" --plan "<plan name>"

Name every downloaded file by its ID before you run this (clip: P1C07S09-06.1.mp4, TRL01S08-02.1.mp4;
music: MUS_TRL_B.wav, THM_MAIN.wav). For each file the ledger keeps: the exact prompt the project
compiled for that ID (and its SHA-256), the file's SHA-256, size, the file's time, the tool and the
plan you were on. Run it on the day you download, keep DOWNLOAD_DIR/ledger.csv with the masters,
and keep the plan invoice for that month next to it (see Legal/RIGHTS_AND_PROVENANCE.md).
"""
import csv, glob, hashlib, os, re, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import mbx  # noqa: E402

COLS = ['FILE', 'ASSET_ID', 'SHA256', 'BYTES', 'FILE_TIME_UTC', 'LEDGER_TIME_UTC', 'TOOL', 'PLAN', 'ACCOUNT',
        'PROMPT_SHA256', 'PROMPT']


def prompts():
    p = {}
    for f in glob.glob(os.path.join(ROOT, 'build', '*_shots.csv')):
        for r in csv.DictReader(open(f, encoding='utf-8')):
            p[r['CLIP']] = r['PROMPT']
    cues, _, _ = mbx.load_audio()
    for k, c in cues.items():
        p[k] = c['prompt']
    return p


def main(a):
    if not a or a[0].startswith('-'):
        sys.exit(__doc__)
    d = a[0]
    opt = lambda k, dflt='': a[a.index(k) + 1] if k in a else dflt
    tool, plan, acct = opt('--tool'), opt('--plan'), opt('--account')
    if not tool or not plan:
        sys.exit('--tool and --plan are required (the plan is what makes the use commercial)')
    pr = prompts()
    out = os.path.join(d, 'ledger.csv')
    done = set()
    if os.path.exists(out):
        done = {r['FILE'] for r in csv.DictReader(open(out, encoding='utf-8'))}
    new = not os.path.exists(out)
    n = miss = 0
    with open(out, 'a', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLS)
        if new:
            w.writeheader()
        for fn in sorted(os.listdir(d)):
            p = os.path.join(d, fn)
            if fn == 'ledger.csv' or fn in done or not os.path.isfile(p):
                continue
            m = re.match(r'^((?:P[123]C\d\dS\d{2,3}|TRL\d\dS\d\d)-\d\d[a-z]?(?:\.\d+|\.alt\d+)?|(?:MUS|THM)_[A-Z0-9_]+)', fn)
            aid = m.group(1) if m else ''
            prompt = pr.get(aid, '')
            if not prompt:
                miss += 1
            data = open(p, 'rb').read()
            w.writerow(dict(FILE=fn, ASSET_ID=aid or '?', SHA256=hashlib.sha256(data).hexdigest(), BYTES=len(data),
                            FILE_TIME_UTC=datetime.fromtimestamp(os.path.getmtime(p), timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                            LEDGER_TIME_UTC=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                            TOOL=tool, PLAN=plan, ACCOUNT=acct,
                            PROMPT_SHA256=hashlib.sha256(prompt.encode()).hexdigest() if prompt else '', PROMPT=prompt))
            n += 1
    print(f'{n} files added to {out}' + (f' · {miss} without a matching ID — rename them to their clip/cue ID' if miss else ''))


if __name__ == '__main__':
    main(sys.argv[1:])
