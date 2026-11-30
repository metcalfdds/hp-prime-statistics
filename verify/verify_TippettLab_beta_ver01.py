#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_TippettLab_beta_ver01.py -- checks TippettLab beta ver01 (30 Nov 2026), the fourth program for the second
volume of Statisticles (forensic statistics): can a method's likelihood ratios be trusted?  The Tippett plot, the
rates of misleading evidence, and the log-likelihood-ratio cost (Cllr), with its two parts and the best shift and
stretch of the LRs.

Roger, 30 Nov 2026, 09:31, of the plan for the second volume, whose next program after GlassLab is this one: "Go!"

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, no tail as
     "1 - CDF", the names (case_scan_v3 --strict and fleet_names_v2), every MSGBOX that refuses says that nothing was
     changed, the helpers that are GlassLab's word for word, and the numbers that the comments and the help pages
     claim (the Handbook's numbers against verify/round36/handbook_quotes.json).
  A  arithmetic: the quantiles of the normal curve; the seven practice sets; Cllr and its two average costs against
     mpmath; Cllr min by PAV against a PAV of Python's and, independently, against the convex hull of the ROC curve,
     over the seven sets and 400 random pairs of lists with ties; the misleading counts and the counts at the red line
     in both styles; the best shift and stretch against SciPy's minimizer, and its refusals; the cost of one LR from
     log10 LR = -500 to 500 against mpmath; the chart's ends, the cost page's top and the bars; the texts that numbers
     become; TP_VALS; and A9, a model of the calculator's 12 digits, in which every text that TippettLab writes of
     these numbers is the exact number's text.  IN THE HARNESS NORMALD_ICDF IS SCIPY'S OWN FUNCTION, so agreement
     with SciPy there shows that a formula is right, not that the Prime's command is; the calculator's own screens
     are read in verify/round36/.
  B  behaviour: every soft key, tap and key on the two pages, the drags, every form with its Cancel and each of its
     refusals (nothing changes), every menu with its Esc, the seven practice sets, the student's own lists, the eight
     help pages, the pages of every number, and what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30; form
     labels, help lines and titles; every message box in five lines (tools/msgbox_fit_v1.py), with its numbers at
     their widest; what the program returns inside the Program Catalog's box; the soft keys' labels within their
     slots.

    python3 verify/verify_TippettLab_beta_ver01.py            (about ten minutes)
    python3 verify/verify_TippettLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, math, time, random, warnings, zipfile, subprocess, glob
from decimal import Decimal
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.path.join(HERE, 'round36'))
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
from scipy import stats  # noqa: E402
import tippett_ref as T  # noqa: E402
import tippett12_model as M12  # noqa: E402
mpmath.mp.dps = 40

PROG = os.path.join('candidates', 'TippettLab_beta_ver01.txt')
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
LG10 = 'log' + chr(8321) + chr(8320)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv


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
def L(h, name): return [float(v) for v in G(h, name)]


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


def fresh(lists=None):
    """the program loaded and started (tpInit), for calling its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1, app_data=lists)
    h.max_screens = 6000
    h.execute('tpInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS, RETS = [], [], [], [], [0], []
def boxes(h): return [m.text for m in h.msgboxes]


def run(script=None, seed=0, lists=None):
    """a whole run of TippettLab(): the opening page takes the first key, then the script; when the script is used up
    the harness presses Esc whenever the program waits, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed, app_data=lists)
    h.max_screens = 6000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('TippettLab()'); err = None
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
def menu_of(h, func):
    """the soft keys of the last page that func drew: DRAWMENU comes after the blit, so they are on the next wait"""
    idx = [i for i, s_ in enumerate(h.screens) if s_.reason == 'blit' and s_.func == func]
    if not idx: return None
    for s_ in h.screens[idx[-1] + 1:]:
        if s_.menu: return s_.menu
    return None
def panel(pg): return [one(pg, 206, y) for y in (28, 40, 56, 68, 80, 96, 108, 120, 138, 150, 162, 178)]
def panel2(pg): return [one(pg, 206, y) for y in (28, 40, 52, 64, 82, 94, 106, 124, 136, 154, 166)]
def state(h): return (tuple(L(h, 'tpBs')), tuple(L(h, 'tpBd')), G(h, 'tpA'), G(h, 'tpB'), G(h, 'tpSrc'), G(h, 'tpL'), G(h, 'tpSty'), G(h, 'tpBar'))


def box_lines(name, res, width=26):
    out, cur = [], ''
    for w in ('%s "%s"' % (name, res)).split(' '):
        if cur and len(cur) + 1 + len(w) > width: out.append(cur); cur = w
        else: cur = (cur + ' ' + w) if cur else w
    return out + [cur]


def pct(v):
    """tpPct, from the exact share"""
    if v >= 0.9995: return '100%' if v >= 1 else '> 99.9%'
    if v < 0.0005: return '0%' if v <= 0 else '< 0.1%'
    return '%.1f%%' % (math.floor(1000 * v + 0.5 + 1e-12) / 10)


def lrs(L_):
    """tpLRs: the LR from its log10, four significant digits, in full from 0.0001 to below 10,000"""
    if L_ == 0: return '1'
    v = mpmath.power(10, mpmath.mpf(L_))
    if -4 <= L_ < 4:
        k = int(mpmath.floor(mpmath.log10(v)))
        d = max(0, 3 - k)
        s = M12.G12.fixed(Decimal(mpmath.nstr(v, 30)), d)
        if float(s.replace(',', '')) < 10000: return s
    k = int(mpmath.floor(L_)); m = mpmath.power(10, L_ - k)
    m = round(float(m), 3)
    if m >= 10: m /= 10; k += 1
    return ('%.3f' % m) + 'E' + (MINUS if k < 0 else '') + str(abs(k))


OV.install()             # text_overlap_v1 records every screen from here on, for part D

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries; the header names TippettLab beta ver01, its date, Roger\'s words and its '
      'verify script; the welcome page says "beta ver01"; and no line names a later version (LRLab beta ver02 is named in two helpers\' comments for '
      'its rule)',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// TIPPETTLAB - beta ver01' in SRC
      and '// beta ver01 (30 Nov 2026): first version.' in SRC and 'after GlassLab is this one: "Go!"' in SRC
      and 'verify_TippettLab_beta_ver01.py checks every number' in SRC
      and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, tpGRAY, 64);' in SRC and not re.findall(r'(?<!LRLab )beta ver0[2-9]', SRC))
m = re.search(r'EXPORT TippettLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of TippettLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and no LOCAL stands inside an IF, a FOR or a WHILE' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, ', SRC)
check('S5 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields)' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 3 and sum(f.count('[0]') for f in fields) == 5 and all(re.fullmatch(r'(\{[A-Za-z0-9]+,\[0\]\},?)+', f) for f in fields), fields)
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF)', code)
ones = sorted(set(re.findall(r'\b1 - [A-Za-z0-9.]+', code)))
check('S6 no tail is worked out as 1 minus another (no "1 - <CDF>"); the only "1 - x" in the code are the switch of the bars (1 - tpBar) and the '
      'steps of a count of decimals (%s)' % ones, not bad and set(ones) <= {'1 - tpBar', '1 - elK', '1 - tpK'}, (bad, ones))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'TippettLab' not in p_ and 'README' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
