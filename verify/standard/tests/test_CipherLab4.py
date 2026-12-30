"""test_CipherLab4.py -- the four-point standard (verify/standard/README.md) for CipherLab4_Claude. References: Python's own SHA-256 (hashlib) and the 64 rounds written again here, the binomial and the birthday numbers, the three searches, the fitted lines. The CAS, hpprime and the clock are stand-ins (kit_cipher.py); the program's own MicroPython text runs in Python."""
import hashlib
import numpy as np
from kit_cipher import *
FILE = REPO + 'cipherlab/CipherLab4_Claude.txt'; L = Lab(FILE, 'CIPHERLAB4_CLAUDE'); D = S; E_ = K(4); DR = [0]
ST = hook(L, 'C4', 'c4Py', FILE, lambda t: -1 if t == 'GETKEY' else (_ for _ in ()).throw(KeyError(t))); ST.sha = True; ST.step = 200
L.wrap('C4Title', lambda f, *a: DR.__setitem__(0, DR[0] + 1) or f(*a))
for q in ('C4SeriesRun', 'C4ChangesRun', 'C4RoomFill', 'C4CheckRun', 'C4RunPy'): L.wrap(q, lambda f, *a: L.quietly(f, *a))
L.p.b_EXPR = lambda t, *a: L.p.H[t.upper()] if t.upper() in L.p.H else (_ for _ in ()).throw(PPLError(t))
def run(ev, end=(E_, P(10)), **k): DR[0] = 0; ST.cas.v.clear(); return L.run([K(30)] + ev + list(end), tmax=100, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
cm = lambda v, n=0: '{:,.{}f}'.format(math.floor(abs(v) * 10 ** n + .5) / 10 ** n, n); pj = lambda r: re.sub(' +', ' ', ' | '.join(' '.join(txt(r, i)) for i in pages(r))); hx = lambda s: hashlib.sha256(s.encode()).hexdigest(); bits = lambda a, b: bin(int(a, 16) ^ int(b, 16)).count('1')
L.fresh(init='C4Init'); MSG = [L.f('C4Sample', i) for i in (1, 2, 3, 4)]; LINK = lambda i: [P(1), P(i), K(30)]; g = random.Random(2)
print('1. The fingerprint')
q = []
for n in (1, 2, 3, 54, 55, 56, 57, 63, 64, 65, 118, 119, 120, 128, 200, 447, 448, 450): s = ''.join(chr(g.randrange(32, 127)) for _ in range(n)); q += [n] if L.f('C4Hex', L.f('C4Sha', [ord(c) for c in s])) != hx(s) else []
C.ok('PPL gives the fingerprint of hashlib for 18 lengths from 1 to 450 characters, around every edge of a block', not q, q); q = []
for i, m in enumerate(MSG):
    r = run(LINK(i + 1) + [P(2), D(3), K(8), K(8), D(4)]); h = hx(m); t = pj(r); nb = (len(m) + 8) // 64 + 1; w = [' '.join(h[8 * k:8 * k + 8] for k in range(4)), '%d of the 256 bits are 1.' % bin(int(h, 16)).count('1'), 'This message: %s, %d rounds.' % ('%d block%s' % (nb, '' if nb == 1 else 's'), 64 * nb), 'They agree in every one of the 256 bits:', 'PPL: yes Python: yes built-in: yes']; pad = m.encode() + b'\x80' + b'\0' * ((55 - len(m)) % 64) + (8 * len(m)).to_bytes(8, 'big'); w += [' '.join('%02x' % c for c in pad[:16])]
    q += [(i, x) for x in w if x not in t] + ([(i, bad(r))] if bad(r) or r.G['C4_PRINT'] != h else [])
C.ok('4 messages: 64 hex digits, the ones, the blocks, and three programs that agree', not q, q[:3])
ST.sha = False; r = run([P(2), D(4)]); C.ok('without the built-in, two programs agree and the third gives no answer', 'no answer' in last(r) and 'They agree in every one of the 256 bits:' in last(r)); ST.py = False; r = run([P(2), D(4)]); C.ok('without Python: words', 'Python did not answer. It needs firmware from 2021 or later.' in last(r), last(r)); ST.sha = ST.py = True
print('2. One letter')
M32 = 0xffffffff; KS = [int(x) for x in L.p.G['C4KL']] if 'C4KL' in L.p.G else None
def frac(p, r):                                  # the first 32 bits after the point of the r-th root of p, with whole numbers
    n = p << (32 * r); lo, hi = 0, 1 << 48
    while lo < hi:
        m = (lo + hi + 1) // 2
        if m ** r <= n: lo = m
        else: hi = m - 1
    return lo & M32
PR_ = primes(311); KC = [frac(p, 3) for p in PR_]; HC = [frac(p, 2) for p in PR_[:8]]; C.ok('the 64 round constants and the 8 starting words are the roots of the first primes', KS == KC and [int(x) for x in L.p.G['C4HL']] == HC)
ror = lambda x, n: (x >> n | x << 32 - n) & M32
def states(msg, blk):
    d = msg + b'\x80' + b'\0' * ((55 - len(msg)) % 64) + (8 * len(msg)).to_bytes(8, 'big'); h = HC[:]
    for b in range(len(d) // 64):
        w = [int.from_bytes(d[64 * b + 4 * i:64 * b + 4 * i + 4], 'big') for i in range(16)]; o = [h[:]]
        for i in range(16, 64): w.append((w[i - 16] + (ror(w[i - 15], 7) ^ ror(w[i - 15], 18) ^ w[i - 15] >> 3) + w[i - 7] + (ror(w[i - 2], 17) ^ ror(w[i - 2], 19) ^ w[i - 2] >> 10)) & M32)
        a = h[:]
        for i in range(64): t = (a[7] + (ror(a[4], 6) ^ ror(a[4], 11) ^ ror(a[4], 25)) + (a[4] & a[5] ^ ~a[4] & a[6]) + KC[i] + w[i]) & M32; u = ((ror(a[0], 2) ^ ror(a[0], 13) ^ ror(a[0], 22)) + (a[0] & a[1] ^ a[0] & a[2] ^ a[1] & a[2])) & M32; a = [(t + u) & M32, a[0], a[1], a[2], (a[3] + t) & M32, a[4], a[5], a[6]]; o.append(a[:])
        h = [(x + y) & M32 for x, y in zip(h, a)]
        if b == blk: return o
RED = {}; rect0 = L.p.b_RECT_P
def rect(*a):
    if len(a) == 6 and int(a[4]) == int(a[5]) == 210 * 65536 and a[3] == a[1] + 1 and a[0] >= 30 and a[2] <= 285 and 34 <= a[1] <= 163:
        for x in range(int(a[0]), int(a[2]) + 1): RED[x - 30, (int(a[1]) - 34) // 2] = 1
    return rect0(*a)
q = []; name = lambda c: 'a space' if c == ' ' else c
for i, pos, ch in ((0, 1, 'x'), (0, 40, '!'), (1, 3, 'd'), (3, 100, '?'), (3, 408, ',')):
    m = MSG[i]; n = m[:pos - 1] + ch + m[pos:]; L.p.b_RECT_P = rect; RED.clear(); r = run(LINK(i + 1) + [P(3), D(1), P(2), F(pos, ch), D(3)]); L.p.b_RECT_P = rect0; blk = (pos - 1) // 64; A, B = states(m.encode(), blk), states(n.encode(), blk); W = {(32 * k + 31 - b, y) for y in range(65) for k in range(8) for b in range(32) if (A[y][k] ^ B[y][k]) >> b & 1}; W = {p for p in W if p[1] <= 64}; c = [sum(bin(x ^ y).count('1') for x, y in zip(a, b)) for a, b in zip(A, B)]; f = bits(hx(m), hx(n)); wd = (pos - 1) % 64 // 4 + 1; la = min(64, wd + 5); t = pj(r)
    w = ['Your change: letter %d, %s becomes %s' % (pos, name(m[pos - 1]), ch), '%d of the 256 bits changed: %s%%' % (f, cm(100 * f / 256, 1)), 'After rounds %d to %d: %s bits differ.' % (wd, la, ', '.join(map(str, c[wd:la + 1]))), 'After round 64: %d. In the fingerprint, %s: %d.' % (c[64], 'after the later blocks' if blk < (len(m) + 8) // 64 else 'with the start added', f)]
    q += [(i, pos, x) for x in w if x not in t] + ([(i, pos, bad(r))] if bad(r) else []) + ([(i, pos, 'picture', len(set(RED) ^ {p for p in W if p[1] < 65}))] if {p for p in RED if p[1] < 64} != {p for p in W if p[1] < 64} else [])
C.ok('5 changes: the flips, the counts after each round, and every red mark of the picture', not q, q[:3])
r = run([P(3), D(2), K(8), K(30), K(7), K(7), K(7), K(7), K(7)]); C.ok('Next, Right, Enter and Left step through the changes, and before the first comes the last', not bad(r) and has(r, 'Change 4 of 3,760: letter 4', 'Change 3,760 of 3,760: letter 40'), last(r)[1])
print('3. A thousand changes')
def order(m, k): return next(((p, c) for p, c in [L.f('C4ChangeOf', [ord(x) for x in m], k)[0::2]]))
from math import comb
PM = [comb(256, k) / 2 ** 256 for k in range(257)]; CL = [113, 117, 121, 125, 130, 134, 138, 142, 256]; ph = lambda z: math.erfc(abs(z) / math.sqrt(2))
def chip(x, k):                                  # P of chi-square with an even number of degrees of freedom
    t = s = math.exp(-x / 2)
    for i in range(1, k // 2): t *= x / 2 / i; s += t
    return s
wp = lambda p: 'P < 0.001' if p < .0005 else 'P > 0.999' if p >= .9995 else 'P = ' + cm(p, 3); q = []
for i, more in ((0, 0), (2, 0), (2, 3), (1, 0)):
    m = MSG[i]; r = run(LINK(i + 1) + [P(4), D(1)] + [D(2)] * more + [D(3), D(4)]); N = min(94 * len(m), 1000 * (more + 1), 5000); h = hx(m); ch = [order(m, k) for k in range(1, N + 1)]; fl = [bits(h, hx(m[:int(p) - 1] + chr(int(c)) + m[int(p):])) for p, c in ch]; nx = len({(p, c) for p, c in ch}); T = pj(r)
    me = sum(fl) / N; sd = math.sqrt(sum((x - me) ** 2 for x in fl) / (N - 1)); z = (me - 128) / (8 / math.sqrt(N)); ob = [sum((CL[j - 1] if j else -1) < x <= CL[j] for x in fl) for j in range(9)]; ex = [N * sum(PM[(CL[j - 1] + 1 if j else 0):CL[j] + 1]) for j in range(9)]; X = sum((o - e) ** 2 / e for o, e in zip(ob, ex)); pz, pc = ph(z), chip(X, 8)
    w = ['%s changes: mean %s, SD %s. Coins: 128 and 8.' % (cm(N), cm(me, 3), cm(sd, 3)), 'z = %s%s, %s.' % ('-' if z < 0 and cm(z, 2) != '0.00' else '', cm(z, 2), wp(pz)), 'chi-square = %s on 8 degrees of freedom, %s' % (cm(X, 2), wp(pc)), 'Nothing here says these are not coins.' if min(pz, pc) >= .05 else 'A very small P' if min(pz, pc) < .001 else 'One P is under 0.05. With two tests, coins do that 1 run in 11.']
    q += [(i, more, x, T[T.find('Could these'):][:500]) for x in w if x not in T.replace('\u2212', '-')] + ([(i, bad(r), nx)] if bad(r) or nx != N or [int(x) for x in r.G['C4_FLIPS']] != fl or sum(r.G['C4_BITC']) != sum(fl) else [])
C.ok('4 runs of 282 to 4,000 changes: all different, the flips of each, mean, SD, z, chi-square, both P', not q, q[:1])
g2 = np.random.default_rng(1); F_ = g2.binomial(256, .5, (20000, 1000)); zz = np.abs((F_.mean(1) - 128) / (8 / math.sqrt(1000))) > 1.959964; ob = np.stack([((F_ > (CL[j - 1] if j else -1)) & (F_ <= CL[j])).sum(1) for j in range(9)], 1); ex = np.array([1000 * sum(PM[(CL[j - 1] + 1 if j else 0):CL[j] + 1]) for j in range(9)]); cc = ((ob - ex) ** 2 / ex).sum(1) > 15.50731; C.ok('20,000 runs of true coins: at least one P under 0.05 in about 1 run in 11', abs(1 / (zz | cc).mean() - 11) < .6, 1 / (zz | cc).mean())
r = run([P(4), D(1), D(4)]); b = [int(x) for x in r.G['C4_BITC']]; hw = 1.96 * math.sqrt(1000) / 2; o = sum(abs(x - 500) > hw for x in b); C.ok('Bits: the squares outside the band, the least and the most', 'Outside the band: %d bits' % o in last(r) and 'least %d, most %d' % (min(b), max(b)) in last(r), last(r))
r = run(LINK(2) + [P(4), D(1), D(2)]); C.ok('all 282 changes of a message of 3 letters: a sentence', len(r.msgs) == 1 and 'All 282 changes' in r.msgs[0], r.msgs); ST.py = False; r = run([P(4), D(1), D(3)]); ST.py = True; C.ok('without Python PPL makes 100, the same ones', len(r.G['C4_FLIPS']) == 100 and [int(x) for x in r.G['C4_FLIPS']] == [bits(hx(MSG[0]), hx(MSG[0][:int(p) - 1] + chr(int(c)) + MSG[0][int(p):])) for p, c in [order(MSG[0], k) for k in range(1, 101)]])
print('4. Birthdays')
def bp(n):
    v = 1
    for k in range(n): v *= 1 - k / 365
    return 1 - v
q = []
for n in (2, 10, 22, 23, 57, 58, 70, 80): r = run([P(5), D(1), P(1), F(n), D(4)], seed=n); p = 100 * bp(n); w = '%d people: the probability that two share a birthday is %s.' % (n, 'over 99.9%' if p >= 99.95 else cm(p, 1) + '%'); a, h = (int(x) for x in r.G['C4ROOMNL']); q += [(n, w, a, h, last(r))] if bad(r) or w not in last(r) or a != 1000 or abs(h / 1000 - bp(n)) > 4.5 * math.sqrt(bp(n) * (1 - bp(n)) / 1000) + 1e-9 else []
C.ok('2 to 80 people: the probability, never "100.0%", and 1,000 rooms that fit it', not q, q[:1])
r = run([P(5), D(3), D(3)]); a, h = r.G['C4ROOMNL']; p = h / a; e = 1.96 * math.sqrt(p * (1 - p) / a); C.ok('the 95% interval for 200 rooms', '95%% interval for that proportion: about %s%% to %s%%' % (cm(100 * (p - e), 1), cm(100 * (p + e), 1)) in last(r) and a == 200, last(r)); r = run([P(5), D(3), D(1), P(2)]); C.ok('New can empty the count', r.G['C4ROOMNL'] == [0, 0] and any('No rooms filled yet.' in x for x in last(r)))
print('5. Two notes')
sh = lambda f, k, b: int(hx('NOTE %d: PAY THE BEARER %d DOLLARS' % (f, k))[:16], 16) >> 64 - b
def given(f, b): t = sh(f, 1, b); k = 2; return next((k - 1, 1, k) for k in iter(lambda c=[1]: c.__setitem__(0, c[0] + 1) or c[0], 0) if sh(f, k, b) == t)
def table(f, b):
    s = {}; k = 0
    while 1:
        k += 1; v = sh(f, k, b)
        if v in s: return k, s[v], k
        s[v] = k
def walk(f, b):
    x = 1 << b; s = sh(f, x, b); h = sh(f, s, b); e = 3
    while s != h: s = sh(f, s, b); h = sh(f, sh(f, h, b), b); e += 3
    s = x
    while 1:
        a, c = sh(f, s, b), sh(f, h, b); e += 2
        if a == c: return e, s, h
        s, h = a, c
FN = {1: given, 2: table, 3: walk}; r = run([P(6), D(1), P(1), D(1), P(4), D(2), D(3), D(4)]); PT = [[int(x) for x in p] for p in r.G['C4PTL']]; q = [p for p in PT if tuple(p[i] for i in (2, 4, 5)) != FN[p[0]](p[0] * 10000 + p[1] * 100 + p[6], p[1])]; C.ok('every finished search, two rounds: the count and both notes, worked out again', not bad(r) and not q and len(PT) > 24 and {p[6] for p in PT} == {1, 2}, (len(PT), q[:3], bad(r))); T = pj(r); q = []
for mm in (1, 2, 3):
    x, y = np.array([p[1] for p in PT if p[0] == mm], float), np.array([math.log10(p[2]) for p in PT if p[0] == mm]); b, a = np.polyfit(x, y, 1); w = '%d %s %s bits %s' % (len(x), cm(b, 4), cm(math.log10(2) / b, 2), cm(1 - ((y - a - b * x) ** 2).sum() / ((y - y.mean()) ** 2).sum(), 3)); q += [w] if w not in T else []
C.ok('the three fitted lines against NumPy', not q, (q, T[T.find('The fitted'):][:500])); C.ok('a pair that agrees in its first bits, by hashlib', (lambda p: int(p[0]) <= 256 - (int(hx('NOTE %d: PAY THE BEARER %d DOLLARS' % (p[3], p[1])), 16) ^ int(hx('NOTE %d: PAY THE BEARER %d DOLLARS' % (p[3], p[2])), 16)).bit_length() and p[1] != p[2])([int(x) for x in r.G['C4_PAIR']]))
HI = {}                                          # the help page says: from 34 bits on the first round misses 0.1505, and with a second round it holds it
def iv(R, top): P_ = [(b, math.log10(HI.setdefault((r_, b), walk(30000 + b * 100 + r_, b)[0]))) for r_ in range(1, R + 1) for b in range(8, top + 1, 2)]; x, y = map(np.array, zip(*P_)); b, a = np.polyfit(x, y, 1); n = len(x); s = math.sqrt(((y - a - b * x) ** 2).sum() / (n - 2) / ((x - x.mean()) ** 2).sum()); t = {12: 2.179, 11: 2.201, 10: 2.228, 26: 2.056, 24: 2.064}[n - 2]; return b - t * s <= .150515 <= b + t * s
C.ok('round 1 to 32 bits holds 0.1505, to 34 it does not, and with round 2 it does', iv(1, 32) and not iv(1, 34) and iv(2, 34)); L.wrap('C4SeriesRun', lambda f, m: L.p.G.update(C4ROUNDS=L.p.G['C4ROUNDS'] + 1, C4PTL=[[2, 8, 20, 1., 3, 20, 1]]) or 0); r = run([P(6), D(1), P(1)] + [x for _ in range(6) for x in (D(1), P(4))]); C.ok('six rounds: a sentence', len(r.msgs) == 1 and 'as many as it holds' in r.msgs[0] and r.G['C4ROUNDS'] == 6, r.msgs)
q = []; ST.py = False
for f, nm in ((given, 'C4GivenP'), (table, 'C4TableP'), (walk, 'C4WalkP')): L.fresh(init='C4Init'); a = L.quietly(lambda: L.f(nm, 30801, 8, 1e9)); q += [(nm, a)] if tuple(int(x) for x in a[:3]) != f(30801, 8) or a[3] != 1 else []
ST.py = True; C.ok('PPL makes the same three searches', not q, q)
print('6. Seal, check, sign')
for sd in range(4): r = run([P(7), D(2), D(3), D(4)], seed=sd); f = r.G['C4FILES']; m = MSG[0]; d = [k for k in range(40) if f[k] != m[k]]; T = last(r); C.ok('Tamper changes one character, and the page names it (%d)' % sd, not bad(r) and len(d) == 1 and 'NO match: %d of the 256 bits differ.' % bits(hx(m), hx(f)) in T and 'Character %d was changed: %s became %s. Undo restores.' % (d[0] + 1, m[d[0]], f[d[0]]) in T and 'Undo' in str(r.screens[-1]), T)
r = run([P(7), D(2), D(3), D(3), D(3), D(4)]); C.ok('a second Tamper is not possible before Undo: one character differs at the end', sum(a != b for a, b in zip(r.G['C4FILES'], MSG[0])) == 1); r = run([P(7), D(2), D(4)]); C.ok('an unchanged file: the seal matches', 'The seal matches: not one bit differs.' in last(r)); r = run([P(7), D(2), D(1), P(1), F(''), F('HELLO'), D(4)]); C.ok('an edited file: refused when empty, then "This is not the file that was sealed"', len(r.msgs) == 1 and 'at least one character' in r.msgs[0] and any('This is not the file that was sealed.' in t for t in last(r)), (r.msgs, last(r)[-2:]))
r = run([P(7), D(3), D(4)]); C.ok('Tamper and Check before a seal: sentences', len(r.msgs) == 2 and 'Seal the file first' in r.msgs[0] and 'no seal to check' in r.msgs[1], r.msgs); q = []
for k, b in ((1, 320), (2, 320), (3, 512)): r = run([P(8), D(1), P(2), P(k), D(2), D(4), D(3), D(4)], seed=k); n, d, s = int(r.G['C4_N']), int(r.G['C4_D']), int(r.G['C4_SIG']); T = pj(r); q += [] if not bad(r) and n.bit_length() == b and s == pow(int(hx(MSG[0]), 16), d, n) and pow(s, 65537, n) == int(hx(MSG[0]), 16) and has(r, 'The signature holds.', 'Python: it holds.') and 'The signature does NOT hold.' in last(r) and 'Python: it does NOT hold.' in last(r) else [(k, bad(r), last(r))]
C.ok('three keys: s = h^d mod n, it holds, and not for a changed message; the CAS and Python agree', not q, q[:1])
r = run([P(8), D(4)]); C.ok('Check before Sign: a sentence', len(r.msgs) == 1 and 'no signature to check yet' in r.msgs[0]); A_, B_ = nextprime(3 << 254), nextprime(5 << 253); NN = A_ * B_; r = run([P(8), D(1), P(2), P(4), D(2), D(4)], H={'C2_N': str(NN), 'C2_D': str(pow(65537, -1, (A_ - 1) * (B_ - 1)))}); C.ok('the key of Part 2 signs', not bad(r) and int(r.G['C4_N']) == NN and 'The signature holds.' in last(r), (bad(r), last(r)[-3:])); r = run([P(8), D(1), P(2), P(4)]); C.ok('no key of Part 2: a sentence', len(r.msgs) == 1, r.msgs)
ST.cas.up = False; r = run([P(8)], end=(P(10),)); ST.cas.up = True; C.ok('no CAS: the page Sign It says so, and the rest works', r.ended and len(r.msgs) == 1 and 'needs the CAS' in r.msgs[0], r.msgs); C.ok('the CAS is left as it was found', run([P(8), D(2)]).ended and not ST.cas.v, ST.cas.v)
print('7. The forms and the keys')
for v, w in (((0, 'x'), 'from 1 to 40'), ((41, 'x'), 'from 1 to 40'), ((2.5, 'x'), 'from 1 to 40'), ((-1, 'x'), 'from 1 to 40'), ((1E99, 'x'), 'from 1 to 40'), ((1, ''), 'one character'), ((1, 'xy'), 'one character'), ((1, 'M'), 'already M')): r = run([P(3), D(1), P(2), F(*v), F(5, 'q')]); C.ok('letter %s, "%s" is refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and r.G['C4CUSPOS'] == 5, r.msgs or r.err)
for v in (1, 81, 0, -5, 22.5, 1E99): r = run([P(5), D(1), P(1), F(v), F(30)]); C.ok('%s people are refused in words' % v, r.err is None and not r.left and len(r.msgs) == 1 and 'from 2 to 80' in r.msgs[0] and r.G['C4ROOMK'] == 30, r.msgs or r.err)
r = run([P(5), D(1), P(1), F([1, 2])]); C.ok('a list is not taken by a number field', r.msgs[:1] == ['(field refused a list)'], r.msgs); r = run([P(1), P(5), F(''), F('Ab c' * 150), K(30)], end=(P(10),)); C.ok('no message is refused; one of 600 characters is cut at 450, and the program says so', len(r.msgs) == 2 and 'at least one character' in r.msgs[0] and '450' in r.msgs[1] and r.G['C4_PRINT'] == hx(('Ab c' * 150)[:450]), r.msgs)
for p, ev in ((2, []), (3, []), (3, [D(3)]), (4, []), (5, []), (6, []), (7, []), (8, [])): r = run([P(p)] + ev); a = DR[0]; r = run([P(p)] + ev + [K(19), K(47), K(45), TAP(100, 100)]); C.ok('screen %d%s: a key or a tap without a job draws nothing' % (p, ' Rounds' if ev else ''), not bad(r) and DR[0] == a, (a, DR[0]))
r = run([P(3), D(1), NOPICK, D(1), P(2), CANCEL, E_, P(5), D(1), P(1), CANCEL, D(1), NOPICK, E_, P(6), D(1), NOPICK, E_, P(7), D(1), P(1), CANCEL, E_, P(8), D(1), P(2), NOPICK]); C.ok('Esc in every menu and form changes nothing', not bad(r) and r.G['C4_TEXT'] == MSG[0] and r.G['C4ROOMK'] == 23, bad(r))
print('8. Help and the words')
HP = {(2,): 'The Fingerprint', (2, 3): 'The Fingerprint, Block', (2, 4): 'The Fingerprint, Check', (3,): 'Change One Letter', (3, 3): 'Change One Letter, Rounds', (4,): 'A Thousand Changes, Curve', (4, 3): 'A Thousand Changes, Tests', (4, 4): 'A Thousand Changes, Bits', (5,): 'The Birthday Surprise', (6,): 'Two Notes, Chart', (6, 2): 'Two Notes, Fit', (6, 3): 'Two Notes, Pair', (6, 4): 'Two Notes, Reach', (7,): 'Seal and Check a File', (8,): 'Sign It'}; q = []
for k, w in HP.items(): r = run([P(k[0])] + [D(x) for x in k[1:]] + [D(5), E_]); q += [(k, bad(r))] if bad(r) or not any(txt(r, p)[0] == 'Help: ' + w for p in pages(r)) else []
C.ok('Help on each of the 15 pages opens the page about it, and goes back', not q, q[:3])
r = run([P(9)] + [K(8)] * 19 + [K(7)]); C.ok('About: 19 pages, there and back', not bad(r) and has(r, 'About Seals (19 of 19)', 'About Seals (18 of 19)', 'The techniques demonstrated here are')); r = run([], end=(P(10),)); C.ok('the opening page: what to do, and the version', has(r, 'What to do: pick Change one letter in the menu, and tap Next.', 'version 1.07')); C.ok('Quit gives words', r.ended and r.ret == 'CipherLab 4: see C4_Print, C4_Seal, and C4_Sig', r.ret)
# round 127: the small faults that the Virtual Calculator check found
q = []
for n in (2, 23, 60, 65, 70, 80):
    s = 1 - bp(n); r = run([P(5), D(1), P(1), F(n), D(3)], seed=n); a, h = (int(x) for x in r.G['C4ROOMNL']); T = last(r); w = 'No fair interval: about 1 room in %s has no shared day.' % cm(100 * round(.01 / s), 0) if s < .002 else 'Too few rooms yet for a fair interval: fill more.'
    q += [(n, s, T)] if bad(r) or (w not in T) == (min(h, a - h) < 10) else []
C.ok('a room of 70 or 80 people: the page says how rare a room without a shared day is, and does not say "fill more"', not q, q[:2])
r = run(LINK(4) + [P(8), D(1), P(2), P(3), D(2)] + [K(12)] * 30, seed=2); s = r.G['C4_SIG']; T = last(r); r2 = run(LINK(4) + [P(8), D(1), P(2), P(3), D(2)] + [K(12)] * 30 + [K(2)] * 30, seed=2); T2 = last(r2)
C.ok('Sign It with a long message and 512 bits: Down reaches the last digit and the last word, Up goes back', not bad(r) and not bad(r2) and len(s) > 150 and any(len(x) < 50 and x.isdigit() and s.endswith(x) for x in T) and MSG[3].split()[-1] in ' '.join(T) and s[:50] in T2 and any(MSG[3].startswith(x) and len(x) > 20 for x in T2), (bad(r), len(s), T, T2[:4]))
layout(L); C.end()
