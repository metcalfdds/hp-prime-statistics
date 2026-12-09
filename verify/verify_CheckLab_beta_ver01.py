#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_CheckLab_beta_ver01.py -- checks CheckLab beta ver01 (5 Dec 2026, round 55), a candidate for the research methods part: is a
published number right? A result as a paper prints it (a t, an F, a chi-square or a z, with its degrees of freedom and its p-value) is worked
out again, with a curve whose shaded area is the p-value; and a second page works out again one value of a printed table.

Roger, 5 Dec 2026, 22:52: "go!".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with the help pages against verify/round55/source_facts_CheckLab.json.
  A  arithmetic: the chi-square tail's two finite sums, the four p-values, the upper tails and the values with a given tail against SciPy (in
     the harness the normal, t, F and chi-square commands ARE SciPy's functions, so this shows that the formulas are right, not that the
     Prime's commands are); the verdict on a printed p-value against a replica, for the five made-up results and 4,000 random ones; the
     verdict on a table's value, for the three misprints and more; the texts; both pages as drawn.
  B  behaviour: every soft key on both pages, both menus of examples, both forms with Cancel and every refusal, the menu, the four help
     pages, CK_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_CheckLab_beta_ver01.py            (about a minute)
    python3 verify/verify_CheckLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'CheckLab_beta_ver01.txt')
