#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_RateLab_beta_ver01.py -- checks RateLab beta ver01 (5 Dec 2026, round 53), a candidate for the research methods part: counts and rates.
Five made-up cities with their people and their burglaries, where a finger drags a city's people and its count and its rate part ways; and 40
made-up towns with one true rate, where chance puts the small towns at the top and at the bottom.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help pages 3 and 4 against verify/round53/source_facts_RateLab.json.
  A  arithmetic: the 61 places of each slider, exactly; the rates; the cities' page as drawn, bar by bar; the numbers of the help pages; the
     Poisson counts against an exact replica and against SciPy; the 40 towns against an exact replica; the towns' page as drawn, dot by dot,
     with its curves; and the help page's claims about small towns, by simulation.
  B  behaviour: every soft key and tap on both pages, the sliders by tap and by drag, the menu, the settings with Cancel and refusals, the
     seed, the four help pages, RT_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_RateLab_beta_ver01.py            (under a minute)
    python3 verify/verify_RateLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'RateLab_beta_ver01.txt')
NAME = 'RateLab_beta_ver01'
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
    """an exact number's text as qjF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('qjInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of RateLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('RateLab()'); err = None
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
check('S1 the first line is the pragma; the header names RateLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// RATELAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go ahead and work on the rest of the programs"' in SRC
      and 'verify_RateLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, qjGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT RateLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of RateLab() after its LOCAL lines sets the book\'s four Home settings',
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
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'RateLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only RateLab() and RT_VALS are EXPORTed; the other %d routines begin with qj, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and RateLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['RT_VALS', 'RateLab'] and all(n.startswith('qj') for n in heads if n != 'RateLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'RateLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('rt_vals', 'ratelab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of RateLab\'s %d routines, %d variables of the file, RT_VALS and RateLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'qjMsg\((.*)\);', SRC)
check('S8 the one message box is a refusal that says nothing was changed; MSGBOX is called only in qjMsg',
      len(msgs) == 1 and 'othing was changed' in msgs[0] and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(qj[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('qj'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')
cosrc = io.open(os.path.join('programs', 'ConfoundLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'qj' + nm) is None or body(SRC, 'qj' + nm).replace('qj', 'fj') != body(flsrc, 'fj' + nm)]
diff_ += [nm for nm in ['Pair', 'Track'] if body(SRC, 'qj' + nm) is None or body(SRC, 'qj' + nm).replace('qj', 'zf') != body(cosrc, 'zf' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix, and the normal numbers and the sliders\' tracks are ConfoundLab\'s', not diff_, diff_)
FACTS = json.load(open(os.path.join(HERE, 'round53', 'source_facts_RateLab.json'), encoding='utf-8'))
wa, bs = FACTS['wainer_2007'], FACTS['bachman_schutt_2024']
cite = ['Wainer, H. (2007). The most dangerous equation. American', 'Scientist, 95, 249-256.', 'Bachman, R. D., & Schutt, R. K. (2024). The practice of',
        'research in criminology and criminal justice (8th ed.). SAGE.', 'watch.  Howard Wainer (2007) showed the same for kidney',
        'cancer: the counties with the lowest rates and those with', 'the highest were both mostly counties with few people.']
check('S11 help pages 3 and 4 say what source_facts_RateLab.json has of Wainer (2007): the citation, and that the counties with the lowest rates '
      'of kidney cancer and those with the highest were both mostly counties with few people; the header says that the article was read and '
      'that its page shows no issue number', all(s_ in SRC for s_ in cite) and wa['citation'] == 'Wainer, H. (2007). The most dangerous equation. American Scientist, 95, 249-256.'
      and 'lowest rates of kidney cancer and the counties with the highest rates both tend to be rural' in wa['finding'] and 'small populations' in wa['finding']
      and 'The article was\n//   read for this program; its printed page shows no issue number.' in SRC and '(8th ed.). SAGE.' in bs['citation'], [s_ for s_ in cite if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random
BLUE, GRN_, MAG_, ORNG_, GRAY_, RED_, GRID_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0, 16711680.0, float(0xE1E4EB)
CITY = ['Alder', 'Birch', 'Cedar', 'Elm', 'Maple']


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def FL(h, name): return [float(x) for x in G(h, name)]
def IL(h, name): return [int(x) for x in G(h, name)]
def close(a, b, tol=1e-10): return len(a) == len(b) and all(abs(x - y) <= tol * max(1.0, abs(y)) for x, y in zip(a, b))
def half_up(q): return int((q + Fr(1, 2)).__floor__())


def nice2(v):
    """a positive number rounded to two significant digits, exactly: a whole number of tens, hundreds, ... or of tenths"""
    e = math.floor(math.log10(v))
    while 10.0 ** e > v: e -= 1
    while 10.0 ** (e + 1) <= v: e += 1
    return Fr(rnd0(v / 10.0 ** (e - 1))) * Fr(10) ** (e - 1)


def POP(k): return half_up(nice2(10 ** ((60 + k) / 20)))
def CNT(k): return half_up(nice2(10 ** ((14 + k) / 20)))
def RATE(kp, kc): return half_up(Fr(CNT(kc) * 100000, POP(kp)))


def pair(rng):
    while True:
        u = 2 * rng.random() - 1; v = 2 * rng.random() - 1; s = u * u + v * v
        if s < 1 and s > 0: break
    f = (0 - 2 * math.log(s) / s) ** 0.5
    return u * f, v * f


def pois(rng, m):
    if m <= 30:
        L = math.exp(0 - m); k = 0; p = 1.0
        while True:
            k += 1; p *= rng.random()
            if p <= L: break
        return k - 1
    z = pair(rng)
    return max(0, rnd0(m + z[0] * m ** 0.5))


def towns(rng):
    P, C, R = [], [], []
    for i in range(40):
        p = half_up(nice2(10 ** (3 + 3 * rng.random()))); c = pois(rng, p / 200); P.append(p); C.append(c); R.append(half_up(Fr(c * 100000, p)))
    hi = max(range(40), key=lambda i: (R[i], -i)); lo = min(range(40), key=lambda i: (R[i], i))
    small = [i for i in range(40) if P[i] < 30000]; large = [i for i in range(40) if P[i] >= 30000]; out = lambda i: R[i] < 400 or R[i] > 600
    return P, C, R, hi + 1, lo + 1, len(small), sum(map(out, small)), len(large), sum(map(out, large))


def TX(p): return rnd0(38 + 90 * (math.log10(p) - 3))
def TY(r): return max(38, min(146, rnd0(146 - 0.09 * r)))
def sq(pg, color, r=1):
    return sorted((int(s.args[0]) + r, int(s.args[1]) + r) for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == color and s.args[5] == color
                  and s.args[2] - s.args[0] == 2 * r and s.args[3] - s.args[1] == 2 * r)


def segs(pg, color): return [[int(round(a)) for a in s.args[:4]] for s in pg.shapes if s.cmd == 'LINE_P' and s.args[4] == color]


h = fresh(seed=5)
pops = [int(h.execute('qjPop(%d)' % k)) for k in range(61)]; cnts = [int(h.execute('qjCnt(%d)' % k)) for k in range(61)]
start = [(POP(a), CNT(b), RATE(a, b)) for a, b in zip([58, 48, 40, 30, 18], [58, 50, 44, 36, 28])]
hdr = ['Alder  790,000 people  4,000 burglaries  rate   506', 'Birch  250,000         1,600                    640', 'Cedar  100,000           790                    790',
       'Elm     32,000           320                  1,000', 'Maple    7,900           130                  1,646']
check('A1 the 61 places of each slider: the people are 10^((60 + k) / 20) and the burglaries 10^((14 + k) / 20), each rounded to two significant '
      'digits and to a whole number, worked out exactly; neither ever falls as k rises; the people run from 1,000 to 1,000,000 and the '
      'burglaries from 5 to 5,000; and the five cities at the start are the header\'s table (%s)' % start,
      pops == [POP(k) for k in range(61)] and cnts == [CNT(k) for k in range(61)] and pops == sorted(pops) and cnts == sorted(cnts)
      and (pops[0], pops[-1], cnts[0], cnts[-1]) == (1000, 1000000, 5, 5000) and all(s_ in SRC for s_ in hdr)
      and start == [(790000, 4000, 506), (250000, 1600, 640), (100000, 790, 790), (32000, 320, 1000), (7900, 130, 1646)]
      and IL(h, 'qjK') == [58, 48, 40, 30, 18] and IL(h, 'qjC') == [58, 50, 44, 36, 28] and int(G(h, 'qjSel')) == 2, (pops[:5], cnts[:5], start))

rng = _random.Random(11); badr = []
for _ in range(400):
    ks = [rng.randint(0, 60) for _i in range(5)]; cs_ = [rng.randint(0, 60) for _i in range(5)]
    if _ % 40 == 0: ks[3], cs_[3] = ks[1], cs_[1]
    setg(h, 'qjK', [float(v) for v in ks]); setg(h, 'qjC', [float(v) for v in cs_])
    rates = [RATE(a, b) for a, b in zip(ks, cs_)]; cc = [CNT(b) for b in cs_]
    if ([int(h.execute('qjRate(%d)' % i)) for i in range(1, 6)] != rates or int(h.execute('qjMax(1)')) != cc.index(max(cc)) + 1
            or int(h.execute('qjMax(2)')) != rates.index(max(rates)) + 1): badr.append((ks, cs_))
h.execute('qjReset()'); badv = []
for x_ in range(0, 320):
    h.execute('qjSetV(1, %d)' % x_); h.execute('qjSetV(2, %d)' % (319 - x_))
    if (IL(h, 'qjK')[1], IL(h, 'qjC')[1]) != (max(0, min(60, rnd0((x_ - 152) / 2.5))), max(0, min(60, rnd0((319 - x_ - 152) / 2.5)))): badv.append(x_)
others = IL(h, 'qjK')[0:1] + IL(h, 'qjK')[2:] + IL(h, 'qjC')[0:1] + IL(h, 'qjC')[2:]
check('A2 the rates and the sliders: for 400 random settings of the five cities each rate is burglaries / people x 100,000 rounded to a whole '
      'number, worked out exactly, and the city with the most burglaries and the city with the highest rate are found, the first of two equal '
      'ones; a finger at any x from 0 to 319 sets one of the 61 places of the picked city\'s slider and leaves the four other cities alone',
      not badr and not badv and others == [58, 40, 30, 18, 58, 44, 36, 28], (badr[:2], badv[:3]))

badd = []
for ks, cs_, sel in (([58, 48, 40, 30, 18], [58, 50, 44, 36, 28], 2), ([0, 60, 30, 30, 10], [60, 0, 30, 30, 50], 1), ([60, 60, 60, 60, 60], [0, 0, 0, 0, 0], 5),
                     ([0, 0, 0, 0, 0], [60, 60, 60, 60, 60], 3), ([20, 25, 30, 35, 40], [40, 35, 30, 25, 20], 4)):
    setg(h, 'qjK', [float(v) for v in ks]); setg(h, 'qjC', [float(v) for v in cs_]); setg(h, 'qjSel', float(sel)); setg(h, 'qjNote', '')
    h.execute('qjDraw()'); p = h.pages[-1]; t = alltext(p)
    cc = [CNT(b) for b in cs_]; rr = [RATE(a, b) for a, b in zip(ks, cs_)]; pp = [POP(a) for a in ks]; mc, mr = max(cc), max(rr); bi, hi_ = cc.index(mc), rr.index(mr)
    bars_c = sorted([int(a) for a in s.args[:4]] for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == BLUE and s.args[5] == BLUE)
    bars_r = sorted([int(a) for a in s.args[:4]] for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == MAG_ and s.args[5] == MAG_)
    frame = [[int(a) for a in s.args[:4]] for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == RED_]
    knobs = sorted((int(s.args[1]) + 5, int(s.args[0]) + 3) for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == GRN_ and s.args[2] - s.args[0] == 6)
    per = Fr(pp[sel - 1], cc[sel - 1])
    line3 = ('%s: 1 burglary for every %s people in a year.' % (CITY[sel - 1], fx(per, 0)) if per >= Fr(3, 2) else '%s: about as many burglaries as people, or more.' % CITY[sel - 1])
    want_t = CITY + [fx(Fr(v), 0) for v in cc] + [fx(Fr(v), 0) for v in rr] + ['People: ' + fx(Fr(pp[sel - 1]), 0), 'Burglaries: ' + fx(Fr(cc[sel - 1]), 0),
              'Most burglaries: %s, %s.' % (CITY[bi], fx(Fr(mc), 0)), 'Highest rate: %s, %s for each 100,000 people.' % (CITY[hi_], fx(Fr(mr), 0)), line3,
              'A count says how much crime.  A rate says how much risk.']
    ok = (bars_c == sorted([56, 49 + 16 * i, 56 + max(1, rnd0(60 * cc[i] / mc)), 57 + 16 * i] for i in range(5))
          and bars_r == sorted([176, 49 + 16 * i, 176 + max(1, rnd0(80 * rr[i] / mr)), 57 + 16 * i] for i in range(5))
          and frame == [[4, 46 + 16 * (sel - 1), 315, 60 + 16 * (sel - 1)]] and knobs == [(132, rnd0(152 + 2.5 * ks[sel - 1])), (150, rnd0(152 + 2.5 * cs_[sel - 1]))]
          and all(w_ in t for w_ in want_t))
    if not ok: badd.append((ks, cs_, sel, [w_ for w_ in want_t if w_ not in t], bars_c[:2], frame, knobs))
check('A3 the cities\' page as drawn, for five settings: each city\'s blue bar is its count against the largest count (60 pixels) and its magenta '
      'bar its rate against the highest rate (80 pixels), each with its number; a red frame on the picked city; the two knobs; "Most '
      'burglaries" and "Highest rate" with their cities; and the picked city\'s "1 burglary for every N people", or, where there are about as '
      'many burglaries as people, a sentence that says so', not badd, badd[:1])
check('A4 the numbers of help page 1: Alder has the most burglaries, 4,000, and the lowest rate, 506; Maple has the fewest, 130, and the highest '
      'rate, 1,646, which is %.2f times Alder\'s ("about three times"); a rate of 506 is 1 burglary for every %s people (790,000 / 4,000 = %s); '
      'and help page 3: a town of 1,000 people with a true rate of 500 expects %s burglaries'
      % (1646 / 506, fx(Fr(790000, 4000), 0), Fr(790000, 4000), Fr(1000 * 500, 100000)),
      min(s_[2] for s_ in start) == 506 and max(s_[2] for s_ in start) == 1646 and min(s_[1] for s_ in start) == 130 and 2.5 < 1646 / 506 < 3.5
      and fx(Fr(790000, 4000), 0) == '198' and Fr(1000 * 500, 100000) == 5
      and all(s_ in SRC for s_ in ['At the start Alder has the most burglaries, 4,000, and the', 'lowest rate, 506.  Maple has the fewest burglaries, 130, and',
                                   'the highest rate, 1,646.  A person in Maple is at about', '1 burglary for every 198 people.', '1,000 people expects 5 burglaries.']))

h = fresh(seed=9); rep = _random.Random(); rep.setstate(h.rng.getstate()); okp = True; draws = {5: [], 20: [], 400: []}
for m in (5, 20, 400):
    for _ in range(4000 if m < 30 else 3000):
        a_ = int(h.execute('qjPois(%s)' % m)); b_ = pois(rep, m); okp = okp and a_ == b_; draws[m].append(a_)
for m in (0.5, 30, 30.5, 5000): okp = okp and int(h.execute('qjPois(%s)' % m)) == pois(rep, m)
pv = []
for m in (5, 20):
    lo_, hi_ = int(SS.poisson.ppf(0.005, m)), int(SS.poisson.ppf(0.995, m)); obs = [sum(1 for v in draws[m] if v <= lo_)] + [draws[m].count(k) for k in range(lo_ + 1, hi_)] + [sum(1 for v in draws[m] if v >= hi_)]
    ex = [SS.poisson.cdf(lo_, m)] + [SS.poisson.pmf(k, m) for k in range(lo_ + 1, hi_)] + [SS.poisson.sf(hi_ - 1, m)]
    pv.append(float(SS.chisquare(obs, [e_ * len(draws[m]) for e_ in ex]).pvalue))
m4, v4 = float(np.mean(draws[400])), float(np.var(draws[400], ddof=1))
check('A5 the Poisson counts: qjPois gives the numbers of an exact replica that uses the same random numbers (11,004 calls, with means on both '
      'sides of 30); for means of 5 and 20 the 4,000 counts fit SciPy\'s Poisson chances (chi-square p = %.3f and %.3f); for a mean of 400, by '
      'the normal curve, 3,000 counts have a mean of %.1f and a variance of %.0f' % (pv[0], pv[1], m4, v4),
      okp and min(pv) > 0.001 and abs(m4 - 400) < 1.5 and 340 < v4 < 460, (okp, pv, m4, v4))

h = fresh(seed=12); rep = _random.Random(); badt = []; both_small = 0; inside = 0; ntot = 0; N_ = 300
for it in range(N_):
    rep.setstate(h.rng.getstate()); h.execute('qjNewTowns()'); P, C, R, hi_, lo_, ns, os_, nl, ol = towns(rep)
    got = (IL(h, 'qjTP'), IL(h, 'qjTC'), IL(h, 'qjTR'), int(G(h, 'qjHiI')), int(G(h, 'qjLoI')), int(G(h, 'qjNS')), int(G(h, 'qjOutS')), int(G(h, 'qjNL')), int(G(h, 'qjOutL')))
    if got != (P, C, R, hi_, lo_, ns, os_, nl, ol) or min(P) < 1000 or max(P) > 1000000: badt.append(it)
    both_small += P[hi_ - 1] < 30000 and P[lo_ - 1] < 30000
    for p_, r_ in zip(P, R):
        sd = (50000000 / p_) ** 0.5; inside += abs(r_ - 500) <= 2 * sd; ntot += 1
check('A6 the 40 towns, %d times: the people, the burglaries, the rates, the towns with the highest and the lowest rate, and the counts of small '
      'and large towns outside 400 to 600 are those of an exact replica that uses the same random numbers; every town has from 1,000 to '
      '1,000,000 people.  Help page 3\'s claims: the town with the highest rate and the town with the lowest were both small towns in %d of %d '
      'draws ("nearly always"), and %.1f%% of all towns were between the two curves ("most towns")' % (N_, both_small, N_, 100 * inside / ntot),
      not badt and both_small >= 0.9 * N_ and inside / ntot > 0.9 and 'lowest rate are nearly always small towns.' in SRC, (badt[:3], both_small, inside / ntot))

badc = []
for sd_ in (21, 22, 23):
    h = fresh(seed=sd_); P, C, R, hi_, lo_ = IL(h, 'qjTP'), IL(h, 'qjTC'), IL(h, 'qjTR'), int(G(h, 'qjHiI')), int(G(h, 'qjLoI'))
    h.execute('qjChDraw()'); p = h.pages[-1]; t = alltext(p)
    cur = [(x, TY(500 + 2 * (50000000 / 10 ** (3 + (x - 38) / 90)) ** 0.5), TY(500 - 2 * (50000000 / 10 ** (3 + (x - 38) / 90)) ** 0.5)) for x in range(38, 309, 3)]
    want_o = sorted([a[0], a[1], b[0], b[1]] for a, b in zip(cur, cur[1:])) + sorted([a[0], a[2], b[0], b[2]] for a, b in zip(cur, cur[1:]))
    want_t = ['Highest rate: %s, in a town of %s people.' % (fx(Fr(R[hi_ - 1]), 0), fx(Fr(P[hi_ - 1]), 0)), 'Lowest rate: %s, in a town of %s people.' % (fx(Fr(R[lo_ - 1]), 0), fx(Fr(P[lo_ - 1]), 0)),
              'Outside 400 to 600: %d of %d small towns, %d of %d large towns.' % (int(G(h, 'qjOutS')), int(G(h, 'qjNS')), int(G(h, 'qjOutL')), int(G(h, 'qjNL'))),
              'Yet every town has the same true rate: 500.', '0', '500', '1,000', '10,000', '100,000', '1,000,000']
    ok = (sq(p, BLUE) == sorted((TX(P[i]), TY(R[i])) for i in range(40) if i + 1 not in (hi_, lo_))
          and sq(p, RED_, 2) == sorted({(TX(P[hi_ - 1]), TY(R[hi_ - 1])), (TX(P[lo_ - 1]), TY(R[lo_ - 1]))}) and sorted(segs(p, ORNG_)) == sorted(want_o)
          and segs(p, GRN_) == [[x, 101, x + 4, 101] for x in range(36, 307, 8)] and all(w_ in t for w_ in want_t)
          and all(35 <= x - 2 and x + 2 <= 311 and 35 <= y - 2 and y + 2 <= 149 for x, y in sq(p, BLUE) + sq(p, RED_, 2)) and TY(0) == 146 and TY(500) == 101 and TY(1000) == 56
          and (TX(1000), TX(10000), TX(100000), TX(1000000)) == (38, 128, 218, 308))
    if not ok: badc.append((sd_, [w_ for w_ in want_t if w_ not in t], len(sq(p, BLUE)), sq(p, RED_, 2)))
check('A7 the towns\' page as drawn, for three seeds: each town a blue dot at the pixel of its people (90 pixels for each power of ten) and of its '
      'rate, and the towns with the highest and the lowest rate as larger red dots, all inside the frame; green dashes at the true rate, 500; the '
      'two orange curves at 500 plus and less 2 standard deviations, (500 x 100,000 / people)^0.5 each; the labels of both axes at their pixels; '
      'and the four lines', not badc, badc[:1])

# ================================================================ B. behaviour
print('=== B. behaviour')
ROW = lambda i: (100, 46 + 16 * (i - 1) + 8)
sels = []
for i in range(1, 6):
    h, res_, err = run(lambda h, i=i: (h.tap(*ROW(i)), h.tap(*K6), h.choose(6)), seed=4); sels.append(int(G(h, 'qjSel')))
h, res_, err = run(lambda h: (h.tap(*K2), h.tap(*K4), h.tap(100, 30), h.tap(100, 170), h.tap(60, 132), h.tap(60, 150)), seed=4)
dr = pages(h, 'qjDraw'); allt = [alltext(p) for p in dr]
check('B1 the opening page, then the five cities with Birch picked; a tap on each city\'s row picks it (%s); the two empty soft keys, a tap above '
      'the rows, a tap on the lines of numbers and taps on the two sliders\' labels do nothing' % sels,
      sels == [1, 2, 3, 4, 5] and 'People: 250,000' in allt[0] and 'Burglaries: 1,600' in allt[0] and int(G(h, 'qjSel')) == 2
      and IL(h, 'qjK') == [58, 48, 40, 30, 18] and IL(h, 'qjC') == [58, 50, 44, 36, 28] and bool(pages(h, 'qjWelcome')) and not err, (sels, err))
h, res_, err = run(lambda h: (h.tap(*ROW(5)), h.drag([(197, 132), (240, 132), (302, 132)]), h.tap(*K6), h.choose(6)), seed=4)
dt = [alltext(p) for p in pages(h, 'qjDraw')]; g1 = (IL(h, 'qjK'), IL(h, 'qjC')); nfr = len(dt)
h2, res2, err2 = run(lambda h: (h.tap(*ROW(1)), h.tap(152, 150), h.tap(*ROW(3)), h.drag([(262, 150), (200, 150), (177, 150)]), h.tap(*K6), h.choose(6)), seed=4)
g2 = (IL(h2, 'qjK'), IL(h2, 'qjC'))
check('B2 the sliders: with Maple picked, a drag of People to the right end leaves 1,000,000 people, with a new frame for each place of the '
      'finger (%d frames); on every one of those frames Maple\'s count stays 130 while its rate falls from 1,646 to 13, so the count and the '
      'rate part ways; with Alder picked a tap at the left end of Burglaries leaves 5, and with Cedar picked a drag leaves place 10 (%s)' % (nfr, g2),
      g1 == ([58, 48, 40, 30, 60], [58, 50, 44, 36, 28]) and nfr >= 5 and all('Burglaries: 130' in t for t in dt[1:]) and '1,646' in dt[1] and '13' in dt[-1]
      and RATE(60, 28) == 13 and g2 == ([58, 48, 40, 30, 18], [0, 50, 10, 36, 28]) and not err and not err2, (g1, g2, nfr))
h, res_, err = run(lambda h: (h.tap(*ROW(4)), h.tap(152, 132), h.tap(*K1), h.tap(*K3), h.tap(*K2), h.tap(*K4), h.tap(100, 100), h.tap(200, 132), h.tap(*K1), h.tap(*K3),
                              h.tap(*K3), h.press('Esc'), h.tap(*K6), h.choose(6)), seed=4)
ct = [alltext(p) for p in pages(h, 'qjChDraw')]; dt = [alltext(p) for p in pages(h, 'qjDraw')]
check('B3 Reset puts the five cities back with a note; Chance opens the 40 towns, where the two empty soft keys, a tap on the plot and a tap '
      'where the cities\' slider would be do nothing; New draws forty new towns with a note; Cities goes back and Chance comes again; the Esc key '
      'goes from the towns to the cities (%d and %d pages)' % (len(dt), len(ct)),
      any('The five cities are as at the start.' in t for t in dt) and any('Forty new towns, with the same true rate: 500.' in t for t in ct) and len(ct) >= 6
      and IL(h, 'qjK') == [58, 48, 40, 30, 18] and int(G(h, 'qjSel')) == 2 and int(G(h, 'qjPg')) == 1 and len({tuple(t[-4:-2]) for t in ct}) == 2 and not err, (err, len(ct)))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(1), h.tap(*ROW(1)), h.tap(152, 132), h.press('Enter'), h.choose(3),
                              h.press('Enter'), h.choose(5), h.press('Esc'), h.press('Enter'), h.choose(6)), seed=4)
check('B4 the menu: Esc closes it; Chance and small towns (2); The five cities (1); Reset the cities (3) after a change, with its note; Help (5) '
      'and Esc; Quit (6) ends the program with its line (%s)' % res_, bool(pages(h, 'qjChDraw'))
      and any('The five cities are as at the start.' in alltext(p) for p in pages(h, 'qjDraw')) and IL(h, 'qjK') == [58, 48, 40, 30, 18]
      and res_ == 'RateLab: most burglaries in Alder, highest rate in Maple; see RT_VALS' and not err, (res_, err))
h0, r0_, e0 = run(None, seed=4); tp0 = IL(h0, 'qjTP')
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.answer(CANCEL), h.press('Enter'), h.choose(4), h.answer([-1]), h.press('Enter'), h.choose(4), h.answer([0.5]),
                              h.press('Enter'), h.choose(4), h.answer([10000])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B5 Settings: Cancel changes nothing; a seed of -1, 0.5 and 10,000 is refused, and the towns stay', mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] * 3
      and int(G(h, 'qjSeed')) == 0 and IL(h, 'qjTP') == tp0 and not err, (mb, err))


def seeded(h):
    h.press('Enter'); h.choose(4); h.answer([42]); h.tap(*K1)


h1, r1_, e1 = run(seeded, seed=1); h2, r2_, e2 = run(seeded, seed=2); h3, r3_, e3 = run(lambda h: (h.tap(*K3), h.tap(*K1)), seed=1)
check('B6 the same seed (42) gives the same towns on two runs whose own seeds differ, on the towns\' page with a note, and New after it gives the '
      'same next towns; with no seed they differ', IL(h1, 'qjTP') == IL(h2, 'qjTP') and IL(h1, 'qjTC') == IL(h2, 'qjTC') and IL(h1, 'qjTP') != IL(h3, 'qjTP')
      and any('New towns with the new seed.' in alltext(p) for p in pages(h1, 'qjChDraw')) and not e1 and not e2, (r1_, r2_))
okh, hp_titles = True, []
for stop in range(1, 5):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 4 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'qjPgEnd' for t in alltext(p) if t.startswith('RateLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'qjDraw')) >= 2
    hp_titles = t_
check('B7 the four help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 4)
h, res_, err = run(lambda h: (h.tap(*ROW(1)), h.tap(152, 132), h.tap(*ROW(5)), h.tap(302, 150), h.tap(*K6), h.choose(6)), seed=6)
tv = [int(x) for x in G(h, 'RT_VALS')]; R_ = IL(h, 'qjTR')
check('B8 RT_VALS holds the picked city, its people, its burglaries, its rate, the city with the most burglaries, the city with the highest rate, '
      'and the highest and the lowest rate of the 40 towns (%s); the program returns "%s"' % (tv, res_),
      tv == [5, 7900, 5000, RATE(18, 60), 5, 1, max(R_), min(R_)] and RATE(0, 58) == 400000 and RATE(18, 60) == 63291
      and res_ == 'RateLab: most burglaries in Maple, highest rate in Alder; see RT_VALS', (tv, res_))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
for ks, cs_, sel in (([0, 60, 60, 60, 60], [60, 60, 60, 60, 60], 1), ([60, 60, 60, 60, 60], [60, 60, 60, 60, 60], 5), ([0, 0, 0, 0, 0], [60, 60, 60, 60, 60], 5),
                     ([60, 0, 0, 0, 0], [0, 60, 60, 60, 60], 1)):
    setg(hw, 'qjK', [float(v) for v in ks]); setg(hw, 'qjC', [float(v) for v in cs_]); setg(hw, 'qjSel', float(sel)); hw.execute('qjDraw()')
for nt_ in ('The five cities are as at the start.',):
    setg(hw, 'qjNote', nt_); hw.execute('qjDraw()')
tp = FL(hw, 'qjTP'); tr = FL(hw, 'qjTR'); tp[0] = 990000.0; tr[0] = 1200.0; tp[1] = 1000000.0; tr[1] = 0.0
setg(hw, 'qjTP', tp); setg(hw, 'qjTR', tr); setg(hw, 'qjHiI', 1.0); setg(hw, 'qjLoI', 2.0); setg(hw, 'qjNS', 40.0); setg(hw, 'qjOutS', 40.0); setg(hw, 'qjNL', 40.0); setg(hw, 'qjOutL', 40.0)
for nt_ in ('', 'The seed could not be set, so the towns are new ones.', 'Forty new towns, with the same true rate: 500.'):
    setg(hw, 'qjNote', nt_); hw.execute('qjChDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B9 the pages at their widest numbers were drawn (a city of 1,000 people with 5,000 burglaries, a rate of 500,000; a town of 990,000 people '
      'with the highest rate; 40 of 40 towns outside): %d texts' % len(wide_txt), 'Highest rate: Alder, 500,000 for each 100,000 people.' in wide_txt
      and 'People: 1,000,000' in wide_txt and 'Outside 400 to 600: 40 of 40 small towns, 40 of 40 large towns.' in wide_txt
      and 'Highest rate: 1,200, in a town of 990,000 people.' in wide_txt and 'Alder: about as many burglaries as people, or more.' in wide_txt, wide_txt[-6:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['RateLab'], (_cut, titles_))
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
    t_ = mm.strip('"').replace('" + qjMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, the most lines %d; and the %d '
      'different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('qj' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['RateLab: %s; points: you %s, the rule %s; see RT_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['RateLab: no plot guessed; see RT_VALS'] + ['RateLab: %s; %s points; average miss %s; see RT_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['RateLab: most burglaries in %s, highest rate in %s; see RT_VALS' % (a_, b_) for a_ in CITY for b_ in CITY]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what RateLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and all %d lines it can return (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep and set(RETS) <= set(sweep), bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Reset', 'Chance', 'Help', 'Menu', 'New', 'Cities']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'2007', '2024', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'RateLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('RateLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/RateLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