fn2_ok = '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout
check('S7 only TippettLab() and the list TP_VALS are EXPORTed; the other %d routines all begin with tp, and none is spelled like the program\'s own '
      'name or like a built-in when case is ignored; tools/case_scan_v3.py --strict finds no two names of the program that differ only in case '
      'and no routine and variable of one spelling (rule 58: the first file had a variable tpCm beside the routine tpCm, which the calculator\'s '
      'Check called a syntax error); fleet_names_v2.py over programs/, candidates/ and TippettLab finds no clash (%s)' % (len(heads), fn2.stdout.strip()[-90:]),
      exports == ['TP_VALS', 'TippettLab'] and all(n.startswith('tp') for n in heads) and len(set(n.lower() for n in heads)) == len(heads)
      and 'tippettlab' not in [n.lower() for n in heads] and not [n for n in heads if n.lower() in names_b]
      and cs3.returncode == 0 and 'SAME-NAME' not in cs3.stdout and 'CASE' not in cs3.stdout and fn2_ok,
      (exports, [n for n in heads if n.lower() in names_b], cs3.stdout[-300:], fn2.stdout[-300:]))
msgs = re.findall(r'tpMsg\((.*)\);', SRC)
refusals = [mm for mm in msgs if 'nothing was changed' in mm.lower()]
check('S8 every tpMsg says that nothing was changed (%d of %d), because each one is a refusal; and the one tpMsg that is built from a routine, '
      'Calibrate\'s, ends with "Nothing was changed."' % (len(refusals), len(msgs)),
      len(refusals) == len(msgs) and len(msgs) >= 11 and 'tpMsg(tpFitMsg() + "  Nothing was changed.");' in SRC, [mm for mm in msgs if mm not in refusals])
# the helpers: GlassLab's own, the prefix changed and two comments made general
import make_tippettlab_ver01 as MK  # noqa: E402
hp = MK.helpers()
BUILT = io.open(os.path.join(HERE, 'round36', 'TippettLab_template.txt'), encoding='utf-8').read().replace(
    '// ------------------------------------------------------------\n@@HELPERS@@', hp)
glass = io.open(MK.GLASS, encoding='utf-8').read()
same_ = []
for nm in MK.KEEP:
    tp_ = 'tp' + nm[2:]
    mg = re.search(r'^' + nm + r'\(.*?^END;', glass, re.M | re.S); mt = re.search(r'^' + tp_ + r'\(.*?^END;', SRC, re.M | re.S)
    same_.append(bool(mg and mt and re.sub(r'\bgl([A-Z])', r'tp\1', mg.group(0)) == mt.group(0)))
check('S9 the %d helpers that write numbers as text and wait for a key are GlassLab beta ver01\'s, routine for routine, with the prefix gl changed '
      'to tp (make_tippettlab_ver01.py builds them; the program holds exactly what it builds)' % len(MK.KEEP),
      all(same_) and hp in SRC and SRC == BUILT, [MK.KEEP[i] for i, s_ in enumerate(same_) if not s_])
HQ = json.load(open(os.path.join('verify', 'round36', 'handbook_quotes.json'), encoding='utf-8'))
helpers_said = ('1.068, 0.698 and"' in SRC and '"0.307 for three systems' in SRC and '1.068 to 0.698 when such a step' in SRC)
check('S10 the numbers that the help pages take from the Handbook are the Handbook\'s (handbook_quotes.json, typed from pp. 23, 154, 158, 484 and 485): the three systems\' Cllr 1.068, 0.698 and 0.307, the second the first with logistic-regression calibration added; '
      'Tippett and others\' 1,969 samples of paint (Aitken and Taroni 2004, p. 132)',
      helpers_said and all(v in HQ['p485_cllr'] for v in ('1.068', '0.698', '0.307')) and 'logistic-regression calibration stage' in HQ['p485_calibration']
      and '1969' in HQ['aitken_taroni_p132'] and '1,969 samples' in SRC)
# the numbers in comments
claims = []
claims.append(('"about 10 steps for 1,000 values"', 'about 10 steps for 1,000' in SRC and math.ceil(math.log2(1001)) == 10))
claims.append(('"e^4 / 4, is below 3E-17 when e is below 0.0001"', 'is below 3E-17 when e is below 0.0001' in SRC and 0.0001 ** 4 / 4 < 3e-17))
claims.append(('"did not settle in 60 steps" and IF ftI >= 60', 'did not settle in 60 steps' in SRC and 'IF ftI >= 60 AND ftGo == 1' in SRC))
claims.append(('"from 10 to 24 of them across the chart"', 'from 10 to 24 of them across the chart' in SRC))
check('S11 every number a comment claims is counted here: %s' % [c[0] for c in claims], all(c[1] for c in claims), [c[0] for c in claims if not c[1]])

clash = SRC.replace('LOCAL tpCs, tpCd, tpCl, tpCmin, tpCcal, tpMs;', 'LOCAL tpCs, tpCd, tpCl, tpCm, tpCcal, tpMs;')
try:
    Harness(None, idle_key=4).load_text(clash); clash_ok = False; clash_msg = 'loaded'
except R.PPLError as e_:
    clash_ok = 'tpCm is both a variable of the file and a routine' in str(e_); clash_msg = str(e_)[:120]
check('S12 the first file\'s fault is now a device fact of the harness (tools/prime_facts_v1.py, fact 13): with LOCAL tpCm, its first name for '
      'Cllr min, beside the routine tpCm that writes commas, the calculator\'s Check said "Syntax Error", and the harness now refuses to load such '
      'a file; this program loads, as every program of programs/ and candidates/ does (their variables like ChiTable\'s csGRID beside csGrid '
      'differ in case, which the calculator takes)', clash_ok and 'tpCmin' in SRC, clash_msg)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h0 = fresh()
zs, zd = L(h0, 'tpZs'), L(h0, 'tpZd')
rz = (max(abs(a - b) for a, b in zip(zs, T.zq(100))), max(abs(a - b) for a, b in zip(zd, T.zq(400))))
check('A1 the quantiles of the normal curve: z_i = NORMALD_ICDF(0, 1, (i - 0.5) / N) for N = 100 and 400, against SciPy\'s norm.ppf (largest '
      'difference %.1e and %.1e); they rise, and they are symmetric about 0 (z_i = -z_(N+1-i))' % rz,
      rz[0] < 1e-12 and rz[1] < 1e-12 and zs == sorted(zs) and zd == sorted(zd)
      and max(abs(zs[i] + zs[99 - i]) for i in range(100)) < 1e-12 and max(abs(zd[i] + zd[399 - i]) for i in range(400)) < 1e-12, rz)
sets_ok, cl_rows = [], []
for n in range(1, 8):
    h0.execute('tpExample(%d)' % n)
    xs, xd = T.ex_lists(n)
    bs, bd = L(h0, 'tpBs'), L(h0, 'tpBd')
    sets_ok.append(max(abs(a - b) for a, b in zip(bs + bd, xs + xd)) < 1e-12 and len(bs) == 100 and len(bd) == 400
                   and G(h0, 'tpSrc').startswith('Practice set %d: ' % n) and G(h0, 'tpA') == 0 and G(h0, 'tpB') == 1)
    cs, cd, cl = T.cllr_parts(xs, xd); cm = T.cllr_min_pav(xs, xd); ch = T.cllr_min_hull(xs, xd)
    cl_rows.append((n, G(h0, 'tpCs'), cs, G(h0, 'tpCd'), cd, G(h0, 'tpCl'), cl, G(h0, 'tpCmin'), cm, ch, G(h0, 'tpCcal')))
check('A2 the seven practice sets: 100 same-source and 400 different-source log10 LRs, m + s z, with the means and SDs of tippett_ref.EXAMPLES '
      '(set 1: means 1.5 and -1.5, SD root(3 / ln 10) = %.6f), every value within 1E-12 of the reference; the shift 0 and the stretch 1' % T.S15,
      all(sets_ok), sets_ok)
rel = lambda a, b: abs(a - b) / max(abs(b), 1e-300)
check('A3 the average cost of each kind and Cllr = (1/2) [(1/Ns) sum log2(1 + 1/LR) + (1/Nd) sum log2(1 + LR)] (Handbook, equation 20.23), for the '
      'seven sets, against mpmath at 40 digits (relative difference below 1E-12): Cllr %s' % [round(r[6], 4) for r in cl_rows],
      all(rel(r[1], r[2]) < 1e-12 and rel(r[3], r[4]) < 1e-12 and rel(r[5], r[6]) < 1e-12 for r in cl_rows), cl_rows)
