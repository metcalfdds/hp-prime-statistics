#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_RRLab_beta_ver01.py -- checks RRLab beta ver01 (5 Dec 2026, round 54), a candidate for the research methods part: the randomized
response technique. Each of 200 made-up people flips a coin in private and either answers the real question or says yes; the share of people with
the trait is estimated from the share of yes answers, with its margin of error; and a second page draws 100 surveys.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help page 4 against verify/round54/source_facts_RRLab.json.
  A  arithmetic: the people against an exact replica; who says yes and who has the trait for a grid of settings; the estimate and its margin,
     exactly; that the estimate is right on average and that its margin holds about 95 of 100 surveys (by simulation, for nine settings); the
     numbers of the help pages; the two sliders; both pages as drawn, square by square and bar by bar.
  B  behaviour: every soft key and tap on both pages, the sliders by tap and by drag, the menu, the settings with Cancel and refusals, the
     seed, the four help pages, RR_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_RRLab_beta_ver01.py            (about a minute)
    python3 verify/verify_RRLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'RRLab_beta_ver01.txt')
NAME = 'RRLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = {}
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
    """an exact number's text as qyF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('qyInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of RRLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('RRLab()'); err = None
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
check('S1 the first line is the pragma; the header names RRLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// RRLAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go\n//   ahead and work on the rest of the programs"' in SRC
      and 'verify_RRLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, qyGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT RRLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of RRLab() after its LOCAL lines sets the book\'s four Home settings',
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
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'RRLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only RRLab() and RR_VALS are EXPORTed; the other %d routines begin with qy, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and RRLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['RR_VALS', 'RRLab'] and all(n.startswith('qy') for n in heads if n != 'RRLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'RRLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('rr_vals', 'rrlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of RRLab\'s %d routines, %d variables of the file, RR_VALS and RRLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'qyMsg\((.*)\);', SRC)
check('S8 the one message box is a refusal that says nothing was changed; MSGBOX is called only in qyMsg',
      len(msgs) == 1 and 'othing was changed' in msgs[0] and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(qy[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('qy'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')
cosrc = io.open(os.path.join('programs', 'ConfoundLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'qy' + nm) is None or body(SRC, 'qy' + nm).replace('qy', 'fj') != body(flsrc, 'fj' + nm)]
diff_ += [nm for nm in ['Track'] if body(SRC, 'qy' + nm) is None or body(SRC, 'qy' + nm).replace('qy', 'zf') != body(cosrc, 'zf' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix, and the slider\'s track is ConfoundLab\'s', not diff_, diff_)
FACTS = json.load(open(os.path.join(HERE, 'round54', 'source_facts_RRLab.json'), encoding='utf-8'))
wa = FACTS['warner_1965']
cite = ['Warner, S. L. (1965). Randomized response: A survey technique', 'for eliminating evasive answer bias. Journal of the American', 'Statistical Association, 60(309), 63-69.',
        'S. L. Warner proposed the technique in 1965.  This page uses', 'a simple version of it, with a coin.']
check('S11 help page 4 gives Warner (1965) as source_facts_RRLab.json has it, and says that the page uses a simple version with a coin; the header '
      'says that the citation and the version with a coin are from the Wikipedia article and that the paper was not read',
      all(s_ in SRC for s_ in cite) and wa['citation'].endswith('Journal of the American Statistical Association, 60(309), 63-69.') and 'on tails the person answers yes' in wa['coin']
      and 'Wikipedia article "Randomized response"; the paper was not read.' in SRC, [s_ for s_ in cite if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random
BLUE, GRN_, MAG_, ORNG_, GRAY_, RED_, GRID_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0, 16711680.0, float(0xE1E4EB)


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def FL(h, name): return [float(x) for x in G(h, name)]
def EST(y, p): return Fr(y, 2) - (100 - p)  # times 100 / p below
def est(y, p): return (Fr(y, 2) - (100 - p)) * 100 / p
def mar(y, p): return 196 * (y / 200 * (1 - y / 200) / 200) ** 0.5 / (p / 100)
def lam(pi, p): return Fr(p * pi, 100) + 100 - p
def segs(pg, color): return [[int(round(a)) for a in s.args[:4]] for s in pg.shapes if s.cmd == 'LINE_P' and s.args[4] == color]


h = fresh(seed=5); rep = _random.Random(); okp = True
for _ in range(5):
    rep.setstate(h.rng.getstate()); h.execute('qyNewPeople()'); U, W = [], []
    for _i in range(200): U.append(rep.random()); W.append(rep.random())
    okp = okp and FL(h, 'qyU') == U and FL(h, 'qyW') == W
check('A1 qyNewPeople leaves the two random numbers of each of the 200 people as an exact replica that uses the same random numbers has them (five calls)', okp)

bad = []
for pi in (0, 1, 20, 37, 50, 99, 100):
    for p in (20, 34, 50, 76, 100):
        setg(h, 'qyPi', float(pi)); setg(h, 'qyP', float(p)); h.execute('qyCount()'); U, W = FL(h, 'qyU'), FL(h, 'qyW')
        has = [u < pi / 100 for u in U]; real = [w < p / 100 for w in W]; says = [(not r_) or t_ for r_, t_ in zip(real, has)]; y = sum(says)
        ok = (int(G(h, 'qyYes')) == y and int(G(h, 'qyTr')) == sum(has) and [int(h.execute('qySays(%d)' % i)) for i in (1, 57, 200)] == [int(says[i - 1]) for i in (1, 57, 200)]
              and abs(float(h.execute('qyEst(%d, %d)' % (y, p))) - float(est(y, p))) < 1e-9 and abs(float(h.execute('qyMar(%d, %d)' % (y, p))) - mar(y, p)) < 1e-9
              and abs(float(h.execute('qyLam()')) - float(lam(pi, p))) < 1e-9 and (p < 100 or y == sum(has)) and (pi < 100 or y == 200) and (pi > 0 or y == 200 - sum(real)))
        if not ok: bad.append((pi, p, y, int(G(h, 'qyYes'))))
check('A2 who says yes, for 35 settings of the true share and the chance of the real question: a person says yes when the person has the trait or '
      'did not get the real question; with the real question to everyone the people who say yes are the people with the trait; the estimate is '
      '(the percent of yes, less the percent told to say yes) divided by the share with the real question, exactly; its margin is 1.96 standard '
      'errors; and the chance of a yes is p t + (1 - p)', not bad, bad[:3])

rg = np.random.default_rng(7); rows = []; okc = True
for pi, p in ((20, 50), (20, 100), (20, 20), (5, 50), (50, 50), (80, 30), (0, 50), (100, 60), (35, 76)):
    l_ = float(lam(pi, p)) / 100; y = rg.binomial(200, l_, size=200000); e = (y / 2 - (100 - p)) * 100 / p
    m0 = 196 * (l_ * (1 - l_) / 200) ** 0.5 / (p / 100); m_each = 196 * np.sqrt(y / 200 * (1 - y / 200) / 200) / (p / 100)
    cover = float((np.abs(e - pi) <= m_each).mean()); cover0 = float((np.abs(e - pi) <= m0).mean())
    rows.append((pi, p, round(float(e.mean()), 2), round(m0, 1), round(100 * cover0, 1)))
    okc = okc and abs(float(e.mean()) - pi) < 0.15 and (l_ in (0.0, 1.0) or l_ * 200 < 12 or (1 - l_) * 200 < 12 or 0.93 < cover0 < 0.97)
h20 = {p: round(196 * (float(lam(20, p)) / 100 * (1 - float(lam(20, p)) / 100) / 200) ** 0.5 / (p / 100), 1) for p in (100, 50, 20)}
check('A3 the estimate is right on average, and "give or take" holds about 95 of 100 surveys: 200,000 surveys drawn with NumPy for each of nine '
      'settings (true share, chance, mean estimate, margin, percent of surveys within the margin): %s.  Help page 3\'s three margins for a true '
      'share of 20%%: %s' % (rows, h20), okc and h20 == {100: 5.5, 50: 13.6, 20: 25.4}
      and all(s_ in SRC for s_ in ['everyone gets the real question: give or take about 5.5', 'half get it (a coin): about 13.6', '1 person in 5 gets it: about 25.4',
                                   'Give or take is the margin of error: about 95 of 100']), (rows, h20))
check('A4 help page 2\'s example: 124 of 200 people say yes with a fair coin, so the estimate is (62%% - 50%%) / 50%% = %s%%; and at the start (a true '
      'share of 20%%, a fair coin) a person says yes with a chance of %s%%, and of the people who say yes %s%% have the trait'
      % (est(124, 50), lam(20, 50), fx(Fr(100 * 20) / lam(20, 50), 0)), est(124, 50) == 24 and lam(20, 50) == 60 and fx(Fr(100 * 20) / lam(20, 50), 0) == '33'
      and 'Suppose 124 people say yes.  Then about 24 of the yes' in SRC and 'and 24 of 100 is 24%.' in SRC
      and (int(G(fresh(seed=2), 'qyPi')), int(G(fresh(seed=2), 'qyP')), int(G(fresh(seed=2), 'qyView'))) == (20, 50, 0))

h = fresh(seed=6); badv = []
for x_ in range(0, 320):
    h.execute('qySetV(1, %d)' % x_); h.execute('qySetV(2, %d)' % x_)
    if (int(G(h, 'qyPi')), int(G(h, 'qyP'))) != (max(0, min(100, rnd0((x_ - 152) / 1.5))), 20 + 2 * max(0, min(40, rnd0((x_ - 152) / 3.75)))): badv.append(x_)
ends = []
for x_ in (152, 227, 302): h.execute('qySetV(1, %d)' % x_); h.execute('qySetV(2, %d)' % x_); ends.append((int(G(h, 'qyPi')), int(G(h, 'qyP'))))
check('A5 the two sliders: a finger at any x from 0 to 319 sets a true share from 0%% to 100%% and a chance of the real question from 20%% to 100%% in '
      'steps of 2; the ends and the middle give %s' % ends, not badv and ends == [(0, 20), (50, 60), (100, 100)], (badv[:3], ends))

badd = []
for sd_, pi, p, view in ((31, 20, 50, 0), (31, 20, 50, 1), (32, 0, 100, 0), (33, 100, 20, 1), (34, 63, 76, 0), (35, 7, 100, 1)):
    h = fresh(seed=sd_); setg(h, 'qyPi', float(pi)); setg(h, 'qyP', float(p)); setg(h, 'qyView', float(view)); h.execute('qyCount()'); U, W = FL(h, 'qyU'), FL(h, 'qyW')
    has = [u < pi / 100 for u in U]; says = [(w >= p / 100) or t_ for w, t_ in zip(W, has)]; y = sum(says)
    h.execute('qyDraw()'); pg = h.pages[-1]; t = alltext(pg)
    cells = sorted(((int(s.args[1]) - 36) // 8 * 20 + (int(s.args[0]) - 6) // 8, s.args[4]) for s in pg.shapes if s.cmd == 'RECT_P' and s.args[2] - s.args[0] == 6 and s.args[3] - s.args[1] == 6 and s.args[1] < 120)
    want_c = [(i, (BLUE if says[i] else GRID_) if view == 0 else (RED_ if has[i] else GRID_)) for i in range(200)]
    knobs = sorted((int(s.args[1]) + 5, int(s.args[0]) + 3) for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == GRN_ and s.args[2] - s.args[0] == 6 and s.args[3] - s.args[1] == 12)
    l_ = lam(pi, p)
    want_t = ['Said yes: %d (%s%%)' % (y, fx(Fr(y, 2), 1)), 'Have the trait: %d' % sum(has) if view else 'Have the trait: hidden', 'Estimate: %s%%' % fx(est(y, p), 1),
              'Give or take: %s' % fx(mar(y, p), 1), 'The true share: %d%%' % pi, 'True share: %d%%' % pi, 'Real question: %d%% of people' % p,
              'Estimate: (%s%% %s %d%%) / %d%% = %s%%' % (fx(Fr(y, 2), 1), MINUS, 100 - p, p, fx(est(y, p), 1)),
              ('Of the people who say yes, about %s%% have the trait.' % fx(Fr(100 * pi) / l_, 0)) if l_ > 0 else 'With these two settings nobody says yes.',
              'Red: has the trait.  The researcher never sees this.' if view else 'Blue: said yes.  Nobody can tell why a person said yes.']
    menu = [s_.menu for s_ in h.screens if s_.menu][-1] if any(s_.menu for s_ in h.screens) else None
    ok = cells == want_c and knobs == [(132, rnd0(152 + 1.5 * pi)), (150, rnd0(152 + 3.75 * (p - 20) / 2))] and all(w_ in t for w_ in want_t)
    if not ok: badd.append((sd_, pi, p, view, [w_ for w_ in want_t if w_ not in t], cells[:2], knobs))
check('A6 the survey\'s page as drawn, for six cases: 200 squares, 20 across and 10 down, blue for a person who said yes in the view of the answers '
      'and red for a person with the trait in the view of the truth; the people who said yes; the people with the trait, or "hidden" in the view '
      'of the answers; the estimate and its margin; the two knobs; the estimate\'s arithmetic in one line; and of the people who say yes, the share '
      'with the trait, or, with a true share of 0%% and the real question to everyone, the sentence that nobody says yes', not badd, badd[:1])

h = fresh(seed=41); rep = _random.Random(); okm = True; badh = []
for pi, p in ((20, 50), (20, 100), (20, 20), (60, 34), (0, 100)):
    setg(h, 'qyPi', float(pi)); setg(h, 'qyP', float(p)); rep.setstate(h.rng.getstate()); h.execute('qyMany()'); l_ = float(lam(pi, p)) / 100
    es = [float((Fr(sum(1 for _j in range(200) if rep.random() < l_), 2) - (100 - p)) * 100 / p) for _i in range(100)]
    okm = okm and max(abs(a - b) for a, b in zip(FL(h, 'qyEs'), es)) < 1e-9 and (int(G(h, 'qyNS')), int(G(h, 'qyMPi')), int(G(h, 'qyMP'))) == (100, pi, p)
    h.execute('qyManyDraw()'); pg = h.pages[-1]; t = alltext(pg); m0 = 196 * (l_ * (1 - l_) / 200) ** 0.5 / (p / 100)
    bins = [sum(1 for e in es if max(1, min(16, int(math.floor((e - pi + 32) / 4)) + 1)) == b) for b in range(1, 17)]; top = max(bins)
    bars = sorted([int(a) for a in s.args[:4]] for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == BLUE and s.args[5] == BLUE)
    want_b = sorted([24 + 17 * b, 148 - max(1, rnd0(100 * bins[b] / top)), 38 + 17 * b, 148] for b in range(16) if bins[b] > 0)
    dx = rnd0(min(142, m0 * 17 / 4)); within = sum(1 for e in es if abs(e - pi) <= m0)
    want_t = ['True share %d%%, real question to %d%% of people.' % (pi, p), 'Mean of the 100 estimates: %s%%.' % fx(sum(es) / 100, 1),
              'Give or take %s (the orange lines) holds %d of 100.' % (fx(m0, 1), within), '32 below', 'the truth', '32 above']
    ok = bars == want_b and sorted(segs(pg, ORNG_)) == sorted([[159 - dx, 36, 159 - dx, 148], [159 + dx, 36, 159 + dx, 148]]) and len(segs(pg, GRN_)) == 14 and all(w_ in t for w_ in want_t)
    if not ok: badh.append((pi, p, [w_ for w_ in want_t if w_ not in t], bars[:2], want_b[:2], segs(pg, ORNG_)))
check('A7 the 100 surveys: qyMany leaves the estimates of an exact replica that uses the same random numbers, for five settings; and their page as '
      'drawn: 16 bars of 4 points each around the truth, each bar\'s height its count against the tallest; green dashes at the truth; an orange '
      'line at the truth less the margin and one at the truth plus the margin (17 pixels for 4 points); the mean of the 100 estimates; and how many '
      'of the 100 the margin holds', okm and not badh, (okm, badh[:1]))

# ================================================================ B. behaviour
print('=== B. behaviour')
QUIT = lambda h: (h.tap(*K6), h.choose(6))
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*K4), h.tap(80, 70), h.tap(230, 60), h.tap(100, 170), h.tap(60, 132), h.tap(60, 150)) + QUIT(h), seed=4)
dr = pages(h, 'qyDraw'); allt = [alltext(p) for p in dr]
check('B1 the opening page, then the survey with a true share of 20%% and a fair coin, in the view of the answers; New draws two hundred new people '
      'with a note; the empty soft key and taps on the squares, on the numbers, on the lines and on the two sliders\' labels do nothing (%s)' % res_,
      'True share: 20%' in allt[0] and 'Real question: 50% of people' in allt[0] and 'Have the trait: hidden' in allt[0] and any('Two hundred new people.' in t for t in allt)
      and (int(G(h, 'qyPi')), int(G(h, 'qyP')), int(G(h, 'qyView'))) == (20, 50, 0) and bool(pages(h, 'qyWelcome')) and not err
      and res_ == 'RRLab: %d of 200 said yes; estimate %s%%, give or take %s; see RR_VALS' % (int(G(h, 'qyYes')), fx(est(int(G(h, 'qyYes')), 50), 1), fx(mar(int(G(h, 'qyYes')), 50), 1)), (res_, err))
h0, r0_, e0 = run(lambda h: QUIT(h), seed=4); u0 = FL(h0, 'qyU') + FL(h0, 'qyW'); gs = []
h, res_, err = run(lambda h: (h.tap(302, 132), h.tap(152, 150)) + QUIT(h), seed=4); gs.append((int(G(h, 'qyPi')), int(G(h, 'qyP'))))
h, res_, err = run(lambda h: (h.drag([(182, 132), (200, 132), (227, 132)]), h.drag([(264, 150), (280, 150), (302, 150)])) + QUIT(h), seed=4); gs.append((int(G(h, 'qyPi')), int(G(h, 'qyP'))))
nfr = len(pages(h, 'qyDraw')); same = FL(h, 'qyU') + FL(h, 'qyW') == u0
check('B2 the sliders: a tap at the right end of the first and at the left end of the second leave a true share of 100%% and a chance of 20%%; a drag '
      'on each leaves 50%% and 100%%, with a new frame for each place of the finger (%d frames) and the same 200 people; with the real question to '
      'everyone the people who say yes are the people with the trait (%s)' % (nfr, gs), gs == [(100, 20), (50, 100)] and nfr >= 6 and same
      and int(G(h, 'qyYes')) == int(G(h, 'qyTr')) and not err, (gs, nfr, err))
h, res_, err = run(lambda h: (h.tap(*K2), h.tap(*K2), h.tap(*K2)) + QUIT(h), seed=4); vt = [alltext(p) for p in pages(h, 'qyDraw')]
menus = [tuple(s_.menu) for s_ in h.screens if s_.menu]
check('B3 Truth shows who has the trait, in red, with their count, and its soft key then reads Said; Said goes back to the answers',
      'Have the trait: hidden' in vt[0] and any(t.startswith('Have the trait: ') and t != 'Have the trait: hidden' for t in vt[1]) and 'Have the trait: hidden' in vt[2]
      and ('New', 'Truth', 'Many', '', 'Help', 'Menu') in menus and ('New', 'Said', 'Many', '', 'Help', 'Menu') in menus and int(G(h, 'qyView')) == 1 and not err, (err, menus[:3]))
h, res_, err = run(lambda h: (h.tap(*K3), h.tap(*K2), h.tap(*K4), h.tap(160, 100), h.tap(250, 132), h.tap(*K3), h.tap(*K3)) + QUIT(h), seed=4); e1 = FL(h, 'qyEs'); md1 = len(pages(h, 'qyManyDraw'))
h2, res2, err2 = run(lambda h: (h.tap(*K3), h.tap(*K1), h.press('Esc'), h.tap(302, 150), h.tap(*K3)) + QUIT(h), seed=4); e2 = FL(h2, 'qyEs')
mt = [alltext(p) for p in pages(h2, 'qyManyDraw')]
check('B4 Many draws the 100 surveys and opens their page, where the two empty soft keys, a tap on the bars and a tap where the survey\'s slider '
      'would be do nothing; Survey goes back, and Many again shows the same 100 surveys; Again draws 100 new surveys with a note; the Esc key goes '
      'back to the survey; and after a slider has moved, Many draws the 100 surveys again with the new setting',
      len(e1) == 100 and md1 >= 6 and int(G(h, 'qyPi')) == 20 and len(e2) == 100 and e2 != e1 and any('One hundred new surveys.' in t for t in mt)
      and 'True share 20%, real question to 50% of people.' in mt[0] and 'True share 20%, real question to 100% of people.' in mt[-1] and int(G(h2, 'qyMP')) == 100
      and not err and not err2, (md1, err, err2, mt[-1][-4:]))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(3), h.press('Enter'), h.choose(1),
                              h.press('Enter'), h.choose(5), h.press('Esc'), h.press('Enter'), h.choose(6)), seed=4)
check('B5 the menu: Esc closes it; Many surveys (2); The survey (3); New people (1) with its note; Help (5) and Esc; Quit (6) ends the program',
      len(pages(h, 'qyManyDraw')) >= 1 and any('Two hundred new people.' in alltext(p) for p in pages(h, 'qyDraw')) and int(G(h, 'qyPg')) == 1
      and res_.startswith('RRLab: ') and res_.endswith('; see RR_VALS') and not err, (res_, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.answer(CANCEL), h.press('Enter'), h.choose(4), h.answer([-1]), h.press('Enter'), h.choose(4), h.answer([0.5]),
                              h.press('Enter'), h.choose(4), h.answer([10000])) + QUIT(h), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B6 Settings: Cancel changes nothing; a seed of -1, 0.5 and 10,000 is refused, and the people stay', mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] * 3
      and int(G(h, 'qySeed')) == 0 and FL(h, 'qyU') + FL(h, 'qyW') == u0 and not err, (mb, err))


def seeded(h):
    h.tap(*K3); h.press('Enter'); h.choose(4); h.answer([42]); h.tap(*K3); h.tap(*K6); h.choose(6)


h1, r1_, e1_ = run(seeded, seed=1); h2, r2_, e2_ = run(seeded, seed=2); h3, r3_, e3_ = run(lambda h: (h.tap(*K3),) + QUIT(h), seed=1)
check('B7 the same seed (42) gives the same people and the same 100 surveys on two runs whose own seeds differ, with a note; with no seed they differ',
      FL(h1, 'qyU') == FL(h2, 'qyU') and FL(h1, 'qyEs') == FL(h2, 'qyEs') and FL(h1, 'qyEs') != FL(h3, 'qyEs') and r1_ == r2_
      and any('New people with the new seed.' in alltext(p) for p in pages(h1, 'qyDraw')) and not e1_ and not e2_, (r1_, r2_))
okh, hp_titles = True, []
for stop in range(1, 5):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 4 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'qyPgEnd' for t in alltext(p) if t.startswith('RRLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'qyDraw')) >= 2
    hp_titles = t_
check('B8 the four help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 4)
h, res_, err = run(lambda h: (h.tap(212, 132), h.tap(302, 150)) + QUIT(h), seed=6); tv = [float(x) for x in G(h, 'RR_VALS')]; y = int(G(h, 'qyYes'))
check('B9 RR_VALS holds the true share, the chance of the real question, the people who said yes, the estimate and its margin (%s); the program '
      'returns "%s"' % (tv, res_), tv[:3] == [40.0, 100.0, float(y)] and abs(tv[3] - float(est(y, 100))) < 0.051 and abs(tv[4] - mar(y, 100)) < 0.051
      and res_ == 'RRLab: %d of 200 said yes; estimate %s%%, give or take %s; see RR_VALS' % (y, fx(est(y, 100), 1), fx(mar(y, 100), 1)), (tv, res_))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
for pi, p, view in ((100, 100, 1), (0, 20, 0), (0, 100, 0), (100, 20, 1), (50, 20, 0)):
    setg(hw, 'qyPi', float(pi)); setg(hw, 'qyP', float(p)); setg(hw, 'qyView', float(view)); hw.execute('qyCount()'); hw.execute('qyDraw()')
setg(hw, 'qyYes', 100.0); setg(hw, 'qyP', 20.0); setg(hw, 'qyPi', 100.0)
for nt_ in ('', 'The seed could not be set, so the people are new ones.', 'Two hundred new people.'):
    setg(hw, 'qyNote', nt_); hw.execute('qyDraw()')
hw.execute('qyMany()'); setg(hw, 'qyEs', [-150.5] * 100); setg(hw, 'qyMPi', 100.0); setg(hw, 'qyMP', 100.0)
for nt_ in ('', 'One hundred new surveys.'):
    setg(hw, 'qyNote', nt_); hw.execute('qyManyDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B10 the pages at their widest numbers were drawn (an estimate of %s150.0%% from 100 yes answers with the real question to 20%% of people; a '
      'mean of %s150.5%%): %d texts' % (MINUS, MINUS, len(wide_txt)), 'Estimate: %s150.0%%' % MINUS in wide_txt and 'Mean of the 100 estimates: %s150.5%%.' % MINUS in wide_txt
      and 'Estimate: (50.0%% %s 80%%) / 20%% = %s150.0%%' % (MINUS, MINUS) in wide_txt and 'True share 100%, real question to 100% of people.' in wide_txt, wide_txt[-6:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['RRLab'], (_cut, titles_))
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
    t_ = mm.strip('"').replace('" + qyMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, the most lines %d; and the %d '
      'different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('qy' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['RRLab: %s; points: you %s, the rule %s; see RR_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['RRLab: no plot guessed; see RR_VALS'] + ['RRLab: %s; %s points; average miss %s; see RR_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['RRLab: %d of 200 said yes; estimate %s%%, give or take %s; see RR_VALS' % (a_, b_, c_) for a_ in (0, 100, 200) for b_ in ('0.0', MINUS + '400.0', '125.0') for c_ in ('0.0', '34.6')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what RRLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with the widest numbers (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['New', 'Truth', 'Said', 'Many', 'Help', 'Menu', 'Again', 'Survey']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1965', '2024', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'RRLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('RRLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/RRLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



