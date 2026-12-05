#!/usr/bin/env python3
"""Writes ../HANDOFF1_TEASER_TRAILER/PHASE1_BATCHES.csv: the order in which the DIRECTOR makes the reference pictures (S3).
id: HT1-GEN-PHASE1 · version: 1.1 · date: 2026-12-05 · status: READY

Reads the kit's own files (run it after make_kit.py): assets.csv, EDIT_TEASER and EDIT_TRAILER edit_plan.csv, DAY0_TESTS.csv.
One row = one prompt in Flow image mode (4 variants). Waves follow the dependencies:
  wave 1  portraits of base characters, the two Krishna variants (the locked KRISHNA images are attached), the main view of
          every object, animal, vehicle, weapon, place and crowd: nothing to attach except a locked or candidate image
  wave 2  full-length of each base character (its portrait attached), portraits of variant characters (the base portrait
          attached), second views of objects and places (their main view attached)
  wave 3  turnaround sheets of base characters (portrait + full-length attached), full-length of variant characters
  wave 4  turnaround sheets of variant characters
Tier = the earliest use of the asset: TEASER, then DAY0 (Day-0 tests), then TRAILER, then ALT (made only when the owner says).
A batch = one wave and one kind (faces, objects, places, sheets), at most 8 prompts: one review pack for the owner and the Brain.
Pinned (v1.2): when PHASE1_BATCHES.csv exists, every (asset, view) already in it keeps its step and batch, so a re-run never
reshuffles batches the DIRECTOR is making; new rows get new batches after the last one. --fresh numbers everything again.
"""
import csv, io, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(os.path.dirname(HERE), 'HANDOFF1_TEASER_TRAILER')
DATE, VER = '2026-12-05', '1.2'
TIERS = ('TEASER', 'DAY0', 'TRAILER', 'ALT')
KIND = {'char': 'faces', 'sheet': 'sheets', 'crowd': 'places', 'place': 'places',
        'object': 'objects', 'weapon': 'objects', 'vehicle': 'objects', 'animal': 'objects'}
MAX_BATCH = 8
SKIP = {'GFX_PLATE': 'moving ember plate: made in Flow video with credits on Day-0 (GFX-01)'}


def read_csv(rel):
    with open(os.path.join(KIT, rel), encoding='utf-8-sig') as f:
        text = f.read()
    if text.startswith('#'):
        text = text.split('\n', 1)[1]
    return list(csv.DictReader(io.StringIO(text)))


def lock_path(asset, view):
    if view == 'sheet':
        return 'sheets\\%s.png' % asset
    if view == 'portrait':
        return 'portraits\\%s.png' % asset
    if view == 'full_length':
        return 'portraits\\%s_full.png' % asset
    if view == 'main':
        return 'plates\\%s.png' % asset
    return 'plates\\%s_2.png' % asset


