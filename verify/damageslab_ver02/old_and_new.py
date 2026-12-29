#!/usr/bin/env python3
"""old_and_new.py -- does DamagesLab beta ver02 differ from beta ver01 in its words only?

1. The code: each text between quotes and each comment is taken out of both files.  The lines that are left must be the same, apart from
   the Help pages, whose number of lines follows the words, and from djChg, the one routine that beta ver02 mends.
2. The same keys, taps and typed numbers go into both programs, in the second runner (verify/standard/tests/kit_lab.py).  Both must keep the
   same list DMG_VALS and give back the same line, show the same dollars in the same order on every page outside Help, draw the
   same bars, lines and boxes, and score each quiz the same.

Nothing here is device evidence.      python3 verify/damageslab_ver02/old_and_new.py"""
import io, os, random, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); os.chdir(REPO)
sys.path.insert(0, 'verify/standard/tests')
from kit_lab import Lab, K, S, P, F, TAP, CANCEL, pages, txt  # noqa: E402
OLD = 'verify/damageslab_ver01/DamagesLab_beta_ver01.txt'
NEW = next(p for p in (d + '/DamagesLab_beta_ver02.txt' for d in ('candidates', 'programs', 'verify/damageslab_ver02')) if os.path.exists(p))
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
say('the code differs only in the Help pages (djHlpPg), the lines of the questions (djQSet) and djChg', [n for n in diff if n not in ('djHlpPg', 'djQSet', 'djChg')])
say('  and djChg has one line more, and no other change', [] if [l for l in b['djChg'] if l not in a['djChg']] == ['  IF chB == djL THEN RETURN ""; END;'] and len(b['djChg']) == len(a['djChg']) + 1 else b['djChg'])

A, B = Lab(OLD, 'DAMAGESLAB'), Lab(NEW, 'DAMAGESLAB'); rng = random.Random(26)
E1 = [K(30)]; OUT = [K(4), K(4)]; M = lambda n: [S(6), P(n)]; CASE = lambda *c: [S(2), F(*c)]
BASE = [(50000, 20, 3, 5), (50000, 1, 3, 5), (50000, 20, 4, 4), (50000, 20, -5, 5), (50000, 20, 3, 0), (50000, 20, 0, 5), (50000, 20, 3, 15), (50000, 40, 3, 5), (50000, 25, 3, 5), (1000, 1, -5, 15), (500000, 50, 10, 0)]
CS = [(c, T) for c in BASE for T in (0, 1, 2)] + [((rng.randint(1000, 500000), rng.randint(1, 50), rng.randint(-5000, 10000) / 1000, rng.randint(0, 15000) / 1000), rng.randint(0, 2)) for _ in range(20)]
KEYS = lambda n: [rng.choice([K(2), K(12), K(7), K(8), TAP(rng.randint(0, 319), rng.randint(0, 205))]) for _ in range(n)]
def nums(r, i):
    "the dollars of a page in the order in which they are drawn; one new fixed sentence has a $0 of its own"
    t = ' '.join(txt(r, i)).replace('The last payment leaves $0.', ''); return re.findall('\\$[\\d,]*\\d(?: million)?', t)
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
say('%d cases (the first one with one input changed at a time, and 20 at random), each at the three times of payment or at one of them, with two experts and keys and taps at random: the same DMG_VALS and returned line, and on each of %d pages of %d kinds the same dollars in the same order and the same bars, lines and boxes' % (len(CS), n, len(kinds)), bad[:2])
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
p, q = both(E1 + CASE(50000, 1, 3, 5) + M(2) + [S(3), K(4), S(3)] + OUT); line = lambda r: [t for t in txt(r, pages(r)[-2]) if 'oint more' in t or '+1 percentage' in t]
print('      one year, paid at its start:  beta ver01 %s' % line(p)); print('                                    beta ver02 %s' % line(q))
say('one year of pay at the start of the year: beta ver01 wrote "up 0.0%" twice, beta ver02 writes "no change" twice', [] if [t.endswith('up 0.0%.') for t in line(p)] == [True] * 2 and [t.endswith('$50,000, no change.') for t in line(q)] == [True] * 2 else [line(p), line(q)])
sys.exit(wrong > 0)
