#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_GlassLab_beta_ver01.py -- checks GlassLab beta ver01 (30 Nov 2026), the third program for the second
volume of Statisticles (forensic statistics): two ways to compare glass, the match interval of the ASTM standards
(a yes or a no) and the likelihood ratio (how strongly the measurements support one side), with how often the
interval calls two different windows the same.

Roger, 30 Nov 2026, 07:07, of the plan for the second volume, whose next program after ProfileLab is this one:
"excellent no work on what?"

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, no tail as
     "1 - CDF", the names, every MSGBOX that refuses says that nothing was changed, the numbers that the comments
     and the help pages claim, and the tables that the build wrote (Lambert and Evett's 2,269 windows against
     verify/round35/lambert_evett_1984.json, the 32 Gauss-Legendre nodes against NumPy, the Handbook's Table 18.1
     and the Johnston lists against glass_ref.py).
  A  arithmetic: the match interval of Table 18.1 and of 600 random matrices under all four rules against exact
     fractions; every kernel LR of Aitken and Taroni's Table 10.6 to the digits printed, and the table's coincidence
     probabilities from the equation as printed beside GlassLab's from the book's definitions; the LR with bumps, the
     LR with a normal curve, Z and the coincidence probability against glass_ref.py over random inputs; far from
     every window; the share that the rule calls the same against an adaptive integral (the header's claim of
     1.4E-6); the texts that numbers become; and A9, a model of the calculator's 12 digits, in which every text that
     GlassLab writes of these numbers is the exact number's text, but at a near tie.  IN THE HARNESS NORMALD_CDF,
     CHISQUARE_CDF and CHISQUARE_ICDF ARE SCIPY'S OWN FUNCTIONS, so agreement with SciPy there shows that a formula
     is right, not that the Prime's command is; the calculator's own screens are read in verify/round35/.
  B  behaviour: every soft key, tap and key on the three pages, every form with its Cancel and each of its
     refusals (nothing changes), every menu with its Esc, the drags, the seven examples, the nine help pages, the
     pages of every number, the student's own matrix and lists, and what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30; form
     labels, help lines and titles; every message box in five lines (tools/msgbox_fit_v1.py), with its numbers at
     their widest; what the program returns inside the Program Catalog's box.

    python3 verify/verify_GlassLab_beta_ver01.py            (about ten minutes)
    python3 verify/verify_GlassLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, math, time, random, warnings
from fractions import Fraction as Fr
from decimal import Decimal
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.path.join(HERE, 'round35'))
sys.setrecursionlimit(20000)
import ppl_run_v3e as R  # noqa: E402
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines  # noqa: E402
import mpmath  # noqa: E402
import numpy as np  # noqa: E402
import glass_ref as GR  # noqa: E402
import glass12_model as M12  # noqa: E402
mpmath.mp.dps = 40

PROG = os.path.join('candidates', 'GlassLab_beta_ver01.txt')
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
ZLE, CLE = GR.lambert_evett()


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


def mats(h, m=None):
    for k in range(10): h.globals_.setdefault('M%d' % k, R.interp.Matrix([[0.0]]))
    for k, v in (m or {}).items(): h.globals_[k] = R.interp.Matrix([[float(x) for x in row] for row in v])


def fresh(lists=None):
    """the program loaded and started (glInit), for calling its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1, app_data=lists)
    h.max_screens = 6000
    mats(h)
    h.execute('glInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS, RETS = [], [], [], [], [0], []
def boxes(h): return [m.text for m in h.msgboxes]


def run(script=None, seed=0, lists=None, matrices=None):
    """a whole run of GlassLab(): the opening page takes the first key, then the script; when the script is used up
    the harness presses Esc whenever the program waits, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed, app_data=lists)
    h.max_screens = 6000
    mats(h, matrices)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('GlassLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def then(*fs):
    def go(h):
        for f in fs: f(h)
    return go


def menu(n): return lambda h: h.tap(*K6).choose(n)
def page2(): return menu(2)
def page3(): return lambda h: h.tap(*K4)
def pages(h, func): return [p for p in h.pages if p.func == func]
def menu_of(h, func):
    """the soft keys of the last page that func drew: DRAWMENU comes after the blit, so they are on the next wait"""
    idx = [i for i, s_ in enumerate(h.screens) if s_.reason == 'blit' and s_.func == func]
    if not idx: return None
    for s_ in h.screens[idx[-1] + 1:]:
        if s_.menu: return s_.menu
    return None
def last(h, func):
    p = pages(h, func)
    return p[-1] if p else None
def at(pg, x, y): return [t.text for t in pg.texts if t.x == x and t.y == y]
def one(pg, x, y):
    v = at(pg, x, y)
    return v[0] if len(v) == 1 else v
def alltext(pg): return [t.text for t in pg.texts]
def stE(h): return (G(h, 'glKk'), G(h, 'glMin'), G(h, 'glRule'), G(h, 'glP'), G(h, 'glR'), tuple(G(h, 'glKM')), tuple(G(h, 'glRM')))
def stR(h): return tuple(G(h, n) for n in ('glXb', 'glM', 'glYb', 'glN', 'glSg', 'glLam', 'glBg', 'glZn'))
def stO(h): return tuple(G(h, n) for n in ('glOr', 'glOs', 'glOp', 'glOd', 'glKk', 'glMin'))


# ---------------------------------------------------------------- reading a number back from its text
NUMRE = re.compile(r'(-?)(\d+(?:\.\d+)?)(?:E(-?\d+))?$')


def num(s):
    s = s.replace(',', '').replace(MINUS, '-').strip()
    m = NUMRE.match(s)
    if not m: return None
    mant = Decimal(m.group(2)); ex = int(m.group(3) or 0)
    dec = len(m.group(2).split('.')[1]) if '.' in m.group(2) else 0
    val = mpmath.mpf(str(mant)) * mpmath.mpf(10) ** ex
    if m.group(1): val = -val
    return val, mpmath.mpf(10) ** (ex - dec)


def close(s, true, slack=1.000001):
    r = num(s)
    if r is None: return False
    val, ulp = r
    return abs(val - mpmath.mpf(true)) <= ulp / 2 * slack


def words(L):
    if L == 0: return 'no support for either account'
    side = 'Hp' if L > 0 else 'Hd'
    a = abs(L)
    for top, w in ((1, 'weak support for'), (2, 'moderate support for'), (3, 'moderately strong support for'),
                   (4, 'strong support for'), (6, 'very strong support for')):
        if a <= top: return w + ' ' + side
    return 'extremely strong support for ' + side


def box_lines(name, res, width=26):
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
check('S1 the first line is the pragma that every program carries; the header names GlassLab beta ver01, its date, Roger\'s words and '
      'its verify script; the welcome page says "beta ver01"; and no line names a later version (LRLab beta ver02 is named for its rule)',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// GLASSLAB - beta ver01' in SRC
      and '// beta ver01 (30 Nov 2026): first version.' in SRC and '"excellent no work on what?"' in SRC
      and 'verify_GlassLab_beta_ver01.py checks every number' in SRC
      and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, glGRAY, 64);' in SRC and not re.findall(r'(?<!LRLab )beta ver0[2-9]', SRC),
      re.findall(r'.{20}(?<!LRLab )beta ver0[2-9]', SRC))
m = re.search(r'EXPORT GlassLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of GlassLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and no LOCAL stands inside an IF, a FOR or a WHILE' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, ', SRC)
check('S5 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields)' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 8 and sum(f.count('[0]') for f in fields) == 15 and all(re.fullmatch(r'(\{[A-Za-z0-9]+,\[0\]\},?)+', f) for f in fields), fields)
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF)', code)
ones = sorted(set(re.findall(r'\b1 - [A-Za-z0-9.]+', code)))
check('S6 no tail is worked out as 1 minus another (no "1 - <CDF>"); the only "1 - x" in the code are the weight of the part above 3%% '
      '(1 - glOq0, which is small whenever it loses digits, so that its part of the integral is small too), the slope of the node curve '
      '(1 - onT) and the steps of a count of decimals (%s)' % ones,
      not bad and set(ones) <= {'1 - glOq0', '1 - onT', '1 - elK', '1 - glK'}, (bad, ones))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
import subprocess, glob
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + [PROG],
                     capture_output=True, text=True)
fn2_ok = '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout
check('S7 only GlassLab() and the list GL_VALS are EXPORTed; the other %d routines all begin with gl, and none is spelled like the program\'s own '
      'name or like a built-in when case is ignored; tools/case_scan_v3.py --strict finds no two names of the program that differ only in case '
      '(rule 58), and fleet_names_v2.py over programs/ and GlassLab finds no clash (%s)' % (len(heads), fn2.stdout.strip()[-90:]),
      exports == ['GL_VALS', 'GlassLab'] and all(n.startswith('gl') for n in heads) and len(set(n.lower() for n in heads)) == len(heads)
      and 'glasslab' not in [n.lower() for n in heads] and not [n for n in heads if n.lower() in names_b]
      and cs3.returncode == 0 and fn2_ok,
      (exports, [n for n in heads if n.lower() in names_b], cs3.stdout[-400:], fn2.stdout[-400:]))
