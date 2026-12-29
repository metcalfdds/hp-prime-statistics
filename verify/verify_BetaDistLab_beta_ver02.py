#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_BetaDistLab_beta_ver02.py -- checks BetaDistLab beta ver02 (25 Dec 2026), a candidate for the fourth volume: beta ver01 with ChatGPT's
approved wording and the same math.  A normal curve and a beta curve fitted to the same mean and SD of a test's scores, on the test's own scale; what
the choice of model does to the proportion at or below a cutoff; number-correct scores by the binomial and the beta-binomial; what a floor and a
ceiling do to a normal model (censoring against truncation); and a class's own scores against the two curves.

Roger, 25 Dec 2026: "Well, ok we gotta do the BetaDistLab".

It is verify_BetaDistLab_beta_ver01.py with the new words in the places of the old ones, and part W, which is new.  The arithmetic, the random
numbers and the tolerances are the same.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, ASCII code, LOCAL lines, the forms' number fields, the names
     (case_scan_v3 --strict, fleet_names_v2), every routine called, and the numbers taken from the sources and from the
     note in the BUS (verify/round140/source_facts.json).
  A  arithmetic, against SciPy, which shares no code with the program: the log-gamma, the incomplete beta, the fit by
     moments, the three benchmarks of the note, both tails, the percentiles, the limits of the forms, the binomial and the
     beta-binomial, the censored and the truncated normal, the scores' own CDF and the largest gaps; then every number and
     every curve ON THE PAGES against SciPy again, for the five examples and for random numbers typed into the forms.
  B  behaviour: every soft key and key of every page, every Cancel and every refusal, the lists D1, D2, C1 and C2, a
     second run, BD_VALS and what the program returns.
  D  layout: overlaps, clipped texts at the glyph widths measured on the Virtual Calculator, the program's own table of
     widths, the dialogs, the message boxes, the returned line, the soft keys, commas, tools/screen_text_v1.py.
  W  the words: every approved text stands in its place, and nothing but words differs from beta ver01.
  Z  the checked file: BetaDistLab_beta_ver02_checked.zip holds this source, Checked.

    python3 verify/verify_BetaDistLab_beta_ver02.py            (about three minutes)
    python3 verify/verify_BetaDistLab_beta_ver02.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, random, warnings, zipfile, subprocess, glob, math
from decimal import Decimal, ROUND_HALF_UP
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.setrecursionlimit(20000)
sys.stdout.reconfigure(encoding='utf-8')
import numpy as np  # noqa: E402
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
from scipy import stats as ST, special as SP, integrate as SI  # noqa: E402

NAME = 'BetaDistLab_beta_ver02'
PROG = next(p for p in (os.path.join(d, NAME + '.txt') for d in ('candidates', 'programs', os.path.join('archive', 'programs'))) if os.path.exists(p))
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round140', 'source_facts.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
MINUS, LE, GE, TI = chr(8722), chr(8804), chr(8805), chr(215)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
UP, DOWN, LEFT, RIGHT, ENTER, ESC = 2, 12, 7, 8, 30, 4
BLUE, MAG, RED, GRN, ORNG, LRED, LMAG, LGRY, BLK = 0x003CC8, 0xC800C8, 0xFF0000, 0x008C3C, 0xFF4500, 0xFF9090, 0xFAE6FA, 0xB4B4B4, 0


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
def px(text, font=1): return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)
def arg(v): return '{' + ','.join(repr(float(x)) for x in v) + '}'


# ---- the texts of numbers, as the program's helpers write them ----
def r12(x, d): return float(Decimal('%.12g' % float(x)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def fx(x, d):
    """bdF: rounded a half away from zero after 12 digits, commas, STRING's minus sign"""
    q = Decimal('%.12g' % float(x)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    a, _, b = str(abs(q)).partition('.')
    a = re.sub(r'(?<=\d)(?=(\d{3})+$)', ',', a)
    return (MINUS if q < 0 else '') + a + ('.' + b if b else '')


def fs(x): return next(fx(x, d) for d in (0, 1, 2) if d == 2 or r12(x, d) == r12(x, 2))          # bdFs
def clamp(p): return max(1e-99, min(0.999999999999, p))


def pr(p):                                                                                       # bdPr
    if p <= 0: return '0'
    if p >= 1: return '1'
    r = r12(p, 4)
    return '< 0.0001' if r <= 0 else '> 0.9999' if r >= 1 else '%.4f' % r


def pr2(p, q):                                                                                   # bdPr2: the two parts of one whole, as a row shows them
    r = r12(p, 4)
    return ['%.4f' % r, '%.4f' % r12(1 - r, 4)] if 0 < p < 1 and 0 < q < 1 and 0 < r < 1 else [pr(p), pr(q)]


def of(p):                                                                                       # bdOf
    r = r12(p, 4)
    return 'none' if p <= 0 else 'all' if p >= 1 else 'fewer than 1' if r <= 0 else 'nearly all' if r >= 1 else fx(10000 * r, 0)


def sh(v):                                                                                       # bdSh
    if v >= 100: return fx(v, 1) if v < 10000 else fx(v, 0)
    d = 3
    while d < 6 and r12(v, d) < 10 ** (1 - d) - 1e-15: d += 1
    return fx(v, d)
def pc(v):                                                                                       # bdPc
    q = 100 * v
    return fx(q, 1) + '%' if q >= 9.95 else fx(q, 2) + '%' if q >= 0.995 else fx(q, 3) + '%' if q >= 0.0995 else fx(q, 4) + '%' if q >= 0.00005 else 'under 0.0001%'


def num(t): return float(t.replace(',', '').replace(MINUS, '-'))


# ---- the two models, by SciPy ----
def ab(L, U, m, s):
    """the beta curve with this mean and SD on L to U, from the mean and the variance of the 0-to-1 scale"""
    mu, v = (m - L) / (U - L), (s / (U - L)) ** 2
    k = mu * (1 - mu) / v - 1
    return mu * k, (1 - mu) * k


def beta(L, U, m, s): return ST.beta(*ab(L, U, m, s), loc=L, scale=U - L)
def mdig(L, U, m, s):
    """the decimals of a and b, and of t, on the page Math (bdMDig): the fewest with which the page's own arithmetic comes out as shown.  Also whether it does."""
    A_, B2, R = m - L, U - m, U - L; t = A_ * B2 / s ** 2 - 1; a, b = t * A_ / R, t * B2 / R
    e = 3 if min(a, b) < 100 else 1; cap = min(10, 10 - math.floor(round(math.log10(max(a, b)), 9))); capd = min(11, 11 - math.floor(round(math.log10(t), 9)))
    while e <= cap:
        P, Q = r12(a, e), r12(b, e); d = max(4, e)
        if P > 0 and Q > 0 and (P > 1) == (a > 1) and (Q > 1) == (b > 1):
            if r12(L + R * P / (P + Q), 2) == m and r12(R * math.sqrt(P * Q / ((P + Q) ** 2 * (P + Q + 1))), 2) == s:
                while d <= capd:
                    T = r12(t, d)
                    if r12(T * A_ / R, e) == P and r12(T * B2 / R, e) == Q: return e, d, True
                    d += 1
        e += 1
    return cap, capd, False
def mu_lim(L, U): return math.ceil(round(100 * (L + 0.01 * (U - L)), 6)) / 100, math.floor(round(100 * (U - 0.01 * (U - L)), 6)) / 100
def sd_lim(L, U, m): return math.ceil(round(U - L, 6)) / 100, math.floor(round(100 * math.sqrt((m - L) * (U - m) / 1.01), 6)) / 100
def nc_lim(n, m):
    v = m * (1 - m / n)
    return math.ceil(round(100 * math.sqrt(v * (1 + (n - 1) * 0.001)), 6)) / 100, math.floor(round(100 * math.sqrt(v * (1 + (n - 1) * 0.99)), 6)) / 100


def rand_scale(rng):
    """a scale, a mean, an SD and a cutoff that the form takes, all to two decimals"""
    R = rng.choice([1, 1.5, 7, 20, 36, 100, 120, 600, 1200, 5000, 60000, round(rng.uniform(1, 3000), 2)])
    L = rng.choice([0, 0, 1, 200, 400, -50, -99999, round(rng.uniform(-500, 500), 2)]); U = round(L + R, 2)
    if U > 99999: L, U = 0, R
    a, b = mu_lim(L, U); m = round(rng.choice([a, b, rng.uniform(a, b), rng.uniform(a, b), (L + U) / 2]), 2); m = min(b, max(a, m))
    c, d = sd_lim(L, U, m); s = round(rng.choice([c, d, rng.uniform(c, d), rng.uniform(c, d), c + (d - c) * rng.random() ** 3]), 2); s = min(d, max(c, s))
    cut = round(rng.choice([L, U, rng.uniform(L, U), rng.uniform(L, U), m]), 2)
    return L, U, m, s, cut


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def note(h):
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes)
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))


def fresh(seed=1):
    h = Harness(PROG, idle_key=ESC, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('bdInit()')
    return h


def K(i): return ('tap', 26 + 53 * (i - 1), 228)
def M(i): return [K(6), ('pick', i)]                    # an item of the menu, from the main page


def run(ev=(), seed=3, app=None, h=None):
    """a whole run of BetaDistLab(): the opening page takes Enter, then the events: a number is a key, ('tap', x, y) a tap,
    ('pick', n) a CHOOSE answer, ('form', [...]) or ('form', CANCEL) an INPUT answer; when they are used up the harness
    presses Esc whenever the program waits"""
    if h is None:
        h = Harness(PROG, idle_key=ESC, home_minus=True, seed=seed)
        h.max_screens = 6000
    for k_, v_ in (app or {}).items(): h.globals_[k_] = [x if isinstance(x, str) else float(x) for x in v_]
    h.press(ENTER)
    for e in ev:
        if isinstance(e, int): h.press(e)
        elif e[0] == 'tap': h.tap(e[1], e[2])
        elif e[0] == 'pick': h.choose(e[1])
        elif e[0] == 'form': h.answer(e[1])
    try: res = h.execute('BetaDistLab()'); err = None
    except Exception as x: res, err = None, '%s: %s' % (type(x).__name__, str(x)[:400])
    note(h); RUNS[0] += 1
    if err: ERRS.append((ev, err))
    if res is not None: RETS.append(res)
    h.res, h.err = res, err
    return h


def pages(h, func): return [p for p in h.pages if p.func == func]
def tx(pg): return [t.text for t in pg.texts]
def last(h, func): return pages(h, func)[-1]
def row(pg, y): return [t.text for t in sorted((t for t in pg.texts if t.y == y), key=lambda t: t.x)]
def boxes(h): return [m_.text for m_ in h.msgboxes]
def lines(pg, color, grob=None, cmd='LINE_P'): return [s.args for s in pg.shapes if s.cmd == cmd and int(s.args[-1 if cmd == 'LINE_P' else -2]) == color and (grob is None or s.grob == grob)]
def menus(h): return [tuple(s_.menu) for s_ in h.screens if s_.menu]
def state(h): return tuple(G(h, k) for k in ('bdLo', 'bdHi', 'bdMu', 'bdSd', 'bdCt', 'bdTtl'))


OV.install()

# ================================================================ S. static
print('=== S. static')
src_lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in src_lines)
flat = re.sub(r'\s*\n//\s*', ' ', SRC)
check('S1 the first line is the pragma; the header names BetaDistLab beta ver02 and its date, and says what the first version was; the opening page says "beta ver02"',
      src_lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// BETADISTLAB - beta ver02' in SRC and '// beta ver02 (25 Dec 2026): ' in SRC and '// beta ver01 (24 Dec 2026): first version.' in SRC
      and 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, bdGRAY, 64);' in SRC and not re.findall(r'beta ver0[3-9]', SRC))
m = re.search(r'EXPORT BetaDistLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement after BetaDistLab()\'s LOCAL line sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=", and the whole file is ASCII', '!=' not in code and all(ord(c) < 128 for c in SRC), sorted(set(c for c in SRC if ord(c) >= 128)))
loc = [l for l in src_lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC); fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the %d INPUTs is a number field, {name,[0]} (%d fields)' % (len(forms), len(fnames)),
      len(forms) == code.count('INPUT(') == 3 and len(fnames) == sum(f.count('[0]') for f in forms) == sum(f.count('{') for f in forms) == 13)
exports = re.findall(r'\w+', ' '.join(re.findall(r'^EXPORT ([\w, ]+)', SRC, re.M))); heads = re.findall(r'^(?:EXPORT )?([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
cs3 = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', PROG], capture_output=True, text=True)
others = [p for p in sorted(glob.glob('programs/*.txt') + glob.glob('candidates/*.txt')) if 'BetaDistLab' not in p]
fn2 = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + others + [PROG], capture_output=True, text=True)
check('S6 only BetaDistLab() and BD_VALS are EXPORTed; the other %d routines begin with bd; case_scan_v3 --strict finds nothing; fleet_names_v2 over the '
      'fleet finds no clash (%s)' % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['BD_VALS', 'BetaDistLab'] and all(n.startswith('bd') for n in heads if n != 'BetaDistLab') and len(set(n.lower() for n in heads)) == len(heads)
      and cs3.returncode == 0 and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads) | set(w.lower() for l in src_lines if l.startswith('LOCAL ') for w in re.findall(r'\bbd\w+', l)) | {'bd_vals'}
theirs = {}
for p in others:
    t_ = io.open(p, encoding='utf-8', errors='ignore').read()                     # a name inside a routine of theirs (a LOCAL, indented) is that routine's own
    w = (set(x.lower() for x in re.findall(r'^(?:EXPORT )?([A-Za-z]\w*)\(', t_, re.M)) | set(x.lower() for l in re.findall(r'^(?:LOCAL|EXPORT) ([^\n(]*);', t_, re.M) for x in re.findall(r'[A-Za-z]\w*', l))) & mine
    if w: theirs[os.path.basename(p)] = sorted(w)[:3]
check('S7 no routine, file-level variable or exported name of another program is one of BetaDistLab\'s %d names (its routines, its file-level variables and BD_VALS)' % len(mine), not theirs and len(mine) > 130, theirs)
called = set(re.findall(r'\b(bd[A-Za-z0-9]*)\(', code)); defined = set(n for n in heads if n != 'BetaDistLab')
early = [n for n in defined if re.search(r'\b' + n + r'\(', code).start() != re.search(r'(?m)^' + n + r'\(', code).start()]
check('S8 every one of the %d routines is called somewhere, and stands above its first call' % len(defined), defined <= called and not early, (defined - called, early))
check('S9 MSGBOX is called only in bdMsg, INPUT\'s result is always kept and tested, and bdAfter follows every dialog',
      code.count('MSGBOX(') == 1 and len(re.findall(r'\w+ := INPUT\(', code)) == code.count('INPUT(')
      and all('bdAfter();' in SRC[i.start():i.start() + 1100] for i in re.finditer(r'(?:INPUT|CHOOSE)\(', SRC)))
check('S10 no probability is worked out as 1 minus a CDF of the calculator: every NORMALD_CDF stands alone or in a sum or a difference of two tails, and the '
      'upper tail of the normal curve is the lower tail of the mirror point',
      not re.search(r'1\s*-\s*NORMALD_CDF', code) and 'NORMALD_CDF(bdMu, bdSd, 2*bdMu - tuX)' in SRC and 'NORMALD_CDF(bdMu, bdSd, bdLo) + NORMALD_CDF(bdMu, bdSd, 2*bdMu - bdHi)' in SRC)