check('A4 Cllr min for the seven sets: TippettLab\'s PAV against tippett_ref\'s PAV and against the convex hull of the ROC curve, an algorithm of '
      'its own (Fawcett and Niculescu-Mizil 2007), all three within 1E-12: %s; sets 1 to 4 share one Cllr min, 0.3063, because a shift or a stretch '
      'keeps the LRs in their order; set 6 (every LR 1) and set 7 (turned round) have 1; Cllr cal = Cllr - Cllr min' % [round(r[8], 4) for r in cl_rows],
      all(abs(r[7] - r[8]) < 1e-12 and abs(r[8] - r[9]) < 1e-12 and abs(r[10] - (r[5] - r[7])) < 1e-12 for r in cl_rows)
      and len(set(round(r[8], 12) for r in cl_rows[:4])) == 1 and abs(cl_rows[5][8] - 1) < 1e-12 and abs(cl_rows[6][8] - 1) < 1e-12, cl_rows)
# random lists with ties, of both kinds, through the student's form (the program's own path)
rng = random.Random(36)
pav_bad, mis_bad, line_bad, nrand = [], [], [], 0
for trial in range(400):
    ns_, nd_ = rng.randint(1, 30), rng.randint(1, 60)
    grid = rng.choice([None, 0.5, 1.0])
    def draw(mu):
        v = rng.gauss(mu, rng.choice([0.3, 1.0, 2.5]))
        return round(v / grid) * grid if grid else round(v, 3)
    xs = [draw(rng.uniform(-1, 3)) for _ in range(ns_)]; xd = [draw(rng.uniform(-3, 1)) for _ in range(nd_)]
    S(h0, 'tpBs', xs); S(h0, 'tpBd', xd); S(h0, 'tpNs', ns_); S(h0, 'tpNd', nd_); S(h0, 'tpA', 0); S(h0, 'tpB', 1); S(h0, 'tpEx', 0)
    h0.execute('tpNew()'); nrand += 1
    cm_ = T.cllr_min_pav(xs, xd); ch_ = T.cllr_min_hull(xs, xd)
    if not (abs(G(h0, 'tpCmin') - cm_) < 1e-11 and abs(cm_ - ch_) < 1e-11 and G(h0, 'tpCmin') <= G(h0, 'tpCl') + 1e-12):
        pav_bad.append((xs, xd, G(h0, 'tpCmin'), cm_, ch_))
    ms_, md_, es_, ed_ = T.misleading(xs, xd)
    if (G(h0, 'tpMs'), G(h0, 'tpMd'), G(h0, 'tpEs'), G(h0, 'tpEd')) != (ms_, md_, es_, ed_): mis_bad.append((xs, xd))
    for Lv in sorted(set([0.0, rng.choice(xs), rng.choice(xd), round(rng.uniform(-4, 4), 1)])):
        want = T.counts_at(xs, xd, Lv)
        got = (ns_ - h0.call('tpCntLE', [float(v) for v in L(h0, 'tpS')], Lv), nd_ - h0.call('tpCntLE', L(h0, 'tpD'), Lv),
               h0.call('tpCntLE', L(h0, 'tpS'), Lv), nd_ - h0.call('tpCntLT', L(h0, 'tpD'), Lv))
        if tuple(got) != want: line_bad.append((Lv, got, want))
check('A5 Cllr min over %d random pairs of lists (1 to 30 same-source and 1 to 60 different-source log10 LRs, a third of them on a grid of 0.5 '
      'and a third on a grid of 1, so that there are many ties within and between the kinds): TippettLab\'s PAV, tippett_ref\'s PAV and the ROC '
      'hull agree within 1E-11, and Cllr min is never above Cllr' % nrand, not pav_bad, pav_bad[:2])
check('A6 the misleading counts (same-source LRs below 1, different-source above 1) and the counts of LRs of exactly 1, over the same %d pairs'
      % nrand, not mis_bad, mis_bad[:2])
check('A7 the counts at the red line in both styles (larger than the line; at or below; different-source at or above), at 0, at a value of each '
      'list (a tie with the line) and at a random place, over the same pairs, against counting one by one (tpCntLE and tpCntLT halve the list)',
      not line_bad, line_bad[:3])
# the fit
fit_rows, fit_bad = [], []
for n in range(1, 8):
    h0.execute('tpExample(%d)' % n); h0.execute('tpFit()')
    xs, xd = T.ex_lists(n)
    fok = G(h0, 'tpFok')
    if n in (6, 7):
        fit_rows.append((n, fok)); continue
    a, b, c = T.cal_fit(xs, xd)
    fit_rows.append((n, fok, G(h0, 'tpFa'), a, G(h0, 'tpFb'), b, G(h0, 'tpFc'), c))
    if not (fok == 1 and abs(G(h0, 'tpFa') - a) < 1e-6 and abs(G(h0, 'tpFb') - b) < 1e-6 and abs(G(h0, 'tpFc') - c) < 1e-9 and G(h0, 'tpFc') <= G(h0, 'tpCl') + 1e-12):
        fit_bad.append(fit_rows[-1])
check('A8 the best shift and stretch (logistic regression, Newton\'s method) for sets 1 to 5 against SciPy\'s minimizer of Cllr (Nelder-Mead, then '
      'BFGS): a and b within 1E-6 and the Cllr after them within 1E-9, never above the Cllr before; set 2 gives a = %.4f, b = %.4f, set 3 b = %.4f, set 4 '
      'b = %.4f; set 6 (every LR 1) is refused as -1, and set 7 (turned round) as -3, the best stretch below 0'
      % (fit_rows[1][3], fit_rows[1][5], fit_rows[2][5], fit_rows[3][5]),
      not fit_bad and fit_rows[5] == (6, -1) and fit_rows[6] == (7, -3), (fit_bad, fit_rows))
# the fit after a shift and a stretch: the same calibrated LRs; the refusals -2, -3, -4
h0.execute('tpExample(3)'); S(h0, 'tpA', 0.7); S(h0, 'tpB', 1.6); h0.execute('tpNew()'); h0.execute('tpFit()')
a3, b3 = G(h0, 'tpFa'), G(h0, 'tpFb')
ref3 = T.cal_fit(*T.ex_lists(3))
comp_ok = G(h0, 'tpFok') == 1 and abs(a3 - ref3[0]) < 1e-6 and abs(b3 - ref3[1]) < 1e-6
def fit_of(xs, xd, a=0, b=1):
    S(h0, 'tpBs', xs); S(h0, 'tpBd', xd); S(h0, 'tpNs', len(xs)); S(h0, 'tpNd', len(xd)); S(h0, 'tpA', a); S(h0, 'tpB', b); S(h0, 'tpEx', 0)
    h0.execute('tpNew()'); h0.execute('tpFit()')
    return G(h0, 'tpFok')
refs_ = (fit_of([1.0, 2.0], [-1.0, 0.0]), fit_of([1.0, 2.0], [-1.0, 1.0]), fit_of([-1.0, 0.0], [1.0, 2.0]), fit_of([0.0, 0.0], [0.0]),
         fit_of([0.1, 0.2, 0.3, 0.4], [-0.1, -0.2, -0.3, 0.15]))
check('A9 the fit is made for the LRs as they are shown and turned into a shift and a stretch of the LRs as they were given: set 3 shifted by 0.7 '
      'and stretched by 1.6 calibrates to the same a and b as set 3 itself; and the refusals: lists that do not overlap (-2), lists that only touch '
      '(the same, -2), lists that point the wrong way (-3), every LR the same (-1), and a best stretch of 7.3, outside -5 to 5 (-4): %s' % (refs_,),
      comp_ok and refs_ == (-2, -2, -3, -1, -4), (a3, b3, ref3, refs_))