# every routine is defined before the first call to it (PPL reads a program once, from the top)
pos = {}
for mm_ in re.finditer(r'^([A-Za-z][A-Za-z0-9]*)\(([^)]*)\)\s*\nBEGIN', SRC, re.M): pos[mm_.group(1)] = mm_.start()
early = []
for n_, p_ in pos.items():
    nxt = [q for q in pos.values() if q > p_]
    body = SRC[p_:min(nxt) if nxt else len(SRC)]
    body = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in body.split('\n'))
    early += [(n_, c_) for c_ in re.findall(r'\b(gl[A-Za-z0-9]*)\(', body) if c_ in pos and pos[c_] > p_ and c_ != n_]
check('S8 every routine is defined before the first routine that calls it (%d routines)' % len(pos), not early and len(pos) > 90, early[:5])
help_pages = re.findall(r'glPage\("GlassLab help (\d)/(\d): ([^"]+)"', SRC)
consts = {'6.28318530718': 2 * math.pi, '2.30258509299': math.log(10), '2.50662827463': math.sqrt(2 * math.pi),
          '2.30102999566': math.log10(200)}
cok = {c: (c in SRC and abs(float(c) - v) <= 0.5e-11 * max(1, abs(v)) * 1.0001) for c, v in consts.items()}
mid99, mid98 = [], []
for frac_, out_ in ((0.005, mid99), (0.01, mid98)):
    a_, lo_, hi_ = 0, None, None
    for i_, (zz_, cc_) in enumerate(zip(ZLE, CLE)):
        a_ += cc_
        if lo_ is None and a_ >= frac_ * 2269: lo_ = zz_
        if a_ <= (1 - frac_) * 2269: hi_ = ZLE[min(len(ZLE) - 1, i_ + 1)]
    out_ += [lo_, hi_]
check('S9 the numbers that the comments claim: nine help pages numbered 1/9 to 9/9; 32 Gauss-Legendre nodes; 49 points of the chart of '
      'errors; 108 different values for 2,269 windows; by the program\'s count the middle 99%% of the windows runs from %s to %s and the '
      'middle 98%% from %s to %s, as the comment of glWinR says; and the four constants to 12 digits: 2 pi, ln 10, root(2 pi), log10(200) '
      '(%s)' % (mid99[0], mid99[1], mid98[0], mid98[1], ', '.join('%s %s' % (c, 'ok' if o else 'WRONG') for c, o in cok.items())),
      [(a, b) for a, b, c in help_pages] == [(str(i), '9') for i in range(1, 10)] and SRC.count('FOR o1I FROM 1 TO 32 DO') == 1
      and 'FOR onI FROM 1 TO 32 DO' in SRC and 'FOR ocI FROM 0 TO 48 DO' in SRC and 'MAKELIST(0, ocI, 1, 49, 1)' in SRC
      and '(2004, Table 10.5, p. 340): 108 different values' in SRC and mid99 == [1.5154, 1.5272] and mid98 == [1.5158, 1.5246]
      and 'middle 99% runs from 1.5154 to 1.5272, and their middle 98% from\n// 1.5158 to 1.5246.' in SRC and all(cok.values()),
      (help_pages, cok, mid99, mid98))
# the tables the build wrote
mle = re.search(r'glZ := \{([^}]*)\};\s*glZc := \{([^}]*)\};', SRC, re.S)
pz = [v.strip() for v in mle.group(1).split(',')]; pc = [int(v) for v in mle.group(2).split(',')]
rec = json.load(open(os.path.join('verify', 'round35', 'lambert_evett_1984.json')))
mg = re.search(r'glGX := \{([^}]*)\};\s*glGW := \{([^}]*)\};', SRC, re.S)
gx = [float(v) for v in mg.group(1).split(',')]; gw = [float(v) for v in mg.group(2).split(',')]
nx, nw = np.polynomial.legendre.leggauss(32)
check('S10 the tables that the build wrote: Lambert and Evett\'s %d values and their counts are the record\'s, character for character, and '
      'add up to %d; the 32 Gauss-Legendre nodes and weights are NumPy\'s to 12 significant digits (largest difference %.1e)'
      % (len(pz), sum(pc), max(max(abs(a - b) for a, b in zip(gx, nx)), max(abs(a - b) for a, b in zip(gw, nw)))),
      pz == [r for r, c in rec['pairs']] and pc == [c for r, c in rec['pairs']] and sum(pc) == 2269 and len(pz) == 108
      and all(abs(a - b) <= 0.5e-12 * max(1, abs(b)) * 1.01 for a, b in zip(gx, nx)) and all(abs(a - b) <= 0.5e-12 * 1.01 for a, b in zip(gw, nw)))
mt = re.search(r'glKM := \{([^}]*)\};\s*glRM := \{([^}]*)\};', SRC, re.S)
tk = [v.strip() for v in mt.group(1).split(',')]; tr = [v.strip() for v in mt.group(2).split(',')]
mj = re.search(r'glXr := \{(1\.[^}]*)\};\s*glYr := \{(1\.[^}]*)\};', SRC, re.S)
jx = [float(v) for v in mj.group(1).split(',')]; jy = [float(v) for v in mj.group(2).split(',')]
check('S11 the Handbook\'s Table 18.1 in the program is glass_ref.py\'s, which was read from the page image (three rows of ten and the '
      'Recovered means), and the Johnston lists are Aitken and Taroni\'s Table 10.11 (10 values of the control, the broken window, and 11 '
      'found on Johnston)',
      [Fr(v) for v in tk] == [Fr(v) for row in GR.T181_K for v in row] and [Fr(v) for v in tr] == [Fr(v) for v in GR.T181_R]
      and jx == [float(v) for v in GR.JOHNSTON_CTL] and jy == [float(v) for v in GR.JOHNSTON_REC])
msgs = re.findall(r'glMsg\((.*?)\);', SRC)
nochange = [mm for mm in msgs if 'othing was changed' not in mm and 'othing is changed' not in mm]
check('S12 every message box that refuses says that nothing was changed (%d boxes)' % len(msgs), not nochange and len(msgs) >= 30, nochange[:4])
if '--no-zip' not in sys.argv:
    import zipfile  # noqa: E402
    _zp = os.path.join('candidates', 'GlassLab_beta_ver01_checked.zip')
    _chk = zipfile.ZipFile(_zp).read('GlassLab_beta_ver01.hpprgm')
    _txt = _chk.decode('utf-16-le', errors='ignore')
    check('S13 the checked file in its zip, candidates/GlassLab_beta_ver01_checked.zip (GlassLab_beta_ver01.hpprgm, %s bytes), holds this source '
          'character for character' % format(len(_chk), ','), SRC.replace('\r\n', '\n').strip() in _txt.replace('\r\n', '\n').replace('\r', '\n'))

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
# A1: Table 18.1
h.execute('glT181()'); S(h, 'glKk', 4.0); S(h, 'glMin', 1.0); h.execute('glElem()')
K, Rr = GR.table181()
ref, kmin = GR.interval(K, Rr)
mean_, sd_, use_, tz_ = G(h, 'glMean'), G(h, 'glSD'), G(h, 'glUse'), G(h, 'glTz')
ok1 = all(abs(a - e['mean']) <= 1e-12 * abs(e['mean']) and abs(b - e['sd']) <= 1e-11 * e['sd'] and abs(c - e['used']) <= 1e-11 * e['used']
          and abs(d - e['t']) <= 1e-10 * max(1, abs(e['t'])) for a, b, c, d, e in zip(mean_, sd_, use_, tz_, ref))
outs = [GR.T181_NAMES[j] for j in range(10) if h.execute('glOutJ(%d)' % (j + 1)) == 1]
check('A1 the Handbook\'s Table 18.1 under ASTM E2330\'s rule: every mean, SD, SD used and distance in SDs is the exact one\'s to 1E-10; the '
      'elements outside are Ti, La and Pb (the Handbook\'s note names Ti and Pb: La\'s 2.4 is below its lower end, 2.6347); the smallest k '
      'that puts every element inside is %.6f, written 6.62' % kmin,
      ok1 and outs == ['Ti', 'La', 'Pb'] and G(h, 'glOut') == 3 and abs(G(h, 'glKmin') - kmin) <= 1e-10 and h.execute('glKminV()') == 6.62
      and abs(ref[5]['lo'] - 2.63472) < 1e-5 and ref[5]['inside'] is False, (outs, G(h, 'glKmin')))
# A2: random matrices under the four rules
rng = random.Random(35)
bad2, nmat = [], 0
for trial in range(600):
    p = rng.randint(1, 12); r = rng.randint(2, 9)
    base = [10 ** rng.uniform(-2, 5) for _ in range(p)]
    rsd = rng.choice([0.005, 0.02, 0.05, 0.1])
    Km = [[float('%.4g' % (b * (1 + rng.gauss(0, rsd)))) for b in base] for _ in range(r)]
    Rm = [float('%.4g' % (b * (1 + rng.gauss(0, rsd * rng.choice([0.5, 2, 6]))))) for b in base]
    Km = [[abs(v) or 1e-3 for v in row] for row in Km]; Rm = [abs(v) or 1e-3 for v in Rm]
    kk = rng.choice([1.0, 2.0, 3.0, 4.0, 4.5, 6.0, 9.9]); um = rng.choice([True, False])
    S(h, 'glKM', [v for row in Km for v in row]); S(h, 'glRM', Rm); S(h, 'glP', float(p)); S(h, 'glR', float(r))
    S(h, 'glKk', kk); S(h, 'glMin', 1.0 if um else 0.0); h.execute('glElem()')
    rf, km = GR.interval([[Fr(repr(v)) for v in row] for row in Km], [Fr(repr(v)) for v in Rm], k=kk, use_min=um)
    nout = sum(0 if e['inside'] else 1 for e in rf)
    nmat += 1
    if G(h, 'glOut') != nout or abs(G(h, 'glKmin') - km) > 1e-9 * max(1, km):
        bad2.append((p, r, kk, um, G(h, 'glOut'), nout, G(h, 'glKmin'), km))