N_ = FACTS['nces_2021_table_327_10']; B_ = FACTS['bus_note_2026_12_24']; W_ = FACTS['nih_wais_iv']; Q_ = FACTS['made_up']
check('S11 the examples carry the numbers of the sources as source_facts.json records them: the GRE of 1975-76 (%s to %s; verbal %s and %s, quantitative %s and %s; '
      '%s test takers), the cutoffs %s and %s of the note, and the limits %s and %s of one IQ test on a normal model %s, %s'
      % (N_['scale'][0], N_['scale'][1], N_['verbal_mean'], N_['verbal_sd'], N_['quant_mean'], N_['quant_sd'], fx(N_['takers'], 0), B_['verbal_cutoff'], B_['quant_cutoff'], W_['min'], W_['max'], W_['mean'], W_['sd']),
      'bdLo := 200; bdHi := 800; bdMu := 492; bdSd := 127; bdCt := 700;' in SRC and 'bdLo := 200; bdHi := 800; bdMu := 510; bdSd := 138; bdCt := 660;' in SRC
      and (N_['scale'], N_['verbal_mean'], N_['verbal_sd'], N_['quant_mean'], N_['quant_sd'], B_['verbal_cutoff'], B_['quant_cutoff']) == ([200, 800], 492, 127, 510, 138, 700, 660)
      and 'bdLo := 40; bdHi := 160; bdMu := 100; bdSd := 15; bdCt := 130;' in SRC and (W_['min'], W_['max'], W_['mean'], W_['sd']) == (40, 160, 100, 15)
      and '"GRE 1975-76, 299,292 test takers, scale 200 to 800."' in SRC and '"Verbal mean 492, SD 127. Quantitative mean 510, SD 138."' in SRC and N_['takers'] == 299292)
cb = B_['combined']; sd_c = math.sqrt(N_['verbal_sd'] ** 2 + N_['quant_sd'] ** 2 + 2 * cb['r'] * N_['verbal_sd'] * N_['quant_sd'])
check('S12 the combined scale: 400 to 1,600 and mean 1,002 are the sums; the SD of the note, %s, is (127^2 + 138^2 + 2 x 0.55 x 127 x 138)^0.5 = %.6f; the program keeps two '
      'decimals, 233.35, and says on the screen that 0.55 is assumed' % (cb['sd'], sd_c),
      (cb['L'], cb['U'], cb['mean']) == (2 * N_['scale'][0], 2 * N_['scale'][1], N_['verbal_mean'] + N_['quant_mean']) and round(sd_c, 6) == cb['sd'] and round(sd_c, 2) == 233.35
      and 'bdLo := 400; bdHi := 1600; bdMu := 1002; bdSd := 233.35; bdCt := 1360;' in SRC and 'bdTtl := "GRE combined (assumed r = 0.55)";' in SRC and cb['cutoff'] == 1360)
qz = Q_['quiz']; hq = fresh()
check('S13 the made-up quiz in the program is the one in source_facts.json (%d scores from %d to %d), and its mean and SD, %.4f and %.4f, are what the fifth example shows, 15.57 and 4'
      % (len(qz), min(qz), max(qz), np.mean(qz), np.std(qz, ddof=1)),
      (hq.execute('bdDEx()'), [float(x) for x in G(hq, 'bdDV')])[1] == [float(x) for x in qz] and round(float(np.mean(qz)), 2) == 15.57 and round(float(np.std(qz, ddof=1)), 2) == 4.0
      and 'bdLo := 0; bdHi := 20; bdMu := 15.57; bdSd := 4; bdCt := 18;' in SRC and Q_['quiz_scale'] == [0, 20])
check('S14 the header says what was read and what was not: the abstract only of Lord (1964), and that every probability is a model\'s estimate',
      'its abstract only' in flat and 'a model\'s estimate, not a published norm of any test' in flat and 'FREE FOR EDUCATIONAL AND PERSONAL USE' in SRC)

# ================================================================ A. arithmetic
print('=== A. arithmetic, against SciPy')
rng = random.Random(140); h = fresh()
xs = [10 ** rng.uniform(-2, 3.6) for _ in range(1500)] + [0.01, 0.4999, 0.5, 1, 2, 2499, 5000]
worst = max(abs(h.execute('bdLGam(%r)' % x) - SP.gammaln(x)) / max(1.0, abs(SP.gammaln(x))) for x in xs)
check('A1 bdLGam against scipy.special.gammaln, %d numbers from 0.01 to 5,000 (the largest relative difference %.1e)' % (len(xs), worst), worst < 1e-12)

cases = []                                               # the curves that the forms can give, on the 0-to-1 scale
for _ in range(1500):
    L, U, m, s, cut = rand_scale(rng); cases.append((L, U, m, s, cut))
worst = wrel = 0; n = 0; bad = []
for L, U, m, s, cut in cases:
    a, b = ab(L, U, m, s)
    for x in (rng.random(), rng.random() ** 4, 1 - rng.random() ** 4, (cut - L) / (U - L)):
        if not 0 < x < 1: continue
        got, want = h.execute('bdBInc(%r,%r,%r,%r)' % (a, b, x, 1 - x)), SP.betainc(a, b, x); n += 1
        worst = max(worst, abs(got - want))
        if want > 1e-250: wrel = max(wrel, abs(got / want - 1) if want < 0.5 else 0)
        if abs(got - want) > 1e-9: bad.append((a, b, x, got, want))
check('A2 bdBInc against scipy.special.betainc, %d points of %d curves that the form can give, a + b from %.3f to %.0f (the largest difference %.1e; the largest relative '
      'difference of a small lower tail %.1e)' % (n, len(cases), min(sum(ab(*c[:4])) for c in cases), max(sum(ab(*c[:4])) for c in cases), worst, wrel), not bad and worst < 1e-10 and wrel < 1e-8, bad[:2])
worst = wg = 0
for L, U, m, s, cut in cases:
    r = h.execute('bdFitAB(%r,%r,%r,%r)' % (L, U, m, s)); d = ST.beta(r[0], r[1], loc=L, scale=U - L)
    worst = max(worst, abs(d.mean() - m) / (U - L), abs(d.std() - s) / s, abs(r[0] - ab(L, U, m, s)[0]) / r[0], abs(r[1] - ab(L, U, m, s)[1]) / r[1])
    wg = max(wg, abs(r[2] + SP.betaln(r[0], r[1])) / max(1.0, abs(SP.betaln(r[0], r[1]))))
check('A3 the fit by moments: SciPy\'s beta curve with the program\'s a and b has the mean and the SD that were entered (%d curves; the largest relative difference %.1e), '
      'and the log of the constant is minus SciPy\'s betaln (%.1e)' % (len(cases), worst, wg), worst < 1e-9 and wg < 1e-11)


def bench(L, U, m, s, c):
    r = h.execute('bdFitAB(%r,%r,%r,%r)' % (L, U, m, s))
    return h.execute('bdBLow(%r,%r,%r,%r,%r)' % (c, L, U, r[0], r[1]))


b1, b2, b3, b4 = bench(200, 800, 492, 127, 700), bench(200, 800, 510, 138, 660), bench(400, 1600, 1002, cb['sd'], 1360), bench(400, 1600, 1002, 233.35, 1360)
check('A4 the three benchmarks of the note in the BUS: %.6f, %.6f and, with the SD %s, %.6f; with the two decimals that the screen keeps, 233.35, it is %.6f (0.9342 either way)'
      % (b1, b2, cb['sd'], b3, b4), (round(b1, 6), round(b2, 6), round(b3, 6)) == (B_['verbal_cdf'], B_['quant_cdf'], cb['cdf']) and round(b4, 6) == 0.934188
      and abs(b1 - beta(200, 800, 492, 127).cdf(700)) < 1e-11 and abs(b3 - beta(400, 1600, 1002, cb['sd']).cdf(1360)) < 1e-11 and pr(b3) == pr(b4) == '0.9342')
worst = wrel = 0; n = 0; bad = []; wsf = [0]
for L, U, m, s, cut in cases:
    a, b = ab(L, U, m, s); d = ST.beta(a, b, loc=L, scale=U - L)
    for c in (cut, L + (U - L) * rng.random() ** 5, U - (U - L) * rng.random() ** 5, L, U):
        lo, up = h.execute('bdBLow(%r,%r,%r,%r,%r)' % (c, L, U, a, b)), h.execute('bdBUp(%r,%r,%r,%r,%r)' % (c, L, U, a, b)); n += 1
        if c <= L or c >= U:
            if (lo, up) != ((0, 1) if c <= L else (1, 0)): bad.append(('end', L, U, c, lo, up))
            continue
        # the reference is SciPy's incomplete beta and its complement, always at the distance from the NEARER end of the scale: u or 1 - u taken
        # from a point very close to the other end has lost the digits that a curve with a small a or b needs (scipy.stats' sf works from u alone)
        x, y = (c - L) / (U - L), (U - c) / (U - L)
        wl, wu = (SP.betainc(a, b, x), SP.betaincc(a, b, x)) if x <= 0.5 else (SP.betaincc(b, a, y), SP.betainc(b, a, y)); wl, wu = clamp(float(wl)), clamp(float(wu))
        e = max(abs(lo - wl), abs(up - wu), abs(lo + up - 1)); worst = max(worst, e)
        if e > 1e-10: bad.append(('far', L, U, m, s, c, a, b, lo, wl, up, wu))
        if 0.001 < (c - L) / (U - L) < 0.999: wsf[0] = max(wsf[0], abs(up - d.sf(c)))
        for g_, w_ in ((lo, wl), (up, wu)):
            if 1e-90 < w_ < 0.5: wrel = max(wrel, abs(g_ / w_ - 1))
        if not (0 < lo < 1 and 0 < up < 1): bad.append(('inside', L, U, c, lo, up))
check('A5 both tails of the beta curve against SciPy\'s incomplete beta and its complement, each taken at the distance from the nearer end of the scale, as the program does '
      '(%d cutoffs, many of them very close to an end; the largest difference %.1e, and the two tails add up to 1 as closely; a tail below a half keeps its digits: the largest '
      'relative difference %.1e; away from the ends scipy.stats\' own sf agrees within %.1e); exactly 0 and 1 at the two ends of the scale and never 0 or 1 between them'
      % (n, worst, wrel, wsf[0]), not bad and worst < 1e-10 and wrel < 1e-8 and wsf[0] < 1e-10, bad[:2])
worst = wrel = 0
for L, U, m, s, cut in cases[:600]:
    setg(h, 'bdLo', L); setg(h, 'bdHi', U); setg(h, 'bdMu', m); setg(h, 'bdSd', s); d = ST.norm(m, s)
    for c in (cut, L, U, m + 9 * s, m - 9 * s):
        lo, up = h.execute('bdNLow(%r)' % c), h.execute('bdNUp(%r)' % c)
        for g_, w_ in ((lo, clamp(d.cdf(c))), (up, clamp(d.sf(c)))):
            worst = max(worst, abs(g_ - w_)); wrel = max(wrel, abs(g_ / w_ - 1) if w_ < 0.5 else 0)
    worst = max(worst, abs(h.execute('bdOut()') - clamp(d.cdf(L) + d.sf(U))))
check('A6 both tails of the normal curve and the proportion off the scale against SciPy (600 curves; the largest difference %.1e; an upper tail 9 SDs out keeps its digits, %.1e)'
      % (worst, wrel), worst < 1e-12 and wrel < 1e-9)
QS = [0.001, 0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 0.999]; worst = 0; bad = []
for L, U, m, s, cut in cases[:260]:
    r = h.execute('bdFitAB(%r,%r,%r,%r)' % (L, U, m, s)); d = ST.beta(r[0], r[1])
    for q in QS:
        got = h.execute('bdBQ(%r,%r,%r,%r,%r)' % (q, r[0], r[1], r[2], float((ST.norm.ppf(q, m, s) - L) / (U - L)))); e = abs(got - d.ppf(q)); worst = max(worst, e)
        if e > 2e-9: bad.append((L, U, m, s, q, got, d.ppf(q)))
check('A7 the nine percentiles of the beta curve against SciPy\'s ppf, on the 0-to-1 scale (%d curves, started from the normal curve\'s percentile as the page does; the largest '
      'difference %.1e)' % (260, worst), not bad, bad[:2])
bad = []; tmin, tmax = 9, 0
for _ in range(1500):
    R = rng.choice([1, 1.01, 3.33, 20, 600, 1200, 199998, round(rng.uniform(1, 5000), 2)]); L = rng.choice([0, -99999, 200, round(rng.uniform(-300, 300), 2)]); U = round(L + R, 2)
    if U > 99999: L, U = round(99999 - R, 2), 99999
    got = h.execute('bdMuLim(%r,%r)' % (L, U)); a, b = mu_lim(L, U)
    if [round(x, 9) for x in got] != [round(a, 9), round(b, 9)] or a - L < 0.01 * (U - L) - 1e-9 or U - b < 0.01 * (U - L) - 1e-9 or a > b: bad.append(('mean', L, U, got)); continue
    for m in (a, b, round(rng.uniform(a, b), 2)):
        got = h.execute('bdSdLim(%r,%r,%r)' % (L, U, m)); c, d = sd_lim(L, U, m)
        if [round(x, 9) for x in got] != [round(c, 9), round(d, 9)] or c > d: bad.append(('SD', L, U, m, got)); continue
        for s in (c, d):
            p, q = ab(L, U, m, s); tmin, tmax = min(tmin, p + q), max(tmax, p + q)
            if not (p > 0 and q > 0 and p + q >= 0.01 - 1e-9 and p + q <= 2499 + 1e-6): bad.append(('a, b', L, U, m, s, p, q))
check('A8 the limits of the form: the mean 1%% of the range inside each end and the SD from 1%% of the range to ((m - L)(U - m)/1.01)^0.5, both to two decimals; at every limit a '
      'beta curve exists, with a + b from %.4f to %.1f (1,500 scales)' % (tmin, tmax), not bad, bad[:3])


def nc_ab(n, m, s):
    """the beta-binomial with mean m and SD s: the part r of the spread that comes from students differing, then a + b = 1/r - 1"""
    p = m / n; r = (s * s / (n * p * (1 - p)) - 1) / (n - 1)
    return p * (1 / r - 1), (1 - p) * (1 / r - 1)


def rand_nc(rng):
    n = rng.choice([2, 3, 10, 40, 60, 100, rng.randint(2, 100)]); m = round(rng.choice([n / 100, 99 * n / 100, rng.uniform(n / 100, 99 * n / 100), n / 2]), 2)
    m = min(math.floor(99 * n) / 100, max(math.ceil(n) / 100, m)); c, d = nc_lim(n, m); s = min(d, max(c, round(rng.choice([c, d, rng.uniform(c, d), rng.uniform(c, d)]), 2)))
    return n, m, s, rng.randint(0, n)


