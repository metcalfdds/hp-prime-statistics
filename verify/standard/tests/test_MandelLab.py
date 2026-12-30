"""test_MandelLab.py -- the four-point standard (verify/standard/README.md) for MandelLab. Reference: the steps of every pixel worked out again with NumPy, straight from z^2 + c with no short cut for the big heart shape. The program's own MicroPython text runs here in Python with a stand-in for hpprime."""
import types
import numpy as np
from kit_number import *
FILE = REPO + 'extras/showcase/MandelLab_beta_ver05.txt'; SRC = open(FILE, encoding='utf-8').read(); L = Lab(FILE, 'MANDELLAB'); D = S; E_ = K(4); G = lambda: L.p.G
START = 'Black points never run away.  Tap a place to look closer.'
def steps(cx, cy, w, it):
    x = cx + (np.arange(320) - 159.5) * (w / 320); y = cy - (np.arange(192) - 95.5) * (w / 320); c = x[None, :] + 1j * y[:, None]; z = np.zeros_like(c); n = np.full(c.shape, it); live = np.ones(c.shape, bool)
    for k in range(it):
        out = live & (z.real ** 2 + z.imag ** 2 > 4); n[out] = k; live &= ~out; z[live] = z[live] ** 2 + c[live]
    return n
COL = [[(0, 7, 100), (32, 107, 203), (237, 255, 255), (255, 170, 0)], [(40, 0, 0), (200, 30, 0), (255, 200, 0), (255, 255, 200)], [(0, 40, 60), (0, 140, 140), (200, 255, 200), (0, 100, 40)]]
def colors(p): return [sum(int(a + (b - a) * (s % 8) / 8 + .5) << sh for a, b, sh in zip(COL[p - 1][s // 8], COL[p - 1][(s // 8 + 1) % 4], (16, 8, 0))) for s in range(32)]
def want(cx, cy, w, it, p): n = steps(cx, cy, w, it); return np.where(n >= it, 0, np.array(colors(p))[n % 32])
# ---- the MicroPython text
CODE = compile(re.search(r'(?ms)^#PYTHON zkPyDraw\n(.*?)^#END', SRC)[1], 'zkPyDraw', 'exec')
def py(cx, cy, w, it, p, stop=None, less=0.0):
    "runs it; less = how far below itself a whole number arrives; stop = a key is down from the so many-th look on"
    V = dict(MB_CX=cx, MB_CY=cy, MB_W=w, MB_IT=it - less, MB_PAL=p - less, TICKS=1000.0); pic = np.full((192, 320), -1); cnt = np.zeros((192, 320), int); out = []; look = [0]; hp = types.ModuleType('hpprime')
    def ev(s):
        if s.startswith('MB_OUT:='): out.append(int(s[8:])); return 0
        if s.startswith('IFTE(TYPE(MOUSE'): return 0.0
        if s == 'TICKS': V['TICKS'] += 1
        return V[s]
    def fill(g, x, y, a, b, e, f): assert g == 0 and e == f and y >= 26 and y + b <= 218 and x + a <= 320; pic[y - 26:y - 26 + b, x:x + a] = f; cnt[y - 26, x] += 1
    def kb(): look[0] += 1; return 1 if stop and look[0] >= stop else 0
    hp.eval = ev; hp.fillrect = fill; hp.keyboard = kb; sys.modules['hpprime'] = hp
    try: exec(CODE, {'__name__': 'zk'})
    finally: sys.modules.pop('hpprime')
    return pic, cnt, out
print('1. The picture: every pixel against NumPy')
for nm, v in (('the whole set', (-.75, 0, 3.84, 64)), ('4 times as wide', (-.75, 0, 15.36, 32)), ('Seahorse Valley', (-.7453, .1127, .01, 256)), ('a small copy of the set', (-1.7549, 0, .04, 256))):
    p = 1 + len(nm) % 3; pic, cnt, out = py(*v, p); w = want(*v, p); C.ok('MicroPython, %s: 61,440 pixels, each worked out once' % nm, out == [1] and (pic != w).sum() <= 6 and (cnt == 1).all(), 'pixels different: %d' % (pic != w).sum())
a = py(-.75, 0, 3.84, 64, 2)[0]; b = py(-.75, 0, 3.84, 64, 2, less=1e-9)[0]; C.ok('64 steps and color set 2 that arrive a hair below themselves give the same picture', (a == b).all())
pic, cnt, out = py(-.75, 0, 3.84, 64, 1, stop=30); C.ok('MicroPython: a key ends the drawing and answers 2', out == [2] and 0 < cnt.sum() < 61440, (out, int(cnt.sum())))
L.fresh(init='zkInit')
for p in (1, 2, 3): C.ok('PPL and MicroPython have the same 32 colors, set %d' % p, [int(x) for x in L.f('zkPalette', p)] == colors(p))
random.seed(5); q = []
for v in ((-.75, 0, 3.84, 64), (-.7453, .1127, .01, 256), (.2825, .0105, .012, 256), (-1.7549, 0, .04, 256), (-.7615, -.0848, .004, 512), (-.1011, .9563, .02, 256)):
    n = steps(*v); G()['ZKIT'] = v[3]
    for _ in range(60):
        x, y = random.randrange(320), random.randrange(192); e = L.f('zkEsc', v[0] + (x - 159.5) * v[2] / 320, v[1] - (y - 95.5) * v[2] / 320)
        if int(e) != n[y, x]: q.append((v, x, y, e, int(n[y, x])))
C.ok('PPL: the steps of 360 points in the six places', len(q) <= 2, q)
# the PPL drawing, its steps read from the table, so that each block can be followed
T = steps(-.75, 0, 3.84, 64); pic = np.full((192, 320), -1); cnt = np.zeros((192, 320), int); real = L.p.ns['f_ZKESC']; poll = L.p.ns['f_ZKPOLL']; rect = L.p.b_RECT_P
def esc(x, y): X, Y = (x + .75) / .012 + 159.5, 95.5 - y / .012; assert abs(X - round(X)) + abs(Y - round(Y)) < 1e-6; return int(T[round(Y), round(X)])
def put(g, x, y, X, Y, e, f=None): x, y, X, Y = map(int, (x, y, X, Y)); pic[y - 26:Y - 25, x:X + 1] = int(f); cnt[y - 26, x] += 1
L.fresh(init='zkInit'); L.p.ns['f_ZKESC'] = esc; L.p.ns['f_ZKPOLL'] = lambda: 0; L.p.b_RECT_P = put
got = L.f('zkPplDraw'); L.p.ns['f_ZKESC'] = real; L.p.ns['f_ZKPOLL'] = poll; L.p.b_RECT_P = rect
C.ok('PPL draws the same picture, each of the 61,440 pixels once', got == 1 and (cnt == 1).all() and (pic == want(-.75, 0, 3.84, 64, 1)).all(), (got, int((cnt != 1).sum())))
# ---- sessions: the two engines replaced by a list of what happens to each drawing (1 = whole; an event = the press that stops it)
PLAN = []; SEEN = []; PYOK = [1]
def one(kind):
    g = G(); a = PLAN.pop(0) if PLAN else 1; SEEN.append((kind, float(g['ZKCX']), float(g['ZKCY']), float(g['ZKW']), int(g['ZKIT']), int(g['ZKPAL']), a if a == 1 else 0, [t[1] for t in visible(L.p.cur['G0'])])); L.p.ticks += 1500; return a
def press(a): g = G(); g['ZKHK'] = a[1] if a[0] == 'key' else -1; g['ZKHX'], g['ZKHY'] = (a[1], a[2]) if a[0] == 'tap' else (0, 0)
hold = []
def python(*a):
    if not PYOK[0]: raise PPLError('no answer')
    x = one('Py'); hold[:] = [] if x == 1 else [x]; G()['MB_OUT'] = 1 if x == 1 else 2; return 0
L.p.b_PYTHON = python; b0 = L.p.builtin0; L.p.builtin0 = lambda n: 'zkPyDraw' if n == 'ZKPYDRAW' else b0(n); L.wrap('zkCatch', lambda f: press(hold.pop()) or 1)
def ppl_(f): x = one('PPL'); return 1 if x == 1 else press(x) or 0
L.wrap('zkPplDraw', ppl_); DRW = []; L.wrap('zkDraw', lambda f: DRW.append(1) or f())
def run(ev, plan=(), end=(E_,), ok=1, **k): PLAN[:] = list(plan); SEEN.clear(); DRW.clear(); PYOK[0] = ok; return L.run([K(1)] + ev + list(end), tmax=30, **k)
def bad(r): return (r.err, r.left, r.msgs, PLAN) if r.err or r.left or r.msgs or PLAN else None
view = lambda i=-1: SEEN[i][1:5]; two = lambda r, i=-2: txt(r, pages(r)[i])[:2]; near = lambda a, b: all(abs(x - y) < 1e-12 for x, y in zip(a, b))
PL = [(-.75, 0, 3.84, 64), (-.7453, .1127, .01, 256), (.2825, .0105, .012, 256), (-1.7549, 0, .04, 256), (-.7615, -.0848, .004, 512), (-.1011, .9563, .02, 256)]
print('2. Moving about')
r = run([]); C.ok('the first picture: the whole set, 64 steps, and a sentence that says what to do', not bad(r) and SEEN[0][:6] == ('Py',) + PL[0] + (1,) and START in last(r), (bad(r), last(r)))
C.ok('while it draws: "a key or a tap stops it"', 'Drawing ... press any key or tap the screen to stop it.' in SEEN[0][7], SEEN[0][7])
r = run([K(33), K(33), K(33)]); C.ok('a key without a job draws nothing', not bad(r) and len(SEEN) == 1 and len(DRW) == 1, len(DRW))
for i, v in enumerate(PL):
    r = run([D(6), P(1), P(i + 1), D(1)]); w = ('Drawing ... press any key or tap the screen to stop it.', 'Drawing: this many steps take longer.  Press any key to stop it.')[v[3] >= 256]
    C.ok('place %d: its middle, width and steps; Back brings the whole set with 64 steps' % (i + 1), not bad(r) and near(SEEN[1][1:5], v) and view() == PL[0] and w in SEEN[1][7] and L.p.G['ZKHIST'] == [], SEEN[1:])
r = run([D(6), P(1), P(2), D(3), D(3), K(8), D(1), D(1)]); C.ok('Back after two times Steps and an arrow: the place with the steps it had then', not bad(r) and [s[4] for s in SEEN] == [64, 256, 512, 1024, 1024, 1024, 64], [s[1:5] for s in SEEN])
c = (-.75, 0., 3.84); q = []; r = run([TAP(100, 60), TAP(300, 200), K(50), K(45), K(7), K(2), K(12), K(8)]); m = list(c)
for i, (x, y, z) in enumerate(((100, 60, .25), (300, 200, .25), (159.5, 121.5, .25), (0, 0, 4))):
    if z < 1: m = [m[0] + (x - 159.5) * m[2] / 320, m[1] - (y - 121.5) * m[2] / 320, m[2] / 4]
    else: m[2] *= 4
    if not near(SEEN[i + 1][1:4], m): q.append((i, SEEN[i + 1], m))
for i, (dx, dy) in enumerate(((-1, 0), (0, 1), (0, -1), (1, 0))):
    m[0] += dx * m[2] / 4; m[1] += dy * m[2] / 4
    if not near(SEEN[i + 5][1:4], m): q.append((i + 5, SEEN[i + 5], m))
C.ok('a tap puts its place in the middle, 4 times closer; + and \u2212 and the four arrows', not bad(r) and not q and len(SEEN) == 9, q or bad(r), )
r = run([D(1)]); C.ok('Back at the first picture: a sentence, and no new drawing', not bad(r) and len(SEEN) == 1 and has(r, 'This is the first picture: there is no picture before it.'))
r = run([D(2), D(2)]); C.ok('Out: 15.36 wide at most, then a sentence', not bad(r) and [s[3] for s in SEEN] == [3.84, 15.36] and has(r, 'This is as far out as the picture goes.'))
r = run([K(8)] * 33 + [D(1)] * 31); C.ok('Back keeps 30 views, then says so', not bad(r) and len(SEEN) == 64 and has(r, 'This is the first picture'), len(SEEN))
r = run([D(3)] * 5); C.ok('Steps: 64 to 1,024, then 32', not bad(r) and [s[4] for s in SEEN] == [64, 128, 256, 512, 1024, 32])
r = run([D(6), P(3), D(6), P(3)]); C.ok('Fewer steps: 32 is the fewest', not bad(r) and [s[4] for s in SEEN] == [64, 32] and has(r, '32 steps is the fewest.'))
r = run([D(4)] * 3); C.ok('Colors: three sets, each drawn again', not bad(r) and [s[5] for s in SEEN] == [1, 2, 3, 1])
for ok, lo in ((1, 1e-10), (0, 3e-7)):
    r = run([K(50)] * 20, ok=ok); w = [s[3] for s in SEEN]; W = max(640 * 10 ** (math.floor(math.log10(.75)) - 11), lo) if ok else lo
    C.ok('%s: + stops at the last width its numbers allow, %.2g' % ('MicroPython' if ok else 'PPL', w[-1]), not bad(r) and w[-1] >= W > w[-1] / 4 and has(r, "This is as far in as the calculator's numbers can go."), w[-1])
print('3. The line at the top')
q = []
for n in range(0, 15):
    r = run([K(50)] * n + [K(33), D(6), NOPICK]); z = 4 ** n
    if n > 13 and has(r, 'as far in'): continue
    L2 = [t for i in pages(r) for t in txt(r, i)[1:2]][-1]; k = max(0, len(str(z)) - 3); s = '{:,}'.format(int(z / 10 ** k + .5) * 10 ** k); s = ('' if int(s.replace(',', '')) == z else 'about ') + s
    if L2 != 'Magnified %s times.  MicroPython took 1.5 s.' % s and START not in L2: q.append((n, L2, s))
    if not mi(txt(r, -1)[0]).startswith('Middle ') and n: q.append(txt(r, -1)[0])
C.ok('the magnification, "about" only where it is rounded, for 1 to 4^14 times', not q, q)
r = run([D(2), D(6), NOPICK]); C.ok('Out: 0.25 times', has(r, 'Magnified 0.25 times.'), last(r))
r = run([D(6), P(1), P(5), D(6), NOPICK]); C.ok('3.84 / 0.004: 960 times', has(r, 'Magnified 960 times.'), last(r)); r = run([D(6), P(1), P(5), K(50), K(50), D(6), NOPICK]); C.ok('15,360 times is given as about 15,400', has(r, 'Magnified about 15,400 times.'), last(r))
r = run([D(6), P(2), D(6), NOPICK]); C.ok('Draw with PPL only: PPL draws, and warns of the minutes', not bad(r) and SEEN[-1][0] == 'PPL' and 'PPL is drawing, which takes minutes.  Press any key to stop it.' in SEEN[-1][7] and has(r, 'PPL took 1.5 s.'))
r = run([], ok=0); C.ok('when MicroPython does not answer, PPL draws', not bad(r) and SEEN[0][0] == 'PPL' and r.G['ZKENG'] == 2)
print('4. A drawing that is stopped')
r = run([E_], plan=[D(5)]); C.ok('Help during the drawing: page 1, then the picture is drawn again to its end, with its sentence', not bad(r) and [s[6] for s in SEEN] == [0, 1] and has(r, 'MandelLab help 1/4: What you see') and START in last(r) and r.G['ZKDONE'] == 1, (bad(r), [s[6] for s in SEEN], last(r)))
r = run([NOPICK], plan=[D(6)]); C.ok('the menu during the drawing, left with Esc: drawn again', not bad(r) and [s[6] for s in SEEN] == [0, 1] and r.G['ZKDONE'] == 1)
r = run([], plan=[D(1)]); C.ok('Back during the first drawing: the refusal is read, and the picture is drawn', not bad(r) and [s[6] for s in SEEN] == [0, 1] and has(r, 'This is the first picture'), last(r))
r = run([TAP(100, 5)], plan=[K(33)]); C.ok('another key stops it: the line says so, and a tap on it finishes the picture', not bad(r) and [s[6] for s in SEEN] == [0, 1] and has(r, 'Stopped after 1.5 s.  Tap this line to finish it.') and r.G['ZKDONE'] == 1, last(r))
r = run([TAP(100, 5)]); C.ok('a tap on that line of a whole picture does nothing', not bad(r) and len(SEEN) == 1)
r = run([], plan=[TAP(100, 5)]); C.ok('a tap on the line during the drawing only stops it', not bad(r) and [s[6] for s in SEEN] == [0] and r.G['ZKDONE'] == 0)
r = run([], plan=[TAP(200, 100)]); C.ok('a tap on the picture during the drawing zooms in there', not bad(r) and [s[6] for s in SEEN] == [0, 1] and abs(view()[2] - .96) < 1e-12)
r = run([], plan=[E_], end=()); C.ok('Esc during the drawing ends the program', not bad(r) and r.ended and 'magnified 1 times' in r.ret, r.ret)
r = run([E_], plan=[1, D(5)], end=()); r = run([D(4), E_], plan=[1, D(5)]); C.ok('the same with the PPL and MicroPython pictures after the first', not bad(r) and [s[6] for s in SEEN] == [1, 0, 1], [s[6] for s in SEEN])
print('5. Help, the end, the widths')
for ev, p in (([], 1), ([K(8)], 3)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d %s' % (p, 'once you have moved' if p > 1 else 'at the start'), not bad(r) and has(r, 'MandelLab help %d/4' % p))
r = run([D(5), K(8), K(8), K(8), K(7), K(7), K(7), K(7), E_]); C.ok('right goes on, left goes back, and stays on page 1', not bad(r) and re.findall(r'help (\d)/4', ' '.join(txt(r, i)[0] for i in pages(r))) == list('12343211'), re.findall(r'help (\d)/4', ' '.join(txt(r, i)[0] for i in pages(r))))
r = run([D(6), P(1), P(6)]); v = r.G['MB_VALS']; C.ok('MB_VALS: middle, width, steps, engine, ms', near(v[:4], PL[5]) and v[4] == 1 and v[5] >= 1500, v); C.ok('the words of the end', r.ret == 'MandelLab: magnified 192 times, 256 steps; see MB_VALS', r.ret)
r = run([D(6), P(5)], end=()); C.ok('Quit in the menu', not bad(r) and r.ended)
r = run([]); C.ok('the opening page says what to do', 'Tap a spot near the edge of the colored picture.' in ' '.join(txt(r, 0)) and 'beta ver05' in txt(r, 0))
layout(L); C.end()
