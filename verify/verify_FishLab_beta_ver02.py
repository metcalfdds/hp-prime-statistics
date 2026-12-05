#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_FishLab_beta_ver02.py -- checks FishLab beta ver02 (5 Dec 2026, round 51: help pages 3 and 4 and the page of many ponds say for which
nets the rule's average lands close to the truth; see A11), a candidate: a game of capture and recapture.  A pond holds N fish,
which nobody sees; a first net catches M fish, which are tagged and let go; a second net catches C fish, R of them tagged; the student guesses N, and
so does a rule, (M + 1)(C + 1)/(R + 1) less 1.  A record, and a page of many ponds that draws the rule's guesses beside the exact (hypergeometric)
chances.

Roger, 3 Dec 2026, 07:40, of six games that show principles of statistics: "Shoot--lets do them all".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, ASCII code, LOCAL lines, the forms' number fields, the names, every message box,
     every routine called, the helpers that are MontyLab's word for word, and the history as the three sources give it (verify/round50/source_facts.json).
  A  arithmetic: fjHyper against exact fractions; the rule and help page 2's example; the claims of help pages 3 and 4 from exact averages; the
     second net against the exact chances; the points; forty ponds through the routines with every page worked out; the fish as drawn; many ponds
     against the exact chances; and the bars' bins.
  B  behaviour: every soft key and tap in each state, the guess form's Cancel and four refusals, the put-away, Record with no pond and with ponds,
     Many with Cancel, refusals and Esc in the middle, the settings with Cancel and three refusals, the seed, the menu, the six help pages, FL_VALS
     and the returned line.
  D  layout: as MontyLab's verify script.
  Z  the checked file: candidates/FishLab_beta_ver02_checked.zip holds this source, Checked.

    python3 verify/verify_FishLab_beta_ver02.py            (a few minutes)
    python3 verify/verify_FishLab_beta_ver02.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('candidates', 'FishLab_beta_ver02.txt')
