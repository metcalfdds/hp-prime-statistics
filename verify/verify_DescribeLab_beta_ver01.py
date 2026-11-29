#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_DescribeLab_beta_ver01.py -- checks DescribeLab beta ver01 (29 Nov 2026): grouped data, a frequency table made from
raw values (or typed as marks and counts), its histogram, frequency polygon and ogive, and the statistics worked out from the
table beside the same statistics from the raw values.

Roger, 28 Nov 2026: "yes lets start working on these extra programs for our advanced section".  The brief: DescribeLab,
"grouped data", after Urroz (2000), Part II, the directories ONEVAR (its HISTO) and GRSTA, and the book's Chapters 2 and 3; Sturges
(1926) for the number of classes and Sheppard's correction for s.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, the names, the build
     (the program is what verify/round28/make_describelab.py writes), the Rossi data against the fleet's rossi.csv, every
     number that a comment claims, the refusals' sentences, and the checked file.
  A  arithmetic, against EXACT arithmetic (Python's fractions): the data's unit; Sturges' rule; every width that + and -
     reach and every start that the arrows reach, for the three Rossi lists and for made-up data of every kind (whole
     numbers, one to four decimals, finer data, negative, a hundred million, a billion units and more, 1E30, 1E-15, a
     constant, one value, 10,000 values); for each: the boundaries, the class of every value, the counts (and numpy's
     histogram over the same edges), the marks, the cumulative counts, every statistic from the table and from the raw
     values; the width ladder and the 40-class cap against brute force over every start; the table's texts and columns;
     page 4's numbers, each the exact value rounded to the decimals it shows, and the chains a student can check from
     the screen (Q3 - Q1 = IQR, s = the root of s squared, the differences); tables typed as marks and counts.
  B  behaviour: every soft key and key, every page, form, menu, Cancel and refusal, the taps, the drag, the work pages
     and their chains, the data menu, My list and My table and their refusals, the help, what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at the
     glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30; form labels
     and help lines; every message box within the five lines the calculator shows, its words wrapped as the calculator
     wraps them (tools/msgbox_fit_v1.py), the boxes seen above and every MSGBOX of the source with its numbers at their
     widest; what the program returns inside the Program Catalog's box.

    python3 verify/verify_DescribeLab_beta_ver01.py [--no-zip]            (a few minutes; --no-zip leaves out S13)
"""
import os, sys, io, re, json, math, time, random, subprocess, collections, warnings, glob
from fractions import Fraction as Fr
from decimal import Decimal, ROUND_HALF_UP, getcontext
warnings.filterwarnings('ignore')
getcontext().prec = 80
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.environ['HPKIT']); sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
import numpy as np  # noqa: E402
sys.path.insert(0, os.path.join(REPO, 'verify', 'round28'))
import make_describelab as MK  # noqa: E402

PROG = os.path.join('programs', 'DescribeLab_beta_ver01.txt')          # in candidates/ until round 30 (29 Nov 2026)
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722); LE = chr(8804)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
SCRATCH = os.environ.get('DESCRIBELAB_SCRATCH', '/tmp/describelab_verify')
os.makedirs(SCRATCH, exist_ok=True)
LISTS = ['C%d' % i for i in range(10)] + ['D%d' % i for i in range(10)]


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:1500]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]
def S(h, name, v): h.globals_[key(h, name)] = v


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def apps(d=None):
    """the 20 lists C0-C9 and D0-D9, empty but for those given: on the calculator every one of them exists"""
    a = {n: [] for n in LISTS}
    a.update(d or {})
    return a


def fresh(seed=1, app=None, extra=''):
    """the program loaded and started (dscInit), for calling its routines one at a time"""
    path = PROG
    if extra:
        path = os.path.join(SCRATCH, 'DescribeLab_with_tests.txt')
        io.open(path, 'w', encoding='utf-8').write(SRC + '\n' + extra)
    h = Harness(path, idle_key=4, home_minus=True, seed=seed, app_data=apps(app))
    h.max_screens = 400
    h.execute('dscInit()')
    return h


def clean(h):
    """a harness kept for thousands of calls is emptied after each (Lessons Learned, notes for a verify script)"""
    del h.screens[:]
    try: del h.log[:]
    except Exception: pass
    try: h.stat_calls.clear()
    except Exception: pass


ALLC, ALLI, ALLM, ERRS, RUNS, ALLPAGES, SCI = [], [], [], [], [0], [], []
def boxes(h): return [' '.join(m.lines) for m in h.msgboxes]


def run(script=None, seed=0, app=None, keep=True):
    """a whole run of DescribeLab(): the opening page takes the first key, then the script; when the script is used up
    the harness presses Esc, which ends the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed, app_data=apps(app))
    h.max_screens = 6000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('DescribeLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    SCI.extend(getattr(h, 'sci_strings', []))
    if keep: ALLPAGES.extend(h.pages)
    if err: ERRS.append(err)
    return h, res, err


def texts(pg): return [t.text for t in pg.texts]
def page(h, title): return [p for p in h.pages if p.texts and p.texts[0].text.startswith(title)]
def note(pg): return [t.text for t in pg.texts if t.x == 6 and t.y == 206]
def under(pg): return [t.text for t in pg.texts if t.x == 6 and t.y in (182, 194)]
def at(pg, x, y): return [t.text for t in pg.texts if t.x == x and t.y == y]
def title(pg): return pg.texts[0].text if pg.texts else ''


# ======================================================================================== replicas of the texts
def I(n): return '{:,}'.format(int(round(n)))


def dround(v, d):
    """ROUND(v, d) as the Prime does it (prime_facts_v1, fact 8): the decimal of 15 significant digits nearest the float,
    then a half away from zero"""
    x = Decimal(repr(float(v)))
    if x != 0: x = x.quantize(Decimal(1).scaleb(x.adjusted() - 14), rounding=ROUND_HALF_UP)
    return x.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)


def fx(v, d):
    """dscF written again: d decimals, rounded as the Prime rounds, Home's minus, commas; no sign on a zero"""
    r = dround(v, d)
    s_ = '{:,.{}f}'.format(abs(r), d)
    return (MINUS + s_) if r < 0 else s_


def trim(s_):
    if '.' in s_: s_ = s_.rstrip('0').rstrip('.')
    return s_


def gref(v):
    """dscG written again: about four significant digits, a power of ten outside 0.001 to 10,000,000"""
    if v == 0: return '0'
    a = abs(v); e = math.floor(math.log10(a) + 1e-9)
    if 0.001 <= a < 1e7: return fx(v, max(0, min(10, 3 - e)))
    m = v / 10 ** e
    if abs(float(dround(m, 3))) >= 10: e += 1; m = v / 10 ** e
    return fx(m, 3) + 'E' + (MINUS if e < 0 else '') + str(abs(e))


def tref(v):
    """dscT written again: up to six decimals, the zeros at the end taken off"""
    return trim(fx(v, 6))


def vref(v):
    """dscV written again: every digit, up to 12 significant, of a value from 0.000001 to 10^12; a power of ten outside"""
    if v == 0: return '0'
    a = abs(v)
    if 1e-6 <= a < 1e12:
        d = 6
        if float(dround(v, 6)) != v: d = max(6, min(12, 11 - math.floor(math.log10(a) + 1e-9)))
        return trim(fx(v, d))
    e = math.floor(math.log10(a) + 1e-9)
    m = v / 10 ** e
    if abs(float(dround(m, 11))) >= 10: e += 1; m = v / 10 ** e
    return trim(fx(m, 11)) + 'E' + (MINUS if e < 0 else '') + str(abs(e))


def twref(s_):
    """dscTW written again: a digit 6, a period, comma, space, colon or parenthesis 3, the minus sign 5, anything else 5.5"""
    w = 0
    for c in s_:
        w += 6 if c in '0123456789' else 3 if c in '.,: ()' else 5 if c == MINUS else 5.5
    return w


def pctref(f, n):
    if n <= 0: return '0%'
    v = 100 * f / n
    if f > 0 and v < 0.05: return '<0.1%'
    return fx(v, 1) + '%'


def rngref(a, b):
    if a < 0 or b < 0: return vref(a) + ' to ' + vref(b)
    return vref(a) + '-' + vref(b)


def decref(a, b):
    """dscDec written again"""
    m = max(abs(a), abs(b))
    if m == 0: return 2
    return max(0, min(12, 3 - math.floor(math.log10(m) + 1e-9)))


def declref(a, b, w):
    """dscDecL written again: a statistic of location keeps a hundredth of the width too"""
    return max(decref(a, b), min(12, max(0, 2 - math.floor(math.log10(w) + 1e-9))))


def pairref(a, b, d):
    """dscPair written again"""
    m = max(abs(a), abs(b))
    if m != 0 and (m < 1e-10 or m >= 1e12): return [gref(a), gref(b)]
    s_, t_ = fx(a, d), fx(b, d)
    if twref(s_) > 74 or twref(t_) > 74: return [gref(a), gref(b)]
    return [s_, t_]


def offref(a, b, d):
    v = float(dround(float(dround(a, d)) - float(dround(b, d)), d))
    t_ = fx(v, d)
    if twref(t_) > 70: t_ = gref(v)
    return ('+' + t_) if v > 0 else t_


def num(s_):
    """the number a text on the screen shows, as a Decimal (None for a word or an empty text)"""
    s_ = s_.replace(LE, '').replace(',', '').replace(MINUS, '-').replace('+', '').replace('%', '').strip()
    if not s_ or s_ in ('tie', 'none'): return None
    return Decimal(s_.replace('E', 'E'))


def ndec(s_):
    s_ = s_.split('E')[0]
    return len(s_.split('.')[1]) if '.' in s_ else 0


def exact_text(x, d):
    """an exact value (a Fraction) rounded a half away from zero to d decimals, as a Decimal"""
    q = Decimal(x.numerator) / Decimal(x.denominator)
    return q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)


def near_tie(x, d):
    """True when an exact value lies within 1E-9 of a rounding tie at d decimals: a harness float may round either way"""
    q = Decimal(x.numerator) / Decimal(x.denominator)
    step = Decimal(1).scaleb(-d)
    frac = (abs(q) / step) % 1
    return abs(frac - Decimal('0.5')) < Decimal('1E-9')


# ======================================================================================== the exact reference
def FrV(v):
    """a data value as the decimal the student typed: the float's shortest decimal"""
    return Fr(Decimal(repr(float(v))))


def Fr12(v):
    """a width or a start as the Prime holds it: the float's decimal at 12 significant digits (0.30000000000000004 is 0.3)"""
    x = Decimal(repr(float(v)))
    if x == 0: return Fr(0)
    return Fr(x.quantize(Decimal(1).scaleb(x.adjusted() - 11), rounding=ROUND_HALF_UP))


def decimals_of(v):
    x = Decimal(repr(float(v)))
    t = x.as_tuple()
    if t.exponent >= 0: return 0
    return len(str(x.normalize()).split('.')[1]) if '.' in str(x.normalize()) and 'E' not in str(x.normalize()) else -x.normalize().as_tuple().exponent


def unit_ref(vals):
    """the data's unit: the largest of 1 to 0.0001 that every value is a whole multiple of; 0 for more than four decimals,
    and 0 for data of a billion units or more"""
    d = 0; m = Fr(0)
    for v in vals:
        m = max(m, abs(FrV(v)))
        d = max(d, max(0, decimals_of(v)))
        if d > 4: return Fr(0)
    if m * 10 ** d >= 10 ** 9: return Fr(0)
    return Fr(1, 10 ** d)


def classes_ref(xs, u, w, L1):
    """xs sorted exact values: the first boundary, k, the counts, the cumulative counts, the marks, the class of each value"""
    B0 = L1 - u / 2 if u > 0 else L1
    k = math.floor((xs[-1] - B0) / w) + 1
    f = [0] * k
    cls = []
    for x in xs:
        j = math.floor((x - B0) / w)
        cls.append(j)
        f[j] += 1
    C = list(np.cumsum(f)); C = [int(c) for c in C]
    marks = [B0 + (j - Fr(1, 2)) * w for j in range(1, k + 1)]
    return dict(B0=B0, k=k, f=f, C=C, marks=marks, cls=cls)


def gstat_ref(k, f, C, marks, B0, w):
    n = sum(f)
    A = sum(fj * mj for fj, mj in zip(f, marks)); mean = A / n
    SS = sum(fj * (mj - mean) ** 2 for fj, mj in zip(f, marks))
    var = SS / (n - 1) if n >= 2 else None

    def pctl(p):
        T = Fr(n * p, 100); j = 1
        while j < k and C[j - 1] < T: j += 1
        Cb = C[j - 2] if j > 1 else 0
        if f[j - 1] == 0: return B0 + j * w
        return B0 + (j - 1) * w + (T - Cb) / f[j - 1] * w
    mx = max(f); ties = f.count(mx); jm = f.index(mx) + 1
    d1 = mx - (f[jm - 2] if jm > 1 else 0); d2 = mx - (f[jm] if jm < k else 0)
    mo = B0 + (jm - 1) * w + Fr(d1, d1 + d2) * w if d1 + d2 > 0 else marks[jm - 1]
    return dict(mean=mean, var=var, med=pctl(50), q1=pctl(25), q3=pctl(75), mode=mo, ties=ties, jm=jm, A=A, SS=SS, pctl=pctl)