NAME = 'CheckLab_beta_ver01'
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
    """an exact number's text as kzF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('kzInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of CheckLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('CheckLab()'); err = None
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
check('S1 the first line is the pragma; the header names CheckLab beta ver01, its date, Roger\'s word and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// CHECKLAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '22:52: "go!".' in SRC
      and 'verify_CheckLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, kzGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT CheckLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of CheckLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the six INPUT forms is a number field, {name,[0]} (%d fields), a local of its routine' % len(fnames),
      len(forms) == 6 and len(fnames) == 27 and set(fnames) == {'tyV', 'tyA', 'tyB', 'tyP', 'tyS', 'tyQ', 'ttA', 'ttB', 'ttR', 'ttV', 'ttC'}
      and all(f_.count('{') == f_.count('[0]') for f_ in forms), (len(forms), fnames))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'CheckLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only CheckLab() and CK_VALS are EXPORTed; the other %d routines begin with kz, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and CheckLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['CK_VALS', 'CheckLab'] and all(n.startswith('kz') for n in heads if n != 'CheckLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'CheckLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('ck_vals', 'checklab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of CheckLab\'s %d routines, %d variables of the file, CK_VALS and CheckLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'kzMsg\((.*)\);', SRC)
check('S8 each of the %d message boxes is a refusal that says nothing was changed; MSGBOX is called only in kzMsg' % len(msgs),
      len(msgs) == 15 and all('so nothing was changed."' in m_ for m_ in msgs) and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(kz[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('kz'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'kz' + nm) is None or body(SRC, 'kz' + nm).replace('kz', 'fj') != body(flsrc, 'fj' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix', not diff_, diff_)
FACTS = json.load(open(os.path.join(HERE, 'round55', 'source_facts_CheckLab.json'), encoding='utf-8'))
nu, crc, ast = FACTS['nuijten_2016'], FACTS['crc_2000'], FACTS['abramowitz_stegun_1972']
cite = ['Nuijten, M. B., et al. (2016). The prevalence of statistical', 'reporting errors in psychology (1985-2013). Behavior', 'Research Methods, 48(4), 1205-1226.',
        'Zwillinger, D., & Kokoska, S. (2000). CRC standard', 'probability and statistics tables and formulae. CRC.',
        'Abramowitz, M., & Stegun, I. A. (Eds.). (1972). Handbook of', 'mathematical functions. National Bureau of Standards.',
        'of 16,695 psychology articles.  In about half of the', 'its own statistic.  In about one article in eight, a',
        'tables of the year 2000, a check of 39,164 printed values', 'found 2,834 wrong ones.  Its t-table prints 0.290 where',
        'The five results of the menu Made-up results are made up.']
check('S11 the help pages give the three sources and their numbers as source_facts_CheckLab.json has them: 16,695 articles, "about half" for '
      '%s%% and "about one article in eight" for %s%% (Nuijten and others, 2016); 39,164 values checked and 2,834 wrong, 0.290 for 1.290 '
      '(the CRC tables of 2000); and the header says that the article\'s title is given from memory'
      % (nu['percent_articles_with_an_inconsistent_p'], nu['percent_articles_with_a_gross_inconsistency']),
      all(s_ in SRC for s_ in cite) and nu['articles_with_results'] == 16695 and 45 <= nu['percent_articles_with_an_inconsistent_p'] <= 55
      and abs(nu['percent_articles_with_a_gross_inconsistency'] - 12.5) < 1 and (crc['values_checked'], crc['values_wrong']) == (39164, 2834)
      and (crc['examples'][0]['printed'], crc['examples'][0]['right'], crc['examples'][1]['printed']) == ('0.290', '1.290', '3.690')
      and (ast['examples'][0]['printed'], ast['examples'][0]['right']) == ('15.764', '15.767')
      and 'title is given from memory and was not read on that page' in SRC, [s_ for s_ in cite if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random
BLUE, GRN_, MAG_, ORNG_, GRAY_, RED_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0, 16711680.0


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def rel(a, b): return abs(a - b) <= 1e-9 * max(abs(b), 1e-300) + 1e-15


def tail(k, v, d1, d2):
    if k == 1: return 2 * SS.t.sf(abs(v), d1)
    if k == 2: return SS.f.sf(v, d1, d2) if v > 0 else 1.0
    if k == 3: return SS.chi2.sf(v, d1) if v > 0 else 1.0
    return 2 * SS.norm.sf(abs(v))


def area(k, v, d1, d2):
    if k == 1: return SS.t.sf(v, d1)
    if k == 4: return SS.norm.sf(v)
    return tail(k, v, d1, d2)


def crit(k, a, d1, d2):
    if k == 1: return SS.t.isf(a, d1)
    if k == 2: return SS.f.isf(a, d1, d2)
    if k == 3: return SS.chi2.isf(a, d1)
    return SS.norm.isf(a)


def verdict(k, v, d1, d2, pp, ds, dp):
    hh, gg, a = 0.5 * 10 ** -ds, 0.5 * 10 ** -dp, abs(v)
    p, lo, hi = tail(k, a, d1, d2), tail(k, a + hh, d1, d2), tail(k, max(0, a - hh), d1, d2)
    ver = 1 if (lo < pp + gg and hi >= pp - gg) else 2
    if ver == 2 and ((pp < 0.05) != (p < 0.05)): ver = 3
    return p, lo, hi, ver


def setres(h, k, v, d1, d2, pp, ds, dp):
    for n_, x_ in zip(('kzK', 'kzV', 'kzD1', 'kzD2', 'kzPP', 'kzDS', 'kzDP'), (k, v, d1, d2, pp, ds, dp)): setg(h, n_, float(x_))
    h.execute('kzCheck()')


def settab(h, k, d1, d2, a, v, dc, src=''):
    for n_, x_ in zip(('kzTK', 'kzTD1', 'kzTD2', 'kzTA', 'kzTV', 'kzTDc'), (k, d1, d2, a, v, dc)): setg(h, n_, float(x_))
    setg(h, 'kzTSrc', src); h.execute('kzTCheck()')


def ar(v):
    s = '%.7f' % (rnd0(v * 1e7) / 1e7)
    while len(s) > 3 and s.endswith('0'): s = s[:-1]
    return s


def segs(pg, color): return [[int(round(a)) for a in s.args[:4]] for s in pg.shapes if s.cmd == 'LINE_P' and s.args[4] == color]


h = fresh(seed=5); badq = []; nq = 0
for d in list(range(1, 41)) + [57, 99, 100, 151, 200]:
    for x in (0.001, 0.05, 0.5, 1, 2.7, 3.84, 7.5, 12, 25, 60, 150, 400):
        nq += 1; got = float(h.execute('kzChiQ(%d, %r)' % (d, x))); want = float(SS.chi2.sf(x, d))
        if not (abs(got - want) <= 1e-10 * want + 1e-300 or abs(got - want) < 1e-13): badq.append((d, x, got, want))
check('A1 the upper tail of chi-square as a finite sum of positive terms (kzChiQ) against SciPy\'s chi2.sf, for %d pairs of degrees of freedom '
      '(1 to 40, 57, 99, 100, 151, 200) and values from 0.001 to 400, to 10 significant digits; at 0 and below it is 1; and the code has no '
      '"1 - " before a CDF' % nq, not badq and float(h.execute('kzChiQ(3, 0)')) == 1 and not re.search(r'1 - \w+_CDF', code), badq[:3])
badt = []; nt = 0
for k, v, d1, d2 in [(1, v, d, 1) for v in (0, 0.5, -1.7, 2.2, 5, -12.5, 40) for d in (1, 2, 7, 28, 100, 200)] + \
                    [(2, v, a, b) for v in (0.2, 1, 3.1, 4.1, 9.5, 60) for a, b in ((1, 1), (1, 40), (2, 57), (5, 200), (200, 3), (30, 30))] + \
                    [(3, v, d, 1) for v in (0.3, 3.7, 15, 80) for d in (1, 2, 8, 9, 60)] + [(4, v, 1, 1) for v in (0, 1.9, -1.96, 3.3, 8)]:
    nt += 1; got = float(h.execute('kzTail(%d, %r, %d, %d)' % (k, v, d1, d2))); ga = float(h.execute('kzArea(%d, %r, %d, %d)' % (k, abs(v), d1, d2)))
    if not (rel(got, tail(k, v, d1, d2)) and rel(ga, area(k, abs(v), d1, d2))): badt.append((k, v, d1, d2, got, tail(k, v, d1, d2)))
check('A2 the p-value of a result (kzTail: two tails for a t and a z, the upper tail for an F and a chi-square) and the upper tail beyond a '
      'value (kzArea) against SciPy, for %d results of the four kinds; an F and a chi-square of 0 have a p-value of 1' % nt,
      not badt and float(h.execute('kzTail(2, 0, 3, 9)')) == 1, badt[:3])
badc = []; nc = 0
for k, a, d1, d2 in [(1, a, d, 1) for a in (0.4, 0.1, 0.05, 0.025, 0.001, 0.0005, 0.0000005) for d in (1, 7, 27, 100, 200)] + \
                    [(2, a, x, y) for a in (0.1, 0.05, 0.01) for x, y in ((1, 1), (4, 10), (2, 57), (200, 200), (9, 3))] + \
                    [(3, a, d, 1) for a in (0.99, 0.5, 0.05, 0.001) for d in (1, 8, 30, 200)] + [(4, a, 1, 1) for a in (0.5, 0.05, 0.025, 0.0000001, 0.9)]:
    nc += 1; got = float(h.execute('kzCrit(%d, %r, %d, %d)' % (k, a, d1, d2)))
    if not (rel(got, crit(k, a, d1, d2)) or abs(got - crit(k, a, d1, d2)) < 1e-12): badc.append((k, a, d1, d2, got, crit(k, a, d1, d2)))
check('A3 the value with a given upper tail (kzCrit) against SciPy\'s isf, for %d cells of tables of the four kinds; an area of 0 or of 1 is '
      'kept inside 0 to 1 before any inverse CDF (%s, %s)' % (nc, float(h.execute('kzCrit(4, 0, 1, 1)')) > 6, float(h.execute('kzCrit(4, 1, 1, 1)')) < -6),
      not badc and 6 < float(h.execute('kzCrit(4, 0, 1, 1)')) < 7 and -7 < float(h.execute('kzCrit(4, 1, 1, 1)')) < -6, badc[:3])

EX = [(1, 2.2, 28, 1, 0.04), (1, 1.7, 28, 1, 0.04), (2, 3.1, 2, 57, 0.03), (3, 3.7, 1, 1, 0.06), (4, 1.9, 1, 1, 0.06)]
exr = []; oke = True
for i, (k, v, d1, d2, pp) in enumerate(EX):
    h.execute('kzEx(%d)' % (i + 1)); p, lo, hi, ver = verdict(k, v, d1, d2, pp, 2, 2)
    got = (float(G(h, 'kzP')), float(G(h, 'kzPLo')), float(G(h, 'kzPHi')), int(G(h, 'kzVer')))
    oke = oke and rel(got[0], p) and rel(got[1], lo) and rel(got[2], hi) and got[3] == ver and (int(G(h, 'kzK')), float(G(h, 'kzV')), int(G(h, 'kzD1')), int(G(h, 'kzD2')), float(G(h, 'kzPP'))) == (k, v, d1, d2, pp)
    exr.append((h.execute('kzLab()'), fx(p, 4), ver))
check('A4 the five made-up results, each with its p-value worked out again and its verdict (1 agrees, 2 does not agree, 3 does not agree and '
      'changes the verdict at 0.05): %s' % exr, oke and [e_[2] for e_ in exr] == [1, 3, 3, 2, 1]
      and [e_[0] for e_ in exr] == ['t(28) = 2.20', 't(28) = 1.70', 'F(2, 57) = 3.10', 'chi-square(1) = 3.70', 'z = 1.90']
      and [e_[1] for e_ in exr] == ['0.0362', '0.1002', '0.0527', '0.0544', '0.0574'], exr)
rg = _random.Random(11); badv = []; cnt = {1: 0, 2: 0, 3: 0}
for _ in range(4000):
    k = rg.choice((1, 2, 3, 4)); ds = rg.choice((0, 1, 2, 3)); dp = rg.choice((2, 3, 4)); d1 = rg.choice((1, 2, 5, 12, 28, 60, 200)); d2 = rg.choice((1, 4, 20, 57, 200))
    v = round(rg.uniform(0, 6) if k != 1 and k != 4 else rg.uniform(-4, 4), ds)
    ptrue = tail(k, v, d1, d2); pp = round(min(1, max(0.0001, ptrue + rg.choice((0, 0, 0, 0.004, -0.004, 0.02, -0.02, 0.2)))), dp)
    if abs(tail(k, abs(v) + 0.5 * 10 ** -ds, d1, d2) - (pp + 0.5 * 10 ** -dp)) < 1e-9 or abs(tail(k, max(0, abs(v) - 0.5 * 10 ** -ds), d1, d2) - (pp - 0.5 * 10 ** -dp)) < 1e-9 or abs(ptrue - 0.05) < 1e-9: continue
    setres(h, k, v, d1, d2, pp, ds, dp); want = verdict(k, v, d1, d2, pp, ds, dp)[3]; cnt[want] += 1
    if int(G(h, 'kzVer')) != want: badv.append((k, v, d1, d2, pp, ds, dp, int(G(h, 'kzVer')), want))
check('A5 the verdict on a printed p-value against a replica that uses SciPy, for 4,000 random results of the four kinds with 0 to 3 decimals '
      'in the statistic and 2 to 4 in the p-value: the printed p-value agrees when the range that the statistic\'s rounding allows meets the '
      'range that the p-value\'s rounding allows, and the verdict changes when the two p-values lie on different sides of 0.05 (agrees %d, does '
      'not agree %d, changes the verdict %d)' % (cnt[1], cnt[2], cnt[3]), not badv and min(cnt.values()) > 100, badv[:3])

TX = [(100, 0.1, 0.29, '1.290', 1000, '0.3862084'), (27, 0.001, 3.69, '3.421', 269, '0.0004995'), (7, 0.0000005, 15.764, '15.767', 3, '0.0000005')]
txr = []; okt = True
for i, (d, a, v, right, units, cut) in enumerate(TX):
    h.execute('kzTEx(%d)' % (i + 1)); r_ = crit(1, a, d, 1)
    okt = okt and rel(float(G(h, 'kzTR')), r_) and fx(r_, 3) == right and int(G(h, 'kzTU')) == units and int(G(h, 'kzTVer')) == 3 and ar(float(G(h, 'kzTAr'))) == cut and rel(float(G(h, 'kzTAr')), area(1, v, d, 1))
    txr.append((h.execute('kzTLab()'), fx(v, 3), fx(r_, 3), units, ar(area(1, v, d, 1))))
more = []
for k, d1, d2, a, v, dc, wantver, wantu in ((1, 20, 1, 0.05, 1.725, 3, 1, 0), (1, 20, 1, 0.05, 1.724, 3, 2, 1), (1, 20, 1, 0.05, 1.726, 3, 2, 1), (1, 20, 1, 0.05, 1.727, 3, 3, 2),
                                            (3, 8, 1, 0.99, 1.646482, 6, 3, 15), (3, 8, 1, 0.99, 1.646497, 6, 1, 0), (2, 4, 10, 0.05, 3.48, 2, 1, 0), (4, 1, 1, 0.025, 1.96, 2, 1, 0), (4, 1, 1, 0.025, 2, 0, 1, 0)):
    settab(h, k, d1, d2, a, v, dc); more.append((int(G(h, 'kzTVer')), int(G(h, 'kzTU'))) == (wantver, wantu))
check('A6 the three misprints (the label, the value as printed, the right value, the units of the last place that the printed value is off, '
      'and the upper tail that the printed value cuts off): %s; each is "wrong", and the second cuts off 0.0004995, which is the tail of the '
      'next column, 0.0005.  Nine more cells: right when the printed value is the right value rounded to the places printed, off by one when '
      'it misses by one unit of its last place, wrong otherwise (among them chi-square, 8 df, 0.99: 1.646482 printed for 1.646497, 15 units)' % txr,
      okt and all(more) and [t_[0] for t_ in txr] == ["Student's t, 100 df, upper tail 0.1", "Student's t, 27 df, upper tail 0.001", "Student's t, 7 df, upper tail 0.0000005"]
      and fx(SS.t.isf(0.0005, 27), 3) == '3.690', (txr, more))
texts_ = [h.execute('kzAr(%r)' % v) for v in (0.1, 0.05, 0.0000005, 0.3862084, 1, 0.00000004, 0.5)] + [int(h.execute('kzDecs(%r)' % v)) for v in (2, 2.2, 1.646482, 0.045, -3.125, 0.123456789)] + [int(h.execute('kzDfOK(%r)' % v)) for v in (1, 200, 0, 201, 2.5)]
setres(h, 2, 3.1, 2, 57, 0.03, 2, 2); settab(h, 2, 4, 10, 0.05, 3.48, 2); l2 = (h.execute('kzLab()'), h.execute('kzTLab()'))
settab(h, 3, 8, 1, 0.99, 1.646482, 6); l3 = h.execute('kzTLab()'); settab(h, 4, 1, 1, 0.025, 1.96, 2); l4 = h.execute('kzTLab()')
check('A7 the small routines: an area as text with the zeros at its end left off; the decimals of a typed number; whether a number of degrees '
      'of freedom is a whole number from 1 to 200; the labels (%s)' % [l2, l3, l4],
      texts_ == ['0.1', '0.05', '0.0000005', '0.3862084', '1.0', '0.0', '0.5', 0, 1, 6, 3, 3, 9, 1, 1, 0, 0, 0]
      and l2 == ('F(2, 57) = 3.10', 'F, 4 and 10 df, upper tail 0.05') and l3 == 'Chi-square, 8 df, upper tail 0.99' and l4 == 'Normal z, upper tail 0.025', texts_)

badd = []
for k, v, d1, d2, pp, ds, dp in [e_ + (2, 2) for e_ in EX] + [(1, -2.05, 30, 1, 0.049, 2, 3), (2, 4.1, 1, 40, 0.04, 2, 2), (3, 25.3, 9, 1, 0.003, 1, 3), (4, 5.2, 1, 1, 0.5, 1, 2), (1, 0, 5, 1, 0.9, 0, 2)]:
    setres(h, k, v, d1, d2, pp, ds, dp); setg(h, 'kzNote', ''); h.execute('kzDraw()'); pg = h.pages[-1]; t = alltext(pg); p, lo, hi, ver = verdict(k, v, d1, d2, pp, ds, dp)
    if k in (1, 4): b_ = max(4, min(abs(v) + 1, 12)); a_ = -b_
    else: a_ = 0; b_ = max(crit(k, 0.001, d1, d2), 1.2 * v)
    xs = [a_ + (b_ - a_) * (i - 1) / 150 for i in range(1, 152)]
    shaded = [i for i, x in zip(range(1, 152), xs) if (abs(x) >= abs(v) - 1e-12 if k in (1, 4) else x >= v - 1e-12)]
    blue = sorted(set(s_[0] for s_ in segs(pg, BLUE))); want_blue = sorted([8 + 2 * i for i in shaded] + [9 + 2 * i for i in shaded])
    mag = sorted(set(s_[0] for s_ in segs(pg, MAG_))); want_mag = []
    if ver != 1:
        q = crit(k, pp / 2 if k in (1, 4) else pp, d1, d2)
        want_mag = sorted(set(rnd0(10 + 300 * (x - a_) / (b_ - a_)) for x in ([q, -q] if k in (1, 4) else [q]) if a_ <= x <= b_))
    want_t = ['As printed: %s, p = %s' % (h.execute('kzLab()'), fx(pp, dp)), 'Worked out again: p is below 0.0001.' if p < 0.00005 else 'Worked out again: p = %s.' % fx(p, 4),
              "With the statistic's rounding: from %s to %s." % (fx(lo, 4), fx(hi, 4)),
              ['The printed p-value agrees.', 'The printed p-value does not agree.', 'It does not agree, and the verdict changes.'][ver - 1]]
    if ver != 1: want_t.append('Magenta: where the statistic would be for p = %s.' % fx(pp, dp))
    if ver == 3: want_t.append('At the 0.05 level one p-value rejects, and the other does not.')
    edge = [x for x in blue if abs((a_ + (b_ - a_) * ((x - 8) // 2 - 1) / 150) - (abs(v) if k in (1, 4) else v)) < 1e-9 or abs(abs(a_ + (b_ - a_) * ((x - 8) // 2 - 1) / 150) - abs(v)) < 1e-9]
    ok = (blue == want_blue or set(blue) ^ set(want_blue) <= set(edge) | set(x + 1 for x in edge)) and mag == want_mag and all(w_ in t for w_ in want_t)
    if not ok: badd.append((k, v, [w_ for w_ in want_t if w_ not in t], blue[:4], want_blue[:4], mag, want_mag))
check('A8 the page of a result as drawn, for ten results: the result as printed; the p-value worked out again (or "below 0.0001"); its two ends; '
      'the verdict; the blue columns exactly where the curve\'s x is beyond the statistic (in both tails for a t and a z); and, when the printed '
      'p-value does not agree, magenta dashes where the statistic would be for the printed p-value (one place for an F and a chi-square, two for '
      'a t and a z)', not badd, badd[:1])
badd = []
for i in (1, 2, 3):
    h.execute('kzTEx(%d)' % i); setg(h, 'kzNote', ''); h.execute('kzTDraw()'); pg = h.pages[-1]; t = alltext(pg); d, a, v, right, units, cut = TX[i - 1]
    want_t = [txr[i - 1][0], 'As printed', fx(v, 3), 'Worked out again', right, 'The printed value is wrong.', 'It misses by %s units of its last place.' % fx(units, 0),
              'The right value to two more places: %s.' % fx(crit(1, a, d, 1), 5), 'The printed value cuts off an upper tail of %s.' % cut,
              ['Zwillinger and Kokoska (2000), page 166: 0.290 for 1.290.', 'The same page: 3.690 is the right value for a tail of 0.0005.', 'Abramowitz and Stegun (1972), Table 26.10: 15.764 for 15.767.'][i - 1]]
    if not all(w_ in t for w_ in want_t): badd.append((i, [w_ for w_ in want_t if w_ not in t]))
settab(h, 1, 20, 1, 0.05, 1.725, 3); h.execute('kzTDraw()'); t1 = alltext(h.pages[-1]); settab(h, 1, 20, 1, 0.05, 1.724, 3); h.execute('kzTDraw()'); t2 = alltext(h.pages[-1])
check('A9 the page of a table\'s value as drawn, for the three misprints: the label, the value as printed, the right value, the verdict, the '
      'units off, the right value to two more places, the upper tail that the printed value cuts off, and the source; a right value says "The '
      'printed value is right." and a value one unit off says "It is off by one in its last place.", each with no line of units',
      not badd and 'The printed value is right.' in t1 and 'It is off by one in its last place.' in t2 and not any('It misses by' in x for x in t1 + t2), badd[:1])
tall = []
for k, v, d1, d2 in ((3, 3.7, 1, 1), (2, 4.1, 1, 40), (3, 0.5, 1, 1), (3, 30, 1, 1), (3, 3.7, 2, 1), (2, 3.1, 2, 57)):
    setres(h, k, v, d1, d2, 0.05, 2, 2); h.execute('kzDraw()'); bl = segs(h.pages[-1], BLUE); tall.append(max(120 - s_[1] for s_ in bl) if bl else 0)
check('A10 with 1 degree of freedom a chi-square curve and an F curve climb without limit toward 0, so the curve is cut off at the top of the '
      'frame at 8 times its height at the statistic, and the shaded tail can be seen: the tallest blue column is 9 or 10 pixels for '
      'chi-square(1) = 3.70 and for F(1, 40) = 4.10, where the whole curve in the frame left 1 or 2; a statistic near 0 needs no cut '
      '(chi-square(1) = 0.50: 23 pixels); and a curve with 2 degrees of freedom is drawn whole (the tallest blue columns of six results, in '
      'pixels: %s)' % tall, tall == [9, 9, 23, 0, 12, 4], tall)

# ================================================================ B. behaviour
print('=== B. behaviour')
QUIT = lambda h: (h.tap(*K6), h.choose(4))
ST = lambda h: (int(G(h, 'kzK')), float(G(h, 'kzV')), int(G(h, 'kzD1')), int(G(h, 'kzD2')), float(G(h, 'kzPP')), int(G(h, 'kzDS')), int(G(h, 'kzDP')))
TS = lambda h: (int(G(h, 'kzTK')), int(G(h, 'kzTD1')), int(G(h, 'kzTD2')), float(G(h, 'kzTA')), float(G(h, 'kzTV')), int(G(h, 'kzTDc')))
h, res_, err = run(lambda h: (h.tap(*K4), h.tap(160, 80), h.tap(100, 170), h.tap(60, 20)) + QUIT(h), seed=4)
dr = pages(h, 'kzDraw'); allt = [alltext(p) for p in dr]
check('B1 the opening page, then the page of a result with the first made-up result, t(28) = 2.20 with p = 0.04, which agrees; the empty soft '
      'key and taps on the curve, on the lines and on the title do nothing (%s)' % res_,
      'As printed: t(28) = 2.20, p = 0.04' in allt[0] and 'The printed p-value agrees.' in allt[0] and bool(pages(h, 'kzWelcome')) and len(dr) >= 5
      and ST(h) == (1, 2.2, 28, 1, 0.04, 2, 2) and not err and res_ == 'CheckLab: printed p 0.04 agrees; table value wrong; see CK_VALS', (res_, err))
sts = []
for i in range(1, 6):
    h, res_, err = run(lambda h, i=i: (h.tap(*K2), h.choose(i)) + QUIT(h), seed=4); sts.append((ST(h)[:5], int(G(h, 'kzVer')), any('A made-up result, number %d of 5.' % i in alltext(p) for p in pages(h, 'kzDraw')), err))
h, res_, err = run(lambda h: (h.tap(*K2), h.choose(3), h.tap(*K2), h.choose(0)) + QUIT(h), seed=4)
check('B2 Cases on the page of a result opens the menu of five made-up results; each one is set, with a note of one frame; Esc at the menu '
      'changes nothing', [s_[0] for s_ in sts] == EX and [s_[1] for s_ in sts] == [1, 3, 3, 2, 1] and all(s_[2] and not s_[3] for s_ in sts)
      and ST(h)[:5] == EX[2] and not err, (sts, err))
tss = []
for i in range(1, 4):
    h, res_, err = run(lambda h, i=i: (h.tap(*K3), h.tap(*K2), h.choose(i), h.tap(*K4), h.tap(100, 70)) + QUIT(h), seed=4); tss.append((TS(h)[1], TS(h)[3], TS(h)[4], int(G(h, 'kzPg')), err))
h, res_, err = run(lambda h: (h.tap(*K3), h.tap(*K2), h.choose(0), h.tap(*K3), h.tap(*K3), h.press('Esc'), h.tap(*K3), h.tap(*K2), h.choose(2), h.press('Esc'), h.press('Esc')), seed=4)
menus = [tuple(s_.menu) for s_ in h.screens if s_.menu]
check('B3 Table opens the page of a table\'s value, whose third soft key reads Result; its Cases opens the menu of three misprints, and each '
      'is set; Esc at that menu changes nothing; Result goes back; on the page of a table\'s value the Esc key goes back to the page of a '
      'result, and there the Esc key ends the program (%s)' % res_,
      [t_[:3] for t_ in tss] == [(100, 0.1, 0.29), (27, 0.001, 3.69), (7, 0.0000005, 15.764)] and all(t_[3] == 2 and not t_[4] for t_ in tss)
      and ('Type', 'Cases', 'Table', '', 'Help', 'Menu') in menus and ('Type', 'Cases', 'Result', '', 'Help', 'Menu') in menus
      and TS(h)[1] == 27 and int(G(h, 'kzPg')) == 1 and res_ == 'CheckLab: printed p 0.04 agrees; table value wrong; see CK_VALS' and not err, (tss, res_, err))
got = []
for kind, ans, want, ver in ((1, [2.05, 30, 0.049, 2, 3], (1, 2.05, 30, 1, 0.049, 2, 3), 1), (2, [4.1, 1, 40, 0.04, 2, 2], (2, 4.1, 1, 40, 0.04, 2, 2), 2),
                             (3, [3.7, 1, 0.06, 2, 2], (3, 3.7, 1, 1, 0.06, 2, 2), 2), (4, [-1.9, 0.06, 1, 2], (4, -1.9, 1, 1, 0.06, 1, 2), 1), (1, [-1.7, 28, 0.04, 2, 2], (1, -1.7, 28, 1, 0.04, 2, 2), 3)):
    h, res_, err = run(lambda h, kind=kind, ans=ans: (h.tap(*K1), h.choose(kind), h.answer(ans)) + QUIT(h), seed=4)
    got.append(ST(h) == want and int(G(h, 'kzVer')) == ver == verdict(*want)[3] and any('Your own result.' in alltext(p) for p in pages(h, 'kzDraw')) and not err and not h.msgboxes)
h, res_, err = run(lambda h: (h.tap(*K1), h.choose(0), h.tap(*K1), h.choose(2), h.answer(CANCEL), h.tap(*K1), h.choose(4), h.answer(CANCEL)) + QUIT(h), seed=4)
check('B4 Type on the page of a result: a t, an F, a chi-square and a z of the student\'s own are set and worked out, with a note (a t and a z '
      'may be below 0, and the sign changes nothing); Esc at the menu of kinds and Cancel on a form change nothing', all(got) and ST(h) == (1, 2.2, 28, 1, 0.04, 2, 2)
      and not h.msgboxes and not err, (got, err))
REF = [(1, [2.2, 28, 0.04, 5, 2], 'The decimals of the statistic must be a whole number from 0 to 4, so nothing was changed.'),
       (1, [2.2, 28, 0.04, 1.5, 2], 'The decimals of the statistic must be a whole number from 0 to 4, so nothing was changed.'),
       (1, [2.2, 28, 0.04, 2, 1], 'The decimals of the p-value must be 2, 3 or 4, so nothing was changed.'),
       (1, [2.2, 28, 0.04, 2, 5], 'The decimals of the p-value must be 2, 3 or 4, so nothing was changed.'),
       (1, [10000, 28, 0.04, 2, 2], 'The statistic must be from 0 to 9,999 (a t or a z may also be below 0), so nothing was changed.'),
       (3, [-1, 1, 0.04, 2, 2], 'The statistic must be from 0 to 9,999 (a t or a z may also be below 0), so nothing was changed.'),
       (2, [-0.5, 2, 9, 0.04, 2, 2], 'The statistic must be from 0 to 9,999 (a t or a z may also be below 0), so nothing was changed.'),
       (1, [2.205, 28, 0.04, 2, 2], 'The statistic has more decimals than the form says, so nothing was changed.'),
       (1, [2.2, 0, 0.04, 2, 2], 'The degrees of freedom must be a whole number from 1 to 200, so nothing was changed.'),
       (3, [2.2, 2.5, 0.04, 2, 2], 'The degrees of freedom must be a whole number from 1 to 200, so nothing was changed.'),
       (2, [2.2, 201, 5, 0.04, 2, 2], 'The degrees of freedom must be a whole number from 1 to 200, so nothing was changed.'),
       (2, [3.1, 2, 0, 0.03, 2, 2], 'The second degrees of freedom must be a whole number from 1 to 200, so nothing was changed.'),
       (1, [2.2, 28, 0, 2, 2], 'The p-value must be from 0.0001 to 1, so nothing was changed.'),
       (4, [2.2, 1.5, 2, 2], 'The p-value must be from 0.0001 to 1, so nothing was changed.'),
       (1, [2.2, 28, 0.045, 2, 2], 'The p-value has more decimals than the form says, so nothing was changed.')]
h, res_, err = run(lambda h: tuple(x for kind, ans, _m in REF for x in (h.tap(*K1), h.choose(kind), h.answer(ans))) + QUIT(h), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B5 the form of a result refuses, each time with the one rule that was broken and with nothing changed: decimals of the statistic outside '
      '0 to 4 or not whole; decimals of the p-value outside 2 to 4; a statistic above 9,999, or an F or a chi-square below 0; a statistic with more '
      'decimals than the form says; degrees of freedom of 0, 2.5 or 201; second degrees of freedom of 0; a p-value of 0 or 1.5; a p-value with more '
      'decimals than the form says (%d refusals)' % len(mb), mb == [r_[2] for r_ in REF] and ST(h) == (1, 2.2, 28, 1, 0.04, 2, 2) and not err, (mb[:2], err))
got = []
for kind, ans, want, ver in ((1, [20, 0.05, 1.725, 3], (1, 20, 1, 0.05, 1.725, 3), 1), (1, [20, 0.05, 1.724, 3], (1, 20, 1, 0.05, 1.724, 3), 2),
                             (3, [8, 0.99, 1.646482, 6], (3, 8, 1, 0.99, 1.646482, 6), 3), (2, [4, 10, 0.05, 3.48, 2], (2, 4, 10, 0.05, 3.48, 2), 1), (4, [0.025, 1.96, 2], (4, 1, 1, 0.025, 1.96, 2), 1)):
    h, res_, err = run(lambda h, kind=kind, ans=ans: (h.tap(*K3), h.tap(*K1), h.choose(kind), h.answer(ans)) + QUIT(h), seed=4)
    got.append(TS(h) == want and int(G(h, 'kzTVer')) == ver and G(h, 'kzTSrc') == '' and any('A value of your own table.' in alltext(p) for p in pages(h, 'kzTDraw')) and not err and not h.msgboxes)
TREF = [(1, [20, 0.05, 1.725, 7], 'The decimals of the printed value must be a whole number from 0 to 6, so nothing was changed.'),
        (1, [0, 0.05, 1.725, 3], 'The degrees of freedom must be a whole number from 1 to 200, so nothing was changed.'),
        (2, [4, 201, 0.05, 3.48, 2], 'The second degrees of freedom must be a whole number from 1 to 200, so nothing was changed.'),
        (1, [20, 0, 1.725, 3], "The upper tail's area must be from 0.0000001 to 0.9999999, so nothing was changed."),
        (4, [1, 1.96, 2], "The upper tail's area must be from 0.0000001 to 0.9999999, so nothing was changed."),
        (1, [20, 0.05, 10000, 3], 'The printed value must be from 0 to 9,999 (a t or a z may also be below 0), so nothing was changed.'),
        (3, [8, 0.99, -1, 3], 'The printed value must be from 0 to 9,999 (a t or a z may also be below 0), so nothing was changed.'),
        (1, [20, 0.05, 1.7255, 3], 'The printed value has more decimals than the form says, so nothing was changed.'),
        (2, [1, 1, 0.0000001, 5, 2], 'The right value for these numbers is 10,000 or more, which this page cannot show, so nothing was changed.'),
        (1, [1, 0.00001, 5, 2], 'The right value for these numbers is 10,000 or more, which this page cannot show, so nothing was changed.')]
h, res_, err = run(lambda h: (h.tap(*K3), h.tap(*K1), h.choose(0), h.tap(*K1), h.choose(1), h.answer(CANCEL)) + tuple(x for kind, ans, _m in TREF for x in (h.tap(*K1), h.choose(kind), h.answer(ans))) + QUIT(h), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B6 Type on the page of a table\'s value: a value of a t, a chi-square, an F and a z table is set and worked out (right, off by one, '
      'wrong), with a note and with no source line; Esc at the menu of kinds and Cancel change nothing; and the form refuses, each time with the '
      'one rule that was broken: decimals of 7; degrees of freedom of 0; second degrees of freedom of 201; an upper tail of 0 or of 1; a printed '
      'value of 10,000, or a chi-square below 0; a printed value with more decimals than the form says; and a cell whose right value is 10,000 '
      'or more (%d refusals)' % len(mb), all(got) and mb == [r_[2] for r_ in TREF] and TS(h) == (1, 100, 1, 0.1, 0.29, 3) and not err, (got, mb[:2], err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(2),
                              h.press('Enter'), h.choose(3), h.press('Esc'), h.press('Enter'), h.choose(4)), seed=4)
check('B7 the menu: Esc closes it; A value of a table (2); A result of a paper (1); Help (3) and Esc; Quit (4) ends the program from either page',
      len(pages(h, 'kzTDraw')) >= 2 and int(G(h, 'kzPg')) == 2 and len([p for p in h.pages if p.func == 'kzPgEnd']) == 1 and res_.startswith('CheckLab: ') and res_.endswith('; see CK_VALS') and not err, (res_, err))
okh, hp_titles = True, []
for stop in range(1, 5):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 4 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'kzPgEnd' for t in alltext(p) if t.startswith('CheckLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'kzDraw')) >= 2
    hp_titles = t_
h, res_, err = run(lambda h: (h.tap(*K3), h.tap(*K5), h.press('Esc')) + QUIT(h), seed=4)
check('B8 the four help pages, in order, each left by Esc back to the page that was in sight: %s' % hp_titles, okh and len(hp_titles) == 4 and len(pages(h, 'kzTDraw')) >= 2 and not err)
h, res_, err = run(lambda h: (h.tap(*K2), h.choose(2), h.tap(*K3), h.tap(*K1), h.choose(1), h.answer([20, 0.05, 1.724, 3])) + QUIT(h), seed=6); tv = [float(x) for x in G(h, 'CK_VALS')]
h2, res2, err2 = run(lambda h: (h.tap(*K2), h.choose(4), h.tap(*K3), h.tap(*K1), h.choose(1), h.answer([20, 0.05, 1.725, 3])) + QUIT(h), seed=6)
check('B9 CK_VALS holds the kind, the statistic, the degrees of freedom, the p-value as printed, the p-value worked out again, the verdict, the '
      'table\'s right value, its units off and its verdict (%s); the program returns "%s", and for a p-value that only does not agree and a right '
      'value "%s"' % ([round(x, 4) for x in tv], res_, res2), tv[:5] == [1.0, 1.7, 28.0, 1.0, 0.04] and rel(tv[5], tail(1, 1.7, 28, 1)) and tv[6] == 3 and rel(tv[7], crit(1, 0.05, 20, 1)) and tv[8:] == [1.0, 2.0]
      and res_ == 'CheckLab: printed p 0.04 changes the verdict; table value off by one; see CK_VALS'
      and res2 == 'CheckLab: printed p 0.06 does not agree; table value right; see CK_VALS' and not err and not err2, (tv, res_, res2))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
for k, v, d1, d2, pp, ds, dp in ((2, 9999.9999, 200, 200, 0.0001, 4, 4), (1, -9999.9999, 200, 1, 0.9999, 4, 4), (3, 9999.9999, 200, 1, 0.0001, 4, 4), (4, -9999.9999, 1, 1, 0.0001, 4, 4),
                                 (2, 0, 1, 1, 0.9999, 4, 4), (3, 0, 1, 1, 0.0499, 0, 4), (1, 0, 1, 1, 0.0499, 0, 4), (2, 3.9999, 200, 200, 0.0499, 4, 4), (3, 222.2222, 200, 1, 0.9999, 4, 4)):
    setres(hw, k, v, d1, d2, pp, ds, dp)
    for nt_ in ('', 'A made-up result, number 5 of 5.', 'Your own result.'):
        setg(hw, 'kzNote', nt_); hw.execute('kzDraw()')
for k, d1, d2, a, v, dc in ((2, 200, 200, 0.0000001, 9999.999999, 6), (1, 200, 1, 0.9999999, -9999.999999, 6), (3, 200, 1, 0.0000001, 9999.999999, 6), (4, 1, 1, 0.9999999, -9999.999999, 6),
                            (2, 1, 2, 0.0001, 0, 6), (3, 1, 1, 0.9999999, 0, 0), (2, 2, 1, 0.01, 4999.5, 1), (1, 1, 1, 0.0001, 3183.0988, 4)):
    settab(hw, k, d1, d2, a, v, dc, 'The same page: 3.690 is the right value for a tail of 0.0005.')
    for nt_ in ('', 'A value of your own table.'):
        setg(hw, 'kzNote', nt_); hw.execute('kzTDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B10 the pages at their widest numbers were drawn (an F of 9,999.9999 with 200 and 200 degrees of freedom and four decimals in the p-value; '
      'a printed value of %s9,999.999999; a right value of 4,999.5): %d texts' % (MINUS, len(wide_txt)),
      'As printed: F(200, 200) = 9,999.9999, p = 0.0001' in wide_txt and (MINUS + '9,999.999999') in wide_txt and '4,999.5' in wide_txt
      and 'Worked out again: p is below 0.0001.' in wide_txt, wide_txt[-6:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == sorted(['CheckLab', 'Made-up results', 'Misprints in real tables', 'Which statistic?']), (_cut, titles_))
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
      'lines (the longest %d characters) within 47; their titles %s within 31' % (labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and ititles == ['A result as printed', "A table's value"], (longi, labs, helps, ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"').replace('" + kzMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, the most lines %d; and the %d '
      'different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('kz' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['CheckLab: %s; points: you %s, the rule %s; see CK_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['CheckLab: no plot guessed; see CK_VALS'] + ['CheckLab: %s; %s points; average miss %s; see CK_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['CheckLab: printed p %s %s; table value %s; see CK_VALS' % (a_, b_, c_) for a_ in ('0.04', '0.0001', '1.0000') for b_ in ('agrees', 'does not agree', 'changes the verdict') for c_ in ('right', 'off by one', 'wrong')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what CheckLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with the widest words (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Type', 'Cases', 'Table', 'Result', 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1972', '1985', '2000', '2013', '2016', '2026', '1205', '1226'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years and one citation\'s page numbers are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'CheckLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('CheckLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/CheckLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