# the cost of one LR, from -500 to 500, against mpmath
worst = 0.0; cases = 0; under = []
for x in [k / 7.0 for k in range(-3500, 3501)] + [1e-6, -1e-6, 4.0001, -4.0001, 4.343, -4.343, 300.5, -300.5]:
    for fn, ex in (('tpCostS', lambda v: (mpmath.log1p(mpmath.power(10, -mpmath.mpf(v))) / mpmath.log(2))), ('tpCostD', lambda v: (mpmath.log1p(mpmath.power(10, mpmath.mpf(v))) / mpmath.log(2)))):
        want = ex(x); got = h0.call(fn, x); cases += 1
        if want > mpmath.mpf('1e-300'):
            worst = max(worst, float(abs(got - want) / want))
        elif not (0 <= got < 1e-300):
            under.append((fn, x, got))
check('A10 the cost of one LR, log2(1 + 1/LR) and log2(1 + LR), from log10 LR = -500 to 500 (%d values, the series for ln(1 + e) below e = 0.0001 '
      'among them) against mpmath: largest relative difference %.1e wherever the cost is above 1E-300, so no LR overflows and none loses its digits; '
      'a cost below 1E-300 (log10 LR beyond 300 the right way), where the PC\'s numbers end, is below 1E-300 too (0 on the calculator beyond 1E-434, '
      'where tpEx1 stops)' % (cases, worst), worst < 1e-12 and not under, (worst, under[:3]))
ax_bad = []
for n in range(1, 8):
    h0.execute('tpExample(%d)' % n)
    xs, xd = T.ex_lists(n)
    x0, x1, tk = T.axis(xs, xd)
    mc = max(T.cost_s(min(xs)), T.cost_d(max(xd))); top = max(2.0, 1.05 * mc); yt = T.nice(top / 4); y1 = math.ceil(top / yt - 1e-9) * yt
    hw = T.nice((x1 - x0) / 24)
    got = (G(h0, 'tpX0'), G(h0, 'tpX1'), G(h0, 'tpTk'), G(h0, 'tpYt'), G(h0, 'tpY1'), G(h0, 'tpHw'))
    want = (x0, x1, tk, yt, y1, hw)
    if any(abs(a - b) > 1e-9 for a, b in zip(got, want)) or not (10 <= round((x1 - x0) / hw) <= 24): ax_bad.append((n, got, want))
check('A11 the chart\'s ends and tick (from the smallest LR to the largest, at least -1 to 1, a nice tick near a sixth), the cost page\'s top and tick '
      '(the largest cost and a twentieth, at least 2 bits, rounded up to a nice tick of about a quarter) and the bars\' width (from 10 to 24 bars), '
      'for the seven sets', not ax_bad, ax_bad)
# texts
tx = [('tpC3', 0, '0'), ('tpC3', 0.0004999, '< 0.001'), ('tpC3', 0.3258799, '0.326'), ('tpC3', 1234.5678, '1,234.568'),
      ('tpCo', 0, '0'), ('tpCo', 0.0001, '< 0.001'), ('tpCo', 3.4594, '3.459'), ('tpCo', 9.9996, '10.0'), ('tpCo', 999.96, '1,000'), ('tpCo', 4983.2, '4,983'),
      ('tpAB', 0, '0'), ('tpAB', 1, '1'), ('tpAB', 0.25, '0.25'), ('tpAB', -1.0077654, MINUS + '1.008'), ('tpAB', 0.50384, '0.504'), ('tpAB', -0.0000823, '0.000'),
      ('tpEnd', -6, '1E' + MINUS + '6'), ('tpEnd', 4, '10,000'), ('tpEnd', -4, '0.0001'), ('tpEnd', 5, '1E5'), ('tpEnd', -2.5, '0.003162'),
      ('tpLRs', 0.5, '3.162'), ('tpLRs', -4.9, '1.259E' + MINUS + '5'), ('tpLRs', 2.5, '316.2'), ('tpLRs', -1, '0.1000'),
      ('tpPct', 0.095, '9.5%'), ('tpPct', 0.99951, '> 99.9%'), ('tpPct', 1, '100%')]
tbad = [(f, v, h0.call(f, v), w) for f, v, w in tx if h0.call(f, v) != w]
check('A12 the texts that numbers become (%d cases): costs with three decimals, "< 0.001" for one above 0 that would print as 0.000, and 0 only for '
      'a cost of exactly 0; a shift or a stretch as typed, or with three decimals; the chart\'s ends as LRs; the LR at the red line from its '
      'logarithm with four significant digits (rule 60); shares with one decimal' % len(tx), not tbad, tbad)
# TP_VALS
h0.execute('tpExample(1)'); S(h0, 'tpL', 0.5); h0.execute('tpVals()')
tv = list(G(h0, 'TP_VALS'))
xs, xd = T.ex_lists(1)
c_ = T.counts_at(xs, xd, 0.5)
want_tv = [T.cllr(xs, xd), T.cllr_min_pav(xs, xd), T.cllr(xs, xd) - T.cllr_min_pav(xs, xd), 9 / 100, 38 / 400, 10 ** 0.5, c_[0] / 100, c_[1] / 400]
S(h0, 'tpL', 350); h0.execute('tpVals()'); tv2 = list(G(h0, 'TP_VALS'))
check('A13 TP_VALS = {Cllr, Cllr min, Cllr cal, the two misleading rates, the LR at the red line, the two shares larger than it}, as the header says: '
      'for set 1 with the line at log10 LR = 0.5, %s; and -1 for an LR at the line beyond 1E300' % [round(v, 4) for v in tv],
      len(tv) == 8 and all(abs(a - b) < 1e-12 for a, b in zip(tv, want_tv)) and tv2[5] == -1, (tv, want_tv, tv2))
# A14: the calculator's 12 digits
m_bad, m_n, m_min = [], 0, [1.0]
for n in range(1, 8):
    for (a, b) in ((0, 1), (1, 2), (-0.5, 0.5)):
        xs12, xd12 = M12.set12(n)
        if (a, b) != (0, 1): xs12, xd12 = M12.adjust12(xs12, xd12, a, b)
        mod = M12.calc12(xs12, xd12)
        exs, exd = M12.exact_set(n)
        exs = sorted(a + b * v for v in exs); exd = sorted(a + b * v for v in exd)
        ex = M12.exact_calc(exs, exd)
        for mv, ev in zip(mod, ex):
            m_n += 1
            if M12.c3(mv) != M12.c3(ev) and float(M12.tie_margin(ev, 3)) > 1e-9: m_bad.append((n, a, b, M12.c3(mv), M12.c3(ev)))
            if ev > 0.0005: m_min[0] = min(m_min[0], float(M12.tie_margin(ev, 3)))
        # the costs at the red line, at every stop of the line
        x0, x1, _ = T.axis([float(v) for v in exs], [float(v) for v in exd])
        for k in range(int(round(x0 * 10)), int(round(x1 * 10)) + 1):
            Lv = Decimal(k) / 10
            for f12, fex in ((M12.cost_s, lambda v: (mpmath.log1p(mpmath.power(10, -v)) / mpmath.log(2))), (M12.cost_d, lambda v: (mpmath.log1p(mpmath.power(10, v)) / mpmath.log(2)))):
                mv = f12(Lv); ev = fex(mpmath.mpf(str(Lv))); m_n += 1
                if M12.co(mv) != M12.co(ev): m_bad.append(('line', n, str(Lv), M12.co(mv), M12.co(ev)))