worst = wms = wt = 0; bad = []; ncs = [rand_nc(rng) for _ in range(500)] + [(40, 26, 7.5, 32)]
for n, m, s, k in ncs:
    for nm, v in (('bdNI', n), ('bdNM', m), ('bdNS', s), ('bdNK', k)): setg(h, nm, float(v))
    h.execute('bdNcFit()'); a, b = nc_ab(n, m, s); P, X = [float(x) for x in G(h, 'bdNP')], [float(x) for x in G(h, 'bdNX')]; d = ST.betabinom(n, a, b); ks = np.arange(n + 1)
    worst = max(worst, np.abs(np.array(P) - ST.binom.pmf(ks, n, m / n)).max(), np.abs(np.array(X) - d.pmf(ks)).max())
    ms = h.execute('bdNcMS(%s)' % arg(X)); wms = max(wms, abs(ms[0] - m), abs(ms[1] - s), abs(d.mean() - m), abs(d.std() - s), abs(sum(X) - 1), abs(G(h, 'bdNA') - a) / a, abs(G(h, 'bdNB') - b) / b)
    for kk in (k, 0, n, rng.randint(0, n)):
        up, lo = h.execute('bdNcUp(%s,%d)' % (arg(X), kk)), h.execute('bdNcLo(%s,%d)' % (arg(X), kk))
        wt = max(wt, abs(up - (1 if kk == 0 else clamp(d.sf(kk - 1)))), abs(lo - (0 if kk == 0 else clamp(d.cdf(kk - 1)))))
    if min(X) <= 0 or min(P) <= 0 or len(X) != n + 1: bad.append((n, m, s))
check('A9 number-correct scores: the binomial against scipy.stats.binom and the beta-binomial against scipy.stats.betabinom (%d tests of 2 to 100 questions; the largest '
      'difference of a term %.1e); the terms add to 1 and have the mean and the SD that were entered, by SciPy and by bdNcMS (%.1e); P(X >= k) and P(X < k) (%.1e); every term is positive'
      % (len(ncs), worst, wms, wt), not bad and worst < 1e-11 and wms < 1e-8 and wt < 1e-10, bad[:2])
setg(h, 'bdNI', 40.0); setg(h, 'bdNM', 26.0); setg(h, 'bdNS', 7.5); h.execute('bdNcFit()'); X = [float(x) for x in G(h, 'bdNX')]; P = [float(x) for x in G(h, 'bdNP')]
check('A9b the made-up test of 40 questions: P(X >= 32) is %.4f by the binomial and %.4f by the beta-binomial (SciPy: %.4f and %.4f)'
      % (sum(P[32:]), sum(X[32:]), ST.binom.sf(31, 40, 0.65), ST.betabinom(40, *nc_ab(40, 26, 7.5)).sf(31)),
      pr(sum(P[32:])) == '0.0303' == pr(ST.binom.sf(31, 40, 0.65)) and pr(sum(X[32:])) == '0.2646' == pr(ST.betabinom(40, *nc_ab(40, 26, 7.5)).sf(31)))


def zref(m, s, F, C):
    """{P below, P above, P between, censored mean and SD, truncated mean and SD}: the tails by SciPy, the moments by numerical integration"""
    f, g = (F - m) / s, (C - m) / s; d = ST.norm; pF, pC = d.cdf(f), d.sf(g); Z = d.sf(f) - d.sf(g) if f >= 0 else d.cdf(g) - d.cdf(f)
    e = f * pF + g * pC + SI.quad(lambda z: z * d.pdf(z), f, g, epsabs=1e-15, epsrel=1e-13)[0]
    v = (f - e) ** 2 * pF + (g - e) ** 2 * pC + SI.quad(lambda z: (z - e) ** 2 * d.pdf(z), f, g, epsabs=1e-15, epsrel=1e-13)[0]; t = ST.truncnorm(f, g)
    return [pF, pC, Z, m + s * e, s * math.sqrt(v), m + s * t.mean(), s * t.std()]


def rand_z(rng):
    m = round(rng.choice([100, 0, 50, 500, rng.uniform(-9999, 9999)]), 2); s = round(rng.choice([15, 1, 0.1, 10, 100, 999, rng.uniform(0.1, 999)]), 2)
    lo, hi = m - 4.5 * s, m + 4.5 * s; F = round(rng.uniform(lo, hi - s / 2), 2); C = round(rng.uniform(F + s / 2, hi), 2)
    F = max(F, math.ceil(100 * lo) / 100); C = min(C, math.floor(100 * hi) / 100)
    return (m, s, F, C) if C - F >= s / 2 else (100, 15, 40, 160)


worst = 0; bad = []; zs = [rand_z(rng) for _ in range(400)] + [(100, 15, 40, 160), (100, 15, 70, 130), (100, 15, 55, 145), (100, 15, 85, 130), (100, 15, 32.5, 40), (100, 15, 160, 167.5)]
for m, s, F, C in zs:
    for nm, v in (('bdZM', m), ('bdZS', s), ('bdZF', F), ('bdZC', C)): setg(h, nm, float(v))
    h.execute('bdZCalc()'); got = [float(x) for x in G(h, 'bdZR')]; want = zref(m, s, F, C)
    e = max([abs(got[i] - want[i]) for i in (0, 1, 2)] + [abs(got[i] - want[i]) / s for i in (3, 4, 5, 6)]); worst = max(worst, e)
    if e > 2e-9: bad.append((m, s, F, C, got, [float(x) for x in want]))
z1, z2 = zref(100, 15, 70, 130), zref(100, 15, 85, 130)
check('A10 floor and ceiling: the two tails against SciPy, the truncated mean and SD against scipy.stats.truncnorm, and the censored mean and SD against a numerical integral '
      '(%d models; the largest difference %.1e of an SD).  With limits 70 and 130 on mean 100, SD 15, the SD becomes %.2f censored and %.2f truncated' % (len(zs), worst, z1[4], z1[6]),
      not bad and (round(z1[4], 4), round(z1[6], 4)) == (14.3917, 13.1944) and (round(z2[3], 4), round(z2[4], 4), round(z2[5], 4), round(z2[6], 4)) == (101.1224, 12.6632, 103.4446, 10.8142), bad[:1])


def rand_data(rng):
    L, U = rng.choice([(0, 20), (0, 100), (200, 800), (-5, 5), (40, 160)]); n = rng.randint(3, 100); dec = rng.choice([0, 0, 1, 2])
    v = [round(min(U, max(L, rng.gauss(L + (U - L) * rng.uniform(0.2, 0.9), (U - L) * rng.uniform(0.02, 0.4)))), dec) for _ in range(n)]
    w = [rng.randint(1, rng.choice([3, 40, 9999])) for _ in v] if rng.random() < 0.5 else []
    return L, U, v, w


def dref(L, U, v, w):
    x = np.repeat(v, w) if w else np.array(v, float); m, s = r12(x.mean(), 2), r12(x.std(ddof=1), 2); gn = ST.kstest(x, ST.norm(m, s).cdf).statistic
    a, b = mu_lim(L, U); fit = a <= m <= b and sd_lim(L, U, m)[0] <= s <= sd_lim(L, U, m)[1]
    p, q = ab(L, U, m, s) if fit else (0, 0); gb = ST.kstest(x, ST.beta(p, q, loc=L, scale=U - L).cdf).statistic if fit else 0
    return len(x), m, s, int(fit), p, q, gn, gb


worst = 0; bad = []; nfit = 0; ds = [rand_data(rng) for _ in range(300)] + [(0, 20, qz, [])]
for L, U, v, w in ds:
    if np.std(np.repeat(v, w) if w else v, ddof=1) < 0.006: continue
    setg(h, 'bdDV', [float(x) for x in v]); setg(h, 'bdDW', [float(x) for x in w]); setg(h, 'bdDL', float(L)); setg(h, 'bdDU', float(U)); h.execute('bdDFit()')
    got = [float(x) for x in G(h, 'bdDS')]; want = dref(L, U, v, w); nfit += want[3]
    e = max(abs(got[0] - want[0]), abs(got[1] - want[1]), abs(got[2] - want[2]), abs(got[3] - want[3]), abs(got[4] - want[4]) / max(1, want[4]), abs(got[5] - want[5]) / max(1, want[5]), abs(got[7] - want[6]), abs(got[8] - want[7]))
    x = np.repeat(v, w) if w else np.array(v, float); ux = sorted(set(float(t) for t in v)); ec = [float((x <= t).mean()) for t in ux]
    if [float(t) for t in G(h, 'bdDX')] != ux or max(abs(a_ - b_) for a_, b_ in zip([float(t) for t in G(h, 'bdDE')], ec)) > 1e-12: bad.append(('cdf', L, U, v[:5]))
    worst = max(worst, e)
    if e > 1e-9: bad.append((L, U, v[:6], w[:6], got, want))
qd = dref(0, 20, qz, [])
check('A11 your own scores: n, the mean and the SD with (n - 1) against numpy (scores counted by their counts), the scores\' own CDF, the beta curve fitted to the mean and the SD '
      'as shown, and the largest gaps against scipy.stats.kstest (%d sets of scores, %d of them with a beta curve; the largest difference %.1e).  The quiz: gaps %.3f and %.3f'
      % (len(ds), nfit, worst, qd[6], qd[7]), not bad and worst < 1e-9 and nfit > 150 and (qd[1], qd[2]) == (15.57, 4.0), bad[:1])

# ---------------------------------------------------------------- the pages against SciPy
print('=== A (continued). what the pages show, against SciPy')
PRE = {1: (200, 800, 492, 127, 700, 'GRE verbal 1975-76'), 2: (200, 800, 510, 138, 660, 'GRE quantitative 1975-76'), 3: (400, 1600, 1002, 233.35, 1360, 'GRE combined (assumed r = 0.55)'),
       4: (40, 160, 100, 15, 130, 'IQ example, 40 to 160'), 5: (0, 20, 15.57, 4, 18, 'A made-up quiz')}


def want_main(L, U, m, s, c, title):
    """every text of the main page that carries a number, from SciPy"""
    a, b = ab(L, U, m, s); x, y = (c - L) / (U - L), (U - c) / (U - L); nd = ST.norm(m, s)
    bl, bu = (0, 1) if c <= L else (1, 0) if c >= U else ((SP.betainc(a, b, x), SP.betaincc(a, b, x)) if x <= 0.5 else (SP.betaincc(b, a, y), SP.betainc(b, a, y)))
    bl, bu = (bl, bu) if c <= L or c >= U else (clamp(float(bl)), clamp(float(bu))); off = clamp(nd.cdf(L) + nd.sf(U))
    return {2: ['%s: mean %s, SD %s' % (title, fs(m), fs(s))], 130: ['P(X %s %s)' % (LE, fs(c)), 'P(X > %s)' % fs(c), 'off the scale'],
            143: ['Normal curve'] + pr2(clamp(nd.cdf(c)), clamp(nd.sf(c))) + [pr(off)], 156: ['Beta curve'] + pr2(bl, bu) + ['0'],
            171: ['The normal model puts %s in 10,000 scores off the scale.' % of(off)],
            184: ['The beta curve (a = %s, b = %s) %s' % (sh(a), sh(b), 'rises at both ends.' if r12(a, 3) < 1 and r12(b, 3) < 1 else 'rises at one end.' if r12(a, 3) < 1 or r12(b, 3) < 1 else 'stays on the scale.')]}, (a, b, clamp(nd.cdf(c)), bl, off)


def cmp_main(pg, L, U, m, s, c, title):
    w, v = want_main(L, U, m, s, c, title); out = []
    for y, t in w.items():
        got = row(pg, y)
        if y == 184 and got != t:
            # a and b to three decimals: where one of them ends in an exact 5 (a = 0.0175) the calculator, which works in decimals, rounds it up, and the
            # PC, which holds 400.01 - 400 as 0.0099999999999909, may round it down; such a line is compared as numbers, within half of the last decimal
            g_ = re.fullmatch(r'The beta curve \(a = ([\d,.]+), b = ([\d,.]+)\) (.*)', got[0] if got else ''); unit = lambda z: 0.5001 * (0.001 if z < 100 else 0.1 if z < 10000 else 1)
            if g_ and g_.group(3) == t[0].split(') ')[1] and abs(num(g_.group(1)) - v[0]) <= unit(v[0]) and abs(num(g_.group(2)) - v[1]) <= unit(v[1]): TIES[0] += 1; continue
        if got != t: out.append((y, got, t))
    return out, v


bad = []; TIES = [0]
for i, p in PRE.items():
    hh = run(([K(1), ('pick', i)] if i > 1 else []))
    d, v = cmp_main(last(hh, 'bdDraw'), *p); bv = [float(x) for x in G(hh, 'BD_VALS')]
    if d or max(abs(a_ - b_) for a_, b_ in zip(bv, v)) > 1e-10 or hh.res != 'BetaDistLab at or below %s, normal %s, beta %s. See BD_VALS' % (fs(p[4]), pr(v[2]), pr(v[3])): bad.append((i, d, bv, hh.res))
check('A12 the main page of the five examples: every proportion, the number of 10,000 people, a and b are SciPy\'s; BD_VALS holds {a, b, the two proportions at or below the '
      'cutoff, the proportion off the scale}, and the program returns the two proportions', not bad, bad[:2])
forms = [rand_scale(rng) for _ in range(70)] + [(0, 1, 0.5, 0.49, 0.5), (0, 100, 50, 1, 50), (0, 100, 1, 1, 0.5), (-99999, 99999, 0, 99502.72, 0), (0, 20, 19.8, 1.4, 20), (0, 20, 0.2, 1.4, 0)]
bad = []; nb = 0; seen = set()
for L, U, m, s, c in forms:
    hh = run([K(2), ('form', [L, U, m, s, c])])
    if boxes(hh): bad.append(('refused', L, U, m, s, c, boxes(hh))); continue
    d, v = cmp_main(last(hh, 'bdDraw'), L, U, m, s, c, 'Your numbers'); nb += 1; seen |= set(row(last(hh, 'bdDraw'), 143)[1:] + row(last(hh, 'bdDraw'), 156)[1:3])
    if d or max(abs(a_ - b_) / max(1.0, abs(b_)) for a_, b_ in zip([float(x) for x in G(hh, 'BD_VALS')], v)) > 1e-9: bad.append((L, U, m, s, c, d[:2]))
check('A13 the main page for %d sets of numbers typed into the form, from a range of 1 to a range of 199,998 and from the smallest SD to the largest: every proportion, a, b and '
      'BD_VALS are SciPy\'s (%d lines where a or b ends in an exact 5 were compared as numbers); "< 0.0001", "> 0.9999", "0" and "1" all came up' % (nb, TIES[0]), not bad and TIES[0] <= 3 and nb == len(forms) and {'< 0.0001', '> 0.9999', '0', '1'} <= seen, bad[:2])


def curve_heights(L, U, m, s):
    """the heights in pixels of the two curves of the picture: the normal curve at x = 10 to 310, the beta curve at x = 60 to 260"""
    a, b = ab(L, U, m, s); R = U - L; nd = ST.norm(m, s); bd = ST.beta(a, b, loc=L, scale=R)
    N = [nd.pdf(L + (i - 50) * R / 200) for i in range(301)]; B = [bd.pdf(L + R * max(0.001, min(0.999, i / 200))) for i in range(201)]
    top = 1.08 * max(nd.pdf(m), min(max(B[1:200]), 2.5 * nd.pdf(m)))
    return [min(94, int(r12(94 * v / top, 0))) for v in N], [min(94, int(r12(94 * v / top, 0))) for v in B]


def seg(pg, color):
    return [(int(a[0]), int(a[1]), int(a[2]), int(a[3])) for a in lines(pg, color, 'G2')]