NAME = 'FishLab_beta_ver02'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round50', 'source_facts.json'), encoding='utf-8'))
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
    h.execute('fjInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of FishLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('FishLab()'); err = None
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


def hyper(N, M, C):
    """the exact chances of r = 0 .. min(M, C) tagged fish in the second net, as fractions"""
    return [Fr(comb(M, r) * comb(N - M, C - r), comb(N, C)) for r in range(0, min(M, C) + 1)]


def rule(M, C, r): return Fr((M + 1) * (C + 1), r + 1) - 1


def rnd(x):
    """ROUND(x, 0) of a positive number: a half goes up"""
    return int(Decimal(x.numerator) / Decimal(x.denominator) + Decimal('0.5')) if isinstance(x, Fr) else int(Decimal(str(x)).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def pts(g, n): return max(0, 100 - rnd(Fr(100 * abs(g - n), n)))


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names FishLab beta ver02, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver02" and the header says what changed; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FISHLAB - beta ver02' in SRC and '// beta ver02 (5 Dec 2026): what changed.' in SRC
      and '// beta ver01 (5 Dec 2026): first version.' in SRC and '"Shoot--lets do\n//   them all"' in SRC
      and 'verify_FishLab_beta_ver02.py checks every number' in SRC and 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, fjGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[3-9]', SRC))
m = re.search(r'EXPORT FishLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of FishLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the three INPUTs is a number field, {name,[0]} (%s), each a local of its routine' % fnames,
      len(forms) == 3 and fnames == ['spG', 'msN', 'msP', 'seM', 'seB', 'seS'] and all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'FishLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only FishLab() and FL_VALS are EXPORTed; the other %d routines begin with fj, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and FishLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['FL_VALS', 'FishLab'] and all(n.startswith('fj') for n in heads if n != 'FishLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'FishLab')
theirs = {}
for p_ in sorted(glob.glob('programs/*.txt') + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', io.open(p_, encoding='utf-8', errors='ignore').read())):
        if w_.lower() in mine or w_.lower() in ('fl_vals', 'fishlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of FishLab\'s %d routines, %d variables of the file, FL_VALS and FishLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len(glob.glob('programs/*.txt') + others)), not theirs, theirs)
msgs = re.findall(r'fjMsg\((.*)\);', SRC)
check('S8 every message box but one is a refusal that says nothing was changed (%d of %d); the other says that no pond has been finished yet; '
      'MSGBOX is called only in fjMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),
      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 1 and any('No pond has been finished yet' in mm for mm in msgs)
      and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(fj[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('fj'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
ml = io.open(os.path.join('candidates', 'MontyLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'fj' + nm) is None or body(SRC, 'fj' + nm).replace('fj', 'mh') != body(ml, 'mh' + nm)]
check('S10 the helpers (fjCm the comma routine, fjF, fjPw, fjTW, fjPl, fjNice, fjShare, the waits, the boxes and the pages) are MontyLab\'s word '
      'for word but the prefix', not diff_, diff_)
li, kr, ba = FACTS['lincoln_1930'], FACTS['krebs_ch2'], FACTS['ball_2002']
hist = ['The Danish fisheries biologist C. G. J. Petersen used the', 'method in 1896.  In 1930 Frederick Lincoln of the U.S.',
        'Bureau of Biological Survey used it for ducks: hunters sent', 'In 2002 Patrick Ball and his colleagues used the same idea',
        'for the International Criminal Tribunal for the Former', 'do, and gave about 10,356 Kosovar Albanian civilians killed',
        'from March to June 1999 (9,002 to 12,122), though only', '4,400 of them were known by name.',
        'less 1 (Seber, 1982).', 'no fish are born, die, come or go between the two nets;']
check('S11 help pages 3, 5 and 6 tell the history as the three sources do (source_facts.json): Petersen, a Danish fisheries biologist, 1896; Lincoln '
      'of the Bureau of Biological Survey, 1930, ducks and bands; Ball and others, 2002, four lists, 10,356 killed (9,002 to 12,122), 4,400 by name; '
      'Seber 1982 for the corrected form; and the header\'s example of Lincoln, 5,000,000 / (600 / 5,000) = %s, "about 42,000,000"'
      % fx(Fr(5000000 * 5000, 600), 0),
      all(s_ in SRC for s_ in hist) and '1896' in kr['petersen'] and 'Danish fisheries biologist' in kr['petersen'] and 'Seber 1982' in kr['formula_2_2']
      and 'Bureau of Biological Survey' in li['author'] and '10,356' in ba['estimate'] and '9,002 to 12,122' in ba['estimate'] and '4,400' in ba['estimate']
      and 'four lists' in ba['sources'] and '42,000,000' in li['example'] and round(5000000 * 5000 / 600, -6) == 42000000
      and 'the population is about 42,000,000.' in SRC, [s_ for s_ in hist if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
bad = []
for N, M, C in ((100, 50, 50), (100, 40, 40), (300, 40, 40), (500, 10, 50), (1000, 50, 10), (2000, 40, 40), (137, 23, 31)):
    setg(h, 'fjM', float(M)); setg(h, 'fjC', float(C))
    got = [float(x) for x in h.execute('fjHyper(%d)' % N)]
    want = hyper(N, M, C)
    if len(got) != len(want) or abs(sum(got) - 1) > 1e-10 or any(abs(a - float(b)) > 1e-11 + 1e-9 * float(b) for a, b in zip(got, want)):
        bad.append((N, M, C, sum(got), got[:3], [float(x) for x in want[:3]]))
check('A1 fjHyper gives the exact chance of each count of tagged fish in the second net (Python\'s exact fractions, 7 ponds and nets, to 9 digits), '
      'and the chances add up to 1', not bad, bad[:2])
setg(h, 'fjM', 40.0); setg(h, 'fjC', 40.0)
bad = [(M, C, r) for M in (10, 40, 50) for C in (10, 40, 50) for r in range(0, min(M, C) + 1)
       if abs(h.execute('fjRule(%d,%d,%d)' % (M, C, r)) - float(rule(M, C, r))) > 1e-9]
check('A2 fjRule is (M + 1)(C + 1)/(R + 1), less 1, for every count of tags with nets of 10, 40 and 50; and help page 2\'s example is right: 8 of 40 '
      'is 1 in 5, and 5 times 40 tags is 200 fish (M C / R = %s)' % (40 * 40 // 8), not bad and 40 * 40 / 8 == 200 and Fr(8, 40) == Fr(1, 5)
      and 'Say 8 of the 40 fish in the second net have tags: 1 in 5.' in SRC and '" 40 = 200 fish."' in SRC, bad[:3])
means = {}
for N in (100, 200, 300, 400, 500):
    p = hyper(N, 40, 40)
    corr = sum(pr * rule(40, 40, r) for r, pr in enumerate(p))
    pet = sum(pr * Fr(40 * 40, r) for r, pr in enumerate(p) if r > 0) / (1 - p[0])
    means[N] = (float(corr), float(pet), float(p[0]))
check('A3 help page 3: on average the corrected form lands closer to the truth than M C / R, which runs high: exact averages for nets of 40 and 40 '
      '(the corrected form, M C / R over the ponds with a tag caught again, and the chance of no tag): %s'
      % {k: tuple(round(x, 4 if i == 2 else 1) for i, x in enumerate(v)) for k, v in means.items()},
      all(abs(c - N) < abs(pt - N) and pt > N for N, (c, pt, z) in means.items())
      and 'and 40 it lands closer to the truth, on average, than' in SRC and '"M " + CHAR(215) + " C / R, which runs high."' in SRC)
p300 = hyper(300, 40, 40)
m300 = sum(pr * rule(40, 40, r) for r, pr in enumerate(p300))
w300 = sum(pr for r, pr in enumerate(p300) if abs(rule(40, 40, r) - 300) <= 60)
far = sum(pr for r, pr in enumerate(p300) if rule(40, 40, r) >= 600)
check('A4 help page 4, for ponds of 300 fish and nets of 40 and 40: the rule\'s exact average is %.1f, close to 300; a guess within 20%% has the '
      'chance %.3f; and a guess of twice the truth or more the chance %.3f ("a few land far too high")' % (float(m300), float(w300), float(far)),
      abs(float(m300) - 300) < 3 and 0.01 < float(far) < 0.15 and 'With nets of 40 and 40, the guesses spread out, and a few' in SRC and 'land far too high, but their average, the magenta line,' in SRC)
hs = fresh(seed=71)
bad = []
for N, M, C in ((300, 40, 40), (100, 50, 50), (500, 10, 50)):
    cnt = collections.Counter(); okl = True
    for _ in range(2500):
        L_ = [int(x) for x in hs.execute('fjCatch(%d,%d,%d)' % (N, M, C))]
        okl = okl and len(L_) == C and set(L_) <= {0, 1} and sum(L_) <= M and C - sum(L_) <= N - M
        cnt[sum(L_)] += 1
    p = [float(x) for x in hyper(N, M, C)]
    # bins with an expected count of 5 or more, the rest pooled
    obs, exp, po, pe = [], [], 0, 0.0
    for r, pr in enumerate(p):
        if 2500 * pr >= 5: obs.append(cnt[r]); exp.append(2500 * pr)
        else: po += cnt[r]; pe += 2500 * pr
    if pe > 0: obs.append(po); exp.append(pe)
    pv = SS.chisquare(obs, exp).pvalue
    if not okl or pv < 0.001: bad.append((N, M, C, okl, pv))
check('A5 fjCatch: the second net is a list of C fish, each 1 (tagged) or 0, never more tags than were put on nor more untagged fish than the pond '
      'has, and the count of tags follows the exact chances (2,500 nets for each of three ponds, chi-square p above 0.001)', not bad, bad)
hp = fresh()
bad = []
for n in (100, 137, 300, 499, 1000):
    setg(hp, 'fjN', float(n))
    for g in list(range(1, 3 * n, max(1, n // 37))) + [n, n + 1, n - 1, 99999]:
        if int(hp.execute('fjPts(%d)' % g)) != pts(g, n): bad.append((n, g, hp.execute('fjPts(%d)' % g), pts(g, n)))
check('A6 fjPts gives 100 less the error as a percent of the fish, rounded, and never below 0 (about 110 guesses for each of five ponds, against '
      'exact fractions); a guess that is right earns 100', not bad and pts(300, 300) == 100 and pts(600, 300) == 0 and pts(240, 300) == 80, bad[:3])
# ---- forty ponds through the routines, each page read and worked out ----
hr = fresh(seed=72)
bad, yp, rp_, yc, no = [], 0, 0, 0, 0
for gi in range(40):
    N = int(G(hr, 'fjN'))
    hr.execute('fjDraw()'); t1 = alltext(hr.pages[-1])
    hr.execute('fjStep()'); hr.execute('fjDraw()'); t2 = alltext(hr.pages[-1])
    hr.execute('fjStep()'); hr.execute('fjDraw()'); t3 = alltext(hr.pages[-1])
    net = L(hr, 'fjNet'); R = int(G(hr, 'fjR')); est = int(G(hr, 'fjEst'))
    if R != sum(net) or len(net) != 40 or est != rnd(rule(40, 40, R)): bad.append((gi, 'net', R, sum(net), est))
    g = [est, 250, max(80 - R, N - 30), N][gi % 4]
    hr.answer([g]); hr.execute('fjStep()'); hr.execute('fjDraw()'); t4 = alltext(hr.pages[-1])
    yp += pts(g, N); rp_ += pts(est, N); yc += abs(g - N) < abs(est - N); no += R == 0
    w1 = ['FishLab: pond %d' % (gi + 1), 'The nets are still empty.', 'Tap Net 1 to catch 40 of them, tag them, and let them go.']
    w2 = ['First net: 40 fish, all tagged.', 'Tap Net 2 to catch 40 fish again, and count the tags.']
    w3 = ['Second net: 40 fish, %d tagged.' % R] + (['%d of the 40 fish in the second net have tags (%s%%).' % (R, fx(Fr(100 * R, 40), 1))] if R else
                                                 ['None of the 40 fish in the second net has a tag.'])
    w4 = ['The pond had %s fish.' % fx(Fr(N), 0), 'You guessed %s: %d points.' % (fx(Fr(g), 0), pts(g, N)), 'The rule guessed %s: %d points.' % (fx(Fr(est), 0), pts(est, N)),
          'The rule: (40 + 1) × (40 + 1) / (%d + 1), less 1.' % R, 'Points after %s: you %s, the rule %s.' % (pl(gi + 1, 'pond'), fx(Fr(yp), 0), fx(Fr(rp_), 0))]
    for want, tx in ((w1, t1), (w2, t2), (w3, t3), (w4, t4)):
        bad += [(gi, w_) for w_ in want if w_ not in tx]
    if any(str(N) in t and 'fish' in t and '100 to' not in t for t in t1 + t2 + t3): bad.append((gi, 'the number shows too soon'))
    hr.execute('fjNew()')
rec = [int(G(hr, n_)) for n_ in ('fjRd', 'fjYP', 'fjRP', 'fjYC', 'fjNo')]
check('A7 forty ponds through the routines: each of the four pages says what the pond, the nets and the guesses are, the tags counted in the net\'s '
      'own list, the rule\'s guess the corrected form rounded, the points worked out from the pond; the pond\'s number shows only at the end; the '
      'record %s is the ponds\' own count' % rec, not bad and rec == [40, yp, rp_, yc, no], (bad[:4], rec, [40, yp, rp_, yc, no]))
# ---- the fish as drawn ----
RED, GRAY, ORNG = 0xFF0000, 0x5A5A5A, 0xFF4500
bad = []
for M, C in ((40, 40), (10, 50), (50, 10), (50, 50)):
    hd = fresh(seed=80 + M + C); setg(hd, 'fjM', float(M)); setg(hd, 'fjC', float(C)); hd.execute('fjNew()')
    for stage in (2, 3):
        hd.execute('fjStep()'); hd.execute('fjDraw()')
        rects = [tuple(float(v) for v in s_.args) for s_ in hd.pages[-1].shapes if s_.cmd == 'RECT_P' and len(s_.args) == 6]
        k = M if stage == 2 else C
        net = [1] * M if stage == 2 else L(hd, 'fjNet')
        for i in range(k):
            x, y = 130 + 18 * (i % 10), 52 + 17 * (i // 10)
            col = ORNG if net[i] else GRAY
            if (x, y + 3, x + 9, y + 8, col, col) not in rects: bad.append((M, C, stage, i, 'body'))
            if ((x + 3, y, x + 5, y + 2, RED, RED) in rects) != bool(net[i]): bad.append((M, C, stage, i, 'tag'))
            if x + 14 > 313 or y + 10 > 141: bad.append((M, C, stage, i, 'outside the net'))
        bodies = [r_ for r_ in rects if r_[2] - r_[0] == 9 and r_[3] - r_[1] == 5]
        if len(bodies) != k: bad.append((M, C, stage, 'count', len(bodies), k))
check('A8 the fish as drawn, for four pairs of nets: after the first net its M fish, all with a red tag; after the second net its C fish in the '
      'net\'s own order, a tag on each tagged fish and on no other, every fish inside the net\'s frame', not bad, bad[:4])
# ---- many ponds ----
res = {}
for N, M, C, P in ((300, 40, 40, 2000), (100, 50, 50, 1000), (2000, 10, 10, 1000)):
    hm = fresh(seed=90 + M)
    setg(hm, 'fjM', float(M)); setg(hm, 'fjC', float(C)); setg(hm, 'fjKN', float(N)); setg(hm, 'fjKP', float(P))
    hm.execute('fjManyRun()'); hm.execute('fjManyDraw()')
    tx = alltext(hm.pages[-1])
    H = L(hm, 'fjKH'); D_, W, Z = (int(G(hm, n_)) for n_ in ('fjKD', 'fjKW', 'fjKZ')); S = float(G(hm, 'fjKS'))
    p = hyper(N, M, C)
    em = sum(pr * rule(M, C, r) for r, pr in enumerate(p)); ew = sum(pr for r, pr in enumerate(p) if abs(rule(M, C, r) - N) <= Fr(N, 5))
    binx = lambda e: min(21, int(8 * e / N) + 1)
    eb = [0.0] * 21
    for r, pr in enumerate(p): eb[binx(rule(M, C, r)) - 1] += P * float(pr)
    obs, exp, po, pe = [], [], 0, 0.0
    for o_, e_ in zip(H, eb):
        if e_ >= 5: obs.append(o_); exp.append(e_)
        else: po += o_; pe += e_
    if pe > 0.5: obs.append(po); exp.append(pe)
    pv = SS.chisquare(obs, [e_ * sum(obs) / sum(exp) for e_ in exp]).pvalue if len(obs) > 1 else 1.0
    want = ['Many ponds of %s fish' % fx(Fr(N), 0), 'The rule\'s average guess: %s; the exact average: %s.' % (fx(Decimal(repr(S / D_)), 1), fx(em, 1)),
            'Within 20%% of %s: %s.' % (fx(Fr(N), 0), share(W, D_)), 'The exact chance of a guess within 20%%: %s%%.' % fx(100 * ew, 1),
            'Ponds with no tagged fish in the second net: %s.' % fx(Fr(Z), 0), '%s; nets of %d and %d fish.' % (pl(D_, 'pond'), M, C)]
    dots = [tuple(float(v) for v in s_.args) for s_ in hm.pages[-1].shapes if s_.cmd == 'RECT_P' and len(s_.args) == 6 and float(s_.args[4]) == 0
            and float(s_.args[2]) - float(s_.args[0]) == 3]
    res[(N, M, C)] = (D_, sum(H), round(pv, 4), len(dots), sum(1 for e_ in eb if e_ > 0), [w_ for w_ in want if w_ not in tx], abs(Z - P * float(p[0])) < 4 * (P * float(p[0])) ** 0.5 + 1)
check('A9 many ponds, for three ponds and nets: every pond counted once in the bars; the bars follow the exact chances (chi-square p %s); a dot for '
      'each bar the exact chances reach; the average, the exact average, the share within 20%% and its exact chance, and the ponds with no tag, each '
      'as Python works them out' % [v[2] for v in res.values()],
      all(v[0] == v[1] and v[2] > 0.001 and v[3] == v[4] and not v[5] and v[6] for v in res.values()), res)
bad = []
setg(h, 'fjKN', 300.0)
for e in (0, 37.4, 37.5, 299.9, 300, 337.5, 749.9, 750, 1680):
    if int(h.execute('fjBin(%s)' % e)) != min(21, int(8 * e / 300) + 1): bad.append(e)
check('A10 fjBin puts a guess in one of 21 bars, each 1/8 of the true number wide, the last for 2.5 times the truth or more; the red line stands at '
      'the left edge of the bar that begins at the true number (x = 36 + 8 bars of 12 pixels = 132)', not bad and 36 + 8 * 12 == 132
      and 'mdX := 36 + IP(12 * 8 * 1 + 0.5);' in SRC, bad)

# ---- round 51: small nets ----
v1 = subprocess.run(['git', 'show', 'a71a4c3:candidates/FishLab_beta_ver01.txt'], capture_output=True, text=True).stdout
bs = io.open(os.path.join('verify', 'round51', 'make_fishlab_ver02.py'), encoding='utf-8').read()
ns = {}
exec(bs[bs.index('R = ['):bs.index('for a, b in R:')], ns)
rebuilt = v1
for a_, b_ in ns['R']: rebuilt = rebuilt.replace(a_, b_)
cases = {}
for N, M, C in ((300, 10, 10), (2000, 10, 10), (300, 40, 40), (100, 50, 50), (1000, 40, 40), (500, 40, 40), (100, 10, 10)):
    p = hyper(N, M, C); em = sum(pr * rule(M, C, r) for r, pr in enumerate(p))
    hq = fresh(seed=95); setg(hq, 'fjM', float(M)); setg(hq, 'fjC', float(C)); setg(hq, 'fjKN', float(N)); setg(hq, 'fjKP', 40.0)
    hq.execute('fjManyRun()'); hq.execute('fjManyDraw()'); tx = alltext(hq.pages[-1])
    warn = 'These nets are small for this pond, so the rule runs low.' in tx; leg = 'Red: the true number.  Magenta: the average guess.' in tx
    cases[(N, M, C)] = (round(float(em), 1), warn, leg, warn == (em < Fr(95 * N, 100)) and leg != warn)
big = max(rule(10, 10, r) for r in range(0, 11))
check('A11 round 51, the review\'s finding: with nets of 10 and 10 the rule\'s largest guess is %s fish, and its exact average for a pond of 300 is %s, '
      'as the header says; help page 4 says "never give a guess above 120 fish"; the page of many ponds says that the nets are small exactly when '
      'the exact average is below 95%% of the pond, and shows its legend otherwise (%s); and beta ver02 is beta ver01 with the build\'s %d '
      'replacements and nothing else' % (big, cases[(300, 10, 10)][0], {k: v[:3] for k, v in cases.items()}, len(ns['R'])),
      big == 120 and cases[(300, 10, 10)][0] == 101.6 and all(v[3] for v in cases.values()) and cases[(300, 40, 40)][2] and cases[(1000, 40, 40)][1]
      and '10 and 10 fish never give a guess above 120 fish.' in SRC and 'its exact average for a pond of 300 is 101.6' in SRC and rebuilt == SRC
      and all(v1.count(a_) == 1 for a_, b_ in ns['R']), cases)

# ================================================================ B. behaviour
print('=== B. behaviour')
POND, NET = (60, 90), (220, 90)
h, res_, err = run(lambda h: (h.tap(*K2), h.tap(*K1), h.tap(*K1), h.tap(*K1), h.answer([250]), h.tap(*K1)), seed=4)
dr = pages(h, 'fjDraw')
check('B1 the opening page, then pond 1 with empty nets; the empty soft key 2 does nothing; Net 1, Net 2, Guess with 250, then Next opens pond 2',
      'The nets are still empty.' in alltext(dr[0]) and int(G(h, 'fjRd')) == 1 and int(G(h, 'fjSt')) == 1 and any('You guessed 250: ' in t for p in dr for t in alltext(p))
      and any('FishLab: pond 2' in alltext(p) for p in dr) and not err, (err, [alltext(p)[0] for p in dr]))
h0 = fresh(seed=4)
h, res_, err = run(lambda h: (h.tap(*POND), h.tap(*NET), h.tap(*POND), h.answer(CANCEL), h.tap(*K1), h.answer([0]), h.tap(*K1), h.answer([2.5]),
                              h.tap(*K1), h.answer([100000]), h.tap(*K1), h.answer([41]), h.tap(*NET), h.answer([300]), h.tap(*POND)), seed=4)
mb = [m_.text for m_ in h.msgboxes]
seen = 80 - int(G(h, 'fjR'))
check('B2 a tap on the pond or on the net is the first soft key while the pond is open; Cancel on the guess changes nothing; guesses of 0, 2.5 and '
      '100,000 are refused, and so is 41, fewer than the %d different fish already seen; 300 is taken; a tap on the pond then does nothing' % seen,
      len(mb) == 4 and mb[:3] == ['The guess must be a whole number of fish, up to 99,999, so nothing was changed.'] * 3
      and mb[3] == 'You have seen %d different fish already, so the pond holds at least %d, and nothing was changed.' % (seen, seen)
      and int(G(h, 'fjRd')) == 1 and int(G(h, 'fjG')) == 300 and int(G(h, 'fjSt')) == 4 and not err, (mb, err))
h, res_, err = run(lambda h: (h.tap(*K1), h.press('Enter'), h.choose(1)), seed=4)
check('B3 the menu\'s Next pond on an open pond puts it away, not guessed and not scored, with a note',
      any('That pond was put away, not guessed and not scored.' in alltext(p) for p in pages(h, 'fjDraw')) and int(G(h, 'fjRd')) == 0)
h, res_, err = run(lambda h: (h.tap(*K3),), seed=4)
check('B4 Record before any pond is finished: one box that says so', [m_.text for m_ in h.msgboxes] ==
      ['No pond has been finished yet: use both nets and tap Guess to finish the first pond.'] and not err)


def five(h):
    for i in range(5):
        h.tap(*K1); h.tap(*K1); h.tap(*K1); h.answer([200 + 40 * i]); h.tap(*K1)
    h.tap(*K3); h.press('Enter')


h, res_, err = run(five, seed=8)
rp = [p for p in h.pages if p.func == 'fjPgEnd' and 'FishLab: your record' in alltext(p)]
rd, yp, rpp, yc, no = (int(G(h, n_)) for n_ in ('fjRd', 'fjYP', 'fjRP', 'fjYC', 'fjNo'))
want = ['Ponds played: 5', '%s, %s a pond' % (fx(Fr(yp), 0), fx(Fr(yp, 5), 1)), '%s, %s a pond' % (fx(Fr(rpp), 0), fx(Fr(rpp, 5), 1)), share(yc, 5), share(no, 5)]
check('B5 after 5 ponds the record shows the ponds, your points and the rule\'s with their averages, the ponds in which you came closer, and the '
      'ponds with no tag caught again (%s)' % [rd, yp, rpp, yc, no], len(rp) == 1 and rd == 5 and all(w_ in alltext(rp[0]) for w_ in want),
      (alltext(rp[0]) if rp else None, want))
h, res_, err = run(lambda h: (h.tap(*K4), h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([99, None]), h.tap(*K2), h.answer([2001, None]),
                              h.tap(*K2), h.answer([None, 19]), h.tap(*K2), h.answer([None, 2001]), h.tap(*K2), h.answer([200, 50]),
                              h.press('Enter'), h.tap(*K5), h.press('Esc'), h.press('Esc')), seed=4)
mp = pages(h, 'fjManyDraw'); mb = [m_.text for m_ in h.msgboxes]
check('B6 Many fills 500 ponds of 300 fish; Set\'s Cancel and four refusals change nothing; Set with 200 fish and 50 ponds fills them; Enter fills '
      'them again; Help and Esc come back; Esc goes back to the pond (%d pages)' % len(mp),
      len(mb) == 4 and all('nothing was changed' in x for x in mb) and 'Many ponds of 300 fish' in alltext(mp[0])
      and any('Many ponds of 200 fish' in alltext(p) and '50 ponds; nets of 40 and 40 fish.' in alltext(p) for p in mp) and len(mp) >= 4 and not err,
      (mb, [alltext(p)[:3] for p in mp], err))


def stopper(h):
    h.tap(*K4)
    h.press('Esc', anytime=True)


h, res_, err = run(stopper, seed=4)
mp = pages(h, 'fjManyDraw')
check('B7 Esc in the middle of many ponds stops them after 20 ponds or more, and the page says how many of how many were filled',
      bool(mp) and 20 <= int(G(h, 'fjKD')) < 500 and any('(stopped).' in t for t in alltext(mp[0])), [alltext(p)[:3] for p in mp])
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.choose(0), h.press('Enter'), h.choose(4), h.choose(1), h.answer(CANCEL),
                              h.press('Enter'), h.choose(4), h.choose(1), h.answer([9, None, None]), h.press('Enter'), h.choose(4), h.choose(1),
                              h.answer([None, 51, None]), h.press('Enter'), h.choose(4), h.choose(1), h.answer([None, None, 0.5]),
                              h.press('Enter'), h.choose(4), h.choose(3), h.answer([50, 10, None])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B8 Settings: Cancel on its menu and on its form change nothing; a first net of 9, a second net of 51 and a seed of 0.5 are refused; ponds up '
      'to 1,000 fish with nets of 50 and 10 start a new game with a note',
      mb == ['Net 1 must catch a whole number of fish from 10 to 50, so nothing was changed.', 'Net 2 must catch a whole number of fish from 10 to 50, so nothing was changed.',
             'The seed must be a whole number from 0 to 9,999, so nothing was changed.'] and [int(G(h, n_)) for n_ in ('fjMax', 'fjM', 'fjC')] == [1000, 50, 10]
      and any('A new game with the new settings.' in alltext(p) and 'The pond holds from 100 to 1,000 fish, and nobody knows.' in alltext(p)
              for p in pages(h, 'fjDraw')), (mb, [G(h, n_) for n_ in ('fjMax', 'fjM', 'fjC')]))


def seeded(h):
    h.press('Enter'); h.choose(4); h.choose(2); h.answer([None, None, 42])
    for i in range(3): h.tap(*K1); h.tap(*K1); h.tap(*K1); h.answer([300]); h.tap(*K1)


h1, r1, e1 = run(seeded, seed=1); h2, r2, e2 = run(seeded, seed=2)
caps = lambda h: [tuple(t for t in alltext(p) if 'new settings' not in t) for p in pages(h, 'fjDraw')[1:]]
check('B9 the same seed (42) gives the same ponds and nets on two runs whose own seeds differ (%d pages alike)' % len(caps(h1)),
      caps(h1) == caps(h2) and len(caps(h1)) >= 10 and r1 == r2, (caps(h1)[:2], caps(h2)[:2]))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(6), h.press('Esc'), h.press('Enter'), h.choose(5),
                              h.press('Enter'), h.choose(3), h.press('Esc'), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(7)), seed=4)
check('B10 the menu: Esc closes it; Help (6) and Esc; Start a new game (5) with its note; Many ponds at once (3); Your record (2) with no pond; '
      'Quit (7) ends the program with its line', any('A new game: no ponds played yet.' in alltext(p) for p in pages(h, 'fjDraw'))
      and bool(pages(h, 'fjManyDraw')) and len(h.msgboxes) == 1 and res_ == 'FishLab: 0 ponds; points: you 0, the rule 0; see FL_VALS' and not err, (res_, err))
okh, hp_titles = True, []
for stop in range(1, 7):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 6 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'fjPgEnd' for t in alltext(p) if t.startswith('FishLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'fjDraw')) >= 2
    hp_titles = t_
check('B11 the six help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 6)
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*K1), h.tap(*K1), h.answer([280]), h.tap(*K1), h.tap(*K1), h.tap(*K1), h.tap(*K1), h.answer([333])), seed=6)
tv = [float(x) for x in G(h, 'FL_VALS')]
rec = [int(G(h, n_)) for n_ in ('fjRd', 'fjYP', 'fjRP', 'fjYC', 'fjNo')]
check('B12 FL_VALS holds the ponds, your points, the rule\'s points, the ponds in which you came closer and the ponds with no tag (%s); the program '
      'returns "FishLab: 2 ponds; points: you ..., the rule ...; see FL_VALS"' % tv,
      tv == rec and rec[0] == 2 and res_ == 'FishLab: 2 ponds; points: you %s, the rule %s; see FL_VALS' % (fx(Fr(rec[1]), 0), fx(Fr(rec[2]), 0)), (tv, res_))
# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
setg(hw, 'fjMax', 1000.0); setg(hw, 'fjM', 50.0); setg(hw, 'fjC', 50.0); hw.execute('fjNew()'); setg(hw, 'fjN', 1000.0)
setg(hw, 'fjRd', 9998.0); setg(hw, 'fjYP', 999800.0); setg(hw, 'fjRP', 999800.0); setg(hw, 'fjYC', 9998.0); setg(hw, 'fjNo', 9998.0)
hw.execute('fjDraw()'); hw.execute('fjStep()'); hw.execute('fjDraw()'); hw.execute('fjStep()'); hw.execute('fjDraw()')
setg(hw, 'fjR', 50.0); setg(hw, 'fjNet', [1.0] * 50); hw.execute('fjDraw()')
setg(hw, 'fjR', 0.0); setg(hw, 'fjNet', [0.0] * 50); setg(hw, 'fjEst', 2600.0); hw.execute('fjDraw()')
hw.answer([99999]); hw.execute('fjStep()'); hw.execute('fjDraw()')
hw.press('Enter'); hw.execute('fjRecord()')
setg(hw, 'fjKN', 2000.0); setg(hw, 'fjKP', 2000.0); hw.execute('fjManyRun()'); hw.execute('fjManyDraw()')
setg(hw, 'fjKP', 2001.0); hw.execute('fjManyDraw()')
setg(hw, 'fjM', 10.0); setg(hw, 'fjC', 10.0); setg(hw, 'fjKP', 2000.0); hw.execute('fjManyRun()'); hw.execute('fjManyDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B13 the pages at their widest numbers were drawn (a pond of 1,000 fish, nets of 50 and 50 with every fish tagged and with none, a guess of '
      '99,999, 9,999 ponds and 999,800 points, many ponds of 2,000 fish, stopped and not, and with nets of 10 and 10): %d texts' % len(wide_txt),
      'You guessed 99,999: 0 points.' in wide_txt and 'Second net: 50 fish, 50 tagged.' in wide_txt and any('9,999 of 9,999 (100.0%)' in t for t in wide_txt)
      and any('of 2,001 ponds (stopped).' in t for t in wide_txt) and 'The rule guessed 2,600: 0 points.' in wide_txt, wide_txt[-8:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['FishLab', 'The largest pond:'], (_cut, titles_))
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
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 3, (longi, labs, helps, ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"').replace('" + fjF(spD, 0) + "', '100')
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source '
      '(one has a number, set at its widest, 100), the most lines %d; and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('fj' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['FishLab: %s; points: you %s, the rule %s; see FL_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what FishLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns of '
      'the runs and %d built at their widest (9,999 ponds and 999,900 points; the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Net 1', 'Net 2', 'Guess', 'Record', 'Many', 'Help', 'Menu', 'Next', 'Again', 'Set', 'Back']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_),
      labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1896', '1930', '1982', '1999', '2002', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('candidates', 'FishLab_beta_ver02_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('FishLab_beta_ver02.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 candidates/FishLab_beta_ver02_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)


