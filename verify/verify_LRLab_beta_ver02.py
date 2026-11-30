#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_LRLab_beta_ver02.py -- checks LRLab beta ver02 (30 Nov 2026), the first program for the second volume of
Statisticles (forensic statistics): what a likelihood ratio is, for a measurement (two curves and the ratio of their
heights at the value seen) and for counted evidence (a type, such as a blood group), and what the ratio does to the
odds before the evidence.

Roger, 29 Nov 2026, of the plan for the second volume, which starts with this program: "this is beyond
awesome--let's get started!!!!!"  Beta ver02 (round 34) writes an LR and odds in full only below 10,000 and "1 in N"
only below 1,000,000, each from the number itself where LRLab has it, because a number worked out from logarithms keeps
about 9 of the calculator's 12 digits (verify/round33/digits12_lrlab.py); this script is beta ver01's with the checks of
those limits changed (A5, B24, B25) and a model of the calculator's 12 digits added (A9).

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, no "1 - CDF",
     the names, every MSGBOX that refuses says that nothing was changed, and every number that a comment or a help
     page claims (189 columns, 1,000 squares, eight help pages, the constants, Lucy's printed values beside the exact
     ones).
  A  arithmetic: the two heights and the LR against SciPy's normal log-density, from the centre of the curves out to
     a hundred million SDs; counted LRs against exact fractions; where the LR is 1 and where it is largest or smallest
     against mpmath at 50 digits; the chances after the evidence against mpmath from odds of 1 to 1E600 up to 1E600
     to 1; every text that a number becomes, read back and compared with the true value to half a unit of its last
     digit; the steps of the ladder of odds; the words of the ENFSI scale at each of its edges; the eight examples
     against exact arithmetic; and A9, a model of the calculator's 12 digits (Python's decimal module), in which no
     LR, odds or "1 in N" that LRLab writes has another last digit than the exact number's, but at an exact tie.  IN THE HARNESS NORMALD IS SCIPY'S OWN norm.pdf, so the curves agree with SciPy by
     construction; the numbers on the screens do not use NORMALD (they come from LRLab's own logarithms), and the
     calculator's own screens are read in verify/round32/.
  B  behaviour: every soft key, tap, and key on the three pages, every form with its Cancel and each of its
     refusals (nothing changes), every menu with its Esc, the drags, the eight examples, the eight help pages, the
     table of starting odds, the page of every number for both kinds of evidence, an LR of 0, an LR of exactly 1,
     an LR too large to draw, and the largest numbers that the forms take.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30; form
     labels, help lines, and titles; every message box in five lines (tools/msgbox_fit_v1.py), with its number at
     its widest; what the program returns inside the Program Catalog's box.

    python3 verify/verify_LRLab_beta_ver02.py            (about five minutes)
    python3 verify/verify_LRLab_beta_ver02.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, math, time, random, warnings
from fractions import Fraction as Fr
from decimal import Decimal
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines  # noqa: E402
import mpmath  # noqa: E402
from scipy import stats, optimize  # noqa: E402
mpmath.mp.dps = 50

PROG = os.path.join('candidates', 'LRLab_beta_ver02.txt')
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
LN10 = math.log(10)
T0 = time.time()


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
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


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


def fresh():
    """the program loaded and started (lrInit), for calling its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1)
    h.max_screens = 6000
    h.execute('lrInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS, RETS = [], [], [], [], [0], []
def boxes(h): return [m.text for m in h.msgboxes]


def run(script=None, seed=0):
    """a whole run of LRLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits, which leaves the ladder, a page, and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('LRLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def then(*fs):
    def go(h):
        for f in fs: f(h)
    return go


def pages(h, func): return [p for p in h.pages if p.func == func]
def last(h, func):
    p = pages(h, func)
    return p[-1] if p else None
def at(pg, x, y): return [t.text for t in pg.texts if t.x == x and t.y == y]
def one(pg, x, y):
    v = at(pg, x, y)
    return v[0] if len(v) == 1 else v
def alltext(pg): return [t.text for t in pg.texts]
def state(h): return tuple(G(h, n) for n in ('lrMode', 'lrMuP', 'lrSdP', 'lrMuD', 'lrSdD', 'lrX', 'lrKp', 'lrNp', 'lrK1', 'lrN1', 'lrK2', 'lrN2', 'lrPo', 'lrPoT'))


# ---------------------------------------------------------------- reading a number back from its text
NUMRE = re.compile(r'(-?)(\d+(?:\.\d+)?)(?:E(-?\d+))?$')


def num(s):
    """a number as LRLab writes it ("1,052", "0.05687", "3.16E15", "-2.07E-7" with the Prime's minus) -> (value as
    mpf, the unit in its last place)"""
    s = s.replace(',', '').replace(MINUS, '-').strip()
    m = NUMRE.match(s)
    if not m: return None
    mant = Decimal(m.group(2)); ex = int(m.group(3) or 0)
    dec = len(m.group(2).split('.')[1]) if '.' in m.group(2) else 0
    val = mpmath.mpf(str(mant)) * mpmath.mpf(10) ** ex
    if m.group(1): val = -val
    return val, mpmath.mpf(10) ** (ex - dec)


def close(s, true, slack=1.000001):
    """the text s shows the true value to within half a unit of its last digit"""
    r = num(s)
    if r is None: return False
    val, ulp = r
    return abs(val - mpmath.mpf(true)) <= ulp / 2 * slack


def sig_shown(s):
    """how many significant digits a text shows"""
    s = s.replace(',', '').replace(MINUS, '').replace('-', '').split('E')[0].replace('.', '').lstrip('0')
    return len(s)


# ---------------------------------------------------------------- references
def ref_heights(mp, sp, md, sd, x):
    """log10 of the two heights and of the LR, from SciPy's log-density"""
    a = stats.norm.logpdf(x, mp, sp) / LN10
    b = stats.norm.logpdf(x, md, sd) / LN10
    return a, b, a - b


def ref_cross(mp, sp, md, sd):
    """where the LR is 1, and its extreme, at 50 digits: ln LR = A u^2 + B u + C, u = x - mp"""
    mp, sp, md, sd = (mpmath.mpf(repr(float(v))) for v in (mp, sp, md, sd))
    D = mp - md
    A = 1 / (2 * sd ** 2) - 1 / (2 * sp ** 2)
    B = D / sd ** 2
    C = D ** 2 / (2 * sd ** 2) + mpmath.log(sd / sp)
    if A == 0:
        if D == 0: return (0,)
        u = -C / B
        return (3 if D > 0 else 4, mp + u)
    r = mpmath.sqrt(B ** 2 - 4 * A * C)
    u1, u2 = (-B - r) / (2 * A), (-B + r) / (2 * A)
    us = -B / (2 * A)
    ext = (C - B ** 2 / (4 * A)) / mpmath.log(10)
    return (1 if A < 0 else 2, mp + min(u1, u2), mp + max(u1, u2), mp + us, ext)


def ref_logp(l):
    """log10 of the chance O / (1 + O) for odds O = 10^l, at 50 digits"""
    l = mpmath.mpf(l)
    return l - mpmath.log10(1 + mpmath.mpf(10) ** l)


def words(lr):
    """the ENFSI scale (2015) as Aitken and Taroni give it (Handbook of Forensic Statistics, 2020, p. 21)"""
    if lr == 0: return 'Hp is ruled out by the evidence'
    if lr == 1: return 'no support for either account'
    side = 'Hp' if lr > 1 else 'Hd'
    v = lr if lr > 1 else 1 / lr
    for top, w in ((10, 'weak support for'), (100, 'moderate support for'), (1000, 'moderately strong support for'),
                   (10000, 'strong support for'), (1000000, 'very strong support for')):
        if v <= top: return w + ' ' + side
    return 'extremely strong support for ' + side


def box_lines(name, res, width=26):
    """what a program returns, as the Program Catalog's box shows it after a run: the name, the line in quotes, wrapped
    by words at 26 characters; the box has five lines (CICatcher on the Virtual Calculator, 15 Nov 2026)"""
    out, cur = [], ''
    for w in ('%s "%s"' % (name, res)).split(' '):
        if cur and len(cur) + 1 + len(w) > width: out.append(cur); cur = w
        else: cur = (cur + ' ' + w) if cur else w
    return out + [cur]


OV.install()             # text_overlap_v1 records every screen from here on, for part D

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
v01 = [l.strip()[:60] for l in lines if 'ver01' in l and not l.lstrip().startswith('//')]
check('S1 the first line is the pragma that every program carries; the header names LRLab beta ver02, its date and its verify script; the '
      'welcome page says "beta ver02"; and no line of code says ver01 (the first tour of beta ver02 on the Virtual Calculator found the '
      'welcome page still saying "beta ver01", 30 Nov 2026, 01:40)',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// LRLAB - beta ver02' in SRC and '// beta ver01 (29 Nov 2026): first version' in SRC
      and '// beta ver02 (30 Nov 2026): fewer digits written in full, and the LR' in SRC and 'verify_LRLab_beta_ver02.py checks every number' in SRC
      and 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, lrGRAY, 64);' in SRC and not v01, v01)
m = re.search(r'EXPORT LRLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of LRLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and no LOCAL stands inside an IF, a FOR or a WHILE' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, ', SRC)
check('S5 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields)' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 5 and sum(f.count('[0]') for f in fields) == 11 and all(re.fullmatch(r'(\{[A-Za-z0-9]+,\[0\]\},?)+', f) for f in fields), fields)
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF)', code)
ones = sorted(set(re.findall(r'\b1 - [A-Za-z0-9.]+', code)))
check('S6 no tail is worked out as 1 minus another (no "1 - <CDF>"); the only "1 - x" in the code count the decimals of a step and of a number, '
      'from its logarithm or from the number itself, or stand in the series of ln(1 + u) (lrLnR: u (1 - u (1/2 - ...))) (%s)' % ones,
      not bad and set(ones) <= {'1 - FLOOR', '1 - elK', '1 - lrK', '1 - lqU'} and '1 - lqU' in ones, (bad, ones))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
check('S7 only LRLab() and the list LR_VALS are EXPORTed; the other %d routines all begin with lr, none is spelled like the program\'s own name or like a built-in when case is ignored' % len(heads),
      exports == ['LR_VALS', 'LRLab'] and all(n.startswith('lr') for n in heads) and len(set(n.lower() for n in heads)) == len(heads)
      and 'lrlab' not in [n.lower() for n in heads] and not [n for n in heads if n.lower() in names_b], (exports, [n for n in heads if n.lower() in names_b]))
help_pages = re.findall(r'lrPage\("LRLab help (\d)/(\d): ([^"]+)"', SRC)
sq2pi = math.sqrt(2 * math.pi)
consts = {'0.399089934179': math.log10(sq2pi), '0.217147240952': 1 / (2 * LN10), '2.50662827463': sq2pi,
          '0.150514997832': math.log10(2) / 2, '0.849485002168': (math.log10(5) + 1) / 2}
cok = {c: (c in SRC and abs(float(c) - v) <= 0.5e-12 * max(1, abs(v)) * 1.0001) for c, v in consts.items()}
check('S8 the numbers that the comments claim: 189 columns (0 to 188) and two curves of them in one list of 378, 1,000 squares 40 across, '
      'eight help pages numbered 1/8 to 8/8, and the five constants to 12 digits: log10(root(2 pi)), 1/(2 ln 10), root(2 pi), and the '
      'two midpoints of the ladder\'s steps, log10(2)/2 and (log10(5) + 1)/2 (%s)' % ', '.join('%s %s' % (c, 'ok' if o else 'WRONG') for c, o in cok.items()),
      SRC.count('FOR bdI FROM 0 TO 188 DO') == 3 and 'MAKELIST(0, ivI, 1, 378, 1)' in SRC and 'MAKELIST(0, ivI, 1, 189, 1)' in SRC
      and 'FOR bcI FROM 0 TO 999 DO' in SRC and SRC.count('MOD 40') == 2 and SRC.count('IP(bcI / 40)') == 2
      and [(a, b) for a, b, c in help_pages] == [(str(i), '8') for i in range(1, 9)] and all(cok.values()), (help_pages, cok))
msgs = re.findall(r'MSGBOX\((.*?)\);', SRC)
check('S9 every MSGBOX (%d of them) refuses a typed value and says in the same box that nothing was changed' % len(msgs),
      len(msgs) == 9 and all(re.search(r'nothing was changed|Nothing was changed', mm) for mm in msgs), [mm[:80] for mm in msgs if 'othing was changed' not in mm])
# Lucy's printed values beside the exact ones (help page 8 and the comments of lrEx)
height = 10 ** ref_heights(181.6, 5.41, 177.5, 9.76, 185.5)[2]
pellets = 1 / ((5 / 29) * (11880 / 2154000))
shoe = Fr(2, 6) / Fr(34998, 97200000)
lucy_shoe = 97200000 / 34998
claims = {'rounds each step: 1.95': round(height, 2) == 1.95,
          'for the height (Lucy 1.97), 1,052 for the pellets (Lucy 1,070).': round(pellets) == 1052 and round(1 / (0.17 * 0.0055)) in (1069, 1070),
          'Lucy prints 2,777.3, which leaves out the': round(lucy_shoe, 1) == 2777.3,
          'P(E | Hp) = 1/3; the right LR is 925.8': Fr(2, 6) == Fr(1, 3) and round(float(shoe), 1) == 925.8,
          'which is 97,200,000 / 34,998 alone': round(lucy_shoe, 1) == 2777.3,
          'Lucy gives 0.057 / 0.029 = 1.97': round(0.057 / 0.029, 2) == 1.97, 'Lucy gives 1 / 0.683 = 1.464, and 1 / 0.063 = 15.87': round(1 / 0.683, 3) == 1.464 and round(1 / 0.063, 2) == 15.87}
check('S11 Lucy\'s printed LRs beside the exact ones, as help page 8 and the comments state them: the height %.4f (Lucy 1.97, from 0.057 / 0.029), '
      'the pellets %.1f (Lucy 1,070, from 0.17 x 0.0055), the shoe mark %.4f, where Lucy prints 2,777.3 = 97,200,000 / 34,998 = %.4f, which leaves out '
      'the top of the fraction, P(E | Hp) = 2/6 = 1/3 (Lucy 2005, p. 147, read on the page image); each claim stands in the source'
      % (height, pellets, float(shoe), lucy_shoe),
      all(c in SRC.replace('\n', ' ') or c in SRC for c in claims) and all(claims.values()), claims)

# lrZ2's comment: x and m split at their sixth decimal leave a difference of at most 11 digits, because no x on the chart and no mean
# is 100,000 or more from another (means and a typed x from -10,000 to 10,000, SDs up to 1,000, the chart 4 SDs and 4% beyond)
h12 = fresh(); reach = []
for mp_, sp_, md_, sd_, x_ in ((-10000, 1000, 10000, 1000, 0), (10000, 0.0001, 10000, 0.0001, -10000), (-10000, 0.0001, -10000, 0.0001, 10000),
                               (10000, 1000, -10000, 0.0001, -10000), (0, 1000, 0, 1000, 10000)):
    S(h12, 'lrMuP', mp_); S(h12, 'lrSdP', sp_); S(h12, 'lrMuD', md_); S(h12, 'lrSdD', sd_); S(h12, 'lrX', x_); h12.execute('lrWin()')
    reach.append(max(abs(G(h12, 'lrX0') - m_) for m_ in (mp_, md_)) if True else 0)
    reach.append(max(abs(G(h12, 'lrX1') - m_) for m_ in (mp_, md_)))
check('S12 lrZ2\'s comment: with means and a typed x from -10,000 to 10,000 and SDs up to 1,000, no x on the chart is %s or more from a mean '
      '(lrWin at the five widest charts), so x - m split at the sixth decimal leaves at most 5 + 6 = 11 digits, as the comment says'
      % format(int(max(reach)), ','), max(reach) < 100000 and 'is exact (at most 11 digits)' in SRC, reach)

if '--no-zip' not in sys.argv:
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog  # noqa: E402
    import zipfile  # noqa: E402
    _zp = os.path.join('candidates', 'LRLab_beta_ver02_checked.zip')
    _chk = zipfile.ZipFile(_zp).read('LRLab_beta_ver02.hpprgm')
    _text, _, _start, _end = kitprog.read(_chk)
    check('S10 the checked file in its zip, candidates/LRLab_beta_ver02_checked.zip (LRLab_beta_ver02.hpprgm, %s bytes), holds this source character for '
          'character and the block that the Virtual Calculator compiled at Check' % format(len(_chk), ','),
          kitprog.normalize_source(_text).rstrip() == kitprog.normalize_source(SRC).rstrip() and bool(kitprog.has_compiled_block(_chk, _start)))

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
# ---- A1 the two heights and the LR of a measurement
CASES = [(181.6, 5.41, 177.5, 9.76), (0, 1, 0, 1), (0, 1, 1, 1), (10, 2, 10, 5), (10, 5, 10, 2), (-10000, 0.1, 10000, 1000), (10000, 0.1, 10000, 0.1000001),
         (1.5, 0.0001, 1.5002, 0.0003), (-3, 1000, 4, 0.0001), (500, 20, 480, 20), (2.0, 0.3, 1.0, 0.3), (100, 15, 85, 15), (0.001, 0.0001, 0.0005, 0.0002)]
worst, n1 = [0, None], 0
for mp, sp, md, sd in CASES:
    for z in (0, 0.5, -1, 2.3, -5, 12, -40, 300, -1e5, 1e8 / max(sp, sd) * 1e-4):
        for x in (mp + z * sp, md + z * sd):
            if abs(x) > 10000: continue
            S(h, 'lrMode', 1); S(h, 'lrMuP', mp); S(h, 'lrSdP', sp); S(h, 'lrMuD', md); S(h, 'lrSdD', sd); S(h, 'lrX', x)
            h.execute('lrCalc()')
            ra, rb, rl = ref_heights(mp, sp, md, sd, x)
            for got, ref in ((G(h, 'lrLNum'), ra), (G(h, 'lrLDen'), rb), (G(h, 'lrL10'), rl)):
                e = abs(got - ref) / max(1.0, abs(ref)); n1 += 1
                if e > worst[0]: worst = [e, (mp, sp, md, sd, x, got, ref)]
check('A1 the two heights and the LR of a measurement (lrCalc), as logarithms, against SciPy\'s normal log-density: %d numbers at %d pairs of curves '
      '(SDs from 0.0001 to 1,000, means from -10,000 to 10,000) and x from the centre out to millions of SDs; largest error %.1e, relative where the '
      'logarithm is above 1 and absolute below.  The harness counts in 16 digits: where two z\'s of 100,000 differ by 1 (SDs that differ in their '
      'seventh digit), their difference keeps 11 digits, and the Prime\'s 12 would keep 7; such an LR is below 1E-999 and printed so' % (n1, len(CASES), worst[0]),
      worst[0] < 1e-9, worst)
# ---- A2 counted evidence against exact fractions
rng = random.Random(32)
worst, n2 = [0, None], 0
for i in range(400):
    nps = [rng.choice([1, 2, 5, 6, 10, 113, 231, 1000, 10430000, 97200000, 999999999, 1000000000]) for _ in range(3)]
    kp = rng.randint(1, nps[0]); k1 = rng.randint(1, nps[1]); k2 = rng.randint(1, nps[2])
    if i % 3 == 0: nps[2] = 1; k2 = 1
    S(h, 'lrMode', 2); S(h, 'lrKp', kp); S(h, 'lrNp', nps[0]); S(h, 'lrK1', k1); S(h, 'lrN1', nps[1]); S(h, 'lrK2', k2); S(h, 'lrN2', nps[2])
    h.execute('lrCalc()')
    ex = Fr(kp, nps[0]) / (Fr(k1, nps[1]) * Fr(k2, nps[2]))
    e = abs(G(h, 'lrLR') - float(ex)) / float(ex); n2 += 1
    e2 = abs(G(h, 'lrL10') - math.log10(ex.numerator) + math.log10(ex.denominator))
    if max(e, e2) > worst[0]: worst = [max(e, e2), (kp, nps, k1, k2, G(h, 'lrLR'), float(ex))]
S(h, 'lrKp', 0); S(h, 'lrNp', 6); h.execute('lrCalc()'); z0 = (G(h, 'lrZero'), G(h, 'lrLR'))
S(h, 'lrKp', 3); S(h, 'lrNp', 5); S(h, 'lrK1', 6); S(h, 'lrN1', 10); S(h, 'lrK2', 1); S(h, 'lrN2', 1); h.execute('lrCalc()'); one_ = (G(h, 'lrLR'), G(h, 'lrL10'))
check('A2 counted evidence (lrCalc): %d LRs from k of n up to a billion, in one part or two, against exact fractions, largest relative error %.1e; '
      'k = 0 under Hp gives an LR of 0 (lrZero = 1); 3 of 5 against 6 of 10 (Lucy\'s denim) gives an LR of exactly 1 and a logarithm of exactly 0'
      % (n2, worst[0]), worst[0] < 1e-11 and z0 == (1, 0) and one_ == (1, 0), (worst, z0, one_))
# ---- A3 where the LR is 1, and where it is largest or smallest
worst, n3, kinds = [0, None], 0, set()
for mp, sp, md, sd in CASES + [(181.6, 5.41, 181.6, 9.76), (5, 2, 3, 2), (3, 2, 5, 2), (7, 1, 7, 1)]:
    S(h, 'lrMuP', mp); S(h, 'lrSdP', sp); S(h, 'lrMuD', md); S(h, 'lrSdD', sd)
    got = h.execute('lrCross()'); ref = ref_cross(mp, sp, md, sd)
    kinds.add(int(got[0]))
    if int(got[0]) != ref[0]: worst = [1, ('kind', mp, sp, md, sd, got, ref)]; continue
    for g_, r_ in zip(got[1:], ref[1:]):
        e = float(abs(mpmath.mpf(g_) - r_) / max(1, abs(r_))); n3 += 1
        if e > worst[0]: worst = [e, (mp, sp, md, sd, got, [float(v) for v in ref])]
check('A3 where the LR of a measurement is 1, and where it is largest (or smallest), against mpmath at 50 digits (lrCross): %d numbers at %d pairs '
      'of curves, of all five kinds (%s), largest relative error %.1e' % (n3, len(CASES) + 4, sorted(kinds), worst[0]), worst[0] < 1e-9 and kinds == {0, 1, 2, 3, 4}, worst)
# ---- A4 the chances after the evidence
worst, n4 = [0, None], 0
for l in [0, 1e-9, -1e-9, 0.3, -0.3, 1, -1, 2.5, -2.5, 12, -12, 15.5, -15.5, 40, -40, 299, -299, 301, -301, 600, -600, 0.0218, -0.978]:
    got = h.execute('lrPHp(%r)' % l); ref = ref_logp(l)
    e = float(abs(mpmath.mpf(got) - ref) / max(1, abs(ref))); n4 += 1
    if e > worst[0]: worst = [e, (l, got, float(ref))]
check('A4 the logarithm of the chance that Hp is true from the logarithm of the odds (lrPHp), and so of the chance that Hd is true, against '
      'mpmath at 50 digits, for odds from 1 to 1E600 up to 1E600 to 1 (%d values); largest error %.1e' % (n4, worst[0]), worst[0] < 1e-12, worst)
# ---- A5 every text that a number becomes, read back
bad5, n5 = [], 0
for l in [x / 7.0 for x in range(-40, 90)] + [-4, -3.99999, 11.99999, 12, 1000, 999.9, -999.9, -1000.5, 0, 2.967, 3.0218, 0.2893]:
    for nn in (3, 4, 6):
        s = h.execute('lrEL(%r, %d)' % (l, nn)); n5 += 1
        if l >= 1000:
            if s != '> 1E999': bad5.append((l, nn, s))
            continue
        if l < -999:
            if s != '< 1E' + MINUS + '999': bad5.append((l, nn, s))
            continue
        # beta ver02: at most five significant digits from a logarithm of 10 either way and four from 100, and in full only from
        # 0.0001 to below 10 to the power of the digits, so that a whole number never has more digits than that
        nm = nn if abs(l) < 10 else (min(nn, 5) if abs(l) < 100 else min(nn, 4))
        digits_ = re.sub(r'[^0-9]', '', s.split('E')[0]).lstrip('0')
        carry_ = sig_shown(s) == nm + 1 and digits_.rstrip('0') == '1'      # "100.0": 99.96 rounded up to the next power of ten
        if not close(s, mpmath.mpf(10) ** l) or not (sig_shown(s) == nm or carry_): bad5.append((l, nn, s))
        want_full = False
        if -4 <= l < nm:
            k_ = math.floor(l)
            if 10.0 ** k_ > 10.0 ** l: k_ -= 1
            want_full = round(10.0 ** l, max(0, nm - 1 - k_)) < 10 ** nm
        if ('E' not in s) != want_full: bad5.append(('limit', l, nn, s))
for l in [0, -0.0001, -0.1, -0.30103, -0.5, -1, -1.3, -2, -2.004, -3, -3.0001, -7.5, -40, -299, -350, -2000]:
    s = h.execute('lrPrL(%r)' % l); n5 += 1; v = mpmath.mpf(10) ** l
    if l < -999:
        if s != '< 1E' + MINUS + '999': bad5.append(('P', l, s))
    elif v >= mpmath.mpf('0.99995'):
        if s != '> 0.9999': bad5.append(('P', l, s))
    elif not close(s, v) or (v < 0.01 and sig_shown(s) < 3) or (v >= 0.01 and len(s.split('.')[1]) != 4): bad5.append(('P', l, s))
# the two chances of one page add up to 1, and are shown alike (the first file showed odds of 231 to 113 as P(Hp) = 0.6715 and
# P(Hd) = 0.328 on the Virtual Calculator, 29 Nov 2026, 19:18, which a reader adds up to 0.9995)
pairs = []
for l in [math.log10(231 / 113), 0.30103, -0.30103, 1, -1, 1.5, 0.0218, -1.9]:
    a_, b_ = h.execute('lrPrL(lrPHp(%r))' % l), h.execute('lrPrL(lrPHp(%r))' % -l); n5 += 2
    pairs.append((a_, b_))
    if not (len(a_.split('.')[-1]) == 4 and len(b_.split('.')[-1]) == 4 and abs(float(a_) + float(b_) - 1) < 1e-9): bad5.append(('pair', l, a_, b_))
for l in [0, 0.0218, -0.978, 1, -1, 2, -2, 2.9665, -3.1, 6, -6, 11.9, 12, 15.5, -15.5, 0.30103, -0.30103]:
    s = h.execute('lrOdd(%r)' % l); n5 += 1
    a, _, b = s.partition(' to ')
    if l == 0: ok = s == '1 to 1'
    elif l > 0: ok = b == '1' and close(a, mpmath.mpf(10) ** l)
    else: ok = a == '1' and close(b, mpmath.mpf(10) ** -l)
    if not ok: bad5.append(('O', l, s))
# beta ver02: an LR in full below 10,000, with four significant digits and a power of ten from there; odds in full below
# 10,000; "1 in N" in full below 1,000,000; each from the number itself, so that a tie is rounded up as ROUND rounds it
lim5 = []
for v, want in ((1.947, '1.947'), (1052.33, '1,052'), (9999.4, '9,999'), (9999.5, '1.000E4'), (12345, '1.235E4'), (26833728.4, '2.683E7'),
                (245000000000.0, '2.450E11'), (0.00012345, '0.0001235'), (0.000012345, '1.235E' + MINUS + '5')):
    S(h, 'lrZero', 0); S(h, 'lrLR', float(v)); S(h, 'lrL10', math.log10(v))
    got_ = h.execute('lrLRs()'); n5 += 1
    if got_ != want: lim5.append(('LR', v, got_, want))
for l, want in ((math.log10(9999), '9,999 to 1'), (4, '1.00E4 to 1'), (math.log10(374000), '3.74E5 to 1'), (-math.log10(12000), '1 to 1.20E4'),
                (math.log10(1052), '1,052 to 1')):
    got_ = h.execute('lrOdd(%r)' % l); n5 += 1
    if got_ != want: lim5.append(('odds', l, got_, want))
for v, want in ((999999.0, '999,999'), (999999.5, '1.00E6'), (1000000.0, '1.00E6'), (245000000000.0, '2.45E11'), (1462.5, '1,463')):
    got_ = h.execute('lrOneIn(%r)' % v); n5 += 1
    if got_ != want: lim5.append(('1 in', v, got_, want))
for v, d, want in ((2.5, 1, '3'), (0.12345, 4, '0.1235'), (0.05687, 4, '0.05687'), (0.00001234, 3, '1.23E' + MINUS + '5')):
    got_ = h.execute('lrSig(%r, %d)' % (v, d)); n5 += 1
    if got_ != want: lim5.append(('Sig', v, got_, want))
for l, nn, want in ((math.log10(9999.4), 4, '9,999'), (math.log10(9999.6), 4, '1.000E4'), (math.log10(999999.4), 6, '999,999'),
                    (math.log10(999999.6), 6, '1.00000E6'), (math.log10(123456.7), 6, '123,457'), (math.log10(25000000), 6, '2.50000E7'),
                    (math.log10(999.4), 3, '999'), (math.log10(999.6), 3, '1.00E3'), (math.log10(1051.62), 6, '1,051.62'),
                    (9.9, 6, '7.94328E9'), (15.5, 6, '3.1623E15'), (-15.5, 6, '3.1623E' + MINUS + '16'), (-123.4, 6, '3.981E' + MINUS + '124'),
                    (543.21, 4, '1.622E543'), (-9.9, 6, '1.25893E' + MINUS + '10')):
    got_ = h.execute('lrEL(%r, %d)' % (l, nn)); n5 += 1
    if got_ != want: lim5.append(('EL', l, nn, got_, want))
for l, want in ((math.log10(999.6), '1,000 to 1'), (math.log10(999.4), '999 to 1'), (-math.log10(999.6), '1 to 1,000')):
    got_ = h.execute('lrOdd(%r)' % l); n5 += 1
    if got_ != want: lim5.append(('odds', l, got_, want))
for stp, v, want in ((1e-7, 12345.678901234, '12,345.679'), (1e-7, 0.00123456789012, '0.00123457'), (0.01, 123456789.5, '1.235E8'),
                     (0.01, 0, '0.000'), (0.5, 185.5, '185.50'), (0.01, 5710316.547528, '5,710,316.5'), (0.01, 99999999.96, '1.000E8'),
                     (0.01, -636686816.4983, MINUS + '6.367E8')):
    S(h, 'lrStp', stp); got_ = h.execute('lrXd(%r)' % v); n5 += 1
    if got_ != want: lim5.append(('Xd', stp, v, got_, want))
bad5 += lim5
ticks = [h.execute('lrTick(%d)' % k) for k in range(-12, 13)]
n5 += len(ticks)
tok = ticks[12] == '1 to 1' and ticks[15] == '1,000 to 1' and ticks[9] == '1 to 1,000' and ticks[18] == '1,000,000 to 1' and ticks[19] == '1E7 to 1' and ticks[0] == '1 to 1E12'
check('A5 every text that a number becomes, read back and compared with the true value to half a unit of its last digit (%d texts): a number by its '
      'logarithm with 3, 4 or 6 significant digits, at most 5 from a logarithm of 10 either way and 4 from 100 ("3.1623E15", '
      '"3.981E-124"), written out from 0.0001 to just below 10 to the power of its digits (1,000, 10,000 or 1,000,000, as beta ver02 writes '
      'it, "999,999" and "1.00000E6") and with a power of ten outside (lrEL); an x of the page of every number with the decimals of the '
      'chart\'s step and at most 8 significant digits ("12,345.679"), and with four and a power of ten from 1E8 ("1.235E8", lrXd); a chance '
      '(lrPrL: four decimals, "> 0.9999" where four decimals would show 1, three significant digits below 0.01, so that the two chances of a '
      'page add up to 1 as shown: odds of 231 to 113 give %s and %s); odds (lrOdd); the ladder\'s ticks (lrTick: %s ... %s); and the limits of '
      'beta ver02: an LR in full below 10,000 and with four significant digits and a power of ten from there ("2.683E7"), odds in full below '
      '10,000 ("1.00E4 to 1"), "1 in N" in full below 1,000,000 ("1.00E6"), and a tie rounded up (12,345 as "1.235E4")'
      % (n5, pairs[0][0], pairs[0][1], ticks[9], ticks[19]), not bad5 and tok, (bad5[:6], ticks))
# ---- A6 the steps of the ladder of odds
snaps = []
for i in range(-900, 901):
    l = i / 100.0
    v = h.execute('lrSnap(%r)' % l)
    cands = [mm * 10.0 ** k for k in range(-10, 11) for mm in (1, 2, 5)]
    best = min(cands, key=lambda c: abs(math.log10(c) - l))
    if abs(abs(math.log10(v) - l) - abs(math.log10(best) - l)) > 1e-9: snaps.append((l, v, best))
S(h, 'lrPo', 1e-9); S(h, 'lrPoT', 0)
upv = []
for i in range(60):
    h.execute('lrPoStep(1)'); upv.append(G(h, 'lrPo'))
S(h, 'lrNote', ''); top = G(h, 'lrPo')
dnv = []
for i in range(60):
    h.execute('lrPoStep(-1)'); dnv.append(G(h, 'lrPo'))
exp_up = [mm * 10.0 ** k for k in range(-9, 10) for mm in (1, 2, 5)][1:]
check('A6 the ladder\'s steps: lrSnap gives the nearest (or, halfway between two, one of the two) odds of 1, 2 or 5 times a power of ten at 1,801 logarithms from -9 to 9; the Up key walks the odds '
      'before from 1 to 1E9 up through every step to 1E9 to 1 (%d steps) and stops there, and the Down key walks them back down and stops at 1 to 1E9' % (len(exp_up) - 2),
      not snaps and all(abs(a - b) <= 1e-9 * b for a, b in zip(upv, exp_up[:-2])) and abs(top - 1e9) < 1e-3 and abs(dnv[-1] - 1e-9) < 1e-20,
      (snaps[:3], upv[:6], top, dnv[-3:]))
# ---- A7 the words at each edge of the scale
bad7 = []
for k1, n1_, expect in [(1, 10, 'weak support for Hp'), (1, 11, 'moderate support for Hp'), (1, 100, 'moderate support for Hp'), (1, 101, 'moderately strong support for Hp'),
                        (1, 1000, 'moderately strong support for Hp'), (1, 1001, 'strong support for Hp'), (1, 10000, 'strong support for Hp'),
                        (1, 10001, 'very strong support for Hp'), (1, 1000000, 'very strong support for Hp'), (1, 1000001, 'extremely strong support for Hp'),
                        (1, 1, 'no support for either account')]:
    S(h, 'lrMode', 2); S(h, 'lrKp', 1); S(h, 'lrNp', 1); S(h, 'lrK1', k1); S(h, 'lrN1', n1_); S(h, 'lrK2', 1); S(h, 'lrN2', 1)
    h.execute('lrCalc()'); w = h.execute('lrWord1()')
    if w != expect or w != words(Fr(n1_, k1)): bad7.append((n1_, w, expect))
for np_, expect in [(10, 'weak support for Hd'), (11, 'moderate support for Hd'), (1000001, 'extremely strong support for Hd')]:
    S(h, 'lrKp', 1); S(h, 'lrNp', np_); S(h, 'lrK1', 1); S(h, 'lrN1', 1)
    h.execute('lrCalc()'); w = h.execute('lrWord1()')
    if w != expect: bad7.append((np_, w, expect))
S(h, 'lrKp', 0); h.execute('lrCalc()'); w0 = h.execute('lrWord1()')
S(h, 'lrMode', 1); S(h, 'lrMuP', 0); S(h, 'lrSdP', 0.0001); S(h, 'lrMuD', 5000); S(h, 'lrSdD', 1); S(h, 'lrX', 0)
h.execute('lrCalc()'); wbig = h.execute('lrWord1()'); lbig = G(h, 'lrLR')
check('A7 the words of the ENFSI scale at each of its edges, from LRs that are exact (an LR of exactly 10 is weak support and 11 moderate, 100 and 101, '
      '1,000 and 1,001, 10,000 and 10,001, 1,000,000 and 1,000,001), the same for Hd at 1/10, 1/11 and 1/1,000,001, an LR of exactly 1 (no support), '
      'an LR of 0 ("%s"), and an LR too large to hold (the LR kept as -1, "%s")' % (w0, wbig),
      not bad7 and w0 == 'Hp is ruled out by the evidence' and wbig == 'extremely strong support for Hp' and lbig == -1, bad7)
# ---- A8 the eight examples against exact arithmetic
EXACT = {1: 10 ** ref_heights(181.6, 5.41, 177.5, 9.76, 185.5)[2], 2: Fr(1000, 683), 3: Fr(1000, 63), 4: Fr(1, 5) / Fr(12099, 10430000), 5: Fr(1),
         6: Fr(2, 6) / Fr(34998, 97200000), 7: 1 / (Fr(5, 29) * Fr(11880, 2154000)), 8: Fr(155, 231) / Fr(12, 113)}
got8 = {}
for n_ in range(1, 9):
    h = fresh(); h.execute('lrEx(%d)' % n_)
    got8[n_] = (G(h, 'lrLR'), h.execute('lrLRs()'), h.execute('lrWord1()'))
h = fresh(); h.execute('lrEx(8)')
post8 = h.execute('lrPHp(%r)' % (math.log10(G(h, 'lrPo')) + G(h, 'lrL10')))
ok8 = all(abs(got8[n_][0] - float(EXACT[n_])) <= 1e-11 * float(EXACT[n_]) and close(got8[n_][1], float(EXACT[n_])) for n_ in EXACT)
check('A8 the eight examples\' LRs against exact arithmetic (Lucy 2005): the height %s, blood type O %s and B %s, the rare trousers %s, denim %s, the shoe '
      'mark %s, the pellets %s, the clavicle %s; with the clavicle\'s odds before set to 231 to 113, P(male | fossa) = %.6f = 155/167, the 93%% that Lucy gives'
      % tuple([got8[n_][1] for n_ in range(1, 9)] + [10 ** post8]),
      ok8 and abs(10 ** post8 - 155 / 167) < 1e-12 and got8[5][1] == '1' and got8[5][2] == 'no support for either account', got8)

# ---- A9 the calculator's 12 digits.  The harness counts in 16 digits; this is a model of the Prime's 12 (verify/round34/lr12_model.py:
#         Python's decimal module at 12 digits, each step in the order of LRLab's routines).  Beta ver01 wrote an LR, odds and "1 in N" in
#         full up to 9,999,999,999 (verify/round33/digits12_lrlab.py), and far out in both tails its lrCalc lost the LR's fourth digit
#         (verify/round34/digits12_lrlab_limits.py); beta ver02 works out each z to about 24 digits (lrZ2) and writes an LR and odds in full
#         only below 10,000, "1 in N" below 1,000,000, and the page of every number's LR (six digits) below 1,000,000.
sys.path.insert(0, os.path.join('verify', 'round34'))
import lr12_model as M12  # noqa: E402
from decimal import localcontext, ROUND_HALF_UP  # noqa: E402


def d_commas(s_):
    w_, _, f_ = s_.partition('.')
    neg = w_.startswith('-'); w_ = w_.lstrip('-')
    if len(w_) >= 4: w_ = '{:,}'.format(int(w_))
    return ('-' if neg else '') + w_ + ('.' + f_ if f_ else '')


def d_ev(x, n_):
    """lrEV in 12 digits"""
    k = x.adjusted(); m = x.scaleb(-k).quantize(Decimal(1).scaleb(1 - n_), rounding=ROUND_HALF_UP)
    if m >= 10: m = (m / 10).quantize(Decimal(1).scaleb(1 - n_), rounding=ROUND_HALF_UP); k += 1
    return '%sE%s' % (format(m, 'f'), str(k).replace('-', MINUS))


def d_full(x, d):
    """lrF in 12 digits"""
    return d_commas(format(x.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP), 'f'))


def d_ef(L, n_):
    """lrEF in 12 digits: the mantissa from the logarithm's fraction"""
    k = int(L.to_integral_value(rounding='ROUND_FLOOR')); m = (Decimal(10) ** (L - k)).quantize(Decimal(1).scaleb(1 - n_), rounding=ROUND_HALF_UP)
    if m >= 10: m = (m / 10).quantize(Decimal(1).scaleb(1 - n_), rounding=ROUND_HALF_UP); k += 1
    return '%sE%s' % (format(m, 'f'), str(k).replace('-', MINUS))


def d_el(L, n_):
    """lrEL of beta ver02 in 12 digits"""
    if L >= 1000: return '> 1E999'
    if L < -999: return '< 1E' + MINUS + '999'
    n_ = M12.graded(L, n_, 'graded')
    if -4 <= L < n_:
        v = Decimal(10) ** L; k = v.adjusted(); d = max(0, n_ - 1 - k)
        if v.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP) < Decimal(10) ** n_: return d_full(v, d)
    return d_ef(L, n_)


