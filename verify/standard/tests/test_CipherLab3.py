"""test_CipherLab3.py -- the four-point standard (verify/standard/README.md) for CipherLab3_Claude. References: trial division, Pollard's walk, the tail and the loop, d, the fitted lines and their intervals worked out again here with Python and NumPy. The CAS, hpprime and the clock are stand-ins (kit_cipher.py); the program's own MicroPython text runs in Python."""
import numpy as np
from kit_cipher import *
FILE = REPO + 'cipherlab/CipherLab3_Claude.txt'; L = Lab(FILE, 'CIPHERLAB3_CLAUDE'); D = S; E_ = K(4); DR = [0]; KEYDOWN = [None]
def extra(t):
    if t == 'GETKEY':
        if KEYDOWN[0] is not None:
            KEYDOWN[0] -= 1
            return 30 if KEYDOWN[0] < 0 else -1
        return -1
    raise KeyError(t)
ST = hook(L, 'C3', 'c3Py', FILE, extra); CASMAX = [76]; ST.cas.fail = lambda c: c.startswith('ifactors(') and int(c[9:-1]).bit_length() > CASMAX[0]
L.wrap('C3Title', lambda f, *a: DR.__setitem__(0, DR[0] + 1) or f(*a)); TRIALP = L.p.ns['f_C3TRIALP']
def ppl_(f, s, give):                          # PPL's own loop is checked by itself below; here its result comes with a time of 0.004 ms a try
    n = int(s); q = next((k for k in range(3, 1000001, 2) if n % k == 0), n); tr = (q - 1) // 2; ms = tr * .004; L.p.ticks += 50; k = 1
    if ms > give: return ['0', int(give / .004), give, 1, 0]
    while ms * k < 25 and k < 16384: k *= 4
    return [str(q), tr, max(1, round(ms * k)), k, 1]
