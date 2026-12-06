#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_CorrLab_beta_ver01.py -- checks CorrLab beta ver01 (5 Dec 2026, round 52), a candidate: a game of guessing the correlation.  A plot
shows n points; the student sets a guess of r on a slider; the plot then shows its r (the Pearson correlation coefficient of its points) and
its line of best fit.  A record with a chart of the guesses against the r's, and a page of many plots that charts the r of every sample
beside the limits that Fisher's z gives.

Roger, 3 Dec 2026, 07:40, of six games that show principles of statistics: "Shoot--lets do them all"; 5 Dec 2026, 17:47: "please go ahead
with the correlation game".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, ASCII code, LOCAL lines, the forms' number fields, the names, every message box,
     every routine called, the helpers that are FishLab's word for word, and the history as the four sources give it (verify/round52/source_facts.json).
  A  arithmetic: gqCorr against NumPy and SciPy; the normal numbers and the samples against an exact replica that draws the same random
     numbers, and against the normal distribution; new plots against the replica; the points; the slider; sixty plots through the routines
     with every page and the record worked out; the plot and its line as drawn; the numbers of the help pages; many plots against a NumPy
     simulation; and the header's claim about Fisher's limits for every setting.
  B  behaviour: every soft key, key and tap in each state, the slider by tap and by drag, the put-away, Record with no plot and with plots,
     Many with Cancel, refusals and Esc in the middle, the settings with Cancel and refusals, the seed, the menu, the six help pages, CR_VALS
     and the returned line.
  D  layout: as FishLab's verify script.
  Z  the checked file: candidates/CorrLab_beta_ver01_checked.zip holds this source, Checked.

    python3 verify/verify_CorrLab_beta_ver01.py            (a few minutes)
    python3 verify/verify_CorrLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, random, warnings, zipfile, subprocess, glob, itertools, collections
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
import numpy as np  # noqa: E402

PROG = os.path.join('candidates', 'CorrLab_beta_ver01.txt')
NAME = 'CorrLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round52', 'source_facts.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
LA, LB = (150, 55), (150, 115)          # a tap on list A and on list B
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
def L(h, name): return [int(x) for x in G(h, name)]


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
    """an exact number's text as gqF writes it: rounded once to d decimals, a half away from zero, with commas; the
    minus sign that STRING writes"""
    q = Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fr) else Decimal(str(x))
    t = str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def pl(n, w): return '1 ' + w if n == 1 else fx(Fr(n), 0) + ' ' + w + 's'
def share(k, n): return 'none yet' if n == 0 else '%s of %s (%s%%)' % (fx(Fr(k), 0), fx(Fr(n), 0), fx(Fr(100 * k, n), 1))


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('gqInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of CorrLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('CorrLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def alltext(pg): return [t.text for t in pg.texts]




from math import comb




OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names CorrLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// CORRLAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version.' in SRC and '"Shoot--lets do\n//   them all"' in SRC and '"please go ahead\n//   with the correlation game"' in SRC
      and 'verify_CorrLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, gqGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT CorrLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of CorrLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the two INPUTs is a number field, {name,[0]} (%s), each a local of its routine' % fnames,
      len(forms) == 2 and fnames == ['msR', 'msN', 'msP', 'seN', 'seS'] and all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'CorrLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only CorrLab() and CR_VALS are EXPORTed; the other %d routines begin with gq, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and CorrLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['CR_VALS', 'CorrLab'] and all(n.startswith('gq') for n in heads if n != 'CorrLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'CorrLab')
