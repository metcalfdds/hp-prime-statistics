#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_SeriesLab_beta_ver01.py -- checks SeriesLab beta ver01 (5 Dec 2026, round 53), a candidate for the research methods part: an
interrupted time series. Forty-eight months of made-up counts and a program that began in one of them; the change from before to after is split
into the trend that was already under way and the jump at the month the program began.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help page 4 against verify/round53/source_facts.json.
  A  arithmetic: the random numbers against an exact replica; the counts, the two averages and the fit of one line with one jump against NumPy's
     least squares for 125 settings; the identity change = jump + 24 months of slope; the three numbers of the page adding up; the claims of the
     help pages by simulation; the three things a finger sets, for every pixel; and the page as drawn, dot by dot, with each of its sentences.
  B  behaviour: every soft key and tap, the sliders by tap and by drag, the month dragged on the plot, the menu, the settings with Cancel and
     refusals, the seed, the four help pages, IT_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_SeriesLab_beta_ver01.py            (under a minute)
    python3 verify/verify_SeriesLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'SeriesLab_beta_ver01.txt')
NAME = 'SeriesLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round53', 'source_facts.json'), encoding='utf-8'))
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
    """an exact number's text as jqF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('jqInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of SeriesLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('SeriesLab()'); err = None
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
check('S1 the first line is the pragma; the header names SeriesLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// SERIESLAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go ahead and work on the rest of the programs"' in SRC
      and 'verify_SeriesLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, jqGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT SeriesLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of SeriesLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 the one field of the one INPUT is a number field, {name,[0]} (%s), a local of its routine' % fnames,
      len(forms) == 1 and fnames == ['seS'] and all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'SeriesLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only SeriesLab() and IT_VALS are EXPORTed; the other %d routines begin with jq, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and SeriesLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['IT_VALS', 'SeriesLab'] and all(n.startswith('jq') for n in heads if n != 'SeriesLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'SeriesLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('it_vals', 'serieslab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of SeriesLab\'s %d routines, %d variables of the file, IT_VALS and SeriesLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'jqMsg\((.*)\);', SRC)
check('S8 the one message box is a refusal that says nothing was changed; MSGBOX is called only in jqMsg',
      len(msgs) == 1 and 'othing was changed' in msgs[0] and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(jq[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('jq'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')
cosrc = io.open(os.path.join('programs', 'ConfoundLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'jq' + nm) is None or body(SRC, 'jq' + nm).replace('jq', 'fj') != body(flsrc, 'fj' + nm)]
diff_ += [nm for nm in ['Pair', 'Track'] if body(SRC, 'jq' + nm) is None or body(SRC, 'jq' + nm).replace('jq', 'zf') != body(cosrc, 'zf' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix, and the normal numbers and the sliders\' tracks are ConfoundLab\'s', not diff_, diff_)
bs = FACTS['bachman_schutt_2024']
cite = ['Bachman, R. D., & Schutt, R. K. (2024). The practice of', 'research in criminology and criminal justice (8th ed.). SAGE.']
check('S11 help page 4 gives the textbook as source_facts.json has it (Bachman and Schutt, 2024, 8th ed., SAGE); the header says that the book '
      'was not opened again for this program, and that these counts have a trend and no season, which the plan names',
      all(s_ in SRC for s_ in cite) and bs['citation'] == 'Bachman, R. D., & Schutt, R. K. (2024). The practice of research in criminology and criminal justice (8th ed.). SAGE.'
      and 'the book was not\n//   opened again for this program' in SRC and 'These counts have a trend and no season.' in SRC, cite)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random
BLUE, GRN_, MAG_, ORNG_, GRAY_, RED_, GRID_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0, 16711680.0, float(0xE1E4EB)


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def rnd1(x): return rnd0(x * 10) / 10
def FL(h, name): return [float(x) for x in G(h, name)]
def close(a, b, tol=1e-10): return len(a) == len(b) and all(abs(x - y) <= tol * max(1.0, abs(y)) for x, y in zip(a, b))
def sg(v, d): return ('+' if v > 0 else '') + fx(v, d)
def PX(m): return 16 + 6 * (m - 1)


def pair(rng):
    while True:
        u = 2 * rng.random() - 1; v = 2 * rng.random() - 1; s = u * u + v * v
        if s < 1 and s > 0: break
    f = (0 - 2 * math.log(s) / s) ** 0.5
    return u * f, v * f


def counts(b, e, M, z): return [max(0, rnd0(100 + b / 10 * (m - 24.5) + e * (1 if m >= M else 0) + 4 * z[m - 1])) for m in range(1, 49)]


def fit(y, M):
    X = np.array([[1.0, m, 1.0 if m >= M else 0.0] for m in range(1, 49)])
    return [float(v) for v in np.linalg.lstsq(X, np.array(y, dtype=float), rcond=None)[0]]


def setall(h, b, e, M):
    setg(h, 'jqB', float(b)); setg(h, 'jqE', float(e)); setg(h, 'jqM', float(M)); h.execute('jqMake()')


def sq(pg, color):
    return sorted((int(s.args[0]) + 1, int(s.args[1]) + 1) for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == color and s.args[5] == color
                  and s.args[2] - s.args[0] == 2 and s.args[3] - s.args[1] == 2)


def segs(pg, color): return [[int(round(a)) for a in s.args[:4]] for s in pg.shapes if s.cmd == 'LINE_P' and s.args[4] == color]


h = fresh(seed=5); rep = _random.Random(); rep.setstate(h.rng.getstate()); okz = True
for _ in range(4):
    h.execute('jqDrawZ()'); z = []
    for _k in range(24): z.extend(pair(rep))
    okz = okz and close(FL(h, 'jqZ'), z)
check('A1 jqDrawZ leaves the 48 numbers of an exact replica that uses the same random numbers (four calls)', okz and len(FL(h, 'jqZ')) == 48)

h = fresh(seed=6); bad, miss, missid, n_ = [], 0.0, 0.0, 0
for b in (-10, -5, 0, 3, 10):
    for e in (-30, -12, 0, 15, 30):
        for M in (7, 13, 25, 31, 42):
            h.execute('jqDrawZ()'); setall(h, b, e, M); z = FL(h, 'jqZ'); y = counts(b, e, M, z); n_ += 1
            a_, s_, c_ = fit(y, M); m1 = sum(y[:M - 1]) / (M - 1); m2 = sum(y[M - 1:]) / (49 - M)
            fa, fb, fc = float(G(h, 'jqFA')), float(G(h, 'jqFB')), float(G(h, 'jqFC'))
            miss = max(miss, abs(fa - a_), abs(fb - s_), abs(fc - c_)); missid = max(missid, abs((m2 - m1) - (fc + 24 * fb)))
            ch, jp, tr = float(G(h, 'jqCh')), float(G(h, 'jqJp')), float(G(h, 'jqTr'))
            ok = (FL(h, 'jqY') == [float(v) for v in y] and abs(float(G(h, 'jqAv1')) - rnd1(m1)) < 1e-9 and abs(float(G(h, 'jqAv2')) - rnd1(m2)) < 1e-9
                  and abs(ch - rnd1(m2 - m1)) < 1e-9 and abs(jp - rnd1(c_)) < 1e-9 and abs(tr - (ch - jp)) < 1e-9 and abs(rnd1(tr) - tr) < 1e-9
                  and float(G(h, 'jqLo')) == min(y) and float(G(h, 'jqHi')) == max(y) and min(y) > 0)
            if not ok: bad.append((b, e, M, ch, jp, tr, m2 - m1, c_))
check('A2 the counts, the two averages and the fit, for %d settings of the trend, the real effect and the month, each with new random numbers: '
      'every count is the header\'s formula, a whole number above 0; the intercept, the slope and the jump are NumPy\'s least squares (the largest '
      'difference %.1e); the change is exactly the jump plus 24 months of slope, as the header and help page 2 say (the largest miss %.1e); and '
      'on the page the change, less the jump, is the trend\'s part, each with one decimal' % (n_, miss, missid),
      not bad and miss < 1e-8 and missid < 1e-9 and n_ == 125, bad[:2])

chs, far, jd, d0 = [], [], [], []
for sd in range(1, 201):
    h = fresh(seed=1000 + sd); chs.append(float(G(h, 'jqCh'))); far.append(float(G(h, 'jqJp')) - 0)
    setall(h, 0, -15, 25); jd.append(float(G(h, 'jqJp')) + 15); d0.append(float(G(h, 'jqCh')) - float(G(h, 'jqJp')))
    setall(h, 5, -12, 25); far.append(float(G(h, 'jqCh')))
jst, ch5 = far[0::2], far[1::2]
mean = lambda v: sum(v) / len(v)
check('A3 the help pages\' claims, over 200 starts: at the start (a trend of -0.5 a month, no real effect, month 25) the change is "about 12" '
      'lower (its mean %.2f, every one from %.1f to %.1f) while the jump is near 0 (its mean %+.2f); with a trend of 0 and a real effect of -15 '
      'the jump is near the truth (its mean miss %+.2f, the largest %.1f) and the change and the jump nearly agree (the mean difference %+.2f); '
      'with a trend of +0.5 and a real effect of -12 the change is near 0 (its mean %+.2f, the largest %.1f)'
      % (mean(chs), min(chs), max(chs), mean(jst), mean(jd), max(abs(v) for v in jd), mean(d0), mean(ch5), max(abs(v) for v in ch5)),
      abs(mean(chs) + 12) < 0.4 and min(chs) > -16.5 and max(chs) < -7.5 and abs(mean(jst)) < 0.6 and abs(mean(jd)) < 0.6 and max(abs(v) for v in jd) < 9
      and abs(mean(d0)) < 0.6 and abs(mean(ch5)) < 0.4 and max(abs(v) for v in ch5) < 4.5
      and 'after is lower by about 12 a month.' in SRC and 'the jump nearly agree.' in SRC and 'the change is near 0, and a program that' in SRC,
      (mean(chs), min(chs), max(chs), mean(jst), mean(jd), mean(d0), mean(ch5)))

h = fresh(seed=7); badv = []
for x_ in range(0, 320):
    for w_ in (1, 2, 3): h.execute('jqSetV(%d, %d)' % (w_, x_))
    want = [max(-10, min(10, rnd0((x_ - 227) / 7.5))), max(-30, min(30, rnd0((x_ - 227) / 2.5))), max(7, min(42, rnd0((x_ - 13) / 6) + 1))]
    if [int(G(h, n_)) for n_ in ('jqB', 'jqE', 'jqM')] != want: badv.append((x_, want))
ends = []
for x_ in (152, 227, 302):
    for w_ in (1, 2): h.execute('jqSetV(%d, %d)' % (w_, x_))
    ends.append([int(G(h, n_)) for n_ in ('jqB', 'jqE')])
onl = []
for M in range(7, 43):
    h.execute('jqSetV(3, %d)' % (PX(M) - 3)); onl.append(int(G(h, 'jqM')) == M)
check('A4 the three things a finger sets: at any x from 0 to 319 a trend from -1.0 to +1.0 a month, a real effect from -30 to +30 and a month '
      'from 7 to 42; the ends and the middle of the two sliders give %s; a finger on the red line of any month from 7 to 42 leaves that month' % ends,
      not badv and ends == [[-10, -30], [0, 0], [10, 30]] and all(onl) and len(onl) == 36, (badv[:3], ends))

badd = []
for b, e, M in ((-5, 0, 25), (10, 30, 7), (-10, -30, 42), (0, -15, 13), (3, 12, 31)):
    h = fresh(seed=40 + M); setall(h, b, e, M); y = [int(v) for v in FL(h, 'jqY')]; lo, hi = min(y), max(y)
    PY = lambda v: max(52, min(118, rnd0(118 - 66 * (v - lo) / (hi - lo))))
    fa, fb, fc = float(G(h, 'jqFA')), float(G(h, 'jqFB')), float(G(h, 'jqFC'))
    h.execute('jqDraw()'); p = h.pages[-1]; t = alltext(p)
    av1, av2, ch, tr, jp = [float(G(h, n_)) for n_ in ('jqAv1', 'jqAv2', 'jqCh', 'jqTr', 'jqJp')]
    want_t = ['Trend: %s a month' % sg(Fr(b, 10), 1), 'Real effect: %s' % sg(Fr(e), 0),
              'Before: %s a month.  After: %s.  Change: %s.' % (fx(av1, 1), fx(av2, 1), sg(ch, 1)),
              'The trend that was already under way: %s of that change.' % sg(tr, 1), 'What is left is the jump at the red line: %s.' % sg(jp, 1),
              'The truth, set by the second slider: a real effect of %s.' % sg(Fr(e), 0), 'Year 1', 'Year 2', 'Year 3', 'Year 4']
    knobs = sorted(int(s.args[0]) + 3 for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == GRN_ and s.args[2] - s.args[0] == 6)
    ok = (sq(p, BLUE) == sorted((PX(m), PY(y[m - 1])) for m in range(1, M)) and sq(p, MAG_) == sorted((PX(m), PY(y[m - 1])) for m in range(M, 49))
          and segs(p, ORNG_) == [[PX(1), PY(fa + fb), PX(M - 1), PY(fa + fb * (M - 1))], [PX(M), PY(fa + fb * M + fc), PX(48), PY(fa + fb * 48 + fc)]]
          and segs(p, RED_) == [[PX(M) - 3, yy, PX(M) - 3, yy + 3] for yy in range(48, 121, 6)]
          and segs(p, GRID_) == [[PX(12 * k - 11) - 3, 35, PX(12 * k - 11) - 3, 123] for k in (2, 3, 4)]
          and knobs == sorted([rnd0(227 + 7.5 * b), rnd0(227 + 2.5 * e)]) and all(w_ in t for w_ in want_t)
          and all(9 <= x - 1 and x + 1 <= 311 and 35 <= yy - 1 and yy + 1 <= 123 for x, yy in sq(p, BLUE) + sq(p, MAG_)))
    if not ok: badd.append((b, e, M, [w_ for w_ in want_t if w_ not in t], segs(p, ORNG_), knobs))
check('A5 the page as drawn, for five settings: the months before the program as blue dots and the months from it on as magenta dots, each at its '
      'pixel and inside the frame; the fit as two orange lines, from month 1 to the month before the program and from the program\'s month to month '
      '48; 13 red dashes at the program\'s month; a grid line at the start of years 2, 3 and 4; the two knobs; the two sliders\' values; and the '
      'four lines of numbers', not badd, badd[:2])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*K2), h.tap(*K3), h.tap(*K4), h.tap(100, 170), h.tap(100, 28)), seed=4)
dr = pages(h, 'jqDraw'); allt = [alltext(p) for p in dr]
check('B1 the opening page, then the main page with a trend of -0.5 a month, no real effect and the program in month 25; New draws new counts '
      'with a note; the three empty soft keys, a tap on the numbers and a tap above the plot do nothing',
      'Trend: %s a month' % sg(Fr(-5, 10), 1) in allt[0] and 'Real effect: 0' in allt[0] and any('Forty-eight new counts.' in t for t in allt)
      and (int(G(h, 'jqB')), int(G(h, 'jqE')), int(G(h, 'jqM'))) == (-5, 0, 25) and bool(pages(h, 'jqWelcome')) and not err, (err, allt[-1][-3:]))
h0, r0_, e0 = run(None, seed=4); z0 = FL(h0, 'jqZ'); gs = []
h, res_, err = run(lambda h: (h.tap(152, 132),), seed=4); gs += [int(G(h, 'jqB')), int(G(h, 'jqE'))]
h, res_, err = run(lambda h: (h.tap(302, 150),), seed=4); gs += [int(G(h, 'jqB')), int(G(h, 'jqE'))]
h, res_, err = run(lambda h: (h.drag([(190, 132), (227, 132), (264, 132)]), h.drag([(227, 150), (200, 150), (190, 150)])), seed=4)
gs += [int(G(h, 'jqB')), int(G(h, 'jqE'))]; ndr = len(pages(h, 'jqDraw')); zsame = FL(h, 'jqZ') == z0
h, res_, err = run(lambda h: (h.tap(60, 132), h.tap(60, 150), h.tap(140, 132)), seed=4); gs += [int(G(h, 'jqB')), int(G(h, 'jqE'))]
check('B2 the two sliders: a tap at the left end of the first sets a trend of -1.0; a tap at the right end of the second sets a real effect of '
      '+30; a drag on each leaves +0.5 and -15, with a new frame for each place of the finger (%d frames) and the same random numbers; taps on '
      'the two labels change nothing (%s)' % (ndr, gs), gs == [-10, 0, -5, 30, 5, -15, -5, 0] and ndr >= 7 and zsame and not err, (gs, ndr, err))
ms = []
h, res_, err = run(lambda h: (h.tap(PX(10) - 3, 80),), seed=4); ms.append(int(G(h, 'jqM')))
h, res_, err = run(lambda h: (h.drag([(160, 80), (100, 60), (10, 110)]),), seed=4); ms.append(int(G(h, 'jqM'))); zsame = FL(h, 'jqZ') == z0
nfr = len(pages(h, 'jqDraw'))
h, res_, err = run(lambda h: (h.drag([(160, 40), (250, 100), (319, 120)]),), seed=4); ms.append(int(G(h, 'jqM')))
y_ = [int(v) for v in FL(h, 'jqY')]
check('B3 the month on the plot: a tap on month 10\'s place moves the program there; a drag to the left edge stops at month 7 and a drag to the '
      'right edge at month 42 (%s), with a new frame for each place of the finger (%d frames) and the same random numbers, so the same counts '
      'are split at another month' % (ms, nfr), ms == [10, 7, 42] and zsame and nfr >= 4 and y_ == counts(-5, 0, 42, z0) and not err, (ms, nfr, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.tap(302, 132), h.tap(152, 150), h.tap(100, 80), h.press('Enter'), h.choose(2),
                              h.press('Enter'), h.choose(4), h.press('Esc'), h.press('Enter'), h.choose(5)), seed=4)
dt = [alltext(p) for p in pages(h, 'jqDraw')]
check('B4 the menu: Esc closes it; New counts (1) with its note; after both sliders and the month were moved, Back to the start (2) puts the '
      'trend, the effect and the month back with a note and keeps the counts\' random numbers; Help (4) and Esc; Quit (5) ends the program with '
      'its line (%s)' % res_, any('Forty-eight new counts.' in t for t in dt) and any('The trend, the effect and the month are as at the start.' in t for t in dt)
      and any('Trend: +1.0 a month' in t and 'Real effect: %s' % sg(Fr(-30), 0) in t for t in dt)
      and (int(G(h, 'jqB')), int(G(h, 'jqE')), int(G(h, 'jqM'))) == (-5, 0, 25) and [int(v) for v in FL(h, 'jqY')] == counts(-5, 0, 25, FL(h, 'jqZ'))
      and res_ == 'SeriesLab: change %s, of which trend %s and jump %s; see IT_VALS' % (sg(float(G(h, 'jqCh')), 1), sg(float(G(h, 'jqTr')), 1), sg(float(G(h, 'jqJp')), 1))
      and not err, (res_, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(3), h.answer(CANCEL), h.press('Enter'), h.choose(3), h.answer([-1]), h.press('Enter'), h.choose(3), h.answer([0.5]),
                              h.press('Enter'), h.choose(3), h.answer([10000])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B5 Settings: Cancel changes nothing; a seed of -1, 0.5 and 10,000 is refused', mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] * 3
      and int(G(h, 'jqSeed')) == 0 and FL(h, 'jqZ') == z0 and not err, (mb, err))


def seeded(h):
    h.press('Enter'); h.choose(3); h.answer([42]); h.tap(*K1)


h1, r1_, e1 = run(seeded, seed=1); h2, r2_, e2 = run(seeded, seed=2); h3, r3_, e3 = run(lambda h: (h.tap(*K1),), seed=1)
check('B6 the same seed (42) gives the same counts on two runs whose own seeds differ, with a note, and New after it gives the same next counts; '
      'with no seed they differ', FL(h1, 'jqY') == FL(h2, 'jqY') and FL(h1, 'jqZ') != FL(h3, 'jqZ') and r1_ == r2_
      and any('New counts with the new seed.' in alltext(p) for p in pages(h1, 'jqDraw')) and not e1 and not e2, (r1_, r2_))
okh, hp_titles = True, []
for stop in range(1, 5):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 4 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'jqPgEnd' for t in alltext(p) if t.startswith('SeriesLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'jqDraw')) >= 2
    hp_titles = t_
check('B7 the four help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 4)
h, res_, err = run(lambda h: (h.tap(264, 132), h.tap(197, 150), h.tap(PX(31) - 3, 80), h.press('Esc')), seed=6)
tv = [float(x) for x in G(h, 'IT_VALS')]
want_v = [0.5, -12.0, 31.0] + [float(G(h, n_)) for n_ in ('jqAv1', 'jqAv2', 'jqCh', 'jqTr', 'jqJp')]
check('B8 IT_VALS holds the trend, the real effect, the month, the average before, the average after, the change, the trend\'s part and the jump '
      '(%s); the program returns "%s"' % (tv, res_), close(tv, want_v) and abs(tv[5] - (tv[6] + tv[7])) < 1e-9
      and res_ == 'SeriesLab: change %s, of which trend %s and jump %s; see IT_VALS' % (sg(tv[5], 1), sg(tv[6], 1), sg(tv[7], 1)), (tv, want_v, res_))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
for b, e, M in ((-10, -30, 42), (10, 30, 7), (-10, 30, 25), (10, -30, 25), (-10, -30, 7), (10, 30, 42)):
    setall(hw, b, e, M); hw.execute('jqDraw()')
for nt_ in ('The seed could not be set, so the counts are new ones.', 'The trend, the effect and the month are as at the start.'):
    setg(hw, 'jqNote', nt_); hw.execute('jqDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B9 the pages at their widest numbers were drawn (a trend of -1.0 and of +1.0 a month with a real effect of -30 and of +30, the program in '
      'month 7, 25 and 42): %d texts' % len(wide_txt), 'Trend: %s a month' % sg(Fr(-1), 1) in wide_txt and 'Real effect: +30' in wide_txt
      and 'The truth, set by the second slider: a real effect of %s.' % sg(Fr(-30), 0) in wide_txt, wide_txt[-6:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['SeriesLab'], (_cut, titles_))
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
check('D5 the dialogs: no menu item longer than 30 characters, eight items at most; the form\'s label (%s) within 14 characters and its help '
      'line (%d characters) within 47; its title %s within 31' % (labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 1, (longi, labs, helps, ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"').replace('" + jqMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, the most lines %d; and the %d '
      'different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('jq' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['SeriesLab: %s; points: you %s, the rule %s; see IT_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['SeriesLab: no plot guessed; see IT_VALS'] + ['SeriesLab: %s; %s points; average miss %s; see IT_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['SeriesLab: change %s, of which trend %s and jump %s; see IT_VALS' % (sg(Fr(a_, 10), 1), sg(Fr(b_, 10), 1), sg(Fr(c_, 10), 1))
         for a_ in (-999, -5, 0, 999) for b_ in (-999, 0, 999) for c_ in (-999, 0, 999)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what SeriesLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with numbers as wide as 99.9 with either sign (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['New', 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'2024', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'SeriesLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('SeriesLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/SeriesLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



