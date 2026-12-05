#!/usr/bin/env python3
"""make_facts.py: the public facts file of the teaser and the trailer, from lines.csv, cards.csv and voices.csv.
id: HT1-TOOL-FACTS · version: 1.1 · date: 2026-12-05 · status: READY

  python tools/make_facts.py            -> PROOF/HT1_FACTS.md

Every spoken line and card with its Critical Edition reference and its fidelity flag, in Hindi and English, so that any reader or
AI assistant can check it against the BORI e-text. Run it again after any change to lines.csv or cards.csv (B35).
"""
import csv
import io
import re
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent


def rows(name):
    text = (KIT / name).read_text(encoding='utf-8-sig')
    return list(csv.DictReader(io.StringIO(text.split('\n', 1)[1])))


def cell(s):
    return (s or '').replace('|', '/').replace('\n', ' ').strip() or '-'


def where(used):
    t, r = 'TEASER' in used, 'TRAILER' in used or 'TR_' in used
    return 'both' if t and r else 'teaser' if t else 'trailer' if r else 'spare'


def main():
    who = {r['id']: re.sub(r'\s*\(.*\)', '', r['character']) for r in rows('voices.csv')}
    who['VAI'] = 'Vaiśampāyana (narrator)'
    notes = {}
    for ln in (KIT / 'CANON_POLICY.md').read_text(encoding='utf-8').splitlines():
        m = re.match(r'\|\s*((?:TL|L)\d+\w?)\b[^|]*\|[^|]*\|\s*([^|]+?)\s*\|\s*$', ln)
        if m:
            notes[m.group(1)] = m.group(2)
    out = ['# HT1 facts: every word of the teaser and the trailer, with its source',
           'id: HT1-FACTS · version: 0.2 · date: 2026-12-05 · status: DRAFT', '',
           'Source: the Mahābhārata, Critical Edition (Bhandarkar Oriental Research Institute, Pune). 2.60.7 means parvan 2 (Sabhā), '
           'chapter 60, verse 7 of the BORI e-text, open to anyone. "in": teaser, trailer or both. The Hindi and English are our own translation.', '',
           '**Fidelity:** `V` the Hindi gives the verse\'s meaning line by line. `T` trimmed or condensed, meaning kept; the note says what was '
           'left out. `NR` our own words (cards, joins), never shown as a quotation. A smile or laugh in a note is in its verse, '
           'unless the note says "our reading".', '',
           'DRAFT until the cut is final. The T lines were signed at G1 (5 Dec, B39). Spare lines, written but in no cut yet, are left out.', '',
           '## Spoken lines', '', '| id | in | who | Hindi | English | CE | fidelity | note |', '|---|---|---|---|---|---|---|---|']
    for r in rows('lines.csv'):
        if where(r['used_in']) == 'spare':   # B39: only the words of a cut
            continue
        note = notes.get(r['id'], '') if r['flag'] == 'T' else ''
        m = re.search(r'then (.+?) \((\d+\.\d+\.\d+)[^:)]*(?::\s*([^)]+))?\)', r['delivery'])   # a wordless beat (B38)
        if m:
            v = '' if m.group(2) == r['source'] else m.group(2) + (': ' if m.group(3) else '')   # the CE column already has it
            note = (note + '; ' if note else '') + 'then %s (%s%s)' % (m.group(1), v, m.group(3) or '')
        out.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (r['id'], where(r['used_in']), cell(who.get(r['speaker'], r['speaker'])),
                   cell(r['text_hi']), cell(r['subtitle_en']), cell(r['source']), r['flag'], cell(note)))
    out += ['', '## On-screen cards', '', '| id | Hindi | English | CE | fidelity |', '|---|---|---|---|---|']
    for r in rows('cards.csv'):
        out.append('| %s | %s | %s | %s | %s |' % (r['id'], cell(r['text']), cell(r['en']), cell(r['source']), r['flag']))
    out += ['', '## Where our pictures differ from the text, and why',
            '- **Kṛṣṇa\'s colour.** The CE calls him dark (kṛṣṇa, śyāma). We keep the blue-grey of traditional paintings and temple art. '
            'No line comments on his colour.',
            '- **Arjuna and Yudhiṣṭhira.** The CE calls Arjuna dark (śyāma). Our Arjuna is lighter and our Yudhiṣṭhira darker; they come from our own '
            'designs. No line comments on their colour.', '',
            '## What is ours, and what is not',
            '- **Not ours:** the story and the verses (Vyāsa\'s Mahābhārata); the Critical Edition\'s text (BORI), which we cite and quote only in short lines.',
            '- **Ours:** the selection and order of scenes, the Hindi and English wording, the screenplay, the shot design, the pictures and video made '
            'with AI tools under our direction, the music, the sound and the edit.',
            '']
    dst = KIT / 'PROOF' / 'HT1_FACTS.md'
    dst.parent.mkdir(exist_ok=True)
    dst.write_text('\n'.join(out), encoding='utf-8')
    print(dst.relative_to(KIT), len(dst.read_bytes()), 'bytes;', sum(1 for x in out if x.startswith('| ') and not x.startswith('| id')), 'rows')


if __name__ == '__main__':
    main()
