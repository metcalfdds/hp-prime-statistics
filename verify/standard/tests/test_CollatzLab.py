"""test_CollatzLab.py -- the four-point standard (verify/standard/README.md) for CollatzLab_Claude. Reference: the rule followed again in Python."""
from kit_number import *
import statistics as ST
L = Lab('math-theory-claude/CollatzLab_Claude.txt', 'COLLATZLAB_CLAUDE', quiet=('CLCount',)); GO = [K(30)]; END = [K(4), P(5)]
def path(n):
    p = [n]
    while p[-1] != 1: p.append(3 * p[-1] + 1 if p[-1] % 2 else p[-1] // 2)
    return p
rng = random.Random(5); bad = []
for n in [1, 2, 3, 6, 27, 28, 97, 871, 77031, 837799, 704511, 999999, 1000000, 65536] + [rng.randint(1, 10 ** 6) for _ in range(12)]:
    p = path(n); pk = max(p); r = L.run(GO + [P(1), S(1), F(n), S(3), S(4)] + [S(2)] * (len(p) // 30) + [K(4)] + END, tmax=60); T = [txt(r, i) for i in pages(r)]; e = []
    h = T[2]
    if 'Start %s     Steps to reach 1: %s' % (fx(n, 0), fx(len(p) - 1, 0)) not in h or 'Peak %s at step %s     Odd steps: %s' % (fx(pk, 0), fx(p.index(pk), 0), fx(sum(v % 2 for v in p[:-1]), 0)) not in h: e.append(h[:3])
    v = {int(m[1].replace(',', '')): int(m[2].replace(',', '')) for t in T for z in t for m in [re.match(r'Step ([\d,]+): ([\d,]+)$', z)] if m}
    if r.err or [v.get(i) for i in range(len(p))] != p or [int(x) for x in r.G['CL_PATH']] != p: e.append(('list', r.err))
    if e: bad.append((n, e))
C.ok('One Number, 26 starts to 1,000,000: steps, peak and its place, odd steps, and the whole list', not bad, bad[:2])
def cost(ev): L.run(ev, tmax=60); return L.p.nst
a = cost(GO + [P(1), S(1), F(837799)] + END); b = cost(GO + [P(1), S(1), F(837799), K(20), K(33)] + END); C.ok('a key that does nothing costs nothing, also for 837,799', b - a < 60, b - a)
r = L.run(GO + [P(1), K(7), K(8), K(2), K(12), K(45), K(50), S(2)] + END); C.ok('the arrows, minus, plus and n+1 change n by 1 and 10', not r.err and r.G['CL_N'] == 28, r.G['CL_N'])
r = L.run(GO + [P(1), S(1), F(1), K(7), K(12), S(3), S(1), F(1000000), K(8), K(2), S(1), CANCEL] + END); C.ok('n stays from 1 to 1,000,000, and Cancel keeps it', not r.err and r.G['CL_N'] == 1000000)
C.ok('1: "it takes 0 steps"', has(r, '1 is already at 1, so it takes 0 steps.'))
big = max(max(path(n)) for n in (704511, 837799, 997823)); C.ok('no path below 1,000,001 passes 12 digits', big == 56991483520)
for n in (1, 2, 6, 7, 12, 27):
    p = path(n); r = L.run(GO + [P(2), F(n)] + [S(1)] * (len(p) - 1) + END, tmax=60); T = [' | '.join(txt(r, i)) for i in pages(r)][1:]; ok = not r.err and len(T) == len(p)
    for i, t in enumerate(T):
        c = p[i]; ok = ok and 'Step %d     Peak so far %s | %s' % (i, fx(max(p[:i + 1]), 0), fx(c, 0)) in t and ('Reached 1 after %d step%s. | The highest value was %s.' % (i, '' if i == 1 else 's', fx(max(p), 0)) if c == 1 else ('3 \xd7 %s + 1 | = %s ' if c % 2 else '%s \xf7 2 | = %s ') % (fx(c, 0), fx(p[i + 1], 0))) in t
    C.ok('Step by Step from %d: all %d steps' % (n, len(p) - 1), ok, r.err or '')
r = L.run(GO + [P(2), F(6), S(1), K(2), K(12), K(7), S(4), K(30), K(8), S(5), K(4)] + END); C.ok('Step by Step: only Next, Enter and Right take a step', not r.err and any('Step 3 ' in z for z in last(r)))
r = L.run(GO + [P(2), F(2), S(1), S(1), S(1), S(2), F(5), S(3), CANCEL, S(1)] + END); C.ok('Again, New, and Cancel in New', not r.err and any(z.startswith('Start 5     Step 1 ') for z in last(r)), last(r)[:2])
def rng_(a, b):
    s = [len(path(n)) - 1 for n in range(a, b + 1)]; m, md = ST.mean(s), ST.median(s); mx = max(s); k = s.count(mx)
    w = ['n = %s to %s  Mean %s  Median %s%s' % (fx(a, 0), fx(b, 0), fx(m, 1), fx(md, 1), '  SD ' + fx(ST.stdev(s), 1) if b > a else ''), 'Most steps: %d%s at n = %s   Fewest: %d' % (mx, '' if k == 1 else ' first', fx(a + s.index(mx), 0), min(s))]
    bw = max(1, (max(s) - min(s) + 20) // 20); c = {}
    for v in s: c[(v - min(s)) // bw] = c.get((v - min(s)) // bw, 0) + 1
    t = max(c.values()); w += ['Tallest bar: %d number%s.  The mean %s the median.' % (t, '' if t == 1 else 's', 'is above' if m > md else 'is below' if m < md else 'equals'), 'Across: steps, %d to %d (%d per bar).  Up: count.' % (min(s), max(s), bw)]
    return s, w
for a, b in ((1, 300), (6, 15), (1, 1), (27, 27), (1, 2), (99701, 100000), (100000, 100000), (54923, 55222), (2, 301), (100, 110), (1, 30), (5, 8)):
    s, w = rng_(a, b); r = L.run(GO + [P(3), F(a, b), S(2)] + END, tmax=60); t = last(r); C.ok('range %s to %s: every count, mean, median, SD, most, fewest, tallest bar' % (fx(a, 0), fx(b, 0)), not r.err and [int(x) for x in r.G['CL_TIMES']] == s and all(z in t for z in w), [z for z in w if z not in t] or r.err or '')
C.ok('6 to 15 has its mean above its median and is still skewed left, so "skewed right" is said nowhere', ST.mean(rng_(6, 15)[0]) > ST.median(rng_(6, 15)[0]) and sum((v - ST.mean(rng_(6, 15)[0])) ** 3 for v in rng_(6, 15)[0]) < 0 and 'skewed right' not in open(REPO + 'math-theory-claude/CollatzLab_Claude.txt').read().split('EXPORT CL_N')[1])
s = rng_(1, 300)[0]; C.ok('About: more than half under 35 steps, a second group at 90 to 125, 47.2, 29, 39.0, 127 from 231', sum(v < 35 for v in s) > 150 and 60 < sum(90 <= v <= 125 for v in s) and s.index(127) == 230)
r = L.run(GO + [P(3), F(1, 300), S(2), S(3), CANCEL, S(5), K(4)] + END); C.ok('New and Cancel keep the picture, and Help too', not r.err and any('Tallest bar: 50' in z for z in last(r)))
r = L.run(GO + [P(3), F(1000, 1299), P(5)], esc=2); C.ok('Esc stops the count and goes to the menu', not r.err and not r.left, r.err or '')
for q in ((0, 10), (-5, 5), (1.5, 10), (1, 10.5), (10, 9), (1, 301), (99990, 100001), (1e99, 1e99)):
    r = L.run(GO + [P(3), F(*q), F(1, 5)] + END); C.ok('range %s to %s: refused in words, asked again' % q, not r.err and len(r.msgs) == 1 and 'at most 300 numbers' in r.msgs[0] and any('n = 1 to 5' in z for z in last(r)), r.err or '')
r = L.run(GO + [P(3), F([1, 2], 5)] + END); C.ok('range: a list is not taken', not r.err and r.msgs == ['(field refused a list)'])
asks(L, 'One Number', GO + [P(1), S(1)], 1, 1000000, ['from 1 to 1,000,000'], END); asks(L, 'Step by Step', GO + [P(2)], 1, 1000000, ['from 1 to 1,000,000'], [P(5)], taken=END)
G0 = copy.deepcopy(L.G0)
for v in (0, -3, 2.5, 'x', [1, 2], 1e7): L.G0['CL_N'] = v; r = L.run(GO + [P(1)] + END); C.ok('CL_N set to %s from Home: the Lab starts at 27' % (v,), not r.err and r.G['CL_N'] == 27, r.err or ''); L.G0 = copy.deepcopy(G0)
H = lambda i, *f: L.run(GO + [P(i)] + list(f) + [S(5), K(4)] + END); C.ok('the reasons are in the help: 1,000,000, 300, the divisor of the SD', has(H(1), 'exact on this calculator.') and has(H(3, F(1, 5)), 'divisor n-1', 'one dot for each point across the picture.'))
r = L.run(GO + [P(4)] + [S(2)] * 5 + [S(1), K(4), P(5)]); C.ok('About: five pages', not r.err and has(r, '837,799 needs 524 steps', '56,991,483,520'))
layout(L); C.end()