check('A14 a model of the calculator\'s 12 digits (tippett12_model.py: each step of tpExample, tpCostS, tpCostD, tpSp, tpLn1, tpCalc and tpPAV '
      'rounded to 12 significant digits): every text that TippettLab writes of Cllr, its two average costs, Cllr min and Cllr cal, for the seven sets '
      'as given, shifted by 1 and stretched by 2, and shifted by -0.5 and stretched by 0.5, and of the costs at every stop of the red line, is the exact '
      'number\'s text (%d texts; the nearest any exact Cllr comes to a place where its third decimal changes is %.1e)' % (m_n, m_min[0]),
      not m_bad, m_bad[:4])

# A15: a sweep over the shifts and stretches of every set: the chart's ticks, the cost page's ticks and the bars stay readable, and
# both pages are drawn (part D lays out every text of them)
sw_bad, sw_n = [], 0
for n in range(1, 8):
    for a in (-5, -2.5, 0, 2.5, 5):
        for b in (-5, -1, -0.2, 0, 0.2, 1, 5):
            h0.execute('tpExample(%d)' % n); S(h0, 'tpA', a); S(h0, 'tpB', b); h0.execute('tpNew()')
            nt = round((G(h0, 'tpX1') - G(h0, 'tpX0')) / G(h0, 'tpTk')) + 1
            ny = round(G(h0, 'tpY1') / G(h0, 'tpYt')) + 1
            nb = round((G(h0, 'tpX1') - G(h0, 'tpX0')) / G(h0, 'tpHw'))
            for pg_ in (1, 2):
                S(h0, 'tpPg', pg_); S(h0, 'tpG2', 0); S(h0, 'tpL', G(h0, 'tpX1')); h0.execute('tpDraw()')
            sw_n += 1
            if not (5 <= nt <= 13 and 3 <= ny <= 9 and 10 <= nb <= 24 and G(h0, 'tpX0') < 0 < G(h0, 'tpX1')):
                sw_bad.append((n, a, b, nt, ny, nb))
check('A15 a sweep of the seven sets, each shifted by -5, -2.5, 0, 2.5 and 5 and stretched by -5, -1, -0.2, 0, 0.2, 1 and 5 (%d settings): the '
      'axis across has 5 to 13 ticks and holds LR = 1 inside, the cost page has 3 to 9 ticks, and there are 10 to 24 bars; both pages are '
      'drawn for each, with the red line at the right end, and part D lays out their texts' % sw_n, not sw_bad, sw_bad[:5])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run()
wel = last(h, 'tpWelcome'); p1 = last(h, 'tpDraw1')
want1 = ['LR = 1', LG10 + ' LR = 0.000', 'Same source:', '91.0% larger', '91 of 100', 'Different source:', '9.5% larger', '38 of 400',
         'Misleading LRs:', 'same source 9.0%', 'different 9.5%', 'Cllr = 0.326']
check('B1 the opening page names the program and its version and waits for a key; the first page is the Tippett plot of practice set 1 in Aitken and '
      'Taroni\'s style, with the red line at LR = 1 and the panel %s; its soft keys are Data, Adjust, Bars, Style, Cost and Menu; the idle Esc quits'
      % want1, wel is not None and 'TippettLab' in alltext(wel) and 'beta ver01' in alltext(wel) and p1 is not None and panel(p1) == want1
      and one(p1, 6, 3) == 'Tippett plot: the share of LRs larger' and one(p1, 6, 15) == 'Practice set 1: well calibrated'
      and menu_of(h, 'tpDraw1') == ['Data', 'Adjust', 'Bars', 'Style', 'Cost', 'Menu'] and err is None
      and res == 'TippettLab: Cllr = 0.326, misleading 9.0% and 9.5%; see TP_VALS', (panel(p1) if p1 else None, res, err))
h, res, err = run(lambda h: h.press('Right', 'Right', 'Up', 'Left', 'Down', 'Down', 'Down'))
seq = [round(float(G(h, 'tpL')), 9)]
ls_ = [one(p_, 206, 28) for p_ in pages(h, 'tpDraw1')]
check('B2 Right and Left move the red line by 0.1 of log10 LR, and Up and Down by 1: LR = %s' % ls_,
      ls_[:8] == ['LR = 1', 'LR = 1.259', 'LR = 1.585', 'LR = 15.85', 'LR = 12.59', 'LR = 1.259', 'LR = 0.1259', 'LR = 0.01259'], ls_)
h, res, err = run(lambda h: h.press(*(['Up'] * 9)))
h2, res2, err2 = run(lambda h: h.press(*(['Down'] * 9)))
check('B3 the red line stops at the ends of the chart, log10 LR = 6 and -6 for set 1: after nine presses of Up, the last four frames all show '
      '"LR = 1.000E6", and after nine of Down "LR = 1.000E%s6"' % MINUS,
      [one(p_, 206, 28) for p_ in pages(h, 'tpDraw1')][-4:] == ['LR = 1.000E6'] * 4
      and [one(p_, 206, 28) for p_ in pages(h2, 'tpDraw1')][-4:] == ['LR = 1.000E' + MINUS + '6'] * 4, [one(p_, 206, 28) for p_ in pages(h, 'tpDraw1')])
h, res, err = run(lambda h: h.tap(150, 90))
h2, res2, err2 = run(lambda h: h.drag([(100, 90), (120, 90), (170, 90)]))
v1 = round(-6 + (150 - 34) / 164 * 12, 1); v2 = round(-6 + (170 - 34) / 164 * 12, 1)
check('B4 a tap on the chart puts the red line where the finger is, in steps of 0.1 (x = 150 is log10 LR = %.1f); a drag carries it along (to %.1f '
      'at x = 170)' % (v1, v2), abs(G(h, 'tpL') - v1) < 1e-9 and abs(G(h2, 'tpL') - v2) < 1e-9 and len(pages(h2, 'tpDraw1')) >= 4,
      (G(h, 'tpL'), G(h2, 'tpL')))
h, res, err = run(lambda h: h.tap(230, 30).answer({'flV': 50}))
pg = last(h, 'tpDraw1')
h2, res2, err2 = run(lambda h: h.tap(230, 30).answer(CANCEL))
h3, res3, err3 = run(lambda h: h.tap(230, 30).answer({'flV': 0}))
h4, res4, err4 = run(lambda h: h.tap(230, 30).answer({'flV': 2e6}))
h5, res5, err5 = run(lambda h: h.tap(230, 46).answer({'flV': 1e6}))
check('B5 a tap on LR = at the right opens the form of the red line, "An LR from 1E%s6 to 1E6": 50 puts the line at log10 LR = 1.699 without a step '
      '("LR = 50.00"); Cancel changes nothing; 0 and 2,000,000 are refused and change nothing; 1,000,000, the end, is taken'
      % MINUS, one(pg, 206, 28) == 'LR = 50.00' and one(pg, 206, 40) == LG10 + ' LR = 1.699' and G(h2, 'tpL') == 0 and not boxes(h2)
      and boxes(h3) == ['An LR is above 0, so nothing was changed.'] and G(h3, 'tpL') == 0
      and boxes(h4) == ['The LR must be from 1E' + MINUS + '6 to 1E6, the ends of the chart, so nothing was changed.'] and G(h4, 'tpL') == 0
      and abs(G(h5, 'tpL') - 6) < 1e-12 and h.inputs[0].helps == ['An LR from 1E' + MINUS + '6 to 1E6'],
      (one(pg, 206, 28), one(pg, 206, 40), boxes(h3), boxes(h4), G(h5, 'tpL'), h.inputs[0].helps))
