#!/usr/bin/env python3
"""update_results.py -- writes round 133 into verify/standard/results.json (file, version, date, Virtual Calculator).
python3 verify/round133/update_results.py, then python3 verify/standard/make_table.py. A second run changes nothing.

built.json names the new file of each program; calculator.json says what was seen of it on the Virtual Calculator
(calculator_check.md is the account). The six combined labs are not in results.json, so they are passed over."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, '..', 'standard', 'results.json')
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))
SEEN = json.load(open(os.path.join(HERE, 'calculator.json'), encoding='utf-8'))
DAY = '23 Dec 2026'

def version_of(name, b, old):
    f = os.path.basename(b['file'])
    m = re.search(r'_beta_ver(\d+)\.txt$', f)
    if m: return 'beta ver' + m.group(1)
    m = re.search(r'_v(\d+)\.txt$', f)
    if m: return 'v' + m.group(1)
    return b.get('version') or old                    # Claude's labs carry their number in built.json; ChatGPT's keep theirs

raw = open(F, 'rb').read().decode('utf-8'); D = json.loads(raw); done = 0
by = {re.sub(r'_template_v\d+$|_v\d+$', lambda m: '_template' if 'template' in m.group(0) else '', n): b for n, b in B.items()}
for x in D:
    b = by.get(x['name'])
    if b is None: continue
    new = version_of(x['name'], b, x['version']); seen = SEEN[x['name']]
    if new != x['version']: head = new                              # the program took a new version
    elif re.search(r'_beta_ver\d+\.txt$|_v\d+\.txt$', b['file']) or b.get('version'): continue    # written by an earlier run
    elif ', round 133: ' in x['virtual']: continue                 # the same, for a lab that keeps its number
    else: head = new + ', round 133'
    old = x['virtual']
    if old.startswith('not checked in this version ('): old = old[len('not checked in this version ('):].rstrip(')')
    old = old.split(' (')[0]
    if old.startswith('not checked'): old = x['version'] + ': not checked'
    elif not re.match(r'beta ver\d+|v\d+|\d+\.\d+|Revision', old): old = x['version'] + ': ' + old
    x['file'] = b['file'].replace('\\', '/'); x['version'] = new; x['date'] = '2026-12-23'
    x['virtual'] = '%s: %s, %s (%s)' % (head, seen, DAY, old); done += 1
IND = next((len(l) - len(l.lstrip(' ')) for l in raw.split('\n')[1:2]), None)
t = json.dumps(D, ensure_ascii=False, indent=IND if IND else None)
open(F, 'w', encoding='utf-8', newline='').write((t + ('\n' if raw.endswith('\n') else '')).replace('\n', '\r\n' if '\r\n' in raw else '\n'))
print('%d entries written; %d programs of built.json are not in results.json' % (done, sum(1 for n in by if n not in {x['name'] for x in D})))