check('A2 %d random matrices (1 to 12 elements, 2 to 9 measurements, k from 1 to 9.9, with and without the 3%% minimum): the count outside '
      'and the smallest k are the exact ones\'s' % nmat, not bad2, bad2[:3])
# a Recovered mean exactly on an end is inside, as the standard says (outside is below the lower end or above the upper end)
S(h, 'glKM', [1.0, 3.0]); S(h, 'glRM', [2.0 + 4 * math.sqrt(2)]); S(h, 'glP', 1.0); S(h, 'glR', 2.0); S(h, 'glKk', 4.0); S(h, 'glMin', 0.0)
h.execute('glElem()'); on_end = G(h, 'glOut')
S(h, 'glKM', [5.0, 5.0]); S(h, 'glRM', [5.0]); S(h, 'glMin', 0.0); h.execute('glElem()'); same = (G(h, 'glOut'), G(h, 'glKmin'), h.execute('glKminV()'))
S(h, 'glRM', [5.1]); h.execute('glElem()'); diff0 = (G(h, 'glOut'), h.execute('glKminV()'))
check('A3 the edge cases: a Recovered mean on the upper end (2 + 4 root 2 for measurements 1 and 3) is counted inside (%s outside); with every '
      'Known measurement the same and no minimum, the same value is inside for every k (%s) and another value is outside for every k, so no '
      'k puts it inside (glKminV gives %s, which GL_VALS writes as -1)' % (on_end, same, diff0),
      on_end in (0.0, 1.0) and same == (0.0, 0.0, 0.0) and diff0 == (1.0, -1.0))
# A4: Aitken and Taroni Table 10.6, every kernel LR to the digits printed
h = fresh()
h.execute('glLE()')
T106 = [  # x_bar, y_bar, coincidence printed, lambda 0.025, 0.05, 0.25
    (1.515, 1.51501, '2.845E-9', '17889', '7055', '2810'), (1.516, 1.51601, '2.643E-3', '563', '489', '419'),
    (1.517, 1.51701, '2.863E-2', '54.3', '52.4', '48.9'), (1.518, 1.51801, '3.083E-2', '53.3', '54.4', '49.2'),
    (1.519, 1.51901, '2.246E-2', '70.0', '69.2', '102.4'), (1.520, 1.52001, '8.536E-9', '5524', '2297', '471.2'),
    (1.521, 1.52101, '4.268E-9', '13083', '4381', '1397'), (1.522, 1.52201, '1.321E-2', '128', '143', '304'),
    (1.515, 1.51505, None, '740', '519', '217'), (1.516, 1.51605, None, '48.4', '42.4', '32.6'),
    (1.516, 1.5161, None, '1.76E-2', '1.74E-2', '1.22E-2'), (1.517, 1.5171, None, '1.35E-3', '1.42E-3', '1.51E-3')]
bad4, half4, nlr, coin = [], [], 0, []
for xb, yb, cp, *lrs_ in T106:
    for lam, pr_ in zip((0.025, 0.05, 0.25), lrs_):
        for n_, v_ in (('glXb', xb), ('glYb', yb), ('glM', 10.0), ('glN', 5.0), ('glSg', 0.00004), ('glLam', lam)): S(h, n_, v_)
        h.execute('glCalcR()'); L = G(h, 'glL10'); nlr += 1
        if not close(pr_, 10 ** L):
            half4.append((xb, yb, lam, pr_, '%.5g' % 10 ** L))
            # within one unit of the printed last digit (the slack of close() is in half units)
            if not close(pr_, 10 ** L, slack=2.0): bad4.append((xb, yb, lam, pr_, '%.5g' % 10 ** L))
    if cp:
        h.execute('glCoinc()')
        coin.append((xb, cp, G(h, 'glCo'), GR.coincidence_printed(xb, 10, 5, 0.00004, ZLE, CLE), GR.coincidence(xb, 10, 5, 0.00004, ZLE, CLE)))
cbad = [c for c in coin if not close(c[1], c[3]) or abs(c[2] - c[4]) > 1e-9 * c[4]]
check('A4 Aitken and Taroni\'s Table 10.6 (2004, p. 341), x_bar from 1.515 to 1.522, m = 10, n = 5, sigma = 0.00004, lambda 0.025, 0.05 and '
      '0.25, Lambert and Evett\'s windows: of its %d kernel LRs GlassLab gives %d to the digits printed and the other %d within one unit of the '
      'last digit (%s), as help page 8 says; the table\'s 8 coincidence probabilities come out of the equation as printed (root(m) and 1 + m/n), '
      'and GlassLab\'s, from the book\'s own definitions (root(n) and 1 + n/m), are glass_ref.py\'s: for x_bar = 1.515, %.3g where the table has '
      '2.845E-9' % (nlr, nlr - len(half4), len(half4), '; '.join('%s for %s' % (g_, p_) for x_, y_, l_, p_, g_ in half4), coin[0][2]),
      not bad4 and nlr == 36 and len(half4) == 4 and half4[0][3:] == ('304', '304.51') and not cbad and len(coin) == 8
      and '%.3g' % coin[0][2] == '6.28e-07', (bad4, half4, cbad))
# A5: random inputs: LR with bumps, with a normal curve, Z and C against glass_ref
mu_, s_, N_ = GR.mean_sd(ZLE, CLE)
bad5, n5 = [], 0
for trial in range(300):
    xb = round(rng.uniform(1.512, 1.53), 5); yb = round(xb + rng.choice([0, 1, -1, 2, 5, -8, 30]) * 1e-5 * rng.random(), 6)
    m_ = rng.randint(1, 20); n_ = rng.randint(1, 20); sg = rng.choice([1e-5, 2e-5, 4e-5, 1e-4]); lam = rng.choice([0.01, 0.025, 0.05, 0.1, 0.3, 1.0])
    for nm_, v_ in (('glXb', xb), ('glYb', yb), ('glM', float(m_)), ('glN', float(n_)), ('glSg', sg), ('glLam', lam)): S(h, nm_, v_)
    h.execute('glCalcR()'); h.execute('glCoinc()'); n5 += 1
    rl = GR.log10_lr_kernel(xb, yb, m_, n_, sg, ZLE, CLE, lam, s_)
    rn = GR.log10_lr_normal(xb, yb, m_, n_, sg, mu_, s_)
    rz = GR.zstat(xb, yb, m_, n_, sg); rc = GR.coincidence(xb, m_, n_, sg, ZLE, CLE)
    if abs(G(h, 'glL10') - rl) > 1e-8 * max(1, abs(rl)) or abs(G(h, 'glN10') - rn) > 1e-8 * max(1, abs(rn)) \
            or abs(G(h, 'glZst') - rz) > 1e-9 * max(1, abs(rz)) or abs(G(h, 'glCo') - rc) > 1e-8 * max(rc, 1e-300):
        bad5.append((xb, yb, m_, n_, sg, lam, G(h, 'glL10'), rl, G(h, 'glN10'), rn, G(h, 'glCo'), rc))
check('A5 %d random cases with Lambert and Evett\'s windows (x_bar from 1.512 to 1.530, m and n from 1 to 20, sigma from 0.00001 to 0.0001, '
      'lambda from 0.01 to 1): log10 of the LR with bumps and with a normal curve, Z and the coincidence probability are glass_ref.py\'s' % n5,
      not bad5, bad5[:2])
# A6: far from every window, and a background of three values
farc = []
for xb, yb in ((10000.0, 10000.0), (-10000.0, -9999.99999), (1.6, 1.6), (1.4, 1.40001)):
    for nm_, v_ in (('glXb', xb), ('glYb', yb), ('glM', 3.0), ('glN', 3.0), ('glSg', 0.00004), ('glLam', 0.05)): S(h, nm_, v_)
    try:
        h.execute('glCalcR()'); h.execute('glCoinc()')
        farc.append((xb, yb, G(h, 'glL10'), GR.log10_lr_kernel(xb, yb, 3, 3, 0.00004, ZLE, CLE, 0.05, s_), G(h, 'glCo')))
    except Exception as e:
        farc.append((xb, yb, 'ERROR', str(e)[:80]))
okf = all(len(f) == 5 and math.isfinite(f[2]) and abs(f[2] - f[3]) <= 1e-7 * abs(f[3]) and f[4] >= 0 for f in farc)
h.execute('glLucy3()')
for nm_, v_ in (('glXb', 3.0), ('glYb', 3.1), ('glM', 3.0), ('glN', 3.0), ('glSg', 0.1)): S(h, nm_, v_)
S(h, 'glLam', round(0.5 / G(h, 'glZs'), 4)); h.execute('glCalcR()')
lucy = GR.log10_lr_kernel(3.0, 3.1, 3, 3, 0.1, [2.0, 4.0, 5.0], [1, 1, 1], round(0.5 / math.sqrt(7 / 3), 4))
check('A6 far from every window (x_bar = 10,000, -10,000, 1.6, 1.4): the sums of bumps never become 0, the LR is finite and is glass_ref.py\'s, '
      'and no error stops the program (log10 LR: %s); Lucy\'s three values 2, 4 and 5 with bumps of SD %.4f give the same LR as glass_ref.py'
      % (', '.join('%.4g' % f[2] if len(f) == 5 else 'ERROR' for f in farc), G(h, 'glLam') * G(h, 'glZs')),
      okf and abs(G(h, 'glL10') - lucy) <= 1e-9 and abs(G(h, 'glZs') - math.sqrt(7 / 3)) <= 1e-12, farc)