h, res, err = run(lambda h: h.tap(*K4))
pm = last(h, 'tpDraw1')
h2, res2, err2 = run(lambda h: h.tap(*K4).tap(*K4))
pa = last(h2, 'tpDraw1')
check('B6 Style switches to Morrison\'s style (the title, "9.0% at or below" and "9.5% at or above" at LR = 1, and an orange note for one frame) '
      'and back to Aitken and Taroni\'s (its own note); the misleading lines and Cllr stay the same',
      one(pm, 6, 3) == 'Tippett plot in Morrison\'s style' and panel(pm)[3] == '9.0% at or below' and panel(pm)[6] == '9.5% at or above'
      and one(pm, 6, 193) == 'Morrison\'s style: same-source LRs at or' and panel(pm)[8:] == want1[8:]
      and one(pa, 6, 193) == 'Aitken and Taroni\'s style: both curves' and panel(pa) == want1, (panel(pm), one(pm, 6, 193)))
h, res, err = run(lambda h: h.tap(*K3))
pb = last(h, 'tpDraw1')
h2, res2, err2 = run(lambda h: h.tap(*K3).tap(*K3))
check('B7 Bars draws the two kinds as bars (the title "The two kinds of LRs, as bars", a top of 20%% and 10%% halfway for set 1, the soft key reading '
      'Curves), with the same panel; Curves goes back',
      one(pb, 6, 3) == 'The two kinds of LRs, as bars' and '20%' in alltext(pb) and '10%' in alltext(pb) and panel(pb) == want1
      and menu_of(h, 'tpDraw1') == ['Data', 'Adjust', 'Curves', 'Style', 'Cost', 'Menu'] and G(h2, 'tpBar') == 0 and abs(G(h, 'tpHm') - 0.2) < 1e-12,
      (one(pb, 6, 3), alltext(pb)[:6], G(h, 'tpHm')))
h, res, err = run(lambda h: h.tap(*K5).press('Left'))
pc = last(h, 'tpDraw2')
c_s = T.cost_s(-0.1); c_d = T.cost_d(-0.1)
want2 = ['LR = 0.7943', 'costs, in bits:', 'same source ' + M12.co(c_s), 'different ' + M12.co(c_d), 'Average cost:', 'same source 0.324',
         'different 0.327', 'Cllr = 0.326', 'half of their sum', 'from overlap 0.306', 'calibration 0.020']
check('B8 Cost shows what Cllr charges each LR (the Handbook\'s Figure 20.12): at LR = 0.7943, a same-source LR costs %.4f bits and a different-source '
      'LR %.4f; the panel %s; its soft keys are Data, Adjust, Every, Tippett and Menu' % (c_s, c_d, want2),
      pc is not None and panel2(pc) == want2 and one(pc, 6, 3) == 'What Cllr charges each LR, in bits'
      and menu_of(h, 'tpDraw2') == ['Data', 'Adjust', '', 'Every', 'Tippett', 'Menu'], (panel2(pc) if pc else None, menu_of(h, 'tpDraw2')))
h, res, err = run(lambda h: h.tap(*K5).tap(*K4).press('Enter'))
evs = pages(h, 'tpPgEnd')
h2, res2, err2 = run(lambda h: h.tap(*K5).press('Esc'))
h3, res3, err3 = run(lambda h: h.tap(*K5).tap(*K5))
check('B9 on the cost page, Every opens the two pages of every number, and a key goes from the first to the second and back to the cost page; Esc '
      'and the soft key Tippett go back to the Tippett plot (Esc again quits)',
      len(evs) == 2 and one(evs[0], 12, 8) == 'Every number 1/2: the LRs' and one(evs[1], 12, 8) == 'Every number 2/2: the cost, Cllr'
      and pages(h2, 'tpDraw2') and len(pages(h2, 'tpDraw1')) == 2 and len(pages(h3, 'tpDraw1')) == 2 and err2 is None and err3 is None,
      ([one(e_, 12, 8) for e_ in evs], len(pages(h2, 'tpDraw1'))))
e1, e2 = alltext(evs[0]), alltext(evs[1])
xs, xd = T.ex_lists(1)
want_e = ['Practice set 1: well calibrated', 'Same source: 100 LRs, from ' + lrs(min(xs)) + ' to ' + lrs(max(xs)),
          'Different source: 400 LRs, from ' + lrs(min(xd)) + ' to ' + lrs(max(xd)), 'Shift a = 0, stretch b = 1: the LRs as they were given',
          'The red line: LR = 1, ' + LG10 + ' LR = 0.000', 'Same-source LRs larger: 91 of 100 (91.0%)', 'Same-source LRs at or below: 9 of 100 (9.0%)',
          'Different-source LRs larger: 38 of 400 (9.5%)', 'Different-source LRs at or above: 38 of 400 (9.5%)', 'Misleading evidence (Handbook, p. 23):',
          'same-source LRs below 1: 9 of 100 (9.0%)', 'different-source LRs above 1: 38 of 400 (9.5%)', 'LRs of exactly 1: 0 same-source, 0 different-source']
a1, b1, c1 = T.cal_fit(xs, xd)
fitline = 'a = 0.000 and b = 1.008, which make Cllr 0.326.'
check('B10 the pages of every number for set 1: %s ...; the second page gives the two average costs, Cllr, Cllr min, Cllr cal and the best shift and '
      'stretch: "%s" (SciPy: a = %.2e, b = %.5f)' % (want_e[:3], fitline, a1, b1),
      [t_ for t_ in e1 if not t_.startswith('Every') and not t_.startswith('1/2')] == want_e
      and 'The average cost of the same-source LRs: 0.324' in e2 and 'The average cost of the different-source LRs: 0.327' in e2
      and 'Cllr, half of their sum: 0.326' in e2 and 'Cllr min, the part due to overlap: 0.306' in e2
      and 'Cllr cal = Cllr ' + MINUS + ' Cllr min, due to calibration: 0.020' in e2 and fitline in e2 and abs(a1) < 0.0005 and abs(b1 - 1.008) < 0.0005,
      ([t_ for t_ in e1], e2))
# Adjust: the form, its Cancel and refusals, Calibrate, back
h, res, err = run(lambda h: h.tap(*K2).choose(1).answer({'faA': 1, 'faB': 2}))
pg = last(h, 'tpDraw1')
xs2, xd2 = T.adjust(*T.ex_lists(1), 1, 2)
h2, res2, err2 = run(lambda h: h.tap(*K2).choose(1).answer(CANCEL))
h3, res3, err3 = run(lambda h: h.tap(*K2).choose(1).answer({'faA': 6, 'faB': 1}))
h4, res4, err4 = run(lambda h: h.tap(*K2).choose(1).answer({'faA': 0, 'faB': -5.5}))
h5, res5, err5 = run(lambda h: h.tap(*K2).choose(0))
check('B11 Adjust, Type a shift and a stretch: a = 1 and b = 2 make every log10 LR 1 + 2 x (the title "Practice set 1, shifted by 1 and stretched by 2", '
      'Cllr %.3f, Cllr min unchanged); Cancel, a shift of 6 and a stretch of -5.5 (each refused with the range) and Esc at the menu change nothing'
      % T.cllr(xs2, xd2),
      one(pg, 6, 15) == 'Practice set 1, shifted by 1 and stretched by 2' and abs(G(h, 'tpCl') - T.cllr(xs2, xd2)) < 1e-12
      and abs(G(h, 'tpCmin') - cl_rows[0][8]) < 1e-12 and state(h2)[:5] == state(h5)[:5] and G(h2, 'tpB') == 1
      and boxes(h3) == ['The shift a and the stretch b must each be from ' + MINUS + '5 to 5, so nothing was changed.'] and G(h3, 'tpA') == 0
      and boxes(h4) == boxes(h3) and G(h4, 'tpB') == 1 and not boxes(h5),
      (one(pg, 6, 15), G(h, 'tpCl'), boxes(h3), boxes(h4)))