def rstat_ref(xs):
    n = len(xs); A = sum(xs); mean = A / n
    SS = sum((x - mean) ** 2 for x in xs); var = SS / (n - 1) if n >= 2 else None

    def med(a, b):
        m = b - a + 1; i = a + (m - 1) // 2
        return xs[i - 1] if m % 2 else (xs[i - 1] + xs[i]) / 2
    if n == 1: q1 = q3 = xs[0]
    else:
        hh = n // 2; q1 = med(1, hh); q3 = med(n - hh + 1, n)
    runs = [(len(list(g)), v) for v, g in __import__('itertools').groupby(xs)]
    best = max(r for r, v in runs)
    return dict(mean=mean, var=var, med=med(1, n), q1=q1, q3=q3, mc=next(v for r, v in runs if r == best), mcn=best,
                mct=sum(1 for r, v in runs if r == best), A=A)


LADDER_M = [Fr(1), Fr(3, 2), Fr(2), Fr(5, 2), Fr(3), Fr(4), Fr(5), Fr(6), Fr(8)]


def kworst_brute(u, w, mn, mx):
    """the most classes from any start that keeps the least value in the first class, by trying every start: for data
    with a unit, every lower limit from (least - width + unit) to the least value; for finer data the supremum over the
    starts in (least - width, least], which a start just above (least - width) reaches"""
    if u > 0:
        best = 0
        nst = int((w - u) / u) + 1
        starts = [mn - w + u + i * u for i in range(nst)] if nst <= 4000 else [mn - w + u, mn]
        for L in starts:
            best = max(best, math.floor((mx - (L - u / 2)) / w) + 1)
        if nst > 4000:          # the count only grows as the start goes down; the two ends bound it
            pass
        return best
    # finer data: k(L) = floor((mx - L)/w) + 1 grows as L falls toward (mn - w)
    eps = w * Fr(1, 10 ** 12)
    return max(math.floor((mx - L) / w) + 1 for L in (mn - w + eps, mn))


def wok_ref(w, u, mn, mx):
    if w <= 0: return False
    if u > 0 and (w / u).denominator != 1: return False
    return kworst_brute(u, w, mn, mx) <= 40


def ladder_between(lo, hi):
    out = []
    e = math.floor(math.log10(lo)) - 1
    while True:
        for m in LADDER_M:
            c = m * Fr(10) ** e
            if c > hi: return out
            if c >= lo: out.append(c)
        e += 1


def start0_ref(u, w, mn):
    """the largest multiple of w at or below the least value"""
    return math.floor(mn / w) * w


def wnext_ref(w, d, u, mn, mx):
    """the next width on the ladder, wider (d > 0) or narrower, that the data allow; None when there is none.  The
    program looks one decade either side of w; brute force here looks at every width from a millionth of w to a
    million times it"""
    cands = [c for c in ladder_between(w / 10 ** 6, w * 10 ** 6) if wok_ref(c, u, mn, mx)]
    if d > 0:
        up = [c for c in cands if c > w]
        return up[0] if up else None
    dn = [c for c in cands if c < w]
    return dn[-1] if dn else None


def kof(u, w, L1, mx):
    B0 = L1 - u / 2 if u > 0 else L1
    return math.floor((mx - B0) / w) + 1


def sturges_ref(xs, u):
    n = len(xs); mn, mx = xs[0], xs[-1]
    k0 = 1 if n < 2 else math.ceil(math.log2(n) - 1e-9) + 1
    R = mx - mn
    if R == 0:
        w = u if u > 0 else Fr(1, 10000)
    else:
        lo = max(u, R / k0) / Fr(1000001, 1000000)
        w = wnext_ref(lo, 1, u, mn, mx)
        while kof(u, w, start0_ref(u, w, mn), mx) > k0:
            nx = wnext_ref(w, 1, u, mn, mx)
            if nx is None: break
            w = nx
    return w, start0_ref(u, w, mn), k0


def close(a, b, rel=1e-11):
    """a harness float against an exact value"""
    if b is None: return a is None or a == -1
    b = float(b)
    return abs(a - b) <= rel * max(1.0, abs(b))


# ======================================================================================== S: static
print('==== S: static', flush=True)
lines = SRC.split('\n')
check('S1 the first line is the pragma, and the header names DescribeLab beta ver01 with the disclaimer and the credits'
      ' (Urroz\'s ONEVAR, HISTO and GRSTA, Sturges 1926, Sheppard)',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and 'DESCRIBELAB - beta ver01' in SRC
      and 'DISCLAIMER: a teaching and demonstration aid.' in SRC and 'ONEVAR' in SRC and 'HISTO' in SRC and 'GRSTA' in SRC
      and 'Sturges' in SRC and 'Sheppard' in SRC)
mi = next(i for i, l in enumerate(lines) if l.startswith('EXPORT DescribeLab()'))
body = [l.strip() for l in lines[mi + 2:mi + 12] if l.strip() and not l.strip().startswith('//')]
first = next(l for l in body if not l.startswith('LOCAL'))
check('S2 the four Home settings are the first statement of DescribeLab() after its LOCAL lines',
      first.startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), first)


def code_only(l):
    l = re.sub(r'"[^"\n]*"', '""', l)
    return l.split('//')[0]


nonascii = [(i + 1, l) for i, l in enumerate(lines) if any(ord(c) > 127 for c in code_only(l))]
check('S3 the code is ASCII outside strings and comments, and has no "!="', not nonascii and '!=' not in ''.join(code_only(l) for l in lines),
      nonascii[:3])
inputs = re.findall(r'INPUT\(\{(.*?)\}\s*,\s*"', SRC, flags=re.S)
fields = [f for blk in inputs for f in re.findall(r'\{(\w+),\[0\]\}', blk)]
check('S4 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields)' % (len(inputs), len(fields)),
      len(inputs) == 3 and len(fields) == 5 and all('[0]' in blk for blk in inputs), inputs)
locs = [l for l in lines if l.strip().startswith('LOCAL ')]
check('S5 no LOCAL line names more than six', all(len(l.strip()[6:].rstrip(';').split(',')) <= 6 for l in locs))
routines = re.findall(r'^(?:EXPORT )?([A-Za-z_]\w*)\(.*\)$', SRC, flags=re.M)
check('S6 every routine but the entry point carries the tag dsc (%d routines)' % len(routines),
      all(r.startswith('dsc') for r in routines if r != 'DescribeLab') and 'DescribeLab' in routines)
cs = subprocess.run([sys.executable, 'tools/case_scan_v2.py', PROG], capture_output=True, text=True)
fn = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + sorted(glob.glob('programs/*.txt')) +
                    sorted(glob.glob('candidates/*.txt')), capture_output=True, text=True)
check('S7 case_scan_v2 finds nothing in DescribeLab, and fleet_names_v2 finds no collision over the programs and candidates',
      cs.returncode == 0 and 'SAME-NAME' not in cs.stdout and 'SHADOW' not in cs.stdout and 'IN-FILE' not in cs.stdout
      and re.search(r'\b0 collisions', fn.stdout) is not None, (cs.stdout[-600:], fn.stdout[-400:]))
outp = os.path.join(SCRATCH, 'DescribeLab_rebuilt.txt')
env = dict(os.environ, DESCRIBELAB_OUT=outp)
bb = subprocess.run([sys.executable, 'verify/round28/make_describelab.py'], capture_output=True, text=True, env=env)
check('S8 the program is what verify/round28/make_describelab.py writes', bb.returncode == 0 and io.open(outp, encoding='utf-8').read() == SRC, bb.stderr[-400:])
h0 = fresh()
age, prio, week = MK.rossi()
check('S9 the Rossi data are the fleet\'s rossi.csv, row for row: 432 ages, 432 counts of prior convictions, and the weeks of'
      ' the 114 men arrested again',
      G(h0, 'dscRA') == [float(a) for a in age] and G(h0, 'dscRP') == [float(a) for a in prio]
      and G(h0, 'dscRW') == [float(a) for a in week] and len(age) == 432 and len(week) == 114)
helpers = [l for l in MK.HELPERS]
check('S10 the fleet\'s helpers are SampleLab\'s, word for word but for the tag (%s)' % ', '.join(h_.replace('smp', 'dsc') for h_ in helpers),
      all(MK.rename(MK.routine(h_)) in SRC for h_ in helpers))
refusals = ['The width must be above 0, so the classes were not changed.',
            ', so the classes were not changed.',
            'The classes were not changed, because that width can give more than 40 classes, while a width of ',
            'The lower limit must be a whole multiple of the data\'s unit, ',
            'The classes were not changed, because the first class must hold the least value, ',
            ', its lower limit must then be from ', ', it must then start above ',
            'The percent is a whole number from 1 to 99, so the marker was not moved.',
            'No list of C0-C9 or D0-D9 holds numbers yet (DataLoad can put your data there), so nothing was changed.',
            'values lie too close together for 12 digits to tell them apart (a spread below a hundred-millionth of their size), so nothing was changed.',
            'A table needs two lists of 2 to 40 numbers in C0-C9 or D0-D9: the class marks in one and the counts in the other.  Nothing was changed.',
            ' must rise from one class to the next', ' must rise by one width, ', ' lie too close together for 12 digits to tell apart',
            ' must be whole numbers from 0 to 100,000', ' are all 0', 'A table\'s classes are set by its marks, so they cannot be changed here.']
check('S11 the refusals say their ranges and reasons in sentences', all(r in SRC for r in refusals), [r for r in refusals if r not in SRC])
if '--no-zip' not in sys.argv:
    from hpkit import program as kitprog  # noqa: E402
    import zipfile  # noqa: E402
    _chk = zipfile.ZipFile(os.path.join('verify', 'round30', 'checked', 'DescribeLab_beta_ver01_checked.zip')).read('DescribeLab_beta_ver01.hpprgm')
    _text, _, _start, _end = kitprog.read(_chk)
    check('S13 the checked file in its zip, verify/round30/checked/DescribeLab_beta_ver01_checked.zip (beside the source in candidates/ until round 30; DescribeLab_beta_ver01.hpprgm,'
          ' %s bytes), holds this source character for character and the block that the Virtual Calculator compiled at Check' % format(len(_chk), ','),
          kitprog.normalize_source(_text).rstrip() == kitprog.normalize_source(SRC).rstrip() and bool(kitprog.has_compiled_block(_chk, _start)))
# S12: the numbers that comments and the help claim
xs_age = sorted(Fr(a) for a in age)
cr_age = classes_ref(xs_age, Fr(1), Fr(3), Fr(15))
claims = [('limits (15-17 for whole numbers), its boundaries halfway' in SRC and cr_age['B0'] == Fr(29, 2) and cr_age['marks'][0] == 16, True),
          ('"1 man", "121 men"' in SRC and cr_age['f'][1] == 121, True),
          (min(age) == 17 and max(age) == 44 and min(week) == 1 and max(week) == 52 and min(prio) == 0 and max(prio) == 18, True),
          ('classes like 15-17,' in SRC and 'at 14.5 and 17.5' in SRC and 'at 16, and the width' in SRC, True)]
check('S12 what the comments and help page 2 claim of the data holds: the ages\' first class of width 3 is 15-17, its boundaries'
      ' 14.5 and 17.5, its mark 16; the second holds 121 men (the comment\'s "121 men"); the ages run from 17 to 44, the priors from'
      ' 0 to 18, the weeks from 1 to 52', all(a == b for a, b in claims), claims)


# ======================================================================================== A: arithmetic
print('==== A: arithmetic against exact fractions', flush=True)
HA = fresh()


def set_raw(h, vals):
    S(h, 'dscRaw', [float(v) for v in vals])
    h.execute('dscSetRaw(dscRaw, "t", "value", "values", 4)')
    clean(h)


def pstate(h):
    g = lambda n: G(h, n)
    return dict(src=int(g('dscSrc')), u=g('dscU'), w=g('dscW'), L1=g('dscL1'), B0=g('dscB0'), k=int(g('dscK')),
                f=[int(x) for x in g('dscFq')], C=[int(x) for x in g('dscC')], mk=list(g('dscMk')), gs=list(g('dscGS')),
                rs=list(g('dscRS')), st=list(g('dscST')), dd=[int(x) for x in g('dscDd')], tt=list(g('dscTT')),
                tl=[int(x) for x in g('dscTL')], tpx=list(g('dscTPx')), mn=g('dscMin'), mx=g('dscMax'), n=int(g('dscN')),
                DM=list(g('DSC_M')), DF=list(g('DSC_F')), note=g('dscNote'))


def labelref(p, j):
    if p['src'] != 5 and p['u'] > 0:
        if p['w'] <= p['u'] * 1.0000001: return vref(p['L1'] + (j - 1) * p['w'])        # one unit wide: "19"
        return rngref(p['L1'] + (j - 1) * p['w'], p['L1'] + j * p['w'] - p['u'])
    return rngref(p['B0'] + (j - 1) * p['w'], p['B0'] + j * p['w'])


def tabtext_ref(p):
    """dscTabText written again: the texts, and the columns shown with their x"""
    k, n = p['k'], p['n']; R = k + 2
    tt = [''] * (7 * R)
    for c, hd in enumerate(['Class', 'Boundaries', 'Mark', 'f', '%', 'Cum f', 'Cum %']): tt[c * R] = hd
    for j in range(1, k + 1):
        tt[j] = labelref(p, j) if (p['src'] != 5 and p['u'] > 0) else ''
        tt[R + j] = rngref(p['B0'] + (j - 1) * p['w'], p['B0'] + j * p['w'])
        tt[2 * R + j] = vref(p['mk'][j - 1])
        tt[3 * R + j] = I(p['f'][j - 1]); tt[4 * R + j] = pctref(p['f'][j - 1], n)
        tt[5 * R + j] = I(p['C'][j - 1]); tt[6 * R + j] = pctref(p['C'][j - 1], n)
    tot = ['Total', '', '', I(n), '100%', '', '']
    if p['src'] == 5 or p['u'] == 0: tot[0] = ''; tot[1] = 'Total'
    for c in range(7): tt[c * R + R - 1] = tot[c]
    W = [max(twref(tt[c * R + j]) for j in range(R)) for c in range(7)]
    on = [1] * 7
    if p['src'] == 5 or p['u'] == 0: on[0] = 0
    for m in (2, 3, 6, 7, 5):
        tot_w = -8 + sum(W[c] + 8 for c in range(7) if on[c])
        if tot_w > 306 and (m != 2 or on[0] == 1): on[m - 1] = 0
    tl, tpx, x = [], [], 6
    for c in range(1, 8):
        if on[c - 1]:
            tl.append(c); tpx.append(x if c <= 2 else x + math.ceil(W[c - 1]))
            x += math.ceil(W[c - 1]) + 8
    return tt, tl, tpx