bad = []; nred = 0
for i, p in list(PRE.items()) + [(9, f + ('Your numbers',)) for f in forms[:25]]:
    L, U, m, s, c, title = p; hh = run([K(1), ('pick', i)] if i in PRE and i > 1 else [] if i == 1 else [K(2), ('form', [L, U, m, s, c])]); pg = last(hh, 'bdDraw')
    N, B = curve_heights(L, U, m, s); blue = seg(pg, BLUE); mag = seg(pg, MAG); red = seg(pg, LRED)
    gN = [112 - blue[0][1]] + [112 - q[3] for q in blue]; gB = [112 - q[3] for q in mag[:1]] + [112 - q[3] for q in mag[1:-1]]
    eN = sum(1 for a_, b_ in zip(gN, N) if a_ != b_); eB = sum(1 for a_, b_ in zip(gB, B) if a_ != b_)
    okx = [q[0] for q in blue] == list(range(10, 310)) and [q[2] for q in blue] == list(range(11, 311)) and [q[0] for q in mag[1:-1]] == list(range(60, 260))
    wred = [(10 + k, 112 - N[k], 10 + k, 111) for k in range(301) if (k < 50 or k > 250) and N[k] >= 1]; nred += len(red)
    gx = [(int(a[0]), int(a[2])) for a in lines(pg, GRN) if a[1] == 17 and a[3] == 112]
    if len(gN) != 301 or len(gB) != 201 or max(abs(a_ - b_) for a_, b_ in zip(gN, N)) > 1 or max(abs(a_ - b_) for a_, b_ in zip(gB, B)) > 1 or eN > 3 or eB > 3 or not okx \
       or (eN == 0 and red != wred) or gx != [(int(r12(60 + 200 * (c - L) / (U - L), 0)),) * 2]:
        bad.append((i, L, U, m, s, eN, eB, okx, len(red), len(wred), gx))
check('A14 the picture of the curves for the five examples and 25 forms: the height of the normal curve at each of its 301 columns and of the beta curve at each of its 201 is '
      'SciPy\'s density on the picture\'s scale (a pixel is 1 off at most, where a height falls on a half); the part of the normal curve off the scale is shaded light red, column '
      'for column (%d columns in all), and nothing on the scale is; the green line stands at the cutoff' % nred, not bad and nred > 800, bad[:2])
bad = []
for i, p in list(PRE.items()) + [(9, f + ('Your numbers',)) for f in forms[:12]]:
    L, U, m, s, c, title = p; R = U - L; nd = ST.norm(m, s); bd = beta(L, U, m, s)
    hh = run(([K(1), ('pick', i)] if i in PRE and i > 1 else [] if i == 1 else [K(2), ('form', [L, U, m, s, c])]) + [K(3)]); pg = last(hh, 'bdDraw'); blue = seg(pg, BLUE); mag = seg(pg, MAG)
    wn = [112 - int(r12(94 * clamp(nd.cdf(L + (2 * k - 50) * R / 200)), 0)) for k in range(151)]; gn = [blue[0][1]] + [q[3] for q in blue]
    wb = [112] + [112 - int(r12(94 * (1 if k == 50 else clamp(bd.cdf(L + k * R / 50))), 0)) for k in range(1, 51)]; gb = [mag[1][1]] + [q[3] for q in mag[1:-1]]
    rects = sorted((int(a[0]), int(a[1]), int(a[2]), int(a[3])) for a in [s_.args for s_ in pg.shapes if s_.cmd == 'RECT_P' and s_.grob == 'G2'])
    y1, y2 = 112 - int(r12(94 * clamp(nd.cdf(L)), 0)), 112 - int(r12(94 * clamp(nd.cdf(U)), 0)); wr = sorted(([(57, y1, 59, 111)] if y1 < 112 else []) + ([(261, 18, 263, y2 - 1)] if y2 > 18 else []))
    if max(abs(a_ - b_) for a_, b_ in zip(gn, wn)) > 1 or len(gn) != 151 or max(abs(a_ - b_) for a_, b_ in zip(gb, wb)) > 1 or len(gb) != 51 or sum(1 for a_, b_ in zip(gn + gb, wn + wb) if a_ != b_) > 3 \
       or rects != wr or mag[0] != (10, 112, 60, 112) or mag[-1] != (260, 18, 310, 18) or 'Curve' not in menus(hh)[-1]:
        bad.append((i, L, U, m, s, rects, wr))
check('A15 the CDF view for the five examples and 12 forms: both curves are SciPy\'s CDFs on the picture\'s scale; the beta curve is flat at 0 before the scale and at 1 after it; '
      'the two red bars are what the normal curve has used up before the scale and what it has left after it', not bad, bad[:2])
bad = []; stars = 0
for i, p in list(PRE.items()) + [(9, f + ('Your numbers',)) for f in forms[:30]]:
    L, U, m, s, c, title = p; R = U - L; dec = 1 if R >= 100 else 2 if R >= 10 else 3; dec = 2 if dec < 2 and (r12(L, dec) != L or r12(U, dec) != U) else dec; bd = beta(L, U, m, s)
    hh = run(([K(1), ('pick', i)] if i in PRE and i > 1 else [] if i == 1 else [K(2), ('form', [L, U, m, s, c])]) + M(1)); pg = last(hh, 'bdPgEnd'); t = tx(pg)
    for k, q in enumerate(QS):
        r_ = row(pg, 46 + 13 * k); qn = ST.norm.ppf(q, m, s); star = r12(qn, dec) < L or r12(qn, dec) > U; stars += star
        nums = [z for z in r_ if z not in ('*',) and not z.endswith('%') and 'median' not in z]
        if len(nums) != 2 or abs(num(nums[0]) - qn) > 0.5001 * 10 ** -dec + 1e-9 * abs(qn) or abs(num(nums[1]) - bd.ppf(q)) > 0.5001 * 10 ** -dec + 2e-9 * R or ('*' in r_) != star: bad.append((i, L, U, m, s, q, r_, qn, bd.ppf(q)))
        if not L <= num(nums[1]) <= U: bad.append(('off', i, q, r_))
    if (title + '. Estimates, not norms.') not in t or ('* The normal model gives a score outside the scale.' in t) != any(r12(ST.norm.ppf(q, m, s), dec) < L or r12(ST.norm.ppf(q, m, s), dec) > U for q in QS): bad.append((i, t[-4:]))
check('A16 the page of percentiles for the five examples and 30 forms: the nine percentiles of each model are SciPy\'s ppf to the decimals shown; a red star marks every percentile '
      'of the normal curve that reads as a score off the scale (%d of them) and no other; every percentile of the beta curve is on the scale' % stars, not bad and stars > 30, bad[:2])
bad = []; dig = {}; halves = 0
for i, p in list(PRE.items()) + [(9, f + ('Your numbers',)) for f in forms]:
    L, U, m, s, c, title = p; R = U - L; a, b = ab(L, U, m, s); bd = beta(L, U, m, s)
    hh = run(([K(1), ('pick', i)] if i in PRE and i > 1 else [] if i == 1 else [K(2), ('form', [L, U, m, s, c])]) + [K(4)]); t = tx(last(hh, 'bdPgEnd')); A_, B2 = m - L, U - m; tt = A_ * B2 / s ** 2 - 1
    e, d, okd = mdig(L, U, m, s)
    # the three numbers as the page shows them, and their decimals
    ln3 = [next((z for z in t if z.startswith(w_)), ' = 0') for w_ in ('t = ', 'a = t ', 'b = t ')]; T, P, Q = (num(z.rsplit('= ', 1)[1]) for z in ln3); d_, e_, e2 = (len(z.rsplit('= ', 1)[1].partition('.')[2]) for z in ln3); dig[e_] = dig.get(e_, 0) + 1
    want = ['L = %s, U = %s. Range = %s.' % (fs(L), fs(U), fs(R)), 'The mean of %s is %s above the low end' % (fs(m), fs(A_)), 'and %s below the high end. SD = %s.' % (fs(B2), fs(s)),
            't = %s %s %s/%s^2 %s 1 = %s' % (fs(A_), TI, fs(B2), fs(s), MINUS, fx(tt, d_)), 'a = t %s %s/%s = %s' % (TI, fs(A_), fs(R), fx(P, e_)), 'b = t %s %s/%s = %s' % (TI, fs(B2), fs(R), fx(Q, e_)),
            'Use the displayed a and b to check the mean and SD.', 'Mean = L + (U %s L) a/(a + b) = %s' % (MINUS, fs(m)), 'SD = (U %s L) (ab/((a + b)^2 (a + b + 1)))^0.5 = %s' % (MINUS, fs(s)), 'For this mean and scale, the SD cannot exceed',
            '(%s %s %s)^0.5 = %s.' % (fs(A_), TI, fs(B2), fx(math.sqrt(A_ * B2), 2)), 'A beta curve requires an SD below the exact bound.', 'Both a and b exceed 1. The curve has one peak inside.' if a > 1 and b > 1 else 'If a or b is 1 or less, there is no single peak inside.',
            'Before rounding, t = a + b. Tap or press a key to return.']
    miss = [w_ for w_ in want if w_ not in t]
    # the student's arithmetic, with nothing but the numbers of the page: the t shown gives the a and b shown, and those give the mean and the SD shown
    bdp = ST.beta(P, Q, loc=L, scale=R) if P > 0 and Q > 0 else None
    stu = bdp is not None and r12(T * A_ / R, e_) == P and r12(T * B2 / R, e_) == Q and r12(float(bdp.mean()), 2) == m and r12(float(bdp.std()), 2) == s and (P > 1) == (a > 1) and (Q > 1) == (b > 1)
    near = abs(P - a) <= 0.5001 * 10 ** -e_ and abs(Q - b) <= 0.5001 * 10 ** -e_ and abs(T - tt) <= 0.5001 * 10 ** -d_ and e2 == e_
    # the fewest decimals: those of the rule in the calculator's rounding.  Where a number lies on a half (0.0175 to three decimals), a PC and the calculator round it to
    # different sides, and the page of a PC run may show one decimal more
    half_ = any(abs((v * 10 ** e) % 1 - 0.5) < 1e-6 for v in (a, b))
    few = (e_, d_) == (e, d) or (half_ and e <= e_ <= e + 1); halves += half_ and (e_, d_) != (e, d)
    if miss or not okd or not stu or not near or not few or abs(tt - (a + b)) > 1e-9 * (a + b) or s > math.sqrt(A_ * B2): bad.append((i, L, U, m, s, (e, d), (e_, d_), okd, stu, near, few, miss[:2], t[:8]))
check('A17 the page Math for the five examples and %d forms: t, a and b are shown with the fewest decimals with which the page\'s own arithmetic comes out (a and b with %s decimals); '
      'a student who uses the t shown gets the a and b shown, and SciPy\'s beta curve with the a and b shown has the mean and the SD that were entered, to their two decimals; '
      'a and b as shown are the rounding of the a and b that the program uses, and on the same side of 1; the largest SD named is ((m - L)(U - m))^0.5%s' % (len(forms), sorted(dig.items()), '; %d of them on a half, where a PC run shows one decimal more than the calculator\'s rounding asks for' % halves if halves else ''), not bad and len(dig) > 3, bad[:1])
bad = []; ncf = [rand_nc(rng) for _ in range(40)] + [(40, 26, 7.5, 32), (2, 1, 0.8, 1), (100, 50, 5.25, 0), (100, 99, 9.5, 100), (40, 26, 7.5, 0)]
for n, m, s, k in ncf:
    hh = run(M(2) + [K(1), ('form', [n, m, s, k])]); pg = last(hh, 'bdNcDraw')
    if boxes(hh): bad.append(('refused', n, m, s, k, boxes(hh))); continue
    a, b = nc_ab(n, m, s); bb, bi = ST.betabinom(n, a, b), ST.binom(n, m / n); ks = np.arange(n + 1); top = max(bb.pmf(ks).max(), bi.pmf(ks).max()); w = 300 / (n + 1)
    up = lambda d_: 1 if k == 0 else clamp(float(d_.sf(k - 1)))
    lo = lambda d_: 0 if k == 0 else clamp(float(d_.cdf(k - 1)))
    want = {2: ['Number right on %s questions. Mean %s, SD %s' % (fx(n, 0), fs(m), fs(s))], 130: ['P(X %s %d)' % (GE, k), 'P(X < %d)' % k, 'SD'], 143: ['Binomial'] + pr2(up(bi), lo(bi)) + [fx(bi.std(), 2)],
            156: ['Beta-binomial'] + pr2(up(bb), lo(bb)) + [fx(bb.std(), 2)], 171: ['The binomial model uses p = %s for every student.' % next(fx(m / n, d_) for d_ in range(5) if d_ == 4 or r12(m / n, d_) == r12(m / n, 4))],
            184: ['Beta-binomial lets p vary by student as Beta(%s, %s).' % (sh(a), sh(b))]}
    d = [(y, row(pg, y), t) for y, t in want.items() if row(pg, y) != t]
    bars = {int(a_[0]): (112 - int(a_[1]), int(a_[5])) for a_ in [s_.args for s_ in pg.shapes if s_.cmd == 'RECT_P']}
    wb = {10 + int(r12(j * w, 0)): (int(r12(92 * bb.pmf(j) / top, 0)), MAG if j >= k else LMAG) for j in range(n + 1) if int(r12(92 * bb.pmf(j) / top, 0)) >= 1}
    eb = sum(1 for x_ in set(bars) | set(wb) if bars.get(x_) != wb.get(x_)); pl = [(int(a_[1]), int(a_[3])) for a_ in lines(pg, BLUE)]; wp = [112 - int(r12(92 * bi.pmf(j) / top, 0)) for j in range(n + 1)]
    ep = sum(1 for j in range(n) if pl[j] != (wp[j], wp[j + 1])) if len(pl) == n else 99
    if d or eb > 2 or ep > 2 or abs(bb.std() - s) > 1e-6: bad.append((n, m, s, k, d[:2], eb, ep))
check('A18 the page of number-correct scores for %d tests typed into its form (2 to 100 questions, the smallest SD to the largest, cutoffs from 0 to n): P(X >= k), P(X < k) and '
      'the two SDs are SciPy\'s binomial and beta-binomial; the beta-binomial\'s SD is the SD that was entered; the bars and the blue line are the two sets of terms on one scale, '
      'and the bars are filled from the cutoff up' % len(ncf), not bad, bad[:2])