h, res, err = run(lambda h: h.tap(*K1).choose(2).tap(*K2).choose(2))
pg = last(h, 'tpDraw1')
a2, b2, c2 = T.cal_fit(*T.ex_lists(2))
h2, res2, err2 = run(lambda h: h.tap(*K1).choose(2).tap(*K2).choose(2).tap(*K2).choose(3))
pg2 = last(h2, 'tpDraw1')
check('B12 Calibrate on set 2 sets the best shift and stretch, a = %.4f and b = %.4f, and Cllr falls from 0.592 to %.3f (the note "Calibrated: ..." '
      'for one frame); Back to the LRs as they were puts 0 and 1 back' % (a2, b2, c2),
      abs(G(h, 'tpA') - a2) < 1e-6 and abs(G(h, 'tpB') - b2) < 1e-6 and abs(G(h, 'tpCl') - c2) < 1e-9
      and one(pg, 6, 193) == 'Calibrated: the shift and the stretch' and one(pg, 6, 15) == 'Practice set 2, shifted by ' + MINUS + '1.008 and stretched by 1.008'
      and G(h2, 'tpA') == 0 and G(h2, 'tpB') == 1 and one(pg2, 6, 193) == 'Back to the LRs as they were given:' and abs(G(h2, 'tpCl') - cl_rows[1][6]) < 1e-12,
      (G(h, 'tpA'), G(h, 'tpB'), one(pg, 6, 15), one(pg, 6, 193)))
h6, r6, e6 = run(lambda h: h.tap(*K1).choose(6).tap(*K2).choose(2))
h7, r7, e7 = run(lambda h: h.tap(*K1).choose(7).tap(*K2).choose(2))
check('B13 Calibrate refuses set 6 ("Every LR is the same, ...") and set 7 ("These LRs point the wrong way: ...") and changes nothing',
      boxes(h6) == ['Every LR is the same, so no shift and stretch is best.  Nothing was changed.']
      and boxes(h7) == ['These LRs point the wrong way: the best stretch is below 0, which would turn them round.  Nothing was changed.']
      and G(h6, 'tpA') == 0 and G(h6, 'tpB') == 1 and G(h7, 'tpB') == 1, (boxes(h6), boxes(h7)))
# the practice sets through Data, and Esc
okd = []
for n in range(1, 8):
    h, res, err = run(lambda h, n=n: h.tap(*K1).choose(n))
    okd.append(G(h, 'tpEx') == n and abs(G(h, 'tpCl') - cl_rows[n - 1][6]) < 1e-12 and one(last(h, 'tpDraw1'), 6, 15).startswith('Practice set %d: ' % n))
h, res, err = run(lambda h: h.tap(*K1).choose(0))
check('B14 Data, then each of the seven practice sets, loads it (title, Cllr); Esc at the menu changes nothing; the menu\'s items are %s'
      % ALLC[-1].items if ALLC else '', all(okd) and G(h, 'tpEx') == 1 and not boxes(h), okd)
# the student's lists
LISTS = {'D1': [100.0, 30.0, 5.0, 0.5, 2000.0, 1.0], 'D2': [0.01, 0.2, 1.5, 0.001, 0.05, 0.3, 1.0], 'D3': [10.0, 100.0], 'D4': [0.1, 1.0],
         'D5': [1e-99, 1e99], 'D6': [-0.5, 2.0, 3.0], 'D7': [], 'D8': [float(x) for x in range(1, 1002)], 'D9': [2.0, -1.0, 0.0], 'D0': [1e-100]}
def lists(i, j, k=1, more=None):
    def go(h):
        h.tap(*K1).choose(8).choose(k).answer({'f2I': i, 'f2J': j})
        if more: more(h)
    return go
h, res, err = run(lists(1, 2), lists=LISTS)
ys = [math.log10(v) for v in LISTS['D1']]; yd = [math.log10(v) for v in LISTS['D2']]
pg = last(h, 'tpDraw1')
check('B15 Data, Your two lists, Likelihood ratios: D1 and D2 load as log10 LRs (the title "Your lists: same D1, different D2"); Cllr %.4f, Cllr min '
      '%.4f, the misleading counts 1 and 1 and one LR of exactly 1 of each kind, as tippett_ref has them' % (T.cllr(ys, yd), T.cllr_min_pav(ys, yd)),
      one(pg, 6, 15) == 'Your lists: same D1, different D2' and abs(G(h, 'tpCl') - T.cllr(ys, yd)) < 1e-12 and abs(G(h, 'tpCmin') - T.cllr_min_pav(ys, yd)) < 1e-12
      and (G(h, 'tpMs'), G(h, 'tpMd'), G(h, 'tpEs'), G(h, 'tpEd')) == T.misleading(sorted(ys), sorted(yd)) and G(h, 'tpKind') == 1,
      (one(pg, 6, 15), G(h, 'tpCl'), T.cllr(ys, yd)))
h, res, err = run(lists(9, 6, 2), lists=LISTS)
check('B16 Their logarithms: D9 and D6 load as log10 LRs as they are (Cllr %.4f)' % T.cllr(LISTS['D9'], LISTS['D6']),
      abs(G(h, 'tpCl') - T.cllr(LISTS['D9'], LISTS['D6'])) < 1e-12 and G(h, 'tpKind') == 2 and not boxes(h), boxes(h))
refs = [('D7 empty', lists(7, 1), 'Each list needs at least 1 value, and D7 has 0 and D1 has 6.  Nothing was changed.'),
        ('more than 1,000', lists(8, 1), 'TippettLab takes at most 1,000 values in each list, so that it answers quickly.  Nothing was changed.'),
        ('LR of 0 or below', lists(6, 1), 'Every LR of D6 must be above 0, and value 1 is not, so nothing was changed.'),
        ('LR below 1E-99', lists(1, 0), 'Every LR of D0 must be from 1E' + MINUS + '99 to 1E99, and value 1 is not, so nothing was changed.'),
        ('log10 LR above 99', lists(1, 2, 2), 'Every ' + LG10 + ' LR of D1 must be from ' + MINUS + '99 to 99, and value 1 is not, so nothing was changed.'),
        ('D12', lists(12, 1), 'Each list must be one of D0 to D9, so type whole numbers from 0 to 9.  Nothing was changed.'),
        ('D1.5', lists(1.5, 2), 'Each list must be one of D0 to D9, so type whole numbers from 0 to 9.  Nothing was changed.')]
rb = []
for nm, sc, want in refs:
    h, res, err = run(sc, lists=LISTS)
    rb.append((nm, boxes(h) == [want] and G(h, 'tpEx') == 1 and G(h, 'tpNs') == 100, boxes(h)))
h, res, err = run(lambda h: h.tap(*K1).choose(8).choose(0), lists=LISTS)
h2, res2, err2 = run(lambda h: h.tap(*K1).choose(8).choose(1).answer(CANCEL), lists=LISTS)
h3, res3, err3 = run(lists(5, 5, 1, lambda h: h.tap(*K2).choose(1).answer({'faA': 5, 'faB': 5})), lists=LISTS)
check('B17 every refusal of the lists says why and changes nothing (%s); Esc at "What do your lists hold?" and Cancel on the form change nothing; '
      'lists at the ends (1E-99 and 1E99, then shifted by 5 and stretched by 5, log10 LR from -490 to 500) are drawn with no error'
      % [r_[0] for r_ in rb], all(r_[1] for r_ in rb) and G(h, 'tpEx') == 1 and G(h2, 'tpEx') == 1 and not boxes(h) and not boxes(h2)
      and err3 is None and G(h3, 'tpX1') >= 500, [r_ for r_ in rb if not r_[1]])
h, res, err = run(lists(3, 4, 1, lambda h: h.tap(*K2).choose(2)), lists=LISTS)
h2, res2, err2 = run(lists(4, 3, 1, lambda h: h.tap(*K2).choose(2)), lists=LISTS)
check('B18 Calibrate refuses lists that do not overlap ("No different-source LR is above a same-source LR, ...") and lists that point the wrong way',
      boxes(h) == ['No different-source LR is above a same-source LR, so a stretch could grow without end.  Nothing was changed.']
      and boxes(h2) == ['These LRs point the wrong way: the best stretch is below 0, which would turn them round.  Nothing was changed.'],
      (boxes(h), boxes(h2)))
