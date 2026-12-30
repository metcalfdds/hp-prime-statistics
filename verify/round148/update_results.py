#!/usr/bin/env python3
"""update_results.py -- writes round 148 into verify/standard/results.json (file, version, date, Virtual Calculator), then the table is made by
python3 verify/standard/make_table.py. A second run changes nothing. built.json names the new file of each program; calculator.json says what was
seen of it on the Virtual Calculator (calculator_check.md is the account). What the entry said of the version before stays, in brackets."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(HERE, '..', 'standard', 'results.json')
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8')); PIC = json.load(open(os.path.join(HERE, 'calculator.json'), encoding='utf-8'))['programs']; DAY = '29 Dec 2026'
raw = open(F, 'rb').read().decode('utf-8'); D = json.loads(raw); done = 0
for x in D:
    b = B.get(x['name'])
    if b is None or x['version'] == b['version']: continue          # not of this round, or written by an earlier run
    p = PIC[x['name']]; assert p['check'] == 'No errors in the program', x['name']
    old = x['virtual'].split(' (')[0]
    if not re.match(r'(beta ver|version |\d\.)\d*', old): old = x['version'] + ': ' + old
    x['file'] = b['file']; x['version'] = b['version']; x['date'] = '2026-12-29'
    x['virtual'] = '%s: Check, and %s, %s (%s)' % (b['version'], p['seen'], DAY, old); done += 1
IND = next((len(l) - len(l.lstrip(' ')) for l in raw.split('\n')[1:2]), None)
t = json.dumps(D, ensure_ascii=False, indent=IND if IND else None)
open(F, 'w', encoding='utf-8', newline='').write((t + ('\n' if raw.endswith('\n') else '')).replace('\n', '\r\n' if '\r\n' in raw else '\n'))
print('%d entries written; not in results.json: %s' % (done, ', '.join(n for n in B if n not in {x['name'] for x in D}) or 'none'))