def d_lrs(v, L):
    """lrLRs of beta ver02 in 12 digits (v = lrLR, L = lrL10)"""
    if v == 1: return '1'
    if v >= Decimal('9999.5'): return d_ev(v, 4)
    if v < Decimal('0.0001'): return d_ev(v, 4)
    return d_full(v, max(0, 3 - v.adjusted()))


def d_onein(v):
    """lrOneIn of beta ver02 in 12 digits"""
    return d_ev(v, 3) if v >= Decimal('999999.5') else d_full(v, 0)


def d_ov(L):
    """lrOv of beta ver02 in 12 digits, on the logarithm of odds of 1 or more"""
    if L >= 1000: return '> 1E999'
    if L >= 5: return d_ef(L, 3)
    v = Decimal(10) ** L
    if v >= Decimal('9999.5'): return d_ef(L, 3)
    if v >= Decimal('999.5'): return d_full(v, 0)
    return d_el(L, 3)


def d_odd(L):
    """lrOdd in 12 digits"""
    if L == 0: return '1 to 1'
    return d_ov(L) + ' to 1' if L > 0 else '1 to ' + d_ov(-L)


def f_text(x, n_, T):
    """the text of an exact positive number with n_ significant digits, in full from 0.0001 to below T (half away from zero)"""
    t = M12.txt(x, T, n_)
    if t[0] == 'f':
        ds = str(t[1]).rjust(t[2] + 1, '0')
        return d_commas(ds[:-t[2]] + '.' + ds[-t[2]:] if t[2] else ds)
    ds = str(t[1])
    return '%s.%sE%s' % (ds[0], ds[1:], str(t[2]).replace('-', MINUS)) if n_ > 1 else '%sE%s' % (ds, str(t[2]).replace('-', MINUS))


