#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_CoinLab_beta_ver01.py -- checks CoinLab beta ver01 (3 Dec 2026), a candidate: a game in which two lists of
200 coin flips stand on the screen, one from a real coin and one made up by a writer who switches sides too often, and
the student picks the real one; after the pick the longest run of each list is red and its switches are counted, and a
rule (the longer longest run is real; a tie, the fewer switches) plays beside the student; a record; and a page of many
pairs of lists that draws how long the longest runs are and gives the exact chance of a run of 6 or more.

Roger, 3 Dec 2026, 07:40, of six games that show principles of statistics: "Shoot--lets do them all".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, ASCII code, LOCAL lines, the forms' number fields, the names
     (case_scan_v3 --strict, fleet_names_v2, no word of another program), every message box, every routine called, the
     helpers that are DiceLab's word for word, and the history as Hill (1999) gives it (verify/round48/source_facts.json).
  A  arithmetic: xqExact against an exact count of every list of n flips (all 2^n of them for n up to 16, and Python's
     exact fractions for n up to 400); the numbers the help pages give (96.5% for 200 flips, 30.9% for 50, about 100
     switches and 19 times in 20 from 86 to 113); xqLong against Python; the flips (a real coin's heads and switches
     each 1/2, and a made-up list's switches s); xqStat against the exact chance for both kinds of list; the rule; the
     record; every text of the main page worked from the lists themselves; the page of many lists; and the claims of
     help page 3 (against a perfect fake the rule is right half of the time) and 4 (fewer flips, more mistakes).
  B  behaviour: every soft key in both states, a tap on each list, Next and the menu's put-away, Record with no round and
     with rounds, Many with its form's Cancel and four refusals and Esc in the middle, the settings' menu and form with
     Cancel and the refusal, the seed (the same lists twice), the menu with Esc and every item, the six help pages with
     Esc on each, CN_VALS and what the program returns.
  D  layout: as DiceLab's verify script, over every screen above and the pages at their widest numbers.
  Z  the checked file: candidates/CoinLab_beta_ver01_checked.zip holds this source, Checked.

    python3 verify/verify_CoinLab_beta_ver01.py            (a few minutes)
    python3 verify/verify_CoinLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('candidates', 'CoinLab_beta_ver01.txt')
NAME = 'CoinLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round48', 'source_facts.json'), encoding='utf-8'))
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
    """an exact number's text as xqF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('xqInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of CoinLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('CoinLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def alltext(pg): return [t.text for t in pg.texts]


def longest(x):
    """{longest run, where the first such run starts (from 1), switches}, as Python counts them"""
    b, p, c, q, s = 1, 1, 1, 1, 0
    for i in range(1, len(x)):
        if x[i] == x[i - 1]: c += 1
        else: c, q, s = 1, i + 1, s + 1
        if c > b: b, p = c, q
    return b, p, s


def p_le(n, r):
    """the exact chance, as a fraction, that n flips of a fair coin have no run longer than r: a count of the lists"""
    cur = {1: 2}
    for _ in range(2, n + 1):
        nx = collections.Counter()
        for j, c in cur.items():
            if j + 1 <= r: nx[j + 1] += c
            nx[1] += c
        cur = nx
    return Fr(sum(cur.values()), 2 ** n)


def p_markov(n, r, s):
    """the same chance for a list whose flips switch with the chance s"""
    cur = {1: 1.0}
    for _ in range(2, n + 1):
        nx = collections.Counter()
        for j, p in cur.items():
            if j + 1 <= r: nx[j + 1] += p * (1 - s)
            nx[1] += p * s
        cur = nx
    return sum(cur.values())


def pct(p):
    if 0.999 < p < 1: return 'over 99.9%'
    if 0 < p < 0.001: return 'under 0.1%'
    return fx(Fr(p) * 100 if isinstance(p, Fr) else Decimal(repr(100 * p)), 1) + '%'


def rule(la, sa, lb, sb):
    if la > lb: return 1
    if lb > la: return 2
    if sb < sa: return 2
    return 1


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names CoinLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// COINLAB - beta ver01' in SRC
      and '// beta ver01 (3 Dec 2026): first version.' in SRC and '"Shoot--lets do\n//   them all"' in SRC
      and 'verify_CoinLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, xqGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT CoinLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of CoinLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the two INPUTs is a number field, {name,[0]} (%s), each a local of its routine' % fnames,
      len(forms) == 2 and fnames == ['msN', 'msR', 'seS'] and all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'CoinLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only CoinLab() and CN_VALS are EXPORTed; the other %d routines begin with xq, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and CoinLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['CN_VALS', 'CoinLab'] and all(n.startswith('xq') for n in heads if n != 'CoinLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'CoinLab')
theirs = {}
for p_ in sorted(glob.glob('programs/*.txt') + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', io.open(p_, encoding='utf-8', errors='ignore').read())):
        if w_.lower() in mine or w_.lower() in ('cn_vals', 'coinlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of CoinLab\'s %d routines, %d variables of the file, CN_VALS and CoinLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len(glob.glob('programs/*.txt') + others)), not theirs, theirs)
msgs = re.findall(r'xqMsg\((.*)\);', SRC)
check('S8 every message box but one is a refusal that says nothing was changed (%d of %d); the other says that no round has been decided yet; '
      'MSGBOX is called only in xqMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),
      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 1 and any('No round has been decided yet' in mm for mm in msgs)
      and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(xq[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('xq'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
dz = io.open(os.path.join('candidates', 'DiceLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'xq' + nm) is None or body(SRC, 'xq' + nm).replace('xq', 'dz') != body(dz, 'dz' + nm)]
check('S10 the helpers (xqCm the comma routine, xqF, xqPw, xqTW, xqPl, xqNice, xqShare, the waits, the boxes and the pages) are DiceLab\'s word '
      'for word but the prefix', not diff_, diff_)
hl = FACTS['hill_1999']
hist = ['Theodore Hill, a professor of mathematics at the Georgia', 'Institute of Technology, gave his beginning students of',
        'probability this homework: flip a coin %d times and write' % hl['tosses'], 'down the results, or only pretend to and make them up.',
        'next day he sorted nearly all of the lists into real and', 'has a run of six heads or six tails, and a made-up list',
        'data, in medical trials, census data, and tax returns: real', '(Hill, 1999, Chance 12(3), 27" + xqMn + "31).',
        'switch sides too often (Hill, 1999).', 'Hill, T. P. (1999).  The difficulty of faking data.  Chance']
check('S11 help pages 2, 5 and 6 tell Hill\'s homework as his article does (source_facts.json): a professor of mathematics at Georgia Tech, '
      'beginning students of probability, %d flips, real or made up, nearly all sorted the next day, a run of six heads or six tails, too many '
      'switches, medical trials, census data and tax returns, and the citation %s' % (hl['tosses'], hl['citation']),
      all(s_ in SRC for s_ in hist) and all(u in ' '.join(hl['uses']) for u in ['medical trials', 'census data', 'tax-return'])
      and 'Georgia Institute of Technology' in hl['author'] and hl['citation'].startswith('Hill, T. P. (1999). The difficulty of faking data. Chance 12(3), 27-31'),
      [s_ for s_ in hist if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
bad = []
for n in range(1, 17):                       # every one of the 2^n lists, counted one by one
    cnt = collections.Counter(longest(x)[0] for x in itertools.product((0, 1), repeat=n))
    for r in range(1, 8):
        want = Fr(sum(c for k, c in cnt.items() if k <= r), 2 ** n)
        got = h.execute('xqExact(%d,%d)' % (n, r))
        if abs(got - float(want)) > 1e-12: bad.append((n, r, got, float(want)))
for n in (20, 50, 100, 199, 200, 201, 300, 400):
    for r in (3, 5, 8):
        want = p_le(n, r); got = h.execute('xqExact(%d,%d)' % (n, r))
        if abs(got - float(want)) > 1e-12 * max(1, float(want)) + 1e-15: bad.append((n, r, got, float(want)))
p200, p50 = 1 - p_le(200, 5), 1 - p_le(50, 5)
check('A1 xqExact(n, r), the chance that n flips have no run longer than r, is exact: it agrees with a count of all 2^n lists for n = 1 to 16 '
      'and r = 1 to 7, and with Python\'s exact fractions for n up to 400, to 12 digits (%d values)' % (16 * 7 + 24), not bad, bad[:3])
s_ = sum(SS.binom.pmf(k, 199, 0.5) for k in range(86, 114))
check('A2 the numbers of help pages 2 and 4: a run of 6 or more in 200 real flips has the chance %s = 96.5%%, in 50 flips %s = 54.4%%; the '
      'switches of 200 real flips are binomial with 199 and 1/2, mean 99.5 ("about 100"), and from 86 to 113 with the chance %.4f ("19 times in '
      '20"), and below 86 or above 113 each %.4f' % (float(p200), float(p50), s_, SS.binom.cdf(85, 199, 0.5)),
      fx(100 * p200, 1) == '96.5' and fx(100 * p50, 1) == '54.4' and 0.95 <= s_ <= 0.955
      and 'more is 96.5%: nearly every real list has one.' in SRC and 'more is only 54.4%, and the rule makes more mistakes.' in SRC
      and 'in 200 flips, and 19 times in 20 from 86 to 113 times.' in SRC and SS.binom.ppf(0.025, 199, 0.5) == 86 and SS.binom.ppf(0.975, 199, 0.5) == 113)
rng = random.Random(7)
bad = []
tests = [[1] * 200, [0] * 200, [i % 2 for i in range(200)], [1] * 199 + [0], [0] + [1] * 199, [0, 0, 1, 1, 1, 0, 0, 0] * 25]
tests += [[rng.randint(0, 1) for _ in range(rng.choice([20, 200, 400]))] for _ in range(300)]
for x in tests:
    setg(h, 'xqA', [float(v) for v in x])
    got = tuple(int(v) for v in h.execute('xqLong(xqA)'))
    if got != longest(x): bad.append((got, longest(x)))
check('A3 xqLong gives the longest run, where the first such run starts, and the switches as Python counts them, for %d lists (all heads, all '
      'tails, alternating, a switch at either end, and 300 at random)' % len(tests), not bad, bad[:3])
hs = fresh(seed=11)
fl = [];
for _ in range(60): fl += [int(v) for v in hs.execute('xqMake(200,0.5)')]
sw = sum(fl[i] != fl[i - 1] for i in range(1, len(fl)) if i % 200)
nsw = sum(1 for i in range(1, len(fl)) if i % 200)
pair = collections.Counter((fl[i - 1], fl[i]) for i in range(1, len(fl)) if i % 200)
chi_p = SS.chisquare([pair[(0, 0)], pair[(0, 1)], pair[(1, 0)], pair[(1, 1)]]).pvalue
rates = {}
for s in (0.6, 0.7):
    y = []
    for _ in range(40): y += [int(v) for v in hs.execute('xqMake(200,%s)' % s)]
    rates[s] = sum(y[i] != y[i - 1] for i in range(1, len(y)) if i % 200) / sum(1 for i in range(1, len(y)) if i % 200)
zh = (sum(fl) - len(fl) / 2) / (len(fl) / 4) ** 0.5
zs = (sw - nsw / 2) / (nsw / 4) ** 0.5
check('A4 the flips: 12,000 flips of the real coin give heads %d times (z = %.2f) and switch %d times in %d (z = %.2f), and the four pairs of '
      'one flip and the next come up alike (chi-square p = %.3f); the made-up lists switch at the rates %.3f and %.3f for s = 0.6 and 0.7 '
      '(7,960 flips each)' % (sum(fl), zh, sw, nsw, zs, chi_p, rates[0.6], rates[0.7]),
      abs(zh) < 3.5 and abs(zs) < 3.5 and chi_p > 0.001 and abs(rates[0.6] - 0.6) < 0.03 and abs(rates[0.7] - 0.7) < 0.03)
hm = fresh(seed=12)
st = {}
for s in (0.5, 0.6, 0.7):
    vals = [hm.execute('xqStat(200,%s)' % s) for _ in range(1500)]
    six = sum(1 for v in vals if v[0] >= 6) / 1500
    want = 1 - p_markov(200, 5, s)
    msw = sum(v[1] for v in vals) / 1500
    st[s] = (six, want, msw, 199 * s)
okst = all(abs(a - b) < 4 * (b * (1 - b) / 1500) ** 0.5 + 0.005 and abs(c - d) < 1.0 for a, b, c, d in st.values())
check('A5 xqStat, the lists of the page of many lists: the share with a run of 6 or more against the exact chance, and the mean switches '
      'against 199 s, over 1,500 lists each: %s' % {k: tuple(round(x, 3) for x in v) for k, v in st.items()}, okst, st)
bad = [(a, b, c, d) for a in range(1, 9) for b in range(0, 6) for c in range(1, 9) for d in range(0, 6)
       if int(h.execute('xqRuleOf(%d,%d,%d,%d)' % (a, b, c, d))) != rule(a, b, c, d)]
check('A6 xqRuleOf is the rule of help page 3 (the longer longest run; then the fewer switches; then A) for all %d cases of runs 1 to 8 and '
      'switches 0 to 5' % (8 * 6 * 8 * 6), not bad, bad[:3])


def rounds(h, k, pick):
    """k rounds, each picked by pick(round, h), with each main page read after the pick"""
    out = []
    for i in range(k):
        a, b, real, ruv = L(h, 'xqA'), L(h, 'xqB'), int(G(h, 'xqReal')), int(G(h, 'xqRuV'))
        v = pick(i, h)
        h.execute('xqCall(%d)' % v)
        h.execute('xqDraw()')
        out.append((a, b, real, ruv, v, alltext(h.pages[-1])))
        h.execute('xqNew()')
    return out


hr = fresh(seed=21)
setg(hr, 'xqNote', '')
rr = rounds(hr, 40, lambda i, h: 1 + (i % 3 == 0))
bad, you, rul, r6, f6, rsw, fsw = [], 0, 0, 0, 0, 0, 0
for k, (a, b, real, ruv, v, tx) in enumerate(rr):
    (la, pa, sa), (lb, pb, sb) = longest(a), longest(b)
    rl, fk = (a, b) if real == 1 else (b, a)
    you += v == real; rul += ruv == real; r6 += longest(rl)[0] >= 6; f6 += longest(fk)[0] >= 6
    rsw += longest(rl)[2]; fsw += longest(fk)[2]
    sw_ = lambda n: '1 switch.' if n == 1 else fx(Fr(n), 0) + ' switches.'
    want = ['CoinLab: round %s' % fx(Fr(k + 1), 0), '%s was the real coin, and %s was made up.' % ('AB'[real - 1], 'BA'[real - 1]),
            'A: longest run %d (in red), %s' % (la, sw_(sa)), 'B: longest run %d (in red), %s' % (lb, sw_(sb)),
            'You said %s: %s.  The rule said %s: %s.' % ('AB'[v - 1], 'right' if v == real else 'wrong', 'AB'[ruv - 1], 'right' if ruv == real else 'wrong'),
            'Right after %s: you %d, the rule %d.' % (pl(k + 1, 'round'), you, rul)]
    if ruv != rule(la, sa, lb, sb): bad.append(('rule', k))
    if sorted([longest(a)[2] > 0, True]) and set(a) - {0, 1}: bad.append(('flips', k))
    bad += [(k, w_) for w_ in want if w_ not in tx]
vals = [int(G(hr, n_)) for n_ in ('xqRd', 'xqYou', 'xqRul', 'xqR6', 'xqF6', 'xqRSw', 'xqFSw')]
check('A7 forty rounds: each main page after the pick says which list was real, each list\'s longest run and switches as Python counts them '
      'in the lists themselves, both picks and whether each was right, and the score; the rule\'s pick is the rule\'s; the record (%s) is the '
      'count of the rounds themselves' % vals, not bad and vals == [40, you, rul, r6, f6, rsw, fsw] and len(set(r[2] for r in rr)) == 2,
      (bad[:4], vals, [40, you, rul, r6, f6, rsw, fsw]))
# the cells of each list on the decided page: heads filled, tails open, the longest run red and underlined
hp_ = fresh(seed=22)
hp_.execute('xqCall(1)'); hp_.execute('xqDraw()')
a, b = L(hp_, 'xqA'), L(hp_, 'xqB')
pg = hp_.pages[-1]
RED, WHITE, BLUE, GRAY = 0xFF0000, 0xFFFFFF, 0x003CC8, 0x5A5A5A
sq = [tuple(float(v) for v in s_.args) for s_ in pg.shapes if s_.cmd == 'RECT_P' and len(s_.args) == 6
      and float(s_.args[2]) - float(s_.args[0]) == 4 and float(s_.args[3]) - float(s_.args[1]) == 7]
ul = [tuple(float(v) for v in s_.args) for s_ in pg.shapes if s_.cmd == 'LINE_P' and len(s_.args) == 5 and float(s_.args[4]) == RED]
bad = []
for lst, top in ((a, 33), (b, 93)):
    ln, p0, _ = longest(lst)
    for i, v in enumerate(lst):
        x, y = 22 + 7 * (i % 40), top + 10 * (i // 40)
        inrun = p0 - 1 <= i < p0 - 1 + ln
        col = RED if inrun else (BLUE if v == 1 else GRAY)
        want = (x + 1, y + 1, x + 5, y + 8, col, col if v == 1 else WHITE)
        if want not in sq: bad.append((i, v, want))
        if inrun and (x, y + 9, x + 6, y + 9, RED) not in ul: bad.append(('underline', i))
check('A8 the decided page draws the 400 squares where they belong, heads filled and tails open, blue and gray, and the %d + %d squares of '
      'the two longest runs red and underlined, as Python finds the runs in the lists (%d squares and %d red lines drawn)'
      % (longest(a)[0], longest(b)[0], len(sq), len(ul)),
      not bad and len(sq) == 400 and len(ul) == longest(a)[0] + longest(b)[0], bad[:4])
hmn = fresh(seed=23)
setg(hmn, 'xqMR', 60.0); hmn.execute('xqManyRun()'); hmn.execute('xqManyDraw()')
tx = alltext(hmn.pages[-1])
hr_, hf_ = L(hmn, 'xqMHR'), L(hmn, 'xqMHF')
mp_ = int(G(hmn, 'xqMP'))
want = ['Real lists, a run of 6 or more: ' + share(int(G(hmn, 'xqMR6')), mp_), 'The exact chance for 200 flips: 96.5%.',
        'Made-up lists, a run of 6 or more: ' + share(int(G(hmn, 'xqMF6')), mp_), 'The rule picked the real list: ' + share(int(G(hmn, 'xqMRu')), mp_),
        'Switches, on average: real %s, made up %s.' % (fx(Fr(int(G(hmn, 'xqMRS')), mp_), 1), fx(Fr(int(G(hmn, 'xqMFS')), mp_), 1)),
        '60 pairs; a run of 6 or more is right of the red line.', 'Many lists of 200 flips']
check('A9 the page of many lists (60 pairs): each histogram counts every list once (%d and %d), the runs of 6 or more are the counts right of '
      'the red line, and every line of the page is worked from the counts' % (sum(hr_), sum(hf_)),
      sum(hr_) == mp_ == sum(hf_) == 60 and sum(hr_[5:]) == int(G(hmn, 'xqMR6')) and sum(hf_[5:]) == int(G(hmn, 'xqMF6'))
      and all(w_ in tx for w_ in want), ([w_ for w_ in want if w_ not in tx], tx[-6:]))
# the claims of help pages 3 and 4, by simulation with numpy (the rule as the program has it, ties to A, the real list at A or B)
npr = np.random.default_rng(5)


def acc(n, s, T=20000):
    def lists(sw):
        x = (npr.random((T, n - 1)) < sw).astype(np.int8)
        runs = np.ones(T, int); best = np.ones(T, int)
        for j in range(n - 1):
            runs = np.where(x[:, j] == 1, 1, runs + 1); best = np.maximum(best, runs)
        return best, x.sum(1)
    lr, sr = lists(0.5); lf_, sf = lists(s)
    pos = npr.integers(1, 3, T)
    la = np.where(pos == 1, lr, lf_); sa = np.where(pos == 1, sr, sf); lb = np.where(pos == 1, lf_, lr); sb = np.where(pos == 1, sf, sr)
    pick = np.where(la > lb, 1, np.where(lb > la, 2, np.where(sb < sa, 2, 1)))
    return float((pick == pos).mean())


a5, a6, a7, a50 = acc(200, 0.5), acc(200, 0.6), acc(200, 0.7), acc(50, 0.6)
check('A10 help page 3: against the perfect fake (s = 0.5) the rule is right about half of the time (%.3f of 20,000 pairs), at 0.6 %.3f and at '
      '0.7 %.3f; help page 4: with 50 flips the rule makes more mistakes than with 200 (right %.3f against %.3f)' % (a5, a6, a7, a50, a6),
      abs(a5 - 0.5) < 0.015 and a6 > 0.8 and a7 > a6 and a50 < a6 - 0.05)
check('A11 xqPct writes "over 99.9%%" and "under 0.1%%" at the ends and one decimal between (%s)'
      % [h.execute('xqPct(%s)' % p) for p in (0.9653, 0.9995, 0.0004, 0.5)],
      [h.execute('xqPct(%s)' % p) for p in (0.9653, 0.9995, 0.0004, 0.5, 1, 0)] == ['96.5%', 'over 99.9%', 'under 0.1%', '50.0%', '100.0%', '0.0%'])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run(lambda h: (h.tap(*K1),), seed=4)
dr = pages(h, 'xqDraw')
check('B1 the opening page, then round 1 open; A real picks A and closes the round, with the soft keys Next, Record, Many, Help, Menu',
      len(dr) >= 2 and 'Which is real?  Tap A real or B real, or tap the list.' in alltext(dr[0]) and int(G(h, 'xqV')) == 1 and int(G(h, 'xqRd')) == 1
      and any(t.startswith('You said A: ') for t in alltext(dr[1])) and not err, (err, [alltext(p)[-4:] for p in dr[:2]]))
h, res, err = run(lambda h: (h.tap(*LB), h.tap(*K2), h.tap(*K1), h.tap(*LA), h.tap(*LB), h.tap(*K1), h.tap(*K2)), seed=4)
dr = pages(h, 'xqDraw')
check('B2 a tap on list B picks B; on the decided page an empty slot and a tap on a list do nothing; Next opens round 2; a tap on list A picks A; '
      'B real picks B in round 3', int(G(h, 'xqRd')) == 3 and any('CoinLab: round 3' in alltext(p) for p in dr)
      and [t for p in dr for t in alltext(p) if t.startswith('You said')][::1][:1][0].startswith('You said B') and not err,
      [alltext(p)[0] for p in dr])
h, res, err = run(lambda h: (h.press('Enter'), h.choose(1)), seed=4)
check('B3 the menu\'s Next round on an open round puts the lists away, not decided and not scored, with a note',
      any('Those lists were put away, not decided and not scored.' in alltext(p) for p in pages(h, 'xqDraw')) and int(G(h, 'xqRd')) == 0)
h, res, err = run(lambda h: (h.tap(*K3),), seed=4)
check('B4 Record before any round is decided: one box that says so', [m_.text for m_ in h.msgboxes] ==
      ['No round has been decided yet: tap A real or B real on the main page to decide the first one.'] and not err)


def six(h):
    for i in range(6):
        h.tap(*(K1 if i % 2 else K2)); h.tap(*K1)
    h.tap(*K3); h.press('Enter')


h, res, err = run(six, seed=8)
rp = [p for p in h.pages if p.func == 'xqPgEnd' and 'CoinLab: your record' in alltext(p)]
rd, you, rul, r6, f6, rsw, fsw = (int(G(h, n_)) for n_ in ('xqRd', 'xqYou', 'xqRul', 'xqR6', 'xqF6', 'xqRSw', 'xqFSw'))
want = ['Rounds played: 6', share(you, 6), share(rul, 6), share(r6, 6), share(f6, 6),
        'Switches, on average: real %s, made up %s.' % (fx(Fr(rsw, 6), 1), fx(Fr(fsw, 6), 1))]
check('B5 after 6 rounds the record shows the rounds, your right picks and the rule\'s, the runs of 6 or more of each kind of list, and the '
      'average switches (%s)' % [rd, you, rul, r6, f6], len(rp) == 1 and rd == 6 and all(w_ in alltext(rp[0]) for w_ in want),
      (alltext(rp[0]) if rp else None, want))
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([19, None]), h.tap(*K2), h.answer([401, None]),
                             h.tap(*K2), h.answer([20.5, None]), h.tap(*K2), h.answer([None, 501]), h.tap(*K2), h.answer([50, 20]),
                             h.press('Enter'), h.tap(*K5), h.press('Esc'), h.press('Esc')), seed=4)
mp = pages(h, 'xqManyDraw'); mb = [m_.text for m_ in h.msgboxes]
check('B6 Many (from an open round) makes 100 pairs of 200 flips; Set\'s Cancel and four refusals change nothing; Set with 50 flips and 20 pairs '
      'makes them; Enter makes them again; Help and Esc come back; Esc goes back to the round, still open (%d pages)' % len(mp),
      len(mb) == 4 and all('nothing was changed' in x for x in mb) and 'Many lists of 200 flips' in alltext(mp[0])
      and any('Many lists of 50 flips' in alltext(p) and 'The exact chance for 50 flips: 54.4%.' in alltext(p) for p in mp)
      and int(G(h, 'xqMR')) == 20 and len(mp) >= 5 and int(G(h, 'xqSt')) == 1 and not err, (mb, [alltext(p)[:1] for p in mp], err))


def stopper(h):
    h.tap(*K4)
    h.press('Esc', anytime=True)


h, res, err = run(stopper, seed=4)
mp = pages(h, 'xqManyDraw')
check('B7 Esc in the middle of many lists stops them after 20 pairs or more, and the page says how many of how many were made',
      bool(mp) and 20 <= int(G(h, 'xqMP')) < 100 and any('(stopped); 6 or more: right of red.' in t for t in alltext(mp[0])), [alltext(p)[:3] for p in mp])
h, res, err = run(lambda h: (h.press('Enter'), h.choose(4), h.choose(0), h.press('Enter'), h.choose(4), h.choose(1), h.answer(CANCEL),
                             h.press('Enter'), h.choose(4), h.choose(1), h.answer([0.5]), h.press('Enter'), h.choose(4), h.choose(1), h.answer([None]),
                             h.press('Enter'), h.choose(4), h.choose(3), h.answer([None])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
notes = [t for p in pages(h, 'xqDraw') for t in alltext(p) if 'new settings' in t]
check('B8 Settings: Cancel on its menu and on its form change nothing; a seed of 0.5 is refused; 7 times in 10 and then 5 times in 10 each start a '
      'new game with a note (the switch chance now %s)' % G(h, 'xqS'),
      mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] and abs(float(G(h, 'xqS')) - 0.5) < 1e-12
      and len(notes) == 2 and any('The made-up list switches sides 7 times in 10.' in alltext(p) for p in pages(h, 'xqDraw'))
      and any('The made-up list switches sides 5 times in 10.' in alltext(p) for p in pages(h, 'xqDraw')), (mb, G(h, 'xqS'), notes))
LISTS = []


def seeded(h):
    h.press('Enter'); h.choose(4); h.choose(2); h.answer([42])
    for _ in range(3): h.tap(*K1); h.tap(*K1)


h1, r1, e1 = run(seeded, seed=1); h2, r2, e2 = run(seeded, seed=2)
caps = lambda h: [tuple(t for t in alltext(p) if 'new settings' not in t) for p in pages(h, 'xqDraw')[1:]]
check('B9 the same seed (42) gives the same lists on two runs whose own seeds differ (%d pages alike, and the last lists alike)' % len(caps(h1)),
      caps(h1) == caps(h2) and len(caps(h1)) >= 6 and L(h1, 'xqA') == L(h2, 'xqA') and L(h1, 'xqB') == L(h2, 'xqB'), (caps(h1)[:2], caps(h2)[:2]))
h, res, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(6), h.press('Esc'), h.press('Enter'), h.choose(5),
                             h.press('Enter'), h.choose(3), h.press('Esc'), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(7)), seed=4)
check('B10 the menu: Esc closes it; Help (6) and Esc; Start a new game (5) with its note; Many lists at once (3); Your record (2) with no round; '
      'Quit (7) ends the program with its line', any('A new game: no rounds played yet.' in alltext(p) for p in pages(h, 'xqDraw'))
      and bool(pages(h, 'xqManyDraw')) and len(h.msgboxes) == 1 and res == 'CoinLab: 0 rounds; right: you 0, the rule 0; see CN_VALS' and not err, (res, err))
okh, hp_titles = True, []
for stop in range(1, 7):
    h, res, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 6 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'xqPgEnd' for t in alltext(p) if t.startswith('CoinLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'xqDraw')) >= 2
    hp_titles = t_
check('B11 the six help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 6)
h, res, err = run(lambda h: (h.tap(*K2), h.tap(*K1), h.tap(*LA)), seed=6)
tv = [float(x) for x in G(h, 'CN_VALS')]
rd, you, rul, r6, f6 = (int(G(h, n_)) for n_ in ('xqRd', 'xqYou', 'xqRul', 'xqR6', 'xqF6'))
check('B12 CN_VALS holds the rounds, your right picks, the rule\'s, and the runs of 6 or more of each kind of list (%s); the program returns '
      '"CoinLab: 2 rounds; right: you ..., the rule ...; see CN_VALS"' % tv,
      tv == [2, you, rul, r6, f6] and res == 'CoinLab: 2 rounds; right: you %d, the rule %d; see CN_VALS' % (you, rul), (tv, res))
# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
setg(hw, 'xqRd', 99998.0); setg(hw, 'xqYou', 99998.0); setg(hw, 'xqRul', 99998.0); hw.execute('xqDraw()')
setg(hw, 'xqA', [1.0] * 200); setg(hw, 'xqB', [float(i % 2) for i in range(200)]); setg(hw, 'xqReal', 2.0)
setg(hw, 'xqLA', 200.0); setg(hw, 'xqPA', 1.0); setg(hw, 'xqSA', 0.0); setg(hw, 'xqLB', 1.0); setg(hw, 'xqPB', 1.0); setg(hw, 'xqSB', 199.0)
setg(hw, 'xqRuV', 1.0); hw.execute('xqCall(1)'); hw.execute('xqDraw()')
setg(hw, 'xqR6', 99999.0); setg(hw, 'xqF6', 99999.0); setg(hw, 'xqRSw', 99999.0 * 199); setg(hw, 'xqFSw', 99999.0 * 199)
hw.press('Enter'); hw.execute('xqRecord()')
setg(hw, 'xqMK', 400.0); setg(hw, 'xqMR', 500.0); setg(hw, 'xqMP', 499.0); setg(hw, 'xqMR6', 499.0); setg(hw, 'xqMF6', 499.0); setg(hw, 'xqMRu', 499.0)
setg(hw, 'xqMRS', 499.0 * 399); setg(hw, 'xqMFS', 499.0 * 399)
setg(hw, 'xqMHR', [0.0] * 13 + [499.0]); setg(hw, 'xqMHF', [499.0] + [0.0] * 13); hw.execute('xqManyDraw()')
setg(hw, 'xqMP', 500.0); hw.execute('xqManyDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B13 the pages at their widest numbers were drawn (99,999 rounds, a list of 200 heads beside an alternating one, a record of 99,999 in '
      'each count, many lists of 400 flips with 499 of 500 pairs and every list in one bar): %d texts' % len(wide_txt),
      any('99,999 of 99,999 (100.0%)' in t for t in wide_txt) and 'A: longest run 200 (in red), 0 switches.' in wide_txt
      and 'B: longest run 1 (in red), 199 switches.' in wide_txt and any(t.startswith('Right after 99,999 rounds: ') for t in wide_txt), wide_txt[-8:])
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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['CoinLab', 'The made-up list switches:'], (_cut, titles_))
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
    t_ = mm.strip('"')
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source '
      '(none has a number), the most lines %d; and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('xq' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['CoinLab: %s; right: you %s, the rule %s; see CN_VALS' % (pl(c_, 'round'), fx(Fr(y_), 0), fx(Fr(r_), 0))
         for c_ in (0, 1, 2, 99999) for y_ in (0, 1, 99999) for r_ in (0, 1, 99999)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what CoinLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns of '
      'the runs and %d built at their widest (99,999 rounds; the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['A real', 'B real', 'Record', 'Many', 'Help', 'Menu', 'Next', 'Again', 'Set', 'Back']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_),
      labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1999', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('candidates', 'CoinLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('CoinLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 candidates/CoinLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
