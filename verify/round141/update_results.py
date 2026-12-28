#!/usr/bin/env python3
"""update_results.py -- writes round 141 into verify/standard/results.json (file, version, date, Virtual Calculator).
python3 verify/round141/update_results.py, then python3 verify/standard/make_table.py.  A second run changes nothing.

built.json names the new file of each of the 65 programs; pictures.json says what the photographs of the Virtual
Calculator show (calculator_check.md is the account).  What the entry said of the version before stays, in brackets."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, '..', 'standard', 'results.json')
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))
PIC = json.load(open(os.path.join(HERE, 'pictures.json'), encoding='utf-8'))['programs']
DAY = '25 Dec 2026'

raw = open(F, 'rb').read().decode('utf-8'); D = json.loads(raw); done = 0
for x in D:
    b = B.get(x['name'])
    if b is None or x['version'] == b['version']: continue          # not of this round, or written by an earlier run
    p = PIC[x['name']]; assert not p['faults'] and p['check'] == 'No errors in the program', x['name']
    old = x['virtual'].split(' (')[0]
    if not re.match(r'beta ver\d+', old): old = x['version'] + ': ' + old
    x['file'] = b['file']; x['version'] = b['version']; x['date'] = '2026-12-25'
    x['virtual'] = '%s: Check, and the first screen with the approved line in full, %s (%s)' % (b['version'], DAY, old); done += 1
IND = next((len(l) - len(l.lstrip(' ')) for l in raw.split('\n')[1:2]), None)
t = json.dumps(D, ensure_ascii=False, indent=IND if IND else None)
open(F, 'w', encoding='utf-8', newline='').write((t + ('\n' if raw.endswith('\n') else '')).replace('\n', '\r\n' if '\r\n' in raw else '\n'))
print('%d entries written; %d programs of built.json are not in results.json' % (done, sum(1 for n in B if n not in {x['name'] for x in D})))