def rows_ref(p):
    return 11 if p['n'] >= 2 and (p['src'] == 5 or p['u'] == 0 or p['w'] > p['u'] * 1.0000001) else 10


def stattexts_ref(p):
    """dscStatTexts written again, on the program's own floats: the 33 texts of page 4 and each row's decimals"""
    gs, rs, src, w = p['gs'], p['rs'], p['src'], p['w']
    st = [''] * 33; dd = [2] * 11
    sxR = 0 if src == 5 else 1

    def rowset(i, g, r, loc):
        if src == 5: r = 0
        d = declref(g, r, w) if loc else decref(g, r)
        dd[i - 1] = d
        pr = pairref(g, r, d)
        st[3 * i - 3] = pr[0]; st[3 * i - 2] = ''; st[3 * i - 1] = ''
        if src != 5:
            st[3 * i - 2] = pr[1]
            if 'E' not in pr[0] + pr[1]: st[3 * i - 1] = offref(g, r, d)
    st[0] = I(p['n'])
    if sxR: st[1] = I(p['n'])
    rowset(2, gs[0], rs[0], 1); rowset(3, gs[3], rs[3], 1); rowset(5, gs[4], rs[4], 1); rowset(6, gs[5], rs[5], 1)
    sxA = 0 if gs[7] > 1 else 1
    sxB = 1
    if sxR == 0: sxB = 0
    elif rs[7] == 1 or rs[8] > 1: sxB = 0
    rowset(4, gs[6], rs[6] if sxB else 0, 1)
    if sxA == 0: st[9] = 'tie'; st[11] = ''
    if sxR == 1 and sxB == 0:
        st[11] = ''; st[10] = 'none' if rs[7] == 1 else 'tie'
    sxD = max(dd[4], dd[5]); dd[6] = sxD
    rr = lambda v, d: float(dround(v, d))
    sxG = rr(rr(gs[5], dd[5]) - rr(gs[4], dd[4]), sxD)
    sxV = rr(rr(rs[5], dd[5]) - rr(rs[4], dd[4]), sxD) if sxR else 0
    pr = pairref(sxG, sxV, sxD)
    st[18] = pr[0]
    if sxR:
        st[19] = pr[1]
        if 'E' not in pr[0] + pr[1]: st[20] = offref(sxG, sxV, sxD)
    if p['n'] >= 2:
        rowset(8, gs[2], rs[2], 0)
        sxE = decref(gs[1], rs[1]) if sxR else decref(gs[1], 0)
        for _ in range(4):
            bad = rr(rr(gs[1], sxE) ** 0.5, dd[7]) != rr(gs[2], dd[7])
            if sxR and rr(rr(rs[1], sxE) ** 0.5, dd[7]) != rr(rs[2], dd[7]): bad = True
            if bad and sxE < 12: sxE += 1
        dd[8] = sxE
        if sxR:
            pr = pairref(gs[1], rs[1], sxE); st[24], st[25] = pr
            if 'E' not in pr[0] + pr[1]: st[26] = offref(gs[1], rs[1], sxE)
        else:
            st[24] = pairref(gs[1], 0, sxE)[0]
    else:
        st[21] = 'none'; st[24] = 'none'
        if sxR: st[22] = 'none'; st[25] = 'none'
    rowset(10, p['k'] * w, p['mx'] - p['mn'], 0)
    st[27] = LE + ' ' + st[27]
    if rows_ref(p) == 11:
        sxQ = rr(w ** 2 / 12, dd[8] + 2)
        sxV = rr(rr(gs[1], dd[8]) - sxQ, dd[8] + 2)
        if sxV > 0:
            dd[10] = dd[7]
            g_ = sxV ** 0.5; a_ = rs[2] if sxR else 0
            pr = pairref(g_, a_, dd[7])
            st[30] = pr[0]
            if sxR:
                st[31] = pr[1]
                if 'E' not in pr[0] + pr[1]: st[32] = offref(g_, a_, dd[7])
        else:
            st[30] = 'none'
            if sxR: st[31] = st[22]
    return st, dd


def dsqrt(x):
    return Decimal(x.numerator).sqrt() / Decimal(x.denominator).sqrt() if isinstance(x, Fr) else Decimal(x).sqrt()


def shows(text, exact):
    """a text on page 4 is the exact value rounded to the decimals the text has (or within 1E-9 of a tie); a text with a
    power of ten shows four significant digits of it"""
    if text in ('', 'tie', 'none'): return True
    t = text.replace(LE, '').strip()
    if 'E' in t:
        m, e = t.split('E'); e = int(e.replace(MINUS, '-'))
        q = Decimal(exact.numerator) / Decimal(exact.denominator) if isinstance(exact, Fr) else exact
        return abs(num(m) * Decimal(10) ** e - q) <= abs(q) * Decimal('0.0006')
    d = ndec(t)
    if isinstance(exact, Fr):
        return num(t) == exact_text(exact, d) or near_tie(exact, d)
    q = exact.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return num(t) == q


def compare(p, xs, label):
    """every number of the program's state against exact arithmetic, and every text against the replicas; returns the
    problems found.  A statistic of location, and a sum, are held to 1E-11 of the data's size rather than of their own:
    a mean of 0 from values of 1E30 comes out near 1E14 in 16 digits (and near 1E18 in the Prime's 12), which is
    cancellation, not a wrong formula"""
    bad = []
    scale = max(abs(float(xs[0])), abs(float(xs[-1])), abs(p['B0']), abs(p['B0'] + p['k'] * p['w'])) if xs else abs(p['B0']) + p['k'] * p['w']
    tl_ = 1e-11 * max(1.0, scale)

    def cl(a, b, n_=1):
        return b is not None and abs(a - float(b)) <= max(1e-10 * abs(float(b)), n_ * tl_)
    u = unit_ref([float(x) for x in xs]) if p['src'] != 5 else Fr(0)
    if not close(p['u'], u): bad.append(('unit', p['u'], u))
    if p['src'] != 5:
        w, L1 = Fr12(p['w']), Fr12(p['L1'])
        cr = classes_ref(xs, u, w, L1)
        if p['k'] != cr['k'] or p['f'] != cr['f'] or p['C'] != cr['C']: bad.append(('counts', p['k'], p['f'][:8], cr['k'], cr['f'][:8]))
        if cr['cls'][0] != 0: bad.append(('the least value is not in the first class',))
        if p['k'] > 40: bad.append(('more than 40 classes', p['k']))
        edges = [float(cr['B0'] + j * w) for j in range(cr['k'] + 1)]
        hist = list(np.histogram([float(x) for x in xs], bins=edges)[0])
        if hist != cr['f']: bad.append(('numpy', hist[:8], cr['f'][:8]))
        rr = rstat_ref(xs)
        for i_, key_ in enumerate(['mean', 'var', None, 'med', 'q1', 'q3', 'mc', 'mcn', 'mct', 'A']):
            if key_ is None:
                if rr['var'] is not None and not close(p['rs'][2], math.sqrt(rr['var'])): bad.append(('raw s', p['rs'][2]))
                continue
            v_ = rr[key_]
            if key_ == 'var' and v_ is None:
                if p['rs'][1] != -1: bad.append(('raw var', p['rs'][1]))
                continue
            if key_ in ('mean', 'med', 'q1', 'q3', 'mc', 'A'):
                if not cl(p['rs'][i_], v_, len(xs) if key_ == 'A' else 1): bad.append(('raw ' + key_, p['rs'][i_], float(v_)))
            elif not close(p['rs'][i_], v_): bad.append(('raw ' + key_, p['rs'][i_], float(v_)))
    else:
        w = Fr12(p['w'])
        cr = dict(B0=Fr12(p['B0']), k=p['k'], f=p['f'], C=p['C'], marks=[Fr12(m) for m in p['mk']])
        rr = None
    if not close(p['B0'], cr['B0']): bad.append(('B0', p['B0'], float(cr['B0'])))
    if any(not close(a, b) for a, b in zip(p['mk'], cr['marks'])) or len(p['mk']) != cr['k']: bad.append(('marks',))
    if p['DM'] != p['mk'] or [int(x) for x in p['DF']] != p['f']: bad.append(('DSC_M, DSC_F',))
    gr = gstat_ref(cr['k'], cr['f'], cr['C'], cr['marks'], cr['B0'], w)
    want = [gr['mean'], gr['var'], None, gr['med'], gr['q1'], gr['q3'], gr['mode'], gr['ties'], gr['jm'], gr['A'], gr['SS']]
    for i_, v_ in enumerate(want):
        if i_ == 2:
            if gr['var'] is not None and not close(p['gs'][2], math.sqrt(gr['var'])): bad.append(('s', p['gs'][2]))
            continue
        if v_ is None:
            if p['gs'][i_] != -1: bad.append(('var with n = 1', p['gs'][i_]))
            continue
        if i_ in (0, 3, 4, 5, 6, 9):
            if not cl(p['gs'][i_], v_, p['n'] if i_ == 9 else 1): bad.append(('table stat %d' % i_, p['gs'][i_], float(v_)))
        elif not close(p['gs'][i_], v_, 1e-10): bad.append(('table stat %d' % i_, p['gs'][i_], float(v_)))
    # the texts: the table's, then page 4's, against the replicas; then page 4's numbers against exact arithmetic
    tt, tl, tpx = tabtext_ref(p)
    if p['tt'] != tt: bad.append(('table texts', [(a, b) for a, b in zip(p['tt'], tt) if a != b][:3]))
    if p['tl'] != tl or [float(x) for x in p['tpx']] != [float(x) for x in tpx]: bad.append(('columns', p['tl'], tl, p['tpx'], tpx))
    st, dd = stattexts_ref(p)
    if p['st'] != st: bad.append(('page 4 texts', [(i_, a, b) for i_, (a, b) in enumerate(zip(p['st'], st)) if a != b][:3]))
    if p['dd'] != dd: bad.append(('page 4 decimals', p['dd'], dd))
    flo_g = {2: p['gs'][0], 3: p['gs'][3], 5: p['gs'][4], 6: p['gs'][5], 10: p['k'] * p['w'], 4: p['gs'][6], 9: p['gs'][1], 8: p['gs'][2]}
    exact_g = {2: gr['mean'], 3: gr['med'], 5: gr['q1'], 6: gr['q3'], 10: p['k'] * w}
    if gr['ties'] == 1: exact_g[4] = gr['mode']
    if gr['var'] is not None: exact_g[9] = gr['var']; exact_g[8] = dsqrt(gr['var'])
    for i_, v_ in exact_g.items():
        if not close(flo_g[i_], v_, 1e-12): continue          # cancellation at the data's size (above): the replica holds the text
        if not shows(p['st'][3 * i_ - 3], v_): bad.append(('row %d shows' % i_, p['st'][3 * i_ - 3], float(v_)))
    if rr is not None:
        exact_r = {2: rr['mean'], 3: rr['med'], 5: rr['q1'], 6: rr['q3'], 10: xs[-1] - xs[0]}
        if rr['mcn'] > 1 and rr['mct'] == 1: exact_r[4] = rr['mc']
        if rr['var'] is not None: exact_r[9] = rr['var']; exact_r[8] = dsqrt(rr['var'])
        flo_r = {2: p['rs'][0], 3: p['rs'][3], 5: p['rs'][4], 6: p['rs'][5], 10: p['mx'] - p['mn'], 4: p['rs'][6], 9: p['rs'][1], 8: p['rs'][2]}
        for i_, v_ in exact_r.items():
            if not close(flo_r[i_], v_, 1e-12): continue
            if not shows(p['st'][3 * i_ - 2], v_): bad.append(('raw row %d shows' % i_, p['st'][3 * i_ - 2], float(v_)))
    # the chains a student can check from the screen
    stt = p['st']
    def nn(s_): return None if (not s_ or 'E' in s_ or s_ in ('tie', 'none')) else num(s_)
    for i_ in range(1, 12):
        a_, b_, c_ = nn(stt[3 * i_ - 3]), nn(stt[3 * i_ - 2]), nn(stt[3 * i_ - 1])
        if c_ is not None and a_ is not None and b_ is not None and a_ - b_ != c_: bad.append(('off by, row %d' % i_, stt[3 * i_ - 3:3 * i_]))
    for col in (0, 1):
        q1_, q3_, iq_ = nn(stt[12 + col]), nn(stt[15 + col]), nn(stt[18 + col])
        if None not in (q1_, q3_, iq_) and q3_ - q1_ != iq_: bad.append(('IQR chain', col, q1_, q3_, iq_))
        s_, v_ = nn(stt[21 + col]), nn(stt[24 + col])
        if None not in (s_, v_) and v_.sqrt().quantize(Decimal(1).scaleb(-ndec(stt[21 + col])), rounding=ROUND_HALF_UP) != s_:
            bad.append(('s chain', col, stt[21 + col], stt[24 + col]))
    if rows_ref(p) == 11 and stt[30] not in ('none', '') and 'E' not in stt[30] and nn(stt[24]) is not None:
        q_ = Decimal(repr(float(dround(p['w'] ** 2 / 12, p['dd'][8] + 2))))
        want_ = (nn(stt[24]) - q_).sqrt().quantize(Decimal(1).scaleb(-ndec(stt[30])), rounding=ROUND_HALF_UP)
        if want_ != nn(stt[30]): bad.append(('Sheppard chain', stt[24], q_, stt[30]))
    return bad


