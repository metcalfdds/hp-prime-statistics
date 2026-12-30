"""test_CipherLab5.py -- the four-point standard (verify/standard/README.md) for CipherLab5_Claude. References: an encoder and a reader for QR codes written again here from the standard (tables, format and version bits, the path, the masks, their scores), Reed and Solomon's check words by the zeros of the polynomial, hashlib and Python's whole numbers for the envelope, the binomial model and the chi-square. The reader takes the squares from what the program draws. The CAS, hpprime and the clock are stand-ins (kit_cipher.py); the program's own MicroPython text runs in Python."""
import hashlib, itertools
import numpy as np
from math import comb
from kit_cipher import *
FILE = REPO + 'cipherlab/CipherLab5_Claude.txt'; L = Lab(FILE, 'CIPHERLAB5_CLAUDE'); D = S; E_ = K(4); DR = [0]
ST = hook(L, 'C5', 'c5Py', FILE, lambda t: -1 if t == 'GETKEY' else [float(x) for x in L.p.G['C5_ROWS']] if t == 'C5_Rows' else (_ for _ in ()).throw(KeyError(t))); ST.step = 100
L.wrap('C5Title', lambda f, *a: DR.__setitem__(0, DR[0] + 1) or f(*a))
for q in ('C5ExpRun', 'C5Build', 'C5RunPy', 'C5ReadCode', 'C5ScoreAll'): L.wrap(q, lambda f, *a: L.quietly(f, *a))
L.p.b_EXPR = lambda t, *a: L.p.H[t.upper()] if t.upper() in L.p.H else (_ for _ in ()).throw(PPLError(t))
def run(ev, end=(E_, P(9)), **k): DR[0] = 0; ST.cas.v.clear(); return L.run([K(30)] + ev + list(end), tmax=100, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
I = lambda l: [int(x) for x in l]; cm = lambda v, n=0: '{:,.{}f}'.format(math.floor(abs(v) * 10 ** n + .5) / 10 ** n, n); pj = lambda r: re.sub(' +', ' ', ' | '.join(' '.join(txt(r, i)) for i in pages(r))); hx = lambda s: int(hashlib.sha256(s.encode()).hexdigest(), 16); g = random.Random(5)
L.fresh(init='C5Init'); MSG = [L.f('C5Sample', i) for i in (1, 2, 3)]; LINK = L.p.G['C5_LINK']; KN, KD = int(L.p.G['C5_KN']), int(L.p.G['C5_KD']); LONG = ''.join(chr(g.randrange(33, 127)) for _ in range(195)); TYPE = lambda s: [P(1), P(4), F(s), K(30)]; LV = lambda v: [D(1), P(1), P(v + 1)]
# ---- the QR code, written again
EC = [[7, 10, 15, 20, 26, 18, 20, 24, 30, 18, 20, 24, 26, 30, 22, 24, 28, 30, 28, 28], [10, 16, 26, 18, 24, 16, 18, 22, 22, 26, 30, 22, 22, 24, 24, 28, 28, 26, 26, 26], [13, 22, 18, 26, 18, 24, 18, 22, 20, 24, 28, 26, 24, 20, 30, 24, 28, 28, 26, 30], [17, 28, 22, 16, 22, 28, 26, 26, 24, 28, 24, 28, 22, 24, 24, 30, 28, 28, 26, 28]]
NB = [[1, 1, 1, 1, 1, 2, 2, 2, 2, 4, 4, 4, 4, 4, 6, 6, 6, 6, 7, 8], [1, 1, 1, 2, 2, 4, 4, 4, 5, 5, 5, 8, 9, 9, 10, 10, 11, 13, 14, 16], [1, 1, 2, 2, 4, 4, 6, 6, 8, 8, 8, 10, 12, 16, 12, 17, 16, 18, 21, 20], [1, 1, 2, 4, 4, 4, 5, 6, 8, 8, 11, 11, 16, 16, 18, 16, 19, 21, 25, 25]]
AL = {1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26], 5: [6, 30], 6: [6, 34], 7: [6, 22, 38], 8: [6, 24, 42], 9: [6, 26, 46], 10: [6, 28, 50], 11: [6, 30, 54], 12: [6, 32, 58], 13: [6, 34, 62], 14: [6, 26, 46, 66], 15: [6, 26, 48, 70], 16: [6, 26, 50, 74], 17: [6, 30, 54, 78], 18: [6, 30, 56, 82], 19: [6, 30, 58, 86], 20: [6, 34, 62, 90]}
MASK = [lambda r, c: (r + c) % 2, lambda r, c: r % 2, lambda r, c: c % 3, lambda r, c: (r + c) % 3, lambda r, c: (r // 2 + c // 3) % 2, lambda r, c: r * c % 2 + r * c % 3, lambda r, c: (r * c % 2 + r * c % 3) % 2, lambda r, c: ((r + c) % 2 + r * c % 3) % 2]
EXP = [1]
for _ in range(254): x = EXP[-1] * 2; EXP.append(x ^ 0x11d if x > 255 else x)
LOG = {v: i for i, v in enumerate(EXP)}; mul = lambda a, b: EXP[(LOG[a] + LOG[b]) % 255] if a and b else 0
def bch(v, gen, n): x = v << n; [x := x ^ gen << i for i in range(x.bit_length() - gen.bit_length(), -1, -1) if x >> (i + gen.bit_length() - 1) & 1]; return v << n | x
@__import__('functools').lru_cache(None)
def fixed(v):
    "the squares that carry no words (kind) and their colours, without the format; and the path"
    n = 17 + 4 * v; k = np.zeros((n, n), int); m = np.zeros((n, n), int)
    for r, c in ((0, 0), (0, n - 7), (n - 7, 0)):
        for i in range(-1, 8):
            for j in range(-1, 8):
                if 0 <= r + i < n and 0 <= c + j < n: k[r + i, c + j] = 1; m[r + i, c + j] = 0 <= i < 7 and 0 <= j < 7 and max(abs(i - 3), abs(j - 3)) != 2
    for i in range(8, n - 8): k[6, i] = k[i, 6] = 1; m[6, i] = m[i, 6] = 1 - i % 2
    for a in AL[v]:
        for b in AL[v]:
            if (a, b) not in ((6, 6), (6, AL[v][-1]), (AL[v][-1], 6)): k[a - 2:a + 3, b - 2:b + 3] = 1; m[a - 2:a + 3, b - 2:b + 3] = [[max(abs(i), abs(j)) != 1 for j in range(-2, 3)] for i in range(-2, 3)]
    k[8, :9] = k[:9, 8] = 1; k[8, n - 8:] = 1; k[n - 8:, 8] = 1; m[n - 8, 8] = 1
    if v >= 7:
        w = bch(v, 0x1f25, 12)
        for i in range(18): k[n - 11 + i % 3, i // 3] = k[i // 3, n - 11 + i % 3] = 1; m[n - 11 + i % 3, i // 3] = m[i // 3, n - 11 + i % 3] = w >> i & 1
    path = []; up = True; c = n - 1
    while c > 0:
        c -= c == 6
        for r in (range(n - 1, -1, -1) if up else range(n)): path += [(r, x) for x in (c, c - 1) if not k[r, x]]
        up = not up; c -= 2
    return n, k, m, path
def fmtput(m, n, lv, mk):
    f = bch([1, 0, 3, 2][lv] << 3 | mk, 0x537, 10) ^ 0x5412; A = [(8, i) for i in (0, 1, 2, 3, 4, 5, 7, 8)] + [(i, 8) for i in (7, 5, 4, 3, 2, 1, 0)]; B = [(n - 1 - i, 8) for i in range(7)] + [(8, n - 8 + i) for i in range(8)]
    for P_ in (A, B):
        for i, (r, c) in enumerate(P_): m[r, c] = f >> 14 - i & 1
def blocks(v, lv): n, k, m, path = fixed(v); nw = len(path) // 8; b, e = NB[lv][v - 1], EC[lv][v - 1]; d = nw - b * e; return nw, e, [d // b + (i >= b - d % b) for i in range(b)]
def need(v, nd): return 4 + (8 if v < 10 else 16) + 8 * len(LINK) + 4 + (10 if v < 10 else 12) + nd // 3 * 10 + (0, 4, 7)[nd % 3]
fits = lambda nd, lv: next((v for v in range(1, 21) if need(v, nd) <= 8 * sum(blocks(v, lv)[2])), 0)
def rsenc(d, e):
    G_ = [1]
    for i in range(e): G_ = [a ^ mul(b, EXP[i]) for a, b in zip(G_ + [0], [0] + G_)]
    r = list(d) + [0] * e
    for i in range(len(d)):
        c = r[i]
        for j, x in enumerate(G_): r[i + j] ^= mul(c, x)
    return r[-e:]
def order(ds, e): o = [(b, i) for i in range(max(ds)) for b in range(len(ds)) if i < ds[b]]; return o + [(b, ds[b] + i) for i in range(e) for b in range(len(ds))]
def code(digs, lv, mk):
    v = fits(len(digs), lv); n, k, m, path = fixed(v); m = m.copy(); nw, e, ds = blocks(v, lv); a = format(4, '04b') + format(len(LINK), '0%db' % (8 if v < 10 else 16)) + ''.join(format(ord(c), '08b') for c in LINK) + '0001' + format(len(digs), '0%db' % (10 if v < 10 else 12)) + ''.join(format(int(digs[i:i + 3]), '0%db' % (0, 4, 7, 10)[len(digs[i:i + 3])]) for i in range(0, len(digs), 3)); cap = 8 * sum(ds); a += '0' * min(4, cap - len(a)); a += '0' * (-len(a) % 8); w = [int(a[i:i + 8], 2) for i in range(0, len(a), 8)]; w += list(itertools.islice(itertools.cycle((236, 17)), cap // 8 - len(w)))
    B = []
    for d in ds: B.append(w[:d] + rsenc(w[:d], e)); w = w[d:]
    s = ''.join(format(B[b][i], '08b') for b, i in order(ds, e)); s += '0' * (len(path) - len(s))
    for (r, c), x in zip(path, s): m[r, c] = int(x) ^ (MASK[mk](r, c) == 0)
    fmtput(m, n, lv, mk); return m
def score(m):
    n = len(m); s1 = s3 = 0
    for l in list(m) + list(m.T):
        R = [(int(v), len(list(q))) for v, q in itertools.groupby(l)]; s1 += sum(k - 2 for v, k in R if k >= 5); R = ([(0, 0)] if R[0][0] else []) + R + ([(0, 0)] if R[-1][0] else []); R[0] = (0, R[0][1] + n); R[-1] = (0, R[-1][1] + n); w = [k for v, k in R]
        for i in range(0, len(w) - 6, 2):
            h = w[i + 1]
            if w[i + 1:i + 6] == [h, h, 3 * h, h, h]: s3 += (w[i] >= 4 * h and w[i + 6] >= h) + (w[i + 6] >= 4 * h and w[i] >= h)
    b = m[:-1, :-1] + m[1:, :-1] + m[:-1, 1:] + m[1:, 1:]; dark = int(m.sum()); t = n * n; k = 0
    while not (45 - 5 * k) * t <= 100 * dark <= (55 + 5 * k) * t: k += 1
    return [s1, 3 * int(((b == 0) | (b == 4)).sum()), 40 * s3, 10 * k]
def read(m):
    "the link and the digits, from the squares alone; every block must have a clean set of check words"
    n = len(m); v = (n - 17) // 4; A = [(8, i) for i in (0, 1, 2, 3, 4, 5, 7, 8)] + [(i, 8) for i in (7, 5, 4, 3, 2, 1, 0)]; f = int(''.join(str(m[p]) for p in A), 2) ^ 0x5412; assert bch(f >> 10, 0x537, 10) == f; lv, mk = [1, 0, 3, 2].index(f >> 13), f >> 10 & 7; path = fixed(v)[3]; nw, e, ds = blocks(v, lv); s = ''.join(str(m[p] ^ (MASK[mk](*p) == 0)) for p in path); B = [[0] * (d + e) for d in ds]
    for j, (b, i) in enumerate(order(ds, e)): B[b][i] = int(s[8 * j:8 * j + 8], 2)
    for b in B:
        for i in range(e):
            y = 0
            for x in b: y = mul(y, EXP[i]) ^ x
            assert y == 0
    a = ''.join(format(x, '08b') for b, d in zip(B, ds) for x in b[:d]); o = []; p = 0
    while p < len(a) - 4 and a[p:p + 4] != '0000':
        if a[p:p + 4] == '0100': k = 8 if v < 10 else 16; c = int(a[p + 4:p + 4 + k], 2); p += 4 + k; o.append(''.join(chr(int(a[p + 8 * i:p + 8 * i + 8], 2)) for i in range(c))); p += 8 * c
        else:
            k = 10 if v < 10 else 12; c = int(a[p + 4:p + 4 + k], 2); p += 4 + k; t = ''
            while c: q = min(3, c); z = (0, 4, 7, 10)[q]; t += format(int(a[p:p + z], 2), '0%dd' % q); p += z; c -= q
            o.append(t)
    return o + [lv]
def paint(scr):
    A = np.full((240, 320), 0xffffff)
    for z in scr:
        if z[0] == 'R' and z[3] >= z[1]: A[int(z[2]):int(z[4]) + 1, int(z[1]):int(z[3]) + 1] = z[-1] if len(z) > 6 else z[5]
    return A
def squares(r, i, n, px, x0, y0): A = paint(r.screens[i][1]); return A[y0 + 4 * px + px // 2:y0 + (4 + n) * px:px, x0 + 4 * px + px // 2:x0 + (4 + n) * px:px]
RGB = lambda a, b, c: a * 65536 + b * 256 + c
def opened(digs, kn=KN, kd=KD):
    "the envelope opened with whole numbers: the text, and whether the signature holds"
    nb = int(digs[2]); p = 3; t = ''
    for _ in range(nb): x = pow(int(digs[p:p + 97]), kd, kn); t += x.to_bytes((x.bit_length() + 7) // 8, 'big').decode(); p += 97
    n = kn; w = 97
    if digs[1] == '1': w = int(digs[p:p + 3]); n = int(digs[p + 3:p + 3 + w]); p += 3 + w
    return t, len(digs) == p + w and pow(int(digs[p:]), 65537, n) == hx(t)
print('1. The envelope')
C.ok('the CipherLab key: two primes, 320 bits, and d undoes 65,537', (lambda f: KN.bit_length() == 320 and pow(pow(2, 65537, KN), KD, KN) == 2)(0)); q = []
for i, (m, ev) in enumerate([(MSG[0], []), (MSG[1], [P(1), P(2), K(30)]), (MSG[2], [P(1), P(3), K(30)]), (LONG, TYPE(LONG)), ('x', TYPE('x')), ('a' * 39, TYPE('a' * 39)), ('b' * 40, TYPE('b' * 40))]):
    r = run(ev + [P(2), D(3)]); d = r.G['C5_DIGITS']; T = last(r); nb = -(-len(m) // 39); h = '%064x' % hx(m)
    q += [(i, bad(r), T)] if bad(r) or d[:3] != '10%d' % nb or opened(d) != (m, True) or int(r.G['C5_SIG']) != pow(hx(m), KD, KN) or 'The envelope: %s digits.' % cm(3 + 97 * nb + 97) not in T or 'Check: It opens to the message, and the signature holds.' not in T or 'Python: It opens to the message, and the signature holds.' not in T or not all(h[8 * k:8 * k + 8] in T for k in range(8)) else []
C.ok('7 messages from 1 to 195 characters: fingerprint, signature, blocks, and both checks', not q, q[:1])
r = run([P(2), D(2), D(3), D(2), D(3), D(2), D(3), D(4), E_]); T = pj(r); a = r.G['C5_DIGITS']; C.ok('Tamper: digit 41, then the last digit, then Undo; both readers catch each', not bad(r) and T.count('Digit 41 has been changed.') == 2 and T.count('Its last digit has been changed.') == 2 and T.count('Python: These digits do not open to a message.') == 1 and T.count('Check: It opens, but the signature does NOT hold.') == 1 and r.G['C5_HAND'] == a, T[-900:])
q = []
for k, b in ((1, 320), (2, 320), (3, 512)): r = run([P(2), D(1), P(2), P(k), D(3), D(4)], end=(E_, E_, P(9)), seed=k); d = r.G['C5_DIGITS']; t = pj(r); n = int(r.G['C5_N']); q += [] if not bad(r) and n.bit_length() == b and opened(d) == (MSG[0], True) and d[1] == '01'[k > 1] and 'Python: It opens to the message, and the signature holds.' in t and ("the signer's n" in t) == (k > 1) and 'Digits %d to %d: the signature' % (len(d) - len(str(n)) + 1, len(d)) in t else [(k, bad(r), t[-500:])]
C.ok('three signing keys: the envelope opens, and the page Digits names each part', not q, q[:1])
A_, B_ = nextprime(3 << 254), nextprime(5 << 253); NN = A_ * B_; H2 = {'C2_N': str(NN), 'C2_D': str(pow(65537, -1, (A_ - 1) * (B_ - 1)))}; r = run([P(2), D(1), P(2), P(4), D(3)], H=H2); C.ok('the key of Part 2 signs', not bad(r) and int(r.G['C5_N']) == NN and opened(r.G['C5_DIGITS']) == (MSG[0], True), bad(r)); r = run([P(2), D(1), P(2), P(4)]); C.ok('no key of Part 2: a sentence, and the old key stays', len(r.msgs) == 1 and 'Part 2 has left no key' in r.msgs[0] and int(r.G['C5_N']) == KN, r.msgs)
ST.py = False; r = run([P(2), D(3)]); ST.py = True; C.ok('without Python: words', 'Python did not answer.' in last(r) and 'Check: It opens to the message, and the signature holds.' in last(r)); ST.cas.up = False; r = run([], end=()); ST.cas.up = True; C.ok('no CAS: a sentence, and the program ends', len(r.msgs) == 1 and 'need the CAS' in r.msgs[0] and r.err is None, r.msgs)
print('2. The code')
q = []
for v in range(1, 21):
    n, k, m, path = fixed(v)
    for lv in range(4): nw, e, ds = blocks(v, lv); q += [(v, lv)] if I([L.f('C5Ecw', v, lv), L.f('C5Nbl', v, lv), L.f('C5Cap', v, lv), IPR := L.f('C5Raw', v)])[:3] != [e, len(ds), sum(ds)] or int(IPR) // 8 != nw else []
C.ok('the tables: check words, blocks and room of 80 codes (20 versions, 4 levels)', not q, q[:5]); q = []; CK = {}
CASES = [([], 0), ([], 1), ([], 2), ([], 3), ([P(1), P(2), K(30)], 0), ([P(1), P(3), K(30)], 0), ([P(1), P(3), K(30)], 2), (TYPE(LONG), 0), (TYPE(LONG), 3)]
for ev, lv in CASES:
    r = run(ev + [P(4)] + (LV(lv) if lv else [])); d = r.G['C5_DIGITS']; v, n, l, mk, s = I(r.G['C5_CODE']); M = np.array(I(r.G['C5MODL'])).reshape(n, n); W = [code(d, lv, k) for k in range(8)]; Z = [score(w) for w in W]; to = [sum(z) for z in Z]; T = ' '.join(last(r)); CK[v, l] = 1
    ok = not bad(r) and v == fits(len(d), lv) and l == lv and (M == W[mk]).all() and mk == to.index(min(to)) and s == min(to) and I(r.G['C5SCOREL']) == [x for z in Z for x in z + [sum(z)]] and 'PPL and Python built it apart, and agree in every square.' in T and '%d squares a side. Level %s. Mask %d, score %s.' % (n, 'LMQH'[lv], mk, cm(s)) in T; q += [] if ok else [(lv, v, bad(r), mk, to, T)]
C.ok('9 codes, versions %s: the size, every square, all 40 scores and the mask picked, against the encoder written here' % sorted({v for v, l in CK}), not q, q[:1])
ST.py = False; r = run([P(4)]); ST.py = True; d = r.G['C5_DIGITS']; v, n, l, mk, s = I(r.G['C5_CODE']); C.ok('without Python PPL makes the same code, and says so', not bad(r) and (np.array(I(r.G['C5MODL'])).reshape(n, n) == code(d, 0, mk)).all() and 'Python did not answer, so PPL scored the masks itself.' in ' '.join(last(r)))
r = run([P(4), D(4), D(4)]); C.ok('Check: PPL scores the eight masks and finds the same 40 numbers', not bad(r) and 'the same 40 numbers as Python.' in ' '.join(last(r)) and I(r.G['C5SCOREL']) == [x for k in range(8) for z in [score(code(d, 0, k))] for x in z + [sum(z)]], last(r)); q = []
for ev in ([], [P(1), P(2), K(30)], [P(1), P(3), K(30)], TYPE(LONG)):
    r = run(ev + [P(5), K(30)], end=(P(9),)); v, n = I(r.G['C5_CODE'])[:2]; px = min(6, 240 // (n + 8)); wd = (n + 8) * px; i = max(j for j in pages(r) if any('Point a phone' in t for t in txt(r, j))); G_ = squares(r, i, n, px, 0, (240 - wd) // 2); a = read((G_ == 0).astype(int)); A = paint(r.screens[i][1])[(240 - wd) // 2:(240 - wd) // 2 + wd, :wd]; b = 4 * px
    q += [] if not bad(r) and a[0] == LINK and a[1] == r.G['C5_DIGITS'] and opened(a[1]) == (r.G['C5_TEXT'], True) and set(np.unique(A)) == {0, 0xffffff} and (np.r_[A[:b].ravel(), A[-b:].ravel(), A[:, :b].ravel(), A[:, -b:].ravel()] == 0xffffff).all() else [(v, bad(r), a[0][:40])]
C.ok('4 pictures for the phone: read from the screen, they give the link and the envelope, and it opens; four squares of white all round', not q, q[:1])
print('3. A level that does not fit')
KEY5 = [P(2), D(1), P(2), P(3), E_]; q = []
for ev, seed in ((TYPE(LONG) + KEY5, 3), (TYPE('c' * 160) + KEY5, 4)):
    for lv in (1, 2, 3):
        r = run(ev + [P(3)] + LV(lv) + [E_, P(4), E_, P(6), E_, P(7)], seed=seed); nd = len(r.G['C5_DIGITS']); w = next(x for x in range(lv, -1, -1) if fits(nd, x)); m = [] if w == lv else ['At level %s the envelope (%d digits) needs a bigger code than this Lab draws. The highest level that fits is %s, so that is used.' % ('LMQH'[lv], nd, 'LMQH'[w])]
        q += [(nd, lv, w)] if w < lv else []; C.ok('%d digits at level %s: level %s is used%s, and the four pages open' % (nd, 'LMQH'[lv], 'LMQH'[w], ', with one sentence' if m else ''), r.err is None and not r.left and r.msgs == m and I(r.G['C5_CODE'])[:3:2] == [fits(nd, w), w] and has(r, 'Build the Code', 'Damage and Repair', 'How Much Damage? Version %d, level %s' % (fits(nd, w), 'LMQH'[w])), (r.err, r.left, r.msgs))
C.ok('some of them did not fit', len(q) >= 2, q); p, e = nextprime(3 << 2046), nextprime(5 << 2045); H4 = {'C2_N': str(p * e), 'C2_D': str(pow(65537, -1, (p - 1) * (e - 1)))}; r = run([P(2), D(1), P(2), P(4), E_, P(4), P(6), P(7), P(3), P(5), P(1), P(1)], end=(K(30), P(9)), H=H4); C.ok('a key of 4,096 bits fits at no level: a sentence each time, and back to the menu', r.err is None and not r.left and len(r.msgs) == 5 and all('does not fit in a code of version 20' in m for m in r.msgs), (r.err, r.left, r.msgs[:1]))
print('4. The pages of the code')
r = run([P(3)] + [K(12)] * 6 + [D(2), K(8), K(8), K(7), K(7)]); t = pj(r); d = r.G['C5_DIGITS']; nw, e, ds = blocks(8, 0); W = I(r.G['C5DATAL']); B0, B1 = W[:97], W[97:]; hexs = lambda l: ' '.join('%02X' % x for x in l); C.ok('Into code words: the counts, the last data words, and both sets of check words', not bad(r) and 'The link: %d characters as bytes: %d bits' % (len(LINK), 12 + 8 * len(LINK)) in t and 'The envelope: 294 digits, 10 bits for each 3: 994 bits' in t and hexs(W[-2:]) in t and hexs(rsenc(B0, 24)) in t and hexs(rsenc(B1, 24)) in t and 'Block 2 of 2' in t, t[-600:])
n, kd_, m_, path = fixed(8); q = []; r = run([P(4), D(3)] + [K(8)] * 3 + [K(12)] * 3 + [K(7), K(2), D(5), E_]); PG = [i for i in pages(r) if 'The path' in txt(r, i)]; od = order(ds, e); base = None
for i in PG:
    t = ' '.join(txt(r, i)); w = int(re.search(r'Word (\d+) of 242', t)[1]); b, p = od[w - 1]; Q = squares(r, i, n, 3, 0, 19); Y = {(a, c) for a in range(n) for c in range(n) if Q[a, c] in (RGB(255, 240, 150), RGB(230, 170, 0))}; dk = [int(Q[x] == RGB(230, 170, 0)) for x in path[8 * w - 8:8 * w]]; q += [] if 'block %d, place %d.' % (b + 1, p + 1) in t and Y == set(path[8 * w - 8:8 * w]) and dk == [int(np.array(r.G['C5MODL']).reshape(n, n)[x]) for x in path[8 * w - 8:8 * w]] else [(w, t[-200:], len(Y))]
C.ok('Path: words 1 to 34 on %d pages: block, place, and just their eight squares in yellow' % len(PG), not bad(r) and not q and len(PG) == 10, q[:2] or (bad(r), len(PG)))
r = run([P(4), D(2), E_, P(4), D(4)] + [K(8)] * 8 + [K(7)]); q = []
for i in pages(r):
    t = txt(r, i); w = [x for x in t if re.fullmatch('Mask [0-7]', x)]
    if w: k = int(w[0][5]); Q = squares(r, i, n, 3, 0, 19); W = code(r.G['C5_DIGITS'], 0, k); z = score(W); q += [] if ((Q == 0) == (W == 1)).all() and 'total %s' % cm(sum(z)) in re.sub(' +', ' ', ' '.join(t)) else [(k, t)]
C.ok('Masks: the picture and the score of all eight', not bad(r) and not q and len([1 for i in pages(r) if any(re.fullmatch('Mask [0-7]', x) for x in txt(r, i))]) == 10, q[:1]); r = run([P(4), D(2)]); Q = squares(r, pages(r)[-1], n, 3, 0, 19); C.ok('Parts: the squares in colour are the ones that carry no words', ((~np.isin(Q, [0, 0xffffff])) == (kd_ == 1)).mean() > .95 and all(Q[x] in (0, 0xffffff) for x in path))
print('5. Damage')
q = []; seen = set()
for sd, (nm, ev) in enumerate([('snow', [D(1)]), ('snow 2', [D(1)] * 2), ('patch', [D(2)]), ('aimed', [TAP(80, 100), D(2)]), ('both', [D(1), D(2)]), ('snow 5', [D(1)] * 5), ('patch 2', [D(2), D(2)]), ('patch b', [D(2)])], 1):
    r = run([P(6)] + ev + [D(3)], seed=sd); hit = I(r.G['C5HITL']); o = [x * n + y + 1 for x, y in path]; wr = [0] * len(ds); W_ = {(i // 8) for i, h in enumerate(hit) if h and i // 8 < nw}; [wr.__setitem__(od[w][0], wr[od[w][0]] + 1) for w in W_]; can = max(wr) <= 12; T = ' '.join(last(r)); seen.add(can)
    ok = not bad(r) and '%d squares, %s%%' % (sum(hit), cm(100 * sum(hit) / len(path), 1)) in T and '%d of 242 words hit' % len(W_) in T and ('Read! %d word%s put right.' % (len(W_), '' if len(W_) == 1 else 's') if can else 'NOT read: a block has too many wrong words.') in T and 'Python agrees.' in T and I(r.G['C5ORDL']) == o
    Q = squares(r, pages(r)[-1], n, 3, 0, 19); G_, R_ = (RGB(0, 140, 60), RGB(150, 230, 170)), (RGB(200, 0, 0), RGB(255, 160, 160)); ok = ok and {p for p in path if Q[p] in G_ + R_} == {p for p, h in zip(path, hit) if h} and (not can or all(Q[p] in G_ for p, h in zip(path, hit) if h)); q += [] if ok else [(nm, bad(r), wr, T)]
C.ok('8 damaged codes: the counts, read exactly when no block has more than 12 wrong words, the colours, and Python agrees', not q and seen == {True, False}, q[:1] or seen)
r = run([P(6), D(1), D(3), D(4)]); Q = squares(r, pages(r)[-1], n, 3, 0, 19); C.ok('Undo brings the clean picture back', not bad(r) and '0 squares, 0.0%' in ' '.join(last(r)) and ((Q == 0) == (np.array(r.G['C5MODL']).reshape(n, n) == 1)).all()); ST.py = False; r = run([P(6), D(2), D(3)]); ST.py = True; C.ok('without Python PPL reads by itself', 'Python did not answer.' in ' '.join(last(r)))
print('6. The experiment')
def model(p, v, lv): nw, e, ds = blocks(v, lv); a = 1 - (1 - p) ** 8; o = 1.; [o := o * sum(comb(d + e, k) * a ** k * (1 - a) ** (d + e - k) for k in range(e // 2 + 1)) for d in ds]; return o
def half(v, lv):
    lo, hi = 0, .5
    for _ in range(60): mid = (lo + hi) / 2; lo, hi = (mid, hi) if model(mid, v, lv) > .5 else (lo, mid)
    return 100 * lo
def chip(x, k):
    a, x = k / 2, x / 2; t = s = 1 / a; i = 1
    if x <= 0: return 1.
    while t > 1e-16 * s: t *= x / (a + i); s += t; i += 1
    return 1 - s * math.exp(-x + a * math.log(x) - math.lgamma(a))
wp = lambda p: 'P < 0.001' if p < .0005 else 'P > 0.999' if p >= .9995 else 'P = ' + cm(p, 3)
def nums(r, v, lv):
    X, R, N = [float(x) for x in r.G['C5_SX']], I(r.G['C5_SR']), I(r.G['C5_SN']); ch = df = 0
    for x, a, b in zip(X, R, N):
        ex = b * model(x / 100, v, lv)
        if b and ex >= 5 and b - ex >= 5: ch += (a - ex) ** 2 / ex + (a - ex) ** 2 / (b - ex); df += 1
    hs = -1
    for i in range(20):
        if N[i] and N[i + 1]:
            a, b = R[i] / N[i], R[i + 1] / N[i + 1]
            if a >= .5 > b: la, lb = math.log10(X[i]), math.log10(X[i + 1]); hs = 10 ** (la + (lb - la) * (a - .5) / (a - b)); break
    return ch, df, hs, half(v, lv), [100 * x / len(fixed(v)[3]) for x in I(r.G['C5BRKL'])]
q = []
for sd, k in ((1, 1), (2, 2), (3, 3)):
    r = run([P(7)] + [D(2)] * k + [D(3)], end=(E_, E_, P(9)), seed=sd); v, l = I(r.G['C5_CODE'])[:3:2]; ch, df, hs, hm, br = nums(r, v, l); T = ' '.join(txt(r, max(i for i in pages(r) if 'How Much Damage: the Numbers' in txt(r, i))))
    w = ['Scattered: %d codes at each of 21 amounts.' % (100 * k), 'Half were still read at %s%% of the squares; the model says %s%%.' % (cm(hs, 2), cm(hm, 2)), 'Chi-square test of the model: %s over %d amount%s' % (cm(ch, 2), df, '' if df == 1 else 's'), wp(chip(ch, df)) + '.', 'One patch: %d patches grown' % (40 * k), 'The middle size: %s%% of the squares (from %s%% to %s%%).' % tuple(cm(x, 2) for x in (np.median(br), min(br), max(br))), 'at about %s times the amount' % cm(np.median(br) / hs, 1)]; q += [(k, x, T) for x in w if x not in T] + ([(k, bad(r))] if bad(r) else [])
    z = [(a - b * model(x / 100, v, l)) / math.sqrt(max(1e-9, b * model(x / 100, v, l) * (1 - model(x / 100, v, l)))) for x, a, b in zip(r.G['C5_SX'], r.G['C5_SR'], r.G['C5_SN']) if 1e-3 < model(x / 100, v, l) < .999]; q += [(k, 'far from the model', z)] if max(map(abs, z)) > 4 else []
C.ok('1, 2 and 3 runs of Python: counts, both half points, chi-square, P, the patches; the codes behave as the model says', not q, q[:1])
C.ok('the model at five amounts, versions 8-L and 14-H, against the binomial', (lambda: not [1 for ver, lv in ((8, 0), (14, 3)) for _ in [L.fresh(init='C5Init'), L.p.G.update(C5LV=lv), L.f('C5Plan', ver, lv)] for x in (.002, .01, .0117, .02, .05) if abs(L.f('C5PRead', x) - model(x, ver, lv)) > 1e-9])())
ST.py = False; r = run([P(7), D(2), D(3)], end=(E_, E_, P(9)), seed=4); T = pj(r); C.ok('without Python PPL damages 20 codes and grows 5 patches', not bad(r) and 'Scattered: 20 codes at each of 21 amounts.' in T and '5 patches (PPL)' in T, T[-700:])
sn = L.p.ns['f_C5PROG']; cnt = [0]
def stopat(n): L.p.ns['f_C5PROG'] = lambda x: cnt.__setitem__(0, cnt[0] + 1) or (setattr(L.p, 'esc', L.p.looks + 1) if cnt[0] == n + 1 else setattr(L.p, 'esc', 0)) or sn(x)
stopat(3); cnt[0] = 0; r = run([P(7), D(2), D(3)], end=(E_, E_, P(9)), seed=4); T = pj(r); N = I(r.G['C5_SN']); C.ok('a run stopped after 3 amounts: "20 codes at each of the first 3 amounts" on both pages, and "Press Run again"', r.err is None and r.msgs == ['Stopped. What was done is kept.'] and N[:4] == [20, 20, 20, 0] and T.count('20 codes at each of the first 3 amounts') == 3 and 'at each of 21' not in T and 'Tap Run again.' in T, (r.err, r.msgs, N, T[-600:]))
stopat(1); cnt[0] = 0; r = run([P(7), D(2)], seed=4); C.ok('stopped after the first: "the first amount only"', '20 codes at the first amount only, 0 patches (PPL)' in last(r), last(r)); stopat(3); cnt[0] = 0; ev = [P(7), D(2), D(2), D(3)]; r = run(ev, end=(E_, E_, P(9)), seed=5); T = pj(r); C.ok('a stopped run and a full one: "20 to 40 codes at each of 21 amounts"', T.count('20 to 40 codes at each of 21 amounts') >= 2, T[-500:]); L.p.ns['f_C5PROG'] = sn; ST.py = True
# round 127: the memory of MicroPython, and the pages that did not show all they hold
import ast, random
SRC = open(FILE, encoding='utf-8').read(); PY = ast.parse(re.search(r'(?ms)^#PYTHON c5Py\n(.*?)^#END', SRC)[1]); fn = {f.name: f for f in PY.body if isinstance(f, ast.FunctionDef)}
grow = [f for f in ('job_trials', 'order_of') for x in ast.walk(fn[f]) if (isinstance(x, ast.ListComp) and any(w in ast.dump(x) for w in ("'nsq'", "'order'"))) or (isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute) and x.func.attr == 'append' and f == 'order_of')]
C.ok('the lists of 9,409 numbers are made in their full size: none grows (a growing list asked for 131,072 bytes)', not grow, grow)
for u in range(1, 21):
    ns = {}; exec(compile(ast.Module([x for x in PY.body if not (isinstance(x, (ast.Expr, ast.Import, ast.ImportFrom, ast.Try)))], []), 'c5Py', 'exec'), ns); n_, f_, b_ = ns['squares'](u)
    if ns['order_of'](n_, f_) != [r_ * n_ + c_ for r_, c_ in fixed(u)[3]]: grow.append(u)
C.ok("Python's path is the path of the standard at all 20 versions", not grow, grow)
sg = L.p.ns['f_C5PYGOT']; L.p.ns['f_C5PYGOT'] = lambda k_, l_: (_ for _ in ()).throw(PPLError('MemoryError')) if k_ == 6 else sg(k_, l_)
r = run([P(7), D(2)], seed=6); L.p.ns['f_C5PYGOT'] = sg; C.ok('Python that ends before the job is done: a sentence, and the counts stay', r.err is None and len(r.msgs) == 1 and 'Python ended before the job was done' in r.msgs[0] and '100 codes at each of 21 amounts, 0 patches (Python)' in last(r), (r.err, r.msgs, last(r)))
SD = []; sr = random.seed; random.seed = lambda *a: SD.append(a) or sr(*a); run([P(7), D(2)], seed=7); random.seed = sr; C.ok("Python's random numbers start from RANDOM", len([a for a in SD if a and isinstance(a[0], int) and a[0] > 1000]) == 1, SD)
r = run(TYPE(LONG) + [P(2), D(1), P(2), P(3), D(4)] + [K(12)] * 12, end=(E_, E_, P(9)), seed=3); T = [txt(r, i) for i in pages(r) if txt(r, i)[0].startswith('The Envelope')]; d = r.G['C5_DIGITS']; sn_ = len(str(int(r.G['C5_N'])))
C.ok("Digits with a long message and a key of one's own: all eight parts, and Down reaches the last digit", not bad(r) and all(any(w.endswith(': the signature') for w in t) and sum(w.startswith('Digits ') for w in t) == 8 for t in T) and any(w and d.endswith(w) for w in T[-1] if w.isdigit()), (bad(r), T[:1], T[-1:]))
r = run([P(2), D(4)], end=(E_, E_, P(9))); C.ok('the note of Digits names Up and Down when there is more to see', ('The up and down arrow keys scroll.' in pj(r)) == (len(r.G['C5_DIGITS']) > 400), len(r.G['C5_DIGITS']))
r = run(TYPE(LONG) + [P(2)] + [K(12)] * 4 + [K(2)] * 9, end=(E_, P(9))); r2 = run(TYPE(LONG) + [P(2)] + [K(12)] * 9, end=(E_, P(9))); t2 = ' '.join(last(r2)); C.ok('Seal: Down moves the three boxes to their last lines, Up back to the first', not bad(r) and not bad(r2) and str(r2.G['C5_SIG'])[-20:] in t2 and LONG.split()[-1][-10:] in t2 and str(r.G['C5_SIG'])[:50] in ' '.join(last(r)), (bad(r2), last(r2), last(r)))
C.ok('the touch key of the numbers fits: Stats', any('"Stats"' in l for l in SRC.split('\n')) and '"Numbers",""' not in SRC)
r = run([P(7), D(2), D(1), P(4)]); C.ok('New can empty the counts', not bad(r) and sum(r.G['C5_SN']) == 0 and 'Run damages codes at 21 amounts, then grows 40 patches.' in last(r), bad(r)); r = run([P(7), D(2), D(1), P(1), P(4)]); C.ok('another level starts the counts over', not bad(r) and sum(r.G['C5SNN']) == 0 and any('level H' in t for t in last(r)), bad(r) or last(r))
print('7. The forms and the keys')
r = run([P(1), P(4), F(''), F('Ab c' * 60), K(30)], end=(P(9),)); C.ok('no message is refused; one of 240 characters is cut at 195, and the program says so', r.err is None and len(r.msgs) == 2 and 'at least one character' in r.msgs[0] and '195' in r.msgs[1] and r.G['C5_TEXT'] == ('Ab c' * 60)[:195], r.msgs); r = run([P(1), P(4), F('caf\u00e9 "x"\n'), K(30)], end=(P(9),)); C.ok('characters that are not on the keyboard become spaces', r.G['C5_TEXT'] == 'caf  "x" ', r.G['C5_TEXT'])
for p, ev in ((2, []), (2, [D(4)]), (3, []), (4, []), (4, [D(2)]), (4, [D(3)]), (4, [D(4)]), (6, []), (7, [])): r = run([P(p)] + ev, end=(E_,) * (2 if (p, ev) == (2, [D(4)]) else 1) + (P(9),)); a = DR[0]; r = run([P(p)] + ev + [K(19), K(47), K(45), TAP(300, 170)], end=(E_,) * (2 if (p, ev) == (2, [D(4)]) else 1) + (P(9),)); C.ok('screen %d%s: a key or a tap without a job draws nothing' % (p, ' ' + str(ev[0][1]) if ev else ''), not bad(r) and DR[0] == a, (a, DR[0], bad(r)))
r = run([P(1), NOPICK, P(1), P(4), CANCEL, P(2), D(1), NOPICK, D(1), P(2), NOPICK, E_, P(3), D(1), P(1), NOPICK, D(1), P(1), P(1)]); C.ok('Esc in every menu and form changes nothing, and neither does the level in use', not bad(r) and r.G['C5_TEXT'] == MSG[0] and int(r.G['C5_N']) == KN, bad(r)); r = run([P(4)]); C.ok('the CAS is left as it was found', r.ended and not ST.cas.v, ST.cas.v)
print('8. Help and the words')
HP = {(2,): 'Seal, Sign, Lock', (2, 4): 'The Envelope', (3,): 'Into Code Words, Data', (3, 2): 'Into Code Words, Check', (4,): 'Build the Code', (4, 2): 'Build the Code, Parts', (4, 3): 'Build the Code, Path', (4, 4): 'Build the Code, Masks', (6,): 'Damage and Repair', (7,): 'How Much Damage?', (7, 2, 3): 'How Much Damage, Numbers'}; q = []
for k, w in HP.items(): r = run([P(k[0])] + [D(x) for x in k[1:]] + [D(5), E_], end=(E_,) * (2 if k in ((2, 4), (7, 2, 3)) else 1) + (P(9),)); q += [(k, bad(r))] if bad(r) or not any(txt(r, p)[0] == 'Help: ' + w for p in pages(r)) else []
C.ok('Help on each of the 11 pages opens the page about it, and goes back', not q, q[:3])
r = run([P(8)] + [K(8)] * 19 + [K(7)]); C.ok('About: 19 pages, there and back', not bad(r) and has(r, 'About the Finale (19 of 19)', 'About the Finale (18 of 19)', 'The techniques demonstrated here are')); r = run([], end=(P(9),)); C.ok('the opening page: what to do, and the version', has(r, 'What to do: pick Build the code in the menu.', 'version 1.06')); C.ok('Quit gives words', r.ended and r.ret == 'CipherLab 5: see C5_Digits, C5_Code, and C5_Stat', r.ret)
layout(L); C.end()