theirs = {}
for p_ in sorted(glob.glob('programs/*.txt') + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', io.open(p_, encoding='utf-8', errors='ignore').read())):
        if w_.lower() in mine or w_.lower() in ('cr_vals', 'corrlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of CorrLab\'s %d routines, %d variables of the file, CR_VALS and CorrLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len(glob.glob('programs/*.txt') + others)), not theirs, theirs)
msgs = re.findall(r'gqMsg\((.*)\);', SRC)
check('S8 every message box but one is a refusal that says nothing was changed (%d of %d); the other says that no plot has been guessed yet; '
      'MSGBOX is called only in gqMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),
      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 1 == 5 and any('No plot has been guessed yet' in mm for mm in msgs)
      and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(gq[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('gq'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = io.open(os.path.join('candidates', 'FishLab_beta_ver02.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'gq' + nm) is None or body(SRC, 'gq' + nm).replace('gq', 'fj') != body(flsrc, 'fj' + nm)]
check('S10 the helpers (gqCm the comma routine, gqF, gqPw, gqTW, gqPl, gqNice, gqShare, the waits, the boxes and the pages) are FishLab\'s word '
      'for word but the prefix', not diff_, diff_)
ga, cl, fi, wa = FACTS['galton_1888'], FACTS['cleveland_1982'], FACTS['fisher_1921'], FACTS['wagih_2016']
hist = ['Francis Galton\'s paper " + CHAR(34) + "Co-relations and their Measurement,', 'chiefly from Anthropometric Data" + CHAR(34) + " reached the Royal Society',
        'of London on 5 December 1888.  He had measured adult men', 'at his laboratory at South Kensington.  For a man\'s height',
        'and his cubit (the forearm and hand) Galton found r = 0.8.', 'Galton wrote that his results had interest for Bertillon\'s',
        'Omar Wagih made the web game Guess the Correlation in', '2016 at the European Bioinformatics Institute, to study',
        'The eye can be fooled too.  Cleveland, Diaconis, and McGill', '(1982) found that people judge the same points to be more',
        'Galton, F. (1888). Proc. Royal Society of London, 45, 135-145.', 'Cleveland, W. S., Diaconis, P., & McGill, R. (1982). Science,', '216(4550), 1138-1141.',
        'Fisher, R. A. (1921). Metron, 1, 3-32.', 'Wagih, O. (2016). Guess the Correlation (a web game).']
check('S11 help pages 3, 5 and 6 tell the history as the four sources do (source_facts.json): Galton\'s paper, its title, received 5 December 1888, '
      'adult males at South Kensington, r = 0.8 for stature and cubit, Bertillon\'s system; Cleveland, Diaconis and McGill, 1982, Science 216(4550), '
      '1138-1141, the smaller point cloud; Fisher, 1921, Metron 1, 3-32; Wagih, 2016, the European Bioinformatics Institute; and the header says '
      'which sources were read and which were not',
      all(s_ in SRC for s_ in hist) and 'Received December 5, 1888' in ga['received'] and 'South Kensington' in ga['data'] and 'adult males' in ga['data']
      and 'r = 0.8 for stature and cubit' in ga['stature_cubit'] and 'Bertillon' in ga['bertillon'] and '45, 135-145' in ga['citation']
      and 'tip of the middle finger' in ga['measures'] and '216(4550), 1138-1141' in cl['citation'] and 'smaller in the frame' in cl['finding']
      and 'Metron, 1, 3-32' in fi['citation'] and 'not read' in fi['read_from'] and '2016' in wa['maker'] and 'European Bioinformatics Institute' in wa['maker']
      and 'the paper was not read' in SRC and 'the abstract was read' in SRC and "the game's\n//   own page was not reached" in SRC,
      [s_ for s_ in hist if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random


def rnd0(x):
    """ROUND(x, 0): a half goes away from zero"""
    return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)


def pair(rng):
    while True:
        u = 2 * rng.random() - 1; v = 2 * rng.random() - 1; s = u * u + v * v
        if s < 1 and s > 0: break
    f = (0 - 2 * math.log(s) / s) ** 0.5
    return u * f, v * f


def sample(rng, rho, n):
    q = (1 - rho * rho) ** 0.5; xs, ys = [], []
    for i in range(n):
        a, b = pair(rng); xs.append(a); ys.append(rho * a + q * b)
    return xs, ys


def corr(xs, ys):
    n = len(xs); mx = my = 0.0
    for i in range(n): mx += xs[i]; my += ys[i]
    mx /= n; my /= n; xx = yy = xy = 0.0
    for i in range(n):
        dx = xs[i] - mx; dy = ys[i] - my; xx += dx * dx; yy += dy * dy; xy += dx * dy
    r, b1, b0 = 0.0, 0.0, my
    if xx > 0 and yy > 0: r = xy / (xx * yy) ** 0.5; b1 = xy / xx; b0 = my - b1 * mx
    return max(-1.0, min(1.0, r)), b1, b0


def newplot(rng, lo, n):
    rho = rng.randint(0, 95) / 100 if lo == 0 else (rng.randint(0, 190) - 95) / 100
    xs, ys = sample(rng, rho, n); r, b1, b0 = corr(xs, ys); flip = 0
    if lo == 0 and r < 0:
        ys = [0 - y for y in ys]; r, b1, b0 = corr(xs, ys); flip = 1
    m = max(max(abs(x), abs(y)) for x, y in zip(xs, ys))
    return dict(rho=rho, xs=xs, ys=ys, r=r, b1=b1, b0=b0, rh=rnd0(100 * r), sc=19 if m * 19 <= 60 else 60 / m, flip=flip)


def FL(h, name): return [float(x) for x in G(h, name)]
def close(a, b, tol=1e-12): return len(a) == len(b) and all(abs(x - y) <= tol * max(1.0, abs(y)) for x, y in zip(a, b))


h = fresh(seed=1)
gen = np.random.default_rng(5); worst_r = worst_b = 0.0
for trial in range(300):
    n = int(gen.integers(5, 101))
    x = gen.standard_normal(n) * 10.0 ** int(gen.integers(-2, 3)) + (1e6 if trial % 3 == 0 else 0.0)
    y = gen.standard_normal(n) * 10.0 ** int(gen.integers(-2, 3)) + float(gen.uniform(-3, 3)) * (x - x.mean()) + (5e5 if trial % 5 == 0 else 0.0)
    setg(h, 'gqSX', [float(v) for v in x]); setg(h, 'gqSY', [float(v) for v in y]); h.execute('gqCorr()')
    lr = SS.linregress(x - x.mean(), y)
    worst_r = max(worst_r, abs(float(G(h, 'gqCR')) - float(np.corrcoef(x, y)[0, 1])))
    worst_b = max(worst_b, abs(float(G(h, 'gqCB1')) - lr.slope) / max(1e-12, abs(lr.slope)),
                  abs(float(G(h, 'gqCB0')) - (lr.intercept - lr.slope * x.mean())) / max(1.0, abs(lr.intercept - lr.slope * x.mean())))
setg(h, 'gqSX', [2.0] * 6); setg(h, 'gqSY', [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]); h.execute('gqCorr()')
flat1 = (float(G(h, 'gqCR')), float(G(h, 'gqCB1')), float(G(h, 'gqCB0')))
setg(h, 'gqSY', [2.0] * 6); setg(h, 'gqSX', [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]); h.execute('gqCorr()')
flat2 = (float(G(h, 'gqCR')), float(G(h, 'gqCB1')), float(G(h, 'gqCB0')))
setg(h, 'gqSX', [1.0, 2.0, 3.0, 4.0]); setg(h, 'gqSY', [3.0, 5.0, 7.0, 9.0]); h.execute('gqCorr()')
line1 = (float(G(h, 'gqCR')), float(G(h, 'gqCB1')), float(G(h, 'gqCB0')))
setg(h, 'gqSY', [9.0, 7.0, 5.0, 3.0]); h.execute('gqCorr()')
line2 = (float(G(h, 'gqCR')), float(G(h, 'gqCB1')), float(G(h, 'gqCB0')))
check('A1 gqCorr gives the Pearson r, the slope and the intercept of 300 samples of 5 to 100 points, a third of them a million away from 0 '
      '(against NumPy\'s corrcoef and SciPy\'s linregress: the largest difference in r %.1e, in the line %.1e); x all alike or y all alike gives '
      'r = 0 and a level line; y = 2x + 1 gives r = 1, slope 2, intercept 1; and the same points downhill give r = -1' % (worst_r, worst_b),
      worst_r < 1e-9 and worst_b < 1e-6 and flat1 == (0.0, 0.0, 3.5) and flat2 == (0.0, 0.0, 2.0) and close(line1, (1.0, 2.0, 1.0))
      and close(line2, (-1.0, -2.0, 11.0)), (worst_r, worst_b, flat1, flat2, line1, line2))

h = fresh(seed=11)
rep = _random.Random(); rep.setstate(h.rng.getstate())
okp = True
for rho_, n_ in ((0.6, 30), (-0.95, 100), (0.0, 10), (0.95, 5)):
    h.execute('gqSample(%s, %d)' % (rho_, n_)); xs_, ys_ = sample(rep, rho_, n_)
    okp = okp and close(FL(h, 'gqSX'), xs_) and close(FL(h, 'gqSY'), ys_)
allx, ally = [], []
for i in range(200):
    h.execute('gqSample(0, 100)'); allx += FL(h, 'gqSX'); ally += FL(h, 'gqSY')
ksx, ksy = SS.kstest(allx, 'norm').pvalue, SS.kstest(ally, 'norm').pvalue
r0 = float(np.corrcoef(allx, ally)[0, 1])
negx, negy = [], []
for i in range(100):
    h.execute('gqSample(-0.8, 100)'); negx += FL(h, 'gqSX'); negy += FL(h, 'gqSY')
r8 = float(np.corrcoef(negx, negy)[0, 1])
check('A2 gqPair and gqSample draw the numbers of an exact replica that uses the same random numbers (4 samples, to 12 digits); 20,000 points '
      'from a population with r = 0 are normal in x and in y (Kolmogorov-Smirnov p = %.3f and %.3f; means %.3f and %.3f; standard deviations %.3f '
      'and %.3f) with r = %.4f; and 10,000 points from a population with r = -0.8 have r = %.4f'
      % (ksx, ksy, np.mean(allx), np.mean(ally), np.std(allx), np.std(ally), r0, r8),
      okp and ksx > 0.001 and ksy > 0.001 and abs(np.mean(allx)) < 0.03 and abs(np.mean(ally)) < 0.03 and abs(np.std(allx) - 1) < 0.03
      and abs(np.std(ally) - 1) < 0.03 and abs(r0) < 0.03 and abs(r8 + 0.8) < 0.02, (okp, ksx, ksy, r0, r8))

okn, flips, shrunk, rhs, bad_n = True, 0, 0, [], []
for lo_, n_, seed_ in ((-100, 30, 21), (0, 10, 22), (-100, 100, 23), (0, 100, 24), (-100, 10, 25)):
    h = fresh(seed=seed_); setg(h, 'gqLo', float(lo_)); setg(h, 'gqPN', float(n_))
    rep = _random.Random(); rep.setstate(h.rng.getstate())
    for i in range(120):
        h.execute('gqNew()'); w = newplot(rep, lo_, n_)
        ok1 = (close(FL(h, 'gqPX'), w['xs']) and close(FL(h, 'gqPY'), w['ys']) and int(G(h, 'gqRh')) == w['rh'] and abs(float(G(h, 'gqSc')) - w['sc']) < 1e-9
               and abs(float(G(h, 'gqB1')) - w['b1']) < 1e-9 and abs(float(G(h, 'gqB0')) - w['b0']) < 1e-9 and int(G(h, 'gqGs')) == 0 and int(G(h, 'gqSt')) == 1
               and all(abs(w['sc'] * v) <= 60.0000001 for v in w['xs'] + w['ys']) and (lo_ < 0 or w['rh'] >= 0)
               and w['rh'] == rnd0(100 * float(np.corrcoef(w['xs'], w['ys'])[0, 1])))
        if not ok1: bad_n.append((lo_, n_, i))
        okn = okn and ok1; flips += w['flip']; shrunk += w['sc'] < 19; rhs.append(w['rh'])
check('A3 a new plot is the replica\'s, for 600 plots (r from -1 to 1 and from 0 to 1 only; 10, 30 and 100 points): the same points, the r in '
      'hundredths that NumPy gives, the line of best fit, the scale (19 pixels for 1, or fewer so that no point is farther than 60 pixels from the '
      'middle: %d plots were drawn smaller), the guess at 0; with r from 0 to 1 only no plot has an r below 0 (%d samples came out downhill and were '
      'turned over); the r\'s ran from %s to %s' % (shrunk, flips, fx(Fr(min(rhs), 100), 2), fx(Fr(max(rhs), 100), 2)),
      okn and flips >= 3 and shrunk >= 20 and min(rhs) < -80 and max(rhs) > 80, bad_n[:5])

h = fresh(seed=1); badp = []
for r_ in range(-100, 101, 9):
    setg(h, 'gqRh', float(r_))
    for g_ in range(-100, 101, 3):
        if int(h.execute('gqPts(%d)' % g_)) != max(0, 100 - 2 * abs(g_ - r_)): badp.append((r_, g_))
setg(h, 'gqRh', 40.0)
check('A4 the points are 100 less 2 for each 0.01 that the guess is off, never below 0 (%d pairs of an r and a guess): a guess that is exactly right '
      'earns 100, one that is 0.01 off earns 98, one that is 0.50 off earns 0, and so does one that is 0.60 off, as help page 1 says'
      % (len(range(-100, 101, 9)) * len(range(-100, 101, 3))),
      not badp and [int(h.execute('gqPts(%d)' % g_)) for g_ in (40, 41, 39, 90, -10, 100)] == [100, 98, 98, 0, 0, 0]
      and '100 points, less 2 points for each 0.01 that your guess is' in SRC and 'off, and never fewer than 0 points.' in SRC, badp[:5])

bads = []
for lo_ in (-100, 0):
    setg(h, 'gqLo', float(lo_))
    for g_ in range(lo_, 101):
        x_ = int(h.execute('gqSlX(%d)' % g_)); h.execute('gqSetG(%d)' % x_)
        if abs(int(G(h, 'gqGs')) - g_) > (0 if lo_ == 0 else 1) or not 152 <= x_ <= 302: bads.append((lo_, g_, x_))
    for x_ in range(0, 320):
        h.execute('gqSetG(%d)' % x_)
        want = max(lo_, min(100, rnd0((x_ - 152) / 1.5) if lo_ == 0 else rnd0((x_ - 227) / 0.75)))
        if int(G(h, 'gqGs')) != want: bads.append((lo_, 'x', x_, int(G(h, 'gqGs')), want))
ends = []
for lo_ in (-100, 0):
    setg(h, 'gqLo', float(lo_))
    for x_ in (152, 227, 302):
        h.execute('gqSetG(%d)' % x_); ends.append(int(G(h, 'gqGs')))
setg(h, 'gqLo', -100.0)
check('A5 the slider: every guess has a pixel from x = 152 to 302; with r from 0 to 1 a finger on that pixel gives the guess back (101 guesses on 151 '
      'pixels), and with r from -1 to 1 it gives the guess or its neighbour 0.01 away (201 guesses on 151 pixels; the + and - keys do the last 0.01); a finger at any x from 0 to 319 gives a guess inside the range; the ends and the middle give %s' % ends,
      not bads and ends == [-100, 0, 100, 0, 50, 100], bads[:5])

# ---- sixty plots through the routines, each page read and worked out ----
def play(lo_, nplots, seed_, draw=True):
    h = fresh(seed=seed_); setg(h, 'gqLo', float(lo_)); h.execute('gqGame()')
    pick = _random.Random(seed_ + 1000); rec = dict(rd=0, yp=0, ms=0, w5=0, w10=0, pairs=[]); bad = []
    for i in range(nplots):
        if i: h.execute('gqNew()')
        rh = int(G(h, 'gqRh'))
        g = rh if i % 7 == 3 else (max(lo_, min(100, rh + pick.randint(-12, 12))) if i % 2 else pick.randint(lo_, 100))
        setg(h, 'gqGs', float(g)); again = int(h.execute('gqOK()')); twice = int(h.execute('gqOK()'))
        e = abs(g - rh); rec['rd'] += 1; rec['yp'] += max(0, 100 - 2 * e); rec['ms'] += e; rec['w5'] += e <= 5; rec['w10'] += e <= 10; rec['pairs'].append((rh, g))
        if (again, twice) != (1, 0): bad.append((i, 'gqOK', again, twice))
        if draw:
            h.execute('gqDraw()'); t = alltext(h.pages[-1])
            want = ['CorrLab: plot %s' % fx(Fr(rec['rd']), 0), 'How closely do the 30 points follow a straight line?', 'Your guess of r:', fx(Fr(g, 100), 2),
                    "The plot's r = " + fx(Fr(rh, 100), 2),
                    'Your guess was exactly right.' if e == 0 else 'Your guess missed by %s.' % fx(Fr(e, 100), 2),
                    'Points: %d of 100' % max(0, 100 - 2 * e), 'The magenta line is the line of best fit (least squares).',
                    'r squared = %s: the line accounts for %s%% of the' % (fx(Fr(rh * rh, 10000), 2), fx(Fr(rh * rh, 100), 0)),
                    'spread in y.  Zoom draws the same points smaller.',
                    'After %s: %s points, and an average miss of %s.' % (pl(rec['rd'], 'plot'), fx(Fr(rec['yp']), 0), fx(Fr(rec['ms'], 100 * rec['rd']), 2))]
            miss = [w_ for w_ in want if w_ not in t]
            if miss: bad.append((i, miss[:2], t[-3:]))
    got = [int(G(h, n_)) for n_ in ('gqRd', 'gqYP', 'gqMS', 'gqW5', 'gqW10')]
    if got != [rec[k] for k in ('rd', 'yp', 'ms', 'w5', 'w10')]: bad.append(('record', got))
    return h, rec, bad


def record_page(h):
    h.press('Enter'); h.execute('gqRecord()')
    return [p for p in h.pages if p.func == 'gqPgEnd' and 'CorrLab: your record' in alltext(p)][-1]


def dots(pg, color=15560.0):
    return sorted((int(s.args[0]) + 1, int(s.args[1]) + 1) for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == color and s.args[5] == color
                  and s.args[2] - s.args[0] == 2 and s.args[3] - s.args[1] == 2)


BLUE, GRN_, MAG_, RED_ = 15560.0, 35900.0, 13107400.0, 16711680.0
h, rec, bad6 = play(-100, 60, 31)
pg = record_page(h); t = alltext(pg)
want_r = ['Plots guessed: 60', '%s, %s a plot' % (fx(Fr(rec['yp']), 0), fx(Fr(rec['yp'], 60), 1)), fx(Fr(rec['ms'], 6000), 2), share(rec['w5'], 60), share(rec['w10'], 60),
          MINUS + '1', '1', 'Each dot is one plot.']
chp = lambda v: rnd0((v + 100) / 2)
want_d = sorted((30 + chp(r_), 204 - chp(g_)) for r_, g_ in rec['pairs'])
check('A6 sixty plots with r from -1 to 1: after every guess the page shows the plot\'s number, the guess, the plot\'s r, the miss (or "exactly '
      'right", %d times), the points, r squared and its percent, and the points and the average miss so far, each worked out here; a second OK on a '
      'finished plot does nothing; the record (%d points, a sum of misses of %s, %d and %d guesses within 0.05 and 0.10) is the one worked out here, '
      'and its chart has one dot for each plot at the pixel of its r and its guess'
      % (sum(1 for r_, g_ in rec['pairs'] if r_ == g_), rec['yp'], fx(Fr(rec['ms'], 100), 2), rec['w5'], rec['w10']),
      not bad6 and all(w_ in t for w_ in want_r) and dots(pg) == want_d and '(The chart: the last 200 plots.)' not in t, (bad6[:3], [w_ for w_ in want_r if w_ not in t]))
h, rec0, bad0 = play(0, 30, 32)
pg0 = record_page(h); t0 = alltext(pg0)
h, rec2, bad2 = play(-100, 205, 33, draw=False)
pg2 = record_page(h); t2 = alltext(pg2)
last200 = {}
for i, (r_, g_) in enumerate(rec2['pairs']): last200[i % 200] = (r_, g_)
check('A7 thirty plots with r from 0 to 1 only: the same checks hold, the chart\'s axes run from 0 to 1 and a dot stands 1 pixel for 0.01; after 205 '
      'plots the chart keeps the last 200 and says so',
      not bad0 and dots(pg0) == sorted((30 + r_, 204 - g_) for r_, g_ in rec0['pairs']) and '0' in t0 and MINUS + '1' not in t0
      and not bad2 and '(The chart: the last 200 plots.)' in t2 and 'Plots guessed: 205' in t2
      and dots(pg2) == sorted((30 + chp(r_), 204 - chp(g_)) for r_, g_ in last200.values()), (bad0[:3], bad2[:3]))

# ---- the plot and its line as drawn ----
badd = []; reach = 0
for zm in (1, 2):
    h = fresh(seed=40 + zm); setg(h, 'gqZm', float(zm))
    for i in range(30):
        setg(h, 'gqPN', float((10, 30, 100)[i % 3])); h.execute('gqNew()')
        xs_, ys_, sc = FL(h, 'gqPX'), FL(h, 'gqPY'), float(G(h, 'gqSc')) / zm
        h.execute('gqDraw()'); p1 = h.pages[-1]
        want = sorted((rnd0(71 + sc * x), rnd0(97 - sc * y)) for x, y in zip(xs_, ys_))
        fr = [s for s in p1.shapes if s.cmd == 'RECT_P' and [int(a) for a in s.args[:4]] == [8, 34, 134, 160]]
        d1 = [d for d in dots(p1) if d[0] < 140]
        if d1 != want or len(fr) != 1 or any(s.cmd == 'LINE_P' and s.args[4] == MAG_ for s in p1.shapes): badd.append((zm, i, 'open'))
        if any(not (10 <= x - 1 and x + 1 <= 132 and 36 <= y - 1 and y + 1 <= 158) for x, y in want): badd.append((zm, i, 'outside'))
        setg(h, 'gqGs', 10.0); h.execute('gqOK()'); h.execute('gqDraw()'); p2 = h.pages[-1]
        ln = [[int(a) for a in s.args[:4]] for s in p2.shapes if s.cmd == 'LINE_P' and s.args[4] == MAG_]
        b1, b0 = float(G(h, 'gqB1')), float(G(h, 'gqB0'))
        if len(ln) != 2 or ln[1] != [ln[0][0], ln[0][1] + 1, ln[0][2], ln[0][3] + 1]: badd.append((zm, i, 'line', ln)); continue
        x1, y1, x2, y2 = ln[0]
        on = all(abs(yy - (97 - sc * (b0 + b1 * (xx - 71) / sc))) <= 1.01 + abs(b1) * 0.51 for xx, yy in ((x1, y1), (x2, y2)))
        inside = all(9 <= xx <= 133 and 35 <= yy <= 159 for xx, yy in ((x1, y1), (x2, y2)))
        far = all(abs(xx - 71) >= 61 or abs(yy - 97) >= 61 for xx, yy in ((x1, y1), (x2, y2)))
        reach += far
        if not (on and inside and far and x1 < x2): badd.append((zm, i, 'line2', ln[0], b1, b0, sc))
        if [d for d in dots(p2) if d[0] < 140] != want: badd.append((zm, i, 'answer'))
        rx = int(h.execute('gqSlX(%d)' % int(G(h, 'gqRh'))))
        mark = [s for s in p2.shapes if s.cmd == 'RECT_P' and s.args[4] == BLUE and [int(a) for a in s.args[:4]] == [rx - 1, 79, rx + 1, 101]]
        knob = [s for s in p2.shapes if s.cmd == 'RECT_P' and s.args[4] == GRN_ and [int(a) for a in s.args[:4]] == [224 + 7 - 3, 83, 224 + 7 + 3, 97]]
        if len(mark) != 1: badd.append((zm, i, 'mark'))
check('A8 the plot as drawn, for 60 plots of 10, 30 and 100 points at full size and at half size (Zoom): one frame; every point a square of 3 '
      'pixels at the pixel of its x and y, all inside the frame; no line while the plot is open; with the answer, the line of best fit as two '
      'magenta lines one pixel apart, on the line that gqCorr found, cut off inside the frame and reaching 61 pixels or more from the middle at both '
      'ends (%d of 60), and a blue mark on the slider at the plot\'s r' % reach, not badd, badd[:4])

# ---- the numbers of the help pages ----
h = fresh(seed=1)
ux = [float(v) for v in range(-3, 4)]
setg(h, 'gqSX', ux); setg(h, 'gqSY', [v * v for v in ux]); h.execute('gqCorr()')
ru = float(G(h, 'gqCR'))
g10 = np.random.default_rng(8); base10x, base10y = g10.standard_normal(10), g10.standard_normal(10)
base100x, base100y = g10.standard_normal(100), g10.standard_normal(100)
mv = lambda bx, by: abs(float(np.corrcoef(np.append(bx, 8.0), np.append(by, 8.0))[0, 1]) - float(np.corrcoef(bx, by)[0, 1]))
check('A9 the numbers of help pages 2, 3, 4 and 6: 0.8 times 0.8 is 0.64, so 64%% and 36%% left; seven points on a U (y = x squared for x from -3 '
      'to 3) have r = %.3g exactly; one point far away, at (8, 8), moves the r of 10 points by %.2f and the r of 100 points by %.2f; Many starts '
      'with 500 plots of 30 points from a population whose r is 0.60, which is what gqInit sets; and the settings\' ranges on page 6 are the ones '
      'that gqSet refuses outside of' % (ru, mv(base10x, base10y), mv(base100x, base100y)),
      Fr(8, 10) ** 2 == Fr(64, 100) and 'With r = 0.8, r squared is 0.64:' in SRC and 'the line accounts for 64% of the spread, and 36% is left.' in SRC
      and ru == 0.0 and 'like a U can have r = 0 and still be closely tied together.' in SRC
      and mv(base10x, base10y) > 0.5 and mv(base10x, base10y) > 2 * mv(base100x, base100y)
      and (int(G(h, 'gqKP')), int(G(h, 'gqKN')), float(G(h, 'gqKR'))) == (500, 30, 0.6)
      and 'At the start, Many draws 500 plots of 30 points each from' in SRC and 'one population whose r is 0.60, and charts every plot\'s r.' in SRC
      and 'from 10 to 100 points in a plot; and a seed.' in SRC and 'seN < 10 OR seN > 100' in SRC and 'msN < 5 OR msN > 100' in SRC
      and 'CR_VALS := {gqRd, gqYP, gqMS / 100, gqW5, gqW10};' in SRC, (ru, mv(base10x, base10y), mv(base100x, base100y)))

# ---- many plots ----
def lim(rho, n):
    z = math.atanh(rho); hh = 1.95996398454 / math.sqrt(n - 3)
    return math.tanh(z - hh), math.tanh(z + hh)


def simulate(rho, n, K, seed):
    g = np.random.default_rng(seed); z1 = g.standard_normal((K, n)); z2 = g.standard_normal((K, n))
    y = rho * z1 + math.sqrt(1 - rho * rho) * z2
    xd = z1 - z1.mean(1, keepdims=True); yd = y - y.mean(1, keepdims=True)
    return (xd * yd).sum(1) / np.sqrt((xd * xd).sum(1) * (yd * yd).sum(1))


h = fresh(seed=1)
tanh_bad = [z for z in (-3, -1.2, -0.3, 0, 0.5, 2.2) if abs(float(h.execute('gqTanh(%s)' % z)) - math.tanh(z)) > 1e-12]
bin_bad = [r_ for r_ in (-1, -0.999, -0.951, -0.95, -0.5, -0.0001, 0, 0.0499, 0.05, 0.6, 0.949, 0.95, 0.9999, 1)
           if int(h.execute('gqBin(%s)' % r_)) != max(1, min(40, int((r_ + 1) / 0.05) + 1))]
many_bad, many_notes = [], []
for rho_, n_, K_, seed_ in ((0.6, 30, 2000, 51), (-0.95, 5, 2000, 52), (0.0, 100, 2000, 53), (0.95, 100, 400, 54), (-0.3, 10, 20, 55)):
    h = fresh(seed=seed_); setg(h, 'gqKR', float(rho_)); setg(h, 'gqKN', float(n_)); setg(h, 'gqKP', float(K_))
    h.execute('gqManyRun()'); h.execute('gqManyDraw()'); pm = h.pages[-1]; t = alltext(pm)
    kh = [int(v) for v in G(h, 'gqKH')]; kd, kw, kf = int(G(h, 'gqKD')), int(G(h, 'gqKW')), int(G(h, 'gqKF'))
    ks, kmin, kmax, klo, khi = (float(G(h, n__)) for n__ in ('gqKS', 'gqKMin', 'gqKMax', 'gqKLo', 'gqKHi'))
    lo_, hi_ = lim(rho_, n_)
    want = ['CorrLab: %s of %s points each' % (pl(K_, 'plot'), fx(Fr(n_), 0)), 'Every plot is a sample from a population whose r is %s.' % fx(rho_, 2),
            'The r of the plots ran from %s to %s, and averaged %s.' % (fx(kmin, 2), fx(kmax, 2), fx(ks / kd, 2)),
            'Within 0.10 of %s: %s.' % (fx(rho_, 2), share(kw, kd)), "Fisher's z: about 95%% should fall from %s to %s." % (fx(lo_, 2), fx(hi_, 2)),
            'Between the magenta lines here: %s.' % share(kf, kd), "A plot's r is only an estimate of the population's r (red).", fx(Fr(max(kh)), 0),
            MINUS + '1', MINUS + '0.5', '0', '0.5', '1']
    bars = sorted([int(a) for a in s.args[:4]] for s in pm.shapes if s.cmd == 'RECT_P' and s.args[4] == BLUE)
    wantb = sorted([40 + 6 * i, 131 - max(1, rnd0(88 * c / max(kh))), 44 + 6 * i, 131] for i, c in enumerate(kh) if c)
    reds = sorted(set(int(s.args[0]) for s in pm.shapes if s.cmd == 'LINE_P' and s.args[4] == RED_))
    mags = sorted([int(a) for a in s.args[:4]] for s in pm.shapes if s.cmd == 'RECT_P' and s.args[4] == MAG_)
    okm = (kd == K_ and sum(kh) == K_ and len(kh) == 40 and abs(klo - lo_) < 1e-12 and abs(khi - hi_) < 1e-12 and kmin <= ks / kd <= kmax and kf <= kd
           and all(w_ in t for w_ in want) and bars == wantb and reds == [rnd0(160 + 120 * rho_)]
           and mags == sorted([[rnd0(160 + 120 * lo_), 42, rnd0(160 + 120 * lo_) + 1, 131], [rnd0(160 + 120 * hi_) - 1, 42, rnd0(160 + 120 * hi_), 131]]))
    if K_ >= 400:
        ref = simulate(rho_, n_, 400000, seed_); eb = np.bincount(np.clip(((ref + 1) / 0.05).astype(int), 0, 39), minlength=40) / 400000.0
        keep = eb * K_ >= 5; obs = np.append(np.array(kh)[keep], np.array(kh)[~keep].sum()); ex = np.append(eb[keep], eb[~keep].sum()) * K_
        if ex[-1] < 5:   # the bins left over are too few for a bin of their own: they join their neighbour, the smallest bin kept
            j_ = int(np.argmin(ex[:-1])); obs[j_] += obs[-1]; ex[j_] += ex[-1]; obs, ex = obs[:-1], ex[:-1]
        pchi = SS.chisquare(obs, ex * obs.sum() / ex.sum()).pvalue
        okm = okm and pchi > 0.001 and abs(ks / kd - ref.mean()) < 4 * ref.std() / math.sqrt(K_) and abs(kf / kd - 0.95) < 0.03
        many_notes.append('r %s, n %d: %.1f%% between the limits, chi-square p %.3f' % (rho_, n_, 100.0 * kf / kd, pchi))
    if not okm: many_bad.append((rho_, n_, K_, [w_ for w_ in want if w_ not in t], bars[:2], wantb[:2], reds, mags))
check('A10 many plots, for five settings from a population r of -0.95 with 5 points to 0.95 with 100 points: gqTanh is the hyperbolic tangent; an r '
      'falls in the right one of 40 bins; every plot is counted once; Fisher\'s two limits are the ones worked out here; the bars, the red dashes '
      'at the population\'s r and the two magenta lines stand at their pixels; every line of the page is worked out from the counts; and the counts '
      'agree with 400,000 samples drawn by NumPy (%s)' % '; '.join(many_notes), not tanh_bad and not bin_bad and not many_bad, (tanh_bad, bin_bad, many_bad[:1]))

covs = []
g1 = np.random.default_rng(1)
for n_ in (5, 6, 8, 10, 20, 30, 100):
    for rho_ in (0, 0.3, 0.6, 0.9, 0.95):
        K_ = 200000; z1 = g1.standard_normal((K_, n_)); z2 = g1.standard_normal((K_, n_)); y_ = rho_ * z1 + np.sqrt(1 - rho_ * rho_) * z2
        xd = z1 - z1.mean(1, keepdims=True); yd = y_ - y_.mean(1, keepdims=True); r_ = (xd * yd).sum(1) / np.sqrt((xd * xd).sum(1) * (yd * yd).sum(1))
        lo_, hi_ = lim(rho_, n_) if rho_ else (math.tanh(-1.959964 / math.sqrt(n_ - 3)), math.tanh(1.959964 / math.sqrt(n_ - 3)))
        covs.append(100.0 * float(((r_ >= lo_) & (r_ <= hi_)).mean()))
check('A11 "about 95%%" holds for every setting: over 35 settings (5 to 100 points, a population r from 0 to 0.95, 200,000 samples each by NumPy) '
      'the share of r\'s between Fisher\'s limits runs from %.1f%% to %.1f%%, which is what the header says; a population r below 0 is the mirror image'
      % (min(covs), max(covs)),
      'from 94.9% to 95.7% for n from 5 to 100' in SRC and '%.1f' % min(covs) == '94.9' and '%.1f' % max(covs) == '95.7', (min(covs), max(covs)))

# ================================================================ B. behaviour
print('=== B. behaviour')
SL = lambda x: (x, 90)
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*K2), h.tap(*K2), h.tap(*K1)), seed=4)
dr = pages(h, 'gqDraw'); allt = [t for p in dr for t in alltext(p)]
check('B1 the opening page, then plot 1 with the guess at 0.00; OK shows the plot\'s r; Zoom says that the points are drawn at half the size, and '
      'Zoom again that they are back at full size; Next opens plot 2',
      'No plot has been guessed yet.' in alltext(dr[0]) and 'Set your guess, then tap OK.' in alltext(dr[0]) and '0.00' in alltext(dr[0])
      and any(t.startswith("The plot's r = ") for t in allt) and 'Zoom: the same points, drawn at half the size.' in allt
      and 'Zoom: the points are back at full size.' in allt and 'CorrLab: plot 2' in alltext(dr[-1]) and int(G(h, 'gqRd')) == 1 and int(G(h, 'gqSt')) == 1
      and int(G(h, 'gqZm')) == 1 and bool(pages(h, 'gqWelcome')) and not err, (err, allt[-6:]))
gk = []
for keys in ([50, 50, 50, 45, 8, 8, 7], [8] * 25, [7] * 25, [50, 50], [45, 45]):
    h, res_, err = run(lambda h, ks=keys: [h.press(k) for k in ks], seed=4); gk.append(int(G(h, 'gqGs')))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.choose(1), h.answer([None, None]), h.press(7), h.press(45), h.press(50), h.press(8), h.press(7), h.press(7), h.press(7)), seed=4)
gk.append(int(G(h, 'gqGs')))
h, res_, err = run(lambda h: (h.press(50), h.tap(*K1), h.press(50), h.press(8), h.press(45), h.press(7)), seed=4); gk.append(int(G(h, 'gqGs')))
check('B2 the keys: + and - move the guess by 0.01 and Right and Left by 0.05 (three +, one -, two Right and one Left give 0.07); the guess stops at '
      '1 and at -1, and at 0 when the plots go uphill only; after OK the keys do not move the guess (%s)' % gk,
      gk == [7, 100, -100, 2, -2, 0, 1] and not err, gk)
gs = []
h, res_, err = run(lambda h: (h.tap(*SL(250)),), seed=4); gs.append(int(G(h, 'gqGs')))
h, res_, err = run(lambda h: (h.drag([SL(160), SL(200), SL(290)]),), seed=4); gs.append(int(G(h, 'gqGs'))); ndr = len(pages(h, 'gqDraw'))
h, res_, err = run(lambda h: (h.tap(*SL(250)), h.tap(250, 60), h.tap(70, 100), h.tap(250, 150)), seed=4); gs.append(int(G(h, 'gqGs')))
h, res_, err = run(lambda h: (h.tap(*SL(250)), h.tap(*K1), h.tap(*SL(180))), seed=4); gs.append(int(G(h, 'gqGs'))); gs.append(int(G(h, 'gqSt')))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.choose(1), h.answer([None, None]), h.tap(*SL(250))), seed=4); gs.append(int(G(h, 'gqGs')))
h, res_, err = run(lambda h: (h.tap(5 + 142, 90), h.tap(319, 90)), seed=4); gs.append(int(G(h, 'gqGs')))
check('B3 the slider: a tap at x = 250 sets 0.31; a drag from x = 160 through 200 to 290 leaves 0.84, with a new frame for each place of the finger '
      '(%d frames); a tap above the slider, on the plot or below the slider changes nothing; after OK a tap on the slider changes nothing; with r from '
      '0 to 1 only the same tap sets 0.65; a tap past the right end sets 1 (%s)' % (ndr, gs),
      gs == [31, 84, 31, 31, 2, 65, 100] and ndr >= 4 and not err, (gs, ndr, err))
h, res_, err = run(lambda h: (h.tap(*SL(250)), h.press('Enter'), h.choose(1)), seed=4)
check('B4 the menu\'s Next plot on an open plot puts it away, not guessed and not scored, with a note',
      any('That plot was put away, not guessed and not scored.' in alltext(p) for p in pages(h, 'gqDraw')) and int(G(h, 'gqRd')) == 0 and int(G(h, 'gqGs')) == 0)
h, res_, err = run(lambda h: (h.tap(*K3),), seed=4)
check('B5 Record before any plot is guessed: one box that says so', [m_.text for m_ in h.msgboxes] ==
      ['No plot has been guessed yet: set the slider and tap OK to finish the first plot.'] and not err)


def five(h):
    for i in range(5): h.tap(*SL(170 + 25 * i)); h.tap(*K1); h.tap(*K1)
    h.tap(*K3); h.press('Enter')


h, res_, err = run(five, seed=8)
rp = [p for p in h.pages if p.func == 'gqPgEnd' and 'CorrLab: your record' in alltext(p)]
rd, yp, ms, w5, w10 = (int(G(h, n_)) for n_ in ('gqRd', 'gqYP', 'gqMS', 'gqW5', 'gqW10'))
want = ['Plots guessed: 5', '%s, %s a plot' % (fx(Fr(yp), 0), fx(Fr(yp, 5), 1)), fx(Fr(ms, 500), 2), share(w5, 5), share(w10, 5)]
check('B6 after 5 plots through the soft keys the record shows the plots, your points with their average, your average miss, and the guesses within '
      '0.05 and within 0.10 (%s), with five dots on its chart' % [rd, yp, ms, w5, w10],
      len(rp) == 1 and rd == 5 and all(w_ in alltext(rp[0]) for w_ in want) and len(dots(rp[0])) == 5 and not err, (alltext(rp[0]) if rp else None, want, err))
h, res_, err = run(lambda h: (h.tap(*K4), h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([0.96, None, None]), h.tap(*K2), h.answer([0.555, None, None]),
                              h.tap(*K2), h.answer([None, 4, None]), h.tap(*K2), h.answer([None, 5.5, None]), h.tap(*K2), h.answer([None, None, 19]),
                              h.tap(*K2), h.answer([None, None, 2001]), h.tap(*K2), h.answer([-0.5, 10, 50]),
                              h.press('Enter'), h.tap(*K5), h.press('Esc'), h.tap(*K3), h.tap(*K4), h.press('Esc')), seed=4)
mp = pages(h, 'gqManyDraw'); mb = [m_.text for m_ in h.msgboxes]
check('B7 Many draws 500 plots of 30 points; Set\'s Cancel and six refusals (a population r of 0.96 and of 0.555, 4 and 5.5 points, 19 and 2,001 '
      'plots) change nothing; Set with -0.50, 10 points and 50 plots draws them; Enter draws them again; Help and Esc come back; the two empty soft '
      'keys do nothing; Esc goes back to the plot (%d pages)' % len(mp),
      len(mb) == 6 and all('nothing was changed' in x for x in mb) and 'CorrLab: 500 plots of 30 points each' in alltext(mp[0])
      and any('CorrLab: 50 plots of 10 points each' in alltext(p) and 'Every plot is a sample from a population whose r is %s0.50.' % MINUS in alltext(p) for p in mp)
      and len(mp) >= 6 and (float(G(h, 'gqKR')), int(G(h, 'gqKN')), int(G(h, 'gqKP'))) == (-0.5, 10, 50) and not err, (mb, [alltext(p)[:2] for p in mp], err))


def stopper(h):
    h.tap(*K4)
    h.press('Esc', anytime=True)


h, res_, err = run(stopper, seed=4)
mp = pages(h, 'gqManyDraw')
check('B8 Esc in the middle of many plots stops them after 20 plots or more, and the page says at which plot of how many they stopped',
      bool(mp) and 20 <= int(G(h, 'gqKD')) < 500 and 'Stopped at plot %d of 500.' % int(G(h, 'gqKD')) in alltext(mp[0])
      and 'CorrLab: %d plots of 30 points each' % int(G(h, 'gqKD')) in alltext(mp[0]), [alltext(p)[:3] for p in mp])
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.choose(0), h.press('Enter'), h.choose(4), h.choose(1), h.answer(CANCEL),
                              h.press('Enter'), h.choose(4), h.choose(1), h.answer([9, None]), h.press('Enter'), h.choose(4), h.choose(1),
                              h.answer([101, None]), h.press('Enter'), h.choose(4), h.choose(1), h.answer([10.5, None]),
                              h.press('Enter'), h.choose(4), h.choose(2), h.answer([None, -1]), h.press('Enter'), h.choose(4), h.choose(2), h.answer([None, 0.5]),
                              h.press('Enter'), h.choose(4), h.choose(2), h.answer([None, 10000]),
                              h.press('Enter'), h.choose(4), h.choose(1), h.answer([50, None])), seed=4)
mb = [m_.text for m_ in h.msgboxes]; allt = [alltext(p) for p in pages(h, 'gqDraw')]
check('B9 Settings: Cancel on its menu and on its form change nothing; 9, 101 and 10.5 points and a seed of -1, 0.5 and 10,000 are refused; r from '
      '0 to 1 only with 50 points starts a new game with a note, and the slider then runs from 0 to 1',
      mb == ['The points in each plot must be a whole number from 10 to 100, so nothing was changed.'] * 3
      + ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] * 3 and [int(G(h, n_)) for n_ in ('gqLo', 'gqPN', 'gqSeed')] == [0, 50, 0]
      and any('A new game with the new settings.' in t and 'How closely do the 50 points follow a straight line?' in t and '0.5' in t for t in allt)
      and not any('0.5' in t for t in allt[:3]) and not err, (mb, [G(h, n_) for n_ in ('gqLo', 'gqPN', 'gqSeed')], err))


def seeded(h):
    h.press('Enter'); h.choose(4); h.choose(2); h.answer([None, 42])
    for i in range(3): h.tap(*SL(200)); h.tap(*K1); h.tap(*K1)
    h.tap(*K4)


h1, r1, e1 = run(seeded, seed=1); h2, r2, e2 = run(seeded, seed=2)
caps = lambda h: [tuple(t for t in alltext(p) if 'new settings' not in t) for p in pages(h, 'gqDraw')[1:] + pages(h, 'gqManyDraw')]
pts_ = lambda h: (FL(h, 'gqPX'), FL(h, 'gqPY'), [int(v) for v in G(h, 'gqKH')])
h3, r3, e3 = run(lambda h: [(h.tap(*SL(200)), h.tap(*K1), h.tap(*K1)) for i in range(3)], seed=1)
check('B10 the same seed (42) gives the same plots, and the same many plots, on two runs whose own seeds differ (%d pages alike); with no seed the '
      'plots differ' % len(caps(h1)), caps(h1) == caps(h2) and len(caps(h1)) >= 7 and r1 == r2 and pts_(h1) == pts_(h2) and r1 != r3 and not e1 and not e2,
      (caps(h1)[:2], caps(h2)[:2], r1, r3))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(6), h.press('Esc'), h.press('Enter'), h.choose(5),
                              h.press('Enter'), h.choose(3), h.press('Esc'), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(7)), seed=4)
check('B11 the menu: Esc closes it; Help (6) and Esc; Start a new game (5) with its note; Many plots at once (3); Your record (2) with no plot; '
      'Quit (7) ends the program with its line', any('A new game: no plots guessed yet.' in alltext(p) for p in pages(h, 'gqDraw'))
      and bool(pages(h, 'gqManyDraw')) and len(h.msgboxes) == 1 and res_ == 'CorrLab: no plot guessed; see CR_VALS' and not err, (res_, err))
okh, hp_titles = True, []
for stop in range(1, 7):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 6 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'gqPgEnd' for t in alltext(p) if t.startswith('CorrLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'gqDraw')) >= 2
    hp_titles = t_
check('B12 the six help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 6)
h, res_, err = run(lambda h: (h.tap(*SL(250)), h.tap(*K1), h.tap(*K1), h.tap(*SL(170)), h.tap(*K1)), seed=6)
tv = [float(x) for x in G(h, 'CR_VALS')]
rec = [int(G(h, n_)) for n_ in ('gqRd', 'gqYP', 'gqMS', 'gqW5', 'gqW10')]
check('B13 CR_VALS holds the plots guessed, your points, the sum of your misses, and the guesses within 0.05 and within 0.10 (%s); the program '
      'returns "CorrLab: 2 plots; ... points; average miss ...; see CR_VALS"' % tv,
      tv == [rec[0], rec[1], rec[2] / 100, rec[3], rec[4]] and rec[0] == 2
      and res_ == 'CorrLab: 2 plots; %s points; average miss %s; see CR_VALS' % (fx(Fr(rec[1]), 0), fx(Fr(rec[2], 200), 2)), (tv, res_))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
setg(hw, 'gqPN', 100.0); hw.execute('gqNew()'); setg(hw, 'gqGs', -100.0); hw.execute('gqDraw()')
setg(hw, 'gqRd', 9998.0); setg(hw, 'gqYP', 999800.0); setg(hw, 'gqMS', 9998.0 * 200); setg(hw, 'gqW5', 9998.0); setg(hw, 'gqW10', 9998.0)
hw.execute('gqDraw()'); setg(hw, 'gqRh', 100.0); hw.execute('gqOK()'); hw.execute('gqDraw()')
hw.press('Enter'); hw.execute('gqRecord()')
setg(hw, 'gqLo', 0.0); setg(hw, 'gqGs', 100.0); setg(hw, 'gqRh', 100.0); hw.execute('gqDraw()'); hw.press('Enter'); hw.execute('gqRecord()')
setg(hw, 'gqKR', -0.95); setg(hw, 'gqKN', 100.0); setg(hw, 'gqKP', 2000.0); hw.execute('gqManyRun()'); hw.execute('gqManyDraw()')
setg(hw, 'gqKP', 2001.0); hw.execute('gqManyDraw()')
setg(hw, 'gqKR', -0.95); setg(hw, 'gqKN', 5.0); setg(hw, 'gqKP', 2000.0); hw.execute('gqManyRun()'); hw.execute('gqManyDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B14 the pages at their widest numbers were drawn (a guess of -1.00 for a plot whose r is 1.00, missed by 2.00; 9,999 plots and 999,800 '
      'points; many plots: 2,000 of 100 points and of 5 points from a population whose r is -0.95, stopped and not): %d texts' % len(wide_txt),
      'Your guess missed by 2.00.' in wide_txt and MINUS + '1.00' in wide_txt and 'r squared = 1.00: the line accounts for 100% of the' in wide_txt
      and 'After 9,999 plots: 999,800 points, and an average miss of 2.00.' in wide_txt and 'Plots guessed: 9,999' in wide_txt
      and '(The chart: the last 200 plots.)' in wide_txt and 'Stopped at plot 2,000 of 2,001.' in wide_txt
      and 'CorrLab: 2,000 plots of 100 points each' in wide_txt and any('9,998 of 9,999 (100.0%)' in t for t in wide_txt), wide_txt[-8:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['CorrLab', "The plots' r:"], (_cut, titles_))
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
check('D5 the dialogs: no menu item longer than 30 characters, eight items at most; the forms\' labels (%s) within 14 characters and their help '
      'lines (the longest %d) within 47; their titles %s within 31' % (labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 2, (longi, labs, helps, ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"').replace('" + gqMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, the most lines %d; and the %d '
      'different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('gq' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['CorrLab: %s; points: you %s, the rule %s; see CR_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['CorrLab: no plot guessed; see CR_VALS'] + ['CorrLab: %s; %s points; average miss %s; see CR_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what CorrLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns of '
      'the runs and %d built at their widest (9,999 plots, 999,900 points and an average miss of 2.00; the most lines %d)'
      % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['OK', 'Next', 'Zoom', 'Record', 'Many', 'Help', 'Menu', 'Again', 'Set', 'Back']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_),
      labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1888', '1921', '1982', '2016', '2026', '4550', '1138', '1141'}   # four years, and the issue and pages of one citation
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years and one citation\'s issue and page numbers are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('candidates', 'CorrLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('CorrLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 candidates/CorrLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



