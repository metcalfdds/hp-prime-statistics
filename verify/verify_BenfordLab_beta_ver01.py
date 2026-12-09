#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_BenfordLab_beta_ver01.py -- checks BenfordLab beta ver01 (30 Nov 2026), a candidate for the second volume of
Statisticles (forensic statistics): Benford's law, and the tests that auditors use to see whether a set of amounts
follows it (chi-square with its p-value, the mean absolute deviation (MAD) with Nigrini's words, and a z for each
digit), for the first digit, the second digit and the first two digits, with a page that changes the units.

Roger, 30 Nov 2026, 21:10: "Very good please now continue on"; 21:19: "Keep going however you want to".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the form's number fields, no tail as
     "1 - CDF", the names (case_scan_v3 --strict, fleet_names_v2, and no name of BenfordLab's spelled like a word of
     any other program), every message box a refusal that says nothing was changed, the helpers that are NetLab's word
     for word (and bjCm the comma routine's), every routine called, Nelson's 23 amounts the same as FitCheck's, and
     every number and fact that the help pages and the comments claim (verify/round40/source_quotes.json).
  A  arithmetic: Benford's shares, the digits of tricky values, every test of every set (Arizona v. Nelson, the growth
     set, made-up amounts, values in D1) against verify/round40/benford_ref.py (mpmath and SciPy); the p-value
     routine over a grid; the MAD's words at their limits; the continuity correction both ways; the page that changes
     the units against exact multiplication; and verify/round40/digits12.py, a model of the Prime's 12 digits, in
     which bjDig reads every tricky value right where LOG alone does not, and every text of the sets above is the
     exact number's text.
  B  behaviour: every soft key, tap and key of the main page, the page that changes the units, every page of every
     number, the menu with its Esc, the form with its Cancel and each refusal (nothing changes), every way that D1
     can be unusable, the eight help pages with Esc on each, BJ_VALS and what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles and items; the form's labels and help lines;
     every message box in five lines (tools/msgbox_fit_v1.py); what the program returns inside the Program Catalog's
     box at its widest; the soft keys; commas in every number of 1,000 or more; tools/screen_text_v1.py.
  Z  the checked file: verify/round72/checked/BenfordLab_beta_ver01_checked.zip holds this source, Checked.

    python3 verify/verify_BenfordLab_beta_ver01.py            (about five minutes)
    python3 verify/verify_BenfordLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, math, time, random, warnings, zipfile, subprocess, glob
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.path.join(HERE, 'round40'))
sys.setrecursionlimit(20000)
import mpmath  # noqa: E402
import ppl_run_v3e as R  # noqa: E402
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
import benford_ref as REF  # noqa: E402
import digits12 as M12  # noqa: E402

PROG = os.path.join('programs', 'BenfordLab_beta_ver01.txt')
NAME = 'BenfordLab_beta_ver01'      # the program's name in the Program Catalog, which its returned box shows first
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
QU = json.load(open(os.path.join(HERE, 'round40', 'source_quotes.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
MINUS, TIMES, CHI = chr(8722), chr(215), chr(967) + chr(178)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
NELSON = REF.nelson()


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


def rel(a, b):
    a, b = float(a), float(b)
    if b == 0: return abs(a)
    return abs(a - b) / abs(b)


def commas(s):
    """the program's bjCm: a comma every three digits in a run of four or more that does not follow a decimal point"""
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
    """an exact number's text as bjF writes it: rounded once to d decimals (a half away from zero), with commas"""
    if isinstance(x, Fr): x = mpmath.mpf(x.numerator) / x.denominator
    q = Decimal(str(mpmath.nstr(mpmath.mpf(x), 40, min_fixed=-50, max_fixed=50))) if not isinstance(x, Decimal) else x
    return commas(str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)))


def pv(p):
    return 'p < 0.0001' if p < mpmath.mpf('0.0001') else 'p = ' + fx(p, 4)


def madtxt(m, kind):
    return fx(m, 5 if kind == 3 else 4)


def fresh(seed=1, app=None):
    """the program loaded and started (bjInit: the checks of Arizona v. Nelson, the first digit), for calling its
    routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed, app_data=app)
    h.max_screens = 100000
    h.execute('bjInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()
def boxes(h): return [m.text for m in h.msgboxes]


def run(script=None, seed=0, app=None, setup=None):
    """a whole run of BenfordLab(): the opening page takes the first key, then the script; when the script is used up
    the harness presses Esc whenever the program waits, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed, app_data=app)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('BenfordLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def last(h, func):
    p = pages(h, func)
    return p[-1] if p else None
def at(pg, x, y): return [t.text for t in pg.texts if t.x == x and t.y == y]
def one(pg, x, y):
    v = at(pg, x, y)
    return v[0] if len(v) == 1 else v
def alltext(pg): return [t.text for t in pg.texts]
def titled(h, start): return [p for p in h.pages if p.texts and any(t.text.startswith(start) for t in p.texts if t.y in (2, 8))]


def num(x):
    """a number as PPL reads it: a capital E and no plus sign in the exponent (a lowercase e is the constant e)"""
    t = repr(float(x))
    if 'e' in t:
        mnt, ex = t.split('e')
        t = mnt + 'E' + str(int(ex))
    return t


def setg(h, name, v):
    h.globals_[key(h, name)] = float(v)


def pairs_dec(vals):
    return [REF.digits_dec(v)[:2] for v in vals if Decimal(str(v)) > 0]


def main_texts(kind, cnt, sel=1, n_out=0):
    """the four lines under the chart, as the program should write them from the exact numbers"""
    t = REF.tests(cnt, kind)
    N = t['N']
    l1 = '%s = %s with %d df, %s' % (CHI, fx(t['chi'], 2), t['df'], pv(t['p']))
    w = t['words']
    l2 = 'MAD = ' + madtxt(t['mad'], kind) + (': %s (Nigrini)' % w if w else '; no words for the second digit (see Help)')
    lab = {1: 'Digit %d' % sel, 2: 'Second digit %d' % (sel - 1), 3: 'Digits %d' % (sel + 9)}[kind]
    o = cnt[sel - 1]
    l3 = '%s: %s (%s%%); law %s%%; z = %s' % (lab, ('1 value' if o == 1 else commas('%d values' % o)), fx(mpmath.mpf(100) * o / N, 1),
                                           fx(100 * t['P'][sel - 1], 1), fx(t['z'][sel - 1], 2))
    return l1, l2, l3, t


OV.install()             # text_overlap_v1 records every screen from here on, for part D

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries; the header names BenfordLab beta ver01, its date, Roger\'s words and its '
      'verify script; the welcome page says "beta ver01"; and no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// BENFORDLAB - beta ver01' in SRC
      and '// beta ver01 (30 Nov 2026): first version.' in SRC and '"Very good please now continue on"' in SRC
      and 'you want to"' in SRC and 'verify_BenfordLab_beta_ver01.py checks every number' in SRC
      and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, bjGRAY, 64);' in SRC and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT BenfordLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of BenfordLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and every LOCAL stands at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, ', SRC)
