#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_TankLab_beta_ver01.py -- checks TankLab beta ver01 (3 Dec 2026), a candidate: a game in which the student
guesses how many tanks a factory made from the serial numbers of a few captured tanks, beside the largest number seen,
m, and the rule m + m/k - 1 that statisticians used in World War II, with a page of many rounds at once that compares
three rules (the largest, twice the average, and the rule).

Roger, 3 Dec 2026, 07:40, of six games that show principles of statistics: "Shoot--lets do them all-a bit of history of
the serial number game would help"; 07:46, of the history's table: put the Allies' guess first, then the estimate from
the serial numbers, then what the German records said.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, LOCAL lines, the forms' number fields, the
     names (case_scan_v3 --strict, fleet_names_v2, and no name of TankLab's spelled like a word of any other program),
     every message box, every routine called, the helpers that are BenfordLab's word for word, and the history's
     numbers as Ruggles and Brodie (1947) print them (verify/round46/source_facts.json).
  A  arithmetic: the rule and the points against exact fractions; the averages that the help pages and the header claim
     (the largest's k(N + 1)/(k + 1), the rule's N, twice the average's N + 1) by counting every set of k numbers for
     small N; the sampler (k different numbers, sorted, every number equally likely); every text of a round's page
     worked from the round's own numbers; the page of many rounds' averages, SDs, shares and bars against Python.
  B  behaviour: every soft key and key of the main page, the guess's Cancel and its three refusals, the settings' Cancel
     and four refusals, the seed (the same game twice), the page of rounds with no round and with rounds, the page of
     many rounds with its keys, its form's Cancel and three refusals and Esc in the middle of the rounds, the menu with
     its Esc and every item, the seven help pages with Esc on each, TK_VALS and what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above and over the pages at their widest numbers;
     every text inside its width argument at the glyph widths measured on the Virtual Calculator; menu titles and items;
     the forms' labels and help lines; every message box in five lines (tools/msgbox_fit_v1.py) at its widest; what the
     program returns inside the Program Catalog's box at its widest; the soft keys; commas; tools/screen_text_v1.py.
  Z  the checked file: verify/round72/checked/TankLab_beta_ver01_checked.zip holds this source, Checked.

    python3 verify/verify_TankLab_beta_ver01.py            (a few minutes)
    python3 verify/verify_TankLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'TankLab_beta_ver01.txt')
NAME = 'TankLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round46', 'source_facts.json'), encoding='utf-8'))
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
    """an exact number's text as kqF writes it: rounded once to d decimals, a half away from zero, with commas; the
    minus sign that STRING writes"""
    q = Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fr) else Decimal(str(x))
    t = str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def es(x):
    """kqEs: a whole number as it is, any other with one decimal"""
    r1 = Fr(x).limit_denominator(10 ** 9)
    q = Decimal(r1.numerator) / Decimal(r1.denominator)
    if q.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP) % 1 == 0: return fx(r1, 0)
    return fx(r1, 1)


def pl(n, w): return '1 ' + w if n == 1 else fx(Fr(n), 0) + ' ' + w + 's'


def rule(m, k): return Fr(m) + Fr(m, k) - 1


def pts(e, n):
    v = 100 - 100 * abs(Fr(e) - n) / n
    return max(0, int((Decimal(v.numerator) / Decimal(v.denominator)).quantize(Decimal(1), rounding=ROUND_HALF_UP)))


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('kqInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of TankLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('TankLab()'); err = None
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

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names TankLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// TANKLAB - beta ver01' in SRC
      and '// beta ver01 (3 Dec 2026): first version.' in SRC and 'them all-a bit of history of the serial number game would help"' in SRC
      and 'verify_TankLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, kqGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT TankLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of TankLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the three INPUTs is a number field, {name,[0]} (%d fields: %s), each a local of its routine' % (len(fnames), fnames),
      len(forms) == 3 and fnames == ['guV', 'msN', 'msK', 'msR', 'seK', 'seLo', 'seHi', 'seS'] and
      all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'TankLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only TankLab() and TK_VALS are EXPORTed; the other %d routines begin with kq, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and TankLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['TK_VALS', 'TankLab'] and all(n.startswith('kq') for n in heads if n != 'TankLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout,
      (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'TankLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('tk_vals', 'tanklab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of TankLab\'s %d routines, %d variables of the file, TK_VALS and TankLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras (the prefix kq is in no other program)' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)),
      not theirs, theirs)
