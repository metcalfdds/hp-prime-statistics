"""test_MontyLab.py -- the four-point standard (verify/standard/README.md) for MontyLab. References: the exact probabilities with fractions over every car, pick and choice of the host; the chart and every count again from the games themselves."""
from fractions import Fraction as Q
from kit_number import *
L = Lab('programs/MontyLab_beta_ver07.txt', 'MONTYLAB'); D = S; E_ = K(4); DR = {}; HOST = []
for k in ('mhDraw', 'mhManyDraw', 'mhManyRun', 'mhNew'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
def host(f, p, c): v = f(p, c); HOST.append((int(p), int(c), int(v))); return v
L.wrap('mhHost', host)
def run(ev, end=(E_,), **k): DR.clear(); HOST.clear(); return L.run([K(1)] + ev + list(end), tmax=40, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
SET = lambda know=1, n=3, s=0: [D(6), P(4), P(2 - know), F(n, s)]
W = [K(33)] * 8
def door(n, i): s = 300 // n; w = min(72, s - 8); return TAP(10 + s * (i - 1) + (s - w) // 2 + w // 2, 80)
def pg(r, w): return next(([mi(t) for t in txt(r, i)] for i in reversed(pages(r)) if any(w in t for t in txt(r, i)[:2])), [])
shr = lambda k, n: 'none yet' if n == 0 else '%s of %s (%s%%)' % ('{:,}'.format(k), '{:,}'.format(n), fx(100 * k / n, 1))
print('1. The exact probabilities')
def exact(n, know):
    stay = sw = shown = Q(0)
    for car in range(n):
        o = [i for i in range(1, n)]; ways = [(car, Q(1))] if know and car else [(i, Q(1, n - 1)) for i in o]      # you pick door 0
        for left, p in ways:
            p *= Q(1, n)
            if car == 0: stay += p
            elif left == car: sw += p
            else: shown += p
    return stay / (stay + sw), sw / (stay + sw), shown
q = []
for n in range(3, 11):
    for know in (1, 0):
        L.fresh(init='mhInit'); L.p.G.update(MHN=n, MHKNOW=know); e = L.f('mhExact'); a, b, c = exact(n, know)
        if (Q(e[0]), Q(e[1])) != (a, b) or abs(float(e[2]) - a) + abs(float(e[3]) - b) > 1e-11 or c != (0 if know else Q(n - 2, n)): q.append((n, know, e))
C.ok('staying and switching for 3 to 10 doors and both hosts, over every case; the guessing host shows the car (n \u2212 2)/n of the time', not q, q)
print('2. The games')
q = []
for know in (1, 0):
    for n in (3, 4, 7, 10):
        for s in range(1, 7):
            for ch in (1, 2):
                pick = 1 + s % n; r = run(SET(know, n, s) + [door(n, pick), D(ch)]); G = r.G; car, left, st = int(G['MHCAR']), int(G['MHLEFT']), int(G['MHST']); T = [mi(t) for t in last(r)]
                if bad(r): q.append((know, n, s, bad(r))); continue
                if st == 1:                   # the host showed the car, and soft key 1 was Next
                    if know or [float(x) for x in G['MH_VALS']] != [0, 0, 0, 0, 0, 1]: q.append(('next', know, G['MH_VALS']))
                    continue
                if int(G['MHPICK']) != pick or left == pick or not 1 <= left <= n or (know and car not in (pick, left)): q.append(('host', know, n, s, car, left))
                if car not in (pick, left):
                    if st != 3: q.append(('state', st))
                    if ch == 2 and "This game does not count, because the host showed the car." not in T: q.append((T, 'shown'))
                    if [float(x) for x in G['MH_VALS']] != [0, 0, 0, 0, 0, 1]: q.append(('vals', G['MH_VALS']))
                    continue
                end_ = pick if ch == 1 else left; won = end_ == car; a = ('You stayed with door ' if ch == 1 else 'You switched to door ') + str(end_) + (', and you won the car.' if won else ', and you got a goat.')
                w = [a, 'The car was behind door %d, and the host left door %d closed.' % (car, left), 'When staying wins a game, switching loses it, and the reverse.', 'Won: staying %d of %d, switching %d of %d.' % (won * (ch == 1), ch == 1, won * (ch == 2), ch == 2)]
                q += [(z, T) for z in w if z not in T]
                if [float(x) for x in G['MH_VALS']] != [1, ch == 1, won * (ch == 1), ch == 2, won * (ch == 2), 0]: q.append(('vals', G['MH_VALS']))
C.ok('96 games: the host, the end, the score and MH_VALS', not q, q[:3])
r = run(SET(1, 3, 4) + [door(3, 1), door(3, 1)]); a = int(r.G['MHRS']); r = run(SET(1, 3, 4) + [door(3, 1)]); l = int(r.G['MHLEFT']); r = run(SET(1, 3, 4) + [door(3, 1), door(3, l)]); C.ok('a tap on your door stays, a tap on the other closed door switches', a == 1 and r.G['MHRC'] == 1)
r = run(SET(1, 3, 4) + [door(3, 1), door(3, 5 - l)]); C.ok('a tap on the open door does nothing', not bad(r) and r.G['MHRG'] == 0)
ev = []; 
for i in range(5): ev += [door(3, 1 + i % 3), D(1 + i % 2), D(1)]
r = run(SET(1, 3, 11) + ev[:-1] + [D(3), K(1)]); v = [int(float(x)) for x in r.G['MH_VALS']]; T = pg(r, 'your record'); C.ok('the record of 5 games', not bad(r) and v[0] == 5 and 'Games that counted: 5' in T and shr(v[2], v[1]) in T and shr(v[4], v[3]) in T, (v, T)); C.ok('Record before the first game: a sentence', 'No game has been decided yet' in run([D(3)]).msgs[0])
print('3. The seed')
def cars(pick, n=3, s=42, mid=()):
    o = []
    for i in range(4): r = run(SET(1, n, s) + sum(([door(n, pick(k)), D(1 + k % 2)] + list(mid) + [D(1)] for k in range(i)), [])); o.append(None if bad(r) else int(r.G['MHCAR']))
    return o
a = cars(lambda k: 1); C.ok('seed 42: the car of 4 games is the same whatever door was picked', a == cars(lambda k: 2) == cars(lambda k: 3) == cars(lambda k: 1 + k % 3) and None not in a, a); C.ok('and with a look at Many after each game', cars(lambda k: 1, mid=[D(4)] + W + [E_]) == a)
b = cars(lambda k: 1, 10, 7); C.ok('10 doors, seed 7: the same', b == cars(lambda k: 1 + 3 * k, 10, 7)); C.ok('another seed gives other games', any(cars(lambda k: 1, 10, s) != b for s in (8, 9)))
x = run(SET(1, 3, 5) + [D(4)] + W); y = run(SET(1, 3, 5) + [D(4)] + W + [D(1)] + W); C.ok('Again with a seed plays other games', (x.G['MHMS'], x.G['MHMY']) != (y.G['MHMS'], y.G['MHMY'])); r = run(SET(1, 10, 5) + SET(1, 10, 0) + [D(6), P(1)]); C.ok('seed 0 after a seed', not bad(r) and r.G['MHSEED'] == 0)
print('4. Many games')
q = []
for know, n, k in ((1, 3, 1000), (0, 3, 1000), (1, 10, 200), (0, 10, 10), (0, 5, 300)):
    r = run(SET(know, n, 3) + [D(4)] + W + [D(2), F(k)] + W); H = HOST[-k:]; G = r.G; T = pg(r, 'Many games'); a, b, _ = exact(n, know); cnt = [(p, c, l) for p, c, l in H if c in (p, l)]; st = sum(p == c for p, c, l in cnt); sh = k - len(cnt)
    if bad(r): q.append(bad(r)); continue
    for w in ('Always switching won: ' + shr(len(cnt) - st, len(cnt)), 'Always staying won: ' + shr(st, len(cnt)), 'The exact probabilities: switching %s, staying %s.' % (('%d/%d' % (n - 1, n), '1/%d' % n) if know else ('1/2', '1/2')), 'Every game counted, because the host never shows the car.' if know else 'The host showed the car in 1 game, which did not count.' if sh == 1 else 'The host showed the car in %s games, and those did not count.' % '{:,}'.format(sh)):
        if w not in T: q.append((know, n, w, T))
    run_ = 0; tot = 0; want = {}
    for i, (p, c, l) in enumerate(H, 1):
        if c in (p, l): tot += 1; run_ += p == c
        want[i] = run_ / tot if tot else None
    if any(abs(float(y) - want[int(x)]) > 1e-9 for x, y in zip(G['MHMX'], G['MHMY'])): q.append('chart')
C.ok('five settings: both counts, the exact fractions, the games not counted, the points of the chart', not q, q[:2])
r = run([D(4)] + W + [D(2), F(10000)] + W * 4); C.ok('10,000 games: staying near 1/3', not bad(r) and abs(int(r.G['MHMS']) / 10000 - 1 / 3) < .02)
for v in (9, 10001, 10.5, 1E99, -5): r = run([D(4)] + W + [D(2), F(v), CANCEL]); C.ok('Many, %s games: refused in words, the form comes back, nothing changed' % v, r.err is None and not r.left and len(r.msgs) == 1 and 'from 10 to 10,000' in r.msgs[0] and r.G['MHMK'] == 1000 and DR['mhManyRun'] == 1, r.msgs or r.err)
print('5. The settings, the menu, help and the words')
for v, w in (((2, 0), 'from 3 to 10'), ((11, 0), 'from 3 to 10'), ((3.5, 0), 'from 3 to 10'), ((1E99, 0), 'from 3 to 10'), ((3, -1), 'from 0 to 9,999'), ((3, 10000), 'from 0 to 9,999'), ((3, .5), 'from 0 to 9,999')):
    r = run([D(6), P(4), P(2), F(*v), F(4, 9)]); C.ok('Settings %s, %s: refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and (r.G['MHN'], r.G['MHSEED'], r.G['MHKNOW']) == (4, 9, 0), r.msgs or r.err)
C.ok('a list is not taken by a number field', run([D(6), P(4), P(1), F([1, 2], 0)]).msgs[:1] == ['(field refused a list)'])
G1 = [door(3, 1), D(1)]
r = run(G1 + [D(6), P(5), NOPICK]); C.ok('Clear the record, left with Esc: kept', not bad(r) and r.G['MHRG'] == 1 and has(r, 'The record was kept.')); r = run(G1 + [D(6), P(5), P(2)]); C.ok('No, keep it', r.G['MHRG'] == 1); r = run(G1 + [D(6), P(5), P(1)]); C.ok('Yes, clear 1 game', not bad(r) and r.G['MHRG'] == 0 and has(r, 'The record is empty') and any('Yes, clear 1 game' in str(s) for s in r.screens)); r = run([D(6), P(5)]); C.ok('an empty record is not asked about', not bad(r) and has(r, 'The record is empty'))
r = run([door(3, 1), D(6), P(1)]); C.ok('Next game in the middle of one: said so', has(r, 'That game was put away, not decided and not scored.') and r.G['MHST'] == 1); r = run([K(33), D(1), D(2), TAP(100, 170)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR['mhDraw'] == 1, DR)
for ev, p in (([], 1), (G1, 2), (SET(0, 3, 1), 3)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/6' % p))
r = run([D(4)] + W + [D(5), E_]); C.ok('Help on Many opens at page 4', not bad(r) and has(r, 'help 4/6') and DR['mhManyRun'] == 1); r = run([D(5)] + [K(8)] * 5 + [K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/6', ' '.join(txt(r, i)[0] for i in pages(r))) == list('1234565'))
C.ok('help 5: the answer depends on what the host must do; the opening page: what to do', has(r, 'that the answer depends on what the host must do.', 'always offers the switch.', 'Stay with your door or switch?', 'Teaching aid only. Not validated for clinical, forensic, or legal use.'))
r = run(G1 + [D(6), P(7)], end=()); C.ok('the words of the end', r.ended and re.fullmatch(r'MontyLab: 1 game; won staying [01] of 1, switching 0 of 0; see MH_VALS', r.ret) is not None, r.ret)
layout(L); C.end()