bad = []; zf = [rand_z(rng) for _ in range(40)] + [(100, 15, 40, 160), (100, 15, 70, 130), (100, 15, 85, 130), (100, 15, 32.5, 40), (100, 15, 160, 167.5), (0, 0.1, -0.45, 0.45), (-9999, 999, -9999, -9000)]
for j, (m, s, F, C) in enumerate(zf):
    v = j % 3 + 1; hh = run(M(3) + [K(2), ('form', [m, s, F, C])] + [K(1)] * (v - 1)); pg = last(hh, 'bdZDraw')
    if boxes(hh): bad.append(('refused', m, s, F, C, boxes(hh))); continue
    w = zref(m, s, F, C); f, g = (F - m) / s, (C - m) / s
    want = {2: ['Normal model with mean %s and SD %s' % (fs(m), fs(s))], 115: [fs(m - 3 * s), fs(m), fs(m + 3 * s)], 141: ['No limits', fx(m, 2), fx(s, 2), 'Keep the score'],
            154: ['Censored', fx(w[3], 2), fx(w[4], 2), 'Use that limit'], 167: ['Truncated', fx(w[5], 2), fx(w[6], 2), 'Omit the score'],
            181: ['The model puts %s below the floor of %s.' % (pc(w[0]), fs(F))], 194: ['The model puts %s above the ceiling of %s.' % (pc(w[1]), fs(C))], 207: ["A test's score limits do not define the limits of ability."]}
    d = [(y, row(pg, y), t) for y, t in want.items() if row(pg, y) != t]
    cols = {y: [int(t.color) for t in sorted((t for t in pg.texts if t.y == y), key=lambda t: t.x)] for y in (141, 154, 167)}
    if any(set(cols[y]) != ({BLUE} if y == (141, 154, 167)[v - 1] else {0x5A5A5A}) for y in cols): d.append(('colours', v, cols))
    # the picture: 4.5 SDs each way; the model's curve, the two limits, and what the view adds
    k = 92 / max(ST.norm.pdf(0), (ST.norm.pdf(max(f, min(g, 0))) / w[2]) if v == 3 else 0); xf, xg = int(r12(160 + f * 100 / 3, 0)), int(r12(160 + g * 100 / 3, 0))
    base = [s_.args for s_ in pg.shapes if s_.cmd == 'LINE_P' and len(s_.args) == 5]; cur = [(int(a_[0]), int(a_[1]), int(a_[2]), int(a_[3]), int(a_[4])) for a_ in base if int(a_[4]) in (BLUE, LGRY) and a_[2] == a_[0] + 1 and 10 <= a_[0] <= 309]
    lat = cur[:300]; wy = [112 - int(r12(k * ST.norm.pdf((x_ - 160) * 0.03), 0)) for x_ in range(10, 311)]
    wc = [LGRY if v == 3 or (v == 2 and (x_ <= xf or x_ > xg)) else BLUE for x_ in range(11, 311)]
    if len(lat) != 300 or sum(1 for q, a_, b_, c_ in zip(lat, wy, wy[1:], wc) if (q[1], q[3]) != (a_, b_) or q[4] != c_) > 2: d.append(('curve', len(lat)))
    if sorted((int(a_[0]), int(a_[2])) for a_ in lines(pg, GRN) if a_[1] == 17 and a_[3] == 112) != sorted([(xf, xf), (xg, xg)]): d.append(('limits', xf, xg))
    rects = [(int(a_[0]), int(a_[1]), int(a_[2]), int(a_[3])) for a_ in [s_.args for s_ in pg.shapes if s_.cmd == 'RECT_P' and int(s_.args[-1]) == ORNG]]
    if v == 2:
        for x_, p_ in ((xf, w[0]), (xg, w[1])):
            area = k * p_ * 100 / 3; wd = max(7, math.ceil(area / 92)); ht = int(r12(area / wd, 0)); lf = x_ - wd // 2
            if (ht >= 1) != ((lf, 112 - ht, lf + wd - 1, 111) in rects) or ht > 92: d.append(('bar', x_, p_, area, wd, ht, rects))
    elif rects: d.append(('bars in view', v))
    if v == 3:
        # it rises from the axis at the floor, runs to the ceiling and drops to the axis again
        tr = cur[300:]; wt = [112 - int(r12(k * ST.norm.pdf(max(f, min(g, (x_ - 160) * 0.03))) / w[2], 0)) for x_ in range(xf, xg + 1)]; up_ = [(int(a_[1]), int(a_[3])) for a_ in base if int(a_[4]) == BLUE and a_[0] == a_[2] and int(a_[0]) in (xf, xg)]
        if len(tr) != xg - xf or sum(1 for q, a_, b_ in zip(tr, wt, wt[1:]) if (q[1], q[3]) != (a_, b_)) > 2 or min(wt) < 112 - 92 or len(up_) != 2 or abs(up_[0][1] - wt[0]) > 1 or up_[0][0] != 112 or abs(up_[1][0] - wt[-1]) > 1 or up_[1][1] != 112:
            d.append(('truncated curve', len(tr), xg - xf, up_, wt[0], wt[-1]))
    if d: bad.append((m, s, F, C, v, d[:2]))
check('A19 the page of floor and ceiling for %d models typed into its form, in its three views: the two proportions, the censored and the truncated mean and SD are those of '
      'A10; the curve is the normal density; the orange bars of the censored view have the area of the people piled up at each limit, on the curve\'s scale; the truncated curve is '
      'the density divided by the proportion between the limits, and the tallest thing is 92 pixels' % len(zf), not bad, bad[:2])
bad = []; nfit = 0
for j, (L, U, v, w) in enumerate(ds[:60] + [(0, 20, qz, [])]):
    x = np.repeat(v, w) if w else np.array(v, float)
    if r12(x.std(ddof=1), 2) < 0.01 or len(v) > 100: continue
    quiz = v is qz; a, b = mu_lim(L, U); m0 = min(b, max(a, (L + U) / 2)); which = 1 + j % 2
    ev = ([K(2), ('form', [L, U, m0, sd_lim(L, U, m0)[0], L])] if not quiz else []) + M(4) + ([K(1), ('pick', which + 1)] if not quiz else [])
    app = {('D1', 'C1')[which - 1]: v, ('D2', 'C2')[which - 1]: w} if not quiz else None
    hh = run(ev, app=app); pg = last(hh, 'bdDDraw'); r_ = dref(L, U, v, w); nd = ST.norm(r_[1], r_[2]); nfit += r_[3]
    if boxes(hh): bad.append(('refused', L, U, v[:5], w[:5], boxes(hh))); continue
    name = 'a made-up quiz' if quiz else ('your lists %s and %s' if w else 'your list %s') % ((('D1', 'D2'), ('C1', 'C2'))[which - 1] if w else ('D1', 'C1')[which - 1])
    want = {2: ['Scores: %s, n = %s' % (name, fx(r_[0], 0))], 115: [fs(L), fs(U)], 128: ['Mean %s, SD %s. Scale %s to %s' % (fx(r_[1], 2), fx(r_[2], 2), fs(L), fs(U))],
            154: ['Normal curve', fx(r_[6], 3), pr(clamp(nd.cdf(L) + nd.sf(U)))], 167: ['Beta curve, a = %s, b = %s' % (sh(r_[4]), sh(r_[5])), fx(r_[7], 3), '0'] if r_[3] else ["This mean or SD falls outside the lab's beta fit limits."]}
    d = [(y, row(pg, y), t) for y, t in want.items() if row(pg, y) != t]
    # the black steps: the scores' own CDF
    ux = sorted(set(float(t) for t in v)); ec = [float((x <= t).mean()) for t in ux]; st = [(int(a_[0]), int(a_[1]), int(a_[2]), int(a_[3])) for a_ in lines(pg, BLK, 'G3')][1:]
    pts = [(10, 112)] + [(int(r12(60 + 200 * (t - L) / (U - L), 0)), 112 - int(r12(94 * e_, 0))) for t, e_ in zip(ux, ec)]; ws = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): ws += [(x0, y0, x1, y0), (x1, y0, x1, y1)]
    ws.append((pts[-1][0], pts[-1][1], 310, pts[-1][1]))
    if st != ws: d.append(('steps', st[:3], ws[:3]))
    if d: bad.append((L, U, v[:5], w[:5], d[:2]))
check('A20 the page of your own scores for the quiz and for %d sets of scores put into D1 and D2 or C1 and C2: n, the mean, the SD, a, b, the two largest gaps and the proportion '
      'off the scale are those of A11 and of SciPy; the black steps are the scores\' own CDF, score for score; the lists\' names are said' % (len(ds[:60])), not bad and nfit > 30, bad[:2])

# ================================================================ B. behaviour
print('=== B. behaviour')
NOTE0 = 'Model estimates, not norms. Arrows move the cutoff.'; ENDNOTE = 'The cutoff has reached one end of the scale.'; GRE = PRE[1]
def cut(pg): return num(re.fullmatch(r'P\(X . (.*)\)', row(pg, 130)[0]).group(1))
def mains(h): return pages(h, 'bdDraw')
def funcs(h): return [p.func for p in h.pages]
def nst(h): return tuple(G(h, k) for k in ('bdNI', 'bdNM', 'bdNS', 'bdNK'))
def zst(h): return tuple(G(h, k) for k in ('bdZM', 'bdZS', 'bdZF', 'bdZC', 'bdZV'))
def titles(h): return [tx(p)[0] for p in pages(h, 'bdPgEnd')]
def mid(L, U): return r12((L + U) / 2, 2)


h = run(); w = pages(h, 'bdWelcome')[0]
ht = Harness(PROG, idle_key=ESC, home_minus=True, seed=3); ht.tap(160, 60); ht.res = ht.execute('BetaDistLab()'); note(ht); RUNS[0] += 1; RETS.append(ht.res)
check('B1 the opening page names the program and its version and says how to begin; a key or a tap opens the main page with the GRE verbal scores, and the tap that opens it '
      'does not move the cutoff; Esc there ends the run', funcs(h) == ['bdWelcome', 'bdDraw'] == funcs(ht) and {'BetaDistLab', 'beta ver02', 'Tap or press any key to begin'} <= set(tx(w))
      and cut(ht.pages[1]) == 700 and state(h) == GRE == state(ht) and h.res == ht.res, (funcs(h), funcs(ht), state(ht)))
h = run([RIGHT, LEFT, LEFT, UP, DOWN, DOWN, UP, UP, UP, UP, UP, LEFT]); cs = [cut(p) for p in mains(h)]; nt = [row(p, 199)[0] for p in mains(h)]
h2 = run([K(2), ('form', [200, 800, 492, 127, 200]), LEFT, DOWN, RIGHT]); c2 = [cut(p) for p in mains(h2)]; n2 = [row(p, 199)[0] for p in mains(h2)]
check('B2 the arrows: Right and Left move the cutoff one step (10 on the GRE scale), Up and Down five; at an end of the scale the cutoff stays and a note says so for one page',
      cs == [700, 710, 700, 690, 740, 690, 640, 690, 740, 790, 800, 800, 790] and nt == [NOTE0] * 11 + [ENDNOTE, NOTE0] and c2 == [700, 200, 200, 200, 210] and n2 == [NOTE0, NOTE0, ENDNOTE, ENDNOTE, NOTE0], (cs, nt, c2, n2))
sn = [cut(mains(run([K(2), ('form', [200, 800, 492, 127, 703]), k_]))[-1]) for k_ in (RIGHT, LEFT, UP, DOWN)]
check('B3 a cutoff typed between two steps (703) goes to the next step in the arrow\'s direction: %s' % sn, sn == [710, 700, 750, 660], sn)


def step_of(R): return next(m_ * 10.0 ** e_ for e_ in range(-4, 7) for m_ in (1, 2, 5) if m_ * 10.0 ** e_ >= R / 60 - 1e-12)


hs = fresh(); RS = [1, 1.2, 3, 6, 7, 12, 20, 30, 60, 100, 120, 300, 600, 601, 1200, 3000, 6000, 60000, 120000, 199998] + [r12(10 ** rng.uniform(0, 5.3), 2) for _ in range(300)]
bad = [(R, hs.execute('bdStepOf(%r)' % float(R)), step_of(R)) for R in RS if abs(hs.execute('bdStepOf(%r)' % float(R)) - step_of(R)) > 1e-9 * step_of(R)]
check('B4 the step of the arrows is the smallest of 1, 2 or 5 times a power of ten that is at least a 60th of the range (%d ranges from 1 to 199,998: 0.02 for a range of 1, 10 for '
      '600, 5,000 for 199,998)' % len(RS), not bad and step_of(1) == 0.02 and step_of(600) == 10 and step_of(199998) == 5000, bad[:3])
bad = []
for L, U in [(0, 1), (0, 7), (200, 800), (0, 60000), (-99999, 99999), (0.5, 3.75), (0, 20), (400, 1600), (40, 160), (-3.3, 8.45)]:
    st = step_of(U - L); n = math.ceil(round((U - L) / st, 6)); m = mid(L, U)
    hh = run([K(2), ('form', [L, U, m, sd_lim(L, U, m)[0], L])] + [RIGHT] * (n + 1) + [LEFT] * 2); got = [cut(p) for p in mains(hh)][1:]
    want = [r12(min(U, L + i * st), 6) for i in range(n + 1)] + [U]; want += [r12(L + st * (math.ceil(round((U - L) / st, 6)) - 1), 6)]; want += [r12(want[-1] - st, 6)]
    if boxes(hh) or [r12(g_, 2) for g_ in got] != [r12(w_, 2) for w_ in want] or row(mains(hh)[n + 2], 199) != [ENDNOTE]: bad.append((L, U, st, got[-4:], want[-4:], boxes(hh)))
check('B5 the arrows walk from the lowest score to the highest in whole steps on ten scales, a range of 1 to a range of 199,998; the last step ends at the highest score, a note '
      'comes at the next press, and Left goes back to the last whole step', not bad, bad[:2])
h = run([('tap', 160, 60), ('tap', 163, 100), ('tap', 10, 20), ('tap', 310, 128), ('tap', 160, 10), ('tap', 160, 150), ('tap', 5, 60), ('tap', 315, 60), ('tap', 26, 217)]); cs = [cut(p) for p in mains(h)]
check('B6 a tap in the picture puts the cutoff at the nearest step under the finger (500, 510, and the two ends of the scale); a tap on the title, on the table, beside the '
      'picture or just above the soft keys changes nothing', cs == [700, 500, 510, 200, 800, 800, 800, 800, 800, 800] and not h.chooses and not h.inputs, cs)
bad = []
for i in range(0, 7):
    hh = run([K(3), K(1), ('pick', i)]); wnt = PRE[i] if 1 <= i <= 5 else GRE
    if state(hh) != wnt or G(hh, 'bdVw') != 2 or len(hh.chooses) != 1 or hh.chooses[0].items != ['GRE verbal, 1975-76', 'GRE quantitative, 1975-76', 'GRE combined, assumed r = 0.55', 'IQ example, 40 to 160', 'Made-up quiz, 0 to 20', 'Your own numbers'] \
       or len(hh.inputs) != (i == 6) or (1 <= i <= 5 and row(mains(hh)[-1], 2) != ['%s: mean %s, SD %s' % (wnt[5], fs(wnt[2]), fs(wnt[3]))]): bad.append((i, state(hh), row(mains(hh)[-1], 2)))
hh = run([K(1), ('pick', 6), ('form', [0, 50, 20, 5, 30])])
check('B7 Preset: each of the five examples is taken with its own cutoff and the view stays as it was; Esc in the list changes nothing; "Your own numbers" opens the form, '
      'and its numbers are taken', not bad and state(hh) == (0, 50, 20, 5, 30, 'Your numbers'), bad[:2])


def kind(t): return re.sub(r'[\d,.%s]+' % MINUS, '#', t)[:34]                                     # which rule a refusal names, its numbers left out


def want_set(L, U, m, s, c):
    L, U, m, s, c = (r12(v, 2) for v in (L, U, m, s, c))
    if L < -99999 or U > 99999 or round(U - L, 6) < 1: return 'Use scores from %s99,999 to 99,999. The highest must be at least 1 above the lowest. Nothing was changed.' % MINUS
    a, b = mu_lim(L, U)
    if m < a or m > b: return 'Enter a mean from %s to %s, at least 1%% of the range from each end. Nothing was changed.' % (fs(a), fs(b))
    a, b = sd_lim(L, U, m)
    if s < a or s > b: return 'For this mean and scale, the lab accepts an SD from %s to %s. Nothing was changed.' % (fs(a), fs(b))
    if c < L or c > U: return 'Enter a cutoff from %s to %s. Nothing was changed.' % (fs(L), fs(U))
    return None


REF = [[-100000, 800, 492, 127, 700], [200, 100000, 492, 127, 700], [200, 200.99, 200.5, 0.1, 200.5], [800, 200, 492, 127, 700], [200, 800, 205.99, 127, 700], [200, 800, 794.01, 127, 700],
       [200, 800, 492, 5.99, 700], [200, 800, 492, 298.41, 700], [200, 800, 492, 0, 700], [200, 800, 492, -127, 700], [200, 800, 492, 127, 199.99], [200, 800, 492, 127, 800.01]]
