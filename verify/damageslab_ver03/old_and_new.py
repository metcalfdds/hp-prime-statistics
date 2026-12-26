#!/usr/bin/env python3
"""old_and_new.py -- does DamagesLab beta ver03 differ from beta ver02 only where it should?

1. The code: each text between quotes and each comment is taken out of both files.  The lines that are left must be the same, apart from
   the Help pages, whose number of lines follows the words, the lines of the questions, and djQDraw, which has a line of its own for question 3.
2. The words: outside Help 5, 7, 8 and 10 (the version), the third question, its header and the version, every text of both files is the same.
3. The same keys, taps and typed numbers go into both programs, in the second runner (verify/standard/tests/kit_lab.py).  Both must keep the
   same list DMG_VALS and give back the same line, show the same texts on every page outside Help and the quiz, draw the same bars, lines and
   boxes, and score each quiz the same.

Nothing here is device evidence.      python3 verify/damageslab_ver03/old_and_new.py"""
import io, os, random, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); os.chdir(REPO)
sys.path.insert(0, 'verify/standard/tests')
from kit_lab import Lab, K, S, P, F, TAP, CANCEL, pages, txt  # noqa: E402
OLD = 'verify/damageslab_ver02/DamagesLab_beta_ver02.txt'
NEW = next(p for p in (d + '/DamagesLab_beta_ver03.txt' for d in ('candidates', 'programs', 'verify/damageslab_ver03')) if os.path.exists(p))
wrong = 0
def say(name, bad):
    global wrong; wrong += bool(bad); print(('FAIL ' if bad else 'PASS ') + name + ('   ' + str(bad)[:900] if bad else ''), flush=True)

def bones(p):
    t = io.open(p, encoding='utf-8').read(); out = {}; name = ''
    for l in t.split('\n'):
        l = re.sub(r'"[^"]*"', '""', l).split('//')[0].rstrip(); l = re.sub(r'\b(djMn|djTi|djDv|djQu)\b', '""', l)
        while True:
            n = re.sub(r'""\s*\+\s*""', '""', l)
            if n == l: break
            l = n
        m = re.match(r'(?:EXPORT )?(\w+)\(.*\)$', l); name = m.group(1) if m else name
        if l.strip(): out.setdefault(name, []).append(l)
    return out
a, b = bones(OLD), bones(NEW); diff = [n for n in a if a[n] != b.get(n)]
say('the %d routines have the same names in the same order' % len(a), [] if list(a) == list(b) else list(set(a) ^ set(b)))
say('the code differs only in the Help pages (djHlpPg), the lines of the questions (djQSet) and djQDraw', [n for n in diff if n not in ('djHlpPg', 'djQSet', 'djQDraw')])
new = [l.strip() for l in b['djQDraw']]; old = [l.strip() for l in a['djQDraw']]; k = new.index('IF qdN == 3 THEN')
say('  and djQDraw has the choice of one line for question 3, and no other change', [] if new[k:k + 5] == ['IF qdN == 3 THEN', 'djSay("", 33, djGRAY);', 'ELSE', 'djSay("", 33, djGRAY);', 'END;'] and new[:k] + [new[k + 1]] + new[k + 5:] == old else new)

A, B = Lab(OLD, 'DAMAGESLAB'), Lab(NEW, 'DAMAGESLAB'); rng = random.Random(26)
E1 = [K(30)]; OUT = [K(4), K(4)]; M = lambda n: [S(6), P(n)]; CASE = lambda *c: [S(2), F(*c)]
BASE = [(50000, 20, 3, 5), (50000, 1, 3, 5), (50000, 20, 4, 4), (50000, 20, -5, 5), (50000, 20, 3, 0), (50000, 20, 0, 5), (50000, 20, 3, 15), (50000, 40, 3, 5), (50000, 25, 3, 5), (1000, 1, -5, 15), (500000, 50, 10, 0)]
CS = [(c, T) for c in BASE for T in (0, 1, 2)] + [((rng.randint(1000, 500000), rng.randint(1, 50), rng.randint(-5000, 10000) / 1000, rng.randint(0, 15000) / 1000), rng.randint(0, 2)) for _ in range(20)]
KEYS = lambda n: [rng.choice([K(2), K(12), K(7), K(8), TAP(rng.randint(0, 319), rng.randint(0, 205))]) for _ in range(n)]
def nums(r, i):
    "every text of a page, in the order in which it is drawn"
    return txt(r, i)