def f_odd(x):
    """lrOdd's text for exact odds x (the odds after the evidence)"""
    if x == 1: return '1 to 1'
    if x > 1: y, fmt = x, '%s to 1'
    else: y, fmt = 1 / x, '1 to %s'
    yv = mpmath.mpf(y.numerator) / y.denominator if isinstance(y, Fr) else y
    if yv >= mpmath.mpf('999.5') and yv < mpmath.mpf('9999.5'): return fmt % d_commas(str(int(mpmath.floor(yv + mpmath.mpf('0.5')))))
    return fmt % f_text(y, 3, 999.5)


def frac_tie(x, n_, T):
    """True when the exact fraction x lies exactly half-way between two texts of n_ significant digits, in full from 0.0001
    to below T; T = 'in' for "1 in N" (a whole number below 999,999.5, three significant digits from there)"""
    k = 0
    while Fr(10) ** k > x: k -= 1
    while Fr(10) ** (k + 1) <= x: k += 1
    if T == 'in': d = 0 if x < Fr(9999995, 10) else 2 - k
    elif Fr(1, 10000) <= x < Fr(T): d = max(0, n_ - 1 - k)
    else: d = n_ - 1 - k
    y = x * Fr(10) ** d
    return y - math.floor(y) == Fr(1, 2)


