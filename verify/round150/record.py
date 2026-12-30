#!/usr/bin/env python3
"""record.py: what build.py made, as data. built.json: for each program the old file, the new one, its version and the number of commas.
lines.json: for each program every text of its screens that changed, as [the old text, the new text], for the tests and for the books, slides
and web pages that quote a line of a screen. Run it after build.py."""
import json, os, re, sys
sys.argv = sys.argv[:1]
import build
B = {}; T = {}
for n in build.OLD:
    raw = build.git('show', build.BASE + ':' + build.OLD[n]).replace('\r\n', '\n').split('\n'); new = list(raw); ch, miss = build.reword(n, new); assert not miss, (n, miss); assert len(raw) == len(new)
    P = []
    for i in sorted(ch):
        x, y = [re.findall(r'"([^"]*)"', build.cut(l)[0]) for l in (raw[i], new[i])]; assert len(x) == len(y), (n, i)
        P += [[a, b] for a, b in zip(x, y) if a != b and [a, b] not in P]
    T[n] = P; r = build.build(n, True); m = re.search(r'_beta_ver(\d\d)\.txt$', r['file'])
    v = 'beta ver' + m[1] if m else re.search(r'// Version (\d\.\d+), ', '\n'.join(r['L']))[1]
    B[n] = dict(old=r['old'], file=r['file'], version=v, commas=r['commas'], head=r['head'], main=n in build.MAIN)
json.dump(B, open(os.path.join(build.HERE, 'built.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
json.dump(T, open(os.path.join(build.HERE, 'lines.json'), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
print(len(B), 'programs,', sum(len(v) for v in T.values()), 'texts changed')