bad = []; kinds = set()
for f in REF:
    hh = run([K(2), ('form', f), RIGHT]); wnt = want_set(*f); kinds.add(kind(wnt) if wnt else None)
    if boxes(hh) != [wnt] or state(hh)[:4] != GRE[:4] or cut(mains(hh)[-1]) != 710 or tx(mains(hh)[1]) != tx(mains(hh)[0]): bad.append((f, boxes(hh), wnt))
hc = run([K(2), ('form', CANCEL), RIGHT]); hr = run([K(2), ('form', [0.004, 100.006, 50.557, 10.004, 49.996])]); hk = run([K(2), ('form', [200, 800, 492, 127, 650])]); hj = run([K(1), ('pick', 4), K(2), ('form', [40, 160, 100, 15.5, 130])])
check('B8 Set: Cancel changes nothing; 12 forms that cannot be are refused with the reason and the range (the scale, the mean, the SD, the cutoff), and the page stays as it '
      'was; numbers are kept to two decimals; a new cutoff alone keeps the example\'s name, and any other change makes it "Your numbers"',
      not bad and len(kinds) == 4 and not boxes(hc) and state(hc)[:5] == (200, 800, 492, 127, 710) and state(hr) == (0, 100.01, 50.56, 10, 50, 'Your numbers') and state(hk) == (200, 800, 492, 127, 650, GRE[5])
      and state(hj) == (40, 160, 100, 15.5, 130, 'Your numbers') and hc.inputs[0].title == 'Score Scale and Cutoff' and hc.inputs[0].labels == ['Lowest score:', 'Highest score:', 'Mean:', 'SD:', 'Cutoff:'], (bad[:2], kinds, state(hr)))
hd = fresh(); bad = []; nref = ntak = 0
for i in range(400):
    L, U, m, s, c = rand_scale(rng); f = [L, U, m, s, c]; j = rng.randrange(8)
    if j == 0: f[0] = rng.choice([-99999.01, -1e6, U - 0.99, U, U + 5])
    if j == 1: f[1] = rng.choice([99999.01, 1e6, L + 0.99, L - 3])
    if j == 2: f[2] = rng.choice([mu_lim(L, U)[0] - 0.01, mu_lim(L, U)[1] + 0.01, L, U, L - 1, U + 1])
    if j == 3: f[3] = rng.choice([sd_lim(L, U, m)[0] - 0.01, sd_lim(L, U, m)[1] + 0.01, 0, -1, U - L])
    if j == 4: f[4] = rng.choice([L - 0.01, U + 0.01, L - 1000, U + 1000])
    if j == 5: f[2], f[3] = rng.choice(mu_lim(L, U)), rng.choice([0, 1]); f[3] = sd_lim(L, U, f[2])[f[3]]; f[4] = rng.choice([L, U])
    before = state(hd); nb = len(hd.msgboxes); hd.answer([float(v) for v in f]); r_ = hd.execute('bdSet()'); wnt = want_set(*f); after = state(hd)
    if wnt is None:
        ntak += 1; f2 = tuple(r12(v, 2) for v in f)
        if r_ != 1 or len(hd.msgboxes) != nb or after[:5] != f2 or after[5] != ('Your numbers' if f2[:4] != before[:4] else before[5]): bad.append((f, r_, after))
    else:
        nref += 1
        if r_ != 0 or len(hd.msgboxes) != nb + 1 or hd.msgboxes[-1].text != wnt or after != before: bad.append((f, r_, hd.msgboxes[-1].text if hd.msgboxes else '', wnt))
ALLM.extend(m_.text for m_ in hd.msgboxes)
check('B9 the form against the rules written out here, 400 random forms (%d taken, %d refused): a refused form names the first rule it breaks, with that rule\'s range, and '
      'changes nothing; the ends of every range are taken' % (ntak, nref), not bad and ntak > 100 and nref > 100, bad[:2])
h = run([K(3)]); h2 = run([K(3), K(3)]); h3 = run([K(4), ENTER, RIGHT]); h4 = run([K(5), ESC, RIGHT]); h5 = run([ENTER, ('pick', 0), RIGHT]); h6 = run([K(6), ('pick', 7)]); h7 = run([('tap', 53, 228)]); h8 = run([('tap', 54, 228)]); h9 = run([('tap', 319, 239)])
MAINM = ('Preset', 'Set', 'CDF', 'Math', 'Help', 'Menu')
check('B10 the soft keys of the main page: CDF and Curve switch the view and the key\'s name; Math and Help open their pages and come back; Menu, and Enter, open the menu; Esc in '
      'the menu comes back and Quit ends the run with the same line as Esc; the six slots are 53 pixels wide to the pixel',
      menus(h)[-1] == MAINM[:2] + ('Curve',) + MAINM[3:] and G(h, 'bdVw') == 2 and menus(h2)[-1] == MAINM and G(h2, 'bdVw') == 1 and funcs(h3) == ['bdWelcome', 'bdDraw', 'bdPgEnd', 'bdDraw', 'bdDraw'] and titles(h3) == ['Fitting the Beta Curve']
      and cut(mains(h3)[-1]) == 710 and titles(h4)[0].startswith('BetaDistLab help 1/11') and cut(mains(h4)[-1]) == 710 and h5.chooses[0].items == ['Percentiles', 'Number-correct scores', 'Floor and ceiling', 'Your own scores', 'Math step by step', 'Help', 'Quit']
      and cut(mains(h5)[-1]) == 710 and funcs(h6) == ['bdWelcome', 'bdDraw'] and h6.res == run().res and len(h7.chooses) == 1 and not h7.inputs and len(h8.inputs) == 1 and not h8.chooses and len(h9.chooses) == 1 and h9.chooses[0].items[-1] == 'Quit',
      (menus(h)[-1], funcs(h3), titles(h4)[:1], funcs(h6)))
want_pg = {1: ['bdPgEnd'], 2: ['bdNcDraw'], 3: ['bdZDraw'], 4: ['bdDDraw'], 5: ['bdPgEnd'], 6: ['bdPgEnd']}; got = {i: funcs(run(M(i) + [ESC, RIGHT]))[2:] for i in range(1, 7)}
ttl = {i: (titles(run(M(i) + [ESC, RIGHT])) or [''])[0] for i in (1, 5, 6)}
check('B11 the menu: each of its six pages opens, and Esc there comes back to the main page, where the arrows work again', all(got[i] == want_pg[i] + ['bdDraw', 'bdDraw'] for i in got)
      and ttl[1] == 'Estimated Scores by Percentile' and ttl[5] == 'Fitting the Beta Curve' and ttl[6].startswith('BetaDistLab help 1/11'), (got, ttl))
h = run([K(5)] + [ENTER] * 5 + [('tap', 160, 120)] * 6 + [RIGHT]); ttl = titles(h); ft = [tx(p)[-1] for p in pages(h, 'bdPgEnd')]
okh = [t_.split(':')[0] for t_ in ttl] == ['BetaDistLab help %d/11' % i for i in range(1, 12)] and ft == ['%d/11   Tap or press a key to continue. Esc goes back.' % i for i in range(1, 11)] + ['11/11   Tap or press a key to return.'] and cut(mains(h)[-1]) == 710
bad = [i for i in range(1, 12) if cut(mains(run([K(5)] + [ENTER] * (i - 1) + [ESC, RIGHT]))[-1]) != 710 or len(pages(run([K(5)] + [ENTER] * (i - 1) + [ESC, RIGHT]), 'bdPgEnd')) != i]
check('B12 Help: its 11 pages in order, by key or by tap, each with its number; after the last one, and after Esc on any page, the main page is back: %s' % [t_.split(': ')[1] for t_ in ttl], okh and not bad, (ttl, ft[:2], bad))
hp = {}
for i, f_, p_ in ((2, 'bdNcDraw', 7), (3, 'bdZDraw', 8), (4, 'bdDDraw', 9)):
    hh = run(M(i) + [K(5), ESC]); hp[i] = (titles(hh)[0].split(':')[0], funcs(hh)[2:], len(titles(run(M(i) + [K(5)] + [ENTER] * (12 - p_)))))
check('B13 Help on the three working pages opens at that page\'s own help page (7, 8 and 9 of 11), goes on to the last page, and comes back to the page it was called from',
      hp == {2: ('BetaDistLab help 7/11', ['bdNcDraw', 'bdPgEnd', 'bdNcDraw', 'bdDraw'], 5), 3: ('BetaDistLab help 8/11', ['bdZDraw', 'bdPgEnd', 'bdZDraw', 'bdDraw'], 4), 4: ('BetaDistLab help 9/11', ['bdDDraw', 'bdPgEnd', 'bdDDraw', 'bdDraw'], 3)}, hp)

# ---- number-correct scores
def ncut(pg): return int(re.fullmatch(r'P\(X . (\d+)\)', row(pg, 130)[0]).group(1))
h = run(M(2) + [RIGHT, LEFT, LEFT, UP, DOWN, 20, ('tap', 160, 60), ('tap', 310, 20), RIGHT, ('tap', 10, 128), LEFT, ('tap', 160, 140), K(3), K(4)]); pn = pages(h, 'bdNcDraw'); ks = [ncut(p) for p in pn]; nt = [row(p, 199)[0] for p in pn]
N0 = 'Made-up test. p is the probability of a correct answer.'
check('B14 number-correct scores: Right and Left move the cutoff by one right answer; a tap in the picture puts it on the bar under the finger; at 0 and at the last question a '
      'note says so; Up, Down, another key, a tap below the picture and the two empty soft keys change nothing',
      ks == [32, 33, 32, 31, 31, 31, 31, 20, 40, 40, 0, 0, 0, 0, 0] and nt == [N0] * 9 + ['The cutoff is already at the highest possible score.', N0, 'The cutoff is at 0 correct answers.'] + [N0] * 3 and menus(h)[2] == ('Set', 'Reset', '', '', 'Help', 'Back'), (ks, nt))


def want_nc(n, m, s, k):
    m, s = r12(m, 2), r12(s, 2)
    if n < 2 or n > 100 or n != int(n): return 'Enter a whole number of questions from 2 to 100. Nothing was changed.'
    if m < n / 100 or m > 99 * n / 100: return 'Enter a mean from %s to %s correct answers, 1%% to 99%% of the questions. Nothing was changed.' % (fs(n / 100), fs(99 * n / 100))
    lo, hi = nc_lim(n, m)
    if s < lo or s > hi: return 'Enter an SD from %s to %s. The beta-binomial needs more spread than the binomial (SD %s). Nothing was changed.' % (fs(lo), fs(hi), fx(math.sqrt(m * (1 - m / n)), 2))
    if k < 0 or k > n or k != int(k): return 'Enter a whole number of correct answers from 0 to %s. Nothing was changed.' % fx(n, 0)
    return None


NREF = [[1, 0.5, 0.6, 1], [101, 50, 10, 50], [40.5, 26, 7.5, 32], [40, 0.39, 7.5, 32], [40, 39.61, 1, 32], [40, 26, 3.01, 32], [40, 26, 19.5, 32], [40, 26, 7.5, -1], [40, 26, 7.5, 41], [40, 26, 7.5, 31.5]]
bad = []; kinds = set()
for f in NREF:
    hh = run(M(2) + [K(1), ('form', f), RIGHT]); wnt = want_nc(*f); kinds.add(kind(wnt))
    if boxes(hh) != [wnt] or nst(hh) != (40, 26, 7.5, 33): bad.append((f, boxes(hh), wnt, nst(hh)))
hc = run(M(2) + [K(1), ('form', CANCEL), RIGHT]); he = run(M(2) + [K(1), ('form', [20, 12.004, 4.996, 15]), K(2)]); hb = run(M(2) + [K(1), ('form', [20, 12.004, 4.996, 15]), K(6), RIGHT]); hx = run(M(2) + [K(1), ('form', [20, 12.004, 4.996, 15]), ESC, RIGHT, K(6), ('pick', 2)])
check('B15 its form: Cancel changes nothing; 10 forms that cannot be are refused with the reason and the range; numbers are kept to two decimals; Reset brings the made-up '
      'test back; Back and Esc go to the main page, and the test is still there when the page is opened again',
      not bad and len(kinds) == 4 and not boxes(hc) and nst(hc) == (40, 26, 7.5, 33) and nst(he) == (40, 26, 7.5, 32) and nst(hb) == (20, 12, 5, 15) and cut(mains(hb)[-1]) == 710 and cut(mains(hx)[-2]) == 710
      and tx(pages(hx, 'bdNcDraw')[-1])[0] == 'Number right on 20 questions. Mean 12, SD 5' and hc.inputs[0].title == 'Number-Correct Scores', (bad[:2], kinds, nst(he), nst(hb)))
hd = fresh(); bad = []; nref = ntak = 0
for i in range(400):
    n, m, s, k = rand_nc(rng); f = [n, m, s, k]; j = rng.randrange(8)
    if j == 0: f[0] = rng.choice([1, 0, -5, 101, 1000, n + 0.5])
    if j == 1: f[1] = rng.choice([r12(n / 100 - 0.01, 2), r12(99 * n / 100 + 0.01, 2), 0, n, -1])
    if j == 2: f[2] = rng.choice([nc_lim(n, m)[0] - 0.01, nc_lim(n, m)[1] + 0.01, 0, -1, n])
    if j == 3: f[3] = rng.choice([-1, n + 1, k + 0.5, 1000])
    if j == 4: f[2] = rng.choice(nc_lim(n, m)); f[3] = rng.choice([0, n])
    before = nst(hd); nb = len(hd.msgboxes); hd.answer([float(v) for v in f]); r_ = hd.execute('bdNcSet()'); wnt = want_nc(*f); after = nst(hd)
    if wnt is None:
        ntak += 1
        if r_ != 1 or len(hd.msgboxes) != nb or after != (f[0], r12(f[1], 2), r12(f[2], 2), f[3]): bad.append((f, r_, after))
    else:
        nref += 1
        if r_ != 0 or len(hd.msgboxes) != nb + 1 or hd.msgboxes[-1].text != wnt or after != before: bad.append((f, r_, hd.msgboxes[-1].text if hd.msgboxes else '', wnt))
ALLM.extend(m_.text for m_ in hd.msgboxes)
check('B16 that form against the rules written out here, 400 random forms (%d taken, %d refused): the first broken rule is named with its range, nothing changes, and the ends of '
      'every range are taken' % (ntak, nref), not bad and ntak > 100 and nref > 100, bad[:2])

# ---- floor and ceiling
def z_lim(M_, S_): return math.ceil(round(100 * (M_ - 4.5 * S_), 6)) / 100, math.floor(round(100 * (M_ + 4.5 * S_), 6)) / 100


def zmove(M_, S_, F, C, d):
    lo, hi = z_lim(M_, S_); f, c = max(lo, r12(F + d * S_ / 3, 2)), min(hi, r12(C - d * S_ / 3, 2))
    if d > 0 and c - f < S_ / 2 - 1e-6: return F, C, 'Keep the floor and ceiling at least half an SD apart.'
    if f == F and c == C: return F, C, 'Each limit can be at most 4.5 SDs from the mean.'
    return f, c, None