def odds_gap(y):
    """how far exact odds y (1 or more) lie from a half-way point of lrOv's text, in units of the 12th digit"""
    if mpmath.mpf('999.5') <= y < mpmath.mpf('9999.5'): return M12.ulps12(y, mpmath.floor(y) + mpmath.mpf('0.5'))
    return M12.tie_gap(y, 999.5, 3)


rnd9 = random.Random(9)
c9 = {'near': [0, 0, 0, 0.0], 'far': [0, 0, 0, 0.0]}     # texts, texts not the exact's, near ties, largest relative error of the LR
diff9, old9 = [], {'near': 0, 'far': 0}
for region in ('near', 'far'):
    nreg = 0
    while nreg < (1500 if region == 'near' else 1500):
        if region == 'near':
            x_, mp_, sp_, md_, sd_ = M12.sample_near(rnd9)
        else:
            smp = M12.sample_far(rnd9)
            if smp is None: continue
            x_, mp_, sp_, md_, sd_, _zpa = smp
        Le = M12.lx(x_, mp_, sp_, md_, sd_)
        if abs(Le) > 299: continue
        nreg += 1
        ex = mpmath.power(10, Le)
        po = Decimal(rnd9.choice([1, 2, 5])) * Decimal(10) ** rnd9.randint(-6, 6)
        with localcontext() as ctx:
            ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
            L12 = M12.l12(x_, mp_, sp_, md_, sd_, 'v4'); v12 = Decimal(10) ** L12
            n6 = M12.graded(Le, 6, 'graded')
            texts = [(d_lrs(v12, L12), f_text(ex, 4, 9999.5), ex, 4, 9999.5),
                     (d_el(L12, 6), f_text(ex, n6, 10 ** n6 - 0.5), ex, n6, 10 ** n6 - 0.5),
                     (d_odd(po.log10() + L12), f_odd(ex * mpmath.mpf(str(po))), None, 0, 0)]
            L01 = M12.l12(x_, mp_, sp_, md_, sd_, 'v1'); v01 = Decimal(10) ** L01
            if d_lrs(v01, L01) != f_text(ex, 4, 9999.5) and M12.tie_gap(ex, 9999.5) >= 2e-12: old9[region] += 1
        c9[region][3] = max(c9[region][3], float(abs(mpmath.mpf(str(v12)) / ex - 1)))
        for got_, want_, val_, nn_, T_ in texts:
            c9[region][0] += 1
            if got_ != want_:
                eo_ = ex * mpmath.mpf(str(po))
                if val_ is not None and M12.tie_gap(val_, T_, nn_) <= 1: c9[region][2] += 1
                elif val_ is None and odds_gap(eo_ if eo_ >= 1 else 1 / eo_) <= 1: c9[region][2] += 1
                else: diff9.append((region, got_, want_, str(x_), str(mp_), str(sp_), str(md_), str(sd_), str(po)))
# counted evidence: k of n under Hp, and one or two parts under Hd, as a student types them
ncount = ties9 = 0
for i in range(3000):
    np_ = rnd9.choice([rnd9.randint(1, 1000), rnd9.randint(1, 10 ** rnd9.randint(1, 9))]); kp_ = rnd9.randint(1, np_)
    n1_ = rnd9.choice([rnd9.randint(1, 1000), rnd9.randint(1, 10 ** rnd9.randint(1, 9))]); k1_ = rnd9.randint(1, n1_)
    two = rnd9.random() < 0.5
    n2_ = rnd9.randint(1, 10 ** rnd9.randint(1, 7)) if two else 1; k2_ = rnd9.randint(1, n2_) if two else 1
    exl = Fr(kp_, np_) / (Fr(k1_, n1_) * Fr(k2_, n2_)); ex1 = 1 / (Fr(k1_, n1_) * Fr(k2_, n2_))
    with localcontext() as ctx:
        ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
        num_ = Decimal(kp_) / Decimal(np_); den_ = (Decimal(k1_) / Decimal(n1_)) * (Decimal(k2_) / Decimal(n2_))
        lr_ = num_ / den_
        if abs(lr_ - 1) <= Decimal('1E-10'): lr_ = Decimal(1)
        pairs9 = [(d_lrs(lr_, lr_.log10()), exl, 4, 9999.5), (d_onein(Decimal(1) / den_), ex1, 3, 'in')]
    for t12, exf, nn_, T_ in pairs9:
        ncount += 1
        te = ('1' if exf == 1 else f_text(exf, 4, 9999.5)) if T_ != 'in' else (
            f_text(exf, 3, 1) if exf >= Fr(9999995, 10) else d_commas(str(math.floor(exf + Fr(1, 2)))))
        if t12 != te:
            if frac_tie(exf, nn_, T_): ties9 += 1
            else: diff9.append(('counted', t12, te, kp_, np_, k1_, n1_, k2_, n2_))
