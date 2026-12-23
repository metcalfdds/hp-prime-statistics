"""test_PvsNPLab.py -- the four-point standard (verify/standard/README.md) for PvsNPLab_Claude. Reference: every group added up again in Python."""
from kit_number import *
L = Lab('math-theory-claude/PvsNPLab_Claude.txt', 'PVSNPLAB_CLAUDE', quiet=('PNSearch', 'PNTimes')); GO = [K(30)]; END = [K(4), P(5)]
EX = [12, 7, 31, 18, 25, 9, 40, 14, 22, 5]
def sums(it):
    s = [0]
    for v in it: s += [x + v for x in s]
    return s
grp = lambda g, n: [i + 1 for i in range(n) if g >> i & 1]; nl = lambda q: ', '.join(map(str, q))
rng = random.Random(3); PZ = [(EX, 100), (EX, 111), (EX, 3), ([3, 34, 4, 12, 5, 2], 9), ([1, 2, 3], 3), ([999] * 15, 14985), ([999] * 15, 14984), ([1, 1, 1], 1), (list(range(1, 16)), 120), ([5, 5, 5, 5], 10)] + [([rng.randint(1, 99) for _ in range(n)], rng.randint(1, 40 * n)) for n in range(3, 16)]
bad = []
for it, t in PZ:
    n = len(it); s = sums(it); a = [g for g, v in enumerate(s) if v == t]; L.fresh()
    for stop in (1, 0):
        v = [int(x) for x in L.f('PNSearch', list(it), t, stop)]; w = [a[0] + 1 if a and stop else 2 ** n, (1 if stop else len(a)) if a else 0, a[0] if a else -1, 0]
        if v != w: bad.append((it, t, stop, v, w))
C.ok('the search, %d puzzles of 3 to 15 items: groups tried, answers, first answer' % len(PZ), not bad, bad[:2])
for it, t in PZ[:9] + PZ[-3:]:
    n = len(it); s = sums(it); a = [g for g, v in enumerate(s) if v == t]; r = L.run(GO + [P(1), S(1), P(2), F(it), F(t), S(3), S(4)] + END, tmax=60); T = [' | '.join(txt(r, i)) for i in pages(r)]; N = fx(2 ** n, 0)
    ok = 'All: tried every one of the %s groups.' % N in T[-1] and ('First answer: group %s, items | %s.' % (fx(a[0], 0), nl(grp(a[0], n))) in T[-2] and 'tried %s of %s groups' % (fx(a[0] + 1, 0), N) in T[-2] and 'Groups that add up to %s: %d.' % (fx(t, 0), len(a)) in T[-1] and 'took %d number' % len(grp(a[0], n)) in T[-1] and [int(x) for x in r.G['PN_FOUND']] == grp(a[0], n) if a else 'No group adds up to %s.  The answer is No.' % fx(t, 0) in T[-1] and 'tried %s of %s groups' % (N, N) in T[-2] and 'number' not in T[-1].split('answer is No.')[1])
    C.ok('The Puzzle, %d items, target %s: %d answer%s, on the page' % (n, fx(t, 0), len(a), '' if len(a) == 1 else 's'), not r.err and ok, r.err or '')
bad = []
for q in ([1, 3, 4, 5, 8], [1], [10], list(range(1, 11)), [2, 1], [8, 5, 4, 3, 1]):
    r = L.run(GO + [P(1), S(2), F(q)] + END); t = last(r); v = sum(EX[i - 1] for i in q)
    if r.err or 'Your items: %s.' % nl(sorted(q)) not in t or not any(z.startswith('They add up to %d%s' % (v, ': that IS' if v == 100 else ', not 100')) for z in t): bad.append((q, t))
C.ok('Check: six groups, in any order, with their sums', not bad, bad)
for q in ([], [0], [11], [1, 1], [1.5], [-1], 3, 'ab', [1, [2, 3]]):
    r = L.run(GO + [P(1), S(2), F(q)] + END); C.ok('Check typed %s: refused in words' % (q,), not r.err and len(r.msgs) == 1 and 'from 1 to 10, each once' in r.msgs[0], r.err or r.msgs)
for q in ([1, 2], [1] * 16, [1, 2, 1000], [0, 1, 2], [1, 2.5, 3], [-1, 2, 3], [1, [2, 3], 4], [1, 'a', 2], 7, 'x', []):
    r = L.run(GO + [P(1), S(1), P(2), F(q)] + END); C.ok('own items %s: refused in words, the old puzzle stays' % (q if len(str(q)) < 30 else '1, sixteen times',), not r.err and not r.left and len(r.msgs) == 1 and '3 to 15 whole numbers, each from 1 to 999' in r.msgs[0] and r.G['PN_ITEMS'] == EX, r.err or r.msgs)
asks(L, 'random items', GO + [P(1), S(1), P(1)], 3, 15, ['whole number of items from 3 to 15'], END); asks(L, 'target', GO + [P(1), S(1), P(4)], 1, 15000, ['from 1 to 15,000'], END)
r = L.run(GO + [P(1), S(1), P(2), F([1, 2, 3]), CANCEL] + END); C.ok('Cancel at the target keeps the old items too', not r.err and r.G['PN_ITEMS'] == EX and r.G['PN_TARGET'] == 100)
r = L.run(GO + [P(1), S(1), NOPICK] + END); C.ok('Esc in the New menu changes nothing', not r.err and r.G['PN_ITEMS'] == EX)
bad = []
for seed in range(1, 41):
    n = 3 + seed % 13; r = L.run(GO + [P(1), S(1), P(1), F(n)] + END, seed=seed); it = r.G['PN_ITEMS']
    if r.err or len(it) != n or not all(1 <= v <= 99 for v in it) or r.G['PN_TARGET'] not in sums(it) or r.G['PN_TARGET'] < 1: bad.append((seed, it))