check('S5 every field of the one INPUT is a number field, {name,[0]} (%d form, %d fields), written into the locals mdN and mdS, never into a '
      'routine\'s own parameters' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 1 and sum(f.count('[0]') for f in fields) == 2 and set(re.findall(r'\{(\w+),\[0\]\}', ' '.join(fields))) == {'mdN', 'mdS'}, fields)
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF)', code)
ones = sorted(set(re.findall(r'\b1 - (\w+(?:\(\w+\))?)', code)))
check('S6 no tail is worked out as 1 minus another (no "1 - <CDF>"); the only "1 - x" in the code is EP (1 - EP) of z (%s), and the p-value '
      'is a finite sum of positive terms (bjUpper)' % ones, not bad and ones == ['zE'] and 'CHISQUARE_CDF' not in code, (bad, ones))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'BenfordLab' not in p_ and 'README' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
fn2_ok = '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout
check('S7 only BenfordLab() and the list BJ_VALS are EXPORTed; the other %d routines all begin with bj, and none is spelled like the program\'s own '
      'name or like a built-in when case is ignored; tools/case_scan_v3.py --strict finds no two names that differ only in case and no routine '
      'and variable of one spelling; fleet_names_v2.py over programs/, candidates/ and BenfordLab finds no clash (%s)' % (len(heads), fn2.stdout.strip()[-90:]),
      exports == ['BJ_VALS', 'BenfordLab'] and all(n.startswith('bj') for n in heads if n != 'BenfordLab') and len(set(n.lower() for n in heads)) == len(heads)
      and 'benfordlab' not in [n.lower() for n in heads if n != 'BenfordLab'] and not [n for n in heads if n.lower() in names_b]
      and cs3.returncode == 0 and 'SAME-NAME' not in cs3.stdout and 'CASE' not in cs3.stdout and fn2_ok,
      (exports, [n for n in heads if n.lower() in names_b], cs3.stdout[-300:], fn2.stdout[-300:]))
# the prefix bj: the only words of the other programs that begin with it are BJ and BJS (verify/round40 notes), so no
# name of BenfordLab's is exactly bj or bjs, and none is spelled like any word of another program
mine = set(n.lower() for n in heads + fvars if n != 'BenfordLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() == 'bj_vals': theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S8 none of BenfordLab\'s %d routines, %d variables of the file and BJ_VALS is spelled, ignoring case, like any word of the other %d programs '
      'and the bonus, so that no name of the one pool of routine names can be read as another program\'s'
      % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs and 'bj' not in mine and 'bjs' not in mine, theirs)
msgs = re.findall(r'bjMsg\((.*)\);', SRC)
refusals = [mm for mm in msgs if 'nothing was changed' in mm.lower()]
check('S9 every message box is a refusal that says nothing was changed (%d of %d), and MSGBOX is called only in bjMsg' % (len(refusals), len(msgs)),
      len(refusals) == len(msgs) == 7 and SRC.count('MSGBOX(') == 1, [mm for mm in msgs if mm not in refusals])
# round 44: NetLab beta ver02 replaced ver01 (only the Handbook's year changed, so the helpers are the same)
net = io.open(os.path.join('programs', 'NetLab_beta_ver02.txt'), encoding='utf-8').read()
same_, KEEP = [], ['Cm', 'F', 'K', 'TW', 'Pl', 'Drain', 'After', 'WaitAny', 'Msg', 'Page', 'Ln', 'Cell', 'PgEnd']
for nm in KEEP:
    mg = re.search(r'^nw' + nm + r'\(.*?^END;', net, re.M | re.S); mt = re.search(r'^bj' + nm + r'\(.*?^END;', SRC, re.M | re.S)
    same_.append(bool(mg and mt and re.sub(r'\bnw([A-Z])', r'bj\1', mg.group(0)) == mt.group(0)))
ref_cm = io.open(os.path.join('tools', 'comma_helper_reference_v1.txt'), encoding='utf-8').read()
mref = re.search(r'^HELPER\(cmS\).*?^END;', ref_cm, re.M | re.S)
mcm = re.search(r'^bjCm\(cmS\).*?^END;', SRC, re.M | re.S)
used = [n for n in heads if n not in ('BenfordLab',) and len(re.findall(r'\b' + n + r'\(', SRC)) < 2]
check('S10 the %d helpers that write numbers as text, wait for a key and draw a page are NetLab beta ver01\'s, routine for routine, with the '
      'prefix nw changed to bj; bjCm is tools/comma_helper_reference_v1.txt word for word; and every routine is called somewhere' % len(KEEP),
      all(same_) and bool(mref and mcm) and mref.group(0).replace('HELPER(', 'bjCm(') == mcm.group(0) and not used,
      ([KEEP[i] for i, s_ in enumerate(same_) if not s_], used))
mnel = re.search(r'neV := \{(.*?)\};', SRC, re.S)
prog_nel = [s.strip() for s in mnel.group(1).replace('\n', ' ').split(',')] if mnel else []
check('S11 the 23 amounts of Arizona v. Nelson are FitCheck beta ver02\'s list, value for value and in the same order (%d values)' % len(prog_nel),
      len(prog_nel) == 23 and [Decimal(a) for a in prog_nel] == [Decimal(a) for a in NELSON], (prog_nel[:3], NELSON[:3]))
tr = io.open(os.path.join('programs', 'TrendTest_beta_ver02.txt'), encoding='utf-8').read()
mtr = re.search(r'^trUpper\(.*?^END;', tr, re.M | re.S)
mbj = re.search(r'^bjUpper\(.*?^END;', SRC, re.M | re.S)
norm = lambda s: re.sub(r'\b(tr|up|bj)([A-Za-z0-9]*)', r'\2', re.sub(r'\s+', ' ', re.sub(r'//[^\n]*', '', s))).strip()
check('S12 bjUpper is TrendTest beta ver02\'s trUpper step for step, its names apart (the p-value as finite sums of positive terms)',
      bool(mtr and mbj) and norm(mtr.group(0)) == norm(mbj.group(0)), (norm(mtr.group(0))[:300] if mtr else None, norm(mbj.group(0))[:300] if mbj else None))