check('A9 the calculator\'s 12 digits, in a model (verify/round34/lr12_model.py: Python\'s decimal module at 12 digits, each step in the order of '
      'LRLab\'s routines): %s texts of %s measurements with x within 40 SDs of both means and %s of %s far out in both tails (x from 40 to '
      '100,000,000 SDs from a mean, the LR from 1E-299 to 1E299) -- the LR with four significant digits beside the chart (lrLRs), with six on '
      'the page of every number (lrEL: five from 1E10, four from 1E100), and the odds after the evidence for odds before from 1 to 1,000,000 '
      'to 1,000,000 to 1 (lrOdd) -- are each the exact number\'s text, but %d near ties (within one unit of the 12th digit of a half-way point '
      'between two texts, which 12 digits cannot tell apart from it); the LR keeps all but %.1e of itself near and %.1e '
      'far (lrZ2); beta ver01\'s lrCalc gave %d far LRs another four-digit text; and of %s texts of counted LRs and their "1 in N", each is the '
      'exact number\'s text but %d where the exact number is a tie'
      % ('{:,}'.format(c9['near'][0]), '{:,}'.format(c9['near'][0] // 3), '{:,}'.format(c9['far'][0]), '{:,}'.format(c9['far'][0] // 3),
         c9['near'][2] + c9['far'][2], c9['near'][3], c9['far'][3], old9['far'], '{:,}'.format(ncount), ties9),
      not diff9 and old9['far'] > 0 and c9['near'][2] + c9['far'][2] <= 3 and ties9 <= 3, diff9[:4])
# ---- A10 the crossing points in the calculator's 12 digits (lrCross), as the page of every number writes them (lrXd), for SDs of four
#          significant digits and for SDs of 12 digits that differ only in their last digits
rnd10 = random.Random(10); c10 = {1: [0, 0, 0], 2: [0, 0, 0]}; diff10 = []; mid10 = []
for i in range(1200):
    twelve = i % 2 == 1
    mp_, sp_, md_, sd_ = M12.sample_cross(rnd10, twelve)
    ce = M12.cross_exact(mp_, sp_, md_, sd_); stp = M12.step(mp_, sp_, md_, sd_)
    for ver in (1, 2):
        cv = M12.cross12(mp_, sp_, md_, sd_, ver)
        if ver == 2 and abs(ce[3]) <= 299:
            c10[2][0] += 1
            if M12.top_text(cv[3]) != M12.top_text(ce[3], True):
                c10[2][1] += 1; diff10.append(('top', str(mp_), str(sp_), str(md_), str(sd_), mpmath.nstr(ce[3], 15), str(cv[3])))
        for j in range(3):
            c10[ver][0] += 1
            cap_ = 8 if ver == 2 else None
            if M12.xd_text(cv[j], stp, cap_) != M12.xd_text(ce[j], stp, cap_):
                if M12.xd_gap(ce[j], stp, cap_) <= 1:
                    c10[ver][2] += 1
                    mm_ = (mpmath.mpf(str(mp_)) + mpmath.mpf(str(md_))) / 2
                    if ver == 2: mid10.append(float(abs(ce[j] - mm_) / abs(mm_)))
                else:
                    c10[ver][1] += 1
                    if ver == 2: diff10.append((str(mp_), str(sp_), str(md_), str(sd_), j, mpmath.nstr(ce[j], 15), str(cv[j])))
check('A10 the points where the LR is 1 and where it is largest or smallest (lrCross) in the calculator\'s 12 digits, as the page of every number '
      'writes them (lrXd: the decimals of the chart\'s step, at most 8 significant digits, a power of ten from 1E8), and the LR at its largest '
      'or smallest as lrTop writes it, for 600 pairs of curves with SDs of four '
      'significant digits and 600 with SDs of 12 digits that differ only in their last digits: %s of %s texts are the exact point\'s, but %d '
      'near ties (within one unit of the 12th digit of a half-way point between two texts), each a point where the LR is 1 a hair from the '
      'midpoint of the two means (at most %.0e of it away: two SDs that differ only in their last digits put a point there), which in 12 '
      'digits is the midpoint itself; beta ver01 (ln(SD_d / SD_p) from SD_d / SD_p, and the decimals of the chart\'s step without a limit) '
      'gave %d texts another digit'
      % ('{:,}'.format(c10[2][0] - c10[2][1] - c10[2][2]), '{:,}'.format(c10[2][0]), c10[2][2], max(mid10 + [0]), c10[1][1]),
      c10[2][1] == 0 and c10[1][1] > 0 and all(m_ < 1e-11 for m_ in mid10), (diff10[:4], mid10))

# ---- A11 the new helpers of beta ver02 in the harness: lrR6 (six significant digits), lrZ2 (a z as q + c) and lrLnR (ln(a / b))
h = fresh(); bad11 = []
for v, want in ((123456789, 123457000), (0.000123456789, 0.000123457), (-9.999996, -10), (9.999994, 9.99999), (0, 0), (5.41, 5.41), (1234565, 1234570)):
    got_ = h.execute('lrR6(%r)' % v)
    if abs(got_ - want) > 1e-12 * max(1, abs(want)): bad11.append(('R6', v, got_, want))
for xv, mv, sv in ((185.5, 181.6, 5.41), (1.518079, 1.518, 0.0001), (-308.3, -2141.4, 0.173), (9548.01058488, -2201.57179509, 0.3511), (5, 5, 2)):
    qc = h.execute('lrZ2(%r, %r, %r)' % (xv, mv, sv))
    ex_ = (mpmath.mpf(repr(xv)) - mpmath.mpf(repr(mv))) / mpmath.mpf(repr(sv))
    # the harness's numbers are binary: a decimal x and m each carry up to 1.2E-16 of themselves, which x - m keeps
    tol_ = 1.2e-16 * (abs(xv) + abs(mv)) / sv + 1e-15 * abs(ex_)
    if abs(mpmath.mpf(qc[0]) + mpmath.mpf(qc[1]) - ex_) > tol_ or abs(qc[1]) > 1e-6 / sv + 1e-11 * abs(ex_): bad11.append(('Z2', xv, mv, sv, qc, float(tol_)))
for a_, b_ in ((1.00001, 1), (0.1000001, 0.1), (624.922485918, 624.922485804), (1.0001, 1), (2.31, 168), (0.0001, 1000), (3, 2), (9.76, 5.41)):
    got_ = h.execute('lrLnR(%r, %r)' % (a_, b_))
    ex_ = mpmath.log(mpmath.mpf(a_) / mpmath.mpf(b_))
    if abs(mpmath.mpf(got_) / ex_ - 1) > 1e-11: bad11.append(('LnR', a_, b_, got_, float(ex_)))
for l_, want in ((math.log10(5.42 / 5.41), '1.002'), (math.log10(624.922485804 / 624.922485918), 'just below 1'), (math.log10(2.0492), '2.05'),
                 (math.log10(1.00000002), 'just above 1'), (math.log10(0.99996), '0.99996'), (math.log10(1.0004), '1.0004'), (2.5, '316'),
                 (-1.5, '0.0316')):
    got_ = h.execute('lrTop(%r)' % l_)
    if got_ != want: bad11.append(('Top', l_, got_, want))
check('A11 the helpers that beta ver02 adds, in the harness: lrR6 gives six significant digits through a power of ten (123,456,789 to '
      '123,457,000; -9.999996 to -10, half away from zero), lrZ2 gives a z as q + c with q + c the exact z to the digits that the harness\'s '
      'binary numbers keep of x - m and c a small remainder (below 1E-6 / SD and 1E-11 of z), and '
      'lrLnR gives ln(a / b) to 1E-11 for a / b from 1E-7 to 1.5 and for two SDs that differ only in their last digits (the series of ln(1 + u) '
      'below u = 0.0001), and lrTop writes the LR at its largest or smallest with three significant digits, or as many as show how it '
      'differs from 1, up to six ("1.002" for SDs of 5.41 and 5.42, "0.99996"), and "just above 1" or "just below 1" when six still show 1',
      not bad11, bad11)

# ================================================================ B. behaviour
print('=== B. behaviour')
# ---- B1 the start, the first chart, the end
h, res, err = run()
pg = last(h, 'lrDrawM')
first = [one(pg, 206, 28), one(pg, 206, 54), one(pg, 206, 66), one(pg, 206, 80), one(pg, 206, 98), one(pg, 206, 188), one(pg, 206, 200)]
ra, rb, rl = (float(v) for v in ref_heights(181.6, 5.41, 177.5, 9.76, 185.5))
check('B1 LRLab opens on its welcome page, then on Lucy\'s eyewitness example (12.5): x = 185.5 cm, the two heights %s and %s, %s, %s, "%s %s", '
      'the soft keys Hp, Hd, Value, Odds, Table, Menu; Esc ends it with "%s", and LR_VALS holds {LR, P(E | Hp), P(E | Hd), odds before, odds after, '
      'P(Hp | E)}' % tuple(first[1:] + [res]),
      err is None and pages(h, 'lrWelcome') and first[0] == 'x = 185.5 cm' and close(first[1][3:], 10 ** ra) and close(first[2][3:], 10 ** rb)
      and close(first[3][5:], 10 ** rl) and close(first[4].split('= ')[1], rl) and first[5:] == ['weak support', 'for Hp']
      and res == 'LRLab: LR = 1.947, weak support for Hp; see LR_VALS'
      and all(abs(a - b) <= 1e-12 * abs(b) for a, b in zip(G(h, 'LR_VALS'), [10 ** rl, 10 ** ra, 10 ** rb, 0.01, 0.01 * 10 ** rl, 0.01 * 10 ** rl / (1 + 0.01 * 10 ** rl)])),
      (first, res, G(h, 'LR_VALS')))
# ---- B2 the drag, the keys, the typed value
h, res, err = run(lambda h: h.drag([(100, 70), (101, 70), (140, 90), (205, 160)]))
xs = [float(one(p, 206, 28).split()[2].replace(',', '')) for p in pages(h, 'lrDrawM')[1:]]
check('B2 a finger on the chart moves the red line to the finger and follows it, on the chart\'s steps of 1 cm (%s ... %s), out to the end of the chart; '
      'the panel follows (%d frames)' % (xs[:3], xs[-1], len(xs)), err is None and len(xs) >= 3 and all(x_ == round(x_) for x_ in xs) and xs[-1] == 220, xs)
h, res, err = run(lambda h: h.press('Right', 'Right', 'Left', 'Up', 'Down', 'Down'))
xs = [one(p, 206, 28) for p in pages(h, 'lrDrawM')]
check('B3 Left and Right move the red line one step and Up and Down ten (%s)' % xs,
      err is None and xs == ['x = 185.5 cm', 'x = 186.5 cm', 'x = 187.5 cm', 'x = 186.5 cm', 'x = 196.5 cm', 'x = 186.5 cm', 'x = 176.5 cm'], xs)
h, res, err = run(lambda h: h.press('Right', 'Right', 'Right', 'Right', 'Right', 'Right', 'Right', 'Right', 'Right', 'Right', 'Up', 'Up', 'Up', 'Up'))
xs = [one(p, 206, 28) for p in pages(h, 'lrDrawM')]
check('B3a the keys stop at the end of the chart (%s)' % xs[-2:], err is None and xs[-1] == 'x = 220 cm' and xs[-2] == 'x = 220 cm', xs[-3:])
# the strip reaches farther when the LR at x needs it
h, res, err = run(lambda h: h.drag([(60, 70), (40, 70), (13, 70)]))
lb = [(one(p, 206, 129), one(p, 206, 175), G(h, 'lrR')) for p in pages(h, 'lrDrawM')]
xl = [float(one(p, 206, 28).split()[2]) for p in pages(h, 'lrDrawM')]
need = [min([r_ for r_ in (1, 3, 6, 12, 24, 48, 96) if r_ >= abs(ref_heights(181.6, 5.41, 177.5, 9.76, x_)[2])] + [96]) for x_ in xl]
grow = [max(need[:i + 1]) for i in range(len(need))]
labs = [('1/' if 0 else '') + ('{:,}'.format(10 ** r_) if r_ <= 6 else '1E%d' % r_) for r_ in grow]
check('B4 the strip under the curves reaches from 1/10 to 10 for Lucy\'s weak evidence, and reaches as far as the LR at the red line needs (1,000, '
      '1,000,000 or a power of ten beyond) as the line is dragged into a tail, never less far during the drag (x %s, labels %s)' % (xl, [a for a, b, c in lb]),
      err is None and lb[0][:2] == ('10', '1/10') and [a for a, b, c in lb] == labs and [b for a, b, c in lb] == ['1/' + l_ for l_ in labs], (lb, need, labs))
# ---- B5 the forms of a measurement: OK, Cancel, each refusal
st0 = None
def ok_after(h): return state(h)
h, res, err = run(lambda h: h.tap(*K1).answer(CANCEL)); st0 = state(h); c1 = err is None and st0[1:3] == (181.6, 5.41)
h, res, err = run(lambda h: h.tap(*K1).answer({'fmM': 180, 'fmS': 6}))
okp = err is None and state(h)[1:3] == (180, 6)
refs = []
for ans, want in [({'fmM': 10001}, 'The mean must be from'), ({'fmM': -10000.5}, 'The mean must be from'), ({'fmS': 0}, 'The SD must be from'),
                  ({'fmS': 1000.01}, 'The SD must be from'), ({'fmS': -1}, 'The SD must be from'), ({'fmM': 9000, 'fmS': 0.05}, 'That SD is too small beside a mean of 9,000')]:
    h, res, err = run(lambda h, ans=ans: h.tap(*K1).answer(ans))
    refs.append(err is None and len(h.msgboxes) == 1 and boxes(h)[0].startswith(want) and state(h)[1:3] == (181.6, 5.41))
h, res, err = run(lambda h: h.tap(*K2).answer({'fmM': 170, 'fmS': 9}))
okd = err is None and state(h)[3:5] == (170, 9)
h, res, err = run(lambda h: h.tap(*K2).answer({'fmS': 1001}))
refd = err is None and boxes(h)[0].startswith('The SD must be from') and state(h)[3:5] == (177.5, 9.76)
check('B5 the Hp and Hd keys open a curve\'s form: OK keeps a new mean and SD, Cancel changes nothing, and each of the six refusals (a mean beyond '
      '10,000 either way, an SD of 0, of more than 1,000 or below 0, and an SD too small beside its mean for 12 digits) says so in a box and changes nothing',
      c1 and okp and all(refs) and okd and refd, (c1, okp, refs, okd, refd))
h, res, err = run(lambda h: h.tap(*K3).answer({'fxV': 200}))
v1 = err is None and state(h)[5] == 200
h, res, err = run(lambda h: h.tap(260, 60).answer({'fxV': -10000}))
v2 = err is None and state(h)[5] == -10000 and G(h, 'lrX0') <= -10000
h, res, err = run(lambda h: h.tap(*K3).answer({'fxV': 10000.5}))
v3 = err is None and boxes(h)[0].startswith('The value that was seen must be from') and state(h)[5] == 185.5
h, res, err = run(lambda h: h.tap(*K3).answer(CANCEL))
v4 = err is None and state(h)[5] == 185.5 and not h.msgboxes
check('B6 the Value key, and a tap on the numbers at the right, open the form for the value seen: OK keeps it (and a value far from both curves '
      'widens the chart to hold it), a value beyond 10,000 either way is refused with a box, and Cancel changes nothing', v1 and v2 and v3 and v4, (v1, v2, v3, v4))
# ---- B7 counted evidence: the forms
def counted(): return lambda h: h.press('Enter').choose(2)
h, res, err = run(then(counted(), lambda h: h.tap(*K1).answer({'fkK': 2, 'fkN': 6})))
pg = last(h, 'lrDrawC')
c1 = err is None and state(h)[6:8] == (2, 6) and 'P(E | Hp)' in alltext(pg) and '2 of 6' in alltext(pg)
refs = []
for ans, want in [({'fkN': 0}, 'n must be a whole number'), ({'fkN': 2.5}, 'n must be a whole number'), ({'fkN': 1000000001}, 'n must be a whole number'),
                  ({'fkK': 2, 'fkN': 1}, 'k must be a whole number'), ({'fkK': 0.5}, 'k must be a whole number'), ({'fkK': -1}, 'k must be a whole number')]:
    h, res, err = run(then(counted(), lambda h, ans=ans: h.tap(*K1).answer(ans)))
    refs.append(err is None and boxes(h) and boxes(h)[0].startswith(want) and state(h)[6:8] == (1, 1))
h, res, err = run(then(counted(), lambda h: h.tap(*K1).answer(CANCEL)))
c2 = err is None and state(h)[6:8] == (1, 1) and not h.msgboxes
h, res, err = run(then(counted(), lambda h: h.tap(260, 60).answer({'fkK': 1, 'fkN': 2})))
c3 = err is None and state(h)[6:8] == (1, 2)
check('B7 counted evidence: the Hp key (and a tap on P(E | Hp)) opens the form for k of n; OK keeps it and the page shows it, Cancel changes nothing, and '
      'each of the six refusals (n of 0, of 2.5 or above a billion; k above n, not whole, or below 0) says so in a box and changes nothing',
      c1 and all(refs) and c2 and c3, (c1, refs, c2, c3))
h, res, err = run(then(counted(), lambda h: h.tap(*K2).answer({'fdK': 5, 'fdN': 29, 'fdK2': 11880, 'fdN2': 2154000})))
pg = last(h, 'lrDrawC')
d1 = err is None and state(h)[8:12] == (5, 29, 11880, 2154000) and '× 11,880 of 2,154,000' in alltext(pg) and '5 of 29' in alltext(pg)
refs = []
for ans, want in [({'fdN': 0}, 'Each n must be'), ({'fdN2': 1.5}, 'Each n must be'), ({'fdN2': 1e9 + 1}, 'Each n must be'), ({'fdK': 0}, 'Each k must be'),
                  ({'fdK2': 0}, 'Each k must be'), ({'fdK': 1001}, 'Each k must be'), ({'fdK2': 0.5}, 'Each k must be')]:
    h, res, err = run(then(counted(), lambda h, ans=ans: h.tap(*K2).answer(ans)))
    refs.append(err is None and boxes(h) and boxes(h)[0].startswith(want) and state(h)[8:12] == (683, 1000, 1, 1))
h, res, err = run(then(counted(), lambda h: h.tap(260, 100).answer(CANCEL)))
d2 = err is None and state(h)[8:12] == (683, 1000, 1, 1) and len(h.inputs) == 1 and not h.msgboxes
check('B8 counted evidence: the Hd key (and a tap on P(E | Hd)) opens the form for one part or two; OK keeps them and the page shows "5 of 29" and '
      '"× 11,880 of 2,154,000"; Cancel changes nothing; each of the seven refusals (an n of 0, of 1.5 or above a billion; a k of 0 in either part, above its n, '
      'or not whole) says so in a box and changes nothing', d1 and all(refs) and d2, (d1, refs, d2))
# ---- B9 an LR of 0, of exactly 1, and the squares
h, res, err = run(then(counted(), lambda h: h.tap(*K1).answer({'fkK': 0, 'fkN': 6}), lambda h: h.tap(*K4), lambda h: h.tap(*K5), lambda h: h.press('Enter'),
                      lambda h: h.press('Enter').choose(5)))
pc, po = last(h, 'lrDrawC'), last(h, 'lrDrawO')
pt = [p for p in h.pages if p.func == 'lrPgEnd' and 'One LR, many starting odds' in alltext(p)]
ps = [p for p in h.pages if p.func == 'lrPgEnd' and 'Every number: counted evidence' in alltext(p)]
z1 = err is None and one(pc, 206, 188) == 'Hp is ruled out' and 'LR = 0' in alltext(pc) and 'Hp is ruled out' in alltext(po) and 'P(Hp | E) = 0' in alltext(po)
z2 = bool(pt) and alltext(pt[-1]).count('0 (Hp ruled out)') == 8 and bool(ps) and 'LR = 0: if Hp were true, this type could not have' in alltext(ps[-1])
z3 = res == 'LRLab: LR = 0, Hp is ruled out by the evidence; see LR_VALS' and G(h, 'LR_VALS')[0] == 0 and G(h, 'LR_VALS')[5] == 0
check('B9 an LR of 0 (k = 0 under Hp): the counted page says "Hp is ruled out", the ladder shows only the odds before and the panel P(Hp | E) = 0, the '
      'table gives "0 (Hp ruled out)" on all eight rows, the page of every number says why, and the program returns "%s"' % res, z1 and z2 and z3, (z1, z2, z3, res))
h, res, err = run(then(lambda h: h.press('Enter').choose(6).choose(5)))
pc = last(h, 'lrDrawC')
check('B10 an LR of exactly 1 (Lucy\'s denim fibers): "LR = 1", "no support for either account", in gray', err is None and 'LR = 1' in alltext(pc)
      and one(pc, 206, 188) == 'no support for' and one(pc, 206, 200) == 'either account', alltext(pc))
sq = {}
for ex_ in (2, 6, 7, 8):
    h = fresh(); h.execute('lrEx(%d)' % ex_); h.press('Enter'); h.execute('lrDrawC()')
    sc = [a for c_, a in h.log if c_ == 'RECT_P' and len(a) >= 6 and 44 <= a[1] <= 200 and 41 <= a[2] <= 140 and a[3] - a[1] == 2]
    cols = {}
    for a in sc: cols[a[5]] = cols.get(a[5], 0) + 1
    sq[ex_] = sorted(cols.values(), reverse=True)
check('B11 the 1,000 squares: 683 magenta for type O; none for the shoe mark (34,998 of 97,200,000 is fewer than 1 in 1,000); 172 light for the '
      'Walkers among the air weapons and 1 dark for the 0.25 caliber Walkers; 106 for the female clavicles with a fossa (%s)' % sq,
      sq == {2: [683, 317], 6: [1000], 7: [828, 172 - 1, 1], 8: [894, 106]} or sq == {2: [683, 317], 6: [1000], 7: [828, 171, 1], 8: [894, 106]}, sq)
# ---- B12 the ladder of odds
h, res, err = run(lambda h: h.tap(*K4))
po = last(h, 'lrDrawO')
t = alltext(po)
lp = -2; lq = lp + rl
o1 = err is None and 'odds 1 to 100' in t and ('P(Hp) = ' + '0.00990') in t and 'P(Hd) = 0.9901' in t and 'LR = 1.947' in t \
    and close([x for x in t if x.startswith('odds 1 to 5')][0][10:], 10 ** -lq) \
    and close([x for x in t if x.startswith('P(Hp | E) = ')][0][12:], 10 ** float(ref_logp(lq))) and close([x for x in t if x.startswith('P(Hd | E) = ')][0][12:], 10 ** float(ref_logp(-lq)))
h, res, err = run(lambda h: h.tap(*K4).press('Up', 'Up', 'Down', 'Right', 'Left', 'Left'))
seq = [[x for x in alltext(p) if x.startswith('odds ')][0] for p in pages(h, 'lrDrawO')]
o2 = seq == ['odds 1 to 100', 'odds 1 to 50', 'odds 1 to 20', 'odds 1 to 50', 'odds 1 to 20', 'odds 1 to 50', 'odds 1 to 100']
h, res, err = run(lambda h: h.tap(*K4).drag([(60, 120), (60, 121), (60, 50), (60, 35)]))
seq2 = [[x for x in alltext(p) if x.startswith('odds ')][0] for p in pages(h, 'lrDrawO')]
o3 = err is None and len(seq2) >= 3 and seq2[-1] != seq2[0]
h, res, err = run(lambda h: h.tap(*K4).tap(*K1).answer({'fpA': 231, 'fpB': 113}))
o4 = err is None and 'odds 231 to 113' in alltext(last(h, 'lrDrawO')) and G(h, 'lrPoT') == 1
h, res, err = run(lambda h: h.tap(*K4).tap(250, 50).answer({'fpA': 0.5}))
o5 = err is None and boxes(h) and boxes(h)[0].startswith('a and b must each be from 1 to 1,000,000,000') and G(h, 'lrPo') == 0.01
h, res, err = run(lambda h: h.tap(*K4).tap(*K1).answer(CANCEL))
o6 = err is None and G(h, 'lrPo') == 0.01 and not h.msgboxes
h, res, err = run(lambda h: h.tap(*K4).tap(*K4))
o7 = err is None and [p.func for p in h.pages if p.func in ('lrDrawM', 'lrDrawO')][-3:] == ['lrDrawM', 'lrDrawO', 'lrDrawM']
h, res, err = run(lambda h: h.tap(*K4).press('Esc'))
o8 = err is None and [p.func for p in h.pages if p.func in ('lrDrawM', 'lrDrawO')][-2:] == ['lrDrawO', 'lrDrawM'] and res is not None
check('B12 the ladder of odds (the Odds key): odds 1 to 100 before, P(Hp) 0.00990 and P(Hd) 0.9901, and after the evidence the odds, P(Hp | E) and '
      'P(Hd | E) to the digits shown; Up and Down (and Right and Left) walk the steps 1 to 100, 1 to 50, 1 to 20; a finger drags the gray line; the '
      'Prior key (and a tap on the numbers) types odds of a to b, a refused value changes nothing, Cancel changes nothing; Back (soft key 4) and Esc '
      'return to the chart', all((o1, o2, o3, o4, o5, o6, o7, o8)), (o1, o2, seq, o3, seq2, o4, o5, o6, o7, o8))
h, res, err = run(lambda h: h.tap(*K4).press('Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up',
                                             'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up', 'Up'))
lastp = pages(h, 'lrDrawO')[-1]
o9 = err is None and 'odds 1E9 to 1' not in alltext(lastp) and abs(G(h, 'lrPo') - 1e9) < 1e-3 and '1E9 to 1 is the top' in alltext(lastp)
check('B13 the odds before stop at 1,000,000,000 to 1, and a note says so (%s)' % [x for x in alltext(lastp) if x.startswith('odds')], o9,
      alltext(lastp))
# an LR too large for the ladder
h, res, err = run(lambda h: (h.tap(*K1).answer({'fmM': 0, 'fmS': 0.0001}), h.tap(*K2).answer({'fmM': 50, 'fmS': 1}), h.tap(*K3).answer({'fxV': 0}), h.tap(*K4), h.tap(*K5)))
pm, po = last(h, 'lrDrawM'), last(h, 'lrDrawO')
pt = [p for p in h.pages if p.func == 'lrPgEnd' and 'One LR, many starting odds' in alltext(p)]
big1 = err is None and one(pm, 206, 129) == '1E96' and one(pm, 206, 188) == 'extremely strong' and 'This LR is too large to draw' in alltext(po)
big2 = 'P(Hp | E) = > 0.9999' in alltext(po) and bool(pt) and G(h, 'LR_VALS')[0] == -1
check('B14 an LR too large to hold (a curve of SD 0.0001 at x, the other 50 SDs away): the strip reaches 1E96, "extremely strong support", the ladder '
      'says the LR is too large to draw and still works out the numbers, the table is drawn, and LR_VALS keeps -1 for the LR (%s)' % one(pm, 206, 80),
      big1 and big2, (alltext(pm), alltext(po)))
# ---- B15 the table of starting odds
tabs = {}
for name, sc in [('default', lambda h: h.tap(*K5)), ('typed 231 to 113', lambda h: (h.press('Enter').choose(6).choose(8), h.tap(*K5))),
                 ('1 to 1E9', lambda h: (h.tap(*K4).tap(*K1).answer({'fpA': 1, 'fpB': 1e9}), h.tap(*K5))),
                 ('100 to 1', lambda h: (h.tap(*K4).tap(*K1).answer({'fpA': 100, 'fpB': 1}), h.tap(*K5)))]:
    h, res, err = run(sc)
    pt = [p for p in h.pages if p.func == 'lrPgEnd' and 'One LR, many starting odds' in alltext(p)][-1]
    rows = sorted([(t.y, t.x, t.text, t.color if hasattr(t, 'color') else None) for t in pt.texts if t.x == 12 and 63 <= t.y <= 180])
    tabs[name] = [r[2] for r in rows]
want = {'default': ['1 to 1,000,000', '1 to 100,000', '1 to 10,000', '1 to 1,000', '1 to 100', '1 to 10', '1 to 1', '10 to 1'],
        'typed 231 to 113': ['1 to 1,000,000', '1 to 100,000', '1 to 10,000', '1 to 1,000', '1 to 100', '1 to 10', '1 to 1', '231 to 113', '10 to 1'],
        '1 to 1E9': ['1 to 1,000,000,000', '1 to 1,000,000', '1 to 100,000', '1 to 10,000', '1 to 1,000', '1 to 100', '1 to 10', '1 to 1', '10 to 1'],
        '100 to 1': ['1 to 1,000,000', '1 to 100,000', '1 to 10,000', '1 to 1,000', '1 to 100', '1 to 10', '1 to 1', '10 to 1', '100 to 1']}
h = fresh(); h.execute('lrEx(1)'); vals = []
for l in range(-6, 2):
    vals.append((h.execute('lrOdd(%r)' % (l + rl)), h.execute('lrPrL(lrPHp(%r))' % (l + rl))))
tv = all(close(a.split(' to ')[1] if a.startswith('1 to') else a.split(' to ')[0], 10 ** abs(l + rl)) and close(b, 10 ** float(ref_logp(l + rl))) for (a, b), l in zip(vals, range(-6, 2)))
check('B15 the table of one LR against many starting odds: the eight powers of ten, with the student\'s own odds in their place (equal to a row, between '
      'two rows, below all and above all), and each row\'s odds and chance after the evidence to the digits shown', tabs == want and tv, (tabs, vals))
# ---- B16 the menu, the examples, every number, help
h, res, err = run(lambda h: h.press('Enter').choose(0))
m0 = err is None and state(h) == st0 and len(h.chooses) == 1
h, res, err = run(lambda h: h.press('Enter').choose(6).choose(0))
m1 = err is None and state(h) == st0 and len(h.chooses) == 2
h, res, err = run(lambda h: h.press('Enter').choose(8))
m2 = err is None and res is not None and len(pages(h, 'lrDrawM')) == 1
h, res, err = run(lambda h: (h.press('Enter').choose(3), h.press('Enter').choose(1)))
m3 = err is None and [p.func for p in h.pages if p.func in ('lrDrawM', 'lrDrawO')] == ['lrDrawM', 'lrDrawO', 'lrDrawM']
h, res, err = run(lambda h: (h.press('Enter').choose(2), h.press('Enter').choose(1)))
m4 = err is None and [p.func for p in h.pages if p.func in ('lrDrawM', 'lrDrawC')] == ['lrDrawM', 'lrDrawC', 'lrDrawM'] and one(last(h, 'lrDrawM'), 206, 28) == 'x = 185.5 cm'
check('B16 the menu: Esc (Cancel) changes nothing, Esc at the examples changes nothing, Quit ends the program, and its items switch between the '
      'measurement, counted evidence and the ladder, each page drawn again from its own picture', all((m0, m1, m2, m3, m4)), (m0, m1, m2, m3, m4))
exs = {}
for n_ in range(1, 9):
    h, res, err = run(lambda h, n_=n_: h.press('Enter').choose(6).choose(n_))
    p_ = last(h, 'lrDrawM') if n_ == 1 else last(h, 'lrDrawC')
    exs[n_] = (err, [t.text for t in p_.texts if t.y in (193, 205) and t.x == 6], [t.text for t in p_.texts if t.y in (3, 15)])
check('B17 each of the eight examples loads, says where it comes from in two lines under the chart, and names its two accounts (%s)' % [exs[n_][1][0] for n_ in exs],
      all(e[0] is None and e[1][0].startswith('Lucy ') and e[2][0].startswith('Hp: ') and e[2][1].startswith('Hd: ') for e in exs.values()), exs)
h, res, err = run(lambda h: h.press('Enter').choose(5))
ps = [p for p in h.pages if p.func == 'lrPgEnd'][-1]
t = alltext(ps)
cr = ref_cross(181.6, 5.41, 177.5, 9.76)
e1 = err is None and 'Every number: a measurement' in t and 'The LR is above 1 for x from 175.6 to 191.2 cm,' in t and 'and it is largest, 2.05, at x = 183.4 cm.' in t \
    and abs(float(cr[1]) - 175.63) < 0.01 and abs(float(cr[2]) - 191.20) < 0.01 and abs(float(cr[3]) - 183.42) < 0.01 and abs(10 ** float(cr[4]) - 2.0492) < 0.0005
lrline = [x for x in t if x.startswith('LR = blue height / magenta height = ')][0]
e2 = close(lrline.split(' = ')[-1], 10 ** rl) and sig_shown(lrline.split(' = ')[-1]) == 6
h, res, err = run(lambda h: (h.press('Enter').choose(6).choose(7), h.press('Enter').choose(5)))
t = alltext([p for p in h.pages if p.func == 'lrPgEnd'][-1])
e3 = err is None and 'P(E | Hd) = 5 of 29  ×  11,880 of 2,154,000' in t and any(x.startswith('LR = 1 / 0.0009509 = 1,052') for x in t) \
    and 'it so is the prosecutor\'s fallacy (help page 7).' in t
h, res, err = run(lambda h: (h.press('Enter').choose(6).choose(2), h.press('Enter').choose(5)))
t2 = alltext([p for p in h.pages if p.func == 'lrPgEnd'][-1])
e4 = 'which is about 683.0 in 1,000.' in t2
h, res, err = run(lambda h: (h.press('Enter').choose(6).choose(6), h.press('Enter').choose(5)))
t3 = alltext([p for p in h.pages if p.func == 'lrPgEnd'][-1])
e5 = 'which is about 1 in 2,777.' in t3
check('B18 the page of every number: for the height, where the LR is above 1 (175.6 to 191.2 cm, mpmath %.4f to %.4f) and where it is largest (2.05 at '
      '183.4 cm), the LR to six digits; for the pellets, both parts and the product; for type O, "683.0 in 1,000", and for the shoe mark, "1 in 2,777"'
      % (cr[1], cr[2]), e1 and e2 and e3 and e4 and e5, (e1, e2, e3, e4, e5, t, t2, t3))
h, res, err = run(lambda h: h.press('Enter').choose(7).press('Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter'))
hp = [p for p in h.pages if p.func == 'lrPgEnd']
hl = []
for i in range(1, 9):
    h2, r2, e2_ = run(lambda h, i=i: h.press('Enter').choose(7).press(*(['Enter'] * (i - 1) + ['Esc'])))
    hl.append(e2_ is None and len([p for p in h2.pages if p.func == 'lrPgEnd']) == i and h2.pages[-1].func == 'lrDrawM' or (e2_ is None and i == 8))
check('B19 help: eight pages, turned by any key, and Esc on each one goes back to the chart', err is None and len(hp) == 8
      and [alltext(p)[0] for p in hp] == ['LRLab help %d/8: %s' % (i + 1, c) for i, (a, b, c) in enumerate(help_pages)] and all(hl), (len(hp), hl))
# ---- B21 the page of every number, for each kind of pair of curves
kinds_ = {}
for name, a1, a2, want in [('same curves', {'fmM': 177.5, 'fmS': 9.76}, None, ['The two curves are the same, so the LR is 1 for', 'every value of x.']),
                           ('Hp wider', {'fmM': 181.6, 'fmS': 12}, None, None),
                           ('equal SDs, Hp above', {'fmM': 181.6, 'fmS': 9.76}, None, ['The two SDs are equal, so the LR is above 1 for', 'every x above 179.6 cm, halfway between the means.']),
                           ('equal SDs, Hp below', {'fmM': 170, 'fmS': 9.76}, None, ['The two SDs are equal, so the LR is above 1 for', 'every x below 173.8 cm, halfway between the means.'])]:
    h, res, err = run(lambda h, a1=a1: (h.tap(*K1).answer(a1), h.press('Enter').choose(5)))
    t = alltext([p for p in h.pages if p.func == 'lrPgEnd'][-1])
    kinds_[name] = (err, [x for x in t if x.startswith('The ') and ('LR is' in x or 'SDs' in x or 'curves' in x)], t)
    if want:
        i = t.index(want[0]) if want[0] in t else -1
        kinds_[name] = (err is None and i >= 0 and t[i + 1] == want[1], t[i:i + 2] if i >= 0 else t)
    else:
        cr = ref_cross(181.6, 12, 177.5, 9.76)
        l1 = 'The LR is below 1 for x from %.1f to %.1f cm,' % (float(cr[1]), float(cr[2]))
        l2 = 'and it is smallest, %s, at x = %.1f cm.' % ('%.3g' % 10 ** float(cr[4]), float(cr[3]))
        kinds_[name] = (err is None and l1 in t and l2 in t, (l1, l2, [x for x in t if 'smallest' in x or 'below 1' in x]))
check('B21 the page of every number says, for each kind of pair of curves, where the LR is above 1 or below it: the same curves (1 everywhere), a wider '
      'blue curve (below 1 between two values, with its smallest value), equal SDs with the blue mean above or below (above 1 on one side of the '
      'halfway point)', all(v[0] is True for v in kinds_.values()), kinds_)
# ---- B22 the Table and the Menu from every page; taps where nothing is
h, res, err = run(then(counted(), lambda h: h.tap(*K5)))
t1 = err is None and any('One LR, many starting odds' in alltext(p) for p in h.pages if p.func == 'lrPgEnd') and h.pages[-1].func == 'lrDrawC'
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K5), h.press('Enter'), h.tap(*K6).choose(2)))
t2 = err is None and any('One LR, many starting odds' in alltext(p) for p in h.pages if p.func == 'lrPgEnd') and [p.func for p in h.pages][-1] == 'lrDrawC'
st_ = []
for tp in [(250, 150), (5, 5), (300, 210), (230, 20)]:
    h, res, err = run(lambda h, tp=tp: h.tap(*tp))
    st_.append(err is None and state(h) == st0 and not h.inputs and not h.chooses)