def shapes(r, i): return [q for q in r.screens[i][1] if q[0] in 'RL']
def both(ev, **k): return A.run(ev, **k), B.run(ev, **k)
bad, n, kinds = [], 0, set()
for (c, T) in CS:
    x, y = (rng.randint(-5, 10), rng.randint(0, 15)), (rng.randint(-5, 10), rng.randint(0, 15))
    ev = E1 + CASE(*c) + M(2) + [S(T + 1), K(4), S(1), S(1), F(*x), S(2), F(*y), K(4), S(3)] + [K(4), S(4), S(2), S(4), K(4)] + M(3) + [K(4)] + KEYS(4) + [S(3)] + KEYS(3) + OUT
    p, q = both(ev)
    if p.err or q.err or p.left != q.left or p.G['DMG_VALS'] != q.G['DMG_VALS'] or p.ret != q.ret or len(pages(p)) != len(pages(q)): bad.append((c, T, p.err, q.err, p.ret, q.ret)); continue
    for i, j in list(zip(pages(p), pages(q)))[1:]:
        n += 1; kinds.add(txt(p, i)[0])
        if nums(p, i) != nums(q, j) or shapes(p, i) != shapes(q, j): bad.append((c, T, txt(p, i)[0], nums(p, i), nums(q, j)))
say('%d cases (the first one with one input changed at a time, and 20 at random), each at the three times of payment or at one of them, with two experts and keys and taps at random: the same DMG_VALS and returned line, and on each of %d pages of %d kinds the same texts and the same bars, lines and boxes' % (len(CS), n, len(kinds)), bad[:2])
bad = []
for sd in range(1, 13):
    A.p.ticks = B.p.ticks = sd; ans = [rng.randint(1, 3) for _ in range(6)]; ev = E1 + M(4) + sum(([S(g), S(4)] for g in ans[:5]), []) + [S(ans[5])] + OUT; p, q = both(ev, seed=sd)
    if p.err or q.err or p.G['DJQO'] != q.G['DJQO'] or p.G['DMG_VALS'] != q.G['DMG_VALS'] or p.ret != q.ret or p.G['DJQN'] != 6: bad.append((sd, p.ret, q.ret))
A.p.ticks = B.p.ticks = 0; say('12 quizzes with the same answers at random: the same order of questions, the same score, the same list', bad[:2])
bad = []
for e in ([S(2), CANCEL], CASE(999, 20, 3, 5), CASE(50000, 20.5, 3, 5), CASE(50000, 20, 11, 5), CASE(50000, 20, 3, -1), CASE(50000, 20, 3.12345, 5.6789), [S(1), S(1), F(50, 5), S(2), CANCEL, K(4)]):
    p, q = both(E1 + e + [K(4)])
    if p.err or q.err or p.G['DMG_VALS'] != q.G['DMG_VALS'] or len(p.msgs) != len(q.msgs): bad.append((e, p.msgs, q.msgs))
say('Cancel, five entries that are refused and one that is rounded: the same list and as many messages', bad[:2])
p, q = both(E1 + [S(5)] + [K(8)] * 10 + [K(4)]); hp = [txt(p, i) for i in pages(p)[2:-1]]; hq = [txt(q, i) for i in pages(q)[2:-1]]
say('of the 10 Help pages only 5, 7, 8 and 10 have changed, and on page 10 only the version', [] if len(hp) == len(hq) == 10 and [i + 1 for i in range(10) if hp[i] != hq[i]] == [5, 7, 8, 10] and [t.replace('ver03', 'ver02') for t in hq[9]] == hp[9] else [i + 1 for i in range(10) if hp[i] != hq[i]])
OWN = 'Year-end pay. Compare two pairs of equal rates.'; ALL = 'Year-end pay. Default rates are 3% growth and 5% discount.'; bad = []; places = set()
for sd in range(1, 25):
    A.p.ticks = B.p.ticks = sd; p, q = both(E1 + M(4) + [S(1), S(4)] * 5 + [S(1)] + OUT, seed=sd); od = [int(z) for z in q.G['DJQO']]; places.add(od.index(3))
    qp, qq = [[t for t in (txt(r, i) for i in pages(r)) if t[0].startswith('What Happens')] for r in (p, q)]
    for i, (x, y) in enumerate(zip(qp, qq)):
        n = od[i // 2]
        if (OWN in y, ALL in y) != ((True, False) if n == 3 else (False, True)) or ALL not in x or (n != 3 and x != y): bad.append((sd, i, n, x, y))
    if len(qp) != 12 or len(qq) != 12: bad.append((sd, len(qp), len(qq)))
A.p.ticks = B.p.ticks = 0; say('24 quizzes in other orders: question 3 has its own line above it, before and after the answer, wherever it comes (places %s); the five other questions are as they were, letter for letter' % ', '.join(str(z + 1) for z in sorted(places)), bad[:1] + ([] if len(places) == 6 else ['places', places]))
sys.exit(wrong > 0)
