#!/usr/bin/env python3
"""record.py: what build.py made, as data. built.json: for each program the old file, the new one, the version and the number of changed lines.
lines.json: for each program every text of its screens that changed, as [the old text, the new text] (for the tests, and for the books and pages
that quote a line of a screen). Run it after build.py."""
import json, os, re, sys
sys.argv = sys.argv[:1]
import build
B = {}; T = {}
for n in build.OLD:
    raw = build.git('show', build.BASE + ':' + build.OLD[n]).replace('\r\n', '\n').split('\n'); L = list(raw); r = build.build(n, True)
    build_ch = []; H = None
    # the same steps as build(), kept line by line
    new = list(raw); ch, miss = build.reword(n, new); assert not miss, (n, miss)
    import difflib
    a = [build.cut(l)[0] for l in raw]; b = [build.cut(l)[0] for l in new]; P = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal': continue
        x = [t for l in a[i1:i2] for t in re.findall(r'"([^"]*)"', l)]; y = [t for l in b[j1:j2] for t in re.findall(r'"([^"]*)"', l)]
        for t2, k1, k2, m1, m2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if t2 == 'equal': continue
            if k2 - k1 == m2 - m1: P += [[p, q] for p, q in zip(x[k1:k2], y[m1:m2])]
            else: P.append([' | '.join(x[k1:k2]), ' | '.join(y[m1:m2])])
    seen = []; [seen.append(p) for p in P if p not in seen]; T[n] = seen
    v = r['file'][-6:-4] if '_beta_ver' in r['file'] else None
    if v is None:
        src = open(os.path.join(build.REPO, r['file']), encoding='utf-8').read(); v = re.search(r'// Version (\d\.\d+), ', src)[1]
    B[n] = dict(old=r['old'], file=r['file'], version=('beta ver' + v) if len(v) == 2 else v, lines=r['lines'], main=n in build.MAIN)
json.dump(B, open(os.path.join(build.HERE, 'built.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
json.dump(T, open(os.path.join(build.HERE, 'lines.json'), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
print(len(B), 'programs,', sum(len(v) for v in T.values()), 'texts changed')