for tp in [(100, 100), (20, 150), (250, 170), (5, 5)]:
    h, res, err = run(then(counted(), lambda h, tp=tp: h.tap(*tp)))
    st_.append(err is None and state(h)[6:12] == (1, 1, 683, 1000, 1, 1) and not h.inputs)
h, res, err = run(lambda h: (h.tap(*K4), h.tap(250, 120), h.tap(250, 200), h.tap(*K2), h.tap(*K3)))
st_.append(err is None and G(h, 'lrPo') == 0.01 and not h.inputs and [p.func for p in h.pages if p.func in ('lrDrawM', 'lrDrawO')][-2:] == ['lrDrawO', 'lrDrawM'])
check('B22 the Table key works from the counted page and from the ladder, the Menu works from the ladder, and a tap where nothing is (the strip\'s '
      'labels, the two accounts\' lines, the words, the squares, the bars, the empty soft keys of the ladder; a tap on the curves moves the red line, B2) changes nothing and opens no form', t1 and t2 and all(st_), (t1, t2, st_))

# ---- B23 the ladder's two labels, found by the labels-under-random-use run (round 32): with an LR of exactly 1 and the odds
#      before dragged to the top of the ladder, the first file put "after" a row above "before", under the page's title
h, res, err = run(lambda h: (h.press('Enter').choose(6).choose(5), h.tap(*K4), h.drag([(60, 120), (60, 60), (60, 20)])))
po = last(h, 'lrDrawO')
lab = {t.text: t.y for t in po.texts if t.text in ('before', 'after') and t.x == 148}
check('B23 on the ladder, the label "after" never stands under the page\'s title and never within a row of "before": an LR of exactly 1 (Lucy\'s '
      'denim) with the odds before dragged to the top of the ladder puts "before" at row %s and "after" at row %s' % (lab.get('before'), lab.get('after')),
      err is None and set(lab) == {'before', 'after'} and lab['after'] >= 22 and abs(lab['after'] - lab['before']) >= 12, (lab, alltext(po)))