# the menu, help, and quitting
h, res, err = run(lambda h: h.tap(*K6).choose(6).press(*(['Enter'] * 8)))
hp = pages(h, 'tpPgEnd')
heads = [one(p_, 12, 8) for p_ in hp]
foots = [one(p_, 12, 220) for p_ in hp]
h2, res2, err2 = run(lambda h: h.tap(*K6).choose(6).press('Esc'))
check('B19 Menu, Help shows eight pages, each with its number in its title and its footer (%s ...); a key goes to the next page, the last goes back '
      'to the chart, and Esc on the first page goes back at once' % heads[:2],
      len(hp) == 8 and all(h_.startswith('TippettLab help %d/8: ' % (i + 1)) for i, h_ in enumerate(heads))
      and foots[-1] == '8/8, tap or key = back to the chart' and all(f_ == '%d/8, tap or key = next page, Esc = back' % (i + 1) for i, f_ in enumerate(foots[:-1]))
      and len(pages(h2, 'tpPgEnd')) == 1, (heads, foots))
h, res, err = run(lambda h: h.tap(*K6).choose(2))
h2, res2, err2 = run(lambda h: h.tap(*K6).choose(3))
h3, res3, err3 = run(lambda h: h.tap(*K6).choose(4).choose(3))
h4, res4, err4 = run(lambda h: h.tap(*K6).choose(5).choose(1).answer({'faA': 0, 'faB': 0.5}))
h5, res5, err5 = run(lambda h: h.tap(*K6).choose(7))
h6, res6, err6 = run(lambda h: h.tap(*K6).choose(0))
h7, res7, err7 = run(lambda h: h.press('Enter').choose(7))
check('B20 the Menu: What Cllr charges each LR opens the cost page; Show every number its two pages; Practice sets or your lists the Data menu; '
      'Shift, stretch or calibrate the Adjust menu; Quit ends the program; Esc at the menu changes nothing; Enter opens the menu',
      pages(h, 'tpDraw2') and len(pages(h2, 'tpPgEnd')) >= 1 and G(h3, 'tpEx') == 3 and G(h4, 'tpB') == 0.5
      and res5 == res7 and res5.startswith('TippettLab: Cllr = 0.326') and len(pages(h6, 'tpDraw1')) == 2 and len(pages(h5, 'tpDraw1')) == 1,
      (res5, res7))
h, res, err = run(lambda h: h.tap(*K1).choose(7))
check('B21 what TippettLab returns: "TippettLab: Cllr = 5.309, misleading 91.0% and 90.5%; see TP_VALS" for set 7, and TP_VALS stays in Home',
      res == 'TippettLab: Cllr = 5.309, misleading 91.0% and 90.5%; see TP_VALS' and len(G(h, 'TP_VALS')) == 8, (res, G(h, 'TP_VALS')))
h, res, err = run(lambda h: h.tap(*K1).choose(6))
pg6 = last(h, 'tpDraw1')
h2, res2, err2 = run(lambda h: h.tap(*K1).choose(6).tap(*K3))
check('B22 for practice set 6, where every LR is 1, the two curves lie on top of each other and the blue one cannot be seen, so the hint says so: '
      '"The two curves lie on top of each other, / because every LR is the same."; the bars keep their own hint',
      [one(pg6, 6, 193), one(pg6, 6, 205)] == ['The two curves lie on top of each other,', 'because every LR is the same.']
      and one(last(h2, 'tpDraw1'), 6, 193) == 'Each bar: the share of one kind of LR', [one(pg6, 6, 193), one(pg6, 6, 205)])
# every set on both pages, both styles and the bars, and their pages of every number, for part D
for n in range(1, 8):
    run(lambda h, n=n: h.tap(*K1).choose(n).tap(*K3).tap(*K4).tap(*K3).press('Right').tap(*K5).press('Up').tap(*K4).press('Enter').press('Enter')
        .tap(*K2).choose(2).tap(*K4).press('Enter').press('Enter'))
run(lists(5, 5, 1, lambda h: (h.tap(*K2).choose(1).answer({'faA': 5, 'faB': 5}), h.tap(*K5), h.press('Down'), h.tap(*K4), h.press('Enter'), h.press('Enter'))), lists=LISTS)
run(lists(1, 2, 1, lambda h: (h.tap(*K5), h.tap(*K4), h.press('Enter'), h.press('Enter'), h.tap(*K2).choose(2))), lists=LISTS)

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
      'and no help line longer than 47 (%d lines, the longest %d); no form title is longer than 31 (%d different titles on the 3 forms)'
      % (len(set(i for c_ in ALLC for i in c_.items)), max(len(i) for c_ in ALLC for i in c_.items), len(labs), len(helps), max(len(x) for x in helps), len(ititles)),
      not longi and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and max(len(t_) for t_ in ititles) <= 31 and len(ititles) == 3,
      (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], ititles))
WIDE = {'tpF(rlI, 0)': '1,000', 'tpF(f2I, 0)': '9', 'tpF(f2J, 0)': '9', 'tpF(SIZE(f2A), 0)': '1,000', 'tpF(SIZE(f2B), 0)': '1,000',
        'tpEnd(tpX0)': '1.000E' + MINUS + '499', 'tpEnd(tpX1)': '1.000E499', 'tpAB(tpFa)': MINUS + '0.0001234', 'tpAB(tpFb)': MINUS + '0.0001234'}
srcboxes = []
for mm in msgs + re.findall(r'RETURN "([^"]*(?:"[^;]*)?)"; END;', SRC[SRC.index('tpFitMsg()'):SRC.index('tpFitMsg()') + 1200]):
    txt = mm
    for k_, v_ in WIDE.items(): txt = txt.replace('" + ' + k_ + ' + "', v_)
    txt = txt.replace('" + tpMn + "', MINUS).replace('" + tpLg10 + "', LG10).replace('" + rlNm + "', 'D9').replace('tpFitMsg() + "', 'These LRs point the wrong way: the best stretch is below 0, which would turn them round.')
    txt = txt.replace('"', '')
    if '+' in txt: txt = re.sub(r'\s*\+\s*', '', txt)
    srcboxes.append((len(mb_lines(txt)), txt))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words (tools/msgbox_fit_v1.py): the %d boxes of the source, each '
      'number taken at its widest (the most lines any of them takes: %d), and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and len(shown) >= 12,
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
_new = os.path.basename(PROG); _cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)'
      % (len(titles_), max(titles_, key=len), max(len(t_) for t_ in titles_)), not _cut and len(titles_) == 4 and max(len(t_) for t_ in titles_) <= 31, (_cut[:4], titles_))
longest = max(RETS, key=len)
check('D8 what TippettLab returns fits the Program Catalog\'s box of five lines of 26 characters, the longest of the %d runs too (%r, %d lines)'
      % (len(RETS), longest, len(box_lines('TippettLab()', longest))), all(len(box_lines('TippettLab()', r_)) <= 5 for r_ in RETS), longest)
labels_ = ['Data', 'Adjust', 'Bars', 'Curves', 'Style', 'Cost', 'Menu', 'Every', 'Tippett']
check('D9 every soft key\'s label fits its slot: no label is wider than "Chance" at the menu\'s glyph widths (font 3: %s; "Chances", 52, was cut on '
      'the Virtual Calculator, Lessons Learned v7zzl)' % [(l_, px(l_, 3)) for l_ in labels_],
      all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), [(l_, px(l_, 3)) for l_ in labels_ if px(l_, 3) > px('Chance', 3)])
# the checked file
if not NOZIP:
    zp = os.path.join('candidates', 'TippettLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('TippettLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 candidates/TippettLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