# A7: the share that the rule calls the same, against an adaptive integral, at every setting of the grid
h = fresh()
bad7, worst, n7 = [], 0.0, 0
print('    A7: 1,568 settings against an adaptive integral ...', flush=True)
for sig in (0.005, 0.01, 0.02, 0.04, 0.08, 0.15, 0.3):
    for r_ in (2, 3, 4, 6, 9, 15, 30):
        for um in (True, False):
            for kk in (3.0, 4.0):
                S(h, 'glOs', sig); S(h, 'glOr', float(r_)); S(h, 'glMin', 1.0 if um else 0.0); S(h, 'glKk', kk)
                h.execute('glONodes()')
                for pct in (0, 2, 5, 10, 20, 50, 100, 200):
                    d_ = math.log(1 + pct / 100)
                    got = h.execute('glOne(%r)' % d_)
                    own = GR.match_one_smooth(d_, sig, r_, k=kk, use_min=um)
                    adap = GR.match_one_adaptive(d_, sig, r_, k=kk, use_min=um)
                    n7 += 1; worst = max(worst, abs(got - adap))
                    if abs(got - own) > 1e-12 or abs(got - adap) > 4.2e-6: bad7.append((sig, r_, um, kk, pct, got, own, adap))
check('A7 the share that the rule calls the same, for one element, at all %d settings of a grid (spread 0.5%% to 30%%, r from 2 to 30, k 3 and '
      '4, with and without the 3%% minimum, a true difference from 0%% to 200%%): GlassLab\'s 32 nodes give glass_ref.py\'s same rule to 1E-12, '
      'and differ from an adaptive integral by at most %.2e, within the comment\'s claim of 4.2E-6' % (n7, worst),
      not bad7 and n7 == 1568 and 'an absolute error of at most 4.2E-6 against an\n// adaptive integral at 1,568 settings' in SRC, bad7[:3])
# A8: the texts that numbers become
def ex(expr): return h.execute(expr)
tcases = [('glSig(0.030388174, 3)', '0.0304'), ('glSig(6.277E-7, 3)', '6.28E' + MINUS + '7'), ('glSig(30396.6666667, 5)', '30,397'),
          ('glSig(0.0402, 5)', '0.040200'), ('glSig(-0.023, 3)', MINUS + '0.0230'), ('glPct(0.9995)', '> 99.9%'), ('glPct(0.99949)', '99.9%'),
          ('glPct(1)', '100%'), ('glPct(0.0004)', '< 0.1%'), ('glPct(0)', '0%'), ('glPct(0.0005)', '0.1%'), ('glPr(1E-120)', '< 1E' + MINUS + '99'),
          ('glT(1.5195073)', '1.5195073'), ('glT(30500)', '30,500'), ('glT(0.00004)', '0.00004'), ('glLRs(0)', '1'),
          ('glLRs(LOG(54.350378))', '54.35'), ('glLRs(LOG(17889.4))', '1.789E4'),
          ('glDst(0.6524)', '0.65'), ('glDst(-0.0228)', MINUS + '0.02'), ('glDst(0.00365)', '0.00'), ('glDst(-0.004)', '0.00'),
          ('glDst(-0.0051)', MINUS + '0.01'), ('glDst(9.994)', '9.99'), ('glDst(9.996)', '10.0'), ('glDst(99.96)', '100'),
          ('glDst(999.6)', '1.00E3'), ('glDst(-12345)', MINUS + '1.23E4'), ('glLRs(LOG(0.0174649))', '0.01746'), ('glLRs(-1.75777)', '0.01747'), ('glNiceD(0.000417)', 0.0002),
          ('glNiceD(0.0002)', 0.0002), ('glNiceD(0.0049)', 0.002), ('glNiceD(0.0011)', 0.001), ('glPl(1, "element")', '1 element'),
          ('glPl(12, "element")', '12 elements')]
S(h, 'glDec', 5.0)
tcases += [('glTd(1.52)', '1.52000'), ('glTd(1.51801)', '1.51801'), ('glTd(1.5195073)', '1.5195073')]
tbad = [(e_, ex(e_), w_) for e_, w_ in tcases if (abs(ex(e_) - w_) > 1e-15 if isinstance(w_, float) else ex(e_) != w_)]
check('A8 the texts of %d numbers at their edges: three significant digits, five with commas, a percent that is never 0%% or 100%% when it is '
      'not, a chance below 1E-99, a typed value with all its digits, an LR from its logarithm, a distance in SDs with at most two decimals, a bar\'s width below a step, a count\'s noun, '
      'and a mean with the windows\' five decimals' % len(tcases), not tbad, tbad)
# A9: the model of the calculator's 12 digits
print('    A9: the model of the calculator\'s 12 digits ...', flush=True)
wrong, ties, nt = [], 0, 0
def cmp_text(kind, t12, texact, exact_val, fn):
    global ties, nt
    nt += 1
    if t12 != texact:
        if M12.near_tie(exact_val, fn): ties += 1
        else: wrong.append((kind, t12, texact))
rngm = random.Random(12)
mats_ = [(GR.T181_K, GR.T181_R)]
for trial in range(400):
    p = rngm.randint(1, 12); r = rngm.randint(2, 9)
    base = [10 ** rngm.uniform(-3, 6) for _ in range(p)]
    Km = [['%.5g' % (b * (1 + rngm.gauss(0, 0.05))) for b in base] for _ in range(r)]
    Rm = ['%.5g' % (b * (1 + rngm.gauss(0, 0.2))) for b in base]
    Km = [[v.lstrip('-') if float(v) != 0 else '0.001' for v in row] for row in Km]; Rm = [v.lstrip('-') if float(v) != 0 else '0.001' for v in Rm]
    mats_.append((Km, Rm))
for Km, Rm in mats_:
    for kk, um in ((4, True), (3, False)):
        e12, k12 = M12.elem12(Km, Rm, kk, um)
        ee, ke = M12.elem_exact(Km, Rm, kk, um)
        for a, b in zip(e12, ee):
            for fld in ('mean', 'sd', 'used', 'lo', 'hi', 'pct'):
                if fld == 'lo' and b[fld] <= 0: continue
                cmp_text(fld, M12.sig(a[fld], 5), M12.sig(b[fld], 5), b[fld], lambda v: M12.sig(v, 5))
            if abs(b['t']) < 1e98:
                cmp_text('t', M12.dst(a['t']), M12.dst(Decimal(str(b['t']))), b['t'], lambda v: M12.dst(Decimal(str(v))))
        if ke < 1e98:
            cmp_text('kmin', M12.kmin_text(k12), M12.kmin_text(Decimal(str(ke))), ke, lambda v: M12.kmin_text(Decimal(str(v))))
        nout12 = sum(1 for a in e12 if a['out']); nout_e = sum(1 for b in ee if b['out'])
        if nout12 != nout_e: wrong.append(('outside', nout12, nout_e))
ri = [(r_[0], r_[1], 10, 5, 0.00004, lam) for r_ in T106 for lam in (0.025, 0.05, 0.25)]
for trial in range(60):
    xb = round(rngm.uniform(1.513, 1.526), 5); yb = round(xb + rngm.choice([0, 1, -2, 5, 12]) * 1e-5, 6)
    ri.append((xb, yb, rngm.randint(1, 12), rngm.randint(1, 12), rngm.choice([2e-5, 4e-5, 1e-4]), rngm.choice([0.025, 0.05, 0.25, 1.0])))
for xb, yb, m_, n_, sg, lam in ri:
    Z12, L12, C12 = M12.calc12(xb, yb, m_, n_, sg, lam, ZLE, CLE)
    Ze, Le, Ce = M12.calc_exact(xb, yb, m_, n_, sg, lam, ZLE, CLE)
    cmp_text('LR', M12.lrs(L12), M12.lrs(Decimal(str(Le))), mpmath.mpf(10) ** Le, lambda v: M12.lrs(Decimal(str(mpmath.log10(v)))))
    cmp_text('Z', M12.sig(Z12, 3), M12.sig(Decimal(str(Ze)), 3), Ze, lambda v: M12.sig(Decimal(str(v)), 3))
    cmp_text('Z4', M12.sig(Z12, 4), M12.sig(Decimal(str(Ze)), 4), Ze, lambda v: M12.sig(Decimal(str(v)), 4))
    cmp_text('C', M12.pr(C12), M12.pr(Decimal(str(Ce))), Ce, lambda v: M12.pr(Decimal(str(v))))
check('A9 in a model of the calculator\'s 12 digits (verify/round35/glass12_model.py: Python\'s decimal module, each step in GlassLab\'s '
      'order), every text that GlassLab writes of %d numbers (the means, SDs, 3%% of the means, SDs used, ends and distances of %d matrices '
      'under two rules, the smallest k, and the LR, Z and coincidence probability of %d cases of the refractive index, Aitken and Taroni\'s 36 '
      'among them) is the exact number\'s text; %d near ties (within one unit of the 12th digit of a half-way point) are counted apart'
      % (nt, len(mats_), len(ri), ties), not wrong, wrong[:6])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run()