# ---- B24 odds of 1E10 and more as a power of ten, inside the table's column (the labels run found "1 to 121,578,972,671" in it)
cols = []
for kp, np_, k1, n1_ in [(1, 1000000000, 1, 1), (1, 1, 1, 1000000000), (1, 1, 1, 3000000)]:
    h, res, err = run(then(counted(), lambda h, a=(kp, np_): h.tap(*K1).answer({'fkK': a[0], 'fkN': a[1]}),
                           lambda h, b=(k1, n1_): h.tap(*K2).answer({'fdK': b[0], 'fdN': b[1], 'fdK2': 1, 'fdN2': 1}), lambda h: h.tap(*K5)))
    pt = [p for p in h.pages if p.func == 'lrPgEnd' and 'One LR, many starting odds' in alltext(p)][-1]
    cols += [(t.text, px(t.text), t.width) for t in pt.texts if t.x == 118 and 63 <= t.y <= 180]
check('B24 in the table of starting odds, odds of 1E10 or more are written with a power of ten and every entry of the column fits its 100 pixels '
      '(an LR of 1/1E9, of 1E9 and of 3E6: %s ... %s)' % (cols[0][0], cols[-1][0]),
      all(w_ <= wd for t_, w_, wd in cols) and any('E' in t_ for t_, w_, wd in cols), [c for c in cols if c[1] > c[2]])

# ---- B25 an LR from 1E10 to 1E12 in the big type, and odds beyond 1E999 (the labels-under-random-use run on the second file
#      found "LR = 245,376,658,173", 119 pixels in the 110 of the big type, and "1 to 3.74E153067611", 101 in the table's 100)
h, res, err = run(then(counted(), lambda h: h.tap(*K1).answer({'fkK': 1, 'fkN': 1}),
                       lambda h: h.tap(*K2).answer({'fdK': 1, 'fdN': 1000000000, 'fdK2': 1, 'fdN2': 245})))
pc = last(h, 'lrDrawC')
pcl = [t for t in pc.texts if t.text.startswith('LR = ')] if pc else []
h2, res2, err2 = run(lambda h: (h.tap(*K1).answer({'fmM': 0, 'fmS': 1}), h.tap(*K2).answer({'fmM': 7.2, 'fmS': 1}), h.tap(*K3).answer({'fxV': 0})))
pm2 = last(h2, 'lrDrawM')
pml = [t for t in pm2.texts if t.text.startswith('LR = ')] if pm2 else []
h3, res3, err3 = run(lambda h: (h.tap(*K1).answer({'fmM': 0, 'fmS': 0.0001}), h.tap(*K2).answer({'fmM': 100, 'fmS': 1}), h.tap(*K3).answer({'fxV': 0}),
                                h.tap(*K5)))
pt3 = [p for p in h3.pages if p.func == 'lrPgEnd' and 'One LR, many starting odds' in alltext(p)]
col3 = [(t.text, px(t.text), t.width) for t in pt3[-1].texts if t.x == 118 and 63 <= t.y <= 180] if pt3 else []
big = [(t.text, px(t.text, 2), t.width) for t in pcl + pml]
cap = [(t.text, px(t.text), t.width) for t in pc.texts if ' 1 in ' in t.text] if pc else []
check('B25 an LR of 1E10 or more is written with a power of ten in the big type and fits its 110 pixels (on the counted page and beside the '
      'chart: %s), "1 in N" takes a power of ten from 1E10 too and fits its 196 pixels (%s), and odds beyond 1E999 are written "> 1E999" in the '
      'table of starting odds, which fits its column (%s)'
      % (', '.join(t_ for t_, w_, wd in big if 'E' in t_), '; '.join(t_ for t_, w_, wd in cap), col3[0][0] if col3 else None),
      err is None and err2 is None and err3 is None and {'LR = 2.450E11', 'LR = 1.807E11'} <= set(t_ for t_, w_, wd in big)
      and all(w_ <= wd for t_, w_, wd in big + cap) and any('1 in 2.45E11' in t_ for t_, w_, wd in cap)
      and bool(col3) and all(t_ == '> 1E999 to 1' and w_ <= wd for t_, w_, wd in col3), (big, cap, col3, err, err2, err3))