# the claims of the help pages and the comments
P1 = [float(p) for p in REF.shares(1)]; P2 = [float(p) for p in REF.shares(2)]
nel_d = [REF.digits_dec(s)[0] for s in NELSON]
nq = QU['nigrini_1999']['quotes']
claims = [
    ('the first digit is 1 about 30% of the time, 2 about 18%, and 9 less than 5% (30.1%, 17.6%, 4.6%)',
     round(100 * P1[0]) == 30 and round(100 * P1[1]) == 18 and P1[8] < 0.05),
    ('log(2) = 0.301, or 30.1%', '%.3f' % P1[0] == '0.301' and '%.1f' % (100 * P1[0]) == '30.1'),
    ('a second digit of 0 has 12.0% and 9 has 8.5%', '%.1f' % (100 * P2[0]) == '12.0' and '%.1f' % (100 * P2[9]) == '8.5'),
    ('8, 9 and 89 df', [len(REF.shares(k)) - 1 for k in (1, 2, 3)] == [8, 9, 89]),
    ('over 90%% of the 23 checks begin with 7, 8, or 9 (%d of 23), and most are just below $100,000 (all below it, %d from $70,000)'
     % (sum(1 for d in nel_d if d >= 7), sum(1 for s in NELSON if 70000 <= float(s) < 100000)),
     sum(1 for d in nel_d if d >= 7) / 23 > 0.9 and all(float(s) < 100000 for s in NELSON) and sum(1 for s in NELSON if 70000 <= float(s)) >= 12),
    ('the case, the year, the manager in the Treasurer\'s office, nearly $2 million, 23 checks, the scrutiny of larger checks: '
     'Nigrini (1999) in source_quotes.json',
     any('1993' in q and 'Nelson' in q for q in nq) and any('manager in the office of the Arizona State Treasurer' in q for q in nq)
     and any('nearly $2 million' in q for q in nq) and any('23 checks' in q for q in nq) and any('additional scrutiny' in q for q in nq)
     and any('just below $100,000' in q for q in nq) and any('Over 90%' in q for q in nq)),
    ('Hill (1995): the law is the only pattern of digits that stays the same in any units ("scale invariance characterizes")',
     any('scale invariance characterizes' in q for q in QU['hill_1995']['quotes'])),
    ('the MAD\'s limits: benford.analysis has 0.006, 0.012, 0.015 and 0.0012, 0.0018, 0.0022, and the second digit\'s last limit 0.011, '
     'where arXiv 2309.06965 has 0.012',
     QU['benford_analysis']['mad_conformity']['First Digit'][1:] == [0.006, 0.012, 0.015]
     and QU['benford_analysis']['mad_conformity']['First-Two Digits'][1:] == [0.0012, 0.0018, 0.0022]
     and QU['benford_analysis']['mad_conformity']['Second Digit'][3] == 0.011 and QU['arxiv_2309_06965']['second_digit_last_limit'] == 0.012
     and QU['lsbu_paper']['first_digit_limits'] == [0.006, 0.012, 0.015]),
    ('the continuity correction is used only when it is smaller than |AP - EP| (the thesis\'s words)',
     any('used only if it is smaller' in q for q in QU['unive_thesis']['quotes'])),
    ('a z above 1.96 happens for one digit 5%% of the time (%.4f)' % (2 * float(mpmath.ncdf(-1.96))), abs(2 * float(mpmath.ncdf(-1.96)) - 0.05) < 0.0001),
    ('$100 for 200 years is 201 values, the largest %s' % fx(REF.growth()[-1], 2), len(REF.growth()) == 201),
    ('made-up amounts from $1,000 to $9,999.99 (RANDINT(1000, 9999) + RANDINT(0, 99) / 100)',
     'RANDINT(1000, 9999) + RANDINT(0, 99) / 100' in SRC),
    ('about 14 steps of the binary search for 10,000 values', math.ceil(math.log2(10001)) == 14),
    ('0.3 / 0.1 is 2.9999999999999996 in the PC\'s binary arithmetic', repr(0.3 / 0.1) == '2.9999999999999996'),
    ('the fraction of LOG(200) is a hair below LOG(2) on the Prime (the 12-digit model: LOG alone reads 200 as a 1)',
     M12.dig_by_log(Decimal(200)) == 1 and M12.dig(Decimal(200)) == (2, 0)),
    ('0.0523 has the first digit 5 and the second 2, and 7 counts as 7.0', REF.digits_dec('0.0523')[:2] == (5, 2) and REF.digits_dec('7')[:2] == (7, 0)),
    ('Nigrini (1999) is in the Journal of Accountancy 187, May; Hill (1995) in Statistical Science 10',
     '187(5), May 1999' in QU['nigrini_1999']['work'] and 'Statistical Science 10(4)' in QU['hill_1995']['work']),
]
check('S13 every number and fact that the help pages and the comments claim: %s' % '; '.join(c[0] for c in claims), all(c[1] for c in claims),
      [c[0] for c in claims if not c[1]])
helps_src = re.findall(r'bjLn\("([^"]*)"', SRC)
check('S14 the help pages say each claim of S13 in the words checked there',
      any('1 about 30% of the time, 2 about' in l for l in helps_src) and any('log(2) = 0.301, or 30.1%' in l for l in helps_src)
      and any('12.0% for a second digit of 0' in l for l in helps_src) and any('and 8.5% for 9' in l for l in helps_src)
      and any('and over 90% begin with 7, 8, or 9 (Nigrini, 1999).' in l for l in helps_src)
      and any('Theodore Hill showed in 1995 that the law is' in l for l in helps_src)
      and any('the same amounts every time; a seed of 0 gives new amounts.' in l for l in helps_src), helps_src[:3])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h0 = fresh()
sh = {k: h0.execute('bjBen(%d)' % k) for k in (1, 2, 3)}
err_sh = max(rel(a, b) for k in (1, 2, 3) for a, b in zip(sh[k], REF.shares(k)))
check('A1 Benford\'s shares in the program (bjBen) are the exact shares, for the first digit (9), the second digit (10) and the first two digits (90), '
      'each within %.1e; each test\'s shares add up to 1' % err_sh,
      [len(sh[k]) for k in (1, 2, 3)] == [9, 10, 90] and err_sh < 1e-13 and all(abs(sum(sh[k]) - 1) < 1e-12 for k in (1, 2, 3)), err_sh)
tricky = ['200', '0.3', '999.999999999', '9.99999999999', '0.00001', '0.0523', '7', '1E299', '9.99999999999E299', '1E-299',
          '123456789012', '199.999999999', '8.99999999999', '0.1', '1000', '30', '2.00000000001', '19.9999999999', '0.000999999999999',
          '100', '1', '10', '9.9', '0.099', '4.5', '45000', '1927.48', '86241.9']
rng = random.Random(40)
for _ in range(400):
    nd = rng.randint(1, 12); e = rng.randint(-290, 290)
    mant = rng.randint(10 ** (nd - 1), 10 ** nd - 1)
    tricky.append('%dE%d' % (mant, e - nd + 1))
bad_d = []
for s in tricky:
    got = h0.execute('bjDig(%s)' % num(Decimal(s)))
    exp_ = REF.digits_dec(s)[:2]
    if (int(got[0]), int(got[1])) != exp_: bad_d.append((s, got[:2], exp_))
check('A2 bjDig reads the first and second digits of %d values right in the harness: 28 chosen to be hard (200, 0.3, 999.999999999, '
      '9.99999999999, 1E-299, 8.99999999999, ...) and 400 random ones of 1 to 12 digits from 1E-290 to 1E290' % len(tricky), not bad_d, bad_d[:5])
model_bad, log_bad = [], []
tricky12 = tricky + ['1E499', '9.99999999999E499', '1E-499', '5.55555555555E-450']
for _ in range(20000):
    nd = rng.randint(1, 12); e = rng.randint(-499, 499)
    tricky12.append('%dE%d' % (rng.randint(10 ** (nd - 1), 10 ** nd - 1), e - nd + 1 if abs(e - nd + 1) <= 488 else e))
for s in tricky12:
    d = Decimal(s)
    if d.adjusted() > 499 or d.adjusted() < -499: continue
    if M12.dig(d) != REF.digits_dec(s)[:2]: model_bad.append(s)
    if M12.dig_by_log(d) != REF.digits_dec(s)[0]: log_bad.append(s)