pg = last(h, 'glDrawE')
check('B1 the first page after the opening page: the Handbook\'s Table 18.1 under ASTM E2330\'s rule, k = 4, "3 elements outside:" "Ti, La, Pb", '
      'the rule says "distinguishable", and every one is inside when k is 6.62 or more; the soft keys are k, Rule, Data, Errors, Every, Menu; '
      'Esc quits, and the program returns "%s"' % res,
      err is None and pg is not None and one(pg, 206, 28) == 'k = 4' and one(pg, 206, 90) == '3 elements outside:' and one(pg, 206, 102) == 'Ti, La, Pb'
      and one(pg, 206, 132) == 'distinguishable' and one(pg, 206, 162) == 'when k is 6.62' and menu_of(h, 'glDrawE') == ['k', 'Rule', 'Data', 'Errors', 'Every', 'Menu']
      and res == 'GlassLab: 3 of 10 elements outside at k = 4; LR = 54.35; see GL_VALS', (res, err, alltext(pg) if pg else None))
gv = G(h, 'GL_VALS')
check('B2 GL_VALS at the end: {LR 54.35, Z, coincidence probability 0.0304, 3 outside, smallest k 6.62, share at the red line for 10 elements}, '
      'each the reference\'s', len(gv) == 6 and abs(gv[0] - 10 ** GR.log10_lr_kernel(1.518, 1.51801, 10, 5, 4e-5, ZLE, CLE, 0.05)) < 1e-9 * gv[0]
      and abs(gv[1] - GR.zstat(1.518, 1.51801, 10, 5, 4e-5)) < 1e-12 and abs(gv[2] - GR.coincidence(1.518, 10, 5, 4e-5, ZLE, CLE)) < 1e-12
      and gv[3] == 3 and gv[4] == 6.62 and abs(gv[5] - GR.match_one_smooth(math.log(1.1), 0.04, 3) ** 10) < 1e-12, gv)
# B3: drags and keys on page 1
h, res, err = run(lambda h: h.drag([(150, 80), (165, 80), (170, 80)]))
pgs = pages(h, 'glDrawE')
ks = [one(p, 206, 28) for p in pgs]
check('B3 a finger on the rows sets k from its distance to the window\'s mean, 8 pixels to an SD: dragged to x = 170, k = 6.8 and every element '
      'is inside, "not distinguishable"; on the way, the rule is the student\'s own (%s)' % ks[-1],
      err is None and ks[-1] == 'k = 6.8' and one(pgs[-1], 206, 132) == 'not distinguishable' and G(h, 'glRule') == 3
      and 'Interval: mean ± 6.8 × SD used (your own k)' in alltext(pgs[-1]), ks)
h, res, err = run(lambda h: h.press('Right', 'Right', 'Up', 'Left', 'Down', 'Down', 'Down', 'Down', 'Down'))
ks = [one(p, 206, 28) for p in pages(h, 'glDrawE')]
check('B4 the keys on page 1: Right and Left move k by 0.1, Up and Down by 1, and k stops at 0.5 (%s)' % ks,
      err is None and ks == ['k = 4', 'k = 4.1', 'k = 4.2', 'k = 5.2', 'k = 5.1', 'k = 4.1', 'k = 3.1', 'k = 2.1', 'k = 1.1', 'k = 0.5'], ks)
# B5: the rule menu
outs5 = []
for n_, want in ((1, (4.0, 1.0, 1.0)), (2, (3.0, 0.0, 2.0)), (3, (4.0, 1.0, 3.0)), (4, (4.0, 0.0, 3.0)), (0, (4.0, 1.0, 1.0))):
    h, res, err = run(lambda h, n_=n_: h.tap(*K2).choose(n_))
    outs5.append((n_, (G(h, 'glKk'), G(h, 'glMin'), G(h, 'glRule')) == want and err is None))
h, res, err = run(lambda h: h.tap(*K2).choose(2))
pg = last(h, 'glDrawE')
check('B5 the rule menu: E2330 or E2927 sets k = 4 with the 3%% minimum; E2926 k = 3 with the SD as measured, and Table 18.1 then has %s; your '
      'own k keeps k and sets the minimum on or off; Esc changes nothing' % one(pg, 206, 90),
      all(o for n_, o in outs5) and 'Interval: mean ± 3 × SD (ASTM E2926, micro-XRF)' in alltext(pg), outs5)
# B6: the k form
h0 = run()[0]; s0 = stE(h0)
res6 = []
for ans in (CANCEL, {'fkV': 0.4}, {'fkV': 10.5}, {'fkV': -3}):
    h, res, err = run(lambda h, ans=ans: h.tap(*K1).answer(ans))
    res6.append((stE(h) == s0, boxes(h)))
h, res, err = run(lambda h: h.tap(*K1).answer({'fkV': 5.25}))
pg = last(h, 'glDrawE')
h2, _, _ = run(lambda h: h.tap(230, 32).answer({'fkV': 2}))
check('B6 the k form (soft key 1, or a tap on "k = ..."): Cancel and k = 0.4, 10.5 or -3 change nothing, each refusal with its sentence; k = 5.25 '
      'is kept ("k = 5.25", the student\'s own rule), and a tap on the number opens the same form',
      all(a for a, b in res6) and [b for a, b in res6][1:] == [['k must be from 0.5 to 10, so nothing was changed.']] * 3 and res6[0][1] == []
      and one(pg, 206, 28) == 'k = 5.25' and G(h, 'glRule') == 3 and G(h2, 'glKk') == 2, res6)
# B7: the student's matrix
M_ok = [[30500, 2217, 4169], [30110, 2150, 4213], [30580, 2226, 4155], [30400, 2321, 4590], [30380, 2311, 4600]]
h, res, err = run(lambda h: h.tap(*K3).choose(2).answer({'fmI': 3, 'fmK': 3}), matrices={'M3': M_ok})
pg = last(h, 'glDrawE')
kep = (G(h, 'glP'), G(h, 'glR'), G(h, 'glKM'), G(h, 'glRM'), G(h, 'glEN'), G(h, 'glESrc'))
check('B7 Data, then a matrix of the student\'s, M3 with 5 rows and 3 columns, 3 of them the window\'s: the window\'s rows are kept, the glass '
      'found is the mean of the other 2 rows (30,390, 2,316, 4,595), the elements are E1 to E3, and the first line says where they came from',
      err is None and kep[0] == 3 and kep[1] == 3 and kep[2] == [float(v) for row in M_ok[:3] for v in row]
      and kep[3] == [30390.0, 2316.0, 4595.0] and kep[4] == ['E1', 'E2', 'E3'] and kep[5] == 'M3, 3 measurements; found: mean of 2 rows'
      and 'Window: M3, 3 measurements; found: mean of 2 rows' in alltext(pg), kep)
refuse = [({'fmI': 10, 'fmK': 0}, {}, 'The matrix must be one of M0 to M9'),
          ({'fmI': 1.5, 'fmK': 0}, {}, 'The matrix must be one of M0 to M9'),
          ({'fmI': 4, 'fmK': 0}, {'M4': [[1.0]]}, 'The matrix needs from 3 to 50 rows'),
          ({'fmI': 4, 'fmK': 0}, {'M4': [[1.0] * 13] * 4}, 'GlassLab takes at most 12 elements'),
          ({'fmI': 4, 'fmK': 0}, {'M4': [[1.0, 2.0]] * 2}, 'The matrix needs from 3 to 50 rows'),
          ({'fmI': 4, 'fmK': 1}, {'M4': [[1.0, 2.0]] * 4}, 'Window rows must be 0, or a whole number from 2 to 3'),
          ({'fmI': 4, 'fmK': 4}, {'M4': [[1.0, 2.0]] * 4}, 'Window rows must be 0, or a whole number from 2 to 3'),
          ({'fmI': 4, 'fmK': 2.5}, {'M4': [[1.0, 2.0]] * 4}, 'Window rows must be 0, or a whole number from 2 to 3'),
          ({'fmI': 4, 'fmK': 0}, {'M4': [[1.0, 2.0], [1.0, -2.0], [1.0, 2.0]]}, 'Every entry must be a concentration above 0'),
          ({'fmI': 4, 'fmK': 0}, {'M4': [[1.0, 2.0], [1.0, 0.0], [1.0, 2.0]]}, 'Every entry must be a concentration above 0'),
          ({'fmI': 4, 'fmK': 0}, {'M4': [[1.0, 2.0], [1.0, 2E12], [1.0, 2.0]]}, 'Every entry must be a concentration above 0')]
r7 = []
for ans, mat, start in refuse:
    h, res, err = run(lambda h, ans=ans: h.tap(*K3).choose(2).answer(ans), matrices=mat)
    r7.append((err is None and stE(h) == s0 and len(boxes(h)) == 1 and boxes(h)[0].startswith(start) and 'othing was changed' in boxes(h)[0], boxes(h)))
h, res, err = run(lambda h: h.tap(*K3).choose(2).answer(CANCEL))
c7 = stE(h) == s0 and not boxes(h)
h, res, err = run(lambda h: h.tap(*K3).choose(0))
e7 = stE(h) == s0
h, res, err = run(lambda h: h.tap(*K3).choose(1))
t7 = stE(h) == s0
check('B8 the matrix form\'s Cancel, the data menu\'s Esc and Table 18.1 again change nothing, and each of %d refusals (a matrix out of M0 to M9, '
      'a matrix of one number, too many columns, too few rows, window rows that leave no row for the glass found or are not whole, an entry of 0, '
      'below 0 or of 1E12) changes nothing and says why' % len(refuse), c7 and e7 and t7 and all(a for a, b in r7), [b for a, b in r7 if not a])
