#!/usr/bin/env python3
"""token_usage.py: Claude Code token use per day and model, read from the local transcripts. It prints numbers only, never text.
id: HT1-TOOL-TOKENS · version: 1.0 · date: 2026-12-05 · status: READY

  python tools/token_usage.py                                  -> every project under ~/.claude/projects
  python tools/token_usage.py --since 2026-12-01 --csv media/token_log.csv

Under a subscription, tokens cost nothing extra: these numbers show how much of each plan the work used (COSTS.md, B36).
"""
import argparse
import collections
import csv
import json
from pathlib import Path

FIELDS = (('input', 'input_tokens'), ('output', 'output_tokens'),
          ('cache_write', 'cache_creation_input_tokens'), ('cache_read', 'cache_read_input_tokens'))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dir', default=str(Path.home() / '.claude' / 'projects'), help='transcripts folder')
    ap.add_argument('--since', default='', help='first day, YYYY-MM-DD')
    ap.add_argument('--csv', default='', help='also write the table here')
    a = ap.parse_args()
    seen = {}
    for f in Path(a.dir).rglob('*.jsonl'):
        with open(f, encoding='utf-8', errors='replace') as fh:
            for ln in fh:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                m = d.get('message')
                if not isinstance(m, dict) or m.get('role') != 'assistant' or not isinstance(m.get('usage'), dict):
                    continue
                model, day = m.get('model') or '?', (d.get('timestamp') or '')[:10]
                if model.startswith('<') or (a.since and day < a.since):
                    continue
                seen[m.get('id') or d.get('uuid')] = (day, model, m['usage'])   # one entry per model call
    tot = collections.defaultdict(collections.Counter)
    for day, model, u in seen.values():
        c = tot[(day, model)]
        c['calls'] += 1
        for k, n in FIELDS:
            c[k] += u.get(n) or 0
    head = ['day', 'model', 'calls'] + [k for k, _ in FIELDS]
    table = [[day, model, c['calls']] + [c[k] for k, _ in FIELDS] for (day, model), c in sorted(tot.items())]
    total = ['TOTAL', '', sum(r[2] for r in table)] + [sum(r[i] for r in table) for i in range(3, 3 + len(FIELDS))]
    for r in [head] + table + [total]:
        print('  '.join(str(x).ljust(12) for x in r))
    if a.csv:
        with open(a.csv, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerows([head] + table + [total])


if __name__ == '__main__':
    main()