def ks(k): return '1 class' if k == 1 else I(k) + ' classes'


def fitref(a, b):
    """dscFit written again: the full note when it fits, else the shorter"""
    return a if twref(a) <= 304 else b


def ref_width(p, d, u, mn, mx):
    if p['src'] == 5: return ('note', "A table's marks fix its classes, so + and " + MINUS + " leave them alone.")
    if d > 0 and p['k'] == 1: return ('note', 'Every value is in one class already, so wider classes add nothing.')
    w = Fr12(p['w']); nx = wnext_ref(w, d, u, mn, mx)
    if nx is None:
        if d < 0 and u > 0 and w <= u: return ('note', 'The unit of the data, %s, is the narrowest a class can be.' % vref(float(u)))
        if d > 0: return ('note', 'No wider class is needed, as the arrows can put every value in one.')
        return ('note', 'Narrower classes would be more than 40, too many to show.')
    return ('move', nx, start0_ref(u, nx, mn))


def ref_shift(p, d, u, mn):
    if p['src'] == 5: return ('note', "A table's marks fix its classes, so the arrows leave them alone.")
    w, L1 = Fr12(p['w']), Fr12(p['L1'])
    if u > 0 and w <= u: return ('note', 'Classes one unit wide have just one start, so the arrows stay put.')
    s_ = u if u > 0 else w / 10
    L = L1 + d * s_
    if L > mn: L -= w
    if u > 0:
        if L < mn - w + u: L += w
    elif L <= mn - w: L += w
    return ('move', L)


WOK = {}


def wok_c(c, u, mn, mx):
    k_ = (c, u, mn, mx)
    if k_ not in WOK: WOK[k_] = wok_ref(c, u, mn, mx)
    return WOK[k_]


def wmax_ref(u, mn, mx):
    """dscWMax: ten times the range, or ten units (ten times 0.0001 for finer data) when every value is the same"""
    return 10 * (mx - mn) if mx > mn else 10 * max(u, Fr(1, 10000))


def wok_ref(w, u, mn, mx):           # noqa: F811 (the cached brute force)
    if w <= 0 or w > wmax_ref(u, mn, mx): return False
    if u > 0 and (w / u).denominator != 1: return False
    return kworst_brute(u, w, mn, mx) <= 40


_wnext_plain = wnext_ref


def wnext_ref(w, d, u, mn, mx):      # noqa: F811
    cands = [c for c in ladder_between(w / 10 ** 6, w * 10 ** 6) if wok_c(c, u, mn, mx)]
    if d > 0:
        up = [c for c in cands if c > w]
        return up[0] if up else None
    dn = [c for c in cands if c < w]
    return dn[-1] if dn else None


SWEEPS = []


def sweep(name, vals, max_shift=12, widths=True):
    """the data in, Sturges' rule, then every width that + reaches and every width that - reaches, and at each width the
    starts that the arrows reach (all of them when there are 12 or fewer); every state against exact arithmetic, every
    move against the rule"""
    t0 = time.time()
    set_raw(HA, vals); p = pstate(HA)
    xs = sorted(FrV(v) for v in vals); u = unit_ref(vals); mn, mx = xs[0], xs[-1]
    probs, nstates = [], 1
    sw, sL, k0 = sturges_ref(xs, u)
    if Fr12(p['w']) != sw or Fr12(p['L1']) != sL: probs.append(('Sturges', p['w'], p['L1'], float(sw), float(sL)))
    if p['k'] > k0 and wnext_ref(Fr12(p['w']), 1, u, mn, mx) is not None: probs.append(('Sturges gives more than k0', p['k'], k0))
    probs += [(name, 'Sturges') + b_ for b_ in compare(p, xs, name)]
    sturges_wL = (p['w'], p['L1'])
    if widths:
        for d in (1, -1):
            S(HA, 'dscW', sturges_wL[0]); S(HA, 'dscL1', sturges_wL[1]); HA.execute('dscBuild()'); clean(HA)
            for step in range(60):
                before = pstate(HA)
                exp = ref_width(before, d, u, mn, mx)
                HA.execute('dscWidth(%d)' % d); after = pstate(HA); clean(HA)
                if exp[0] == 'note':
                    if (after['w'], after['L1']) != (before['w'], before['L1']) or after['note'] != exp[1]:
                        probs.append((name, 'width note', d, before['w'], after['w'], after['note'], exp[1]))
                    break
                if Fr12(after['w']) != exp[1] or Fr12(after['L1']) != exp[2]:
                    probs.append((name, 'width move', d, before['w'], after['w'], after['L1'], float(exp[1]), float(exp[2]))); break
                want_note = fitref('Width %s: %s, the first %s.' % (vref(after['w']), ks(after['k']), labelref(after, 1)),
                                   'Width %s: %s.' % (vref(after['w']), ks(after['k'])))
                if after['note'] != want_note: probs.append((name, 'width move note', after['note'], want_note))
                probs += [(name, 'w=%s L1=%s' % (after['w'], after['L1'])) + b_ for b_ in compare(after, xs, name)]
                nstates += 1
                # the starts at this width
                nst = int(Fr12(after['w']) / u) if u > 0 else 10
                for sd in (1, -1):
                    S(HA, 'dscL1', after['L1']); HA.execute('dscBuild()'); clean(HA)
                    for _ in range(min(max_shift, nst)):
                        b2 = pstate(HA)
                        e2 = ref_shift(b2, sd, u, mn)
                        HA.execute('dscShift(%d)' % sd); a2 = pstate(HA); clean(HA)
                        if e2[0] == 'note':
                            if a2['L1'] != b2['L1'] or a2['note'] != e2[1]: probs.append((name, 'shift note', a2['note'], e2[1]))
                            break
                        if Fr12(a2['L1']) != e2[1]:
                            probs.append((name, 'shift move', sd, b2['w'], b2['L1'], a2['L1'], float(e2[1]))); break
                        want_note = fitref('The first class is %s now: %s.' % (labelref(a2, 1), ks(a2['k'])),
                                           'The first class starts at %s now: %s.' % (vref(a2['L1']), ks(a2['k'])))
                        if a2['note'] != want_note: probs.append((name, 'shift note text', a2['note'], want_note))
                        probs += [(name, 'w=%s L1=%s' % (a2['w'], a2['L1'])) + b_ for b_ in compare(a2, xs, name)]
                        nstates += 1
                S(HA, 'dscL1', after['L1']); HA.execute('dscBuild()'); clean(HA)
    # the ladder, the 40-class cap and the narrowest width, against brute force
    R = mx - mn
    lo = max(u, R / 50 if R > 0 else Fr(1, 10 ** 6)) / 10; hi = max(R, u, Fr(1, 10 ** 6)) * 10
    lad = ladder_between(lo, hi)
    for c in lad:
        pk = int(HA.execute('dscWOk(%r)' % float(c))); clean(HA)
        if pk != int(wok_c(c, u, mn, mx)): probs.append((name, 'dscWOk', float(c), pk))
        if pk == 1:
            for d in (1, -1):
                pn = HA.execute('dscWNext(%r, %d)' % (float(c), d)); clean(HA)
                rn = wnext_ref(c, d, u, mn, mx)
                if (rn is None and pn != -1) or (rn is not None and Fr12(pn) != rn): probs.append((name, 'dscWNext', float(c), d, pn, rn))
    pmx = HA.execute('dscWMax()'); clean(HA)
    if Fr12(pmx) != wmax_ref(u, mn, mx): probs.append((name, 'dscWMax', pmx, float(wmax_ref(u, mn, mx))))
    if R > 0:
        pm = HA.execute('dscWMin()'); clean(HA)
        if u > 0:
            m_ = 1
            lo_m, hi_m = 1, int(R / u) + 2
            while lo_m < hi_m:
                mid = (lo_m + hi_m) // 2
                if kworst_brute(u, mid * u, mn, mx) <= 40: hi_m = mid
                else: lo_m = mid + 1
            if Fr12(pm) != lo_m * u: probs.append((name, 'dscWMin', pm, float(lo_m * u)))
        elif not (wok_ref(Fr12(pm), u, mn, mx) and Fr12(pm) <= R / 39 * Fr(1001, 1000)):
            probs.append((name, 'dscWMin finer', pm, float(R / 39)))
    SWEEPS.append((name, len(vals), float(u), nstates, len(lad), round(time.time() - t0, 1)))
    return probs


rng = random.Random(28)
DATA = [
    ('Rossi: age at release', [float(a) for a in age], 12),
    ('Rossi: prior convictions', [float(a) for a in prio], 12),
    ('Rossi: weeks to re-arrest', [float(a) for a in week], 12),
    ('whole numbers, 50 from 120 to 180', [float(rng.randint(120, 180)) for _ in range(50)], 12),
    ('one decimal, 200 from 3.0 to 9.9', [rng.randint(30, 99) / 10 for _ in range(200)], 12),
    ('dollars and cents, 300 from 0 to 10', [rng.randint(0, 1000) / 100 for _ in range(300)], 6),
    ('three decimals, 120', [rng.randint(1000, 4000) / 1000 for _ in range(120)], 6),
    ('four decimals, 80 from 0.001 to 0.002', [rng.randint(10, 20) / 10000 for _ in range(80)], 6),
    ('finer data: 500 normal values with 6 decimals, 25 of them on tenths',
     [round(rng.gauss(100, 15), 6) for _ in range(475)] + [round(rng.gauss(100, 15), 1) for _ in range(25)], 6),
    ('negative, 100 from -50 to 30', [float(rng.randint(-50, 30)) for _ in range(100)], 8),
    ('a hundred million and up, 200 whole', [float(rng.randint(10 ** 8, 10 ** 8 + 500)) for _ in range(200)], 6),
    ('a billion units: 150 whole from 1,000,000,000 to 1,005,000,000', [float(rng.randint(10 ** 9, 10 ** 9 + 5 * 10 ** 6)) for _ in range(150)], 6),
    ('the 1E30 scale, 50 values', [float('%.6e' % rng.uniform(-1e30, 1e30)) for _ in range(50)], 4),
    ('the 1E-15 scale, 60 values', [float('%.5e' % rng.uniform(1e-15, 9e-15)) for _ in range(60)], 4),
    ('a constant: 20 fives', [5.0] * 20, 4),
    ('one value', [7.0], 4),
    ('two values', [1.0, 2.0], 4),
    ('10,000 whole numbers from 0 to 1,000', [float(rng.randint(0, 1000)) for _ in range(10000)], 3),
]
allp = []
for name, vals, msh in DATA:
    pr = sweep(name, vals, msh, widths=(len(vals) < 5000 or True))
    allp += pr
    print('   %-70s %s' % (name, ('%d problems' % len(pr)) if pr else 'ok'), flush=True)
    for x in pr[:3]: print('      ', str(x)[:400])
nst = sum(s_[3] for s_ in SWEEPS)
check('A1 every state that the data, Sturges\' rule, + and %s and the arrows reach (%d states of %d data sets: the three Rossi lists'
      ' and %d made up, from one value to 10,000, whole numbers to finer data, %s1E30 to 1E-15) agrees with exact arithmetic: the unit,'
      ' Sturges\' width and start, every move of the width and the start and its note, the first boundary, k, the class of every'
      ' value (the least in the first, never more than 40 classes), the counts (and numpy\'s histogram over the same edges), the'
      ' cumulative counts, the marks, DSC_M and DSC_F, every statistic from the table and from the raw values; the table\'s texts'
      ' and columns; page 4\'s 33 texts and decimals; each number on page 4 the exact value rounded to its decimals; the chains'
      ' (Q3 %s Q1 = IQR, s = %s(s%s), the differences, Sheppard\'s)'
      % (MINUS, nst, len(DATA), len(DATA) - 3, MINUS, MINUS, chr(8730), chr(178)), not allp, allp[:6])
check('A2 dscWOk, dscWNext, dscWMin and dscWMax (ten times the range) against brute force over every start, for every width on'
      ' the ladder from a tenth of the narrowest that could serve to ten times the range (%d widths over the %d data sets)' % (sum(s_[4] for s_ in SWEEPS), len(DATA)),
      not [x for x in allp if len(x) > 1 and str(x[1]).startswith('dscW')])
for s_ in SWEEPS: print('      %-70s n=%-6d u=%-8g %4d states %3d ladder widths %6.1f s' % s_)


# ---- A3 tables typed as marks and counts: the program's state against exact arithmetic on the typed marks
def table_state(marks, counts):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1, app_data=apps({'D2': marks, 'D3': counts}))
    h.max_screens = 400
    h.execute('dscInit()')
    h.choose(1, 1)                       # the marks in D2 (the first list offered), the counts in D3
    ok = h.execute('dscMyTable()')
    return h, ok


trng = random.Random(29)
TABLES = [([16., 19., 22., 25., 28., 31., 34., 37., 40., 43.], [6., 121., 114., 79., 36., 26., 11., 16., 10., 13.]),
          ([24.5, 34.5, 44.5, 54.5], [3., 7., 12., 5.]), ([0.05, 0.15, 0.25], [1., 0., 1.]), ([-10., 0., 10.], [0., 5., 0.]),
          ([1e8, 1e8 + 50, 1e8 + 100], [100000., 1., 99999.]), ([2.5, 7.5], [1., 1.])]
