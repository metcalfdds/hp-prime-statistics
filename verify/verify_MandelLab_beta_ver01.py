#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_MandelLab_beta_ver01.py -- checks MandelLab beta ver01 (6 Dec 2026, round 60), the third showcase program for the
programmers' section of the Statisticles book: the Mandelbrot set in color, drawn by MicroPython inside the PPL program, with
a PPL engine that draws the same picture when Python does not answer.  A tap zooms in 4 times about the place tapped.

Roger, 6 Dec 2026, 11:19: "I'm thinking in the Programmer's section add one example from physics, one from engineering, and one
from mathematics that really show off the HP's graphics...."; for mathematics he chose the Mandelbrot set.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as TrussLab's script, and the Python block: what it imports, what it asks PPL for, what it writes back.
  A  arithmetic: the three palettes (PPL, Python, and a model written here); the Python engine, run in CPython by
     verify/round60/py_engine.py, against a numpy model pixel for pixel at the six places; the four passes; the PPL engine,
     run by the harness, against the same model; the PPL engine again in a model of the Prime's 12 digits, beside the
     model in binary64, at the whole set and near the narrowest picture PPL allows; the header's claims about the two
     narrowest pictures; the band's numbers (the middle, the magnification) over every zoom from the start and the places.
  B  behaviour: whole runs with every soft key, key, tap and menu item, each refusal, a picture stopped by a key or a finger
     (Python and PPL), Python that does not answer, a key still held when Python starts, the four help pages, MB_VALS and
     the returned line.
  D  layout, and Z the checked file, as TrussLab's script, with the band's two lines at their widest.

    python3 verify/verify_MandelLab_beta_ver01.py            (about three minutes)
    python3 verify/verify_MandelLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, math, warnings, zipfile, subprocess, glob, types
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN, localcontext
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, os.path.join(REPO, 'verify', 'round60'))
sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, Tap, Key  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import returned_lines  # noqa: E402
import numpy as np  # noqa: E402
import py_engine as PE  # noqa: E402

PROG = os.path.join('extras', 'showcase', 'MandelLab_beta_ver01.txt')
NAME = 'MandelLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
PE.install(Harness, SRC)
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
PLACES = [(-0.75, 0.0, 3.84, 64), (-0.7453, 0.1127, 0.01, 256), (0.2825, 0.0105, 0.012, 256),
          (-1.7549, 0.0, 0.04, 256), (-0.7615, -0.0848, 0.004, 512), (-0.1011, 0.9563, 0.02, 256)]
KEYS = {1: [(0, 7, 100), (32, 107, 203), (237, 255, 255), (255, 170, 0)],
        2: [(40, 0, 0), (200, 30, 0), (255, 200, 0), (255, 255, 200)],
        3: [(0, 40, 60), (0, 140, 140), (200, 255, 200), (0, 100, 40)]}


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]
def setg(h, name, v): h.globals_[key(h, name)] = v


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def unknown_glyphs(text): return [c for c in text if str(ord(c)) not in GW]


def commas(s):
    def f(m):
        r = m.group(0)
        if m.start() > 0 and s[m.start() - 1] == '.': return r
        k = len(r) % 3 or 3
        out = r[:k]
        while k < len(r):
            out += ',' + r[k:k + 3]; k += 3
        return out
    return re.sub(r'\d{4,}', f, s)


