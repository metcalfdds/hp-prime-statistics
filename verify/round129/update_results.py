#!/usr/bin/env python3
"""update_results.py -- writes round 129 into verify/standard/results.json (version, file, Virtual Calculator, date).
python3 verify/round129/update_results.py, then python3 verify/standard/make_table.py. A second run changes nothing."""
import json, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'standard', 'results.json')
NEW = {'RegressLab': (5, 8, 22), 'TTestLab': (6, 6, 22), 'TTestLabG': (5, 6, 22), 'RankLab': (8, 8, 22), 'AnovaLab': (8, 8, 22),
       'TrendTest': (6, 3, 23), 'BayesLab': (5, 4, 23), 'OCLab': (5, 4, 23), 'EpiStats': (8, 5, 23), 'StudRange': (7, 3, 23), 'BiNorm3D': (6, 3, 23), 'BurrLab': (9, 1, 23)}
raw = open(F, 'rb').read().decode('utf-8'); D = json.loads(raw)
for x in D:
    if x['name'] in NEW:
        v, n, d = NEW[x['name']]; ver = 'beta ver%02d' % v
        if x['version'] == ver: continue
        assert x['version'] == 'beta ver%02d' % (v - 1), (x['name'], x['version'])
        x['file'] = 'programs/%s_beta_ver%02d.txt' % (x['name'], v); x['version'] = ver; x['date'] = '2026-12-%d' % d
        old = x['virtual'].replace('not checked in this version (', '').rstrip(')') if x['virtual'].startswith('not checked in this version (') else x['virtual']
        if old.startswith('not checked'): old = 'beta ver%02d: not checked' % (v - 1)
        if not old.startswith('beta ver'): old = 'beta ver%02d: %s' % (v - 1, old)
        old = old.split(' (')[0]
        x['virtual'] = "%s: Check, and %s as listed, %d Dec 2026 (%s)" % (ver, "all %d of HP's published examples" % n if n > 1 else "HP's published example", d, old)
        print(x['name'], '|', x['virtual'])
IND = next((len(l) - len(l.lstrip(' ')) for l in raw.split('\n')[1:2]), None)
t = json.dumps(D, ensure_ascii=False, indent=IND if IND else None)
open(F, 'w', encoding='utf-8', newline='').write((t + ('\n' if raw.endswith('\n') else '')).replace('\n', '\r\n' if '\r\n' in raw else '\n'))