# ---- B26 help page 6, two scales of words (Roger, 29 Nov 2026, 20:11: "note them both and say here's a difference to be aware of"):
#      the page says what the ENFSI guideline's own table and Aitken and Taroni each do, and the difference that it names holds in the
#      two programs: LRLab calls Lucy's LR of 1.947 weak support for Hp, and DNAMixLR's own dmVerbal, run in the harness from
#      programs/, calls it about equal support for Hp and Hd (and weak support only from 2)
h, res, err = run(lambda h: h.press('Enter').choose(7).press('Enter', 'Enter', 'Enter', 'Enter', 'Enter'))
p6 = [p for p in h.pages if p.func == 'lrPgEnd']
t6 = ' '.join(alltext(p6[5])) if len(p6) >= 6 else ''
lr_words = [x for x in alltext(last(h, 'lrDrawM')) if 'support' in x] if last(h, 'lrDrawM') else []
dm_src = [f for f in os.listdir('programs') if f.startswith('DNAMixLR_beta_ver') and f.endswith('.txt')]
hd = Harness(os.path.join('programs', sorted(dm_src)[-1]), idle_key=4, home_minus=True, seed=0)
dm = {x: hd.execute('dmVerbal(%r)' % x) for x in (1.947, 1.5, 0.6, 2.0, 2.5)}
h1, r1, e1 = run()
w1 = [x for x in alltext(last(h1, 'lrDrawM')) if 'support' in x or x == 'for Hp']
check('B26 help page 6 names both scales of words and the difference between them: the ENFSI guideline\'s own table (2015, p. 17) begins weak '
      'support at 2 and gives no words between 1 and 2, Aitken and Taroni begin it just above 1, and DNAMixLR follows the table; and the '
      'difference holds in the two programs: LRLab shows Lucy\'s LR of 1.947 as %s, and DNAMixLR\'s dmVerbal (%s) gives "%s" for 1.947, '
      '"%s" for 1.5, "%s" for 0.6 and "%s" for 2.5' % (' '.join(w1), sorted(dm_src)[-1], dm[1.947], dm[1.5], dm[0.6], dm[2.5]),
      err is None and 'LRLab help 6/8: Two scales of words' in t6 and "ENFSI's own guideline (2015, p. 17)" in t6 and 'begins weak' in t6
      and 'no words for an LR between 1 and' in t6 and 'Aitken and Taroni (2020) begin weak' in t6 and 'Here is a difference to be aware of.' in t6
      and 'about equal support for Hp and Hd.' in t6 and 'an LR of 1.947, is weak support for Hp' in t6
      and dm[1.947] == dm[1.5] == dm[0.6] == 'about equal support for Hp and Hd' and dm[2.5].startswith('weak support for') and dm[2.0].startswith('weak support for')
      and ' '.join(w1) == 'weak support for Hp', (t6[:300], dm, w1))

# ---- B20 the largest numbers that the forms take
big = []
h, res, err = run(lambda h: (h.tap(*K1).answer({'fmM': -9999.123456, 'fmS': 999.123456}), h.tap(*K3).answer({'fxV': -9999.123456})))
pm = last(h, 'lrDrawM'); big.append(err is None and one(pm, 206, 28) == 'x = ' + MINUS + '9,999.123456 cm')
h, res, err = run(then(counted(), lambda h: h.tap(*K1).answer({'fkK': 999999999, 'fkN': 1000000000}), lambda h: h.tap(*K2).answer({'fdK': 999999999, 'fdN': 1000000000, 'fdK2': 1, 'fdN2': 1000000000}),
                       lambda h: h.press('Enter').choose(5)))
pc = last(h, 'lrDrawC'); big.append(err is None and '999,999,999 of' in alltext(pc) and '1,000,000,000' in alltext(pc))
r_big = res
h, res, err = run(then(counted(), lambda h: h.tap(*K2).answer({'fdK': 1, 'fdN': 1000000000, 'fdK2': 1, 'fdN2': 1000000000}), lambda h: h.press('Enter').choose(5), lambda h: h.tap(*K4), lambda h: h.tap(*K5)))
pc = last(h, 'lrDrawC'); big.append(err is None and 'and 1 in 1.00E18 shows both parts.' in alltext(pc) and 'extremely strong' in alltext(pc))
r_big2 = res
bls = [box_lines('LRLab_beta_ver02', r_) for r_ in set(RETS)]
check('B20 the largest numbers that the forms take run without an error and are shown whole (a value of -9,999.123456 cm; k of n of a billion in '
      'two lines; a chance of 1 in 1E18); the %d different lines that LRLab returned in all these runs are %d to %d characters long and fit the five '
      'lines of the catalog\'s box' % (len(set(RETS)), min(len(r_) for r_ in RETS), max(len(r_) for r_ in RETS)),
      all(big) and all(len(b_) <= 5 for b_ in bls), (big, [b_ for b_ in bls if len(b_) > 5]))

# ---- B27-B29 what beta ver02 changed, on the screens: the digits of the LR beside the chart and on the page of every number, far
#          out in both tails, and the points where the LR is 1 for two SDs that differ only in their last digits (the Virtual
#          Calculator's tour shows the same screens: verify/round34/vc_record.txt)
def lr_screens(hp_, hd_, x_):
    h, res, err = run(lambda h: (h.tap(*K1).answer({'fmM': hp_[0], 'fmS': hp_[1]}), h.tap(*K2).answer({'fmM': hd_[0], 'fmS': hd_[1]}),
                                 h.tap(*K3).answer({'fxV': x_}), h.press('Enter').choose(5)))
    big = [t.text for t in last(h, 'lrDrawM').texts if t.text.startswith('LR = ') and (t.x, t.y) == (206, 80)]
    pg = alltext([p for p in h.pages if p.func == 'lrPgEnd'][-1])
    six_ = [x for x in pg if x.startswith('LR = blue height / magenta height = ')]
    return err, big, six_, pg


b27 = {}
for x_, want_big, want_six in ((10.5, 'LR = 3.269E6', '3.26902E6'), (11, 'LR = 1.628E5', '162,755'), (13.3, 'LR = 0.1653', '0.165299')):
    err_, big_, six_, _ = lr_screens((10, 1), (16, 1), x_)
    b27[x_] = (err_, big_, six_)
ok27 = all(e[0] is None and e[1] == [w1] and len(e[2]) == 1 and e[2][0].endswith(' = ' + w2)
           for e, (x_, w1, w2) in zip(b27.values(), ((10.5, 'LR = 3.269E6', '3.26902E6'), (11, 'LR = 1.628E5', '162,755'), (13.3, 'LR = 0.1653', '0.165299'))))
ex27 = [math.exp(((x_ - 16) ** 2 - (x_ - 10) ** 2) / 2) for x_ in (10.5, 11, 13.3)]
check('B27 the digits beside the chart and on the page of every number (curves of SD 1 at 10 and 16): an LR of e^15 = %s is "LR = 3.269E6" '
      'beside the chart and 3.26902E6 on the page, e^12 = %s is "LR = 1.628E5" and 162,755 (in full below 1,000,000, with six significant digits), '
      'and e^-1.8 = %s is "LR = 0.1653" and 0.165299 (beta ver01 wrote these in full up to 9,999,999,999 and 1E12)'
      % ('{:,.3f}'.format(ex27[0]), '{:,.3f}'.format(ex27[1]), '%.6f' % ex27[2]),
      ok27, b27)
b28 = {}
for x_ in (7500.0001, 7500.001):
    b28[x_] = lr_screens((500, 0.7), (4500, 0.3), x_)[:3]
ok28 = (b28[7500.0001][0] is None and b28[7500.0001][1] == ['LR = 2.879'] and b28[7500.0001][2][0].endswith(' = 2.87906')
        and b28[7500.001][0] is None and b28[7500.001][1] == ['LR = 8.022E7'] and b28[7500.001][2][0].endswith(' = 8.02234E7'))
ex28 = [mpmath.power(10, M12.lx(Decimal(repr(x_)), Decimal(500), Decimal('0.7'), Decimal(4500), Decimal('0.3'))) for x_ in (7500.0001, 7500.001)]
md28 = [M12.txt(M12.lr12(M12.l12(Decimal(repr(x_)), Decimal(500), Decimal('0.7'), Decimal(4500), Decimal('0.3'), v_)), 9999.5)
        for x_ in (7500.0001, 7500.001) for v_ in ('v1', 'v4')]


def tup_text(t):
    """a text tuple of lr12_model.txt as the screen writes it"""
    ds = str(t[1])
    if t[0] == 'f': return d_commas(ds[:-t[2]] + '.' + ds[-t[2]:] if t[2] else ds)
    return '%s.%sE%s' % (ds[0], ds[1:], str(t[2]).replace('-', MINUS))
check('B28 far out in both tails (Hp a mean of 500 and an SD of 0.7, Hd 4,500 and 0.3, x 10,000 SDs from both means): at x = 7,500.0001 the '
      'LR is "LR = 2.879" beside the chart and 2.87906 on the page of every number (the exact LR is %s), at 7,500.001 "LR = 8.022E7" and '
      '8.02234E7 (exact %s); in the model of the calculator\'s 12 digits, beta ver02\'s lrCalc gives the same four digits (%s and %s), and beta '
      'ver01\'s gave %s and %s'
      % (mpmath.nstr(ex28[0], 10), '{:,.1f}'.format(float(ex28[1])), tup_text(md28[1]), tup_text(md28[3]), tup_text(md28[0]), tup_text(md28[2])),
      ok28 and md28[1] == ('f', 2879, 3) and md28[3] == ('e', 8022, 7) and md28[0] != md28[1] and md28[2] != md28[3], b28)
err29, big29, six29, pg29 = lr_screens((5824, 624.922485918), (5824, 624.922485804), 5824)
cr29 = ref_cross(5824, 624.922485918, 5824, 624.922485804)
line29 = [x for x in pg29 if x.startswith('The LR is below 1 for x from ')]
top29 = [x for x in pg29 if x.startswith('and it is smallest, ')]
err29b, big29b, six29b, pg29b = lr_screens((181.6, 5.41), (181.6, 5.42), 185.5)
top29b = [x for x in pg29b if x.startswith('and it is largest, ')]
m12_29 = [M12.cross12(Decimal(5824), Decimal('624.922485918'), Decimal(5824), Decimal('624.922485804'), v_)[0] for v_ in (1, 2)]
check('B29 two SDs that differ only in their last three digits (624.922485918 and 624.922485804, one mean, 5,824): the page of every number says '
      '"%s" (mpmath: %s to %s); in the model of the calculator\'s 12 digits beta ver02\'s lrCross puts the first point at %s, and beta ver01\'s, '
      'which took ln(SD_d / SD_p) from the 12 digits of SD_d / SD_p, at %s; the smallest LR, 0.99999999982, is "%s" (beta ver01 wrote '
      '"1.000" under "The LR is below 1"), and for SDs of 5.41 and 5.42 and one mean the largest, 1.0018, is "%s" (beta ver01: 1.00)'
      % (line29[0] if line29 else None, mpmath.nstr(cr29[1], 10), mpmath.nstr(cr29[2], 10), m12_29[1], m12_29[0],
         top29[0] if top29 else None, top29b[0] if top29b else None),
      err29 is None and line29 == ['The LR is below 1 for x from 5,199 to 6,449 cm,'] and abs(m12_29[1] - Decimal('5199.0775')) < Decimal('0.001')
      and abs(m12_29[0] - Decimal('5199.0775')) > Decimal('0.5') and top29 == ['and it is smallest, just below 1, at x = 5,824 cm.']
      and err29b is None and top29b == ['and it is largest, 1.002, at x = 181.60 cm.'], (err29, line29, top29, top29b, pg29[:12]))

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
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the measured '
      'glyph widths)' % len(rep_), not cut, cut[:4])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program) is no wider than its width argument and ends inside the screen, '
      'at the glyph widths measured on the Virtual Calculator; every glyph used was measured there; every width argument is a whole number of 0 or more'
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 400, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item is longer than 30 characters (%d different items, the longest %d); no form label is longer than 14 characters (%d labels) '
      'and no help line longer than 47 (%d lines, the longest %d); no form title is longer than 31 (%d different titles on the 5 forms)'
      % (len(set(i for c_ in ALLC for i in c_.items)), max(len(i) for c_ in ALLC for i in c_.items), len(labs), len(helps), max(len(x) for x in helps), len(ititles)),
      not longi and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and max(len(t_) for t_ in ititles) <= 31 and len(ititles) == 6,
      (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], ititles))
# every MSGBOX of the source, with its number at its widest, and every box shown above
srcboxes = []
for mm in msgs:
    txt = re.sub(r'"\s*\+\s*lrT\(fmM\)\s*\+\s*"', MINUS + '9,999.123456', mm).strip('"')
    srcboxes.append((len(mb_lines(txt)), txt))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words (tools/msgbox_fit_v1.py): the %d boxes of the source, the mean '
      'in the one that names a number taken at its widest, "%s9,999.123456" (the most lines any of them takes: %d), and the %d different boxes shown '
      'above, among which every box of the source was shown at least once' % (len(srcboxes), MINUS, max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown)
      and all(any(b_.startswith(t_[:30]) for b_ in shown) for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
_new = os.path.basename(PROG); _cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)'
      % (len(titles_), max(titles_, key=len), max(len(t_) for t_ in titles_)), not _cut and len(titles_) >= 2 and max(len(t_) for t_ in titles_) <= 31, _cut[:4])
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