C.ok('random items: 40 puzzles, each has an answer', not bad, bad[:2])
for it, t in (([1, 2, 3], 3), ([1, 2, 3], 7), ([5, 5, 5, 5], 10), ([1, 1, 1], 3)):
    s = sums(it); n = len(it); a = [g for g, v in enumerate(s) if v == t]; ev = []; g = 0
    while g < len(s) - 1: ev.append(S(2) if s[g] == t else S(1)); g += 1
    r = L.run(GO + [P(1), S(1), P(2), F(it), F(t), K(4), P(2)] + ev + END); T = [' | '.join(txt(r, i)) for i in pages(r)][-len(s):]
    ok = all('Group %d in binary: | %s' % (g, format(g, '0%db' % n)) in x and '= %d' % s[g] in x and ('Match!  Answer %d, after %d tries.' % (a.index(g) + 1, g + 1) in x if s[g] == t else ('Tried all %d groups: %s' % (len(s), 'no answer.' if not a else '%d answer%s.' % (len(a), '' if len(a) == 1 else 's')) in x if g == len(s) - 1 else ('Too small' if s[g] < t else 'Too big') in x)) for g, x in enumerate(T))
    C.ok('Watch the Search, items %s, target %d: every group, its sum and the last sentence (%d answers)' % (nl(it), t, len(a)), not r.err and ok, r.err or '')
r = L.run(GO + [P(2), K(2), K(12), TAP(200, 230), S(1), K(30), K(8), S(5), K(4)] + END); C.ok('Watch: only Next, Enter and Right go on', not r.err and any('Tried 4 of 1,024' in z for z in last(r)), [z for z in last(r) if 'Tried' in z])
r = L.run(GO + [P(1), S(4)] + END, esc=1); C.ok('Esc stops a search: the page says how many groups were tried, not No', not r.err and 'Stopped after 512 of 1,024 groups.' in last(r) and any('so far' in z for z in last(r)))
r = L.run(GO + [P(1), S(1), P(4), F(1), S(4)] + END, esc=1); C.ok('  the same with no answer among them', not r.err and 'No answer among those.  The rest were not tried.' in last(r))
r = L.run(GO + [P(3), S(4)] + END, tmax=60); t = ' | '.join(last(r)); m = [float(x) for x in r.G['PN_TIMES']]; X = [8, 10, 12, 14]; Y = [math.log10(v) for v in m[2:]]; b = (sum(x * y for x, y in zip(X, Y)) - 4 * 11 * sum(Y) / 4) / (sum(x * x for x in X) - 4 * 121)
C.ok('Time It: six times, the least-squares factor of the last four, near 2', not r.err and len(m) == 6 and 'multiplies the time by %s.' % fx(10 ** b, 2) in t and abs(10 ** b - 2) < .06 and all(z in t for z in ('16,384', '1,024')), fx(10 ** b, 2))
r = L.run(GO + [P(3), S(4), S(2)] + END, esc=2, tmax=60); C.ok('Esc stops Time It, and no half table is shown', not r.err and r.G['PN_TIMES'] == [])
r = L.run(GO + [P(3), S(2)] + END); t = last(r); U = {'1 microsecond': 1e-6, '1 millisecond': 1e-3, '1.1 seconds': 1.1, '18 minutes': 1080, '13 days': 13 * 86400, '37 years': 37 * 31557600, '37,000 years': 37e3 * 31557600, '38 million years': 38e6 * 31557600, '40 trillion years': 40e12 * 31557600}
C.ok('the table: 2^n at 1 billion a second, nine rows', all(abs(U[t[t.index(str(n)) + 2]] / (2 ** n / 1e9) - 1) < .05 for n in (10, 20, 30, 40, 50, 60, 70, 80, 100)))
G0 = copy.deepcopy(L.G0)
for it, t in (([1, 2], 3), ('x', 5), ([1, 2, 3], 'a'), ([1, 2, 3], -4)):
    L.G0['PN_ITEMS'], L.G0['PN_TARGET'] = it, t; r = L.run(GO + [P(1), S(3), K(4), P(2), S(1)] + END); C.ok('from Home, items %s and target %s: the Lab still runs' % (it, t), not r.err, r.err or ''); L.G0 = copy.deepcopy(G0)
H = lambda i: L.run(GO + [P(i), S(5), K(4)] + END); C.ok('the reasons are in the help: 15 items, binary, the average of short searches', has(H(1), '15 make 32,768 groups, and one more would') and has(H(2), '1 means', 'The last digit is item 1') and has(H(3), 'ones are repeated for 0.3 s, and you see their average.'))
r = L.run(GO + [P(4)] + [S(2)] * 6 + [S(1), K(4), P(5)]); C.ok('About: six pages', not r.err and has(r, 'after 158 of 1,024 tries', '12 different groups work'))
print('Round 127: the small faults of the Virtual Calculator check')
r = L.run(GO + [P(1), S(1), P(2), F([5, 5, 5, 5]), F(10), K(4), P(2)] + [K(30), K(8)] * 7 + [K(30)] + END); C.ok('Enter and Right go on after a match, to the end', not r.err and any('Tried all 16 groups: 6 answers.' in t for t in last(r)), (r.err, last(r)[-4:]))
layout(L); C.end()