for _ in range(10):
    k_ = trng.randint(2, 40); w_ = trng.choice([1, 2, 2.5, 5, 10, 0.1, 0.25, 100])
    m0 = trng.randint(-50, 50) * w_ + w_ / 2
    TABLES.append(([round(m0 + j * w_, 6) for j in range(k_)], [float(trng.randint(0, 60)) for _ in range(k_)]))
    if sum(TABLES[-1][1]) == 0: TABLES[-1][1][0] = 1.0
tprobs = []
for marks, counts in TABLES:
    h, ok = table_state(marks, counts)
    p = pstate(h)
    M_ = [FrV(m) for m in marks]; w_ = M_[1] - M_[0]
    want_b0 = M_[0] - w_ / 2
    f_ = [int(c) for c in counts]
    C_ = [int(c) for c in np.cumsum(f_)]
    if not (ok == 1 and p['src'] == 5 and p['k'] == len(marks) and p['f'] == f_ and p['C'] == C_ and close(p['B0'], want_b0)
            and close(p['w'], w_) and p['n'] == sum(f_) and p['mk'] == [float(m) for m in marks]):
        tprobs.append(('state', marks[:3], ok, p['k'], p['f'][:4])); continue
    gr = gstat_ref(p['k'], f_, C_, M_, want_b0, w_)
    for i_, v_ in enumerate([gr['mean'], gr['var'], None, gr['med'], gr['q1'], gr['q3'], gr['mode']]):
        if v_ is None: continue
        if not close(p['gs'][i_], v_, 1e-10): tprobs.append(('stat', i_, marks[:3], p['gs'][i_], float(v_)))
    tt, tl, tpx = tabtext_ref(p)
    st, dd = stattexts_ref(p)
    if p['tt'] != tt or p['tl'] != tl: tprobs.append(('table texts', marks[:3], [(a, b) for a, b in zip(p['tt'], tt) if a != b][:3]))
    if p['st'] != st: tprobs.append(('page 4', marks[:3], [(i_, a, b) for i_, (a, b) in enumerate(zip(p['st'], st)) if a != b][:3]))
    if p['note'] != 'Your table: %s of width %s, n = %s.' % (ks(p['k']), vref(p['w']), I(p['n'])): tprobs.append(('note', p['note']))
check('A3 a table typed as marks and counts (%d tables, 2 to 40 classes, the Rossi ages\' own table among them): the program'
      ' reads the marks and counts as typed, the width from the marks, the boundaries half a width either side; every statistic'
      ' against exact arithmetic on the typed marks; the table\'s texts and columns, page 4\'s texts, and the note'
      % len(TABLES), not tprobs, tprobs[:4])


# ---- A4 the ogive's readout, for every percent from 1 to 99 on the Rossi ages and on a list of decimals
def ogive_lines(h):
    """the two lines under the ogive, drawn by dscOgive"""
    clean(h); h.execute('DIMGROB_P(G1, 320, 240, #FFFFFFh)')
    n0 = len(h.log); h.execute('dscOgive()')
    tx = [a for c, a in h.log[n0:] if c == 'TEXTOUT_P']
    return [a[0] for a in tx if a[2] == 6 and a[3] in (182, 194)]


oprobs = []
for name, vals in (('ages', [float(a) for a in age]), ('decimals', [rng.randint(0, 1000) / 100 for _ in range(300)])):
    hO = fresh()
    set_raw(hO, vals)
    p = pstate(hO)
    xs = sorted(FrV(v) for v in vals)
    cr = classes_ref(xs, unit_ref(vals), Fr12(p['w']), Fr12(p['L1']))
    gr = gstat_ref(cr['k'], cr['f'], cr['C'], cr['marks'], cr['B0'], Fr12(p['w']))
    for pc in range(1, 100):
        S(hO, 'dscOP', float(pc))
        la = ogive_lines(hO)
        q = gr['pctl'](pc)
        d = declref(float(q), 0, p['w'])
        qt = pairref(float(q), 0, d)[0]
        shown = Fr(num(qt))
        share = 100 * sum(1 for x in xs if x <= shown) / len(xs)
        want = ['P%d = %s: the ogive puts %d%% of the values below it.' % (pc, qt, pc),
                'Of the raw values, %s%% are %s or less (gray).' % (fx(share, 1), qt)]
        if la != want or not shows(qt, q): oprobs.append((name, pc, la, want))
check('A4 the ogive\'s readout for every percent from 1 to 99, on the Rossi ages and on 300 values with two decimals: the'
      ' percentile from the table, the exact value rounded to the decimals shown, and the share of the raw values at or below'
      ' the number as shown, counted here', not oprobs, oprobs[:3])


# ======================================================================================== B: behaviour
print('==== B: behaviour', flush=True)
OV.install()             # text_overlap_v1 records every screen from here on, for part D
AGES = [float(a) for a in age]
xs_ages = sorted(Fr(a) for a in age)


def mains(h): return [p for p in h.pages if p.func in ('dscShow',) or (p.texts and title(p).split(':')[0] in ('Table', 'Histogram', 'Ogive', 'Statistics'))]
def framed(h, pre): return [p for p in h.pages if p.texts and title(p).startswith(pre)]
def gl(h, n): return G(h, n)


# ---- B1, B2 the opening page; Esc ends the program and leaves DSC_M and DSC_F; the four Home settings
h, res, err = run(seed=1)
op = h.pages[0]
want_open = ['DescribeLab', 'beta ver01', 'Grouped data: tables, histograms and ogives', 'Any key or tap to begin']
check('B1 the opening page names DescribeLab and its version, says what it does and how to touch it, and waits for any key;'
      ' the first page is the table of the Rossi men\'s ages in 10 classes of width 3',
      err is None and all(t in texts(op) for t in want_open) and title(h.pages[1]) == 'Table: Rossi: age at release'
      and under(h.pages[1])[0].startswith('Width 3, 10 classes.'), (texts(op)[:6], title(h.pages[1]) if len(h.pages) > 1 else None))
check('B2 Esc ends the program, which returns "DescribeLab: Rossi: age at release, 10 classes of width 3; see DSC_M, DSC_F" and'
      ' leaves the marks and counts in DSC_M and DSC_F; the four Home settings are set (0, 0, 0, 0) and stay so',
      res == 'DescribeLab: Rossi: age at release, 10 classes of width 3; see DSC_M, DSC_F'
      and G(h, 'DSC_M') == [16.0, 19.0, 22.0, 25.0, 28.0, 31.0, 34.0, 37.0, 40.0, 43.0]
      and G(h, 'DSC_F') == [6.0, 121.0, 114.0, 79.0, 36.0, 26.0, 11.0, 16.0, 10.0, 13.0]
      and all(G(h, n) == 0 for n in ('HSeparator', 'HFormat', 'HAngle', 'Entry')), (res, G(h, 'DSC_F')))

# ---- B3 the six soft keys, and Esc at the two menus
h, res, err = run(lambda h: h.tap(*K2).tap(*K3).tap(*K4).tap(*K1).tap(*K5).choose(0).tap(*K6).choose(0), seed=2)
tl_ = [title(p) for p in h.pages[1:]]
check('B3 the soft keys Table, Histo, Ogive and Stats show the four pages; Data opens "Which data?" (the three Rossi lists, My list,'
      ' My table) and Menu opens "DescribeLab" (Classes: first and width, Classes by Sturges\' rule, A percent for the ogive, Help,'
      ' Quit); Esc at either changes nothing',
      err is None and tl_[:5] == ['Table: Rossi: age at release', 'Histogram: Rossi: age at release', 'Ogive: Rossi: age at release',
                                 'Statistics: Rossi: age at release', 'Table: Rossi: age at release']
      and [(c.title, list(c.items)) for c in h.chooses] == [('Which data?', ['Rossi: age at release', 'Rossi: prior convictions',
           'Rossi: weeks to re-arrest', 'My list (C0-C9, D0-D9)', 'My table: marks and counts']),
           ('DescribeLab', ['Classes: first and width', "Classes by Sturges' rule", 'A percent for the ogive', 'Help', 'Quit'])]
      and res.endswith('10 classes of width 3; see DSC_M, DSC_F') and all(p.menu == ['Table', 'Histo', 'Ogive', 'Stats', 'Data', 'Menu'] for p in h.pages[1:] if hasattr(p, 'menu') and p.menu),
      (tl_[:6], [(c.title, c.items) for c in h.chooses]))

# ---- B4 + and - on every page, each move and note as the rule says, to the widest and the narrowest
mn_a, mx_a = xs_ages[0], xs_ages[-1]
seq, p_ = [], dict(src=1, k=10, w=3.0, L1=15.0)
want_notes = []
cur = dict(src=1, k=10, w=3.0, L1=15.0)
for d in [1] * 14 + [-1] * 16:
    e = ref_width(cur, d, Fr(1), mn_a, mx_a)
    if e[0] == 'note': want_notes.append(e[1]); continue
    w2, L2 = e[1], e[2]
    cr = classes_ref(xs_ages, Fr(1), w2, L2)
    lab = vref(float(L2)) if w2 == 1 else rngref(float(L2), float(L2 + w2 - 1))      # a class one unit wide is named by its value
    want_notes.append('Width %s: %s, the first %s.' % (vref(float(w2)), ks(cr['k']), lab))
    cur = dict(src=1, k=cr['k'], w=float(w2), L1=float(L2))
keys_ = []
for i_, d in enumerate([1] * 14 + [-1] * 16):
    keys_.append('Plus' if d > 0 else 'Minus')
h, res, err = run(lambda h: [h.tap(*[K1, K2, K3, K4][i_ % 4]).press(k_) for i_, k_ in enumerate(keys_)], seed=3)
got = [note(p)[0] for p in h.pages[1:] if note(p) and (note(p)[0].startswith('Width') or note(p)[0].startswith('Every') or note(p)[0].startswith('The unit'))]
widest = max(float(re.match(r'Width ([0-9.,]+):', n_).group(1).replace(',', '')) for n_ in want_notes if n_.startswith('Width'))
check('B4 + and %s on every page step the width along the ladder and start the first class at the largest multiple of the width'
      ' at or below the least value, with a note that names the width, the classes and the first of them: for the ages from 3 up'
      ' to %g (then "Every value is in one class already, so wider classes add nothing.") and down to 1 ("The unit of the data, 1,'
      ' is the narrowest a class can be."), %d notes as the rule gives them' % (MINUS, widest, len(want_notes)),
      err is None and got == want_notes, ([g for g in got][:4], want_notes[:4], len(got), len(want_notes)))

# ---- B5 the arrows move the start, round and round, with the rule's notes; Up and Down pick a class; the table scrolls
h, res, err = run(lambda h: h.press('Right', 'Right', 'Right', 'Left', 'Left', 'Left', 'Left'), seed=4)
nts = [note(p)[0] for p in h.pages[2:] if note(p)]
want = []
cur = dict(src=1, k=10, w=3.0, L1=15.0)
for d in (1, 1, 1, -1, -1, -1, -1):
    e = ref_shift(cur, d, Fr(1), mn_a)
    L2 = e[1]; cr = classes_ref(xs_ages, Fr(1), Fr(3), L2)
    want.append('The first class is %s now: %s.' % (rngref(float(L2), float(L2 + 2)), ks(cr['k'])))
    cur = dict(src=1, k=cr['k'], w=3.0, L1=float(L2))
check('B5 Right and Left move the first class\'s lower limit by one unit, round and round through the starts that keep the least'
      ' value (17) in the first class: 15, 16, 17, then 15 again; each move says the first class and the count (%s)' % '; '.join(want[:4]),
      err is None and nts == want, (nts, want))
h, res, err = run(lambda h: h.press(*(['Minus'] * 2)).press(*(['Down'] * 14)).press(*(['Up'] * 3)), seed=5)
tabs = framed(h, 'Table:')
last_ = tabs[-1]
want_cls = []
cr1 = classes_ref(xs_ages, Fr(1), Fr(1), Fr(17))
for j in list(range(1, 15)) + [13, 12, 11]:
    cn = 'Class %s: %s, %s' % (vref(16 + j), ('1 man' if cr1['f'][j - 1] == 1 else I(cr1['f'][j - 1]) + ' men'), pctref(cr1['f'][j - 1], 432))
    ct = cn + '; up to it %s, %s.' % (I(cr1['C'][j - 1]), pctref(cr1['C'][j - 1], 432))
    want_cls.append(ct if twref(ct) <= 308 else cn + '.')
got_cls = [note(p)[0] for p in tabs if note(p) and note(p)[0].startswith('Class ')]
check('B6 at width 1 (28 classes) Down picks the classes one by one, the table of ten rows scrolling to keep the pick in sight'
      ' ("Classes 5 to 14 of 28"), and Up goes back; each pick\'s note gives its count and share and the count up to it, as'
      ' counted here',
      err is None and got_cls == want_cls and any('Classes 5 to 14 of 28' in u_ for u_ in under(tabs[-4])),
      (got_cls[:3], want_cls[:3], under(tabs[-4])))

# ---- B7 a tap on a row of the table, and on each bar of the histogram, picks its class
h, res, err = run(lambda h: [h.tap(150, 34 + 12 * r + 5) for r in range(10)] + [h.tap(150, 20), h.tap(150, 160)], seed=6)
picks = [note(p)[0].split(':')[0] for p in framed(h, 'Table:')[1:] if note(p)]
check('B7 a tap on each of the ten rows of the table picks its class (Class 15-17 to Class 42-44); a tap above or below the rows'
      ' picks nothing', err is None and picks[:10] == ['Class %d-%d' % (15 + 3 * r, 17 + 3 * r) for r in range(10)] and len(picks) == 10, picks)