h, res, err = run(lambda h: h.tap(*K3).choose(2).answer({'fmI': 4, 'fmK': 0}))
check('B9 a matrix that is not there yet: M4 holds one zero, which is a matrix of one row, and the form says so; nothing changes',
      err is None and stE(h) == s0 and boxes(h) and boxes(h)[0].startswith('The matrix needs from 3 to 50 rows'), boxes(h))
# B10: the page of every number of the elements
h, res, err = run(lambda h: h.tap(*K5).press('Enter'))
p1 = [p for p in h.pages if p.func == 'glPgEnd']
ra, rb = alltext(p1[0]), alltext(p1[1])
check('B10 the pages of every number of the match interval: page 1 has each element\'s mean, SD, 3%% of the mean and SD used (Mg 30,397, '
      '251.46, 911.90, 911.90; La 2.9940, 0.040000, 0.089820, 0.089820), page 2 each lower and upper end, the found mean, its distance in SDs '
      'and in or out (La 2.6347, 3.3533, 2.4, %s6.61, out)' % MINUS,
      err is None and len(p1) == 2 and all(t in ra for t in ('30,397', '251.46', '911.90', '2.9940', '0.040000', '0.089820'))
      and all(t in rb for t in ('2.6347', '3.3533', '2.4', MINUS + '6.61', 'out', '26,749', '34,044')), (ra, rb))
# B11: the refractive index page
h, res, err = run(page2())
pg = last(h, 'glDrawR')
txt = alltext(pg)
check('B11 the refractive index page with Aitken and Taroni\'s common glass: x_bar = 1.51800, y_bar = 1.51801, m = 10, n = 5, sigma = 0.00004, '
      'Z = %s0.456, similar, LR = 54.35, moderate support for Hp, the normal curve\'s LR, and the coincidence probability 0.0304; the soft keys '
      'are Window, Found, Width, Data, Every, Menu' % MINUS,
      err is None and chr(57344) + ' = 1.51800' in txt and chr(563) + ' = 1.51801' in txt and 'm = 10, n = 5' in txt and chr(963) + ' = 0.00004' in txt
      and 'Z = ' + MINUS + '0.456: similar' in txt and 'LR = 54.35' in txt and 'moderate support' in txt and 'for Hp' in txt
      and '0.0304' in txt and menu_of(h, 'glDrawR') == ['Window', 'Found', 'Width', 'Data', 'Every', 'Menu'], txt)
# B12: drag the red line, and the slider
h, res, err = run(then(page2(), lambda h: h.drag([(100, 80), (90, 80), (77, 80)])))
yb_ = G(h, 'glYb'); xr = G(h, 'glX0') + (77 - 12) / 188 * (G(h, 'glX1') - G(h, 'glX0'))
pg = last(h, 'glDrawR')
lr12 = GR.log10_lr_kernel(1.518, yb_, 10, 5, 4e-5, ZLE, CLE, 0.05)
far_ = run(then(page2(), lambda h: h.drag([(100, 80), (160, 80)])))[0]
check('B12 a finger on the chart moves the red line, y_bar, on the drag\'s steps of 0.0001 (to %s at x = 77), and the LR follows it: %s, '
      'glass_ref.py\'s %s; dragged far from x_bar (to %s), the LR is too small to write and says so: %s'
      % (yb_, one(pg, 206, 92), M12.lrs(Decimal(str(lr12))), G(far_, 'glYb'), one(last(far_, 'glDrawR'), 206, 92)),
      err is None and abs(yb_ - round(xr / 0.0001) * 0.0001) < 1e-9 and one(pg, 206, 92) == 'LR = ' + M12.lrs(Decimal(str(lr12)))
      and one(last(far_, 'glDrawR'), 206, 92) == 'LR = < 1E' + MINUS + '999', yb_)
h, res, err = run(then(page2(), lambda h: h.drag([(60, 170), (90, 170), (150, 170)])))
lam_ = G(h, 'glLam')
pg = last(h, 'glDrawR')
check('B13 a finger on the slider moves the orange dot and the width of the bumps on its steps (to lambda = %s at x = 150), the curve is drawn '
      'again, and the LR follows (%s)' % (lam_, one(pg, 206, 92)),
      err is None and lam_ == 0.5 and close(one(pg, 206, 92)[5:], 10 ** GR.log10_lr_kernel(1.518, 1.51801, 10, 5, 4e-5, ZLE, CLE, lam_))
      and ('Width of the bumps: ' + chr(955) + ' = ' + ('%g' % lam_)) in alltext(pg), (lam_, one(pg, 206, 92)))
h, res, err = run(then(page2(), lambda h: h.press('Up', 'Up', 'Down', 'Right', 'Right', 'Left')))
lams = [G(h, 'glLam')]
check('B14 the keys on the refractive index page: Up and Down step the width of the bumps (0.05 to 0.06, 0.08, then 0.06), Right and Left move '
      'the red line by a tenth of a drag step (y_bar = %s)' % G(h, 'glYb'), err is None and lams == [0.06] and abs(G(h, 'glYb') - 1.51802) < 1e-12, lams)
h, res, err = run(then(page2(), lambda h: h.press(*(['Down'] * 8))))
pg = pages(h, 'glDrawR')
check('B15 Down past the slider\'s first step: lambda stops at 0.01, and a note says that Width types any lambda from 0.001 to 10',
      err is None and G(h, 'glLam') == 0.01 and any("That is the end of the slider; Width" in alltext(p_) for p_ in pg), G(h, 'glLam'))
# B16: the forms of the refractive index page
h0 = run(page2())[0]; s0 = stR(h0)
r16 = []
for k_, ans, start in ((K1, {'fwX': 10001}, 'The mean must be from'), (K1, {'fwM': 0}, 'm must be a whole number'), (K1, {'fwM': 2.5}, 'm must be a whole number'),
                       (K1, {'fwS': 1e-8}, 'The SD must be from'), (K1, {'fwS': 1001}, 'The SD must be from'), (K1, {'fwX': 9000, 'fwS': 1e-5}, 'That SD is too small'),
                       (K2, {'ffY': -10001}, 'The mean must be from'), (K2, {'ffN': 10001}, 'n must be a whole number'), (K2, {'ffY': 8000}, 'The window\'s SD is too small'),
                       (K3, {'flV': 0.0009}, chr(955) + ' must be from'), (K3, {'flV': 11}, chr(955) + ' must be from')):
    h, res, err = run(then(page2(), lambda h, k_=k_, ans=ans: h.tap(*k_).answer(ans)))
    r16.append((err is None and stR(h) == s0 and len(boxes(h)) == 1 and boxes(h)[0].startswith(start) and 'othing was changed' in boxes(h)[0], boxes(h)))
cans = []
for k_ in (K1, K2, K3):
    h, res, err = run(then(page2(), lambda h, k_=k_: h.tap(*k_).answer(CANCEL)))
    cans.append(stR(h) == s0 and not boxes(h))
h, res, err = run(then(page2(), lambda h: h.tap(*K1).answer({'fwX': 1.52, 'fwM': 4, 'fwS': 0.00005}), lambda h: h.tap(*K2).answer({'ffY': 1.52003, 'ffN': 2}),
                       lambda h: h.tap(*K3).answer({'flV': 0.12})))
st = stR(h)
pg = last(h, 'glDrawR')
check('B16 the forms of the refractive index page: Cancel on each changes nothing, and each of %d refusals changes nothing and says why; typed '
      'values are kept (x_bar = 1.52, m = 4, sigma = 0.00005, y_bar = 1.52003, n = 2, lambda = 0.12) and the LR is glass_ref.py\'s (%s)'
      % (len(r16), one(pg, 206, 92)),
      all(cans) and all(a for a, b in r16) and st[:6] == (1.52, 4.0, 1.52003, 2.0, 0.00005, 0.12)
      and close(one(pg, 206, 92)[5:], 10 ** GR.log10_lr_kernel(1.52, 1.52003, 4, 2, 5e-5, ZLE, CLE, 0.12)), ([b for a, b in r16 if not a], cans, st))
h, res, err = run(then(page2(), lambda h: h.tap(230, 30).answer(CANCEL), lambda h: h.tap(230, 42).answer(CANCEL), lambda h: h.tap(230, 60).answer(CANCEL)))
titles = [i.title for i in h.inputs]
check('B17 taps on the numbers at the right open the forms: x_bar opens the broken window\'s, y_bar the glass found\'s, and m, n and sigma the '
      'window\'s (%s)' % titles, err is None and titles == ['The broken window', 'The glass found on the suspect', 'The broken window'], titles)
# B18: the data menu of the refractive index page
lists = {'D1': [1.5161, 1.5165, 1.5172, 1.5172, 1.5180, 1.5191, 1.5200, 1.5220], 'D2': [1.51801, 1.51803], 'D3': [1.5180, 1.5182, 1.5179],
         'D4': [1.0], 'D5': [2.0, 2.0, 2.0], 'D6': [float(i) for i in range(400)], 'D7': [1.0, 20000.0], 'D8': [1000.0, 1000.0 + 1e-9]}
h, res, err = run(then(page2(), lambda h: h.tap(*K4).choose(2).answer({'fbI': 1})), lists=lists)
okb = (G(h, 'glZ') == sorted(set(lists['D1'])) and G(h, 'glZc') == [1, 1, 2, 1, 1, 1, 1] and G(h, 'glZn') == 8 and G(h, 'glBg') == 2
       and G(h, 'glBgT') == 'your list D1, 8 values')