L.wrap('C3RunPPL', ppl_)
for q in ('C3RaceRun', 'C3SeriesRun'): L.wrap(q, lambda f, *a: L.quietly(f, *a))
L.p.b_EXPR = lambda t, *a: L.p.H[t.upper()] if t.upper() in L.p.H else (_ for _ in ()).throw(PPLError(t))
def run(ev, end=(E_, P(8)), **k): DR[0] = 0; ST.cas.v.clear(); return L.run([K(30)] + ev + list(end), tmax=100, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
cm = lambda v, n=0: '{:,.{}f}'.format(math.floor(abs(v) * 10 ** n + .5) / 10 ** n, n); pj = lambda r: re.sub(' +', ' ', ' | '.join(' '.join(txt(r, i)) for i in pages(r)))
PRM = [p for p in primes(997) if p >= 11]; g = random.Random(7)
print('1. The small key')
def shape(p, c):
    seen = {}; x = 2 % p; o = []
    while x not in seen: seen[x] = len(o); o.append(x); x = (x * x + c) % p
    return seen[x], len(o) - seen[x]
def walk(n):
    c = 1
    while 1:
        s = f = 2; t = 0
        while 1:
            s = (s * s + c) % n; f = (f * f + c) % n; f = (f * f + c) % n; t += 1; d = math.gcd(abs(s - f), n)
            if d > 1: break
        if d < n: return d, t, c
        c += 1
q = []
for p, k in [(61, 53), (997, 991), (11, 13), (103, 11), (11, 997)] + [tuple(g.sample(PRM, 2)) for _ in range(12)]:
    n = p * k; f = (p - 1) * (k - 1); e = 17 if math.gcd(17, f) == 1 else next(x for x in range(3, 999, 2) if math.gcd(x, f) == 1); r = run([P(2), D(1), P(2), F(p, k), D(3), D(3), D(4)]); d, t, c = walk(n); a, b = min(p, k), max(p, k); ta, la = shape(d, c); tb, lb = shape(n // d, c); meet = lambda T, l: max(1, -(-T // l)) * l
    w = ['n = %s x %s found on try %s' % (a, b, cm((a - 1) // 2)), 'So %s tries are always enough.' % cm((math.isqrt(n) - 1) // 2), 'n = %s x %s found on turn %d' % (d, n // d, t), 'add %d, keep' % c, 'mod %d: tail %d, loop %d' % (d, ta, la), 'mod %d: tail %d, loop %d' % (n // d, tb, lb), 'they meet on turn %d; mod %d not until turn %d' % (meet(ta, la), n // d, meet(tb, lb)), 'gives d = %s' % cm(pow(e, -1, f)), 'c = %s.' % cm(pow(65, e, n)), 'm = 65 the number that was locked']
    T = pj(r); q += [((p, k), x) for x in w if x not in T] + ([((p, k), bad(r))] if bad(r) else [])
C.ok('17 small keys: the tries, the walk, tail and loop, the meeting, d, and m again', not q, q[:3])
r = run([P(2)] + [K(12)] * 30 + [D(3)] + [K(12)] * 4); C.ok('Down goes to the last row and stops', not bad(r) and has(r, 'nothing: it divides'))
q = []
for n in [3 * 5, 9, 25, 49, 97, 2 ** 20, 999983 * 999979, 611953, 1000003] + [g.choice(PRM) * g.choice(PRM) for _ in range(40)]:
    L.fresh(init='C3Init'); a = L.quietly(TRIALP, n, 1e9, 0); lo = next((x for x in [2] + list(range(3, math.isqrt(n) + 1, 2)) if n % x == 0), None); w = [lo or n, (lo - 1) / 2 if lo and lo > 2 else 1 if lo else max(0, (math.isqrt(n) - 1) // 2), 1 if lo else 3]; q += [(n, a, w)] if [float(x) for x in a] != [float(x) for x in w] else []
C.ok('PPL divides 49 numbers up to 12 digits as it should: the factor, the tries, and a prime has none', not q, q[:3])
print('2. The race')
KEY = 14495824844165283797; q = []
r = run([P(3), D(2)]); T = last(r); C.ok('the check key, 1 second: who gives up, who finds, and the line of the winner', not bad(r) and int(r.G['C3_N']) == KEY and KEY % int(r.G['C3FOUNDP']) == 0 and 'sits out: n has 20 digits, and PPL keeps only 12 exactly.' in T and 'over 1.0 s' in T and any(t.startswith('Winner: ') for t in T), T)
r = run([P(3), D(2), D(1), P(2), P(4)]); T = last(r); C.ok('a new limit does not change the words of the old race, and the next race is announced', 'over 1.0 s' in T and 'over 30.0 s' not in T and 'The next race: 30.0 s for each runner. Go starts it.' in T, T)
r = run([P(3), D(1), P(2), P(3), D(2)]); T = last(r); C.ok('10 seconds: the walk finds a prime after 112,702 steps, and no lane says "p ="', 'found 3,986,988,721 after 112,702 steps' in T and 'found 3,635,782,757' in T and not any(t.startswith('p = ') for t in T) and 'over 10.0 s' in T, T)
for i, b in ((2, 32), (3, 48), (4, 80), (5, 96), (6, 128), (7, 256)):
    r = run([P(1), P(i), K(30), P(3), D(2), D(3)], seed=i); n = int(r.G['C3_N']); fp = r.G['C3FOUNDP']; T = last(r); good = n.bit_length() == b and not bad(r)
    if fp: a, z = int(r.G['C3_P']), int(r.G['C3_Q']); good &= a * z == n and a < z and int(r.G['C3_D']) == pow(65537, -1, (a - 1) * (z - 1)) and r.G['C3_TEXT'] == 'MEET AT NOON BY THE OLD COURTHOUSE STEPS' and any('opened. Nobody gave the eavesdropper d.' in t for t in T)
    else: good &= 'The key held' in T
    q += [] if good and (b > 76 or fp) else [(b, bad(r), T)]
C.ok('new keys of 32 to 256 bits: a key falls and the message opens, or the key holds', not q, q[:1])
CASMAX[0] = 0; r = run([P(1), P(7), K(30), P(3), D(2)]); C.ok('nobody finds it: "No runner found p in 1.0 s. The key held."', 'No runner found p in 1.0 s. The key held.' in last(r), last(r)); KEYDOWN[0] = 5; r = run([P(3), D(2)]); KEYDOWN[0] = None; C.ok('a key stops a runner, and the page says so', 'No runner found p. A key stopped one of them early.' in last(r) and any(t.startswith('stopped by a key after') for t in last(r)), last(r)); CASMAX[0] = 76
ST.py = False; r = run([P(3), D(2)]); ST.py = True; C.ok('no Python: two lanes say so, and the CAS still finds a prime', last(r).count('Python did not answer. It needs firmware from 2021 or later.') == 2 and any('Winner: The CAS' in t for t in last(r)))
N2 = nextprime(3 << 30) * nextprime(7 << 29); BL = [str(pow(int.from_bytes(b'HELLO W'[i:i + 7], 'big'), 65537, N2)) for i in (0,)]; r = run([P(1), P(8), K(30), P(3), D(2), D(3)], H={'C2_N': str(N2), 'C2_LOCKED': BL}); C.ok('the key and the message of Part 2 are read', not bad(r) and r.G['C3_TEXT'] == 'HELLO W' and has(r, 'The key from Part 2'), (bad(r), last(r)))
r = run([P(1), P(8), K(30)], H={'C2_N': str(N2), 'C2_LOCKED': []}); C.ok('Part 2 without a message, and no Part 2 at all: sentences', 'no locked message' in r.msgs[0] and 'Part 2 has left no key' in run([P(1), P(8)], end=(P(8),)).msgs[0], r.msgs)
r = run([P(1), P(8), K(30), P(3), D(2), D(3)], H={'C2_N': str(N2), 'C2_LOCKED': ['123456789']}); C.ok('blocks of another key: "Not a message"', any('Not a message' in t for t in last(r)), last(r)[-3:])
r = run([P(4)]); C.ok('Read before a race says what to do', has(r, 'The key has not been pulled apart', 'Break sets the four runners on it.')); r = run([P(4), D(2), K(30)]); C.ok('Break on the page Read runs the race, and then the message opens', not bad(r) and 'MEET AT NOON BY THE OLD COURTHOUSE STEPS' in last(r), last(r))
print('3. The chart and the lines')
def tq(df, p=.975):
    lo, hi = 0, 50; c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi); F_ = lambda t: .5 + (lambda x: float(((x[1:] - x[:-1]) * (h(x[1:]) + 4 * h((x[1:] + x[:-1]) / 2) + h(x[:-1])) / 6).sum()))(np.linspace(0, t, 4001)); h = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if F_(m) < p else (lo, m)
    return lo
def fit(x, y):
    x, y = np.array(x, float), np.array(y, float); b, a = np.polyfit(x, y, 1); s = y - a - b * x; n = len(x); sse = float((s ** 2).sum()); sx = float(((x - x.mean()) ** 2).sum()); return NS(n=n, b=b, a=a, r2=1 - sse / float(((y - y.mean()) ** 2).sum()), s=math.sqrt(sse / (n - 2)), sx=sx, mx=float(x.mean()))
r = run([P(5), D(1), P(1), D(4), D(3), D(4)]); PT = [[float(v) for v in p] for p in r.G['C3PTL']]; q = []; T = pj(r)
for y, col in ((1, 3), (2, 2)):
    for rr in ((1, 2, 3) if y == 1 else (2, 3)):
        f = fit([p[1] for p in PT if p[0] == rr], [math.log10(p[col]) for p in PT if p[0] == rr]); w = '%d %s bits %s bits %s' % (f.n, cm(1 / f.b, 1), cm(math.log10(2) / f.b, 2), cm(f.r2, 3)); q += [w] if w not in T else []
        if rr == 3:
            t = tq(f.n - 2) * f.s / math.sqrt(f.sx); u = ['%s x bits%s%s s = %s' % (cm(f.b, 4), ' + ' if f.a >= 0 else ' - ', cm(f.a, 2), cm(f.s, 2)), '95%% interval for its slope: %s to %s' % (cm(f.b - t, 4), cm(f.b + t, 4)), 'doubles every %s to %s bits.' % (cm(math.log10(2) / (f.b + t), 1), cm(math.log10(2) / (f.b - t), 1))]; q += [x for x in u if x not in T]
C.ok('Run: five fitted lines, r^2, s, the 95% interval of the slope, against NumPy', not bad(r) and not q, (bad(r), q[:3], T[-900:] if q else ''))
C.ok('every point is a true one: the tries and the steps of each key', len(PT) > 60 and all(p[3] > 0 for p in PT)); C.ok('the slope of walking beside that of trying is given in numbers', 'Walking is the better method: its slope is' in T)
f = fit([p[1] for p in PT if p[0] == 3], [math.log10(p[3]) for p in PT if p[0] == 3])
def span(lg):
    y = lg - 7.4991
    if lg < 0: return None
    return cm(10 ** lg, 1) + ' seconds' if lg < 1.77815 else cm(10 ** lg / 60, 1) + ' minutes' if lg < 3.5563 else cm(10 ** lg / 3600, 1) + ' hours' if lg < 4.93651 else cm(10 ** lg / 86400, 1) + ' days' if lg < 7.4991 else cm(10 ** y, 1) + ' years' if y < 2 else None if y < 6 else cm(10 ** (y - 6), 1) + ' million years' if y < 9 else cm(10 ** (y - 9), 1) + ' billion years' if y < 12 else '10^%d years' % math.floor(y + .5)
r = run([P(6), D(1), P(1), D(3), D(4), D(2)]); T = last(r); h = tq(f.n - 2) * f.s * math.sqrt(1 + 1 / f.n + (2048 - f.mx) ** 2 / f.sx); lg = f.a + f.b * 2048 - 3; w = [x for x in [span(f.a + f.b * b - 3) for b in (128, 256, 512, 1024, 2048)] if x] + ['%s to %s.' % (span(lg - h), span(lg + h))]; C.ok('the lines at 128 to 2,048 bits, and the prediction interval', not bad(r) and all(any(x == t for t in T) for x in w), (w, T)); C.ok('the Record page: 829 bits by the fitted line, and the sieve rule', has(r, 'The line fitted to walking says 829 bits needs', '1,024 bits: about 540,000 years', '2,048 bits: about 10^15 years') or 'about 540,000 years' in pj(r) and '10^15 years' in pj(r))
r = run([P(5), D(1), P(1), D(2), D(2)]); a = [p for p in r.G['C3PTL']]; C.ok('More adds rounds, and the lines are worked out anew', not bad(r) and r.G['C3ROUNDS'] == 3 and len(a) > 150 and 'Limit 1.0 s.' in ' '.join(last(r)))
r = run([P(5), D(1), P(1), E_, P(3), D(1), P(2), P(2), E_, P(5)]); C.ok('a limit changed on the race page does not change the words under the chart', 'Limit 1.0 s.' in ' '.join(last(r)) and r.G['C3LIMIT'] == 3000, last(r)[-1:]); L.wrap('C3SeriesRun', lambda f, m: L.p.G.__setitem__('C3ROUNDS', L.p.G['C3ROUNDS'] + 1) or L.p.G.__setitem__('C3PTL', [[1, 16, 10, 1.]]) or 0); r = run([P(5), D(1), P(1)] + [D(2)] * 6); C.ok('six rounds: a sentence', len(r.msgs) == 1 and 'as many as it holds' in r.msgs[0] and r.G['C3ROUNDS'] == 6, r.msgs)
nf = lambda b: 64 / 9; NF = lambda b: math.exp((64 / 9) ** (1 / 3) * (b * math.log(2)) ** (1 / 3) * math.log(b * math.log(2)) ** (2 / 3)); C.ok('the rule for the number field sieve, laid through 829 bits', all(abs(L.f('C3NfsYr', b) - math.log10(2700 * NF(b) / NF(829))) < 2e-3 for b in (512, 829, 1024, 2048)), [L.f('C3NfsYr', b) for b in (829, 1024, 2048)])
print('4. The forms and the keys')
for v, w in (((10, 53), 'from 11 to 997'), ((998, 53), 'from 11 to 997'), ((61.5, 53), 'from 11 to 997'), ((-61, 53), 'from 11 to 997'), ((1E99, 53), 'from 11 to 997'), ((91, 53), '91 is not a prime: 7 divides it'), ((61, 57), '57 is not a prime: 3 divides it'), ((61, 61), 'must be different')): r = run([P(2), D(1), P(2), F(*v), F(101, 103)]); C.ok('p and q of %s, %s are refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and r.G['C3SP'] == 101, r.msgs or r.err)
r = run([P(2), D(1), P(2), F([1, 2], 53)]); C.ok('a list is not taken by a number field', r.msgs[:1] == ['(field refused a list)'], r.msgs); r = run([P(2), D(1), NOPICK, D(1), P(2), CANCEL, E_, P(3), D(1), NOPICK, D(1), P(1), NOPICK, D(1), P(2), NOPICK, E_, P(5), D(1), NOPICK]); C.ok('Esc in every menu and form changes nothing', not bad(r) and r.G['C3SP'] == 61 and int(r.G['C3_N']) == KEY and r.G['C3LIMIT'] == 1000 and r.G['C3PTL'] == [], bad(r))
for p in (2, 3, 4, 5, 6): r = run([P(p)]); a = DR[0]; r = run([P(p), K(19), K(47), K(45), TAP(100, 100)]); C.ok('screen %d: a key or a tap without a job draws nothing' % p, not bad(r) and DR[0] == a, (a, DR[0]))
C.ok('the CAS is left as it was found', run([P(3), D(2), D(3)]).ended and not ST.cas.v, ST.cas.v); L.fresh(init='C3Init'); L.p.q = [K(30)]; L.p.polled = 0; a = L.p.ticks; L.f('C3Drain'); C.ok('the wait for old keys ends', L.p.ticks - a <= 1100); ST.cas.up = False; r = L.run([], tmax=20); ST.cas.up = True; C.ok('no CAS: a sentence, and the program ends', r.ended and len(r.msgs) == 1 and 'needs the CAS' in r.msgs[0], r.msgs)
print('5. Help and the words')
HP = {(2,): 'Small Key, Try', (2, 3): 'Small Key, Walk', (2, 3, 3): 'Small Key, Rho', (2, 4): 'Small Key, Read', (3,): 'The Race', (4,): 'Read the Message', (5,): 'Work Against Key Size, Time', (5, 3): 'Work Against Key Size, Tries', (5, 4): 'The Fitted Lines', (6,): 'Stretch the Line, Table', (6, 3): 'Stretch the Line, Chart', (6, 4): 'Stretch the Line, Record'}; q = []
for k, w in HP.items(): r = run([P(k[0])] + [D(x) for x in k[1:]] + [D(5), E_]); q += [(k, bad(r))] if bad(r) or not any(txt(r, p)[0] == 'Help: ' + w for p in pages(r)) else []
C.ok('Help on each of the 12 pages opens the page about it, and goes back', not q, q[:3])
r = run([P(7)] + [K(8)] * 14 + [K(7)]); C.ok('About: 14 pages, there and back', not bad(r) and has(r, 'About the Attack (14 of 14)', 'About the Attack (13 of 14)', 'The techniques demonstrated here are')); r = run([], end=(P(8),)); C.ok('the opening page: what to do, and the version', has(r, 'What to do: pick The race in the menu, and tap Go.', 'version 1.06')); C.ok('Quit gives words', r.ended and r.ret == 'CipherLab 3: see C3_N, C3_P, C3_Q, and C3_Fit', r.ret)
# round 127: the small faults that the Virtual Calculator check found
r = run([P(2), D(1), P(2), F(101, 113), D(3), D(3)]); T = ' '.join(last(r)); r2 = run([P(2), D(1), P(2), F(53, 61), D(3), D(3)]); T2 = ' '.join(last(r2)); C.ok('Rho: a walk whose tail is 0 is not promised a tail', not bad(r) and all(('a loop, here without a tail.' in t) == ('mod %s: tail 0,' % z(t) in t) and ('a tail, then a loop.' in t) == ('mod %s: tail 0,' % z(t) not in t) for z in [lambda t: re.search(r'Only (\d+) places', t)[1]] for t in (T, T2)) and 'tail 0,' in T, (T[-420:], T2[:200]))
layout(L); C.end()