def bars(pg_log):
    return [a for c, a in pg_log if c == 'RECT_P' and len(a) >= 6 and a[4] == 0x003CC8]


h = Harness(PROG, idle_key=4, home_minus=True, seed=7, app_data=apps())
h.max_screens = 400
h.execute('dscInit()')
clean(h); h.execute('DIMGROB_P(G1, 320, 240, #FFFFFFh)')
n0 = len(h.log); h.execute('dscHisto()')
lg = h.log[n0:]
rects = [a for c, a in lg if c == 'RECT_P' and a[0] == 'G1' or (c == 'RECT_P')]
bar_r = [a for a in rects if len(a) >= 7 and a[2] < 160 and a[4] == 160]
top_ = h.execute('dscHTop()')
F_ = G(h, 'dscFq')
heights = [160 - a[2] for a in bar_r]
want_h = [int(f_ / top_[0] * 130 + 0.5) for f_ in F_ if f_ > 0]
cont = all(bar_r[i_][3] == bar_r[i_ + 1][1] for i_ in range(len(bar_r) - 1))
taps_ok = []
for j, a in enumerate(bar_r):
    xm = (a[1] + a[3]) / 2
    S(h, 'dscPk', 0.0); S(h, 'dscView', 2.0)
    h.execute('dscTap(%r, 100)' % float(xm)); clean(h)
    taps_ok.append(int(G(h, 'dscPk')) == j + 1)
check('B8 the histogram: one bar a class, side by side, each as tall as its count on an axis to %d in steps of %d (heights %s'
      ' pixels, as counted here); a tap at the middle of each bar picks that class' % (top_[0], top_[1], heights),
      len(bar_r) == 10 and heights == want_h and cont and all(taps_ok) and top_[0] >= max(F_) and top_[1] >= 1, (heights, want_h, cont, taps_ok))

# ---- B9 the ogive: Up and Down move the marker by one percent, a drag sets it from the height of the finger
h, res, err = run(lambda h: h.tap(*K3).press('Up', 'Up', 'Down').drag([(150, 100), (150, 60), (150, 40)]).press('Down'), seed=8)
og = framed(h, 'Ogive:')
ps_ = [int(under(p)[0].split(' ')[0][1:]) for p in og if under(p)]
want_ps = [50, 51, 52, 51, round((160 - 100) / 130 * 100), round((160 - 60) / 130 * 100), round((160 - 40) / 130 * 100)]
check('B9 on the ogive Up and Down move the red marker one percent at a time (50, 51, 52, 51), and a finger dragged up the plot'
      ' sets it from its height, (160 %s y)/130 of 100%% (y 100, 60, 40: %s); Down after it goes one less' % (MINUS, want_ps[4:]),
      err is None and ps_[:len(want_ps)] == want_ps and ps_[-1] == want_ps[-1] - 1, (ps_, want_ps))

# ---- B10 page 4: Up and Down move the pick round its rows; a tap picks a row, a second tap (or Enter) opens its work
sps = []
for k_ in range(1, 17):
    h, res, err = run(lambda h: h.tap(*K4).press(*(['Up'] * 3)).press(*(['Down'] * k_)), seed=9, keep=False)
    sps.append(int(G(h, 'dscSP')))
want_sp = [((10 - 1 + k_) % 11) + 1 for k_ in range(1, 17)]
check('B10 on page 4 Up and Down move the picked row round its 11 rows: from row 2, Up three times reaches row 10 (2, 1, 11, 10),'
      ' and Down from there goes 11, 1, 2 and on round (%s)' % ', '.join(str(x) for x in sps),
      sps == want_sp, (sps, want_sp))


def work_pages(h): return [p for p in h.pages if p.func == 'dscPgEnd' and title(p).startswith('How ')]


def line_at(pg, y): return [t.text for t in pg.texts if t.x == 12 and t.y == y]


# every row's work: Enter on rows 2 to 6, 8, 9 opens a page; rows 1, 7, 10, 11 a box
h, res, err = run(lambda h: h.tap(*K4).press('Up').press('Enter')                       # row 1: n
                  .press('Down', 'Enter').tap(160, 120)                                  # row 2: the mean
                  .press('Down', 'Enter').tap(160, 120)                                  # row 3: the median
                  .press('Down', 'Enter').tap(160, 120)                                  # row 4: the mode
                  .press('Down', 'Enter').tap(160, 120)                                  # row 5: Q1
                  .press('Down', 'Enter').tap(160, 120)                                  # row 6: Q3
                  .press('Down', 'Enter')                                                # row 7: the IQR
                  .press('Down', 'Enter').tap(160, 120)                                  # row 8: s
                  .press('Down', 'Enter').tap(160, 120)                                  # row 9: s squared
                  .press('Down', 'Enter', 'Down', 'Enter'), seed=10)                     # rows 10, 11
wp = work_pages(h)
st_ = G(h, 'dscST')
bx = boxes(h)
want_t = ['How the mean comes from the table', 'How the median comes from the table', 'How the mode comes from the table',
          'How Q1 comes from the table', 'How Q3 comes from the table', 'How s comes from the table', 'How s comes from the table']
want_bx = ['n is the number of values, and the counts of the 10 classes add up to 432.',
           'From the table, IQR = Q3 %s Q1 = %s %s %s = %s, with Q1 and Q3 as page 4 shows them.' % (MINUS, st_[15], MINUS, st_[12], st_[18]),
           'From the raw values, IQR = Q3 %s Q1 = %s %s %s = %s.' % (MINUS, st_[16], MINUS, st_[13], st_[19]),
           'The classes run from 14.5 to 44.5, so the values span 30 at most.', 'The raw values run from 17 to 44, a range of 27.',
           "Sheppard's correction: s = %s(s%s %s w%s/12) = %s(%s %s 0.75) = %s.  It suits measurements more than counts."
           % (chr(8730), chr(178), MINUS, chr(178), chr(8730), st_[24], MINUS, st_[30])]
check('B11 on page 4 Enter opens each row\'s work: a page for the mean, the median, the mode, Q1, Q3, s and s squared (%s), and a'
      ' box for n, two for the IQR and two for the range (the table\'s and the raw values\'), and one for Sheppard\'s correction, each'
      ' box\'s numbers those of page 4' % '; '.join(sorted(set(want_t))),
      err is None and [title(p) for p in wp] == want_t and bx == want_bx, ([title(p) for p in wp], bx, want_bx))


def chain_problems(pg, st_, n_, f_=None, C_=None, mk_=None):
    """the arithmetic a student can check on a work page, from the page itself, and each number against the table"""
    out = []
    T = texts(pg)
    t0 = title(pg)
    Q = lambda v, d: v.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    para = ' '.join(t.text for t in pg.texts if t.color == 0 and t.x == 12)
    if t0 == 'How the mean comes from the table':
        ln = next(t for t in T if t.startswith('  = ') and ' / ' in t and '(' not in t)
        s_, rest = ln[4:].split(' / ')
        nn_, m_ = rest.split(' = ')
        if Q(num(s_) / num(nn_), ndec(m_)) != num(m_): out.append(('mean', ln))
        if m_ != st_[3]: out.append(('mean is page 4\'s', m_, st_[3]))
        if f_:
            lt = next(t for t in T if t.startswith('  = ('))
            want_ = '  = (%s %s %s + %s %s %s + ... + %s %s %s) / %s' % (I(f_[0]), chr(215), vref(mk_[0]), I(f_[1]), chr(215), vref(mk_[1]),
                                                                    I(f_[-1]), chr(215), vref(mk_[-1]), I(n_))
            if lt != want_: out.append(('mean terms', lt, want_))
            if num(s_) != sum(Decimal(int(a)) * Decimal(repr(b)) for a, b in zip(f_, mk_)): out.append(('sum of f x m', s_))
    elif t0.startswith('How s comes'):
        l2 = next(t for t in T if t.startswith('s%s = ' % chr(178)) and ' / ' in t and t.count(' = ') == 2)
        a_, b_ = l2.split(' = ')[1].split(' / ')
        v_ = l2.split(' = ')[2]
        if Q(num(a_) / num(b_), ndec(v_)) != num(v_): out.append(('s squared', l2))
        if num(b_) != n_ - 1: out.append(('n - 1', b_))
        l3 = next(t for t in T if t.startswith('s = %s' % chr(8730)))
        v2, s2 = l3[5:].split(' = ')
        if Q(num(v2).sqrt(), ndec(s2)) != num(s2): out.append(('s', l3))
        if v_ != st_[24] or s2 != st_[21] or v2 != v_: out.append(('s is page 4\'s', v_, s2))
    elif t0 == 'How the mode comes from the table':
        ld = next(t for t in T if t.startswith('d' + chr(8321)))
        m1 = re.match(r'd. = ([0-9,]+) %s ([0-9,]+) = ([0-9,]+),   d. = ([0-9,]+) %s ([0-9,]+) = ([0-9,]+)' % (MINUS, MINUS), ld)
        if not m1 or num(m1.group(1)) - num(m1.group(2)) != num(m1.group(3)) or num(m1.group(4)) - num(m1.group(5)) != num(m1.group(6)):
            out.append(('d1, d2', ld))
        ln = next(t for t in T if t.startswith('  = ') and t.count(' = ') == 2)
        L_, x_ = ln.split(' = ')[-1].split(' + ')
        r_ = T[T.index(ln) + 1][4:]
        if Q(num(L_) + num(x_), ndec(r_)) != num(r_): out.append(('mode L + x', ln, r_))
        if st_[9] != 'tie' and r_ != st_[9]: out.append(('mode is page 4\'s', r_, st_[9]))
        dd_ = re.search(r'= [0-9.,]+ \+ ([0-9,]+)/([0-9,]+) %s ([0-9.,]+) = ' % chr(215), ln)
        if dd_ and abs(Decimal(int(num(dd_.group(1)))) / Decimal(int(num(dd_.group(2)))) * num(dd_.group(3)) - num(x_)) > Decimal(1).scaleb(-ndec(x_)) / 2:
            out.append(('mode step', ln))
    else:
        ln = next(t for t in T if t.startswith('  = ') and ' + ' in t and '(' not in t)
        L_, x_ = ln[4:].split(' = ')[0].split(' + ')
        r_ = ln[4:].split(' = ')[1]
        if Q(num(L_) + num(x_), ndec(r_)) != num(r_): out.append(('L + x', ln))
        lf = next(t for t in T if t.startswith('  = ') and '(' in t)
        m2 = re.match(r'  = ([%s0-9.,]+) \+ \(([0-9.,]+) %s ([0-9,]+)\)/([0-9,]+) %s ([0-9.,]+)$' % (MINUS, MINUS, chr(215)), lf)
        if not m2: out.append(('formula line', lf))
        else:
            x_want = (num(m2.group(2)) - num(m2.group(3))) / num(m2.group(4)) * num(m2.group(5))
            if abs(x_want - num(x_)) > Decimal(1).scaleb(-ndec(x_)) / 2: out.append(('step', lf, x_))
            mt = re.search(r'n %s ([0-9]+)/100 = ([0-9,]+) %s ([0-9]+)/100 = ([0-9.,]+)\.' % (chr(215), chr(215)), para)
            if not mt or num(mt.group(2)) != n_ or num(mt.group(2)) * num(mt.group(1)) / 100 != num(mt.group(4)) or mt.group(4) != m2.group(2):
                out.append(('n p/100', para[:120]))
            mc = re.search(r'where ([0-9,]+) values? li\w+ below it \(C\) and ([0-9,]+) (?:are|is) in it \(f\)', para)
            if not mc or mc.group(1) != m2.group(3) or mc.group(2) != m2.group(4): out.append(('C and f', para[-160:]))
            elif f_ and not any(I(C_[j - 1] if j > 0 else 0) == mc.group(1).replace(',', ',') and I(f_[j]) == mc.group(2) for j in range(len(f_))):
                out.append(('C and f in the table', mc.group(0)))
        want_r = {'How the median': st_[6], 'How Q1': st_[12], 'How Q3': st_[15]}
        for k_, v_ in want_r.items():
            if t0.startswith(k_) and r_ != v_: out.append(('is page 4\'s', r_, v_))
    return out


chp = []
for p in wp: chp += chain_problems(p, st_, 432, [int(x) for x in G(h, 'dscFq')], [int(x) for x in G(h, 'dscC')], list(G(h, 'dscMk')))
check('B12 every work page\'s arithmetic checks from the page itself: the sum of f %s m over n gives the mean shown, L + the step'
      ' gives the median, Q1, Q3 and the mode shown, the sum of squares over (n %s 1) gives s%s shown and its root gives s; and each'
      ' result is the number on page 4' % (chr(215), MINUS, chr(178)), not chp, chp)

# taps on page 4: once picks, twice opens the work
h, res, err = run(lambda h: h.tap(*K4).tap(100, 34 + 12 * 4 + 5).tap(100, 34 + 12 * 4 + 5).tap(160, 120).tap(100, 34 + 12 * 12), seed=11)
check('B13 on page 4 a tap on a row picks it (row 5, Q1), a second tap on it opens its work (How Q1 comes from the table), and a'
      ' tap below the rows does nothing', err is None and [title(p) for p in work_pages(h)] == ['How Q1 comes from the table'],
      [title(p) for p in work_pages(h)])