def want_z(M_, S_, F, C):
    M_, S_, F, C = (r12(v, 2) for v in (M_, S_, F, C))
    if M_ < -9999 or M_ > 9999: return 'Enter a mean from %s9,999 to 9,999. Nothing was changed.' % MINUS
    if S_ < 0.1 or S_ > 999: return 'Enter an SD from 0.1 to 999. Nothing was changed.'
    lo, hi = z_lim(M_, S_)
    if F < lo or C > hi: return 'Set both limits within 4.5 SDs of the mean, from %s to %s. Nothing was changed.' % (fs(lo), fs(hi))
    if C - F < S_ / 2 - 1e-6: return 'Set the ceiling at least half an SD (%s points) above the floor. Nothing was changed.' % fs(S_ / 2)
    return None


ZNOTE = "A test's score limits do not define the limits of ability."
def zl(p): return tuple(num(re.search(r'(?:floor|ceiling) of (.*)\.$', row(p, y)[0]).group(1)) for y in (181, 194))      # the two limits, as the page names them
h = run(M(3) + [K(1), K(1), K(1), K(3), K(4), K(4), K(4), K(4), RIGHT, 20, ('tap', 160, 60)]); pz = pages(h, 'bdZDraw'); lim = [zl(p) for p in pz]; nt = [row(p, 207)[0] for p in pz]
vw = [[y for y in (141, 154, 167) if int([t for t in p.texts if t.y == y][0].color) == BLUE] for p in pz]
check('B17 floor and ceiling: View goes through no limits, censored and truncated, and back; Narrow and Widen move each limit a third of an SD (40 and 160 to 45 and 155, and out '
      'to 32.5 and 167.5, 4.5 SDs from the mean, where a note says that this is the edge); the arrows, another key and a tap change nothing',
      lim == [(40, 160)] * 4 + [(45, 155), (40, 160), (35, 165), (32.5, 167.5)] + [(32.5, 167.5)] * 4 and nt == [ZNOTE] * 8 + ['Each limit can be at most 4.5 SDs from the mean.'] + [ZNOTE] * 3
      and vw == [[141], [154], [167]] + [[141]] * 9 and menus(h)[2] == ('View', 'Set', 'Narrow', 'Widen', 'Help', 'Back'), (lim, nt, vw))
h = run(M(3) + [K(3)] * 13 + [K(4)]); lim = [zl(p) for p in pages(h, 'bdZDraw')]; nt = [row(p, 207)[0] for p in pages(h, 'bdZDraw')]
check('B18 Narrow stops while the limits are still half an SD apart (95 and 105 for an SD of 15), with a note, and Widen opens them again', lim == [(40 + 5 * i, 160 - 5 * i) for i in range(12)] + [(95, 105)] * 2 + [(90, 110)]
      and nt == [ZNOTE] * 12 + ['Keep the floor and ceiling at least half an SD apart.'] * 2 + [ZNOTE], (lim[-4:], nt[-4:]))
hd = fresh(); bad = []; nn = {None: 0, 'half': 0, 'edge': 0}
for i in range(120):
    M_, S_, F, C = rand_z(rng); hd.answer([float(M_), float(S_), float(F), float(C)]); r_ = hd.execute('bdZSet()')
    if r_ != 1: bad.append(('refused', M_, S_, F, C, hd.msgboxes[-1].text)); continue
    for d in [rng.choice([1, -1]) for _ in range(12)] + [1] * 30 + [-1] * 30:
        st0 = zst(hd)[2:4]; setg(hd, 'bdNote', ''); r_ = hd.execute('bdZMove(%d)' % d); f, c, n_ = zmove(M_, S_, st0[0], st0[1], d); nn[None if n_ is None else 'half' if 'half' in n_ else 'edge'] += 1
        if zst(hd)[2:4] != (f, c) or G(hd, 'bdNote') != (n_ or '') or r_ != (n_ is None) or want_z(M_, S_, f, c) is not None: bad.append((M_, S_, st0, d, zst(hd)[2:4], (f, c), G(hd, 'bdNote'))); break
check('B19 Narrow and Widen against the rule written out here, on 120 models with any limits (%d moves, %d stopped at half an SD, %d at the edge): every pair of limits they '
      'leave is one that the form takes as it stands' % (nn[None], nn['half'], nn['edge']), not bad and min(nn.values()) > 50, bad[:2])
ZREF = [[-10000, 15, -10040, -9960], [10000, 15, 9960, 10040], [100, 0.09, 99.9, 100.1], [100, 1000, 0, 200], [100, 15, 32.49, 160], [100, 15, 40, 167.51], [100, 15, 100, 107.49], [100, 15, 160, 40], [100, 0, 40, 160], [100, -15, 40, 160]]
bad = []; kinds = set()
for f in ZREF:
    hh = run(M(3) + [K(2), ('form', f), K(3)]); wnt = want_z(*f); kinds.add(kind(wnt))
    if boxes(hh) != [wnt] or zst(hh) != (100, 15, 45, 155, 1): bad.append((f, boxes(hh), wnt, zst(hh)))
hc = run(M(3) + [K(2), ('form', CANCEL), K(3)]); hr = run(M(3) + [K(1), K(2), ('form', [50.004, 9.996, 30.004, 65.004]), K(6), RIGHT]); hx = run(M(3) + [K(2), ('form', [100, 15, 32.5, 40]), ESC, RIGHT, K(6), ('pick', 3)])
check('B20 its form: Cancel changes nothing; 10 forms that cannot be are refused with the reason and the range; numbers are kept to two decimals and the view stays; both limits '
      'may lie on one side of the mean; Back and Esc go to the main page', not bad and len(kinds) == 4 and not boxes(hc) and zst(hc) == (100, 15, 45, 155, 1) and zst(hr) == (50, 10, 30, 65, 2)
      and cut(mains(hr)[-1]) == 710 and zst(hx) == (100, 15, 32.5, 40, 1) and cut(mains(hx)[-2]) == 710 and hc.inputs[0].title == 'Normal Model and Score Limits', (bad[:2], kinds, zst(hr), zst(hx)))
hd = fresh(); bad = []; nref = ntak = 0
for i in range(400):
    M_, S_, F, C = rand_z(rng); f = [M_, S_, F, C]; j = rng.randrange(8)
    if j == 0: f[0] = rng.choice([-9999.01, 9999.01, 1e5, -1e5])
    if j == 1: f[1] = rng.choice([0.09, 0, -3, 999.01, 5000])
    if j == 2: f[2] = rng.choice([z_lim(M_, S_)[0] - 0.01, M_ - 5 * S_, -1e6])
    if j == 3: f[3] = rng.choice([z_lim(M_, S_)[1] + 0.01, M_ + 5 * S_, 1e6])
    if j == 4: f[3] = r12(f[2] + rng.choice([S_ / 2 - 0.011, 0, -1, S_ / 4]), 2)
    if j == 5: f[2], f[3] = z_lim(M_, S_)
    if j == 6: f[2] = z_lim(M_, S_)[0]; f[3] = r12(f[2] + S_ / 2 + 0.005, 2)
    before = zst(hd); nb = len(hd.msgboxes); hd.answer([float(v) for v in f]); r_ = hd.execute('bdZSet()'); wnt = want_z(*f); after = zst(hd)
    if wnt is None:
        ntak += 1
        if r_ != 1 or len(hd.msgboxes) != nb or after[:4] != tuple(r12(v, 2) for v in f): bad.append((f, r_, after))
    else:
        nref += 1
        if r_ != 0 or len(hd.msgboxes) != nb + 1 or hd.msgboxes[-1].text != wnt or after != before: bad.append((f, r_, hd.msgboxes[-1].text if hd.msgboxes else '', wnt))
ALLM.extend(m_.text for m_ in hd.msgboxes)
check('B21 that form against the rules written out here, 400 random forms (%d taken, %d refused): the first broken rule is named with its range, nothing changes, and the ends of '
      'every range are taken' % (ntak, nref), not bad and ntak > 100 and nref > 100, bad[:2])

# ---- your own scores
def want_read(V, W, Lo, Hi, A, B):
    if not isinstance(V, list): V = []
    if not isinstance(W, list): W = []
    if len(V) < 3 or len(V) > 100: return 'Use 3 to 100 scores in %s. You have %s entries. Counts in %s are optional. Nothing was changed.' % (A, fx(len(V), 0), B)
    if W and len(W) != len(V): return '%s has %s scores and %s has %s counts. Use one count per score or leave %s empty. Nothing was changed.' % (A, fx(len(V), 0), B, fx(len(W), 0), B)
    if any(isinstance(v, str) or v < Lo or v > Hi for v in V): return 'Enter numbers from %s to %s in %s. Use Set on the main screen to change the scale. Nothing was changed.' % (fs(Lo), fs(Hi), A)
    if any(isinstance(v, str) or v < 1 or v > 9999 or v != int(v) for v in W): return 'Enter whole numbers from 1 to 9,999 for counts in %s. Nothing was changed.' % B
    x = np.repeat(V, [int(v) for v in W]) if W else np.array(V, float)
    if r12(x.std(ddof=1), 2) < 0.01: return 'The SD rounds to 0.00. The scores need more spread to fit a curve. Nothing was changed.'
    return None


QUIZ1 = 'Scores: a made-up quiz, n = 30'
h = run(M(4) + [K(1), ('pick', 0), RIGHT, 20, ('tap', 160, 60), K(2), K(3), K(4), K(1), ('pick', 1)]); pd_ = pages(h, 'bdDDraw')
check('B22 your own scores: the page opens with the made-up quiz; Esc in its list, the arrows, another key, a tap and the three empty soft keys change nothing; the quiz can be '
      'chosen again', len(pd_) == 9 and all(tx(p) == tx(pd_[0]) for p in pd_) and row(pd_[0], 2) == [QUIZ1] and h.chooses[1].items == ['Made-up quiz for 30 students', 'D1 scores, D2 counts optional', 'C1 scores, C2 counts optional']
      and menus(h)[2] == ('Data', '', '', '', 'Help', 'Back'), (len(pd_), row(pd_[0], 2)))
V1 = [520, 610, 480, 700, 455, 530, 610, 390, 575, 640]; W1 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
RREF = [({}, 2), ({'D1': [500, 600]}, 2), ({'D1': [300 + i for i in range(101)]}, 2), ({'D1': V1, 'D2': W1[:9]}, 2), ({'D1': V1[:9] + [801]}, 2), ({'D1': V1[:9] + [199.99]}, 2), ({'D1': V1[:9] + ['x']}, 2), ({'D1': V1, 'D2': W1[:9] + [0]}, 2),
        ({'D1': V1, 'D2': W1[:9] + [2.5]}, 2), ({'D1': V1, 'D2': W1[:9] + [10000]}, 2), ({'D1': V1, 'D2': W1[:9] + ['x']}, 2), ({'D1': [500, 500, 500, 500]}, 2), ({'D1': [500, 500.001, 500.002]}, 2), ({'C1': V1[:2]}, 3),
        ({'C1': V1, 'C2': W1[:3]}, 3), ({'C1': [1, 2, 3]}, 3), ({'C1': V1, 'C2': [-1] * 10}, 3), ({'D1': 7.0}, 2)]
bad = []; kinds = set()
for app, pk in RREF:
    full = {k_: app.get(k_, []) for k_ in ('D1', 'D2', 'C1', 'C2')} if app else {}; A_, B2 = ('D1', 'D2') if pk == 2 else ('C1', 'C2')
    hh = Harness(PROG, idle_key=ESC, home_minus=True, seed=3); hh.max_screens = 6000
    for k_, v_ in full.items(): hh.globals_[k_] = v_ if not isinstance(v_, list) else [x if isinstance(x, str) else float(x) for x in v_]
    keep = {k_: (list(v_) if isinstance(v_, list) else v_) for k_, v_ in hh.globals_.items() if k_ in ('D1', 'D2', 'C1', 'C2')}
    hh = run(M(4) + [K(1), ('pick', pk)], h=hh); wnt = want_read(full.get(A_, []), full.get(B2, []), 200, 800, A_, B2); kinds.add(re.sub('[DC][12]', '', wnt)[:18])
    if boxes(hh) != [wnt] or row(pages(hh, 'bdDDraw')[-1], 2) != [QUIZ1] or tx(pages(hh, 'bdDDraw')[-1]) != tx(pages(hh, 'bdDDraw')[0]) or any(hh.globals_.get(k_) != v_ for k_, v_ in keep.items()): bad.append((app, boxes(hh), wnt))
check('B23 its lists: 18 sets that cannot be used are refused with the reason (no list or one that was never filled, under 3 or over 100 scores, counts of another length, a '
      'score off the scale or not a number, a count that is not a whole number from 1 to 9,999, scores with no spread); the page and the student\'s lists stay as they were',
      not bad and len(kinds) == 5, (bad[:2], kinds))
bad = []
for which, pk in ((('D1', 'D2'), 2), (('C1', 'C2'), 3)):
    for V, W in ((V1, W1), (V1, []), ([200, 800, 500], [9999, 9999, 1]), ([200 + 6 * i for i in range(100)], [])):
        app = {'D1': [1.5, 'keep'], 'D2': [2.5], 'C1': [3.5], 'C2': [4.5, 5.5]}; app[which[0]] = V; app[which[1]] = W
        hh = Harness(PROG, idle_key=ESC, home_minus=True, seed=3); hh.max_screens = 6000
        for k_, v_ in app.items(): hh.globals_[k_] = [x if isinstance(x, str) else float(x) for x in v_]
        hh = run(M(4) + [K(1), ('pick', pk), K(6), K(2), ('form', [0, 100, 50, 10, 50])] + M(4), h=hh); p1, p2 = pages(hh, 'bdDDraw')[1], pages(hh, 'bdDDraw')[-1]; r_ = dref(200, 800, V, W)
        nm = ('your lists %s and %s' % which) if W else 'your list %s' % which[0]
        if boxes(hh) or row(p1, 2) != ['Scores: %s, n = %s' % (nm, fx(r_[0], 0))] or row(p1, 128) != ['Mean %s, SD %s. Scale 200 to 800' % (fx(r_[1], 2), fx(r_[2], 2))] or tx(p2) != tx(p1) \
           or any(hh.globals_[k_] != [x if isinstance(x, str) else float(x) for x in v_] for k_, v_ in app.items()) or any(G(hh, k_) != [] for k_ in ('bdDV', 'bdDW', 'bdDX', 'bdDE')):
            bad.append((which, V[:4], W[:4], boxes(hh), row(p1, 2), row(p1, 128)))
check('B24 its lists: scores with counts and without, in D1 and D2 and in C1 and C2, 3 scores and 100, counts up to 9,999, are read and worked out; all four lists of the student '
      'hold afterwards what they held before; the page keeps its scores and the scale they were read on when the main page gets another scale; the program\'s own copies are '
      'emptied at the end', not bad, bad[:2])