def main():
    assets = read_csv('assets.csv')
    A = {a['id']: a for a in assets}
    teaser = {r['src'] for r in read_csv('EDIT_TEASER/edit_plan.csv')}
    trailer = {r['src'] for r in read_csv('EDIT_TRAILER/edit_plan.csv')}
    day0 = {s for r in read_csv('DAY0_TESTS.csv') for s in r['shot'].split()}

    def tier(a):
        shots = a['used_in'].split()
        best = 3
        for s in shots:
            best = min(best, 0 if s in teaser else 1 if s in day0 else 2 if s in trailer else 3)
        return TIERS[best], len(shots)

    def base_of(a):
        v = a['variants'].strip()
        return v[len('variant of '):].strip() if v.startswith('variant of ') else None

    steps, problems = [], []
    for a in assets:
        aid, typ, st = a['id'], a['type'], a['status']
        if typ == 'voice' or st.startswith('LOCKED') or aid in SKIP:
            continue
        t, n = tier(a)
        note = a['notes'].replace('\n', ' ').strip()
        cand = st.startswith('CANDIDATE')
        has2 = a['prompt_full'].strip() not in ('', '-') and not a['prompt_full'].startswith('LOCKED')
        if typ == 'char':
            base = base_of(a)
            if base and base not in A:
                problems.append('%s: base %s not in assets.csv' % (aid, base))
            base_locked = bool(base) and A[base]['status'].startswith('LOCKED')
            first_view = 'portrait'
            if base and base_locked:      # KRS_A, KRS_B: the locked KRISHNA images are attached
                steps.append(dict(wave=1, asset=aid, view=first_view, prompt_col='prompt', tier=t, n=n,
                                  attach='locked %s images (Flow Character %s)' % (base, base), needs='', note=note))
                w_full = 2
            elif base:                    # variant: the picked base portrait is attached
                steps.append(dict(wave=2, asset=aid, view=first_view, prompt_col='prompt', tier=t, n=n,
                                  attach=lock_path(base, 'portrait'), needs='%s:portrait' % base, note=note))
                w_full = 3
            else:
                steps.append(dict(wave=1, asset=aid, view=first_view, prompt_col='prompt', tier=t, n=n,
                                  attach='-', needs='', note=note))
                w_full = 2
            if has2:
                steps.append(dict(wave=w_full, asset=aid, view='full_length', prompt_col='prompt_full', tier=t, n=n,
                                  attach=lock_path(aid, 'portrait'), needs='%s:portrait' % aid, note=note))
        elif typ == 'sheet':
            ch = aid[len('SHEET_'):]
            if ch not in A:
                problems.append('%s: character %s not in assets.csv' % (aid, ch)); continue
            w = 4 if base_of(A[ch]) else 3
            two = A[ch]['prompt_full'].strip() not in ('', '-')
            steps.append(dict(wave=w, asset=aid, view='sheet', prompt_col='prompt', tier=t, n=n,
                              attach=' + '.join([lock_path(ch, 'portrait')] + ([lock_path(ch, 'full_length')] if two else [])),
                              needs=','.join(['%s:portrait' % ch] + (['%s:full_length' % ch] if two else [])), note=note))
        else:
            steps.append(dict(wave=1, asset=aid, view='main', prompt_col='prompt', tier=t, n=n,
                              attach=('existing candidate image: show it first; make new only if the owner rejects it' if cand else '-'),
                              needs='', note=note))
            if has2:
                steps.append(dict(wave=2, asset=aid, view='second_view', prompt_col='prompt_full', tier=t, n=n,
                                  attach=lock_path(aid, 'main'), needs='%s:main' % aid, note=note))
    # order: wave, kind (faces, objects, places, sheets), tier (TEASER first, ALT last), most-used first, id
    kind_rank = {'faces': 0, 'objects': 1, 'places': 2, 'sheets': 3}
    steps.sort(key=lambda s: (s['wave'], kind_rank[KIND[A[s['asset']]['type']]], TIERS.index(s['tier']), -s['n'], s['asset'], s['view']))
    # batches: same wave and kind (one review pack each); at most MAX_BATCH prompts, sizes balanced
    rows, b = [], 0
    groups = []
    for s in steps:
        key = (s['wave'], KIND[A[s['asset']]['type']])
        if not groups or groups[-1][0] != key:
            groups.append((key, []))
        groups[-1][1].append(s)
    for key, items in groups:
        nb = math.ceil(len(items) / MAX_BATCH)
        size = math.ceil(len(items) / nb)
        for i in range(0, len(items), size):
            b += 1
            for s in items[i:i + size]:
                rows.append(s | {'batch': 'B%02d' % b, 'group': 'wave %d %s' % key})
    for i, r in enumerate(rows, 1):
        r['step'] = 'P%03d' % i
    out_path = os.path.join(KIT, 'PHASE1_BATCHES.csv')
    if os.path.exists(out_path) and '--fresh' not in sys.argv:
        old = read_csv('PHASE1_BATCHES.csv')
        fresh = {(r['asset'], r['view']): r for r in rows}
        pinned = []
        for o in old:
            k = (o['asset'], o['view'])
            if k in fresh:
                r = fresh.pop(k)
                r['step'], r['batch'] = o['step'], o['batch']
                pinned.append(r)
            else:
                print('NOTE %s:%s left the plan; its old step %s is kept out' % (k[0], k[1], o['step']))
        new = [r for r in rows if (r['asset'], r['view']) in fresh]
        b = max(int(r['batch'][1:]) for r in pinned) if pinned else 0
        n = max(int(r['step'][1:]) for r in pinned) if pinned else 0
        grp = []
        for r in new:
            key = r['group']
            if not grp or grp[-1][0] != key or len(grp[-1][1]) >= MAX_BATCH:
                grp.append((key, []))
            grp[-1][1].append(r)
        for key, items in grp:
            b += 1
            for r in items:
                n += 1
                r['batch'], r['step'] = 'B%02d' % b, 'P%03d' % n
        rows = pinned + new
        if new:
            print('pinned %d rows; %d new rows in new batches' % (len(pinned), len(new)))
    seen = {}
    for i, r in enumerate(rows, 1):
        seen['%s:%s' % (r['asset'], r['view'])] = i
    for i, r in enumerate(rows, 1):
        for need in filter(None, r['needs'].split(',')):
            if need not in seen:
                problems.append('%s needs %s, which no step makes' % (r['step'], need))
            elif seen[need] >= i:
                problems.append('%s needs %s, made later (step %d)' % (r['step'], need, seen[need]))
    cols = ['step', 'batch', 'wave', 'tier', 'group', 'asset', 'view', 'prompt_col', 'attach', 'needs', 'save_takes_as', 'lock_as', 'shots', 'note']
    buf = io.StringIO()
    buf.write('﻿# id: HT1-PHASE1-BATCHES · version: %s · date: %s · status: READY\n' % (VER, DATE))
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(cols)
    for r in rows:
        w.writerow([r['step'], r['batch'], r['wave'], r['tier'], r['group'], r['asset'], r['view'], r['prompt_col'], r['attach'],
                    r['needs'] or '-', 'refs\\%s\\%s_r<round>_<A-D>.png' % (r['asset'], r['view']), lock_path(r['asset'], r['view']),
                    r['n'], r['note'][:160] or '-'])
    with open(out_path, 'w', encoding='utf-8', newline='') as f:
        f.write(buf.getvalue())
    by_wave = {}
    for r in rows:
        by_wave.setdefault(r['wave'], set()).add(r['batch'])
    print('PHASE1_BATCHES.csv: %d prompts, %d batches, %d assets; waves %s; skipped %s' % (
        len(rows), len({r['batch'] for r in rows}), len({r['asset'] for r in rows}),
        ', '.join('%d: %d batches' % (k, len(v)) for k, v in sorted(by_wave.items())), ', '.join(SKIP)))
    for p in problems:
        print('PROBLEM', p)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
