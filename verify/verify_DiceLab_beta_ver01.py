#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_DiceLab_beta_ver01.py -- checks DiceLab beta ver01 (3 Dec 2026), a candidate: a game in which the student rolls
a die that may be fair or loaded, watches a bar for each face with chi-square and its p-value, and calls the die Fair or
Loaded, paying a point a roll and fifty for a wrong call; a record of the four outcomes (false accusations and misses);
and a page of many dice that tries the rule "call it loaded if p is below alpha" on hundreds of fair and loaded dice.

Roger, 3 Dec 2026, 07:40, of six games that show principles of statistics: "Shoot--lets do them all".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, ASCII code, LOCAL lines, the forms' number fields, the names
     (case_scan_v3 --strict, fleet_names_v2, no word of another program), every message box, every routine called, the
     helpers that are TankLab's word for word and dzUpper that is BenfordLab's bjUpper, and the history as Labby (2009)
     gives it (verify/round47/source_facts.json).
  A  arithmetic: dzUpper against SciPy's chi-square at 5 df; dzChi; the die (a fair die's faces alike, a loaded die's face
     1 time in q and the others alike); the four outcomes and their points; every text of the main page worked from the
     case's own counts; the rule of many dice (alpha 0 accuses none, alpha 1 nearly all, and at 0.05 about 5% of fair
     dice), and the claim "about alpha, whatever n is" by counting every outcome of a fair die for n = 6 to 12 and by
     SciPy for larger n.
  B  behaviour: every soft key in both states, the 1,000-roll limit, Next and the menu's put-away, Record with no case and
     with cases, Many with its form's Cancel and three refusals and Esc in the middle, the settings' menu and form with
     Cancel and the refusal, the seed (the same game twice), the menu with Esc and every item, the six help pages with Esc
     on each, DI_VALS and what the program returns.
  D  layout: as TankLab's verify script, over every screen above and the pages at their widest numbers.
  Z  the checked file: candidates/DiceLab_beta_ver01_checked.zip holds this source, Checked.

    python3 verify/verify_DiceLab_beta_ver01.py            (a few minutes)
    python3 verify/verify_DiceLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, random, warnings, zipfile, subprocess, glob, itertools, statistics
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
from scipy import stats as SS  # noqa: E402

PROG = os.path.join('candidates', 'DiceLab_beta_ver01.txt')
NAME = 'DiceLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round47', 'source_facts.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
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
    """an exact number's text as dzF writes it: rounded once to d decimals, a half away from zero, with commas; the
    minus sign that STRING writes"""
    q = Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fr) else Decimal(str(x))
    t = str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def pl(n, w): return '1 ' + w if n == 1 else fx(Fr(n), 0) + ' ' + w + 's'


def pts(e, n):
    v = 100 - 100 * abs(Fr(e) - n) / n
    return max(0, int((Decimal(v.numerator) / Decimal(v.denominator)).quantize(Decimal(1), rounding=ROUND_HALF_UP)))


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('dzInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of TankLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('DiceLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def alltext(pg): return [t.text for t in pg.texts]


OV.install()


def miss(n): return '1 miss' if n == 1 else fx(Fr(n), 0) + ' misses'


def dice(n): return '1 die' if n == 1 else fx(Fr(n), 0) + ' dice'


def sg(n): return ('+' + fx(Fr(n), 0)) if n > 0 else fx(Fr(n), 0)


def chi_ex(c):
    n = sum(c)
    return sum((Fr(o) - Fr(n, 6)) ** 2 / Fr(n, 6) for o in c)


def pv(p):
    return 'p-value below 0.001' if p < 0.001 else 'p-value ' + fx(Decimal(repr(float(p))), 3)


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names DiceLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// DICELAB - beta ver01' in SRC
      and '// beta ver01 (3 Dec 2026): first version.' in SRC and '"Shoot--lets do\n//   them all"' in SRC
      and 'verify_DiceLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, dzGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT DiceLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of DiceLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the two INPUTs is a number field, {name,[0]} (%s), each a local of its routine' % fnames,
      len(forms) == 2 and fnames == ['msN', 'msA', 'msR', 'seS'] and all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'DiceLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only DiceLab() and DI_VALS are EXPORTed; the other %d routines begin with dz, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and DiceLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['DI_VALS', 'DiceLab'] and all(n.startswith('dz') for n in heads if n != 'DiceLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'DiceLab')