hd = fresh(); bad = []; nref = ntak = 0
for i in range(300):
    L, U, V, W = rand_data(rng)[:4] if i % 3 else (0, 20, [rng.choice([5, 5, 5, 6]) for _ in range(rng.randint(1, 6))], [])
    V, W = list(V), list(W); j = rng.randrange(9)
    if j == 0: V = V[:rng.choice([0, 1, 2])]; W = W[:len(V)]
    if j == 1: V = [mid(L, U)] * rng.choice([101, 150]); W = []
    if j == 2 and len(V) > 1: W = [1] * (len(V) + rng.choice([-1, 1, 5]))
    if j == 3: V[rng.randrange(len(V))] = rng.choice([L - 0.01, U + 0.01, 'a', U + 1e6])
    if j == 4: W = [1] * len(V); W[rng.randrange(len(V))] = rng.choice([0, -2, 1.5, 10000, 'a'])
    if j == 5: V = [mid(L, U)] * rng.randint(3, 9); W = []
    which = 1 + i % 2; A_, B2 = ('D1', 'D2') if which == 1 else ('C1', 'C2'); a, b = mu_lim(L, U); m0 = min(b, max(a, mid(L, U)))
    hd.answer([float(L), float(U), float(m0), float(sd_lim(L, U, m0)[0]), float(L)]); assert hd.execute('bdSet()') == 1
    hd.globals_[A_] = [x if isinstance(x, str) else float(x) for x in V]; hd.globals_[B2] = [x if isinstance(x, str) else float(x) for x in W]
    before = (G(hd, 'bdDN'), list(G(hd, 'bdDV'))); nb = len(hd.msgboxes); r_ = hd.execute('bdRead(%d)' % which); wnt = want_read(V, W, L, U, A_, B2)
    if wnt is None:
        ntak += 1
        if r_ != 1 or len(hd.msgboxes) != nb or G(hd, 'bdDV') != [float(x) for x in V] or (G(hd, 'bdDL'), G(hd, 'bdDU')) != (L, U): bad.append((L, U, V[:5], W[:5], r_))
    else:
        nref += 1
        if r_ != 0 or len(hd.msgboxes) != nb + 1 or hd.msgboxes[-1].text != wnt or (G(hd, 'bdDN'), list(G(hd, 'bdDV'))) != before: bad.append((L, U, V[:5], W[:5], r_, hd.msgboxes[-1].text if hd.msgboxes else '', wnt))
ALLM.extend(m_.text for m_ in hd.msgboxes)
check('B25 the lists against the rules written out here, 300 random sets on random scales (%d taken, %d refused): the first broken rule is named, and nothing changes' % (ntak, nref), not bad and ntak > 60 and nref > 100, bad[:2])

# ---- a second run, the settings, the returned line
h = run([K(3), K(1), ('pick', 5), RIGHT] + M(2) + [K(1), ('form', [20, 12, 5, 15]), K(6)] + M(3) + [K(1), K(2), ('form', [50, 10, 30, 65]), K(6)] + M(4) + [K(6)] + M(1)); n1 = len(h.pages); s1 = state(h)
h = run(M(2) + [K(6)] + M(3) + [K(6)] + M(4), h=h); p2 = h.pages[n1:]; h0 = run(M(2) + [K(6)] + M(3) + [K(6)] + M(4))
check('B26 a second run starts as the first one did, whatever the first one left: the GRE verbal scores at 700 in the curve view, the made-up test, the limits 40 and 160 '
      'with no view chosen, the made-up quiz', s1[5] == 'A made-up quiz' and [p.func for p in p2] == funcs(h0) and all(tx(a_) == tx(b_) for a_, b_ in zip(p2, h0.pages)) and state(h) == GRE and G(h, 'bdVw') == 1
      and nst(h) == (40, 26, 7.5, 32) and zst(h) == (100, 15, 40, 160, 1), (s1, [p.func for p in p2]))
sets_ = {k_: G(h, k_) for k_ in ('HSeparator', 'HFormat', 'HAngle', 'Entry')}
hg = Harness(PROG, idle_key=ESC, home_minus=True, seed=3)
for k_, v_ in (('HSeparator', 3), ('HFormat', 2), ('HAngle', 1), ('Entry', 2)): hg.globals_[k_] = v_
hg = run(M(3) + [K(1), K(6), K(3)] + M(1), h=hg); hn = run(M(3) + [K(1), K(6), K(3)] + M(1))
check('B27 the book\'s four Home settings are on after a run, and a calculator that was set otherwise (degrees, another number format, another separator, RPN) shows the same '
      'pages', all(v_ == 0 for v_ in sets_.values()) and funcs(hg) == funcs(hn) and all(tx(a_) == tx(b_) for a_, b_ in zip(hg.pages, hn.pages)) and all(G(hg, k_) == 0 for k_ in sets_), sets_)
pat = re.compile(r'BetaDistLab at or below [%s\d,.]+, normal (0|1|< 0\.0001|> 0\.9999|0\.\d{4}), beta (0|1|< 0\.0001|> 0\.9999|0\.\d{4})\. See BD_VALS' % MINUS); odd = [r_ for r_ in RETS if not pat.fullmatch(r_)]
check('B28 every run above returned one line of the same form, e.g. "%s" (%d runs)' % (RETS[0], len(RETS)), not odd and len(RETS) > 300, odd[:3])
jobs = {f_: bool(re.search(r'^%s\(.*?\n(?:(?!^END;).*\n)*?.*bdBusy\("[^"]+"\)' % f_, SRC, re.M)) for f_ in ('bdDraw', 'bdPctl', 'bdDFit')}
check('B29 the three jobs that take seconds on a calculator (the CDF view\'s curves, the percentiles, a curve for the student\'s scores) put a box on the screen first', all(jobs.values()), jobs)

# ---- every page at its widest numbers, for the layout checks below
WIDE = [(-99998.99, 99999, -12345.67, 54321.09, -88888.88), (-99998.99, 99999, 88888.88, 9999.99, 77777.77), (-99999, -99998, -99998.99, 0.07, -99998.88), (11111.11, 99998.99, 44444.44, 22222.22, 55555.55),
        (-99998.99, -88888.88, -90000.01, 1234.56, -99998.99), (0, 1, 0.01, 0.01, 0), (-99998.99, 99999, -97999, 2000.01, 99999), (-99998.99, -88888.88, -94444.44, 5527.48, -88888.88)]
nw = 0; refused = []
for f in WIDE:
    for v in ([], [K(3)]):
        hh = run([K(2), ('form', list(f))] + v + [K(4), ENTER] + M(1) + [ENTER, LEFT, RIGHT, RIGHT] + M(4)); nw += len(hh.pages); refused += boxes(hh)
for f in [(100, 99, 9.9, 100), (100, 1, 1.05, 0), (100, 50.55, 49.74, 55), (99, 12.34, 11.11, 10), (100, 98.76, 5.43, 99)]:
    hh = run(M(2) + [K(1), ('form', list(f)), RIGHT, LEFT, LEFT]); nw += len(hh.pages); refused += boxes(hh)
for f in [(-9999, 999, -14494.49, -5503.51), (9999, 999, 5503.51, 14494.49), (-9998.99, 123.45, -9999, -9900.11), (-9999, 999, -14494.5, -13994.99), (100, 0.1, 99.55, 100.45), (-9999.99 + 1, 999, -13000.01, -12345.67)]:
    hh = run(M(3) + [K(2), ('form', list(f)), K(1), K(1), K(4), K(4), K(3)]); nw += len(hh.pages); refused += boxes(hh)
for app, sc, pk in [({'D1': [-99998.99 + i * 1999.99 for i in range(100)], 'D2': [9999] * 100}, (-99998.99, 99999, 0, 50000, 0), 2), ({'C1': [-99998.99, -99998.98, -99998.97, -88888.88], 'C2': []}, (-99998.99, -88888.88, -90000.01, 1234.56, -99998.99), 3),
                    ({'D1': [-99998.99, -88888.88, -99998.99, -88888.88, -99998.99], 'D2': [9999, 9999, 9999, 9999, 1]}, (-99998.99, -88888.88, -90000.01, 1234.56, -99998.99), 2)]:
    hh = run([K(2), ('form', list(sc))] + M(4) + [K(1), ('pick', pk)], app=app); nw += len(hh.pages); refused += boxes(hh)
check('B30 every page was drawn at its widest numbers too (scores of seven digits with two decimals and a minus sign, 100 questions, limits near 10,000 and 9,999 students at '
      'each of 100 scores): %d pages, and none of these was refused' % nw, nw > 150 and not refused, refused[:2])

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']] + [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']] + [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)' % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, sorted(set(firm))[:8])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items), key=str)
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]; off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in t_ if str(ord(c_)) not in GW))
check('D2 every text drawn above (%d different ones, on %d whole runs and the widest pages) is no wider than its width argument and ends inside the screen at the measured glyph widths; every glyph was measured' % (len(dist), RUNS[0]),
      not over and not off and not unk and len(dist) > 1500, (over[:4], off[:4], unk))
ht = fresh(); placed = sorted(set(t_ for t_, f, w, x in dist if f == 1 and w is not None and '"' not in t_)); badw = [(t_, ht.execute('bdTW("%s")' % t_), px(t_, 1)) for t_ in placed if ht.execute('bdTW("%s")' % t_) != px(t_, 1)]
cells = [(t_, w, px(t_, 1)) for t_, f, w, x in dist if f == 1 and w is not None and w not in (310, 296, 292, 240, 104, 64, 10) and w != px(t_, 1) + 2]
check('D2b the program\'s own table of glyph widths, which places every right-aligned and centred text, gives the measured width for all %d different small texts drawn above '
      '(%d different characters), and each such text was given exactly its width and 2 pixels' % (len(placed), len(set(''.join(placed)))), not badw and not cells and len(placed) > 1500, (badw[:4], cells[:4]))
_cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == os.path.basename(PROG))); longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); tts = sorted(set(i.title for i in ALLI)); ctt = sorted(set(c_.title for c_ in ALLC))
check('D3 the dialogs: no title over 31 characters (%s; %s), no menu item over 30, seven items at most; %d labels within 14 characters, %d help lines within 47' % (tts, ctt, len(labs), len(helps)),
      not _cut and not longi and max(len(c_.items) for c_ in ALLC) == 7 and max(map(len, labs)) <= 14 and max(map(len, helps)) <= 47 and max(map(len, tts + ctt)) <= 31 and len(tts) == 3 and len(ctt) == 3 and len(labs) == 9 and len(helps) == 13,
      (_cut, longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], len(labs), len(helps)))
shown = sorted(set(ALLM))
check('D4 every message box shown above (%d different ones) takes five lines or fewer' % len(shown), all(len(mb_lines(b_)) <= 5 for b_ in shown) and len(shown) > 200, [b_ for b_ in shown if len(mb_lines(b_)) > 5][:3])
worst = ['Set both limits within 4.5 SDs of the mean, from %s14,494.49 to %s5,503.51. Nothing was changed.' % (MINUS, MINUS), 'For this mean and scale, the lab accepts an SD from 1,999.98 to 99,502.72. Nothing was changed.',
         'Enter numbers from %s99,998.99 to %s88,888.88 in D1. Use Set on the main screen to change the scale. Nothing was changed.' % (MINUS, MINUS), 'Enter a mean from %s97,999.01 to %s88,888.89, at least 1%% of the range from each end. Nothing was changed.' % (MINUS, MINUS),
         'Enter an SD from 10.05 to 49.74. The beta-binomial needs more spread than the binomial (SD 5.00). Nothing was changed.', 'Enter a cutoff from %s99,998.99 to %s88,888.88. Nothing was changed.' % (MINUS, MINUS),
         'Use scores from %s99,999 to 99,999. The highest must be at least 1 above the lowest. Nothing was changed.' % MINUS, 'D1 has 100 scores and D2 has 9,999 counts. Use one count per score or leave D2 empty. Nothing was changed.']
check('D4a the same boxes with the widest numbers that their rules allow, built here (%d): five lines or fewer' % len(worst), all(len(mb_lines(b_)) <= 5 for b_ in worst), [(b_, len(mb_lines(b_))) for b_ in worst if len(mb_lines(b_)) > 5])
lits = [max(re.findall(r'"([^"]*)"', l), key=len) for l in re.findall(r'bdMsg\(([^\n]*)', SRC) if '"' in l]
miss = [l for l in lits if not any(l in b_ for b_ in shown)]
check('D4b every one of the %d message boxes written in the program came up in a run above, and each ends by saying that nothing was changed' % len(lits), not miss and len(lits) == 17 and all(re.search(r'[nN]othing was changed\.$', b_) for b_ in shown), miss)
check('D5 no run above ended in an error (%d whole runs)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['BetaDistLab at or below %s, normal %s, beta %s. See BD_VALS' % (c_, a_, b_) for c_ in ('700', MINUS + '99,998.99', '99,999') for a_ in ('< 0.0001', '> 0.9999', '0.9493') for b_ in ('< 0.0001', '> 0.9999', '0')]
badr = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5]
check('D6 what the program returns fits the Program Catalog\'s box (%d returns of the runs, %d built at their widest)' % (len(RETS), len(sweep)), not badr, badr[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_)); check('D7 every soft key\'s label is no wider than "Window", the widest label of the published programs: %s' % labels_, all(px(l_, 3) <= px('Window', 3) for l_ in labels_) and len(labels_) == 13, [(l_, px(l_, 3)) for l_ in labels_])
sx = subprocess.run([sys.executable, 'tools/screen_text_v1.py', PROG], capture_output=True, text=True, encoding='utf-8', errors='replace')
check('D8 tools/screen_text_v1.py finds nothing against the rules', sx.returncode == 0 and 'against the rules: 0' in sx.stdout, sx.stdout[-600:] + sx.stderr[-200:])
alltx = [d_[0] for d_ in dist] + shown + helps + labs + tts + ctt + [i for c_ in ALLC for i in c_.items]
years = {'1975', '1964', '2021', '2026'}
nocomma = sorted(set(t_ for t_ in alltx for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)); check('D9 every number of 1,000 or more has its commas (the years are left alone)', not nocomma, nocomma[:5])
words = [t_ for t_ in alltx if re.search(r'\bchances?\b|\bshare of\b|\bodds\b|\blikely\b', t_, re.I)]
est = {'These estimates come from models. Use published norms', 'for individual scores. This lab is for practice only.', 'Teaching aid only. Not validated for clinical,', 'forensic or legal use.', NOTE0, ZNOTE, 'a curve to the steps. This comparison gives no p-value.'} - set(d_[0] for d_ in dist)
check('D10 no text says "chance", "share", "odds" or "likely" for a proportion; the opening page says that the estimates come from models, sends the reader to the published norms, and carries the project\'s warning; the main '
      'page and the page of percentiles say so again, and the page of floor and ceiling says that a test\'s limits are not the limits of ability', not words and not est
      and any(d_[0].endswith('. Estimates, not norms.') for d_ in dist), (words[:4], est))
# ================================================================ W. the words
print('=== W. the words')
w1 = subprocess.run([sys.executable, os.path.join('verify', 'betadistlab_ver02', 'make_betadistlab_ver02.py'), '--check'], capture_output=True, text=True, encoding='utf-8')
check('W1 the program is what its build script makes of beta ver01 and the approved wording, and every approved text is used', w1.returncode == 0, w1.stdout[-300:] + w1.stderr[-300:])
w2 = subprocess.run([sys.executable, os.path.join('verify', 'betadistlab_ver02', 'only_words.py')], capture_output=True, text=True, encoding='utf-8')
check('W2 with every text and comment taken out, the two versions are the same lines of code, but for the places of the opening page (%s)' % w2.stdout.strip().split('\n')[0], w2.returncode == 0, w2.stdout[-600:])
if not NOZIP:
    zp = next((p for p in (os.path.join('candidates', NAME + '_checked.zip'), os.path.join('verify', 'round143', 'checked', NAME + '_checked.zip')) if os.path.exists(p)), ''); ok_z = bool(zp)
    if ok_z:
        sys.path.insert(0, os.environ['HPKIT']); from hpkit import program as kitprog
        with zipfile.ZipFile(zp) as z: data = z.read(NAME + '.hpprgm')
        text, _, start, end = kitprog.read(data); ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 the zip beside the program holds the file that the Virtual Calculator wrote back after Check, before anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