first_bad = [s for s in ('9.99999999999E499', '9.99999999999E499', '1E499', '1E-499', '5E499') if M12.dig(Decimal(s), clamp=False) != REF.digits_dec(s)[:2]]
check('A3 in the model of the Prime\'s 12 digits (verify/round40/digits12.py), bjDig reads every one of %d values right (the values of A2, '
      'the ends of the Prime\'s range, 1E-499 and 9.99999999999E499, and 20,000 random ones), while the first digit read from LOG alone is '
      'wrong for %d of them, 200, 999.999999999 and 9.99999999999 among them; and the first file\'s bjDig, with no limit on the power of '
      'ten, reads 9.99999999999E499 as %s, as the Virtual Calculator did (its LOG is 500 in 12 digits, and 10^500 is beyond the range)'
      % (len(tricky12), len(log_bad), M12.dig(Decimal('9.99999999999E499'), clamp=False)),
      not model_bad and '200' in log_bad and '999.999999999' in log_bad and '9.99999999999' in log_bad
      and set(first_bad) == {'9.99999999999E499'} and M12.dig(Decimal('9.99999999999E499'), clamp=False) == (1, 0), (model_bad[:5], log_bad[:5], first_bad))


def set_check(h, kind, cnt, tag):
    """the program's counts and tests for the set loaded in h, test kind, against the exact numbers"""
    setg(h, 'bjKind', kind); h.execute('bjCount()')
    t = REF.tests(cnt, kind)
    o = [int(v) for v in G(h, 'bjO')]
    zs = [h.execute('bjZ(%d)' % i) for i in range(1, len(cnt) + 1)]
    pe = float(t['p'])
    ok = (o == cnt and rel(G(h, 'bjChi'), t['chi']) < 1e-9 and int(G(h, 'bjDf')) == t['df']
          and (rel(G(h, 'bjP'), pe) < 1e-8 if pe > 1e-290 else G(h, 'bjP') < 1e-280)
          and rel(G(h, 'bjMAD'), t['mad']) < 1e-9 and h.execute('bjWords()') == t['words'] and int(G(h, 'bjLow')) == t['low']
          and all(abs(float(a) - float(b)) < 1e-9 * max(1, float(b)) for a, b in zip(zs, t['z'])))
    return ok, (tag, kind, o[:10], cnt[:10], float(G(h, 'bjChi')), float(t['chi']), float(G(h, 'bjP')), pe, h.execute('bjWords()'), t['words'])


bad_sets, nsets = [], 0
# Arizona v. Nelson (loaded by bjInit)
for kind in (1, 2, 3):
    ok, det = set_check(h0, kind, REF.counts(pairs_dec(NELSON), kind), 'Nelson'); nsets += 1
    if not ok: bad_sets.append(det)
# the growth set
hg = fresh(); hg.execute('bjGrow()')
gp = [REF.digits_frac(q)[:2] for q in REF.growth()]
for kind in (1, 2, 3):
    ok, det = set_check(hg, kind, REF.counts(gp, kind), 'growth'); nsets += 1
    if not ok: bad_sets.append(det)
gaps = [float(REF.boundary_gap(q)) for q in REF.growth()[1:]]
# made-up amounts through the form, at three seeds and three sizes
for n_, s_ in ((200, 1), (20, 2), (2000, 9999), (57, 4321)):
    hm = fresh(); hm.answer({'mdN': n_, 'mdS': s_}); hm.execute('bjMade()')
    amts = REF.made(n_, s_)
    for kind in (1, 2, 3):
        ok, det = set_check(hm, kind, REF.counts([REF.digits_dec(a)[:2] for a in amts], kind), 'made %d %d' % (n_, s_)); nsets += 1
        if not ok: bad_sets.append(det)
# values in D1: spread over many powers of ten, a narrow range, with zeros and negatives, the largest list, tiny and huge values
D1SETS = []
r2 = random.Random(1940)
D1SETS.append([float('%.6g' % (10 ** r2.uniform(0, 6))) for _ in range(3000)])
D1SETS.append([round(r2.uniform(150, 199), 2) for _ in range(300)])
D1SETS.append([0.0, -5.0, 12.5, 3.0] + [float(r2.randint(1, 999)) for _ in range(60)] + [-1e-9, 0.0])
D1SETS.append([float('%.4g' % (10 ** r2.uniform(-3, 9))) for _ in range(10000)])
D1SETS.append([float('%.12g' % (10 ** r2.uniform(-290, 290))) for _ in range(500)])
for i_, d1 in enumerate(D1SETS):
    hd = fresh(app={'D1': d1}); r_ = hd.execute('bjMine()')
    pos = [v for v in d1 if v > 0]
    okn = r_ == 1 and int(G(hd, 'bjN')) == len(pos) and int(G(hd, 'bjOut')) == len(d1) - len(pos)
    if not okn: bad_sets.append(('D1 set %d not taken' % i_, r_))
    for kind in (1, 2, 3):
        ok, det = set_check(hd, kind, REF.counts([REF.digits_dec(repr(v))[:2] for v in pos], kind), 'D1 set %d' % i_); nsets += 1
        if not ok: bad_sets.append(det)
check('A4 every test of every set (%d: the three tests of Arizona v. Nelson, of the growth set, of made-up amounts at four sizes and seeds, and '
      'of five sets in D1, from 64 to 10,000 values, with zeros and negatives left out) gives the exact counts, chi-square, df, p-value, MAD, '
      'Nigrini\'s words, z for every digit and the count of expected counts below 5' % nsets, not bad_sets, bad_sets[:3])
check('A5 the growth set\'s values (100 x 1.07^k, k = 1 to 200) are all at least %.1e of themselves away from the nearest boundary of the first '
      'two digits, so any arithmetic of 12 digits gives each value the exact digits that A4 counted (k = 0 is 100 exactly)' % min(gaps),
      min(gaps) > 1e-6, min(gaps))
hm = fresh(); hm.answer({'mdN': 200, 'mdS': 1}); hm.execute('bjMade()')
a1 = [int(v) for v in G(hm, 'bjD1')]
hm2 = fresh(); hm2.answer({'mdN': 200, 'mdS': 1}); hm2.execute('bjMade()')
hm3 = fresh(); hm3.answer({'mdN': 200, 'mdS': 0}, {'mdN': 200, 'mdS': 0}); hm3.execute('bjMade()'); b1 = [int(v) for v in G(hm3, 'bjD1')]
hm3.execute('bjMade()'); b2 = [int(v) for v in G(hm3, 'bjD1')]
exp_md = [REF.digits_dec(a)[0] for a in REF.made(200, 1)]
check('A6 made-up amounts: with a seed from 1 to 9,999 the same amounts come every time (two runs with seed 1 agree, and both are the replica\'s '
      'amounts); with the seed 0 two sets in a row differ; the first digits of 2,000 amounts are spread evenly (each digit %d to %d times)'
      % (min(REF.counts([REF.digits_dec(a)[:2] for a in REF.made(2000, 9999)], 1)), max(REF.counts([REF.digits_dec(a)[:2] for a in REF.made(2000, 9999)], 1))),
      a1 == exp_md and [int(v) for v in G(hm2, 'bjD1')] == a1 and b1 != b2 and G(hm, 'bjSrc') == '200 made-up amounts, each first digit equally likely, seed 1'
      and G(hm3, 'bjSrc') == '200 made-up amounts, each first digit equally likely', (G(hm, 'bjSrc'), G(hm3, 'bjSrc')))