theirs = {}
for p_ in sorted(glob.glob('programs/*.txt') + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', io.open(p_, encoding='utf-8', errors='ignore').read())):
        if w_.lower() in mine or w_.lower() in ('di_vals', 'dicelab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of DiceLab\'s %d routines, %d variables of the file, DI_VALS and DiceLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len(glob.glob('programs/*.txt') + others)), not theirs, theirs)
msgs = re.findall(r'dzMsg\((.*)\);', SRC)
check('S8 every message box but one is a refusal that says nothing was changed (%d of %d); the other says that no case has been decided yet; '
      'MSGBOX is called only in dzMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),
      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 1 and any('No case has been decided yet' in mm for mm in msgs)
      and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(dz[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('dz'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
tk = io.open(os.path.join('candidates', 'TankLab_beta_ver01.txt'), encoding='utf-8').read()
bj = io.open(os.path.join('candidates', 'BenfordLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'dz' + nm) is None or body(SRC, 'dz' + nm).replace('dz', 'kq') != body(tk, 'kq' + nm)]
up_same = body(SRC, 'dzUpper') is not None and body(SRC, 'dzUpper').replace('dz', 'bj') == body(bj, 'bjUpper')
check('S10 the helpers (dzCm the comma routine, dzF, dzPw, dzTW, dzPl, dzNice, the waits, the boxes and the pages) are TankLab\'s word for word '
      'but the prefix, and dzUpper, the chi-square tail, is BenfordLab\'s bjUpper', not diff_ and up_same, (diff_, up_same))
lb = FACTS['labby_2009']
hist_ok = all(s_ in SRC for s_ in ['In a letter to Francis Galton of 2 February 1894, the English', 'biologist Walter Weldon reported %s throws of %d dice,'
                                   % (commas(str(lb['throws'])), lb['dice']), 'counting a five or a six as a success.  In 1900 Karl Pearson',
                                   'chi-square test, and found a p-value of %s for fair' % lb['pearson_p'], '"%s" + CHAR(34)' % lb['pearson_odds'],
                                   'up too often, and Pearson thought that the dice\'s hollowed-', 'more throws of 12 dice and read them with a camera.',
                                   '(Labby, 2009, Chance 22(4)).', 'Labby, Z. (2009).  Weldon\'s dice, automated.  Chance 22(4),'])
check('S11 help page 5 tells Weldon\'s dice as Labby (2009) does (source_facts.json): the letter to Galton of 2 February 1894, %s throws of %d '
      'dice, a five or a six a success, Pearson\'s p of %s ("%s") in 1900, the hollowed-out pips, and Labby\'s machine'
      % (commas(str(lb['throws'])), lb['dice'], lb['pearson_p'], lb['pearson_odds']), hist_ok)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
bad = []
for x in [0, 0.01, 0.5, 1, 2.5, 5, 11.07, 15.086, 20, 40, 80, 150, 300, 700]:
    v = float(h.execute('dzUpper(5,%r)' % float(x)))
    ref = 1.0 if x <= 0 else SS.chi2.sf(x, 5)
    if abs(v - ref) > 1e-11 * max(1e-300, ref) + 1e-15: bad.append((x, v, ref))
v4 = float(h.execute('dzUpper(4,7.779)')); v6 = float(h.execute('dzUpper(6,10.645)'))
check('A1 dzUpper(5, x) is SciPy\'s chi-square upper tail at 5 df to 11 digits, from 0 to 700 (where it is 1E%d), and at 4 and 6 df too'
      % int(f'{SS.chi2.sf(700, 5):e}'.split('e')[1]), not bad and abs(v4 - SS.chi2.sf(7.779, 4)) < 1e-12 and abs(v6 - SS.chi2.sf(10.645, 6)) < 1e-12, bad[:3])
bad = []
rng = random.Random(3)
for _ in range(200):
    c = [rng.randint(0, 200) for _ in range(6)]
    if sum(c) == 0: continue
    v = float(h.execute('dzChi({%s},%d)' % (','.join(map(str, c)), sum(c))))
    if abs(Fr(v).limit_denominator(10 ** 9) - chi_ex(c)) > Fr(1, 10 ** 8): bad.append((c, v, float(chi_ex(c))))
check('A2 dzChi is the sum of (O - n/6)^2/(n/6) over the six faces, exactly, for 200 random sets of counts', not bad, bad[:2])
hd = fresh(seed=11)
fair = [int(hd.execute('dzRoll(0,3,4)')) for _ in range(3000)]
load = [int(hd.execute('dzRoll(1,5,4)')) for _ in range(4000)]
cf = [fair.count(i) for i in range(1, 7)]; cl = [load.count(i) for i in range(1, 7)]
pf = SS.chisquare(cf).pvalue
pl5 = SS.binomtest(cl[4], len(load), 0.25).pvalue
others_ = [cl[i] for i in (0, 1, 2, 3, 5)]
po = SS.chisquare(others_).pvalue
load3 = [int(hd.execute('dzRoll(1,1,3)')) for _ in range(3000)]
check('A3 the die: a fair die\'s faces come up alike (3,000 rolls, chi-square p = %.3f); a loaded die (face 5, 1 time in 4) gives its face %d '
      'times in 4,000 (binomial p = %.3f) and the other five alike (p = %.3f); with q = 3 and face 1, %d of 3,000; every roll is 1 to 6'
      % (pf, cl[4], pl5, po, load3.count(1)),
      pf > 0.001 and pl5 > 0.001 and po > 0.001 and abs(load3.count(1) / 3000 - 1 / 3) < 0.035 and set(fair) | set(load) <= set(range(1, 7)), (cf, cl))
bad = []
for ld in (0, 1):
    for v in (1, 2):
        hh = fresh()
        setg(hh, 'dzLd', float(ld)); setg(hh, 'dzN', 7.0); setg(hh, 'dzPts', -7.0)
        hh.execute('dzCall(%d)' % v)
        want = {(0, 1): ('dzFF', 43), (0, 2): ('dzFL', -57), (1, 1): ('dzLF', -57), (1, 2): ('dzLL', 43)}[(ld, v)]
        if G(hh, want[0]) != 1 or G(hh, 'dzPts') != want[1] or G(hh, 'dzSt') != 2 or G(hh, 'dzCs') != 1 or G(hh, 'dzRolls') != 7: bad.append((ld, v))
check('A4 a call closes the case and counts it once in the right one of the four outcomes; a right call adds 50 and a wrong one takes 50 '
      '(after 7 rolls: 43 or -57)', not bad, bad)


def main_texts(h):
    """the main page's text, as the program should write it from the case's own numbers"""
    c = [int(v) for v in G(h, 'dzC')]; n = int(G(h, 'dzN')); st = int(G(h, 'dzSt'))
    out = []
    if n == 0: out.append('No rolls yet.  Tap Roll or Roll 10.')
    else:
        out.append('%s; dashed line: a fair die\'s count, n/6.' % pl(n, 'roll'))
        x = chi_ex(c)
        out.append('%s = %s with 5 df, %s' % (chr(967) + chr(178), fx(x, 2), pv(SS.chi2.sf(float(x), 5))))
    if st == 1 and 0 < n < 30: out.append('Under 30 rolls, the p-value is only a rough guide.')
    if st == 2:
        ld, face, q, v = int(G(h, 'dzLd')), int(G(h, 'dzFace')), int(G(h, 'dzQ')), int(G(h, 'dzV'))
        out.append('The die was fair.' if ld == 0 else 'The die was loaded: its %d comes up 1 time in %d, on average.' % (face, q))
        s_ = 'You said loaded: ' if v == 2 else 'You said fair: '
        if (v == 2) == (ld == 1): s_ += 'right!  50 points, less %s.' % pl(n, 'roll')
        else: s_ += ('a false accusation, ' if v == 2 else 'a miss, ') + MINUS + '50 points.'
        out.append(s_)
    out.append('Points after %s: %s.' % (pl(int(G(h, 'dzCs')), 'case'), sg(int(G(h, 'dzPts')))))
    return out


bad, seen = [], 0
for sd in range(1, 41):
    hh = fresh(seed=sd)
    setg(hh, 'dzQ', float(3 + sd % 3)); hh.execute('dzNew()')
    for r in (0, 1, 7, 22, 30 + sd, 400):
        if r: hh.execute('dzRollN(%d)' % r)
        for st in ((1,) if r < 400 else (1, 2)):
            if st == 2: hh.execute('dzCall(%d)' % (1 + sd % 2))
            hh.pages.clear(); hh.execute('dzDraw()')
            tx = alltext(hh.pages[-1]); want = main_texts(hh); seen += 1
            if not all(w_ in tx for w_ in want): bad.append((sd, r, st, [w_ for w_ in want if w_ not in tx], tx[-6:]))
check('A5 every line of the main page is worked out right from the case\'s own counts, rolls, die and call (%d pages: 40 dice, from 0 to 1,060 '
      'rolls, open and decided; chi-square from exact fractions, the p-value from SciPy, the points)' % seen, not bad, bad[:2])
# the rule of many dice
hm = fresh(seed=5)
setg(hm, 'dzMR', 200.0); setg(hm, 'dzMK', 30.0); setg(hm, 'dzMa', 0.0); hm.execute('dzManyRun()')
a0 = (G(hm, 'dzMF'), G(hm, 'dzML'))
setg(hm, 'dzMa', 1.0); hm.execute('dzManyRun()')
a1 = (G(hm, 'dzMF'), G(hm, 'dzML'))
setg(hm, 'dzMa', 0.05); setg(hm, 'dzMR', 500.0); setg(hm, 'dzMK', 60.0); hm.execute('dzManyRun()')
a5 = (G(hm, 'dzMF'), G(hm, 'dzML'), G(hm, 'dzMP'))
lo, hi = SS.binom.ppf(0.0005, 500, 0.05), SS.binom.ppf(0.9995, 500, 0.05)
# the power at q = 4, n = 60, alpha = 0.05, by SciPy's noncentral chi-square (the usual approximation) and by a simulation in Python
nc = 60 * sum((p_ - Fr(1, 6)) ** 2 / Fr(1, 6) for p_ in [Fr(1, 4)] + [Fr(3, 20)] * 5)
pw = SS.ncx2.sf(SS.chi2.isf(0.05, 5), 5, float(nc))
check('A6 many dice: alpha 0 accuses no die %s; alpha 1 accuses every die whose chi-square is above 0 %s; at alpha 0.05, 500 fair dice of 60 '
      'rolls had %d accused (the 99.9%% range for 5%%: %d to %d), and 500 loaded dice (1 time in 4) had %d caught, where the noncentral chi-square '
      'gives a power of about %.2f' % (a0, a1, a5[0], lo, hi, a5[1], pw),
      a0 == (0, 0) and a1[0] >= 190 and a1[1] >= 195 and lo <= a5[0] <= hi and abs(a5[1] / 500 - pw) < 0.12 and a5[2] == 500, (a0, a1, a5, pw))


def exact_size(n, alpha):
    """the chance that a fair die's chi-square p-value is below alpha, over every outcome of n rolls"""
    from math import factorial
    tot = Fr(0)
    def parts(k, left):
        if k == 1: yield (left,); return
        for i in range(left + 1):
            for rest in parts(k - 1, left - i): yield (i,) + rest
    for c in parts(6, n):
        if SS.chi2.sf(float(chi_ex(c)), 5) < alpha:
            w = factorial(n)
            for o in c: w //= factorial(o)
            tot += Fr(w, 6 ** n)
    return float(tot)


sizes = {n: exact_size(n, 0.05) for n in (6, 9, 12)}
rs = random.Random(9)
for n in (30, 60, 300):
    k = 0
    for _ in range(4000):
        c = [0] * 6
        for _ in range(n): c[rs.randrange(6)] += 1
        if SS.chi2.sf(float(chi_ex(c)), 5) < 0.05: k += 1
    sizes[n] = k / 4000
check('A7 the claim "about alpha of the fair dice are accused, whatever n is" (help page 4 and the page of many dice): at alpha 0.05 the share '
      'of fair dice accused is %s (exactly, for 6, 9 and 12 rolls, by every outcome; by 4,000 simulated dice for 30, 60 and 300): within 0.03 to '
      '0.07 from 12 rolls on, and at 6 and 9 rolls, which the form allows, %.3f and %.3f' % ({k: round(v, 3) for k, v in sizes.items()}, sizes[6], sizes[9]),
      all(0.03 <= sizes[n] <= 0.07 for n in (12, 30, 60, 300)) and all(0.01 <= sizes[n] <= 0.08 for n in (6, 9)), sizes)

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run(lambda h: (h.tap(*K1), h.tap(*K2), h.tap(*K3)), seed=4)
dr = pages(h, 'dzDraw')
check('B1 the opening page, then case 1 with no rolls; Roll rolls once and Roll 10 ten times (11 rolls, 11 points paid); Fair closes the case',
      len(dr) >= 4 and 'No rolls yet.  Tap Roll or Roll 10.' in alltext(dr[0]) and '1 roll; dashed line: a fair die\'s count, n/6.' in alltext(dr[1])
      and '11 rolls; dashed line: a fair die\'s count, n/6.' in alltext(dr[2]) and int(G(h, 'dzCs')) == 1 and int(G(h, 'dzRolls')) == 11
      and any(t.startswith('You said fair: ') for t in alltext(dr[3])) and not err, (err, [alltext(p)[-4:] for p in dr[:4]]))
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K1), h.tap(*K1), h.tap(*K2), h.tap(*K4)), seed=4)
dr = pages(h, 'dzDraw')
check('B2 after a call the soft keys are Next, Record, Many, Help, Menu: Next opens case 2; the case number follows',
      any('DiceLab: case 2' in alltext(p) for p in dr) and int(G(h, 'dzCs')) == 2 and not err, [alltext(p)[0] for p in dr])
def eleven(h):
    for _ in range(11):
        h.press('Enter'); h.choose(1)


h, res, err = run(eleven, seed=4)
notes = [t for p in pages(h, 'dzDraw') for t in alltext(p) if t.startswith('1,000 rolls is the most')]
check('B3 the menu\'s Roll 100 times rolls 100 at a time, and the 1,001st roll is refused with a note (%d rolls)' % int(G(h, 'dzN')),
      int(G(h, 'dzN')) == 1000 and notes == ['1,000 rolls is the most for one die: time to decide.'], (G(h, 'dzN'), notes))
h, res, err = run(lambda h: (h.tap(*K1), h.press('Enter'), h.choose(2)), seed=4)
check('B4 the menu\'s Next die on an open case puts it away, not decided and not scored, with a note',
      any('That die was put away, not decided and not scored.' in alltext(p) for p in pages(h, 'dzDraw')) and int(G(h, 'dzCs')) == 0)
h, res, err = run(lambda h: (h.press('Enter'), h.choose(3)), seed=4)
check('B5 Record before any case is decided: one box that says so', [m_.text for m_ in h.msgboxes] ==
      ['No case has been decided yet: tap Fair or Loaded on the main page to decide the first one.'] and not err)


def cases(h):
    for i in range(6):
        h.tap(*K2); h.tap(*(K3 if i % 2 else K4)); h.tap(*K1)
    h.press('Enter'); h.choose(3); h.press('Enter')


h, res, err = run(cases, seed=8)
rp = [p for p in h.pages if p.func == 'dzPgEnd' and 'DiceLab: your record' in alltext(p)]
ff, fl, lf, ll = (int(G(h, n_)) for n_ in ('dzFF', 'dzFL', 'dzLF', 'dzLL'))
share = lambda k, n: 'none yet' if n == 0 else '%s of %s (%s%%)' % (fx(Fr(k), 0), fx(Fr(n), 0), fx(Fr(100 * k, n), 1))
want = [fx(Fr(ff), 0), fx(Fr(fl), 0), share(fl, ff + fl), share(lf, lf + ll), 'Rolls before a call, on average: ' + fx(Fr(60, 6), 1)]
check('B6 after 6 cases of 10 rolls the record shows the four outcomes (%d, %d, %d, %d), the false accusations and misses as shares, and the '
      'average rolls (10.0)' % (ff, fl, lf, ll), len(rp) == 1 and ff + fl + lf + ll == 6 and all(w_ in alltext(rp[0]) for w_ in want),
      (alltext(rp[0]) if rp else None, want))
h, res, err = run(lambda h: (h.tap(*K3), h.tap(*K4), h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([5, None, None]), h.tap(*K2),
                             h.answer([None, 0.5, None]), h.tap(*K2), h.answer([None, None, 501]), h.tap(*K2), h.answer([12, 0.01, 20]),
                             h.press('Enter'), h.tap(*K5), h.press('Esc'), h.press('Esc')), seed=4)
mp = pages(h, 'dzManyDraw'); mb = [m_.text for m_ in h.msgboxes]
check('B7 Many (after a call) plays 200 dice of each kind; Set\'s Cancel and three refusals change nothing; Set with 12 rolls, alpha 0.01 and 20 '
      'dice plays them; Enter plays again; Help and Esc come back; Esc goes back (%d pages)' % len(mp),
      len(mb) == 3 and all('nothing was changed' in x for x in mb) and 'Many dice: n = 60 rolls, %s = 0.050' % chr(945) in alltext(mp[0])
      and any('Many dice: n = 12 rolls, %s = 0.010' % chr(945) in alltext(p) for p in mp) and int(G(h, 'dzMR')) == 20 and len(mp) >= 5 and not err,
      (mb, [alltext(p)[:1] for p in mp]))


def stopper(h):
    h.tap(*K3); h.tap(*K4)
    h.press('Esc', anytime=True)


h, res, err = run(stopper, seed=4)
mp = pages(h, 'dzManyDraw')
check('B8 Esc in the middle of many dice stops them after 20 or more, and the page says how many of how many were played',
      bool(mp) and 20 <= int(G(h, 'dzMP')) < 200 and any('(stopped).' in t for t in alltext(mp[0])), [alltext(p)[:3] for p in mp])
h, res, err = run(lambda h: (h.press('Enter'), h.choose(5), h.choose(0), h.press('Enter'), h.choose(5), h.choose(1), h.answer(CANCEL),
                             h.press('Enter'), h.choose(5), h.choose(3), h.answer([0.5]), h.press('Enter'), h.choose(5), h.choose(3), h.answer([None])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B9 Settings: Cancel on its menu and on its form change nothing; a seed of 0.5 is refused; a heavy load (1 time in 3) starts a new game '
      'with a note', mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] and int(G(h, 'dzQ')) == 3 and
      any('A new game with the new settings.' in alltext(p) for p in pages(h, 'dzDraw')), (mb, G(h, 'dzQ')))


def seeded(h):
    h.press('Enter'); h.choose(5); h.choose(2); h.answer([42])
    for _ in range(3): h.tap(*K2); h.tap(*K3); h.tap(*K1)


h1, r1, e1 = run(seeded, seed=1); h2, r2, e2 = run(seeded, seed=2)
caps = lambda h: [tuple(t for t in alltext(p) if t != 'A new game with the new settings.') for p in pages(h, 'dzDraw')[1:]]
check('B10 the same seed (42) gives the same dice on two runs whose own seeds differ (%d pages alike)' % len(caps(h1)),
      caps(h1) == caps(h2) and len(caps(h1)) >= 9, (caps(h1)[:2], caps(h2)[:2]))
h, res, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(7), h.press('Esc'), h.press('Enter'), h.choose(6),
                             h.press('Enter'), h.choose(4), h.press('Esc'), h.press('Enter'), h.choose(8)), seed=4)
check('B11 the menu: Esc closes it; Help (7) and Esc; Start a new game (6) with its note; Many dice at once (4) from an open case; Quit (8) '
      'ends the program with its line', any('A new game: no cases and no points yet.' in alltext(p) for p in pages(h, 'dzDraw'))
      and bool(pages(h, 'dzManyDraw')) and res is not None and res.startswith('DiceLab: 0 cases; points 0;') and not err, (res, err))
okh, hp_titles = True, []
for stop in range(1, 7):
    h, res, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 6 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'dzPgEnd' for t in alltext(p) if t.startswith('DiceLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'dzDraw')) >= 2
    hp_titles = t_
check('B12 the six help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 6)


def two(h):
    h.tap(*K2); h.tap(*K4); h.tap(*K1); h.tap(*K2); h.tap(*K3)


h, res, err = run(two, seed=6)
tv = [float(x) for x in G(h, 'DI_VALS')]
ff, fl, lf, ll = (int(G(h, n_)) for n_ in ('dzFF', 'dzFL', 'dzLF', 'dzLL'))
pts_ = int(G(h, 'dzPts'))
check('B13 DI_VALS holds the cases, the points and the four outcomes (%s); the program returns "DiceLab: 2 cases; points ...; false '
      'accusations ...; misses ...; see DI_VALS"' % tv, tv == [2, pts_, ff, fl, lf, ll] and res == 'DiceLab: 2 cases; points %s; false accusations %d; misses %d; see DI_VALS'
      % (fx(Fr(pts_), 0), fl, lf), (tv, res))
# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
setg(hw, 'dzC', [1000.0, 0.0, 0.0, 0.0, 0.0, 0.0]); setg(hw, 'dzN', 1000.0); setg(hw, 'dzCs', 99999.0); setg(hw, 'dzPts', -9999999.0)
setg(hw, 'dzLast', 1.0); hw.execute('dzDraw()')
setg(hw, 'dzSt', 2.0); setg(hw, 'dzLd', 1.0); setg(hw, 'dzFace', 6.0); setg(hw, 'dzQ', 3.0); setg(hw, 'dzV', 2.0); hw.execute('dzDraw()')
setg(hw, 'dzV', 1.0); setg(hw, 'dzPts', 9999999.0); hw.execute('dzDraw()')
setg(hw, 'dzLd', 0.0); setg(hw, 'dzV', 2.0); setg(hw, 'dzC', [167.0, 167.0, 166.0, 167.0, 166.0, 167.0]); hw.execute('dzDraw()')
setg(hw, 'dzFF', 99999.0); setg(hw, 'dzFL', 99999.0); setg(hw, 'dzLF', 99999.0); setg(hw, 'dzLL', 99999.0); setg(hw, 'dzRolls', 99999000.0)
hw.press('Enter'); hw.execute('dzRecord()')
setg(hw, 'dzMK', 300.0); setg(hw, 'dzMa', 0.001); setg(hw, 'dzMR', 500.0); setg(hw, 'dzMP', 499.0); setg(hw, 'dzMF', 499.0); setg(hw, 'dzML', 499.0)
hw.execute('dzManyDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B14 the pages at their widest numbers were drawn (1,000 rolls of one face, 99,999 cases, points of 9,999,999 either way, a record of '
      '99,999 in each outcome, many dice at 300 rolls, alpha 0.001 and 499 of 500): %d texts' % len(wide_txt),
      any('99,999 of 199,998 (50.0%)' in t for t in wide_txt) and any(t.startswith('Points after 99,999 cases: ' + MINUS + '9,999,999.') for t in wide_txt), wide_txt[-8:])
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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['DiceLab', 'How heavily is a die loaded?'], (_cut, titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program and the widest pages) is no wider than its width argument '
      'and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph was measured; every width is whole and 0 or more'
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 150, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item longer than 30 characters, eight items; the forms\' labels (%s) within 14 characters and their help lines (the '
      'longest %d) within 47; their titles %s within 31' % (labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) == 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 2, (longi, labs, helps, ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"')
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source '
      '(none has a number), the most lines %d; and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('dz' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['DiceLab: %s; points %s; false accusations %s; misses %s; see DI_VALS' % (pl(c_, 'case'), fx(Fr(p_), 0), fx(Fr(f_), 0), fx(Fr(m_), 0))
         for c_ in (0, 1, 2, 99999) for p_ in (-104998950, -1, 0, 1, 4999950) for f_ in (0, 1, 99999) for m_ in (0, 1, 99999)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what DiceLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns of '
      'the runs and %d built at their widest (99,999 cases, whose points run from -104,998,950 (1,050 lost a case) to 4,999,950; the most lines %d)' % (len(RETS), len(sweep),
                                                                                                                   len(returned_lines(NAME, longest))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Roll', 'Roll 10', 'Fair', 'Loaded', 'Help', 'Menu', 'Next', 'Record', 'Many', 'Again', 'Set', 'Back']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_),
      labels_)
st = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st.stdout.strip().split('\n')[-1][:120], st.returncode == 0 and 'against the rules: 0' in st.stdout, st.stdout[-400:])
years = {'1894', '1900', '2009', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('candidates', 'DiceLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('DiceLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 candidates/DiceLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