msgs = re.findall(r'kqMsg\((.*)\);', SRC)
check('S8 every message box but one is a refusal that says nothing was changed (%d of %d); the other says that no round has been played yet; '
      'MSGBOX is called only in kqMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),
      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 1 and any('No round has been played yet' in mm for mm in msgs)
      and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(kq[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('kq'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
bj = io.open(os.path.join('programs', 'BenfordLab_beta_ver01.txt'), encoding='utf-8').read()
diff_ = []
for nm in ['Cm', 'F', 'TW', 'Pl', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'PgEnd']:
    def body(src, pre):
        mm = re.search(r'\n' + pre + nm + r'\(.*?\nEND;', src, re.S)
        return mm.group(0) if mm else None
    a_, b_ = body(SRC, 'kq'), body(bj, 'bj')
    if a_ is None or b_ is None or a_.replace('kq', 'bj') != b_: diff_.append(nm)
check('S10 the helpers kqCm, kqF, kqTW, kqPl, kqDrain, kqAfter, kqWaitAny, kqMsg, kqBusy, kqPage, kqLn and kqPgEnd are BenfordLab\'s, word for '
      'word but the prefix (kqCm is the fleet\'s comma routine)', not diff_, diff_)
# the history, as Ruggles and Brodie print it (source_facts.json, read from the paper's pages 72, 78-83 and 89)
rb = FACTS['ruggles_brodie_1947']
row = lambda m_, a_, b_, c_, y_: ('kqLn("%s", %d, kqBLK);' % (m_, y_) in SRC and 'kqRt("%s", 150, %d, kqGRAY); kqRt("%d", 232, %d, kqMAG); kqRt("%d", 300, %d, kqBLK);'
                                  % (commas(str(a_)), y_, b_, y_, c_, y_) in SRC)
hist_ok = (row('June 1940', rb['june1940']['allied'], rb['june1940']['serial'], rb['june1940']['speer'], 74)
           and row('June 1941', rb['june1941']['allied'], rb['june1941']['serial'], rb['june1941']['speer'], 87)
           and row('August 1942', rb['aug1942']['allied'], rb['aug1942']['serial'], rb['aug1942']['speer'], 100)
           and 'kqRt("Allied", 150, 46, kqGRAY); kqRt("Serial-number", 232, 46, kqMAG); kqRt("German", 300, 46, kqBLK);' in SRC
           and all(s_ in SRC for s_ in ['of two captured tanks gave %d a month for February 1944,' % rb['panther_feb1944']['estimate'],
                                        'records said %d (p. 83).' % rb['panther_feb1944']['actual'],
                                        'highest mold number was %d, with gaps of about %d between' % (rb['molds']['highest'], rb['molds']['gap']),
                                        'so they estimated about %d molds.' % rb['molds']['estimate'],
                                        'combined views of the American', '(Ruggles and Brodie, 1947, p. 89)',
                                        'For tanks they gathered about 1,200 chassis', 'studied the markings on captured German',
                                        'American Statistical Association 42, 72" + kqMn + "91.']))
check('S11 help page 3 gives Ruggles and Brodie\'s table as source_facts.json records it from the paper\'s page 89 (June 1940: %d guessed, %d from '
      'the serial numbers, %d in the German records; June 1941: %d, %d, %d; August 1942: %d, %d, %d), in Roger\'s order (the Allied guess, the '
      'serial-number estimate, the German records), and the Panther (%d and %d, from two tanks) and the molds (%d and gaps of %d: %d) of pp. 82-83'
      % (rb['june1940']['allied'], rb['june1940']['serial'], rb['june1940']['speer'], rb['june1941']['allied'], rb['june1941']['serial'],
         rb['june1941']['speer'], rb['aug1942']['allied'], rb['aug1942']['serial'], rb['aug1942']['speer'], rb['panther_feb1944']['estimate'],
         rb['panther_feb1944']['actual'], rb['molds']['highest'], rb['molds']['gap'], rb['molds']['estimate']),
      hist_ok and rb['molds']['highest'] + rb['molds']['gap'] == rb['molds']['estimate'])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
bad = []
for mm_ in (5, 12, 99, 590, 1000, 9999, 10000):
    for kk in range(2, 11):
        v = h.execute('kqRule(%d,%d)' % (mm_, kk))
        if abs(Fr(v).limit_denominator(1000) - rule(mm_, kk)) > Fr(1, 10 ** 9): bad.append((mm_, kk, v))
check('A1 kqRule(m, k) is m + m/k - 1 exactly, for m from 5 to 10,000 and k from 2 to 10 (63 cases)', not bad, bad[:3])
bad = []
rng = random.Random(5)
for _ in range(400):
    n = rng.randint(10, 10000); e = rng.choice([rng.randint(1, 100000), n + rng.randint(-n // 2, n // 2), n]) + rng.choice([0, 0, Fr(1, 2), Fr(2, 3)])
    v = h.execute('kqPts(%s,%d)' % (repr(float(e)), n))
    if int(v) != pts(e, n): bad.append((e, n, v, pts(e, n)))
for e, n in ((Fr(1005, 10), 100), (Fr(995, 10), 100), (150, 100), (200, 100), (300, 100), (100, 100)):
    if int(h.execute('kqPts(%s,%d)' % (repr(float(e)), n))) != pts(e, n): bad.append((e, n))
check('A2 kqPts is 100 minus the percent off, rounded half away from zero, and never below 0: 400 random cases and the ends (0.5% off: 100 '
      'points by the half; 50%%: 50; 100%% and more: 0)', not bad and pts(Fr(1005, 10), 100) == 100 and pts(200, 100) == 0, bad[:3])
# the averages that the help pages and the header claim, by counting every set of k numbers from 1 to N
bad = []
for N in (10, 12, 17, 25):
    for k in (2, 3, 5):
        sets = list(itertools.combinations(range(1, N + 1), k))
        Em = sum(Fr(max(s_)) for s_ in sets) / len(sets)
        Er = sum(rule(max(s_), k) for s_ in sets) / len(sets)
        E2 = sum(Fr(2 * sum(s_), k) for s_ in sets) / len(sets)
        Pm = Fr(sum(1 for s_ in sets if max(s_) == N), len(sets))
        if not (Em == Fr(k * (N + 1), k + 1) and Er == N and E2 == N + 1 and Pm == Fr(k, N)): bad.append((N, k, Em, Er, E2, Pm))
check('A3 counting every set of k numbers from 1 to N (N = 10, 12, 17 and 25; k = 2, 3 and 5): the largest averages k(N + 1)/(k + 1), the rule '
      'averages exactly N, twice the average averages N + 1, and the largest is N in a share k/N of the sets, as the help pages and the header say',
      not bad, bad[:2])
e300 = Fr(5 * 301, 6)
check('A4 the help\'s numbers: for N = 300 and k = 5 the largest averages %s ("250.8"), %s below N ("about 49"); 590 + 590/5 - 1 = %s ("707")'
      % (fx(e300, 1), fx(300 - e300, 2), rule(590, 5)),
      fx(e300, 1) == '250.8' and round(float(300 - e300)) == 49 and rule(590, 5) == 707 == 590 + Fr(590 - 5, 5) and
      '"and k = 5, that is 250.8, about 49 below N."' in SRC and 'With m = 590 and k = 5: 590 + (590 " + kqMn + " 5)/5 = 590 + 117 = 707.' in SRC)
# the sampler
h = fresh(seed=7)
draws = [[int(v) for v in h.execute('kqDrawK(20,5)')] for _ in range(1500)]
okd = all(len(set(d)) == 5 and d == sorted(d) and 1 <= d[0] and d[-1] <= 20 for d in draws)
cnt = [sum(d.count(i) for d in draws) for i in range(1, 21)]
chi = SS.chisquare(cnt).pvalue
pmax = sum(1 for d in draws if d[-1] == 20) / len(draws)
small = [[int(v) for v in h.execute('kqDrawK(3,3)')] for _ in range(20)]
check('A5 kqDrawK(N, k) gives k different numbers from 1 to N, sorted (1,500 draws of 5 from 20, and 20 draws of all 3 from 3); each number turned '
      'up about equally often (chi-square p = %.3f) and the largest was N in %.3f of the draws (k/N = 0.25)' % (chi, pmax),
      okd and all(s_ == [1, 2, 3] for s_ in small) and chi > 0.001 and abs(pmax - 0.25) < 0.04, (cnt, pmax))


def round_texts(h):
    """the page of a finished round, as the program should write it from the round's own numbers"""
    N, S_, k = int(G(h, 'kqN')), [int(v) for v in G(h, 'kqS')], int(G(h, 'kqK'))
    g, m_ = int(G(h, 'kqG')), max(int(v) for v in G(h, 'kqS'))
    e = rule(m_, k)
    out = ['The factory made N = %s tanks (the red line).' % fx(Fr(N), 0)]
    if g == N: out.append('You guessed %s: exactly right, 100 points.' % fx(Fr(g), 0))
    elif abs(g - N) < N:
        out.append('You guessed %s: off by %s (%s%%), %s.' % (fx(Fr(g), 0), fx(Fr(abs(g - N)), 0), fx(Fr(100 * abs(g - N), N), 1), pl(pts(g, N), 'point')))
    else: out.append('You guessed %s: off by %s, %s.' % (fx(Fr(g), 0), fx(Fr(abs(g - N)), 0), pl(pts(g, N), 'point')))
    if m_ == N: out.append('Largest seen m = %s: exactly N this time.' % fx(Fr(m_), 0))
    else: out.append('Largest seen m = %s: %s too low (%s%%).' % (fx(Fr(m_), 0), fx(Fr(N - m_), 0), fx(Fr(100 * (N - m_), N), 1)))
    out.append('Rule m + (m %s k)/k = %s: off by %s, %s.' % (MINUS, es(e), es(abs(e - N)), pl(pts(e, N), 'point')))
    return out


bad, seen = [], 0
for sd in range(1, 61):
    hh = fresh(seed=sd)
    if sd % 3 == 0: setg(hh, 'kqK', float(2 + sd % 9)); setg(hh, 'kqLo', 10.0); setg(hh, 'kqHi', float(10 + 7 * sd)); hh.execute('kqNew()')
    m_ = max(int(v) for v in G(hh, 'kqS')); N = int(G(hh, 'kqN'))
    for gv in (m_, N, N + 3 * sd, 100000):
        setg(hh, 'kqG', float(gv)); setg(hh, 'kqSt', 2.0); setg(hh, 'kqR', 1.0)
        hh.screens.clear(); hh.pages.clear()
        hh.execute('kqDraw()')
        tx = alltext(hh.pages[-1])
        want = round_texts(hh)
        seen += 1
        if not all(w_ in tx for w_ in want): bad.append((sd, gv, [w_ for w_ in want if w_ not in tx], tx[-6:]))
check('A6 every line of a finished round\'s page is worked out right from the round\'s own N, captures, k and guess (%d pages: 60 rounds, k from 2 '
      'to 10, the guess at m, at N, above N and at 100,000; exact fractions, rounded once)' % seen, not bad, bad[:2])
# the page of many rounds: the averages, SDs and shares below N, and the bars
hm = fresh(seed=3)
setg(hm, 'kqMR', 300.0)
hm.execute('kqManyRun()')
V = [[float(v) for v in G(hm, n_)] for n_ in ('kqV1', 'kqV2', 'kqV3')]
bad = []
for vv in V:
    st_ = [float(x) for x in hm.execute('kqStat({%s})' % ','.join(repr(x) for x in vv))]
    want = [statistics.mean(vv), statistics.stdev(vv), 100 * sum(1 for x in vv if x < 300) / len(vv)]
    if any(abs(a - b) > 1e-9 * max(1, abs(b)) for a, b in zip(st_, want)): bad.append((st_, want))
okv = (len(V[0]) == 300 and int(G(hm, 'kqMP')) == 300 and all(x <= 300 for x in V[0])
       and all(abs(c - (a + a / 5 - 1)) < 1e-9 for a, c in zip(V[0], V[2])))
top = 400.0
tall = int(hm.execute('kqTall({%s},%r)' % (','.join(repr(x) for x in V[1]), top)))
bins = [0] * 48
for x in V[1]: bins[min(47, int(48 * x / top))] += 1
check('A7 many rounds (300 of N = 300, k = 5): every largest is at most N and every rule is its largest + largest/5 - 1; kqStat gives each '
      'rule\'s average, SD (n - 1) and share below N as Python does; kqTall counts the 48 bars as Python does (tallest %d)' % tall,
      okv and not bad and tall == max(bins), (okv, bad[:2], tall, max(bins)))

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run(lambda h: (h.tap(*K2), h.answer([None])), seed=4)
dr = pages(h, 'kqDraw')
check('B1 the opening page, then round 1: k = 5 tanks on the line, "Tap Guess"; Guess with the form\'s value (m) finishes the round, scores it, '
      'and the title says round 1 both times', len(dr) >= 2 and 'TankLab: round 1' in alltext(dr[0]) and 'TankLab: round 1' in alltext(dr[1])
      and any(t.startswith('How many tanks did the factory make?') for t in alltext(dr[0])) and any(t.startswith('Points after 1 round:') for t in alltext(dr[1]))
      and int(G(h, 'kqR')) == 1 and not err, (err, [alltext(p)[:4] for p in dr[:2]]))
h, res, err = run(lambda h: (h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([0.5 + 600]), h.tap(*K2), h.answer([1]),
                             h.tap(*K2), h.answer([100001])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B2 the guess\'s Cancel and its three refusals (not a whole number, below m, above 100,000) change nothing: no round is scored, each refusal '
      'is one box that says nothing was changed', int(G(h, 'kqR')) == 0 and int(G(h, 'kqSt')) == 1 and len(mb) == 3
      and mb[0].startswith('Tanks are counted in whole numbers') and mb[1].startswith('You captured tank ') and mb[2].startswith('Your guess must be at most 100,000')
      and all('Nothing was changed' in x for x in mb), mb)
h, res, err = run(lambda h: (h.tap(*K2), h.answer([None]), h.tap(*K2), h.tap(*K1), h.tap(*K1)), seed=4)
nt = [t for p in pages(h, 'kqDraw') for t in alltext(p) if t.startswith('This round is over') or t.startswith('The last round was skipped')]
check('B3 Guess on a finished round says that the round is over; New on a finished round starts the next; New on an unfinished round skips it, '
      'unscored, with a note (%s)' % nt, nt == ['This round is over: tap New for the next one.', 'The last round was skipped and not scored.']
      and int(G(h, 'kqR')) == 1, nt)
h, res, err = run(lambda h: (h.tap(*K3),), seed=4)
check('B4 Rounds before any round is finished: one box that says so, and back to the main page',
      [m_.text for m_ in h.msgboxes] == ['No round has been played yet: tap Guess on the main page to finish the first one.'] and not err)
def three(h):
    for _ in range(3):
        h.tap(*K2); h.answer([None]); h.tap(*K1)
    h.tap(*K3); h.press('Enter')


h, res, err = run(three, seed=9)
rp = [p for p in h.pages if p.func == 'kqPgEnd' and 'Your rounds: how far off, as % of N' in alltext(p)]
eg, em, er = ([float(x) for x in G(h, n_)] for n_ in ('kqEg', 'kqEm', 'kqEr'))
want = ['You: ' + ('+' if round(statistics.mean(eg), 1) > 0 else '') + fx(statistics.mean(eg), 1) + '%, ' + fx(statistics.mean(abs(x) for x in eg), 1) + '%',
        'Largest seen: ' + fx(statistics.mean(em), 1) + '%, ' + fx(statistics.mean(abs(x) for x in em), 1) + '%']
check('B5 after 3 rounds the page of rounds shows three rows of dots and the averages (the error with its sign, then its size), worked out '
      'right; every largest is too low or exactly N', len(rp) == 1 and all(w_ in alltext(rp[0]) for w_ in want) and len(eg) == 3 and all(x <= 0 for x in em),
      (alltext(rp[0]) if rp else None, want))
h, res, err = run(lambda h: (h.press('Enter'), h.choose(5), h.answer(CANCEL), h.press('Enter'), h.choose(5), h.answer([1, None, None, None]),
                             h.press('Enter'), h.choose(5), h.answer([None, 9, None, None]), h.press('Enter'), h.choose(5), h.answer([None, 500, 500, None]),
                             h.press('Enter'), h.choose(5), h.answer([None, None, None, 0.5])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B6 the settings\' Cancel and four refusals (k, the least N, the most N not above the least, the seed) change nothing and start no new game',
      len(mb) == 4 and [x.split(' must')[0] for x in mb] == ['The tanks seen, k,', 'The least N', 'The most N', 'The seed'] and
      all('nothing was changed' in x for x in mb) and (G(h, 'kqK'), G(h, 'kqLo'), G(h, 'kqHi'), G(h, 'kqSeed')) == (5, 100, 1000, 0), mb)


def seeded(h):
    h.press('Enter'); h.choose(5); h.answer([3, 50, 60, 42])
    for _ in range(3): h.tap(*K2); h.answer([None]); h.tap(*K1)


h1, r1, e1 = run(seeded, seed=1)
h2, r2, e2 = run(seeded, seed=2)
caps = lambda h: [tuple(t for t in alltext(p) if t != 'A new game with the new settings.') for p in pages(h, 'kqDraw') if 'Tanks are numbered 1 to N; N is from 50 to 60.' in alltext(p)]
check('B7 new settings (k = 3, N from 50 to 60, seed 42) start a new game with a note, and the same seed gives the same game on two runs whose '
      'own seeds differ (%d pages alike)' % len(caps(h1)), caps(h1) == caps(h2) and len(caps(h1)) >= 6 and
      any('A new game with the new settings.' in alltext(p) for p in pages(h1, 'kqDraw')) and int(G(h1, 'kqK')) == 3, (caps(h1)[:2], caps(h2)[:2]))
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([9, None, None]), h.tap(*K2), h.answer([None, 11, None]),
                             h.tap(*K2), h.answer([None, None, 99]), h.tap(*K2), h.answer([50, 2, 100]), h.press('Enter'), h.tap(*K5), h.press('Esc'),
                             h.press('Esc')), seed=4)
mp = pages(h, 'kqManyDraw')
mb = [m_.text for m_ in h.msgboxes]
check('B8 Many plays 1,000 rounds and draws its page; Set\'s Cancel and three refusals (N, k, the rounds) change nothing; Set with N = 50, k = 2 '
      'and 100 rounds plays them; Enter plays again; Help and Esc come back to it; Esc goes back to the main page (%d pages of many rounds)' % len(mp),
      len(mb) == 3 and all('nothing was changed' in x for x in mb) and 'Many rounds: N = 300, k = 5' in alltext(mp[0]) and
      any('Many rounds: N = 50, k = 2' in alltext(p) for p in mp) and int(G(h, 'kqMR')) == 100 and len(mp) >= 5 and not err,
      (mb, [alltext(p)[:2] for p in mp]))


def stopper(h):
    h.tap(*K4)
    h.press('Esc', anytime=True)


h, res, err = run(stopper, seed=4)
mp = pages(h, 'kqManyDraw')
check('B9 Esc in the middle of many rounds stops them after a hundred or more, and the page says how many of how many were played (%s)'
      % (alltext(mp[0])[1] if mp else None), bool(mp) and 100 <= int(G(h, 'kqMP')) < 1000 and '(stopped)' in alltext(mp[0])[1], [alltext(p)[:2] for p in mp])
h, res, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(7), h.press('Enter'), h.press('Esc'),
                             h.press('Enter'), h.choose(6), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(2), h.answer([None]),
                             h.press('Enter'), h.choose(3), h.press('Enter'), h.press('Enter'), h.choose(8)), seed=4)
ttl = [p for p in h.pages if p.func == 'kqPgEnd' and any('TankLab help' in t for t in alltext(p))]
check('B10 the menu: Esc closes it and changes nothing; Help (item 7) and Esc on its first page; Start a new game (6) with its note; New round '
      '(1); Guess N (2); Your rounds so far (3); Quit (8) ends the program, which returns its line',
      len(ttl) == 2 and any('A new game: no rounds and no points yet.' in alltext(p) for p in pages(h, 'kqDraw')) and int(G(h, 'kqR')) == 1
      and res is not None and res.startswith('TankLab: 1 round;') and not err, (res, err, len(ttl)))
hp_titles, okh = [], True
for stop in range(1, 8):
    h, res, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 7 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'kqPgEnd' for t in alltext(p) if t.startswith('TankLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'kqDraw')) >= 2
    hp_titles = t_
check('B11 the seven help pages, in order, each left by Esc back to the main page (7 runs): %s' % hp_titles, okh and len(hp_titles) == 7)
h, res, err = run(lambda h: (h.tap(*K2), h.answer([None]), h.tap(*K1), h.tap(*K2), h.answer([2000])), seed=6)
tv = [float(x) for x in G(h, 'TK_VALS')]
check('B12 TK_VALS holds the rounds played, your points, the rule\'s points, and the last N, guess and rule (%s), and the program returns "TankLab: '
      '2 rounds; points: you ..., the rule ...; see TK_VALS"' % tv,
      len(tv) == 6 and tv[0] == 2 and tv[1] == G(h, 'kqPY') and tv[2] == G(h, 'kqPR') and tv[3] == G(h, 'kqN') and tv[4] == 2000
      and res == 'TankLab: 2 rounds; points: you %s, the rule %s; see TK_VALS' % (fx(Fr(int(tv[1])), 0), fx(Fr(int(tv[2])), 0)), (tv, res))
lens = [len(G(h, n_)) for n_ in ('kqV1', 'kqV2', 'kqV3')]
check('B13 at Quit the lists of many rounds are let go ({0} each), so the file keeps no thousands of values', lens == [1, 1, 1], lens)

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
setg(hw, 'kqK', 10.0); setg(hw, 'kqLo', 9999.0); setg(hw, 'kqHi', 10000.0)
for N_, S_, g in ((10000, [9990 + i for i in range(10)], 100000), (9999, [1, 2, 3, 4, 5, 6, 7, 8, 9, 9999], 9999), (10000, [1000 * i for i in range(1, 11)], 19999)):
    setg(hw, 'kqN', float(N_)); setg(hw, 'kqS', [float(x) for x in S_]); setg(hw, 'kqM', float(max(S_))); setg(hw, 'kqE', float(rule(max(S_), 10)))
    for st in (1.0, 2.0):
        setg(hw, 'kqG', float(g)); setg(hw, 'kqSt', st); setg(hw, 'kqR', 99999.0); setg(hw, 'kqPY', 9999900.0); setg(hw, 'kqPR', 9999900.0)
        hw.execute('kqDraw()')
setg(hw, 'kqK', 2.0); setg(hw, 'kqLo', 10.0); setg(hw, 'kqHi', 10000.0)
setg(hw, 'kqN', 10000.0); setg(hw, 'kqS', [9998.0, 9999.0]); setg(hw, 'kqM', 9999.0); setg(hw, 'kqE', float(rule(9999, 2))); setg(hw, 'kqG', 99999.0); setg(hw, 'kqSt', 2.0)
hw.execute('kqDraw()')
setg(hw, 'kqN', 10.0); setg(hw, 'kqS', [1.0, 3.0]); setg(hw, 'kqM', 3.0); setg(hw, 'kqE', float(rule(3, 2))); setg(hw, 'kqG', 9999.0)
hw.execute('kqDraw()')
setg(hw, 'kqMNt', 10000.0); setg(hw, 'kqMK', 2.0); setg(hw, 'kqMR', 2000.0); setg(hw, 'kqMP', 1999.0)
setg(hw, 'kqV1', [10000.0, 1.0, 5000.5]); setg(hw, 'kqV2', [19999.0, 3.0, 10000.5]); setg(hw, 'kqV3', [14998.5, 0.5, 7499.75])
hw.execute('kqManyDraw()')
setg(hw, 'kqEg', [99900.0, -0.5, 12.3]); setg(hw, 'kqEm', [-99.9, -0.1, 0.0]); setg(hw, 'kqEr', [-99.85, 50.0, -12.25]); setg(hw, 'kqR', 150.0)
hw.press('Enter'); hw.execute('kqRounds()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B14 the pages at their widest numbers were drawn (round pages of N = 10,000 and k = 10 with 99,999 rounds, guesses of 100,000 and 99,999, a '
      'rule of 14,997.5; many rounds of N = 10,000; rounds averages of +33,304.0%%): %d texts' % len(wide_txt),
      any(t.startswith('You guessed 100,000: off by 90,000, 0 points.') for t in wide_txt) and any('14,997.5' in t for t in wide_txt),
      [t for t in wide_txt if t.startswith('You guessed') or t.startswith('Rule')])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['TankLab'], (_cut, titles_))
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
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 3, (longi, labs, helps, ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"')
    t_ = re.sub(r'" \+ kqF\(kqM, 0\) \+ "', '10,000', t_)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, with m at its widest '
      '(10,000), the most lines %d; and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('kq' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['TankLab: %s; points: you %s, the rule %s; see TK_VALS' % (pl(r_, 'round'), fx(Fr(p_), 0), fx(Fr(q_), 0))
         for r_ in (0, 1, 2, 99999, 999999) for p_ in (0, 1, 100, 9999900, 99999900) for q_ in (0, 1, 9999900, 99999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what TankLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns of '
      'the runs and %d built at their widest (up to 999,999 rounds and 99,999,900 points; the most lines %d)' % (len(RETS), len(sweep),
                                                                                                                   len(returned_lines(NAME, longest))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['New', 'Guess', 'Rounds', 'Many', 'Help', 'Menu', 'Again', 'Set', 'Back']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_),
      labels_)
st = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st.stdout.strip().split('\n')[-1][:120], st.returncode == 0 and 'against the rules: 0' in st.stdout, st.stdout[-400:])
years = {'1940', '1941', '1942', '1943', '1944', '1947', '2011', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'TankLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('TankLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/TankLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