grid_bad, ngrid = [], 0
for df in (8, 9, 89, 1, 2, 3, 4):
    for x in [0.0, -1.0, 1e-9, 0.01, 0.5, 1, 2, 5, 8, 15.5, 30, 60, 89, 100, 150, 250, 500, 1000, 1400, 2000, 1e4, 1e5]:
        got = h0.execute('bjUpper(%d, %s)' % (df, num(x))); ngrid += 1
        ex = mpmath.gammainc(mpmath.mpf(df) / 2, mpmath.mpf(x) / 2, mpmath.inf, regularized=True) if x > 0 else mpmath.mpf(1)
        if float(ex) > 1e-300:
            if rel(got, ex) > 1e-9: grid_bad.append((df, x, got, float(ex)))
        elif got > 1e-290: grid_bad.append((df, x, got, float(ex)))
check('A7 bjUpper, the p-value, is the exact upper tail of chi-square (mpmath\'s regularized gamma function) within 1E-9 of itself at %d points: '
      'df 1, 2, 3, 4, 8, 9 and 89, from x = 0 (and below, p = 1) to 100,000, where the tail is far below 1E-300' % ngrid, not grid_bad, grid_bad[:4])
wb = []
for kind, lims in ((1, (0.006, 0.012, 0.015)), (3, (0.0012, 0.0018, 0.0022)), (2, (0.008, 0.01, 0.011, 0.012))):
    setg(h0, 'bjKind', kind)
    for lim in lims:
        for v in (lim - 1e-12, lim, lim + 1e-12):
            setg(h0, 'bjMAD', v)
            if h0.execute('bjWords()') != REF.words(kind, v): wb.append((kind, v, h0.execute('bjWords()')))
setg(h0, 'bjKind', 1); h0.execute('bjCount()')
check('A8 Nigrini\'s words change exactly at each limit (a MAD a hair below, at and a hair above 0.006, 0.012, 0.015 for the first digit and '
      '0.0012, 0.0018, 0.0022 for the first two digits: at a limit the next words), and the second digit has none at any MAD', not wb, wb[:4])
hz = fresh(app={'D1': [1.0] * 3 + [2.0] * 2 + [3.0] * 2 + [4.0, 5.0, 6.0]}); hz.execute('bjMine()')
cz = REF.counts([REF.digits_dec(v)[:2] for v in [1] * 3 + [2] * 2 + [3] * 2 + [4, 5, 6]], 1)
tz = REF.tests(cz, 1)
dd = [abs(mpmath.mpf(o) / 10 - p) for o, p in zip(cz, tz['P'])]
both = (any(d < mpmath.mpf(1) / 20 for d in dd), any(d > mpmath.mpf(1) / 20 for d in dd))
zz = [hz.execute('bjZ(%d)' % i) for i in range(1, 10)]
check('A9 z takes the continuity correction 1/(2N) only when it is smaller than |AP - EP|: in a set of 10 values both cases occur (%s), and z is '
      'the exact z in each, never below 0' % (both,), all(both) and all(abs(float(a) - float(b)) < 1e-9 for a, b in zip(zz, tz['z'])) and min(zz) >= 0,
      (zz, [float(z) for z in tz['z']]))


def first_after(v, s):
    """the first digit of the exact value v times 10^s, worked out at 50 digits"""
    with mpmath.workdps(50):
        x = mpmath.mpf(str(v)) * mpmath.power(10, mpmath.mpf(s))
        return int(mpmath.floor(x / mpmath.power(10, mpmath.floor(mpmath.log10(x)))))


def shift12(vals, s):
    """bjShift in the 12-digit model: the sorted LOG of each mantissa, LOG(d) - s, and the counts by comparison"""
    F = sorted(M12.log10(M12.r(REF.digits_dec(v)[2])) for v in vals)
    Ld = [M12.log10(Decimal(d)) for d in range(1, 11)]
    S = M12.r(Decimal(repr(s)))
    out = []
    for d in range(1, 10):
        A, B = M12.sub(Ld[d - 1], S), M12.sub(Ld[d], S)
        below = lambda c: sum(1 for f in F if f < c)
        if A >= 0: c = below(B) - below(A)
        elif B <= 0: c = below(M12.add(B, Decimal(1))) - below(M12.add(A, Decimal(1)))
        else: c = below(B) + len(F) - below(M12.add(A, Decimal(1)))
        out.append(c)
    return out


ub, um, nsh = [], [], 0
for tag, vals, loader in (('Nelson', NELSON, None), ('growth', ['%.12g' % float(q) for q in REF.growth()], 'bjGrow()'),
                          ('made', [str(a) for a in REF.made(200, 1)], None), ('D1', [repr(v) for v in D1SETS[0][:600]], None)):
    if tag == 'made':
        hs = fresh(); hs.answer({'mdN': 200, 'mdS': 1}); hs.execute('bjMade()')
    elif tag == 'D1':
        hs = fresh(app={'D1': [float(v) for v in vals]}); hs.execute('bjMine()')
    else:
        hs = fresh()
        if loader: hs.execute(loader)
    setg(hs, 'bjKind', 1); hs.execute('bjCount()')
    o1 = [int(v) for v in G(hs, 'bjO')]
    svals = [0.0] + [k / 100 for k in range(1, 100)] + [round(rng.uniform(0, 0.999), 6) for _ in range(20)]
    for s in svals:
        got = [int(v) for v in hs.execute('bjShift(%s)' % num(s))]; nsh += 1
        if s == 0:
            exp_ = o1
        else:
            exp_ = [0] * 9
            for v in vals: exp_[first_after(v, s) - 1] += 1
        if got != exp_: ub.append((tag, s, got, exp_))
        if tag in ('Nelson', 'made') and s in (0.01, 0.3, 0.5, 0.77, 0.99):
            if shift12(vals, s) != exp_: um.append((tag, s))
check('A10 the page that changes the units counts the first digits of every value times 10^s exactly as exact arithmetic at 50 digits does, '
      'for %d factors (s = 0, 0.01 to 0.99, and 20 at random) of four sets (Nelson, the growth set, 200 made-up amounts, 600 values of D1); '
      'at s = 0 the counts are the main page\'s; and the 12-digit model of the same search agrees at five factors of two sets' % nsh,
      not ub and not um, (ub[:3], um[:3]))
# the 12-digit model of the texts
tb, tn, ties = [], 0, 0
SETS12 = [('Nelson', pairs_dec(NELSON)), ('growth', gp), ('made 200 1', [REF.digits_dec(a)[:2] for a in REF.made(200, 1)]),
          ('made 2000 9999', [REF.digits_dec(a)[:2] for a in REF.made(2000, 9999)]), ('D1 set 2', pairs_dec([repr(v) for v in D1SETS[2]])),
          ('D1 set 1', pairs_dec([repr(v) for v in D1SETS[1]]))]
