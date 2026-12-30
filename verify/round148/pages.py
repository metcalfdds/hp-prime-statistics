#!/usr/bin/env python3
"""pages.py [Name ...]: round 148, the changed texts that stand in a call written over several lines (a page of help: its title, its list of lines
and its last line). For each such call it finds the routine, the place of the text among the arguments, and the font and the room that the
routine gives it (a list is drawn line by line), and it prints each changed text that is wider than its room."""
import json, os, re, sys
NAMES = sys.argv[1:]; sys.argv = sys.argv[:1]
import build, fr
T = json.load(open(os.path.join(build.HERE, 'lines.json'), encoding='utf-8')); B = json.load(open(os.path.join(build.HERE, 'built.json'), encoding='utf-8')); bad = seen = 0


def drawn(L):
    "routine -> {argument: [(font, x, width)]}, for an argument that is drawn as it is and for a list that is drawn item by item"
    R = {}
    for n, (a, b, ps, _) in fr.routines(L).items():
        P_ = [p.strip() for p in ps.split(',')] if ps else []
        for l in L[a:b]:
            c = build.cut(l)[0]
            for m in re.finditer(r'(?<!\w)([A-Za-z_]\w*)\(', c):
                A, _e = build.args(c, m.end() - 1); A = [x.strip() for x in A]
                if not A: continue
                if m[1] == 'TEXTOUT_P':
                    o = 0 if len(A) > 1 and re.match(r'G\d$', A[1]) else -1
                    if len(A) < 5 + o or not A[4 + o].isdigit(): continue
                    q = re.match(r'(?:\w+\()?(\w+)(?:\((.*)\))?\)?$', A[0]); f = int(A[4 + o]); x = int(A[2 + o]) if A[2 + o].isdigit() else 0; w = A[6 + o] if len(A) > 6 + o else ''
                    for p in P_:
                        if re.search(r'(?<!\w)%s(?!\w)' % p, A[0]) and len(A[0]) < 40: R.setdefault(n, {}).setdefault(P_.index(p), []).append((f, x, min(318 - x, int(w)) if w.isdigit() else 318 - x))
                else:
                    for k, e in enumerate(A):                                  # an argument handed on to another routine
                        for p in P_:
                            if re.fullmatch(r'%s(\(\w+\))?' % p, e): R.setdefault(n, {}).setdefault(P_.index(p), []).append((m[1], k))
    for _ in range(4):
        for n in R:
            for k in list(R[n]):
                out = []
                for t in R[n][k]:
                    if isinstance(t[0], str): out += [z for z in R.get(t[0], {}).get(t[1], []) if z != t]
                    else: out.append(t)
                R[n][k] = list(dict.fromkeys(out))
    return R


for n in NAMES or list(build.OLD):
    L = open(os.path.join(build.REPO, B[n]['file']), encoding='utf-8').read().split('\n'); C = [build.cut(l)[0] for l in L]; D = drawn(L)
    new = {t for p in T[n] for t in p[1].split(' | ')}; i = 0
    while i < len(L):
        c = C[i]; m = None
        for m_ in re.finditer(r'(?<!\w)([A-Za-z_]\w*)\(', c):
            if m_[1] in D and build.args(c, m_.end() - 1)[1] is None: m = m_; break
        if not m: i += 1; continue
        j = i; s = c
        while build.args(s, m.end() - 1)[1] is None and j < i + 60 and j + 1 < len(L): j += 1; s += ' ' + C[j].strip()
        A = build.args(s, m.end() - 1)[0]
        for k, e in enumerate(A):
            for t in re.findall(r'"([^"]*)"', e):
                if t not in new: continue
                for z in D[m[1]].get(k, []):
                    if isinstance(z[0], str): continue
                    seen += 1; f, x, w = z
                    if fr.tw(t, f) > w: bad += 1; print('%-14s line %d %s, argument %d, font %d at %d: %d px, room %d | %s' % (n, i + 1, m[1], k + 1, f, x, fr.tw(t, f), w, t))
        i = j + 1
print(seen, 'changed texts measured in calls over several lines;', bad, 'too wide')