rl1 = GR.log10_lr_kernel(1.518, 1.51801, 10, 5, 4e-5, sorted(set(lists['D1'])), [1, 1, 2, 1, 1, 1, 1], 0.05)
h2, res2, err2 = run(then(page2(), lambda h: h.tap(*K4).choose(4).answer({'f2I': 3, 'f2J': 2})), lists=lists)
pm = GR.pooled([repr(v) for v in lists['D3']], [repr(v) for v in lists['D2']])
ok2 = abs(G(h2, 'glXb') - pm[0]) < 1e-12 and abs(G(h2, 'glYb') - pm[1]) < 1e-12 and abs(G(h2, 'glSg') - pm[2]) < 1e-12 and G(h2, 'glM') == 3 and G(h2, 'glN') == 2
check('B18 Data on the refractive index page: a list of the student\'s windows (D1, 8 values, 7 different ones) is kept as its different values '
      'and their counts, and the LR is glass_ref.py\'s for it; measurements in two lists (D3 for the window, D2 for the glass found) give x_bar, '
      'y_bar and the pooled SD (%.7f, %.7f, %.3e)' % pm,
      err is None and err2 is None and okb and abs(G(h, 'glL10') - rl1) < 1e-9 and ok2, (G(h, 'glZ'), G(h, 'glZc'), G(h, 'glBgT')))
r18 = []
for ch_, ans, start in ((2, {'fbI': 10}, 'The list must be one of D0 to D9'), (2, {'fbI': 4}, 'D4 needs at least 2 values'),
                        (2, {'fbI': 9}, 'D9 needs at least 2 values'), (2, {'fbI': 5}, 'The values of D5 are all the same'),
                        (2, {'fbI': 6}, 'D6 has 400 different values'), (2, {'fbI': 7}, 'Every value of D7 must be a number'),
                        (2, {'fbI': 8}, 'The values of D8 are too close together'),
                        (4, {'f2I': 1, 'f2J': 10}, 'Each list must be one of D0 to D9'), (4, {'f2I': 4, 'f2J': 9}, 'Each list needs at least 1 measurement'),
                        (4, {'f2I': 4, 'f2J': 7}, 'Every measurement must be a number'), (4, {'f2I': 5, 'f2J': 5}, 'The measurements hardly vary')):
    h, res, err = run(then(page2(), lambda h, ch_=ch_, ans=ans: h.tap(*K4).choose(ch_).answer(ans)), lists=lists)
    r18.append((err is None and stR(h) == s0 and len(boxes(h)) == 1 and boxes(h)[0].startswith(start) and 'othing was changed' in boxes(h)[0], boxes(h)))
h, res, err = run(then(page2(), lambda h: h.tap(*K4).choose(0)))
e18 = stR(h) == s0
h, res, err = run(then(page2(), lambda h: h.tap(*K4).choose(2).answer(CANCEL)), lists=lists)
c18 = stR(h) == s0
h, res, err = run(then(page2(), lambda h: h.tap(*K4).choose(3)))
l18 = (G(h, 'glZ'), G(h, 'glBg'), G(h, 'glXb'), G(h, 'glYb'), round(G(h, 'glLam') * G(h, 'glZs'), 4))
check('B19 the data menu\'s Esc and the forms\' Cancel change nothing; each of %d refusals (a list out of D0 to D9, a list of one value, a list '
      'that is not there, values all the same, 400 different values, a value beyond 10,000, values too close for 12 digits, and for two lists '
      'the same and too few, and no spread) changes nothing and says why; Lucy\'s three values load her example (bumps of SD 0.5)' % len(r18),
      e18 and c18 and all(a for a, b in r18) and l18 == ([2.0, 4.0, 5.0], 3.0, 3.0, 3.1, 0.5), ([b for a, b in r18 if not a], l18))
# B20: every number of the refractive index
h, res, err = run(then(page2(), lambda h: h.tap(*K5)))
pg = [p for p in h.pages if p.func == 'glPgEnd'][-1]
txt = alltext(pg)
check('B20 the page of every number of the refractive index: the two means with m and n, sigma, Z with 4 digits, the coincidence probability, '
      'the windows\' mean and SD and the bumps\' SD, the heights f and of the bumps at w, x_bar and y_bar, the LR, its logarithm and words, '
      'and the LR with a normal curve',
      err is None and any(t.startswith('Broken window: ' + chr(57344) + ' = 1.51800') for t in txt) and any(MINUS + '0.4564: similar' in t for t in txt)
      and 'Coincidence probability: 0.0304' in txt and any('mean 1.51821, SD s = 0.001770' in t for t in txt)
      and any(t.endswith('= 54.35') for t in txt) and any('log' + chr(8321) + chr(8320) + ' LR = 1.735: moderate support for Hp' == t for t in txt), txt)
# B21: the page of errors
h, res, err = run(page3())
pg = last(h, 'glDrawO')
txt = alltext(pg)
o1 = GR.match_one_smooth(math.log(1.1), 0.04, 3)
check('B21 the page of errors (soft key 4 on page 1): 3 measurements of each window, a spread of 4%%, 10 elements; at a true difference of '
      '10%%, 1 element: %s and 10 elements: %s; soft keys Set, Rule, Back, Every, Menu' % (M12.fixed(100 * o1, 1) + '%', M12.fixed(100 * o1 ** 10, 1) + '%'),
      err is None and '3 measurements' in txt and 'spread (SD) 4%' in txt and '10 elements' in txt
      and '1 element: ' + M12.fixed(100 * o1, 1) + '%' in txt and '10 elements: ' + M12.fixed(100 * o1 ** 10, 1) + '%' in txt
      and menu_of(h, 'glDrawO') == ['Set', 'Rule', 'Back', '', 'Every', 'Menu'], txt)
h, res, err = run(then(page3(), lambda h: h.drag([(80, 90), (100, 90)]), lambda h: h.press('Right', 'Up', 'Left', 'Down', 'Down', 'Down', 'Down', 'Down', 'Down')))
ods = [one(p_, 206, 96) for p_ in pages(h, 'glDrawO')]
check('B22 a finger on the chart of errors moves the red line in steps of a hundredth of the chart, 0.5%% (to 20%% at x = 100), and the keys move '
      'it by one step (Left, Right) and ten (Up, Down), stopping at 0%%; the page is drawn again after the finger lifts (%s)' % ods,
      err is None and [o[10:-6] for o in ods] == ['10', '14', '20', '20', '20.5', '25.5', '25', '20', '15', '10', '5', '0', '0'], ods)
h0 = run(page3())[0]; s0 = stO(h0)
r23 = []
for ans, start in (({'foN': 1}, 'r must be a whole number'), ({'foN': 31}, 'r must be a whole number'), ({'foN': 2.5}, 'r must be a whole number'),
                   ({'foS': 0.4}, 'The spread must be from'), ({'foS': 31}, 'The spread must be from'), ({'foP': 0}, 'The number of elements'),
                   ({'foP': 21}, 'The number of elements'), ({'foP': 1.5}, 'The number of elements')):
    h, res, err = run(then(page3(), lambda h, ans=ans: h.tap(*K1).answer(ans)))
    r23.append((err is None and stO(h) == s0 and boxes(h) and boxes(h)[0].startswith(start), boxes(h)))
h, res, err = run(then(page3(), lambda h: h.tap(*K1).answer(CANCEL)))
c23 = stO(h) == s0
h, res, err = run(then(page3(), lambda h: h.tap(*K1).answer({'foN': 9, 'foS': 2, 'foP': 14})))
pg = last(h, 'glDrawO'); txt = alltext(pg)
o9 = GR.match_one_smooth(math.log(1.1), 0.02, 9)
check('B23 the settings form of the page of errors: Cancel and each of %d refusals change nothing; 9 measurements, a spread of 2%% and 14 elements '
      'are kept, the chart\'s end is 50%% (the smallest round number at least twelve times the spread), and the shares at 10%% are glass_ref.py\'s (%s, %s)'
      % (len(r23), M12.fixed(100 * o9, 1), M12.fixed(100 * o9 ** 14, 1)),
      c23 and all(a for a, b in r23) and stO(h)[:3] == (9.0, 0.02, 14.0) and G(h, 'glOMx') == 50.0
      and '1 element: ' + ('> 99.9%' if o9 >= 0.9995 else M12.fixed(100 * o9, 1) + '%') in txt, ([b for a, b in r23 if not a], stO(h), G(h, 'glOMx'), txt))
h, res, err = run(then(page3(), lambda h: h.tap(*K3)))
b24 = G(h, 'glPg')
h, res, err = run(then(page3(), lambda h: h.press('Esc'), lambda h: h.tap(*K1).answer(CANCEL)))
e24 = [i.title for i in h.inputs]
check('B24 Back on the page of errors goes to the match interval, and so does Esc (the next soft key 1 opens the k form, %s); the empty soft key '
      '4 does nothing' % e24, b24 == 1 and e24 == ['k: how many SDs'], (b24, e24))
h, res, err = run(then(page3(), lambda h: h.tap(*K5)))
pg = [p for p in h.pages if p.func == 'glPgEnd'][-1]; txt = alltext(pg)
check('B25 the page of every number of the errors: the chance that the SD is below 3%% (%s) and the shares at 0%%, 5%%, 10%%, 15%%, 20%%, 30%% and '
      'at the red line for one element and for 10' % M12.pr(Decimal(str(GR.chi2.cdf(2 * (0.03 / 0.04) ** 2, 2)))),
      err is None and 'below 3%: 0.430' in txt and '10% (the red line)' in txt
      and all(M12.fixed(100 * GR.match_one_smooth(math.log(1 + d / 100), 0.04, 3), 1) + '%' in txt or GR.match_one_smooth(math.log(1 + d / 100), 0.04, 3) >= 0.9995
              for d in (5, 10, 15, 20, 30)), txt)