for tag, prs in SETS12:
    for kind in (1, 2, 3):
        cnt = REF.counts(prs, kind); t = REF.tests(cnt, kind); m = M12.count12(cnt, kind)
        N = sum(cnt)
        pairs_t = [(fx(t['chi'], 2), commas(M12.text(m['chi'], 2))), (madtxt(t['mad'], kind), M12.text(m['mad'], 5 if kind == 3 else 4)),
                   (pv(t['p']), 'p < 0.0001' if m['p'] < Decimal('0.0001') else 'p = ' + M12.text(m['p'], 4)), (t['words'], REF.words(kind, float(m['mad'])))]
        for i in range(len(cnt)):
            pairs_t.append((fx(t['z'][i], 2), M12.text(M12.z12(cnt, kind, i + 1), 2)))
            pairs_t.append((fx(mpmath.mpf(100) * cnt[i] / N, 1), M12.text(M12.mul(Decimal(100), M12.div(Decimal(cnt[i]), Decimal(N))), 1)))
            pairs_t.append((fx(100 * t['P'][i], 1), M12.text(M12.mul(Decimal(100), m['P'][i]), 1)))
            pairs_t.append((fx(N * t['P'][i], 2), commas(M12.text(M12.mul(Decimal(N), m['P'][i]), 2))))
        for a, b in pairs_t:
            tn += 1
            if a != b: tb.append((tag, kind, a, b))
check('A11 in the model of the Prime\'s 12 digits, every text of the main page and of the page of every number (chi-square, the p-value, the MAD '
      'and its words, and each digit\'s z, shares and expected count) is the exact number\'s text, for the three tests of six sets (%d texts)' % tn,
      not tb, tb[:5])
# the texts of the drawn main page, against the exact numbers' texts
hm_, res_, err_ = run(lambda h: (h.tap(*K1), h.press('Right', 'Right', 'Right', 'Right', 'Right', 'Right', 'Right'), h.tap(*K2),
                                 h.tap(*K3), h.press('Left')))
dr = pages(hm_, 'bjDraw')
want = []
for kind, sel, idx in ((1, 1, 0), (1, 8, 8), (2, 1, 9), (3, 1, 10), (3, 90, 11)):
    cnt = REF.counts(pairs_dec(NELSON), kind)
    l1, l2, l3, t = main_texts(kind, cnt, sel)
    want.append((idx, l1, l2, l3))
dbad = []
for idx, l1, l2, l3 in want:
    pg = dr[idx] if idx < len(dr) else None
    if not pg or one(pg, 6, 160) != l1 or one(pg, 6, 173) != l2 or one(pg, 6, 186) != l3:
        dbad.append((idx, [one(pg, 6, y) for y in (160, 173, 186)] if pg else None, (l1, l2, l3)))
check('A12 the drawn main page writes the exact numbers\' texts for Arizona v. Nelson: the first digit with the first and the eighth bar picked, the '
      'second digit, and the first two digits with the first and the last bar picked (%d frames)' % len(dr), err_ is None and not dbad, dbad[:2])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run()
w = last(h, 'bjWelcome') or (h.pages[0] if h.pages else None)
l1, l2, l3, tN = main_texts(1, REF.counts(pairs_dec(NELSON), 1))
check('B1 the opening page waits for a key; the first frame is Arizona v. Nelson\'s first digits; Esc quits and BenfordLab returns its summary; '
      'BJ_VALS is {N, test, chi-square, df, p, MAD} ("%s")' % res,
      err is None and res == 'BenfordLab: first digits, MAD 0.1685, nonconformity; see BJ_VALS'
      and [round(float(v), 6) for v in G(h, 'BJ_VALS')] == [23, 1, round(float(tN['chi']), 6), 8, round(float(tN['p']), 6), round(float(tN['mad']), 6)]
      and one(pages(h, 'bjDraw')[0], 6, 2) == 'First digits: Arizona v. Nelson', (res, err))
h, res, err = run(lambda h: (h.tap(*K2), h.tap(*K3), h.tap(*K1)))
titles = [one(p, 6, 2) for p in pages(h, 'bjDraw')]
subs = [one(p, 6, 19) for p in pages(h, 'bjDraw')]
check('B2 the soft keys 1st, 2nd and 1st 2 change the test (titles %s), and the second line names a line in place of dots for the 90 bars'
      % titles, err is None and titles == ['First digits: Arizona v. Nelson', 'Second digits: Arizona v. Nelson', 'First two digits: Arizona v. Nelson',
                                         'First digits: Arizona v. Nelson'] and subs[2].endswith('Line: Benford\'s law.') and subs[1].endswith('Dots: Benford\'s law.'),
      (titles, subs))
h, res, err = run(lambda h: (h.tap(40 + 272 * 7 / 9 + 15, 100), h.press('Right'), h.press('Right'), h.press('Left', 'Left', 'Left'),
                             h.tap(41, 140), h.tap(311, 50), h.tap(20, 100), h.tap(200, 200)))
sel_seq = [one(p, 6, 186).split(':')[0] for p in pages(h, 'bjDraw')]
check('B3 a tap on a bar picks it, Left and Right step through the bars and wrap around, and a tap outside the chart changes nothing (%s)' % sel_seq,
      err is None and sel_seq == ['Digit 1', 'Digit 8', 'Digit 9', 'Digit 1', 'Digit 9', 'Digit 8', 'Digit 7', 'Digit 1', 'Digit 9', 'Digit 9', 'Digit 9'], sel_seq)
h, res, err = run(lambda h: (h.tap(*K4), h.press('Right'), h.press('Right'), h.tap(40 + round(272 * math.log10(2)), 180),
                             h.drag([(100, 180), (150, 182), (200, 184)]), h.press('Left'), h.tap(30, 175), h.press('Left'), h.press('Esc'),
                             h.tap(*K4), h.press('Enter')))
un = pages(h, 'bjUnits')
facs = [one(p, 6, 2) for p in un]
check('B4 Units opens the page that changes the units at the factor 1.00; Right steps by 0.01 of a power of ten, a tap or a drag on the track '
      'sets the factor, Left steps back and wraps from 1.00 to 9.77, a tap at the far left gives 1.00, and Esc or Enter goes back (%s)' % facs[:12],
      err is None and facs[0] == 'Every value %s 1.00: the first digits' % TIMES and facs[1] == 'Every value %s 1.02: the first digits' % TIMES
      and facs[2] == 'Every value %s 1.05: the first digits' % TIMES and any('2.00' in f for f in facs) and any('9.77' in f for f in facs)
      and len(pages(h, 'bjDraw')) == 3, facs)
ch_units = [one(p, 6, 150) for p in un]
o_nel = REF.counts(pairs_dec(NELSON), 1)
check('B5 at the factor 1.00 the page shows the main page\'s chi-square (%s)' % ch_units[0],
      ch_units[0] == '%s = %s with 8 df, %s' % (CHI, fx(REF.tests(o_nel, 1)['chi'], 2), pv(REF.tests(o_nel, 1)['p'])), ch_units[:2])
h, res, err = run(lambda h: (h.tap(*K3), h.tap(*K5), h.press('Right', 'Right', 'Left', 'Left', 'Left'), h.tap(100, 100), h.press('Enter', 'Esc'),
                             h.tap(*K1), h.tap(*K5), h.press('Enter')))
