"""test_CipherLab2.py -- the four-point standard (verify/standard/README.md) for CipherLab2_Claude. References: the small lock, the ring of powers, the keys, the blocks and the letter counts worked out again here in Python. The CAS and hpprime are stand-ins (kit_cipher.py); the program's own MicroPython text runs in Python."""
from collections import Counter
from kit_cipher import *
FILE = REPO + 'cipherlab/CipherLab2_Claude.txt'; SRC = open(FILE, encoding='utf-8').read(); L = Lab(FILE, 'CIPHERLAB2_CLAUDE'); D = S; E_ = K(4); DR = [0]; G2 = [0]; ST = hook(L, 'C2', 'c2Py', FILE)
L.wrap('C2Title', lambda f, *a: DR.__setitem__(0, DR[0] + 1) or f(*a)); L.wrap('C2Pause', lambda f, ms: 0); L.wrap('C2OnG1', lambda f: G2[0])
def run(ev, end=(E_, P(8)), **k): DR[0] = 0; ST.cas.v.clear(); return L.run([K(30)] + ev + list(end), tmax=100, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
cm = lambda v, n=0: '{:,.{}f}'.format(math.floor(abs(v) * 10 ** n + .5) / 10 ** n, n); pl = lambda n, w: '%s %s%s' % (cm(n), w, '' if n == 1 else 's')
ENG = [8167, 1492, 2782, 4253, 12702, 2228, 2015, 6094, 6966, 153, 772, 4025, 2406, 6749, 7507, 1929, 95, 5987, 6327, 9056, 2758, 978, 2360, 150, 1974, 74]; PR = [x / sum(ENG) for x in ENG]
L.fresh(init='C2Init'); MSG = [L.f('C2Sample', i) for i in (1, 2, 3)]; LINK = lambda i: [P(1), P(i), K(30)]
print('1. The small lock')
def order(m, n):
    if math.gcd(m, n) > 1: return 0
    x = m % n; k = 1
    while x != 1: x = x * m % n; k += 1
    return k
q = []; g = random.Random(4); PRM = [p for p in primes(997) if p >= 11]
CASES = [(61, 53, 17, 65), (101, 113, 3533, 9726), (997, 991, 7, 2), (11, 13, 7, 142), (13, 11, 119, 12)] + [(lambda a, b: (a, b, next(e for e in iter(lambda: g.randrange(3, (a - 1) * (b - 1)), 0) if math.gcd(e, (a - 1) * (b - 1)) == 1), g.randrange(2, a * b)))(*g.sample(PRM, 2)) for _ in range(9)]
for p, qq, e, m in CASES:
    n, f = p * qq, (p - 1) * (qq - 1); d = pow(e, -1, f); c = pow(m, e, n); o = order(m, n)
    r = run([P(2), D(1), P(4), F(2), D(1), P(2), F(p, qq)] + ([K(30)] if math.gcd(17, f) > 1 or 17 >= f else [])[:0] + [D(1), P(3), F(e), D(1), P(4), F(m), D(3), D(3), D(4)])
    sq = e.bit_length() - 1; mu = bin(e).count('1') - 1; w = ['Two secret primes: p = %s q = %s' % (cm(p), cm(qq)), 'd = %s' % cm(d) if True else '', 'Check: e x d = %s = %s x f + 1' % (cm(e * d), cm((e * d - 1) // f)), 'c = %s' % cm(c), 'm = %s' % cm(m), '%s and %s do the work of %s.' % (pl(sq, 'squaring'), pl(mu, 'multiplication'), cm(e - 1))]
    w += ['yet after exactly %s steps they are at 1' % cm(o), 'e x d = %s = %s + 1 step.' % (cm(e * d), pl((e * d - 1) // o, 'lap'))] if o else ['gcd(m, n) = %d, a secret prime.' % math.gcd(m, n), 'Only %s of the %s numbers below n do this.' % (cm(p + qq - 2), cm(n - 1))]
    t = re.sub(' +', ' ', ' | '.join(' '.join(txt(r, i)) for i in pages(r))); q += [((p, qq, e, m), x) for x in w if re.sub(' +', ' ', x) not in t.replace('%s - ' % cm(f), 'd = ' if 0 else '%s - ' % cm(f)) and not (x.startswith('d = ') and '= %s ' % cm(d) in t)] + ([((p, qq, e, m), r.err, r.left)] if r.err or r.left else []) + ([('small', r.H.get('C2_SMALL', r.G.get('C2_SMALL')))] if [int(x) for x in r.G['C2_SMALL']] != [p, qq, n, e, d, m, c] else [])
C.ok('%d small locks: n, d, the check, c, m again, the work, the ring or the shared prime' % len(CASES), not q, q[:2])
r = run([P(2), D(3)]); C.ok('the first example says "1 multiplication"', '4 squarings and 1 multiplication do the work of 16.' in last(r), last(r)[-7:])
r = run([P(2), K(12), K(12), D(3), D(3)] + [K(12)] * 9); C.ok('Down moves the table to its last row and stops', not bad(r) and any(t.startswith('1,') or 'start' in t or 'mod n' in t for t in last(r)) and r.err is None)
rows = L.f('C2Euclid', 3120, 17); C.ok("Euclid's table: every row a = q x b + r and r = t x e (mod f)", all(a == k * b + s and (t * 17 - s) % 3120 == 0 for a, k, b, s, t in rows))
q = [(m, a, b) for a, b in ((61, 53), (11, 13), (101, 113), (31, 37)) for m in g.sample(range(2, a * b), 40) if L.f('C2Order', m, a, b) != order(m, a * b)]; C.ok('the length of the ring for 160 numbers', not q, q[:3])
C.ok('primes: C2IsPrime agrees with a sieve up to 1,000', [x for x in range(1000) if L.f('C2IsPrime', x)] == [x for x in primes(1000) if x < 1000])
print('2. The key')
q = []
for i, b in enumerate((64, 128, 256, 512, 1024, 2048)):
    r = run([P(3), D(1), P(i + 2), D(3), D(4)] + [K(12)] * 6, seed=i + 1); H = r.G; p, k, n, d = (int(H[x]) for x in ('C2_P', 'C2_Q', 'C2_N', 'C2_D')); f = (p - 1) * (k - 1); t = ' | '.join(' '.join(txt(r, j)) for j in pages(r))
    if bad(r) or p * k != n or n.bit_length() != b or not (isprime(p) and isprime(k)) or d != pow(65537, -1, f) or H['C2_BITS'] != b or '(%s digits, %s bits)' % (len(str(n)), cm(b)) not in t or 'Blocks: %d characters' % ((b - 1) // 8) not in t or str(d)[-(len(str(d)) % 50 or 50):] not in last(r) or 'e x d mod (p-1) x (q-1) = 1' not in t: q.append((b, bad(r), last(r)[:4]))
C.ok('64 to 2,048 bits: p and q are primes, n has the bits, d undoes e, and the pages show it', not q, q[:1])
G2[0] = 1; r = run([P(3), D(1), P(7), D(1), P(6)]); C.ok('a G1 is offered 1,024 bits at most, and the check key after it', not bad(r) and r.G['C2_BITS'] == 1024 and '2,048 bits (617 digits)' not in str([s for s in r.screens if s[0].startswith('CHOOSE')][-1])); G2[0] = 0
C.ok('VERSION(2): A, B, C, Rev B are a G1; D, Emu, iPhone, an empty text are not', [L.f('C2HwG1', x) for x in ('A', 'B', 'C', 'Rev B', 'D', 'Emu', 'iPhone', '')] == [1, 1, 1, 1, 0, 0, 0, 0])
r = run([P(3), D(1), P(3), D(1), P(1)]); C.ok('"Another one of 128 bits" gives another key of 128 bits', not bad(r) and r.G['C2_BITS'] == 128 and any('Another one of 128 bits' in str(s) for s in r.screens))
r = run([P(3), D(1), P(8)]); C.ok('the check key: its primes start at 3 x 2^126 and 7 x 2^125', int(r.G['C2_P']) == nextprime(3 << 126) and int(r.G['C2_Q']) == nextprime(7 << 125))
ST.cas.fail = lambda c: 'c2zp:=' in c and ST.cas.v.get('c2zn'); r = run([P(3), D(1), P(4), E_, P(4), D(3), D(3)]); ST.cas.fail = None; C.ok('no key found: a sentence, and the old key stays and still works', r.msgs == ['No key was made. The key from before is still in use.'] and r.ended and int(r.G['C2_P']) == nextprime(3 << 126) and 'All 5 blocks came back as the message, character for character.' in last(r), (r.msgs, last(r)))
ST.cas.up = False; r = L.run([], tmax=20); ST.cas.up = True; C.ok('no CAS: a sentence, and the program ends', r.ended and len(r.msgs) == 1 and 'needs the CAS' in r.msgs[0], r.msgs)
print('3. The message')
q = []
for i, m in enumerate(MSG):
    for b in (1, 3, 5):
        r = run(LINK(i + 1) + [P(3), D(1), P(b + 1), E_, P(4), D(3), D(3)], seed=9); n, d = int(r.G['C2_N']), int(r.G['C2_D']); k = (n.bit_length() - 1) // 8; bl = [int.from_bytes(m[j:j + k].encode(), 'big') for j in range(0, len(m), k)]; T = last(r)
        if bad(r) or [int(x) for x in r.G['C2_LOCKED']] != [pow(x, 65537, n) for x in bl] or [int(x) for x in r.G['C2MSGL']] != bl or not has(r, 'Block 1 of %d: text to one number' % len(bl)) or not any('came back as the message, character for character.' in x for x in T): q.append((i, b, bad(r), T))
C.ok('3 messages, 3 sizes of key: the blocks, the locked numbers, and the text comes back', not q, q[:1])
r = run([P(4), D(4), K(8), K(7), K(7), K(7)]); C.ok('Block, Left and Right go round the blocks', not bad(r) and has(r, 'Block 2 of 5', 'Block 3 of 5') and 'Block 5 of 5: text to one number' in last(r), last(r)[:2]); r = run([P(1), P(4), F('Hi'), K(30), P(4), D(4), K(8)]); C.ok('a message of one block: no key Block, and the formula for two letters', not bad(r) and 'm = 72 x 256 + 105' in last(r) and 'Block' not in last(r), last(r))
r = run([P(3), D(1), P(2), E_, P(1), P(4), F('ABCDEFGABCDEFG'), K(30), P(4)]); C.ok('64 bits, ABCDEFG twice: two equal locked blocks, as About says', len(r.G['C2_LOCKED']) == 2 and r.G['C2_LOCKED'][0] == r.G['C2_LOCKED'][1])
print('4. The letters')
def pval(x, k=25):
    s = t = 1 / (k / 2) ; j = k / 2
    while t > 1e-17 * s: j += 1; t *= x / 2 / j; s += t
    return 1 - s * math.exp(k / 2 * math.log(x / 2) - x / 2 - math.lgamma(k / 2)) if x > 0 else 1
def count(l, n): c = [0] * 26; keep = len(digits(n, 26)) - 2; [c.__setitem__(v, c[v] + 1) for x in l for v in (digits(x, 26) + [0] * keep)[:keep]]; return c
def chi(c): e = sum(c) / 26; return sum((x - e) ** 2 / e for x in c)
q = []
for i, m in enumerate(MSG):
    for b in (1, 3, 5):
        r = run(LINK(i + 1) + [P(3), D(1), P(b + 1), E_, P(5)], seed=20 + b); n = int(r.G['C2_N']); c = count([int(x) for x in r.G['C2_LOCKED']], n); N = sum(c); x = chi(c); p = pval(x); en = min(sum((c[(j + s) % 26] - N * PR[j]) ** 2 / (N * PR[j]) for j in range(26)) for s in range(26)); T = last(r)
        w = ['Chi-square, equal counts: %s   %s' % (cm(x, 1), 'p < 0.001' if p < .0005 else 'p > 0.999' if p >= .9995 else 'p = ' + cm(p, 3)), 'Against English, the best of 26 shifts: chi-square ' + cm(en, 1), 'Index of coincidence %s  (English 0.0655, random 0.0385)' % cm(sum(a * (a - 1) for a in c) / (N * (N - 1)), 4)]
        q += [(i, b, y, T) for y in w if y not in T] + ([(i, b, bad(r))] if bad(r) or [int(a) for a in r.G['C2_COUNTS']] != c else [])
C.ok('3 messages, 3 keys: the 26 counts, chi-square, p, the best shift, the index', not q, q[:1])
C.ok('p in words: never 0.000 and never 1.000', [L.f('C2PTxt', x) for x in (0, .00049, .0005, .0504, .9994, .9995, 1)] == ['p < 0.001', 'p < 0.001', 'p = 0.001', 'p = 0.050', 'p = 0.999', 'p > 0.999', 'p > 0.999'])
r = run([P(5), D(3), D(4), D(4)]); X = [float(x) for x in r.G['C2_RUNS']]; C.ok('+1, +20, +20: 42 keys, and the line under the chart', not bad(r) and len(X) == 42 and 'Lowest %s, highest %s, average %s. Random letters: 25.' % (cm(min(X), 1), cm(max(X), 1), cm(sum(X) / 42, 1)) in last(r) and '42 keys of 256 bits. Over the 5%% line: %d  (%s%%)' % (sum(x > 37.65 for x in X), cm(100 * sum(x > 37.65 for x in X) / 42, 1)) in last(r), last(r)[-5:])
o = []; L.wrap('C2OneRun', lambda f: o.append(1) or 20 + len(o) % 7); r = run([P(5)] + [D(4)] * 20 + [D(3), D(1), P(2), D(3)]); C.ok('full at 400: a sentence that is true, and New starts it over', not r.err and not r.left and len(o) == 400 and r.msgs == ['The chart is full at 400 keys. New can start it over.'] and len(r.G['C2_RUNS']) == 2, (len(o), r.msgs, len(r.G['C2_RUNS'])))
ch = lambda x: math.exp(11.5 * math.log(x) - x / 2 - 12.5 * math.log(2) - math.lgamma(12.5)); C.ok('the curve on the Runs chart is chi-square with 25 df', all(abs(L.f('C2ChiDen', x) - ch(x)) < 1e-9 for x in (1, 10, 23, 37.65, 70)))
print('5. Python')
for less in (0, 1e-9):
    ST = hook(L, 'C2', 'c2Py', FILE, less=less); r = run([P(6), K(8), D(3), D(2)]); n = int(r.G['C2_N']); C.ok('MicroPython locks block 3 as the CAS does, and its four checks pass%s' % (', with codes that arrive a hair low' if less else ''), not bad(r) and r.G['C2_PYOK'] == 15 and int(r.G['C2_PYC']) == pow(int(r.G['C2_PYM']), 65537, n) and 'The two answers agree in all %d digits.' % len(r.G['C2_PYC']) in last(r) and ST.runs == 4, (bad(r), last(r)[-5:], ST.runs))
real = L.p.b_PYTHON; L.p.b_PYTHON = lambda *a: L.p.G.update(C2_PYC='123', C2_PYOK=9, C2PYANS=1) or 0; r = run([P(6)]); C.ok('a different answer from Python is called different, and the failed checks say NO', 'The two answers DIFFER.' in last(r) and 'Python checked:  p x q = n yes   p and q are prime NO' in last(r) and 'e x d = 1 mod (p-1) x (q-1) NO   unlocking gives m back yes' in last(r), last(r)); L.p.b_PYTHON = real
ST.py = False; r = run([P(6), K(12)]); ST.py = True; C.ok('no Python: words, no number, and the page still works', not bad(r) and 'Python did not answer.' in last(r) and r.G['C2_PYC'] == '')
print('6. The forms and the keys')
f0 = 60 * 52
for nm, pk, v, f, w, st, val in [('p', 2, (x, 53), (61, 53), 'whole numbers from 11 to 997', 'C2SP', 61) for x in (10, 998, 61.5, -61, 1E99)] + [('p', 2, (91, 53), (61, 53), '91 is not a prime: 7 divides it', 'C2SP', 61), ('q', 2, (61, 57), (61, 53), '57 is not a prime: 3 divides it', 'C2SQ', 53), ('p and q', 2, (61, 61), (61, 53), 'must be different', 'C2SQ', 53)] + [('e', 3, (x,), (7,), 'e is a whole number from 3 to 3,119', 'C2SE', 7) for x in (2, 3120, 1, 0, -17, 7.5, 1E99)] + [('e', 3, (x,), (7,), 'share the factor %d' % math.gcd(x, f0), 'C2SE', 7) for x in (4, 9, 65, 3118)] + [('m', 4, (x,), (5,), 'm is a whole number from 2 to 3,232', 'C2SM', 5) for x in (1, 3233, 0, -5, 2.5, 1E99)]:
    r = run([P(2), D(1), P(pk), F(*v), F(*f)]); C.ok('%s of %s is refused in words, and the form comes back' % (nm, v), r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and r.G[st] == val, r.msgs or r.err)
r = run([P(2), D(1), P(3), F([1, 2])]); C.ok('a list is not taken by a number field', r.msgs[:1] == ['(field refused a list)'], r.msgs); r = run([P(2), D(1), P(3)] + [CANCEL]); C.ok('the form for e says how large e may be', '3 to 3,119, no factor shared with f' in str(r.screens) + str(r.forms)); r = run([P(2), D(1), P(2), F(997, 991), D(1), P(4), F(988026), D(1), P(2), F(103, 11)]); C.ok('smaller primes: e and m that no longer fit are changed, and the program says so', len(r.msgs) == 2 and 'm has to be below n' in r.msgs[0] and r.msgs[1].startswith('e is now 7, the smallest') and r.G['C2SM'] == 65 and r.G['C2SE'] == 7, r.msgs)
r = run([P(1), P(4), F(''), F('Ab c' * 150), K(30), P(4)]); C.ok('no message is refused; one of 600 characters is cut at 450, and the program says so', len(r.msgs) == 2 and 'at least one character' in r.msgs[0] and '450' in r.msgs[1] and len(r.G['C2_TEXT']) == 450, r.msgs)
for p, ev in ((2, [D(4)]), (3, []), (4, []), (5, []), (6, [])): n = run([P(p)] + ev); a = DR[0]; r = run([P(p)] + ev + [K(19), K(47), K(45), K(2)]); C.ok('screen %d: a key without a job draws nothing' % p, not bad(r) and DR[0] == a, (a, DR[0]))
r = run([P(2), D(1), NOPICK, E_, P(3), D(1), NOPICK, E_, P(5), D(1), NOPICK]); C.ok('Esc in the menus of New changes nothing', not bad(r) and r.G['C2_BITS'] == 256 and r.G['C2SP'] == 61); C.ok('the CAS is left as it was found', run([P(3), D(1), P(2), E_, P(5), D(3)]).ended and not ST.cas.v, ST.cas.v)
q = [];
for sd in range(12):
    r = run([P(2), D(1), P(5), D(3), D(3)], seed=sd); a, b, n, e, d, m, c = (int(x) for x in r.G['C2_SMALL']); q += [] if not bad(r) and a != b and a in PRM and b in PRM and pow(m, e, n) == c and pow(c, d, n) == m and 'the number that was locked' in last(r) else [(sd, r.G['C2_SMALL'])]
C.ok('12 random small locks lock and unlock', not q, q[:2])
print('7. Help and the words')
HP = {(2,): 'Small Lock, Key', (2, 3): 'Small Lock, Lock', (2, 3, 3): 'Small Lock, Unlock', (2, 4): 'Small Lock, Why', (3,): 'Make a Key, p and q', (3, 3): 'Make a Key, n and e', (3, 4): 'Make a Key, d', (4,): 'Lock and Unlock, Number', (4, 3): 'Lock and Unlock, Lock', (4, 3, 3): 'Lock and Unlock, Unlock', (5,): 'Count the Letters, Chart', (5, 2): 'Count the Letters, Runs', (6,): 'A Second Opinion'}; q = []
for k, w in HP.items(): r = run([P(k[0])] + [D(x) for x in k[1:]] + [D(5), E_]); q += [(k, bad(r))] if bad(r) or not any(txt(r, p)[0] == 'Help: ' + w for p in pages(r)) else []
C.ok('Help on each of the 13 pages opens the page about it, and goes back', not q, q[:3])
r = run([P(7)] + [K(8)] * 13 + [K(7)]); C.ok('About: 13 pages, there and back', not bad(r) and has(r, 'About the Modern Lock (13 of 13)', 'About the Modern Lock (12 of 13)', 'The techniques demonstrated here are')); r = run([], end=(P(8),)); C.ok('the opening page: what to do, and the version', has(r, 'What to do: pick A small lock in the menu, and tap Lock.', 'version 1.09')); C.ok('Quit gives words', r.ended and r.ret == 'CipherLab 2: see C2_N, C2_D, and C2_Locked', r.ret)
# round 127: the small faults that the Virtual Calculator check found
q = []
for a, b, w in ((11, 13, 64), (13, 11, 64), (11, 17, 65), (13, 17, 64), (11, 19, 65)): r = run([P(2), D(1), P(4), F(2000), D(1), P(2), F(a, b)]); m = int(r.G['C2SM']); q += [(a, b, m, r.msgs)] if r.err or r.left or m != w or math.gcd(m, a * b) != 1 or 'm has to be below n, so it is now %d.' % m not in r.msgs else []
C.ok('a small lock with a prime 13: the m that the program chooses shares no factor with n', not q, q)
layout(L); C.end()