# ---- B14 the data menu: the Rossi lists, My list and its refusals, My table and its refusals
h, res, err = run(lambda h: h.tap(*K5).choose(2).tap(*K5).choose(3).tap(*K5).choose(1), seed=12)
nts = [note(p)[0] for p in framed(h, 'Table:') if note(p)]
check('B14 Data loads each Rossi list with Sturges\' rule and says so: the prior convictions in 10 classes of width 2, the weeks'
      ' to re-arrest of the 114 men in 7 of width 8, and the ages again',
      err is None and nts == ['Rossi: prior convictions: 432 men, 10 classes (Sturges\' rule).',
                              'Rossi: weeks to re-arrest: 114 men, 7 classes (Sturges\' rule).',
                              'Rossi: age at release: 432 men, 10 classes (Sturges\' rule).'], nts)
h, res, err = run(lambda h: h.tap(*K5).choose(4), seed=13)
check('B15 My list with no list holding numbers says so and changes nothing',
      err is None and boxes(h) == ['No list of C0-C9 or D0-D9 holds numbers yet (DataLoad can put your data there), so nothing was changed.']
      and res.startswith('DescribeLab: Rossi: age at release'), boxes(h))
big = [1e9 + i / 1000 for i in range(5)]
h, res, err = run(lambda h: h.tap(*K5).choose(4, 0).tap(*K5).choose(4, 2).tap(*K5).choose(4, 1), seed=14,
                  app={'C3': [1e50, 2.], 'D1': [3.5, 4.25, 4.0, 2.0], 'D5': big})
ch_ = [c for c in h.chooses if c.title == 'Which list holds the data?']
check('B16 My list offers every list that holds numbers ("D1: 4 numbers", "D5: 5 numbers"), leaves out one that holds 1E50 or'
      ' more with a sentence, refuses values too close together for 12 digits, and takes D1 (Esc at the menu changes nothing)',
      err is None and [list(c.items) for c in ch_] == [['D1: 4 numbers', 'D5: 5 numbers']] * 3
      and 'C3 holds a number of 1E50 or more, which is too large to square, so DescribeLab leaves C3 out.' in boxes(h)
      and "D5's values lie too close together for 12 digits to tell them apart (a spread below a hundred-millionth of their size), so nothing was changed." in boxes(h)
      and res.startswith('DescribeLab: List D1, ') and G(h, 'dscU') == 0.01 and G(h, 'dscN') == 4,
      ([list(c.items) for c in ch_], boxes(h), res))
import copy  # noqa: E402


def mutated(pg):
    """the page with the last digit of its last result changed: the chain check must catch it"""
    q = copy.deepcopy(pg)
    c_ = [t for t in q.texts if t.text.startswith('  = ') or t.text.startswith('s = ' + chr(8730))]
    t = c_[-1]
    i_ = max(i for i, ch in enumerate(t.text) if ch.isdigit())
    t.text = t.text[:i_] + str((int(t.text[i_]) + 1) % 10) + t.text[i_ + 1:]
    return q


caught = [bool(chain_problems(mutated(p), st_, 432, [int(x) for x in G(h, 'dscFq')], [int(x) for x in G(h, 'dscC')], list(G(h, 'dscMk'))))
          for p in work_pages(run(lambda h: h.tap(*K4).press('Enter').tap(160, 120).press('Down', 'Enter').tap(160, 120).press('Down', 'Enter')
                                   .tap(160, 120).press('Down', 'Enter').tap(160, 120).press('Down', 'Enter').tap(160, 120)
                                   .press('Down', 'Down', 'Enter').tap(160, 120), seed=10, keep=False)[0])]
check('B12a the check of B12 can fail: with the last digit of each work page\'s result changed by one, it reports every one of'
      ' the %d pages' % len(caught), caught and all(caught), caught)

# ---- B17 My table: every refusal, Esc at both menus, then a table, and what its classes refuse
TB_OK = {'D2': [24.5, 34.5, 44.5, 54.5], 'D3': [3., 7., 12., 5.]}
cases = [
    ({'D2': [5.]}, None, ['A table needs two lists of 2 to 40 numbers in C0-C9 or D0-D9: the class marks in one and the counts in the other.  Nothing was changed.']),
    ({'D2': [30., 20., 10.], 'D3': [1., 2., 3.]}, (1, 1), ['The marks in D2 must rise from one class to the next, so nothing was changed.']),
    ({'D2': [10., 20., 35.], 'D3': [1., 2., 3.]}, (1, 1), ['The marks in D2 must rise by one width, 10, from each class to the next, so nothing was changed.']),
    ({'D2': [1e9, 1e9 + 5, 1e9 + 10], 'D3': [1., 2., 3.]}, (1, 1), ['The marks in D2 lie too close together for 12 digits to tell apart, so nothing was changed.']),
    ({'D2': [10., 20., 30.], 'D3': [1., -2., 3.]}, (1, 1), ['The counts in D3 must be whole numbers from 0 to 100,000, so nothing was changed.']),
    ({'D2': [10., 20., 30.], 'D3': [1., 2.5, 3.]}, (1, 1), ['The counts in D3 must be whole numbers from 0 to 100,000, so nothing was changed.']),
    ({'D2': [10., 20., 30.], 'D3': [1., 100001., 3.]}, (1, 1), ['The counts in D3 must be whole numbers from 0 to 100,000, so nothing was changed.']),
    ({'D2': [10., 20., 30.], 'D3': [0., 0., 0.]}, (1, 1), ['The counts in D3 are all 0, so nothing was changed.']),
    ({'D2': [10., 20., 30.], 'D3': [1., 2.]}, (1,), ['No other list holds 3 numbers, as D2 does, so nothing was changed.']),
    (TB_OK, (0,), []), (TB_OK, (1, 0), []),
]
rows_ = []
for app_, ch, want in cases:
    h, res, err = run(lambda h: h.tap(*K5).choose(5, *(ch or ())), seed=15, app=app_)
    rows_.append((err is None and boxes(h) == want and res.startswith('DescribeLab: Rossi: age at release'), boxes(h), want))
h, res, err = run(lambda h: h.tap(*K5).choose(5, 1, 1).press('Plus', 'Minus', 'Left', 'Right').tap(*K6).choose(1).tap(*K6).choose(2)
                  .tap(*K4).tap(*K3), seed=16, app=TB_OK)
nts = [note(p)[0] for p in h.pages[1:] if note(p)]
check('B17 My table refuses, each with its sentence and nothing changed: fewer than two lists of 2 to 40 numbers, marks that do not'
      ' rise, marks that do not rise by one width, marks too close for 12 digits, counts below 0, not whole or above 100,000, counts'
      ' all 0, and no other list as long as the marks; Esc at either menu changes nothing',
      all(r_[0] for r_ in rows_), [r_[1:] for r_ in rows_ if not r_[0]])
check('B18 a table of marks 24.5 to 54.5 and counts 3, 7, 12, 5 is read as "Table D2, D3", 4 classes of width 10, n = 27; + and %s,'
      ' the arrows and Sturges\' rule leave its classes alone and say why, the class form says it cannot change them, and page 4'
      ' and the ogive show the table alone' % MINUS,
      err is None and res == 'DescribeLab: Table D2, D3, 4 classes of width 10; see DSC_M, DSC_F'
      and nts[:6] == ['Your table: 4 classes of width 10, n = 27.', "A table's marks fix its classes, so + and %s leave them alone." % MINUS,
                      "A table's marks fix its classes, so + and %s leave them alone." % MINUS, "A table's marks fix its classes, so the arrows leave them alone.",
                      "A table's marks fix its classes, so the arrows leave them alone.", "A table's marks fix its classes, so Sturges' rule leaves them alone."]
      and boxes(h) == ["A table's classes are set by its marks, so they cannot be changed here."]
      and at(framed(h, 'Statistics:')[-1], 232 - twref('Raw values'), 22) == []
      and under(framed(h, 'Ogive:')[-1])[1] == 'A table has no raw values to set beside it.', (res, nts, boxes(h)))

# ---- B19 the class form, for data with a unit: Cancel, every refusal, and a change
def cf(a, w): return {'cfA': float(a), 'cfW': float(w)}


h, res, err = run(lambda h: h.tap(*K6).choose(1).answer(CANCEL)
                  .tap(*K6).choose(1).answer(cf(15, 0)).tap(*K6).choose(1).answer(cf(15, 271)).tap(*K6).choose(1).answer(cf(15, 2.5)).tap(*K6).choose(1).answer(cf(15.5, 3))
                  .tap(*K6).choose(1).answer(cf(18, 3)).tap(*K6).choose(1).answer(cf(14, 3)).tap(*K6).choose(1).answer(cf(14, 4)), seed=17)
fm = [i for i in h.inputs]
check('B19 Menu, Classes: first and width opens a form "The classes" with "First limit:" and "Width:" (help: the first class\'s'
      ' lower limit; a whole multiple of the unit, 1), filled with the classes in use; Cancel changes nothing; it refuses a width of'
      ' 0, a width of 271 (above ten times the range, 270), a width of 2.5, a lower limit of 15.5, and lower limits of 18 and 14 for width 3 (the first class must hold 17), each'
      ' with its sentence (the last two in two boxes, the reason and then the limits); and takes 14 with width 4',
      err is None and fm and fm[0].title == 'The classes' and list(fm[0].labels) == ['First limit:', 'Width:']
      and list(fm[0].helps) == ["The first class's lower limit", 'A whole multiple of the unit, 1']
      and boxes(h) == ['The width must be above 0, so the classes were not changed.',
                       'The classes were not changed, because one class of width 270 can already hold every value, and a wider one shows nothing more.',
                       "The width must be a whole multiple of the data's unit, 1, so the classes were not changed.",
                       "The lower limit must be a whole multiple of the data's unit, 1, so the classes were not changed.",
                       'The classes were not changed, because the first class must hold the least value, 17.',
                       'With width 3, its lower limit must then be from 15 to 17.',
                       'The classes were not changed, because the first class must hold the least value, 17.',
                       'With width 3, its lower limit must then be from 15 to 17.']
      and res == 'DescribeLab: Rossi: age at release, 8 classes of width 4; see DSC_M, DSC_F'
      and note(framed(h, 'Table:')[-1]) == ['Width 4: 8 classes, the first 14-17.'], (boxes(h), res, [(i.title, i.labels, i.helps) for i in fm[:1]]))
# the 40-class cap, and the form for finer data
wide = [float(rng.randint(0, 1000)) for _ in range(200)] + [0., 1000.]
fine = [round(rng.gauss(50, 10), 5) for _ in range(100)]
mnf = min(fine)
h, res, err = run(lambda h: h.tap(*K5).choose(4, 1).tap(*K6).choose(1).answer(cf(0, 10)).tap(*K6).choose(1).answer(cf(0, 26))
                  .tap(*K5).choose(4, 2).tap(*K6).choose(1).answer(cf(mnf + 1, 5)).tap(*K6).choose(1).answer(cf(math.floor(mnf), 5)), seed=18,
                  app={'D1': wide, 'D2': fine})
fm = h.inputs
wmin_f = None
check('B20 a width that could give more than 40 classes is refused with the narrowest width that keeps them to 40 (for 0 to'
      ' 1,000, 26, which is then taken); for finer data the form asks for the "First start:" (help: its lower boundary; above 0, 40 classes at'
      ' most), refuses a start above the least value with the range it may take, in a second box, and takes one below it',
      err is None and boxes(h)[0] == 'The classes were not changed, because that width can give more than 40 classes, while a width of 26 or more keeps them to 40 at most.'
      and list(fm[2].labels) == ['First start:', 'Width:'] and list(fm[2].helps) == ["The first class's lower boundary", 'Above 0; 40 classes at most']
      and boxes(h)[1:] == ['The classes were not changed, because the first class must hold the least value, %s.' % vref(mnf),
                           'With width 5, it must then start above %s and at %s at most.' % (vref(mnf - 5), vref(mnf))]
      and res.startswith('DescribeLab: List D2, ') and res.endswith('of width 5; see DSC_M, DSC_F')
      and G(h, 'dscL1') == math.floor(mnf), (boxes(h), res, [(i.labels, i.helps) for i in fm]))

# ---- B21 Sturges' rule from the menu, the percent form, Quit
h, res, err = run(lambda h: h.press('Plus', 'Plus').tap(*K6).choose(2).tap(*K6).choose(3).answer(CANCEL).tap(*K6).choose(3).answer({'pfP': 0.})
                  .tap(*K6).choose(3).answer({'pfP': 100.}).tap(*K6).choose(3).answer({'pfP': 2.5}).tap(*K6).choose(3).answer({'pfP': 90.})
                  .tap(*K6).choose(5), seed=19)
og = framed(h, 'Ogive:')
check('B21 Menu, Classes by Sturges\' rule puts the classes back ("Sturges\' rule: 10 classes of width 3."); A percent for the ogive'
      ' opens "Percent:" (a whole number from 1 to 99), Cancel changes nothing, 0, 100 and 2.5 are refused with a sentence, and 90'
      ' moves the marker and shows the ogive; Quit ends the program',
      err is None and any(note(p) == ["Sturges' rule: 10 classes of width 3."] for p in h.pages)
      and boxes(h) == ['The percent is a whole number from 1 to 99, so the marker was not moved.'] * 3
      and og and under(og[-1])[0].startswith('P90 = ') and res.endswith('10 classes of width 3; see DSC_M, DSC_F')
      and [i.title for i in h.inputs] == ['A percent for the ogive'] * 5 and list(h.inputs[0].labels) == ['Percent:'],
      (boxes(h), [under(p) for p in og], res))

# ---- B22 the help: eight pages from the menu, a key or a tap for the next, Esc to leave
HELPT = ['What it does', 'Classes', 'The frequency table', 'Histogram and polygon', 'The ogive', 'Statistics from a table',
         'Grouped against raw', 'The data, and the idea']
hp_ = lambda h: [p for p in h.pages if p.func == 'dscPgEnd' and title(p).startswith('DescribeLab help')]
h, res, err = run(lambda h: h.tap(*K6).choose(4).press('Enter').tap(100, 100).press('Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter')
                  .tap(*K6).choose(4).press('Enter', 'Esc'), seed=20)