ev = [p for p in h.pages if p.texts and any(t.text.startswith('Every number') for t in p.texts)]
evt = [[t.text for t in p.texts if t.text.startswith('Every number')][0] for p in ev]
check('B6 Every lists every number: for the first two digits nine pages of ten rows (%s ...), Right and a tap go on, Left goes back and wraps, Esc '
      'goes back to the chart; for the first digit one page that any key closes' % evt[:4],
      err is None and evt[:6] == ['Every number: First two digits (1 of 9)', 'Every number: First two digits (2 of 9)', 'Every number: First two digits (3 of 9)',
                                  'Every number: First two digits (2 of 9)', 'Every number: First two digits (1 of 9)', 'Every number: First two digits (9 of 9)']
      and evt[6:8] == ['Every number: First two digits (1 of 9)', 'Every number: First two digits (2 of 9)'] and evt[-1] == 'Every number: First digits', evt)
pg9 = ev[0]
rows = sorted(set(t.y for t in pg9.texts if t.x == 12 and 42 < t.y < 199))
tk = REF.tests(REF.counts(pairs_dec(NELSON), 3), 3)
cells_ok = all(at(pg9, 12, 42 + 14 * (i + 1)) == ['%d' % (10 + i)] for i in range(10))
vals_ = [t.text for t in pg9.texts if t.y == 56]
check('B7 the first page of every number for the first two digits has ten rows, 10 to 19, each with its count, expected count, the two shares and '
      'z from the exact numbers (row 10: %s), and the orange rows are those whose z is above 1.96' % vals_,
      len(rows) == 10 and cells_ok and vals_ == ['10', '0', fx(23 * tk['P'][0], 2), '0.0%', fx(100 * tk['P'][0], 1) + '%', fx(tk['z'][0], 2)]
      and all((int(t.color) == 0xFF4500) == (float(tk['z'][(int(t.y) - 42) // 14 - 1]) > 1.96) for t in pg9.texts if 42 < t.y < 199 and t.x == 12), vals_)
h, res, err = run(lambda h: (h.tap(*K6).choose(0), h.press('Enter').choose(2), h.tap(*K6).choose(1)))
dr = pages(h, 'bjDraw')
check('B8 the menu (Enter or the soft key Menu): Esc changes nothing; the growth set and Nelson\'s checks load with their notes (%s)'
      % [one(p, 6, 199) for p in dr[1:4]],
      err is None and one(dr[1], 6, 2) == 'First digits: Arizona v. Nelson' and one(dr[2], 6, 2) == 'First digits: $100 at 7% a year'
      and one(dr[2], 6, 199) == '$100 growing 7% a year: 201 values.' and one(dr[3], 6, 199) == 'The 23 checks of State of Arizona v. Nelson.'
      and [c.title for c in h.chooses] == ['BenfordLab'] * 3 and len(h.chooses[0].items) == 8, [one(p, 6, 2) for p in dr])
refuse = [({'mdN': 19}, 'How many must be a whole number from 20 to 2,000, so nothing was changed.'),
          ({'mdN': 2001}, 'How many must be a whole number from 20 to 2,000, so nothing was changed.'),
          ({'mdN': 20.5}, 'How many must be a whole number from 20 to 2,000, so nothing was changed.'),
          ({'mdS': -1}, 'The seed must be a whole number from 0 to 9,999, so nothing was changed.'),
          ({'mdS': 10000}, 'The seed must be a whole number from 0 to 9,999, so nothing was changed.'),
          ({'mdS': 2.5}, 'The seed must be a whole number from 0 to 9,999, so nothing was changed.'), (CANCEL, None)]
rb = []
for ans, msg in refuse:
    h, res, err = run(lambda h, ans=ans: (h.tap(*K6).choose(3).answer(ans)))
    dr = pages(h, 'bjDraw')
    if err or boxes(h) != ([msg] if msg else []) or one(dr[-1], 6, 2) != 'First digits: Arizona v. Nelson' or int(G(h, 'bjN')) != 23:
        rb.append((ans, boxes(h), err))
h, res, err = run(lambda h: (h.tap(*K6).choose(3).answer({'mdN': 2000, 'mdS': 9999}), h.tap(*K6).choose(3).answer(CANCEL)))
dr = pages(h, 'bjDraw')
check('B9 Made-up amounts: the form\'s Cancel and each refusal (How many 19, 2,001 or 20.5; seed -1, 10,000 or 2.5) change nothing, each refusal '
      'with its sentence; 2,000 amounts with the seed 9,999 load, and a Cancel after them keeps them (%s)' % one(dr[1], 6, 19),
      not rb and err is None and one(dr[1], 6, 2) == 'First digits: Made-up amounts' and one(dr[1], 6, 19).startswith('2,000 values.')
      and one(dr[1], 6, 199) == 'Each first digit was equally likely.' and int(G(h, 'bjN')) == 2000 and len(h.inputs) == 2
      and h.inputs[0].title == 'Made-up amounts', rb)
d1cases = [(None, 'D1 could not be read, so nothing was changed: open the Statistics 1Var app once, type your values in D1, and choose this again.'),
           ('num', 'D1 does not hold a list of numbers, so nothing was changed.'),
           ([], 'D1 is empty, so nothing was changed: type your values in D1 of the Statistics 1Var app, or put them there with DataLoad.'),
           ('text', 'D1 holds something that is not a number, so nothing was changed.'),
           ([5.0, 0.0, -3.0] * 3 + [7.0] * 6, 'D1 has fewer than 10 values above 0, which is too few to compare with Benford\'s law, so nothing was changed.')]
db = []
for d1, msg in d1cases:
    def setup(h, d1=d1):
        if d1 == 'num': h.globals_['D1'] = 5.0
        elif d1 == 'text': h.globals_['D1'] = [3.0, 'abc', 4.0]
        elif d1 is not None: h.globals_['D1'] = [float(v) for v in d1]
    h, res, err = run(lambda h: h.tap(*K6).choose(4), setup=setup)
    if err or boxes(h) != [msg] or int(G(h, 'bjN')) != 23: db.append((d1 if not isinstance(d1, list) else len(d1), boxes(h), err))
mix = [0.0, -2.5] + [float(v) for v in range(1, 31)] + [0.0]
h, res, err = run(lambda h: h.tap(*K6).choose(4), app={'D1': mix})
dr = pages(h, 'bjDraw')
h2, res2, err2 = run(lambda h: (h.tap(*K6).choose(4), h.tap(*K5)), app={'D1': mix})
evd = [p for p in h2.pages if p.texts and any(t.text.startswith('Every number') for t in p.texts)]
check('B10 My values in D1: D1 that cannot be read, that holds one number, that is empty, that holds text, or that has fewer than 10 values above 0 '
      'is refused with its sentence and changes nothing; 33 values with three of 0 or below give 30 values, a note that says so, and a source '
      'line on the page of every number (%s)' % (one(evd[0], 12, 26) if evd else None),
      not db and err is None and one(dr[1], 6, 2) == 'First digits: My values in D1' and one(dr[1], 6, 199) == '3 values of 0 or below left out of D1.'
      and one(dr[1], 6, 19).startswith('30 values.') and evd and one(evd[0], 12, 26) == '30 values from D1; 3 values of 0 or below left out', db)
h, res, err = run(lambda h: (h.tap(*K6).choose(7), h.press('Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter')))
hp_ = [[t.text for t in p.texts if t.y == 8][0] for p in h.pages if p.texts and any(t.y == 8 and t.text.startswith('BenfordLab help') for t in p.texts)]
esc_ok = []
for k in range(1, 9):
    hk, rk, ek = run(lambda h, k=k: (h.tap(*K6).choose(7), h.press(*(['Enter'] * (k - 1))), h.press('Esc')))
    hp2 = [p for p in hk.pages if p.texts and any(t.y == 8 and t.text.startswith('BenfordLab help') for t in p.texts)]
    esc_ok.append(ek is None and len(hp2) == k and len(pages(hk, 'bjDraw')) == 2)
check('B11 Help has eight pages, %s; a key or a tap goes on, and Esc on any of the eight goes back to the chart' % hp_,
      err is None and len(hp_) == 8 and [x.split(':')[0] for x in hp_] == ['BenfordLab help %d/8' % k for k in range(1, 9)] and all(esc_ok), (hp_, esc_ok))
h, res, err = run(lambda h: (h.tap(*K6).choose(5), h.press('Esc'), h.tap(*K6).choose(6), h.press('Esc'), h.tap(*K6).choose(8)))
check('B12 the menu\'s Change the units and Every number open those pages, and Quit ends the program with its summary',
      err is None and len(pages(h, 'bjUnits')) == 1 and any(t.text == 'Every number: First digits' for p in h.pages for t in p.texts)
      and res == 'BenfordLab: first digits, MAD 0.1685, nonconformity; see BJ_VALS', res)
rets = []
for script, app in ((lambda h: (h.tap(*K2),), None), (lambda h: (h.tap(*K3),), None), (lambda h: (h.press('Enter').choose(2),), None),
                    (lambda h: (h.tap(*K6).choose(4), h.tap(*K3)), {'D1': [float('%.4g' % (10 ** random.Random(7).uniform(0, 5))) for _ in range(10)]})):
    h, res, err = run(lambda h, s=script: s(h), app=app)
    rets.append(res)
tg = REF.tests(REF.counts(gp, 1), 1)
t2 = REF.tests(REF.counts(pairs_dec(NELSON), 2), 2)
check('B13 what BenfordLab returns names the test, the MAD and Nigrini\'s words, or for the second digit, which has no words, the p-value: "%s"; '
      '"%s"; "%s"' % (rets[0], rets[1], rets[2]),
      rets[0] == 'BenfordLab: second digits, MAD %s, p-value %s; see BJ_VALS' % (madtxt(t2['mad'], 2), fx(t2['p'], 4))
      and rets[1] == 'BenfordLab: first two digits, MAD 0.01948, nonconformity; see BJ_VALS'
      and rets[2] == 'BenfordLab: first digits, MAD %s, close conformity; see BJ_VALS' % madtxt(tg['mad'], 1)
      and rets[3].startswith('BenfordLab: first two digits, MAD '), rets)

# screens for part D: the widest numbers: 10,000 values in D1, all in one first digit; a huge chi-square
big = [float(10 ** 4 + i) for i in range(9999)] + [99.0]
run(lambda h: (h.tap(*K6).choose(4), h.tap(*K2), h.tap(*K5), h.press('Esc'), h.tap(*K3), h.press('Right'), h.tap(*K5), h.press(*(['Right'] * 9)),
               h.press('Esc'), h.tap(*K4), h.press('Right'), h.press('Esc'), h.tap(*K1), h.tap(*K5)), app={'D1': big})
run(lambda h: (h.tap(*K6).choose(3).answer({'mdN': 2000, 'mdS': 7}), h.tap(*K2), h.tap(*K5), h.press('Esc'), h.tap(*K3), h.tap(*K5),
               h.press(*(['Right'] * 9)), h.press('Esc'), h.tap(*K4), h.drag([(40, 180), (120, 180), (311, 180)])))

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
_new = os.path.basename(PROG); _cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['BenfordLab'], (_cut[:4], titles_))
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
nitems = max(len(c_.items) for c_ in ALLC)
check('D5 the dialogs: no menu item is longer than 30 characters (the longest %d) and the menu has eight items; the form\'s labels (%s) and help '
      'lines (the longest %d characters) are within 14 and 47; its title is %s'
      % (max(len(i) for c_ in ALLC for i in c_.items), labs, max(len(x) for x in helps), ititles),
      not longi and nitems == 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and ititles == ['Made-up amounts'],
      (longi, labs, helps, ititles))
srcboxes = [(len(mb_lines(mm.replace('"', ''))), mm.replace('"', '')) for mm in msgs]
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words (tools/msgbox_fit_v1.py): the %d boxes of the source (the most '
      'lines any of them takes: %d; none has a number that can change), and the %d different boxes shown above'
      % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and len(shown) == 7 and not any('+' in t_ or 'bj' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
# the widest returned lines the program can build: 10,000 values; each test; chi-square at its largest (10,000 values all in the bar of the
# smallest share, 99: N (1/P - 1)); every form of the p-value; the MAD at its widest digits; every set of words
hr = fresh()
chi_max = 10000 * (1 / float(REF.shares(3)[-1]) - 1)
sweep = []
for kind_s, kind in (('first digits', 1), ('second digits', 2), ('first two digits', 3)):
    mad_t = '0.08888' if kind == 3 else '0.8888'
    if kind == 2:
        sweep += ['BenfordLab: second digits, MAD %s, p-value %s; see BJ_VALS' % (mad_t, p_t) for p_t in ('below 0.0001', '0.8888', '1.0000')]
    else:
        sweep += ['BenfordLab: %s, MAD %s, %s; see BJ_VALS' % (kind_s, mad_t, w_) for w_ in REF.WORDS]
bad_sweep = [r_ for r_ in sweep if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
bad_rets = [r_ for r_ in RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what BenfordLab returns fits the Program Catalog\'s box, as tools/msgbox_fit_v1.py\'s returned_lines() sets it (the name %s, a space and '
      'the text in quotation marks, wrapped at 179 pixels): five lines or fewer, and no line that ends in a sign, for the %d returns of the runs '
      'above and for %d returns built at their widest (every set of words, every form of the p-value, the widest digits; the most lines: %d, %r)'
      % (NAME, len(RETS), len(sweep), len(returned_lines(NAME, longest)), longest),
      not bad_rets and not bad_sweep, (bad_rets[:2], bad_sweep[:2]))
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: no label is wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['1st', '2nd', '1st 2', 'Units', 'Every', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_),
      [(l_, px(l_, 3)) for l_ in labels_])
st = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st.stdout.strip().split('\n')[-1][:120], st.returncode == 0 and 'against the rules: 0' in st.stdout, st.stdout[-400:])
years = {'1881', '1938', '1993', '1995', '1999', '2012', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d different texts read; the years 1881 to 2026 are left alone)'
      % (len(dist) + len(shown)), not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'BenfordLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('BenfordLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/BenfordLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