# B26: the examples
exs = {}
for n_ in range(1, 8):
    h, res, err = run(lambda h, n_=n_: h.tap(*K6).choose(5).choose(n_))
    exs[n_] = (err, G(h, 'glPg'), res, stR(h), stO(h), len(pages(h, 'glDrawR')), len(pages(h, 'glDrawO')))
want_lr = {2: '54.35', 3: '2,297', 4: '0.01746'}
# which page each example opens is read from the pages drawn: when the script is used up the harness presses Esc, which
# quits from page 1 or 2 but goes from page 3 to page 1 first (B24), so example 7 ends on page 1 after drawing page 3
okx = (exs[1][1] == 1 and exs[1][5] == 0 and exs[1][6] == 0
       and all(exs[n_][1] == 2 and exs[n_][5] >= 1 and exs[n_][6] == 0 for n_ in range(2, 7))
       and exs[7][5] == 0 and exs[7][6] >= 1 and exs[7][1] == 1 and exs[7][4][:4] == (3.0, 0.04, 10.0, 10.0)
       and all(('LR = ' + want_lr[n_]) in exs[n_][2] for n_ in (2, 3, 4)) and all(e[0] is None for e in exs.values()))
jz = GR.pooled(GR.JOHNSTON_CTL, GR.JOHNSTON_REC)
jl = GR.log10_lr_kernel(jz[0], jz[1], 10, 11, jz[2], ZLE, CLE, 0.05)
check('B26 the seven examples load the right page and data: Table 18.1 on page 1; Aitken and Taroni\'s common glass (LR 54.35), rare glass (2,297) '
      'and the pair further apart (0.01746) on page 2; Johnston (Walsh and others, 1996) with the pooled SD of the two lists, Z = 3.06 and, with '
      'Lambert and Evett\'s windows, an LR of %.4g; Lucy\'s sum of bumps; and the errors of 3 measurements on page 3' % 10 ** jl,
      okx and abs(GR.zstat(jz[0], jz[1], 10, 11, jz[2]) - 3.06) < 0.005 and ('LR = %s' % M12.lrs(Decimal(str(jl)))) in exs[5][2],
      (okx, GR.zstat(jz[0], jz[1], 10, 11, jz[2]), M12.lrs(Decimal(str(jl))), [(k_, e_[1], e_[5], e_[6], e_[2]) for k_, e_ in exs.items()]))
# B27: help pages and the menu
h, res, err = run(lambda h: h.tap(*K6).choose(6).press(*(['Enter'] * 9)))
hp = [p for p in h.pages if p.func == 'glPgEnd']
h2, res2, err2 = run(lambda h: h.tap(*K6).choose(6).press('Enter', 'Enter', 'Esc'))
hp2 = [p for p in h2.pages if p.func == 'glPgEnd']
h3, res3, err3 = run(lambda h: h.tap(*K6).choose(0))
h4, res4, err4 = run(lambda h: h.tap(*K6).choose(7))
check('B27 the nine help pages turn with a key or a tap and Esc leaves them (after page 3, Esc goes back: %d pages); the menu\'s Esc goes back to '
      'the chart, and Quit ends the program with its line' % len(hp2),
      err is None and len(hp) == 9 and [alltext(p)[0].split(':')[0] for p in hp] == ['GlassLab help %d/9' % i for i in range(1, 10)]
      and len(hp2) == 3 and err3 is None and len(pages(h3, 'glDrawE')) >= 2 and err4 is None and res4 and res4.startswith('GlassLab: 3 of 10'), [alltext(p)[0] for p in hp])
# B28: the claims of the help pages, read off the pages
htxt = ' '.join(' '.join(alltext(p)) for p in hp)
check('B28 what the help pages say of numbers is what the program and the references give: k = 6.62 for Table 18.1, La\'s 2.4 below 2.63, Nd\'s '
      'lower end 2.06 from every digit (%s), and the coincidence probability 6.28E-7 for x_bar = 1.515 (%s)'
      % (M12.sig(Decimal(str(ref[7]['lo'])), 3), '%.3g' % GR.coincidence(1.515, 10, 5, 4e-5, ZLE, CLE)),
      '6.62 or more calls it not distinguishable' in htxt and '2.4, is below its lower end, 2.63' in htxt and 'is 2.06' in htxt
      and 'GlassLab gives 32 of them to the digits printed' in htxt and '(304.5 for 304)' in htxt
      and M12.sig(Decimal(str(ref[7]['lo'])), 3) == '2.06' and ('probability is 6.28E' + MINUS + '7') in htxt
      and '%.3g' % GR.coincidence(1.515, 10, 5, 4e-5, ZLE, CLE) == '6.28e-07', htxt[:300])
# B29: the line returned, for each kind of session
lines_ = sorted(set(RETS), key=len)
longest = max(lines_, key=len)
check('B29 the line that GlassLab returns fits the Program Catalog\'s box: the longest of %d different lines above is %d characters and takes %d of '
      'the box\'s five lines (%s)' % (len(lines_), len(longest), len(box_lines('GlassLab_beta_ver01', longest)), longest),
      len(box_lines('GlassLab_beta_ver01', longest)) <= 5 and len(longest) <= 100, longest)
# B30: a Z of five digits or more on the panel (the label check under random use, verify/round35/monkey_labels_GlassLab.py,
# found "Z = -2,075,960: not similar", 126 pixels, in the panel's 110 on the first file)
z30, w30 = [], []
for zt, want in ((-9999.4, 'Z = ' + MINUS + '9,999: not similar'), (-9999.6, 'Z < ' + MINUS + '9,999: not similar'),
                 (9999.4, 'Z = 9,999: not similar'), (12345.0, 'Z > 9,999: not similar'), (-2075960.0, 'Z < ' + MINUS + '9,999: not similar')):
    y_ = -zt * 0.0001 * math.sqrt(2)              # x_bar = 0, m = n = 1, sigma = 0.0001: Z = (0 - y_bar) / (0.0001 root 2) = zt
    h, res, err = run(then(page2(), lambda h: h.tap(*K1).answer({'fwX': 0, 'fwM': 1, 'fwS': 0.0001}),
                           lambda h, y_=y_: h.tap(*K2).answer({'ffY': y_, 'ffN': 1}), lambda h: h.tap(*K5)))
    pg = last(h, 'glDrawR'); zl = one(pg, 206, 78)
    ev = [p for p in h.pages if p.func == 'glPgEnd']
    z30.append((zt, zl, px(zl) if isinstance(zl, str) else None, zl == want))
    w30.append(any(t.endswith(' = ' + (MINUS if zt < 0 else '') + '{:,}'.format(int(round(abs(zt)))) + ': not similar') for t in alltext(ev[-1])) if ev else False)
check('B30 a Z of five digits or more would not fit the panel\'s 110 pixels ("Z = %s17,925: not similar" is %d), so the panel says '
      '"Z < %s9,999" or "Z > 9,999" from 9,999.5 on, which would round to 10,000, and the page of every number writes Z whole: %s'
      % (MINUS, px('Z = ' + MINUS + '17,925: not similar'), MINUS, [(a, b) for a, b, c, d in z30]),
      px('Z = ' + MINUS + '17,925: not similar') == 111 and all(d and c <= 110 for a, b, c, d in z30) and all(w30), (z30, w30))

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
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 300, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item is longer than 30 characters (%d different items, the longest %d); no form label is longer than 14 characters (%d labels) '
      'and no help line longer than 47 (%d lines, the longest %d); no form title is longer than 31 (%d different titles on the 8 forms)'
      % (len(set(i for c_ in ALLC for i in c_.items)), max(len(i) for c_ in ALLC for i in c_.items), len(labs), len(helps), max(len(x) for x in helps), len(ititles)),
      not longi and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and max(len(t_) for t_ in ititles) <= 31 and len(ititles) == 8,
      (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], ititles))
# every message box of the source, with its numbers at their widest, and every box shown above
WIDE = {'glF(fmI, 0)': '9', 'glF(fmC, 0)': '999', 'glF(fmR - 1, 0)': '49', 'glT(fwX)': MINUS + '9,999.12345678', 'glT(ffY)': MINUS + '9,999.12345678',
        'glF(fbI, 0)': '9', 'glF(SIZE(fbV), 0)': '10,000'}
srcboxes = []
for mm in msgs:
    txt = mm
    for k_, v_ in WIDE.items(): txt = txt.replace('" + ' + k_ + ' + "', v_)
    txt = txt.replace('CHAR(955) + "', chr(955)).replace('"', '')
    if '+' in txt: txt = re.sub(r'\s*\+\s*', '', txt)
    srcboxes.append((len(mb_lines(txt)), txt))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words (tools/msgbox_fit_v1.py): the %d boxes of the source, each '
      'number taken at its widest (the most lines any of them takes: %d), and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and len(shown) >= 25,
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
_new = os.path.basename(PROG); _cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)'
      % (len(titles_), max(titles_, key=len), max(len(t_) for t_ in titles_)), not _cut and len(titles_) >= 5 and max(len(t_) for t_ in titles_) <= 31, _cut[:4])
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