pp = hp_(h)
want_h = ['DescribeLab help %d/8: %s' % (k, HELPT[k - 1]) for k in (1, 2, 3, 4, 5, 6, 7, 8, 1, 2)]
check('B22 Help, from the menu, shows the eight pages in order (%s), a key or a tap for the next, each with "k/8, tap or key = next'
      ' page, Esc = back" at its foot, and goes back to the program after the eighth; Esc leaves at once (page 2)' % '; '.join(HELPT),
      err is None and [title(p) for p in pp] == want_h
      and all(at(p, 12, 220) == ['%d/8, tap or key = next page, Esc = back' % int(title(p).split(' ')[2].split('/')[0])] for p in pp),
      ([title(p) for p in pp], [at(p, 12, 220) for p in pp][:2]))

# ---- B23 Esc ends the program from every page, and Enter opens the menu from pages 1 to 3
for kk, pre in ((K1, 'Table:'), (K2, 'Histogram:'), (K3, 'Ogive:'), (K4, 'Statistics:')):
    h, res, err = run(lambda h: h.tap(*kk).press('Esc'), seed=21, keep=False)
    rows_.append(('esc', err is None and res.startswith('DescribeLab: Rossi: age at release') and title(h.pages[-1]).startswith(pre)))
h, res, err = run(lambda h: h.tap(*K2).press('Enter').choose(0).tap(*K3).press('Enter').choose(0), seed=22)
check('B23 Esc ends the program from each of the four pages, and Enter opens the menu from pages 1 to 3 (on page 4 it opens the'
      ' picked row\'s work, B11)', all(r_[1] for r_ in rows_ if r_[0] == 'esc') and [c.title for c in h.chooses] == ['DescribeLab'] * 2,
      [r_ for r_ in rows_ if r_[0] == 'esc'])


# ---- B24 what the program returns, in the Program Catalog's box of five lines of about 26 characters
def box_lines(name, res_, width=26):
    out, cur = [], ''
    for w_ in ('%s "%s"' % (name, res_)).split(' '):
        if cur and len(cur) + 1 + len(w_) > width: out.append(cur); cur = w_
        else: cur = (cur + ' ' + w_) if cur else w_
    return out + [cur]


lres = ['DescribeLab: Rossi: weeks to re-arrest, 40 classes of width 2.5; see DSC_M, DSC_F']
for nm_ in ('Table C0, D9', 'List D9'):
    for wt_ in ('1.23456789012E%s15' % MINUS, '0.00000123456789', '123,456,789,012', '1.23456789012E15'):
        lres.append('DescribeLab: %s, 40 classes of width %s; see DSC_M, DSC_F' % (nm_, wt_))
bls = [box_lines('DescribeLab_beta_ver01', r_) for r_ in lres]
check('B24 the longest lines DescribeLab can return, the longest name with 40 classes and a width of 12 significant digits (%d'
      ' lines, the longest %r) fit the five lines of the Program Catalog\'s box at 26 characters, under the name'
      ' DescribeLab_beta_ver01 (%s lines)' % (len(lres), max(lres, key=len), ', '.join(str(len(b_)) for b_ in bls)),
      all(len(b_) <= 5 for b_ in bls), bls)


# ======================================================================================== D: layout
print('==== D: layout over every screen drawn in part B, and over the rarer screens drawn here', flush=True)


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


def every_page(h):
    """every page and work page of the data in use: the four pages at each width the - key reaches and at the widest, every
    row's work, a pick on the table and the histogram, the ogive at 1% and 99%"""
    h.tap(*K1).press('Down').tap(*K2).press('Down').tap(*K3).press('Up').tap(*K4)
    h.press('Up').press('Enter').press('Down', 'Enter').tap(160, 120).press('Down', 'Enter').tap(160, 120).press('Down', 'Enter').tap(160, 120)
    h.press('Down', 'Enter').tap(160, 120).press('Down', 'Enter').tap(160, 120).press('Down', 'Enter').press('Down', 'Enter').tap(160, 120)
    h.press('Down', 'Enter').tap(160, 120).press('Down', 'Enter', 'Down', 'Enter')
    for _ in range(6):
        h.press('Minus').tap(*K1).press('Up').tap(*K2).press('Up').tap(*K3).tap(*K4).press('Enter').tap(160, 120)
    for _ in range(14): h.press('Plus')
    h.tap(*K1).tap(*K2).tap(*K3).tap(*K4).tap(*K6).choose(3).answer({'pfP': 1.}).tap(*K6).choose(3).answer({'pfP': 99.})


# the help pages, and the four pages and the work pages of every kind of data
run(lambda h: h.tap(*K6).choose(4).press(*(['Enter'] * 8)), seed=80)
for app_, pick in (({}, None), ({'D1': [float(rng.randint(10 ** 8, 10 ** 8 + 500)) for _ in range(200)]}, 1),
                   ({'D1': [float('%.6e' % rng.uniform(-1e30, 1e30)) for _ in range(50)]}, 1),
                   ({'D1': [float('%.5e' % rng.uniform(1e-15, 9e-15)) for _ in range(60)]}, 1),
                   ({'D1': [round(rng.gauss(-20, 7), 6) for _ in range(300)]}, 1),
                   ({'D1': [float(rng.randint(-10 ** 11, 10 ** 11)) for _ in range(100)]}, 1),
                   ({'D1': [99999.9999 - rng.randint(0, 10 ** 6) / 10000 for _ in range(400)]}, 1),
                   ({'D1': [7.]}, 1), ({'D1': [5.] * 20}, 1), ({'D1': [1., 2.]}, 1),
                   ({'D1': [float(rng.randint(0, 1000)) for _ in range(10000)]}, 1)):
    run(lambda h: (h.tap(*K5).choose(4, pick) if pick else None, every_page(h)), seed=81, app=app_)
for k_ in (2, 3, 1):
    run(lambda h: (h.tap(*K5).choose(k_), every_page(h)), seed=82)
for marks, counts in (TABLES[0], TABLES[4], ([round(-0.0005 + 0.00001 * j, 6) for j in range(40)], [float(j % 7) for j in range(40)]),
                      ([1e11 + 50 * j for j in range(12)], [100000.] * 12)):
    run(lambda h: (h.tap(*K5).choose(5, 1, 1), every_page(h)), seed=83, app={'D2': marks, 'D3': counts})
firm = []
for t, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d'
      ' different screens)' % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v_ in LF.clipped(OV.RECORDS).values() for x in v_))
cut = [(t, px(t, int(f)), w) for t, f, w in rep_ if px(t, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width'
      ' argument at the measured glyph widths)' % len(rep_), not cut, cut[:4])
_new = os.path.basename(PROG); _cut = sorted(set(t for t, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)'
      % (len(titles_), max(titles_, key=len), max(len(t) for t in titles_)),
      not _cut and len(titles_) >= 5 and max(len(t) for t in titles_) <= 31, _cut[:4])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t, f, w, px(t, f)) for t, f, w, x in dist if w is not None and px(t, f) > w]
off = [(t, f, x, px(t, f)) for t, f, w, x in dist if x + px(t, f) > 320 or x < 0]
unk = sorted(set(c_ for t, f, w, x in dist for c_ in unknown_glyphs(t)))
check('D4 every text drawn above (%d different ones, on %d runs of the whole program) is no wider than its width argument and ends'
      ' inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph used was measured there' % (len(dist), RUNS[0]),
      not over and not off and not unk and len(dist) > 1000, (over[:4], off[:4], unk))


import msgbox_fit_v1 as MF  # noqa: E402
msg_lines = MF.box_lines


allitems = set(i for c_ in ALLC for i in c_.items)
longi = sorted(i for i in allitems if len(i) > 30)
labs_ = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
msgs = sorted(set(ALLM), key=len)
long_m = [m_ for m_ in msgs if len(msg_lines(m_)) > 5]
check('D5 the dialogs: no menu item is longer than 30 characters (%d different items, the longest %d), and no menu has more than'
      ' eight but the list menus, which hold up to 20 lists and scroll; no form label is longer than 14 characters (%d labels) and no'
      ' help line longer than 47 (%d lines, the longest %d); no form title is longer than 31 (%d different titles); every message'
      ' box seen fits the five lines a box shows, its words wrapped at 223 pixels as the calculator wraps them (tools/msgbox_fit_v1.py;'
      ' %d different messages, the longest %d characters in %d lines)'
      % (len(allitems), max(len(i) for i in allitems), len(labs_), len(helps), max(len(x) for x in helps), len(ititles), len(msgs),
         len(msgs[-1]), len(msg_lines(msgs[-1]))),
      not longi and all(len(c_.items) <= 8 or c_.title.startswith('Which list') for c_ in ALLC) and max(len(l) for l in labs_) <= 14
      and max(len(x) for x in helps) <= 47 and max(len(t) for t in ititles) <= 31 and not long_m,
      (longi, [l for l in labs_ if len(l) > 14], [x for x in helps if len(x) > 47], long_m[:3]))
hl = [(t.text, px(t.text, 1)) for p in ALLPAGES if p.func == 'dscPgEnd' for t in p.texts if t.x == 12 and 30 <= t.y < 220]
check('D6 every line of the help and of the work pages fits the page: %d different lines, the widest %d pixels of the 296 its'
      ' TEXTOUT_P allows' % (len(set(hl)), max(w for _, w in hl)),
      len(set(hl)) > 150 and max(w for _, w in hl) <= 296, sorted(set(hl), key=lambda x: -x[1])[:3])
low = [(title(p), t.text, t.y) for p in ALLPAGES if p.func == 'dscPgEnd' for t in p.texts if t.x == 12 and 205 < t.y < 220]
check('D7 no line of a help or work page runs into its foot: the lowest line ends above y = 220 (%d pages)' % sum(1 for p in ALLPAGES if p.func == 'dscPgEnd'),
      not low, low[:3])
check('D8 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
check('D9 no STRING call in any run above fell into the calculator\'s scientific form (below 10^-d, or from 10^12 up), which'
      ' writes its own small E: the harness logs every one (h.sci_strings)', not SCI, SCI[:4])
YEARS = {'1926', '1980', '1995', '2000', '2026'}
alltexts = set(t.text for p in ALLPAGES for t in p.texts) | set(ALLM) | set(i for c_ in ALLC for i in c_.items)
nocomma = sorted(set((m_.group(0), t) for t in alltexts for m_ in re.finditer(r'(?<![\d.,E' + MINUS + r'])\d{4,}(?!\d)', t)
                     if m_.group(0) not in YEARS))
check('D10 every number of 1,000 or more on a screen, in a box or in a menu has its commas (%d different texts read; the years'
      ' 1926, 1980, 1995, 2000 and 2026 are left alone)' % len(alltexts), not nocomma, nocomma[:5])

# ---- D11 every MSGBOX of the source, with its numbers at their widest
# the widest text each routine can give: dscV 12 digits, a sign and a power of ten of three digits; a number of page 4,
# 74 pixels of font 1 at most (99 pixels of the box's font); a count of 40 classes of 100,000; a list's name
WIDE = {'dscV': '-1.23456789012E-300', 'dscST': MINUS + '8,888,888,888', 'dscI': '4,000,000', 'dscKs': '40 classes',
        'dscLName': 'D5'}
NAMEV = {'dscMn': MINUS, 'dscSq': chr(8730), 'dscSp2': chr(178), 'mlS': 'D5', 'mtS': 'D5', 'mtT': 'D5'}


def split_top(e):
    out, cur, dep, q = [], '', 0, False
    for c_ in e:
        if c_ == '"': q = not q
        if not q and c_ == '(': dep += 1
        if not q and c_ == ')': dep -= 1
        if not q and dep == 0 and c_ == '+': out.append(cur.strip()); cur = ''; continue
        cur += c_
    return out + [cur.strip()]


def assigned(var):
    return [e_ for e_ in re.findall(r'\b' + var + r' := (.*?);\s*(?:END;|$|\n)', SRC, re.M) if e_.strip() != '""']


def widest(expr, unknown):
    alts = ['']
    for tok in split_top(expr):
        if tok.startswith('"') and tok.endswith('"'): opts = [tok[1:-1]]
        elif re.match(r'^(\w+)\(', tok) and re.match(r'^(\w+)\(', tok).group(1) in WIDE: opts = [WIDE[re.match(r'^(\w+)\(', tok).group(1)]]
        elif tok in NAMEV: opts = [NAMEV[tok]]
        elif tok in ('cfS', 'cfS2', 'mtA'): opts = [w_ for e_ in assigned(tok) for w_ in widest(e_, unknown)]
        else: unknown.append(tok); opts = ['?']
        alts = [a_ + o_ for a_ in alts for o_ in opts]
    return alts


unknown, wide_msgs = [], []
for e_ in re.findall(r'MSGBOX\((.*?)\);', SRC):
    wide_msgs += widest(e_, unknown)
long_w = [(m_, MF.box_lines(m_)) for m_ in wide_msgs if not MF.fits(m_)]
check('D11 every MSGBOX of the source (%d of them, %d sentences with the alternatives of the refusals) fits the five lines a box'
      ' shows with its numbers at their widest (a value of 12 digits with a sign and a power of ten of three digits, 147 pixels;'
      ' a number of page 4, 99 pixels): the longest takes %d lines' % (len(re.findall(r'MSGBOX\(', SRC)), len(wide_msgs),
                                                                       max(len(MF.box_lines(m_)) for m_ in wide_msgs)),
      not unknown and not long_w and len(wide_msgs) > 25, (unknown, long_w[:2]))
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