def fx(x, d):
    """a number's text as zkF writes it: rounded once to d decimals, a half away from zero, with commas; the minus sign
    that STRING writes; and no more than 12 significant digits, as STRING(x, 2, d) writes on the Prime (a number of 1 or
    more keeps 12 less its whole digits as decimals: ppl_run_v3e's note on v3d)"""
    q = Decimal(repr(float(x)))
    t = '{:f}'.format(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    nint = len(t.lstrip('-').split('.')[0].lstrip('0'))
    if nint and d > 12 - nint:
        d = max(0, 12 - nint)
        t = '{:f}'.format(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def pw(v):
    k = math.floor(math.log10(v))
    if 10.0 ** k > v: k -= 1
    if 10.0 ** (k + 1) <= v: k += 1
    return k


def center(cx, cy, w):
    d = min(12, max(2, 2 - pw(w / 320)))
    return fx(cx, d) + ((' ' + MINUS + ' ' + fx(-cy, d)) if cy < 0 else (' + ' + fx(cy, d))) + 'i'


def zoom(w):
    v = 3.84 / w
    if v < 99.95: return fx(v, 1)
    k = pw(v)
    return fx(float(Decimal(repr(v / 10.0 ** (k - 2))).quantize(Decimal(1), rounding=ROUND_HALF_UP)) * 10.0 ** (k - 2), 0)


def pal(p):
    out = []
    for s in range(32):
        a, b, f = KEYS[p][s // 8], KEYS[p][(s // 8 + 1) % 4], (s % 8) / 8
        r, g, bl = (int(math.floor(a[i] + (b[i] - a[i]) * f + 0.5)) for i in range(3))
        out.append(r * 65536 + g * 256 + bl)
    return out


def escape(cx, cy, w, it):
    """the steps for each of the 192 x 320 pixels, written here from the header's formulas, with numpy over a row: the same
    operations in the same order as both engines, in binary64"""
    d = w / 320
    N = np.zeros((192, 320), int)
    xs = np.arange(320, dtype=float)
    for y in range(192):
        ci = cy - (y - 95.5) * d
        cr = cx + (xs - 159.5) * d
        q = (cr - 0.25) * (cr - 0.25) + ci * ci
        inside = (q * (q + (cr - 0.25)) <= 0.25 * ci * ci) | ((cr + 1.0) * (cr + 1.0) + ci * ci <= 0.0625)
        zr = np.zeros(320); zi = np.zeros(320); n = np.zeros(320, int); live = ~inside
        for _ in range(it):
            zr2 = zr * zr; zi2 = zi * zi
            live &= ~(zr2 + zi2 > 4.0)
            if not live.any(): break
            nzi = 2.0 * zr * zi + ci; nzr = zr2 - zi2 + cr
            zi = np.where(live, nzi, zi); zr = np.where(live, nzr, zr); n += live
        n[inside] = it
        N[y] = n
    return N


def colours(N, it, p):
    P = np.array(pal(p)); C = P[N % 32]; C[N >= it] = 0; return C


def picture(rects, y0=26):
    """the picture that a list of (x, y, w, h, colour) blocks leaves, painted in order: rows 26 to 217"""
    img = np.full((240, 320), -1)
    for x, y, ww, hh, f in rects: img[int(y):int(y + hh), int(x):int(x + ww)] = int(f)
    return img[y0:y0 + 192]


ALLC, ERRS, RUNS, RETS, MENUS = [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('zkInit()')
    return h


def run(script=None, seed=0, setup=None, fail=False, stop_after=None, held=0):
    """a whole run of MandelLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    PE.STATE.update(fail=fail, stop_after=stop_after, held=held, runs=0, asked=[])
    del PE.PY_CALLS[:]
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('MandelLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    PE.STATE.update(fail=False, stop_after=None, held=0)
    return h, res, err


def draws(h): return [s for s in h.screens if s.func == 'zkDraw']
def bands(s): return [t.text for t in s.texts if t.y in (1, 13) and t.x == 4]
def band_col(s): return [t.color for t in s.texts if t.y == 13 and t.x == 4]
def notes(h): return [t.text for s in draws(h) for t in s.texts if t.y == 13 and t.x == 4]


OV.install()
code_src = re.sub(r'#PYTHON zkPyDraw\n.*?\n#END\n', '', SRC, flags=re.S)
PYB = PE.block(SRC)

# ================================================================ S. static
print('=== S. static')
lines = code_src.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names MandelLab beta ver01, its date, Roger\'s words and this script; the welcome '
      'page says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// MANDELLAB - beta ver01' in SRC
      and '// beta ver01 (6 Dec 2026): first version.' in SRC and 'really show off the HP\'s graphics...."; for mathematics he chose' in SRC
      and 'verify_MandelLab_beta_ver01.py checks every pixel' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, zkGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT MandelLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of MandelLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the PPL code, and the code outside strings and comments is ASCII; the Python block is ASCII too',
      '!=' not in code and all(ord(c) < 128 for c in code) and all(ord(c) < 128 for c in PYB),
      sorted(set(c for c in code + PYB if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
check('S5 the program has no INPUT form and no message box: nothing is typed, and every refusal is a line on the page',
      'INPUT(' not in SRC and 'MSGBOX(' not in SRC)
exports = [n.strip() for l in lines if l.startswith('EXPORT ') for n in re.sub(r'\(\).*', '', l[7:]).rstrip(';').split(',')]
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', code_src, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(glob.glob('candidates/*.txt'))
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
EXP = ['MB_CX', 'MB_CY', 'MB_W', 'MB_IT', 'MB_PAL', 'MB_OUT', 'MB_VALS', 'MandelLab']
check('S6 only MandelLab() and the seven MB_ variables are EXPORTed; the other %d routines begin with zk, none spelled like a built-in or '
      'the program\'s name ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and MandelLab finds '
      'no clash (%s)' % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == EXP and all(n.startswith('zk') for n in heads if n != 'MandelLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads + EXP if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars + EXP)
theirs = {}
for p_ in sorted(glob.glob('programs/*.txt') + others + [f for f in glob.glob('extras/*/*.txt') if 'MandelLab' not in f]):
    # the other program's code, without its comments: a credit that names this program is no clash (round 77)
    oc_ = '\n'.join(l_.split('//')[0] for l_ in io.open(p_, encoding='utf-8', errors='ignore').read().split('\n'))
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', oc_)):
        if w_.lower() in mine: theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of MandelLab\'s %d routines, %d variables of the file and 8 EXPORTed names is spelled, ignoring case, like any word of the code of the '
      'other %d programs and the extras (their comments left out)' % (len(heads), len(fvars), len(glob.glob('programs/*.txt') + others)), not theirs, theirs)
called = set(re.findall(r'\b(zk[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('zk'))
check('S8 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
# NetworkLab under whatever label it has now (round 81 made it beta ver02, with new words and the same code)
nksrc = io.open(sorted(glob.glob(os.path.join('programs', 'NetworkLab_beta_ver*.txt')))[-1], encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'Drain', 'After', 'WaitAny', 'Page', 'Ln', 'PgEnd']
         if body(SRC, 'zk' + nm) is None or re.sub(r'\bzk', 'zj', body(SRC, 'zk' + nm)) != body(nksrc, 'zj' + nm)]
check('S9 the helpers are NetworkLab\'s (and so FishLab\'s) word for word but the prefix', not diff_, diff_)
dr_ = SRC[SRC.index('\nzkDraw()'):SRC.index('\nEND;', SRC.index('\nzkDraw()'))]
rn_ = SRC[SRC.index('\nzkRender()'):SRC.index('\nEND;', SRC.index('\nzkRender()'))]
check('S10 the soft keys are drawn after the page\'s BLIT_P to the screen in zkDraw, and after the old picture and the band in zkRender, '
      'before the engines draw rows 26 to 217 only (Lessons Learned rule 89)',
      dr_.rindex('BLIT_P(G0') < dr_.rindex('zkMenuKeys()') and rn_.index('BLIT_P(G0') < rn_.index('zkBandTo(0') < rn_.index('zkMenuKeys()')
      < rn_.index('PYTHON(zkPyDraw)') and SRC.count('zkMenuKeys();') == 2)
imports = re.findall(r'^\s*(?:from|import)\s+.*$', PYB, re.M)
asked = sorted(set(re.findall(r'ppl\("([^"]*)"', PYB)))
check('S11 the Python block compiles; it imports only eval, fillrect and keyboard from hpprime; it uses no f-string (MicroPython 1.9.4 has '
      'none); the texts it gives eval are the five MB_ names, TICKS, the finger\'s question and MB_OUT:= (%s)' % asked,
      compile(PYB, 'b', 'exec') is not None and imports == ['from hpprime import eval as ppl, fillrect, keyboard']
      and not re.search(r'\bf["\']', PYB) and asked == sorted(['MB_CX', 'MB_CY', 'MB_W', 'MB_IT', 'MB_PAL', 'TICKS', 'IFTE(TYPE(MOUSE(1))==0,0,1)', 'MB_OUT:="'.rstrip('"')]),
      (imports, asked))

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
pplp = {p: [int(v) for v in h.execute('zkPalette(%d)' % p)] for p in (1, 2, 3)}
ns = {}
exec(compile(re.sub(r'\nmain\(\)\s*$', '\n', PYB).replace('from hpprime import eval as ppl, fillrect, keyboard', ''), 'b', 'exec'), ns)
pyp = {p: ns['palette'](p) for p in (1, 2, 3)}
check('A1 the three palettes: the PPL routine zkPalette, the Python block\'s palette() and the model written here give the same 32 '
      'colours each, the four key colours at steps 0, 8, 16 and 24',
      all(pplp[p] == pyp[p] == pal(p) and [pal(p)[8 * k] for k in range(4)] == [r * 65536 + g * 256 + b for r, g, b in KEYS[p]] for p in (1, 2, 3)),
      [(p, [i for i in range(32) if not (pplp[p][i] == pyp[p][i] == pal(p)[i])]) for p in (1, 2, 3)])


def run_block(cx, cy, w, it, p):
    """the Python block alone, with the MB_ values given here"""
    calls, out = [], {}
    V = {'MB_CX': cx, 'MB_CY': cy, 'MB_W': w, 'MB_IT': it, 'MB_PAL': p}

    def ev(t):
        if t in V: return repr(float(V[t]))
        if t == 'TICKS': return '0'
        if t.startswith('IFTE'): return '0'
        if t.startswith('MB_OUT:='): out['v'] = int(t[8:]); return t[8:]
        raise ValueError(t)
    mod = types.ModuleType('hpprime'); mod.eval = ev; mod.keyboard = lambda: 0
    mod.fillrect = lambda g, x, y, ww, hh, e, f: calls.append((x, y, ww, hh, f))
    sys.modules['hpprime'] = mod
    exec(compile(PYB, 'zkPyDraw', 'exec'), {'__name__': 'x'})
    return calls, out.get('v')


res2, res3 = [], []
for i, (cx, cy, w, it) in enumerate(PLACES):
    p = i % 3 + 1
    calls, o = run_block(cx, cy, w, it, p)
    N = escape(cx, cy, w, it)
    img = picture(calls)
    res2.append((i, p, int((img != colours(N, it, p)).sum()), o, int((N >= it).sum())))
    sizes = [c[2] for c in calls]
    runs_ = [(b, sizes.count(b)) for b in (8, 4, 2, 1)]
    order = sizes == sorted(sizes, reverse=True)
    origins = set((c[0], c[1]) for c in calls)
    res3.append((runs_, order, len(calls), len(origins), all(c[2] == c[3] for c in calls)))
check('A2 the Python engine, run in CPython, against the model written here, pixel for pixel at the six places (each with one of the '
      'three palettes): no pixel differs in any of them, and each ends with MB_OUT = 1 (pixels in the set: %s)' % [r[4] for r in res2],
      all(r[2] == 0 and r[3] == 1 for r in res2), res2)
check('A3 the four passes: 960 blocks of 8 by 8, then 2,880 of 4, 11,520 of 2 and 46,080 of 1, in that order, square, each point worked out '
      'once (61,440 = 320 x 192 different corners), at every place',
      all(r == ([(8, 960), (4, 2880), (2, 11520), (1, 46080)], True, 61440, 61440, True) for r in res3), res3)

# ---- the PPL engine in the harness ----
ppl_ok = []
for cx, cy, w, it, p in [(-0.75, 0.0, 3.84, 64, 1), (0.2825, 0.0105, 0.012, 32, 3)]:
    h = fresh()
    for n_, v_ in (('zkCX', cx), ('zkCY', cy), ('zkW', w), ('zkIt', it), ('zkPal', p)): setg(h, n_, float(v_))
    setg(h, 'zkPL', [float(c) for c in pal(p)])
    t_ = time.time()
    done = h.execute('zkPplDraw()')
    rects = h.picture
    N = escape(cx, cy, w, it)
    ppl_ok.append((it, p, done, len(rects), int((picture(rects) != colours(N, it, p)).sum()), round(time.time() - t_, 1)))
check('A4 the PPL engine (zkPplDraw), run by the harness in binary64, against the same model: the whole set with 64 steps and palette 1, and '
      'Elephant Valley with 32 steps and palette 3: 61,440 blocks each, the picture whole, no pixel different (%s)' % ppl_ok,
      all(r[2] == 1 and r[3] == 61440 and r[4] == 0 for r in ppl_ok), ppl_ok)


# ---- the PPL engine in the Prime's 12 digits ----
def esc12(cx, cy, w, it, xs, ys, prec=12):
    """zkPplDraw's steps for the pixels (x, y), each operation of the PPL program rounded to 12 significant digits, half to even
    (with prec=34, a stand-in for the exact steps)"""
    out = {}
    with localcontext() as c:
        c.prec = prec; c.rounding = ROUND_HALF_EVEN
        D = Decimal
        X, Y, d = D(repr(cx)), D(repr(cy)), D(repr(w)) / 320
        q25, one, q0625, four, two, half_ = D('0.25'), D(1), D('0.0625'), D(4), D(2), D('159.5')
        for y in ys:
            ci = Y - (D(y) - D('95.5')) * d
            for x in xs:
                cr = X + (D(x) - half_) * d
                q = (cr - q25) * (cr - q25) + ci * ci
                if q * (q + (cr - q25)) <= q25 * ci * ci or (cr + one) * (cr + one) + ci * ci <= q0625:
                    out[(x, y)] = it; continue
                zr = zi = D(0); n = 0
                while n < it:
                    z2 = zr * zr; i2 = zi * zi
                    if z2 + i2 > four: break
                    zi = two * zr * zi + ci
                    zr = z2 - i2 + cr
                    n += 1
                out[(x, y)] = n
    return out


def colour_of(n, it, P): return 0 if n >= it else P[n % 32]


t_ = time.time()
P1 = pal(1)
N0 = escape(-0.75, 0.0, 3.84, 64)
e12 = esc12(-0.75, 0.0, 3.84, 64, range(320), range(192))
dif0 = sum(1 for (x, y), n in e12.items() if colour_of(n, 64, P1) != colour_of(N0[y, x], 64, P1))
deep = []
for w_ in (3e-6, 3e-7):
    xs_, ys_ = range(2, 320, 4), range(2, 192, 4)
    e = esc12(-0.77568377, 0.13646737, w_, 512, xs_, ys_)
    ex = esc12(-0.77568377, 0.13646737, w_, 512, xs_, ys_, prec=34)
    Nd = escape(-0.77568377, 0.13646737, w_, 512)
    deep.append((w_, sum(1 for k_, n in e.items() if colour_of(n, 512, P1) != colour_of(ex[k_], 512, P1)), len(e),
                 len(set(Nd[2::4, 2::4].ravel())), sum(1 for (x, y), n in ex.items() if colour_of(n, 512, P1) != colour_of(Nd[y, x], 512, P1)),
                 sum(1 for k_, n in e.items() if abs(n - ex[k_]) > 2)))
print('   (12 digits: %.0f s)' % (time.time() - t_))
check('A5 the PPL engine in a model of the Prime\'s 12 digits: at the whole set (64 steps) %d of 61,440 pixels take another colour than in '
      'binary64.  About -0.77568377 + 0.13646737i, an edge near Seahorse Valley, with 512 steps (%d and %d different counts of steps), beside '
      'the steps in 34 digits: at the width 3E-6, %d of %d pixels (every fourth across and down) take another colour in 12 digits (%d by more '
      'than 2 steps) and %d in binary64, MicroPython\'s numbers; at 3E-7, the narrowest picture that PPL draws, %d (%d) and %d.  So PPL\'s '
      'picture is about 98%% right deep in with many steps, and MicroPython\'s better than 99.5%%, as the header says'
      % (dif0, deep[0][3], deep[1][3], deep[0][1], deep[0][2], deep[0][5], deep[0][4], deep[1][1], deep[1][5], deep[1][4]),
      dif0 == 0 and all(d_[1] < 0.03 * d_[2] and d_[4] < 0.005 * d_[2] and d_[4] < d_[1] for d_ in deep)
      and 'get about 2 pixels in 100 a step or more off' in SRC and 'binary digits fewer than 1 in 200' in SRC, (dif0, deep))
pix_py, pix_ppl = 1e-10 / 320, 3e-7 / 320
ulp_py = max(math.ulp(v) for v in (2.5, 2.0, 1.999))
step_ppl = 1e-11                 # 12 significant digits for a number from 1 to 10: the 12th digit is 1E-11
h = fresh()
wm = [h.execute('zkWMin(%r, %r)' % c_) for c_ in ((-0.75, 0.0), (-1.7549, 0.0), (0.05, -0.02), (0.0, 0.0), (-0.1011, 0.9563))]
setg(h, 'zkUsePy', 0.0)
wm_ppl = h.execute('zkWMin(-0.75, 0)')
check('A6 the header\'s narrowest pictures, counted: 1E-10 wide for MicroPython is %.0f times the step between two numbers of 52 binary '
      'digits from 2 to 4 (%.2e) per pixel; 3E-7 wide for PPL is %.0f times the step of a 12-digit number from 1 to 10 (1E-11); zkWMin gives '
      '%s for the middles -0.75, -1.7549, 0.05 - 0.02i, 0 and -0.1011 + 0.9563i with MicroPython, at least 640 times the step of the middle\'s '
      '12th digit, so a pixel is at least twice that step; %s with PPL' % (pix_py / ulp_py, ulp_py, pix_ppl / step_ppl, wm, wm_ppl),
      pix_py / ulp_py >= 700 and pix_ppl / step_ppl >= 90 and 'at least 700 times and at' in SRC and 'least 90 times the step' in SRC
      and all(abs(a_ - b_) < 1e-22 for a_, b_ in zip(wm, [6.4e-10, 6.4e-9, 1e-10, 1e-10, 6.4e-10])) and wm_ppl == 3e-7,
      (pix_py / ulp_py, pix_ppl / step_ppl, wm, wm_ppl))

h = fresh()
sweep, badtxt = [], []
starts = [(p_[0], p_[1], p_[2]) for p_ in PLACES]
for cx, cy, w in starts:
    for k in range(0, 30):
        wk = w / 4 ** k
        if wk < 1e-10: break
        setg(h, 'zkCX', cx); setg(h, 'zkCY', cy); setg(h, 'zkW', wk)
        a_, b_ = h.execute('zkCenter()'), h.execute('zkZoom()')
        sweep.append((wk, a_, b_))
        if a_ != center(cx, cy, wk) or b_ != zoom(wk): badtxt.append((cx, cy, wk, a_, center(cx, cy, wk), b_, zoom(wk)))
for wk in (15.36, 7.0, 3.84 / 99.9, 3.84 / 100.1, 3.84 / 999.4, 3.84 / 999.6, 1.0000001e-10):
    setg(h, 'zkCX', -1.25); setg(h, 'zkCY', -0.5); setg(h, 'zkW', wk)
    a_, b_ = h.execute('zkCenter()'), h.execute('zkZoom()')
    sweep.append((wk, a_, b_))
    if a_ != center(-1.25, -0.5, wk) or b_ != zoom(wk): badtxt.append((wk, a_, center(-1.25, -0.5, wk), b_, zoom(wk)))
check('A7 the band\'s numbers: the middle (%s to %s) and the magnification (%s to %s times) as zkCenter and zkZoom write them, against the '
      'model written here, for %d widths: every zoom by 4 from the start and from each place down to 1E-10, and the edges of the rules'
      % (sweep[0][1], max((s for s in sweep), key=lambda s: len(s[1]))[1], sweep[0][2], max(sweep, key=lambda s: len(s[2]))[2], len(sweep)),
      not badtxt and len(sweep) > 80, badtxt[:4])

h = fresh()
out = []
h.execute('zkIn(200, 100)')
out.append((G(h, 'zkCX'), G(h, 'zkCY'), G(h, 'zkW'), list(G(h, 'zkHist'))))
cx1, cy1 = -0.75 + (200 - 159.5) * 3.84 / 320, 0.0 - (100 - 26 - 95.5) * 3.84 / 320
bl = [a for c_, a in h.log if c_ == 'BLIT_P' and len(a) == 10]
h.execute('zkIn(159.5, 121.5)')
out.append((G(h, 'zkCX'), G(h, 'zkCY'), G(h, 'zkW')))
h.execute('zkPan(1, 0)'); h.execute('zkPan(0, 1)'); h.execute('zkPan(-1, 0)'); h.execute('zkPan(0, -1)')
out.append((G(h, 'zkCX'), G(h, 'zkCY'), G(h, 'zkW'), len(G(h, 'zkHist'))))
h.execute('zkOut()')
out.append((G(h, 'zkW'),))
for _ in range(7): h.execute('zkBack()')
out.append((G(h, 'zkCX'), G(h, 'zkCY'), G(h, 'zkW'), len(G(h, 'zkHist'))))
r_back = h.execute('zkBack()'); n_back = G(h, 'zkNote')
check('A8 a tap at (200, 100) makes that pixel\'s c the middle, (%.6f, %.6f), and the width a quarter, with the 10-argument BLIT_P of the 80 '
      'by 48 pixels about the tap over rows 26 to 218 (%s); + zooms about the middle; each arrow moves the middle by a quarter of the width; '
      'Back goes back through every view to the start, and then refuses with "%s"' % (cx1, cy1, bl[:1], n_back),
      abs(out[0][0] - cx1) < 1e-15 and abs(out[0][1] - cy1) < 1e-15 and out[0][2] == 0.96 and out[0][3] == [[-0.75, 0.0, 3.84]]
      and len(bl) == 1 and [float(v) for v in bl[0][1:5]] == [0, 26, 320, 218] and [float(v) for v in bl[0][6:]] == [160, 76, 240, 124]
      and out[1][:2] == out[0][:2] and out[1][2] == 0.24 and abs(out[2][0] - out[1][0]) < 1e-15 and abs(out[2][1] - out[1][1]) < 1e-15
      and out[2][3] == 6 and out[3][0] == 0.96 and out[4][:3] == (-0.75, 0.0, 3.84) and out[4][3] == 0 and r_back == 0
      and n_back == 'This is the first picture: there is no picture before it.', (out, bl))

h = fresh()
k_in = 0
while h.execute('zkIn(159.5, 121.5)') == 1: k_in += 1
n_in, w_in = G(h, 'zkNote'), G(h, 'zkW')
deep_pl = []
for cx, cy, w, it in PLACES[1:]:
    setg(h, 'zkCX', cx); setg(h, 'zkCY', cy); setg(h, 'zkW', w)
    k_ = 0
    while h.execute('zkIn(159.5, 121.5)') == 1: k_ += 1
    deep_pl.append((k_, zoom(G(h, 'zkW'))))
setg(h, 'zkUsePy', 0.0); setg(h, 'zkEng', 2.0)
h.execute('zkInit()'); setg(h, 'zkUsePy', 0.0)
k_ppl = 0
while h.execute('zkIn(159.5, 121.5)') == 1: k_ppl += 1
w_ppl = G(h, 'zkW')
h.execute('zkInit()')
k_out = 0
while h.execute('zkOut()') == 1: k_out += 1
n_out, w_out = G(h, 'zkNote'), G(h, 'zkW')
h.execute('zkInit()')
for _ in range(35): h.execute('zkPan(1, 0)')
hist_n, hist_first = len(G(h, 'zkHist')), G(h, 'zkHist')[0]
check('A9 the limits: from the start, %d zooms by 4 with MicroPython (to %.3g wide, %s times) and then "%s"; from the five places %s; %d '
      'with PPL only (to %.3g wide); Out once, to 15.36 wide, and then "%s"; Back remembers the last 30 views (%d kept after 35 moves; the oldest '
      'kept is the 6th)' % (k_in, w_in, zoom(w_in), n_in, deep_pl, k_ppl, w_ppl, n_out, hist_n),
      k_in == 16 and abs(w_in - 3.84 / 4 ** 16) < 1e-25 and [d_[0] for d_ in deep_pl] == [11, 12, 11, 11, 12] and n_in == "This is as far in as the calculator's numbers can go."
      and k_ppl == 11 and abs(w_ppl - 3.84 / 4 ** 11) < 1e-18 and k_out == 1 and w_out == 15.36
      and n_out == 'This is as far out as the picture goes.' and hist_n == 30 and abs(hist_first[0] - (-0.75 + 5 * 0.96)) < 1e-12,
      (k_in, w_in, deep_pl, k_ppl, w_ppl, k_out, w_out, hist_n, hist_first))

# ================================================================ B. behaviour
print('=== B. behaviour')
hB, rB, eB = run()
d0 = draws(hB)[-1]
calls0 = list(PE.PY_CALLS)
w0 = [s for s in hB.screens if s.menu][-1]
welcome = [s for s in hB.screens if any(t.text == 'Any key or tap to begin' for t in s.texts)]
drawing = [t.text for t in hB.texts if t.text == 'Drawing ... a key or a tap stops it.']
check('B1 the opening page; "Drawing ... a key or a tap stops it."; then the picture by MicroPython, pixel for pixel the model\'s, with the '
      'band "%s" in green and the six soft keys; MB_OUT = 1; Esc ends it with "%s" and MB_VALS = %s'
      % (' | '.join(bands(d0)), rB, [round(float(v), 4) for v in G(hB, 'MB_VALS')]),
      len(welcome) == 1 and drawing == ['Drawing ... a key or a tap stops it.'] and bands(d0) == ['Middle ' + MINUS + '0.7500 + 0.0000i,  64 steps',
      'Magnified 1.0 times.  MicroPython took 0.0 s.'] and band_col(d0) == [0x008C3C]
      and w0.menu == ['Back', 'Out', 'Steps', 'Colors', 'Help', 'Menu'] and G(hB, 'MB_OUT') == 1
      and (picture(calls0) == colours(escape(-0.75, 0, 3.84, 64), 64, 1)).all()
      and rB == 'MandelLab: magnified 1.0 times, 64 steps; see MB_VALS' and not eB
      and [float(v) for v in G(hB, 'MB_VALS')][:5] == [-0.75, 0.0, 3.84, 64.0, 1.0],
      (bands(d0), band_col(d0), rB, eB, list(G(hB, 'MB_VALS'))))


def sc_tap(h): h.tap(200, 100); h.press('Plus'); h.tap(*K1); h.tap(*K1)
hB, rB, eB = run(sc_tap)
ds = draws(hB)
cx1, cy1 = -0.75 + (200 - 159.5) * 3.84 / 320, -(100 - 26 - 95.5) * 3.84 / 320
calls_ = list(PE.PY_CALLS)
last4 = calls_[61440:122880]
check('B2 a tap at (200, 100) zooms in about it ("%s"); the new picture, drawn over the stretched old one, is the model\'s for the new middle '
      'and width; + zooms again ("%s"); Back twice comes back to the start ("%s")'
      % (bands(ds[1])[0], bands(ds[2])[0], bands(ds[4])[0]),
      len(ds) == 5 and bands(ds[1])[0] == 'Middle ' + center(cx1, cy1, 0.96) + ',  64 steps' and bands(ds[1])[1].startswith('Magnified 4.0 times.')
      and bands(ds[2])[1].startswith('Magnified 16.0 times.') and bands(ds[3]) == bands(ds[1]) and bands(ds[4]) == bands(ds[0])
      and (picture(last4) == colours(escape(cx1, cy1, 0.96, 64), 64, 1)).all() and len(calls_) == 5 * 61440 and not eB,
      ([bands(s) for s in ds], len(calls_), eB))


def sc_soft(h):
    h.tap(*K1)                                 # Back at the first picture: refused
    h.tap(*K2); h.tap(*K2)                     # Out, then Out refused
    h.tap(*K3)                                 # Steps 128
    h.tap(*K4); h.tap(*K4); h.tap(*K4)         # Colors 2, 3, 1
    for _ in range(4): h.tap(*K3)              # Steps 256, 512, 1,024, 32
hB, rB, eB = run(sc_soft)
ds = draws(hB)
bt = [bands(s) for s in ds]
colrun = [list(G(hB, 'MB_VALS'))]
check('B3 the soft keys: Back at the first picture says "%s" in orange and draws nothing new; Out (%s), then "%s"; Steps 64, 128, 256, 512, '
      '1,024 and round to 32; Colors 1, 2, 3 and round to 1' % (bt[1][1], bt[2][1][:22], bt[3][1]),
      bt[1] == [bt[0][0], 'This is the first picture: there is no picture before it.'] and band_col(ds[1]) == [0xFF4500]
      and bt[2][1].startswith('Magnified 0.3 times.') and bt[3][1] == 'This is as far out as the picture goes.'
      and [b_[0].split(',  ')[1] for b_ in bt[4:]] == ['128 steps'] * 4 + ['256 steps', '512 steps', '1,024 steps', '32 steps']
      and len(ds) == 12 and PE.STATE['runs'] == 10 and not eB,
      (bt, PE.STATE['runs'], eB))
pal_seen = []
hp_ = fresh()


def sc_colors(h): h.tap(*K4); h.tap(*K4); h.tap(*K4)
hB, rB, eB = run(sc_colors)
cl_ = PE.PY_CALLS
pics = [picture(cl_[61440 * k:61440 * (k + 1)]) for k in range(4)]
N0 = escape(-0.75, 0, 3.84, 64)
check('B4 Colors draws the same picture in palette 2, then 3, then 1 again, each pixel for pixel the model\'s',
      len(cl_) == 4 * 61440 and all((pics[k] == colours(N0, 64, [1, 2, 3, 1][k])).all() for k in range(4)) and not eB, (len(cl_), eB))


def sc_keys(h):
    h.press('Right'); h.press('Up'); h.press('Left'); h.press('Down'); h.press('Minus'); h.press('Plus'); h.press('Plus')
hB, rB, eB = run(sc_keys)
ds = draws(hB)
mids = [bands(s)[0].split(',  ')[0] for s in ds]
check('B5 the keys: Right, Up, Left and Down move the middle by a quarter of the width (%s), - zooms out and + zooms in (%s), and Esc ends '
      'the program with "%s"' % (mids[1:5], [bands(s)[1][:20] for s in ds[5:]], rB),
      mids == ['Middle ' + center(*v) for v in [(-0.75, 0, 3.84), (0.21, 0, 3.84), (0.21, 0.96, 3.84), (-0.75, 0.96, 3.84), (-0.75, 0, 3.84),
                                                (-0.75, 0, 15.36), (-0.75, 0, 3.84), (-0.75, 0, 0.96)]]
      and rB == 'MandelLab: magnified 4.0 times, 64 steps; see MB_VALS' and not eB, (mids, rB, eB))


def sc_menu(h):
    h.press('Enter'); h.choose(0)                  # Esc at the menu
    h.press('Enter'); h.choose(1); h.choose(0)     # Places, Esc
    for k in range(2, 7):
        h.press('Enter'); h.choose(1); h.choose(k)
    h.press('Enter'); h.choose(1); h.choose(1)     # the whole set
    h.press('Enter'); h.choose(3)                  # Fewer steps: 32
    h.press('Enter'); h.choose(3)                  # refused
    h.press('Enter'); h.choose(5)                  # Quit
hB, rB, eB = run(sc_menu)
ds = draws(hB)
bt = [bands(s) for s in ds]
pl_ = [(cx, cy, w, it) for cx, cy, w, it in PLACES[1:]] + [PLACES[0]]
got_pl = [b_[0] for b_ in bt[3:9]]
want_pl = ['Middle %s,  %s steps' % (center(cx, cy, w), fx(it, 0)) for cx, cy, w, it in pl_]
cl_ = PE.PY_CALLS
pl_ok = all((picture(cl_[61440 * (k + 1):61440 * (k + 2)]) == colours(escape(*pl_[k]), pl_[k][3], 1)).all() for k in range(6))
check('B6 the menu: Esc changes nothing; Places to visit, Esc changes nothing; each of the five places and the whole set again, each picture '
      'the model\'s (%s); Fewer steps halves 64 to 32 and then says "%s"; Quit ends the program' % (got_pl[:2], bt[-1][1]),
      got_pl == want_pl and pl_ok and bt[9][0].endswith('32 steps') and bt[10][1] == '32 steps is the fewest.' and len(ds) == 11
      and bt[1] == bt[0] and bt[2] == bt[0]
      and [c_.title for c_ in hB.chooses].count('Places to visit') == 7 and rB == 'MandelLab: magnified 1.0 times, 32 steps; see MB_VALS' and not eB,
      (bt, [c_.title for c_ in hB.chooses], rB, eB))


def sc_ppl(h):
    h.press('Enter'); h.choose(2)                  # Draw with PPL only
    h.press('Enter'); h.choose(2)                  # Draw with MicroPython
hB, rB, eB = run(sc_ppl)
ds = draws(hB)
items_ = [c_.items[1] for c_ in hB.chooses]
g0r = [s for s in hB.screens if s.func == 'zkDraw']
check('B7 the menu\'s second item reads "%s", then "%s": PPL draws the picture ("%s", in magenta), and MicroPython again; the PPL picture is '
      'the model\'s' % (items_[0], items_[1], bands(ds[1])[1]),
      items_ == ['Draw with PPL only', 'Draw with MicroPython'] and bands(ds[1])[1] == 'Magnified 1.0 times.  PPL took 0.0 s.'
      and band_col(ds[1]) == [0xC800C8] and bands(ds[2])[1] == 'Magnified 1.0 times.  MicroPython took 0.0 s.' and PE.STATE['runs'] == 2
      and [float(v) for v in G(hB, 'MB_VALS')][4] == 1.0 and not eB, (items_, [bands(s) for s in ds], PE.STATE['runs'], eB))


def setup_narrow(h): pass


def sc_ppl_narrow(h):
    for _ in range(13): h.press('Plus')
    h.press('Enter'); h.choose(2)                  # PPL only, at 3.84 / 4^13 wide: widened to 3E-7
hB, rB, eB = run(sc_ppl_narrow, fail=True)
ds = draws(hB)
check('B8 when Python does not answer, PPL draws ("%s", magenta), and the zooms stop at 3E-7 wide (11 zooms; the last two + say "%s"); '
      'MB_VALS says engine 2' % (bands(ds[0])[1], bands(ds[-3])[1]),
      bands(ds[0])[1] == 'Magnified 1.0 times.  PPL took 0.0 s.' and band_col(ds[0]) == [0xC800C8]
      and [b_[1] for b_ in map(bands, ds[12:14])] == ["This is as far in as the calculator's numbers can go."] * 2
      and [float(v) for v in G(hB, 'MB_VALS')][4] == 2.0 and abs(float(G(hB, 'MB_VALS')[2]) - 3.84 / 4 ** 11) < 1e-18 and not eB,
      ([bands(s) for s in ds][-4:], list(G(hB, 'MB_VALS')), eB))


def sc_stop_py(h): h.tap(*K5, anytime=True)
hB, rB, eB = run(sc_stop_py, stop_after=40)
ds = draws(hB)
n_stop = len(PE.PY_CALLS)
helps = [t.text for t in hB.texts if t.text.startswith('MandelLab help')]
check('B9 a finger on the Help key while MicroPython draws stops the picture after %d blocks (MB_OUT = 2), the tap is kept and opens help '
      'page 1, and the page then says "%s" in orange; the picture kept is the part drawn' % (n_stop, bands(ds[0])[1]),
      0 < n_stop < 960 and G(hB, 'MB_OUT') == 2 and helps == ['MandelLab help 1/4: What you see'] and bands(ds[0])[1].startswith('Magnified 1.0 times.  Stopped after ')
      and band_col(ds[0]) == [0xFF4500] and len(ds) == 1 and not eB, (n_stop, helps, [bands(s) for s in ds], eB))


def sc_stop_key(h): h.press('Right', anytime=True)
hB, rB, eB = run(sc_stop_key, stop_after=40)
ds = draws(hB)
check('B10 a key (Right) while MicroPython draws stops the picture; the key is kept and moves the picture, which is then drawn whole '
      '("%s")' % bands(ds[0])[0],
      len(ds) == 1 and bands(ds[0])[0].startswith('Middle 0.2100 + 0.0000i')
      and bands(ds[0])[1].startswith('Magnified 1.0 times.  MicroPython took') and 61440 < len(PE.PY_CALLS) < 2 * 61440 and not eB,
      ([bands(s) for s in ds], len(PE.PY_CALLS), eB))


def sc_stop_ppl(h): h.press('Left', anytime=True)
hB, rB, eB = run(sc_stop_ppl, fail=True)
ds = draws(hB)
rects_ = hB.picture
check('B11 a key (Left) while PPL draws stops the picture in its first pass (after %d blocks of 8 by 8: the harness hands the key to the '
      'second reading of zkPoll), and the key moves the picture, which PPL then draws whole ("%s")' % (len(rects_) - 61440, bands(ds[0])[0]),
      len(ds) == 1 and bands(ds[0])[0].startswith('Middle ' + MINUS + '1.7100 + 0.0000i') and bands(ds[0])[1].startswith('Magnified 1.0 times.  PPL took')
      and 40 <= len(rects_) - 61440 < 960 and (len(rects_) - 61440) % 40 == 0 and not eB, (len(rects_), [bands(s) for s in ds], eB))
hB, rB, eB = run(held=5)
w_ticks = PE.STATE['asked'].count('TICKS')
calls_h = len(PE.PY_CALLS)
hB2, rB2, eB2 = run(held=10 ** 9)
check('B12 a key still held when Python starts: held for five readings, Python waits for it (%d readings of TICKS) and draws the whole '
      'picture; held for good, Python waits 1.5 s by TICKS (%d readings) and then stops after the first row of blocks (%d)'
      % (w_ticks, PE.STATE['asked'].count('TICKS'), len(PE.PY_CALLS)),
      calls_h == 61440 and G(hB, 'MB_OUT') == 1 and 1 <= w_ticks <= 7 and len(PE.PY_CALLS) == 40 and G(hB2, 'MB_OUT') == 2
      and 1400 <= PE.STATE['asked'].count('TICKS') <= 1600 and not eB and not eB2, (w_ticks, calls_h, len(PE.PY_CALLS), eB, eB2))


def sc_help(h):
    for k in range(1, 5):
        h.tap(*K5)
        for _ in range(k - 1): h.press('Enter')
        h.press('Esc')
    h.tap(*K5); h.press('Enter'); h.press('Enter'); h.press('Enter'); h.press('Enter')
    h.press('Enter'); h.choose(4); h.press('Esc')
hB, rB, eB = run(sc_help)
titles = [t.text for t in hB.texts if t.text.startswith('MandelLab help')]
check('B13 Help: Esc from each of the four pages goes back to the picture, a key steps through all four, and the menu\'s Help opens page 1 '
      '(%d pages shown); no picture is drawn again (%d drawings)' % (len(titles), PE.STATE['runs']),
      titles == ['MandelLab help 1/4: What you see', 'MandelLab help 1/4: What you see', 'MandelLab help 2/4: Numbers with two parts',
                 'MandelLab help 1/4: What you see', 'MandelLab help 2/4: Numbers with two parts', 'MandelLab help 3/4: Try it']
      + ['MandelLab help 1/4: What you see', 'MandelLab help 2/4: Numbers with two parts', 'MandelLab help 3/4: Try it', 'MandelLab help 4/4: How it is drawn'] * 2
      + ['MandelLab help 1/4: What you see'] and PE.STATE['runs'] == 1 and not eB, (titles, PE.STATE['runs'], eB))
sets_ = [t for t in PE.STATE['asked']]
hB, rB, eB = run()
asked_ = sorted(set(PE.STATE['asked']))
mbo = [a for c_, a in hB.log if c_ == 'PYTHON']
check('B14 MB_OUT is set to -1 before PYTHON runs and read back after; Python asks only for %s' % asked_,
      asked_ == sorted(['IFTE(TYPE(MOUSE(1))==0,0,1)', 'MB_CX', 'MB_CY', 'MB_IT', 'MB_OUT:=', 'MB_PAL', 'MB_W', 'TICKS'])
      and re.search(r'MB_OUT := -1;\s*IFERR\s*PYTHON\(zkPyDraw\);', SRC) is not None and len(mbo) == 1 and not eB, (asked_, mbo))

def sc_back_ppl(h):
    for _ in range(14): h.press('Plus')            # MicroPython to 3.84 / 4^14 wide, below PPL's 3E-7
    h.press('Enter'); h.choose(2)                  # Draw with PPL only: widened to 3E-7
    h.tap(*K1); h.tap(*K1); h.tap(*K1)             # Back to 3.84 / 4^13, 4^12 and 4^11 wide
hB, rB, eB = run(sc_back_ppl)
ds = draws(hB)
mags = [bands(s)[1].split(' times')[0] for s in ds[-4:]]
h_ = fresh()
setg(h_, 'zkUsePy', 0.0); setg(h_, 'zkW', 1e-9); h_.execute('zkRender()')
w_r = G(h_, 'zkW')
check('B16 with PPL only, no picture narrower than 3E-7 is drawn (Codex\'s review of #83): Back through MicroPython\'s deeper views draws '
      '%s, each with PPL; a view 1E-9 wide that reaches the PPL engine is drawn %.1e wide' % (mags, w_r),
      mags == ['Magnified 12,800,000', 'Magnified 12,800,000', 'Magnified 12,800,000', 'Magnified 4,190,000']
      and all('PPL took' in bands(s)[1] for s in ds[-4:]) and w_r == 3e-7 and not eB, (mags, [bands(s) for s in ds[-4:]], w_r, eB))

# ---- every place, every palette, steps and both engines, for the layout ----
def sc_all(h):
    for k in range(1, 7):
        h.press('Enter'); h.choose(1); h.choose(k)
        h.tap(150, 120); h.tap(*K4); h.tap(*K3)
    for _ in range(17): h.press('Plus')
    h.tap(*K5); h.press('Enter'); h.press('Enter'); h.press('Enter'); h.press('Enter')
hB, rB, eB = run(sc_all)
check('B15 a long run: every place, a tap, Colors and Steps at each, then + to the narrowest picture and the help pages: no error ("%s")' % rB,
      not eB and rB is not None and 'see MB_VALS' in rB, eB)

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)'
      % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v in LF.clipped(OV.RECORDS).values() for x in v))
cut = [(t_, px(t_, int(f)), w) for t_, f, w in rep_ if px(t_, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the '
      'measured glyph widths)' % len(rep_), not cut, cut[:4])
_new = os.path.basename(PROG)
_cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['MandelLab', 'Places to visit'],
      (_cut, titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program) is no wider than its width argument and ends inside the '
      'screen, at the glyph widths measured on the Virtual Calculator; every glyph was measured; every width is whole and 0 or more'
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 100, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
check('D5 the two menus: no item longer than 30 characters (%s), and at most eight items, all in sight' % sorted({i_ for c_ in ALLC for i_ in c_.items}),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8, longi)
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep_r = ['MandelLab: magnified %s times, %s steps; see MB_VALS' % (z_, s_) for z_ in ('0.3', '99.9', '38,400,000,000', '17,200,000,000')
           for s_ in ('32', '1,024')]
bad_sweep = [r_ for r_ in sweep_r + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep_r, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D7 what MandelLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with the widest numbers (the most lines %d)' % (len(RETS), len(sweep_r), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D8 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Back', 'Out', 'Steps', 'Colors', 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D9 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1979', '1980', '1980s', '2021', '2022', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years))
check('D10 every number of 1,000 or more on a screen has its commas (%d texts; the years are left alone)' % len(dist), not nocomma, nocomma[:5])
# ---- the band at its widest ----
h = fresh()
wide = []
for cx, cy in ((-1.888888888888, -0.888888888888), (-1.75, -0.95), (1.9, 1.15)):
    for w_ in (1.0000001e-10, 1.5e-10, 3.84 / 4 ** 17, 3e-7):
        for it in (32, 1024):
            setg(h, 'zkCX', cx); setg(h, 'zkCY', cy); setg(h, 'zkW', w_); setg(h, 'zkIt', float(it))
            wide.append(h.execute('zkLine1()'))
            for eng, done in ((1, 1), (2, 1), (1, 0)):
                setg(h, 'zkEng', float(eng)); setg(h, 'zkDone', float(done)); setg(h, 'zkMs', 99999949.0); setg(h, 'zkNote', '')
                h.execute('zkDraw()')
                wide.append(bands(h.screens[-1])[1])
widest = sorted(set(wide), key=lambda s: -px(s))
check('D11 the band\'s two lines at their widest: the middle with 12 decimals, 1,024 steps, magnified 38,400,000,000 times, 99,999.9 s by '
      'MicroPython or PPL, or stopped: the widest is %.0f pixels ("%s"), within the 312 that TEXTOUT_P is given' % (px(widest[0]), widest[0]),
      px(widest[0]) <= 312 and len(set(wide)) >= 15, widest[:3])
if not NOZIP:
    zp = os.path.join('extras', 'showcase', 'MandelLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('MandelLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 extras/showcase/MandelLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before '
          'anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
