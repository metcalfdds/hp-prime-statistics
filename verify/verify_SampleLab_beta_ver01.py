#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_SampleLab_beta_ver01.py -- checks SampleLab beta ver01 (29 Nov 2026): a simple random sample, random
assignment (and the Rossi experiment re-run), six ways to sample a made-up town, and synthetic data from six models.

Roger, 28 Nov 2026: "yes lets start working on these extra programs for our advanced section".  The brief: SampleLab,
"synthetic data and random samples", after Urroz (2000), Part II, SIMUL, SIMH and SIMUC, and HP's Technology Corner
10 (2013), which draws a simple random sample with RANDINT; the book's Chapter 1 has no program of its own.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, every number
     that a comment claims, the refusals' sentences, the build (the program is what verify/round27/make_samplelab.py
     writes), and the two tables against their sources (the Rossi data; the town, made again here).
  A  arithmetic.  THE HARNESS'S RANDOM NUMBERS ARE PYTHON'S (random.Random; RANDINT(a, b) is randint(a, b), RANDOM is
     random(), RANDSEED(s) is seed(s)), so every routine that draws is checked against an exact replica that draws the
     same numbers in the same order and must give the same answer, value for value: the sample (smpPick), the shuffle
     (smpShuf), the assignment, the Rossi re-runs, the six ways of sampling the town, and the six models' data.  Then
     the rules each sample must keep, and the chances: every set of n units equally likely, every order of a shuffle
     equally likely, every way's sampling distribution against its exact mean and SD (finite-population sampling
     theory, worked out here from the 400 homes), and every model's values against the model (Kolmogorov-Smirnov or
     chi-square, at 0.001).  The numbers on the pages (C(N, n), n/N, the means, the SDs, the histogram) against Python.
     On the calculator the random numbers are HP's own (RANDSEED(3.14) and then RANDOM(5) gave 3.34681220106 on the
     Virtual Calculator; diagnostics/RandProbe_beta1a.txt), so the tour reads each page's numbers off its own screen.
  B  behaviour: every soft key and key, every page, form, menu, Cancel and refusal; the seed; the store into D1 to D9;
     the help; what the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30; form
     labels and help lines; what the program returns inside the Program Catalog's box.

    python3 verify/verify_SampleLab_beta_ver01.py [--no-zip]            (two minutes; --no-zip leaves out S13, the checked file)
"""
import os, sys, io, re, json, math, time, random, itertools, subprocess, collections, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.environ['HPKIT']); sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402
sys.path.insert(0, os.path.join(REPO, 'verify', 'round27'))
import make_samplelab as MK  # noqa: E402

PROG = os.path.join('programs', 'SampleLab_beta_ver01.txt')          # in candidates/ until round 30 (29 Nov 2026)
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
SCRATCH = os.environ.get('SAMPLELAB_SCRATCH', '/tmp/samplelab_verify')
os.makedirs(SCRATCH, exist_ok=True)
ALPHA = 0.001          # every test of a chance is at this level


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:1500]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]
def S(h, name, v): h.globals_[key(h, name)] = v


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def fresh(seed=1, app=None, extra=''):
    """the program loaded and started (smpInit), for calling its routines one at a time; extra = PPL appended (the
    test loops of part A, which run inside the harness for speed)"""
    path = PROG
    if extra:
        path = os.path.join(SCRATCH, 'SampleLab_with_tests.txt')
        io.open(path, 'w', encoding='utf-8').write(SRC + '\n' + extra)
    h = Harness(path, idle_key=4, home_minus=True, seed=seed, app_data=app)
    h.max_screens = 200
    h.execute('smpInit()')
    return h


def reseed(h, s):
    """the harness's own generator, started again from s; the replicas below start theirs from s too"""
    h.rng = random.Random(s)
    return random.Random(s)


ALLC, ALLI, ALLM, ERRS, RUNS, ALLPAGES = [], [], [], [], [0], []
def boxes(h): return [' '.join(m.lines) for m in h.msgboxes]


def run(script=None, seed=0, app=None, keep=True):
    """a whole run of SampleLab(): the opening page takes the first key, then the script; when the script is used up
    the harness presses Esc, which leaves a lab, then cancels the menu, which ends the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed, app_data=app)
    h.max_screens = 6000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('SampleLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    if keep: ALLPAGES.extend(h.pages)
    if err: ERRS.append(err)
    return h, res, err


def menus(h): return [list(a[0]) if len(a) == 1 and isinstance(a[0], list) else list(a) for c, a in h.log if c == 'DRAWMENU']
def texts(pg): return [t.text for t in pg.texts]
def page(h, title): return [p for p in h.pages if p.texts and p.texts[0].text.startswith(title)]
def note(pg): return [t.text for t in pg.texts if t.x == 6 and t.y == 206]
def under(pg): return [t.text for t in pg.texts if t.x == 6 and t.y in (182, 194)]
def at(pg, x, y): return [t.text for t in pg.texts if t.x == x and t.y == y]


# ======================================================================================== replicas
# Each replica draws exactly what the program draws, in the same order, from a random.Random of its own.

def rep_pick(rng, N, n):
    S_, O, d = [], [], 0
    while len(S_) < n:
        v = rng.randint(1, N); d += 1
        if v not in O:
            S_.append(v); O.append(v); O.sort()
    return S_, O, d


def rep_shuf(rng, N):
    L = list(range(1, N + 1))
    for i in range(1, N):
        j = rng.randint(i, N)
        L[i - 1], L[j - 1] = L[j - 1], L[i - 1]
    return L


def gsize(N, k, g): return N // k + (1 if g <= N % k else 0)


def rep_assign(rng, N, k):
    O = rep_shuf(rng, N)
    G_ = [0] * N; g = 1; e = gsize(N, k, 1)
    for i in range(1, N + 1):
        if i > e: g += 1; e += gsize(N, k, g)
        G_[O[i - 1] - 1] = g
    return G_


def rep_rerun(rng, age, prio, runs=100):
    Ta, Tp = sum(age), sum(prio)
    da, dp = [], []
    for _ in range(runs):
        L = list(range(1, 433)); sa = sp = 0
        for i in range(1, 217):
            j = rng.randint(i, 432)
            L[i - 1], L[j - 1] = L[j - 1], L[i - 1]
            sa += age[L[i - 1] - 1]; sp += prio[L[i - 1] - 1]
        da.append((2 * sa - Ta) / 216); dp.append((2 * sp - Tp) / 216)
    return da, dp


def rep_town(rng, m, n, v):
    if m == 1: return rep_pick(rng, 400, n)[0]
    if m == 2:
        k = 400 // n; r = rng.randint(1, k)
        return [r + i * k for i in range(n)]
    if m == 3:
        out = []
        for h in range(4):
            out += [x + 100 * h for x in rep_pick(rng, 100, n // 4)[0]]
        return out
    if m == 4:
        out = []
        for s in rep_pick(rng, 20, n // 20)[0]:
            out += [20 * (s - 1) + i for i in range(1, 21)]
        return out
    if m == 5: return rep_pick(rng, 100, n)[0]
    asked, out, q = set(), [], 0
    while len(out) < n and q < 400:
        h = rng.randint(1, 400)
        if h not in asked:
            asked.add(h); q += 1
            if rng.random() < (v[h - 1] + 1) / 11: out.append(h)
    return out


def rep_gen(rng, model, a, b, n, cv=None, cf=None):
    x = [0.0] * n
    if model == 1:
        i = 1
        while i <= n:
            while True:
                u = 2 * rng.random() - 1; w = 2 * rng.random() - 1; s = u * u + w * w
                if 0 < s < 1: break
            f = (-2 * math.log(s) / s) ** 0.5
            x[i - 1] = a + b * u * f
            if i < n: x[i] = a + b * w * f
            i += 2
    elif model == 2:
        for i in range(n): x[i] = a + (b - a) * rng.random()
    elif model == 3:
        for i in range(n): x[i] = -a * math.log(1 - rng.random())
    else:
        for i in range(n):
            u = rng.random(); lo, hi = 1, len(cf)
            while lo < hi:
                m = (lo + hi) // 2
                if u < cf[m - 1]: hi = m
                else: lo = m + 1
            x[i] = cv[lo - 1]
    return x


def chi2_p(obs, exp):
    obs, exp = np.asarray(obs, float), np.asarray(exp, float)
    return float(stats.chi2.sf(((obs - exp) ** 2 / exp).sum(), len(obs) - 1))


# ======================================================================================== S: static
print('==== S: static', flush=True)
lines = SRC.split('\n')
check('S1 the first line is the pragma, and the header names SampleLab beta ver01 with the disclaimer and the credits',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and 'SAMPLELAB - beta ver01' in SRC
      and 'DISCLAIMER: a teaching and demonstration aid.' in SRC and 'SIMUL' in SRC and 'SIMUC' in SRC
      and 'Technology Corner 10' in SRC and 'none of that code is here' in SRC and 'written new for the HP Prime' in SRC)
mi = next(i for i, l in enumerate(lines) if l.startswith('EXPORT SampleLab()'))
body = [l.strip() for l in lines[mi + 2:mi + 12] if l.strip() and not l.strip().startswith('//')]
first = next(l for l in body if not l.startswith('LOCAL'))
check('S2 the four Home settings are the first statement of SampleLab() after its LOCAL lines',
      first.startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), first)


def code_only(l):
    l = re.sub(r'"[^"\n]*"', '""', l)
    return l.split('//')[0]


nonascii = [(i + 1, l) for i, l in enumerate(lines) if any(ord(c) > 127 for c in code_only(l))]
check('S3 the code is ASCII outside strings and comments, and has no "!="', not nonascii and '!=' not in ''.join(code_only(l) for l in lines),
      nonascii[:3])
inputs = re.findall(r'INPUT\(\{(.*?)\}\s*,\s*"', SRC, flags=re.S)
fields = [f for blk in inputs for f in re.findall(r'\{(\w+),\[0\]\}', blk)]
plain = [blk for blk in inputs if re.search(r'\{\s*\w+\s*\}|(^|,)\s*\w+\s*(,|$)', blk.replace('[0]', ''))]
check('S4 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields)' % (len(inputs), len(fields)),
      len(inputs) == 9 and len(fields) == 14 and all('[0]' in blk for blk in inputs), inputs)
locs = [l for l in lines if l.strip().startswith('LOCAL ')]
check('S5 no LOCAL line names more than six', all(len(l.strip()[6:].rstrip(';').split(',')) <= 6 for l in locs))
# names: every routine carries smp; the case scan and the fleet's name check
routines = re.findall(r'^(?:EXPORT )?([A-Za-z_]\w*)\(.*\)$', SRC, flags=re.M)
check('S6 every routine but the entry point carries the tag smp (%d routines)' % len(routines),
      all(r.startswith('smp') for r in routines if r != 'SampleLab') and 'SampleLab' in routines)
cs = subprocess.run([sys.executable, 'tools/case_scan_v2.py', PROG], capture_output=True, text=True)
fn = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + sorted(__import__('glob').glob('programs/*.txt')) +
                    sorted(__import__('glob').glob('candidates/*.txt')), capture_output=True, text=True)
check('S7 case_scan_v2 finds nothing in SampleLab, and fleet_names_v2 finds no collision over the programs and candidates',
      cs.returncode == 0 and 'SAME-NAME' not in cs.stdout and 'SHADOW' not in cs.stdout and 'IN-FILE' not in cs.stdout
      and re.search(r'\b0 collisions', fn.stdout) is not None, (cs.stdout[-600:], fn.stdout[-400:]))
# the build
outp = os.path.join(SCRATCH, 'SampleLab_rebuilt.txt')
env = dict(os.environ, SAMPLELAB_OUT=outp)
bb = subprocess.run([sys.executable, 'verify/round27/make_samplelab.py'], capture_output=True, text=True, env=env)
check('S8 the program is what verify/round27/make_samplelab.py writes', bb.returncode == 0 and io.open(outp, encoding='utf-8').read() == SRC, bb.stderr[-400:])
# the tables
h0 = fresh()
age, prio, fin = MK.rossi()
v = MK.town()
check('S9 the Rossi data are the fleet\'s rossi.csv, row for row (432 men, 216 given aid)',
      G(h0, 'smpRA') == [float(a) for a in age] and G(h0, 'smpRP') == [float(a) for a in prio]
      and G(h0, 'smpRF') == [float(a) for a in fin] and sum(fin) == 216 and len(age) == 432)
check('S10 the town is town() made again here: 400 homes from 0 to 10; its mean and its parts\' means as the program has them',
      G(h0, 'smpHV') == [float(a) for a in v] and len(v) == 400 and min(v) == 0 and max(v) == 10
      and abs(G(h0, 'smpHY') - sum(v) / 400) < 1e-12
      and all(abs(G(h0, 'smpHMY')[k] - sum(v[100 * k:100 * k + 100]) / 100) < 1e-12 for k in range(4)))
# numbers in comments are claims
TOWN_MEAN = sum(v) / 400; PARTS = [sum(v[100 * k:100 * k + 100]) / 100 for k in range(4)]
S2_town = np.var(v, ddof=1); low = 10 * 2 / 48          # the means that fall in the first two columns of a row
z_srs = (TOWN_MEAN - low) / math.sqrt((1 - 20 / 400) * S2_town / 20)
z_str = (TOWN_MEAN - low) / math.sqrt(sum(0.0625 * (1 - 5 / 100) * np.var(v[100 * k:100 * k + 100], ddof=1) / 5 for k in range(4)))
low_street = min(sum(v[20 * s_:20 * s_ + 20]) / 20 for s_ in range(20))
claims = [('432 men' in SRC, True), (sum(fin) == 216, True), (PARTS == sorted(PARTS, reverse=True), True),
          ('Downtown' in SRC and 'Hillcrest' in SRC, True), ('3.34681220106' not in SRC, True),
          ('%.1f SDs below the town' % z_srs in SRC, True), ('mean for simple random samples of 20, %d for stratified' % round(z_str) in SRC, True),
          ('the lowest street\'s mean is\n      // %.2f' % low_street in SRC, True)]
check('S11 what the comments claim of the data holds: 432 men, 216 with aid; the parts\' fear falls from Downtown to Hillcrest'
      ' (%.2f, %.2f, %.2f, %.2f), as help page 5 says; a mean below 0.42, where a way\'s name reaches into its row, lies %.1f SDs'
      ' below the town\'s mean for simple random samples of 20 and %.1f for stratified, and the lowest street\'s mean is %.2f'
      % (tuple(PARTS) + (z_srs, z_str, low_street)), all(a == b for a, b in claims), claims)
refusals = ['The population N is a whole number from 2 to 1,000,000, so nothing was changed.',
            'The sample n is a whole number from 1 to 100, so nothing was changed.',
            'A sample cannot be larger than its population: n is at most N, so nothing was changed.',
            'The number of subjects is a whole number from 2 to 200, so nothing was changed.',
            'The number of groups is a whole number from 2 to 4, so nothing was changed.',
            'n is a whole number from 1 to 2,000, so nothing was changed.',
            'A seed is 0, or a whole number from 1 to 9,999, so the seed was not changed.']
check('S12 the refusals say their ranges in sentences', all(r in SRC for r in refusals), [r for r in refusals if r not in SRC])
if '--no-zip' not in sys.argv:
    from hpkit import program as kitprog  # noqa: E402
    import zipfile  # noqa: E402
    _chk = zipfile.ZipFile(os.path.join('verify', 'round30', 'checked', 'SampleLab_beta_ver01_checked.zip')).read('SampleLab_beta_ver01.hpprgm')
    _text, _, _start, _end = kitprog.read(_chk)
    check('S13 the checked file in its zip, verify/round30/checked/SampleLab_beta_ver01_checked.zip (beside the source in candidates/ until round 30; SampleLab_beta_ver01.hpprgm,'
          ' %s bytes), holds this source character for character and the block that the Virtual Calculator compiled at Check' % format(len(_chk), ','),
          kitprog.normalize_source(_text).rstrip() == kitprog.normalize_source(SRC).rstrip() and bool(kitprog.has_compiled_block(_chk, _start)))


# ======================================================================================== A: arithmetic
print('==== A: arithmetic and chances', flush=True)
# ---- A1 the sample, value for value
cases = [(2, 1), (2, 2), (6, 3), (10, 10), (100, 10), (100, 100), (1750, 10), (1000000, 100), (37, 20), (400, 100)]
rr = random.Random(7)
cases += [(N, rr.randint(1, min(N, 100))) for N in [rr.randint(2, 1000000) for _ in range(40)] + [rr.randint(2, 300) for _ in range(40)]]
bad = []
for i, (N, n) in enumerate(cases):
    r = reseed(h0, 1000 + i)
    got = h0.execute('smpPick(%d,%d)' % (N, n))
    want = rep_pick(r, N, n)
    gs, go, gd = got
    ok = ([int(x) for x in gs] == want[0] and [int(x) for x in go] == want[1] and int(gd) == want[2]
          and len(set(gs)) == n and all(1 <= x <= N for x in gs) and sorted(gs) == go)
    if not ok: bad.append((N, n))
check('A1 smpPick draws exactly what its replica draws: n different numbers from 1 to N, sorted beside, and the draws'
      ' counted (%d cases, N up to 1,000,000)' % len(cases), not bad, bad[:5])
# ---- A2 every set of n is equally likely: N = 6, n = 3, 20,000 samples inside the harness
T_A2 = '''smpTestA2(taR)
BEGIN
  LOCAL taI, taC, taS, taK, taO;
  taC := MAKELIST(0, taK, 1, 64);
  FOR taI FROM 1 TO taR DO
    taS := smpPick(6, 3);
    taO := taS(2);
    taK := 2 ^ (taO(1) - 1) + 2 ^ (taO(2) - 1) + 2 ^ (taO(3) - 1);
    taC(taK) := taC(taK) + 1;
  END;
  RETURN taC;
END;
smpTestA4(t4R)
BEGIN
  LOCAL t4I, t4C, t4L, t4K;
  t4C := MAKELIST(0, t4K, 1, 4444);
  FOR t4I FROM 1 TO t4R DO
    t4L := smpShuf(4);
    t4K := 1000 * t4L(1) + 100 * t4L(2) + 10 * t4L(3) + t4L(4);
    t4C(t4K) := t4C(t4K) + 1;
  END;
  RETURN t4C;
END;
'''
ht = fresh(extra=T_A2)
reseed(ht, 2)
cnt = ht.execute('smpTestA2(20000)')
sets = [sum(2 ** (i - 1) for i in c) for c in itertools.combinations(range(1, 7), 3)]
obs = [cnt[s - 1] for s in sets]
p2 = chi2_p(obs, [20000 / 20] * 20)
check('A2 every set of 3 of 6 is equally likely: 20,000 samples in the harness, the 20 sets\' counts against 1,000 each,'
      ' chi-square p = %.3f, and no count anywhere else' % p2, p2 > ALPHA and sum(obs) == 20000)
reseed(ht, 3)
cnt = ht.execute('smpTestA4(24000)')
perms = [1000 * a + 100 * b + 10 * c + d for a, b, c, d in itertools.permutations([1, 2, 3, 4])]
obs = [cnt[k - 1] for k in perms]
p4 = chi2_p(obs, [1000] * 24)
check('A3 every order of a shuffle is equally likely: 24,000 shuffles of 4, the 24 orders against 1,000 each, chi-square'
      ' p = %.3f' % p4, p4 > ALPHA and sum(obs) == 24000)
# ---- A4 smpShuf and smpAssign, value for value; the groups' sizes
bad = []
for i, (N, k) in enumerate([(2, 2), (3, 2), (20, 2), (30, 3), (31, 4), (200, 4), (199, 3), (432, 2), (5, 4), (4, 4)]):
    r = reseed(h0, 2000 + i)
    if N == 432:
        h0.execute('smpRossiGo()')
    else:
        S(h0, 'smpAR', 0.); S(h0, 'smpAN', float(N)); S(h0, 'smpAK', float(k)); h0.execute('smpAssign()')
    want = rep_assign(r, N, k)
    got = [int(x) for x in G(h0, 'smpAG')]
    sizes = [got.count(g) for g in range(1, k + 1)]
    if got != want or sizes != [gsize(N, k, g) for g in range(1, k + 1)] or max(sizes) - min(sizes) > 1 or [int(x) for x in G(h0, 'SMP_G')] != got:
        bad.append((N, k))
check('A4 smpAssign deals a shuffle of the subjects to the groups as its replica does; the groups\' sizes differ by one at'
      ' most, the first ones larger; SMP_G is the groups', not bad, bad)
# ---- A5 the Rossi experiment: the real means, this draw's means, the re-runs value for value
h0.execute('smpRossiGo()')
rs = G(h0, 'smpRs')
want = [sum(a for a, f in zip(age, fin) if f == 1) / 216, sum(a for a, f in zip(age, fin) if f == 0) / 216,
        sum(a for a, f in zip(prio, fin) if f == 1) / 216, sum(a for a, f in zip(prio, fin) if f == 0) / 216]
now = h0.execute('smpRossiNow()')
ag = [int(x) for x in G(h0, 'smpAG')]
nowwant = [sum(a for a, g in zip(age, ag) if g == 1) / 216, sum(a for a, g in zip(age, ag) if g == 2) / 216,
           sum(a for a, g in zip(prio, ag) if g == 1) / 216, sum(a for a, g in zip(prio, ag) if g == 2) / 216]
check('A5 the real study\'s means: age %.4f with aid, %.4f without; prior convictions %.4f and %.4f; and a draw\'s means'
      % tuple(want), all(abs(a - b) < 1e-12 for a, b in zip(rs, want)) and all(abs(a - b) < 1e-12 for a, b in zip(now, nowwant)))
r = reseed(h0, 31)
S(h0, 'smpRD', []); S(h0, 'smpRDp', [])
for _ in range(10): h0.execute('smpReRun()')
da, dp = rep_rerun(r, age, prio, 1000)
gd, gp = G(h0, 'smpRD'), G(h0, 'smpRDp')
S2a = np.var(age, ddof=1); S2p = np.var(prio, ddof=1)
sd_a, sd_p = math.sqrt(S2a * 432 / (216 * 216)), math.sqrt(S2p * 432 / (216 * 216))
check('A6 the re-runs: 1,000 differences in mean age and in prior convictions, value for value as the replica draws them',
      len(gd) == 1000 and all(abs(a - b) < 1e-9 for a, b in zip(gd, da)) and all(abs(a - b) < 1e-9 for a, b in zip(gp, dp)))
za = np.mean(gd) / (sd_a / math.sqrt(1000)); fa = np.std(gd, ddof=1) / sd_a
zp = np.mean(gp) / (sd_p / math.sqrt(1000)); fp = np.std(gp, ddof=1) / sd_p
check('A7 the re-runs\' differences center on 0 and scatter as the theory says, S*root(N/(n1 n2)): age SD %.4f against %.4f,'
      ' priors %.4f against %.4f (z of the means %.2f, %.2f)' % (np.std(gd, ddof=1), sd_a, np.std(gp, ddof=1), sd_p, za, zp),
      abs(za) < 4 and abs(zp) < 4 and 0.9 < fa < 1.1 and 0.9 < fp < 1.1)
r = reseed(h0, 32)
h0.execute('smpReRun()')
check('A8 the re-runs stop at 1,000, with a sentence, and keep the 1,000', len(G(h0, 'smpRD')) == 1000
      and G(h0, 'smpNote').startswith('1,000 re-runs is the most'))
# ---- A9 the town: every way's sample, value for value, and its rules
bad, rules = [], []
for m in range(1, 7):
    for n in (20, 40, 80, 100):
        for rep in range(5):
            r = reseed(h0, 3000 + 100 * m + n + rep)
            got = [int(x) for x in h0.execute('smpTownPick(%d,%d)' % (m, n))]
            want = rep_town(r, m, n, v)
            if got != want: bad.append((m, n, rep))
            ok = len(set(got)) == len(got) and all(1 <= x <= 400 for x in got)
            if m < 6: ok = ok and len(got) == n
            if m == 2: k = 400 // n; ok = ok and got[0] <= k and all(b - a == k for a, b in zip(got, got[1:]))
            if m == 3: ok = ok and all(sum(1 for x in got if 100 * h < x <= 100 * h + 100) == n // 4 for h in range(4))
            if m == 4:
                st = set((x - 1) // 20 for x in got)
                ok = ok and len(st) == n // 20 and all(sum(1 for x in got if (x - 1) // 20 == s_) == 20 for s_ in st)
            if m == 5: ok = ok and all(x <= 100 for x in got)
            if m == 6: ok = ok and len(got) == n
            if not ok: rules.append((m, n, rep))
check('A9 the six ways draw exactly what their replicas draw (120 samples)', not bad, bad[:5])
check('A10 every sample keeps its way\'s rules: different homes; systematic, every kth from a start of k or less;'
      ' stratified, n/4 from each part; cluster, whole streets; convenience, Downtown only; self-selected, n answered',
      not rules, rules[:5])
# ---- A11 every way's sampling distribution: 1,000 means a way at n = 20 and n = 80, against the exact theory
N_ = 400; S2 = np.var(v, ddof=1)
parts = [v[100 * k:100 * k + 100] for k in range(4)]; streets = [v[20 * s:20 * s + 20] for s in range(20)]


def theory(m, n):
    if m == 1: return TOWN_MEAN, math.sqrt((1 - n / N_) * S2 / n)
    if m == 2:
        k = N_ // n; ms = [sum(v[r::k][:n]) / n for r in range(k)]
        return TOWN_MEAN, math.sqrt(sum((x - TOWN_MEAN) ** 2 for x in ms) / k)
    if m == 3:
        nh = n // 4
        return TOWN_MEAN, math.sqrt(sum(0.0625 * (1 - nh / 100) * np.var(p, ddof=1) / nh for p in parts))
    if m == 4:
        mm = n // 20; sc = [sum(s_) / 20 for s_ in streets]
        return TOWN_MEAN, math.sqrt((1 - mm / 20) * np.var(sc, ddof=1) / mm)
    if m == 5: return PARTS[0], math.sqrt((1 - n / 100) * np.var(parts[0], ddof=1) / n)
    rs_ = random.Random(99); ms = [np.mean([v[h - 1] for h in rep_town(rs_, 6, n, v)]) for _ in range(20000)]
    return float(np.mean(ms)), float(np.std(ms, ddof=1))


TH = {}
for n in (20, 80):
    S(h0, 'smpHn', float(n)); S(h0, 'smpHMs', [[], [], [], [], [], []])
    for m in range(1, 7):
        S(h0, 'smpHM', float(m))
        reseed(h0, 5000 + m + n)
        for _ in range(10): h0.execute('smpTownRuns()')
        ms = G(h0, 'smpHMs')[m - 1]
        mu, sd = theory(m, n); TH[(m, n)] = (mu, sd)
        se_mu = sd / math.sqrt(1000) if sd > 0 else 0
        z = (np.mean(ms) - mu) / se_mu if se_mu > 0 else (0 if abs(np.mean(ms) - mu) < 1e-12 else 99)
        ratio = np.std(ms, ddof=1) / sd if sd > 0 else 1.0
        if m == 4: lo_, hi_ = 0.8, 1.2           # 20 streets: the means take few values, so the SD's own scatter is larger
        else: lo_, hi_ = 0.9, 1.1
        check('A11 %s, n = %d: 1,000 means center at %.3f (theory %.3f, z %.2f) and scatter %.3f (theory %.3f)'
              % (['simple random', 'systematic', 'stratified', 'cluster', 'convenience', 'self-selected'][m - 1], n,
                 np.mean(ms), mu, z, np.std(ms, ddof=1), sd), len(ms) == 1000 and abs(z) < 4 and lo_ < ratio < hi_)
check('A12 the help\'s claims hold for this town at every n (theory): cluster scatters most of all; of the four ways that'
      ' center on the town\'s mean, stratified and systematic scatter least; convenience and self-selected center away',
      all(theory(4, n)[1] > max(theory(m, n)[1] for m in (1, 2, 3, 5)) and
          max(theory(2, n)[1], theory(3, n)[1]) < theory(1, n)[1] < theory(4, n)[1] for n in (20, 40, 80, 100))
      and abs(theory(5, 20)[0] - TOWN_MEAN) > 2 and abs(TH[(6, 20)][0] - TOWN_MEAN) > 0.5)

# ---- A13 the six models: their data value for value, then against the model
MODELS = {1: (100., 15.), 2: (-3., 7.5), 3: (10., 0.), 4: (10., 0.3), 5: (4., 0.), 6: (0., 0.)}
TAB_V, TAB_W = [1., 2., 3., 4., 5., 6.], [1., 1., 1., 1., 1., 1.]


def set_model(h, m, a, b, n=2000):
    pa, pb = list(G(h, 'smpPA')), list(G(h, 'smpPB'))
    pa[m - 1], pb[m - 1] = float(a), float(b)
    S(h, 'smpPA', pa); S(h, 'smpPB', pb); S(h, 'smpDM', float(m)); S(h, 'smpDn', float(n))
    if m in (4, 5): h.execute('smpTabBuild()')
    if m == 6: h.execute('smpTabRead()')
    h.execute('smpModelMoments()')


hm = fresh(app={'C1': TAB_V, 'C2': TAB_W})
bad = []
for m, (a, b) in MODELS.items():
    set_model(hm, m, a, b, 501)
    r = reseed(hm, 7000 + m)
    hm.execute('smpGen()')
    got = G(hm, 'smpX')
    want = rep_gen(r, m, a, b, 501, G(hm, 'smpCV'), G(hm, 'smpCF'))
    if len(got) != 501 or any(abs(x - y) > 1e-9 * max(1, abs(y)) for x, y in zip(got, want)) or G(hm, 'SMP_X') != got:
        bad.append(m)
check('A13 each model\'s data are what its replica draws, value for value (501 values, an odd n), and SMP_X holds them',
      not bad, bad)
DIST = {1: stats.norm(100, 15), 2: stats.uniform(-3, 10.5), 3: stats.expon(scale=10)}
for m in (1, 2, 3):
    set_model(hm, m, *MODELS[m])
    reseed(hm, 7100 + m)
    xs = []
    for _ in range(10):
        hm.execute('smpGen()'); xs += G(hm, 'smpX')
    pk = stats.kstest(xs, DIST[m].cdf).pvalue
    mu, sd = G(hm, 'smpDmu'), G(hm, 'smpDsg')
    check('A14 %s: 20,000 values against the model, Kolmogorov-Smirnov p = %.3f; the model\'s own mean and SD %.4g and %.4g'
          ' are the distribution\'s' % (['', 'normal(100, 15)', 'uniform(-3, 7.5)', 'exponential(mean 10)'][m], pk, mu, sd),
          pk > ALPHA and abs(mu - DIST[m].mean()) < 1e-9 and abs(sd - DIST[m].std()) < 1e-9)
# the discrete models' tables against SciPy, over a grid
worst, cases = 0.0, 0
for t in (1, 2, 5, 10, 37, 100, 500, 1000):
    for pp in (1e-6, 0.001, 0.05, 0.3, 0.5, 0.77, 0.999, 1 - 1e-6):
        set_model(hm, 4, t, pp)
        cv, cf = G(hm, 'smpCV'), G(hm, 'smpCF')
        ref = stats.binom(t, pp)
        lo = cv[0]
        ok = cf[-1] == 1.0 and all(b >= a for a, b in zip(cf, cf[1:])) and max(cf) <= 1.0 and cv == [float(k) for k in range(int(lo), int(lo) + len(cv))]
        if not ok: worst = 9
        for k, c in zip(cv, cf):
            worst = max(worst, abs(c - ref.cdf(k)) - ref.cdf(lo - 1)); cases += 1
for lam in (1e-6, 0.01, 0.5, 1, 4, 9.5, 50, 333.3, 1000):
    set_model(hm, 5, lam, 0)
    cv, cf = G(hm, 'smpCV'), G(hm, 'smpCF')
    ref = stats.poisson(lam); lo = cv[0]
    if cf[-1] != 1.0 or not all(b >= a for a, b in zip(cf, cf[1:])) or max(cf) > 1.0: worst = 9
    for k, c in zip(cv, cf):
        worst = max(worst, abs(c - ref.cdf(k)) - ref.cdf(lo - 1)); cases += 1
check('A15 the binomial and Poisson tables: whole values in a row, cumulative chances never falling and never above 1,'
      ' the last exactly 1, each within 1E-12 of SciPy\'s (beyond what the table leaves out below its first value):'
      ' %d values, worst %.1E' % (cases, worst),
      worst < 1e-12)
for p_, t_ in ((0., 10.), (1., 10.)):
    set_model(hm, 4, t_, p_)
    check('A15b a binomial with p = %g gives %d every time' % (p_, 0 if p_ == 0 else t_),
          G(hm, 'smpCV') == [0. if p_ == 0 else t_] and G(hm, 'smpCF') == [1.])
for m, ref in ((4, stats.binom(10, 0.3)), (5, stats.poisson(4)), (6, None)):
    set_model(hm, m, *MODELS[m])
    reseed(hm, 7200 + m)
    xs = []
    for _ in range(10):
        hm.execute('smpGen()'); xs += G(hm, 'smpX')
    ks = sorted(set(xs))
    if m == 6:
        exp = [20000 / 6] * 6; obs = [xs.count(k) for k in TAB_V]
    else:
        cut = [k for k in range(0, int(max(xs)) + 2)]
        exp = [20000 * ref.pmf(k) for k in cut]; obs = [xs.count(k) for k in cut]
        # pool the small expected counts at the top into one cell
        while exp[-1] < 5: exp[-2] += exp[-1] + 20000 * ref.sf(cut[-1]); obs[-2] += obs[-1]; exp.pop(); obs.pop()
        exp[-1] = 20000 - sum(exp[:-1])
    pc = chi2_p(obs, exp)
    mu, sd = G(hm, 'smpDmu'), G(hm, 'smpDsg')
    tm, ts = ((3.0, math.sqrt(2.1)) if m == 4 else (4.0, 2.0) if m == 5 else (3.5, math.sqrt(35 / 12)))
    check('A16 %s: 20,000 values against the model, chi-square p = %.3f; the model\'s mean and SD %.4g and %.4g'
          % (['', '', '', '', 'binomial(10, 0.3)', 'Poisson(4)', 'a fair die from C1 and C2'][m], pc, mu, sd),
          pc > ALPHA and abs(mu - tm) < 1e-9 and abs(sd - ts) < 1e-9)
# ---- A17 the histogram: every value in its bar, the window, the model's counts
bad = []
for m, (a, b) in MODELS.items():
    for n in (1, 7, 50, 2000):
        set_model(hm, m, a, b, n)
        reseed(hm, 7300 + m + n)
        hm.execute('smpGen()')
        x = G(hm, 'smpX'); lo, w, B = G(hm, 'smpDLo'), G(hm, 'smpDW'), int(G(hm, 'smpDB')); dc = G(hm, 'smpDC'); de = G(hm, 'smpDE')
        cnt = [0] * B
        for xv in x:
            k = int(math.floor((xv - lo) / w + 1e-9)) + 1
            cnt[min(B, max(1, k)) - 1] += 1
        ok = sum(dc) == n and [int(c) for c in dc] == cnt and lo <= min(x) and lo + B * w >= max(x) and len(de) == B
        # the model's count of each bar
        if m <= 3:
            ref = DIST[m] if m != 2 else stats.uniform(a, b - a)
            want = [n * max(0, ref.cdf(lo + k * w) - ref.cdf(lo + (k - 1) * w)) for k in range(1, B + 1)]
        else:
            if m == 6: pmf = {vv: 1 / 6 for vv in TAB_V}
            else:
                rv = stats.binom(int(a), b) if m == 4 else stats.poisson(a)
                pmf = {float(k): rv.pmf(k) for k in G(hm, 'smpCV')}
            want = [0.0] * B
            for vv, pv in pmf.items():
                k = int(math.floor((vv - lo) / w + 1e-9)) + 1
                if 1 <= k <= B: want[k - 1] += n * pv
        ok = ok and all(abs(p_ - q_) < 1e-9 * max(1, n) for p_, q_ in zip(de, want))
        if not ok: bad.append((m, n))
check('A17 the histogram: every value counted in its own bar, the window holding every value, and each bar\'s count'
      ' from the model n times its chance (6 models, n of 1, 7, 50 and 2,000)', not bad, bad)
# ---- A18 the numbers on the pages: C(N, n), n/N, the formats
def comb_text(N, n):
    c, ex = 1, True
    for i in range(1, n + 1):
        if ex:
            if c * (N - n + i) < 10 ** 12: c = c * (N - n + i) // i
            else: ex = False
    if ex: return '{:,}'.format(c), 0
    C = math.comb(N, n); e = len(str(C)) - 1
    mant = round(C / 10 ** e, 3)
    from decimal import Decimal, ROUND_HALF_UP
    mant = float(Decimal(C) / Decimal(10) ** e)
    mant = float(Decimal(repr(mant)).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
    if mant >= 10: mant = round(mant / 10, 3); e += 1
    return 'about %.3fE%d' % (mant, e), e + 1


bad = []
for N, n in [(2, 1), (6, 3), (40, 5), (100, 5), (100, 10), (1750, 10), (1000000, 100), (52, 5), (30, 30), (999, 4),
             (1000, 4), (10000, 3), (400, 100), (200, 100), (60, 30)]:
    got = hm.execute('smpComb(%d,%d)' % (N, n))
    want = comb_text(N, n)
    if got[0] != want[0] or int(got[1]) != want[1]: bad.append((N, n, got, want))
check('A18 the count of possible samples, C(N, n): exact with commas while every product stays below 1E12, otherwise'
      ' "about" with four digits and the count of digits, as Python\'s exact math.comb gives them', not bad, bad[:4])
bad = []
for vv, want in [(0.1, '0.1'), (10 / 1750, '0.005714'), (0.25, '0.25'), (1.0, '1'), (25 / 100, '0.25'), (2.5, '2.5'),
                 (100.0, '100'), (15.0, '15'), (3.0, '3'), (1.449137674618944, '1.449'), (1e-4, '0.0001'), (5.161e-4, '0.0005161'),
                 (1e-6, '0.000001'), (139.296, '139.3'), (12345.6, '12,346'), (-2.5, MINUS + '2.5')]:
    got = hm.execute('smpGs(%r)' % vv)
    if got != want and got.replace('-', MINUS) != want: bad.append((vv, got, want))
check('A19 a chance or a model\'s number prints with up to four significant digits and no zeros after them,'
      ' in fixed form down to 1E-9, and a number of five digits or more whole (0.1, 0.005714, 0.000001, 100, 1.449, 12,346)', not bad, bad)
bad = []
for vv, dd, want in [(9.99962, -1, 'max 9.99962'), (9.9999996, -1, 'max 9.99999'), (149.4123, -1, 'max 149.412'), (63.0123456, 1, 'max 63.0124'),
                     (-9512.3456, 1, 'max ' + MINUS + '9,512.34'), (-9512.3456, -1, 'max ' + MINUS + '9,512.35'), (999999999., -1, 'max 1.000E9'), (99999999., -1, 'max 99,999,999'),
                     (-123456789., 1, 'max ' + MINUS + '1.235E8'), (5.713e-7, 1, 'max 5.713E' + MINUS + '7'), (1., 1, 'max 1'), (0., 1, 'max 0'),
                     (0.0360812, 1, 'max 0.0360812')]:
    got = hm.execute('smpEnd("max ", %r, %d)' % (vv, dd))
    if got != want: bad.append((vv, dd, got, want))
check('A20 the least and greatest values print to six significant digits, rounded toward the inside of the data (the greatest'
      ' down, the least up), so that 9.9999996 from Uniform(0, 10) shows as 9.99999 and never as the 10 it cannot reach; below'
      ' 0.000001, or too wide for lab 4\'s 80 pixels (nine digits), with a power of ten', not bad, bad)


# ======================================================================================== B: behaviour
print('==== B: behaviour', flush=True)
OV.install()
from decimal import Decimal, ROUND_HALF_UP  # noqa: E402
import ppl_run_v3e as RUN  # noqa: E402
TIMES, MU, SG, LAM, XB = chr(215), chr(956), chr(963), chr(955), chr(57344)
MAIN = ['A simple random sample', 'Random assignment', 'Six ways to sample a town', 'Synthetic data',
        'Seed for the random numbers', 'Help', 'Quit']
KEYS1 = ['Draw', 'Size', 'Order', TIMES + '100', 'Help', 'Back']
KEYS2 = ['Again', 'Size', 'Rossi', '', 'Help', 'Back']
KEYS2R = ['Again', 'Own', TIMES + '100', 'View', 'Help', 'Back']
KEYS3 = ['Draw', 'Method', TIMES + '100', 'n', 'Help', 'Back']
KEYS4 = ['New', 'Model', 'n', 'Store', 'Help', 'Back']
WAYS = ['Simple random', 'Systematic', 'Stratified', 'Cluster', 'Convenience', 'Self-selected']
WAYS_MENU = ['Simple random', 'Systematic', 'Stratified by part', 'Cluster (whole streets)', 'Convenience (near the station)',
             'Self-selected (who answers)']
PARTN = ['Downtown', 'Riverside', 'Westgate', 'Hillcrest']
MODELN = ['Normal', 'Uniform', 'Exponential', 'Binomial', 'Poisson', 'Your table']
GROUPN = ['A', 'B', 'C', 'D']


def one(pg, x, y):
    t = at(pg, x, y)
    return t[0] if t else None


def labs(h): return [p for p in h.pages if p.func == 'smpShow']
def I(n): return '{:,}'.format(int(round(n)))
def pl(n, w): return '1 ' + w if n == 1 else I(n) + ' ' + w + 's'


def dround(v, d):
    """ROUND(v, d) as the Prime does it (prime_facts_v1, fact 8): the decimal the calculator holds, taken here as the decimal
    of 15 significant digits nearest the float (4.65 - 4.355 is 0.295 on the Prime and 0.29499999999999993 in a float),
    then a half away from zero"""
    x = Decimal(repr(float(v)))
    if x != 0: x = x.quantize(Decimal(1).scaleb(x.adjusted() - 14), rounding=ROUND_HALF_UP)
    return x.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)


def fx(v, d):
    """smpF written again: d decimals, rounded as the Prime rounds, Home's minus, commas; a value that rounds to zero has
    no sign, as on the Prime (Lessons Learned v7zze s3; prime_facts_v1, fact 8)"""
    r = dround(v, d)
    s_ = '{:,.{}f}'.format(abs(r), d)
    return (MINUS + s_) if r < 0 else s_


def gref(v):
    """smpG written again: about four significant digits (RegressLab's rule, its verify script's gref)"""
    if v == 0: return '0'
    a = abs(v); e = math.floor(math.log10(a) + 1e-9)
    if 0.001 <= a < 1e7: return fx(v, max(0, min(10, 3 - e)))
    m = v / 10 ** e
    if abs(round(m, 3)) >= 10: e += 1; m = v / 10 ** e
    return fx(m, 3) + 'E' + (MINUS if e < 0 else '') + str(abs(e))


def gsref(v):
    """smpGs written again: four significant digits without the zeros after them, fixed down to 1E-9"""
    if v == 0: return '0'
    a = abs(v)
    if a < 1e-9 or a >= 1e7: return gref(v)
    s_ = fx(v, max(0, min(12, 3 - math.floor(math.log10(a) + 1e-9))))
    return s_.rstrip('0').rstrip('.') if '.' in s_ else s_


def tref(v):
    """smpT written again: a number as typed, up to six decimals"""
    s_ = fx(v, 6)
    return s_.rstrip('0').rstrip('.') if '.' in s_ else s_


H0 = fresh()
RED, ORNG, BLUE, GRID = G(H0, 'smpRED'), G(H0, 'smpORNG'), G(H0, 'smpBLUE'), G(H0, 'smpGRID')
BL = list(G(H0, 'smpBl'))


def fills(pg, colour):
    """the corners of the filled rectangles of one colour (RECT_P's arguments after G1: x1, y1, x2, y2, edge, fill)"""
    return sorted((int(s_.args[0]), int(s_.args[1])) for s_ in pg.shapes if s_.cmd == 'RECT_P' and len(s_.args) >= 6 and s_.args[5] == colour)


def lines_of(pg, colour):
    return [s_ for s_ in pg.shapes if s_.cmd == 'LINE_P' and len(s_.args) >= 5 and s_.args[4] == colour]


def cells(N, band=1):
    hq = fresh(); hq.execute('smpGeom(%d,%d)' % (N, band))
    return {u: tuple(int(c) for c in hq.execute('smpCell(%d)' % u)) for u in range(1, N + 1)}, int(G(hq, 'smpGp'))


def numtext(pg, x=162, y0=51, y1=111):
    """the lines of numbers at x from y0 to y1, joined"""
    return ' '.join(t.text for t in sorted(pg.texts, key=lambda t: t.y) if t.x == x and y0 <= t.y <= y1)


def rowbounds(N, r):
    """the first and last units of row r (1 to 20) of the band: 20(v - 1)/N from r - 1 to just below r"""
    return -(-(r - 1) * N // 20) + 1, -(-r * N // 20)


def rowof(N, x): return min(19, (20 * (x - 1)) // N) + 1


# ---- B1, B2 the start and the end
h, res, err = run()
wel = h.pages[0]
check('B1 SampleLab() opens on its page ("SampleLab", "beta ver01", "Any key or tap to begin"); a key shows the menu "SampleLab" of'
      ' seven items; Esc at the menu ends the program with "SampleLab: nothing was drawn", no error and nothing left unused',
      err is None and wel.func == 'smpWelcome' and one(wel, 14, 10) == 'SampleLab' and one(wel, 244, 14) == 'beta ver01'
      and one(wel, 14, 214) == 'Any key or tap to begin' and [c.title for c in h.chooses] == ['SampleLab'] and h.chooses[0].items == MAIN
      and res == 'SampleLab: nothing was drawn' and h.leftover() == ([], [], []) and not h.warnings, (err, res, h.warnings, h.leftover()))
h2 = Harness(PROG, idle_key=4, home_minus=True, seed=0); h2.max_screens = 6000
h2.tap(150, 120); h2.choose(7)
res2 = h2.execute('SampleLab()')
check('B2 a tap begins as a key does, and Quit, item 7, ends the program the same way', res2 == 'SampleLab: nothing was drawn'
      and len(h2.chooses) == 1 and h2.leftover() == ([], [], []), (res2, h2.leftover()))

# ---- B3 lab 1 opens
P100, GP100 = cells(100)
h, res, err = run(lambda h: h.choose(1), seed=11)
rng = random.Random(11); S1, O1, d1 = rep_pick(rng, 100, 10)
pg = labs(h)[0]; ct, cd = comb_text(100, 10)
check('B3 lab 1 opens with a simple random sample of 10 from 1 to 100, the one its replica draws (%s): "Population: units 1 to'
      ' 100.  Sample: n = 10.", the sample in the order drawn, the count of possible samples (%s), how many draws RANDINT took and'
      ' how many repeats it skipped (%s), each unit\'s chance 10/100 = 0.1, the sample\'s squares red, the soft keys %s, SMP_S,'
      ' and the line it returns' % (S1, ct, d1 - 10, KEYS1),
      err is None and one(pg, 6, 2) == 'A simple random sample' and one(pg, 6, 23) == 'Population: units 1 to 100.  Sample: n = 10.'
      and one(pg, 162, 38) == 'In the order drawn:' and numtext(pg) == ', '.join(I(x) for x in S1)
      and one(pg, 162, 140) == 'Possible samples, all' and one(pg, 162, 152) == 'equally likely:' and one(pg, 162, 164) == '%s (%d digits)' % (ct, cd)
      and under(pg) == ['%s of RANDINT(1, 100): %s skipped.' % (pl(d1, 'draw'), pl(d1 - 10, 'repeat')), "Each unit's chance of being in it: 10/100 = 0.1."]
      and fills(pg, RED) == sorted(P100[u] for u in S1) and menus(h)[0] == KEYS1 and res == 'SampleLab: a sample of 10 in SMP_S'
      and G(h, 'SMP_S') == [float(x) for x in S1],
      (numtext(pg), under(pg), one(pg, 162, 164), fills(pg, RED)[:3], menus(h)[:1], res))

# ---- B4 lab 1's keys: Draw, Enter, Order, a tap on a square, x100 twice
rng = random.Random(12)
S1_, S2_, S3_ = rep_pick(rng, 100, 10), rep_pick(rng, 100, 10), rep_pick(rng, 100, 10)
T1 = collections.Counter()
for _ in range(100): T1.update(rep_pick(rng, 100, 10)[0])
T2 = collections.Counter(T1)
for _ in range(100):
    last = rep_pick(rng, 100, 10)[0]; T2.update(last)
u_in = S3_[0][2]; u_out = min(set(range(1, 101)) - set(S3_[0]))
tapc = lambda u: (P100[u][0] + 3, P100[u][1] + 3)


def b4(h):
    h.choose(1).tap(*K1).press('Enter').tap(*K3).tap(*tapc(u_in)).tap(*tapc(u_out)).tap(*K3).tap(*K4).tap(*tapc(u_in)).tap(*K4)


h, res, err = run(b4, seed=12)
L = labs(h)


def shade(c, e):
    r = c / e; k = 1
    if r >= 0.7: k = 2
    if r >= 0.9: k = 3
    if r > 1.1: k = 4
    if r > 1.3: k = 5
    return BL[k - 1]


def tally_ok(pg, T, runs):
    e = runs * 10 / 100
    want = sorted((P100[u], shade(T[u], e)) for u in range(1, 101))
    got = sorted(((int(s_.args[0]), int(s_.args[1])), s_.args[5]) for s_ in pg.shapes if s_.cmd == 'RECT_P' and len(s_.args) >= 6 and s_.args[5] in BL)
    return got == want and one(pg, 162, 38) == 'How often each was' and one(pg, 162, 50) == 'chosen in %s samples:' % I(runs) \
        and one(pg, 162, 70) == 'on average %s times' % gref(e) and one(pg, 162, 82) == '(%s %s 10/100)' % (I(runs), TIMES) \
        and one(pg, 162, 102) == 'fewest: %d' % min(T[u] for u in range(1, 101)) and one(pg, 162, 114) == 'most: %d' % max(T[u] for u in range(1, 101)) \
        and one(pg, 162, 134) == 'Darker: chosen more often' and one(pg, 162, 146) == 'than the average.' \
        and under(pg) == ['Every unit has the same chance, so the counts differ only', 'by chance, and less and less, for their size, as samples add up.']


check('B4 lab 1\'s keys, every sample its replica\'s: Draw draws a new sample and so does Enter; Order shows it sorted ("Sorted:")'
      ' and again in the order drawn; a tap on a square names its unit and rings it ("Unit %d is in the sample: it was drawn 3rd.",'
      ' "Unit %d is not in this sample."); %s100 counts 100 more samples, each square shaded by how often its unit was chosen'
      ' against the average, 10 (fewest %d, most %d), and a tap then gives the count ("Unit %d was chosen %s in 100 samples.");'
      ' %s100 again makes it 200, on average 20 times'
      % (u_in, u_out, TIMES, min(T1[u] for u in range(1, 101)), max(T1[u] for u in range(1, 101)), u_in, pl(T1[u_in], 'time'), TIMES),
      err is None and len(L) == 10 and numtext(L[1]) == ', '.join(I(x) for x in S2_[0]) and numtext(L[2]) == ', '.join(I(x) for x in S3_[0])
      and one(L[3], 162, 38) == 'Sorted:' and numtext(L[3]) == ', '.join(I(x) for x in S3_[1])
      and note(L[4]) == ['Unit %d is in the sample: it was drawn 3rd.' % u_in] and len(lines_of(L[4], ORNG)) == 4
      and note(L[5]) == ['Unit %d is not in this sample.' % u_out]
      and one(L[6], 162, 38) == 'In the order drawn:' and numtext(L[6]) == ', '.join(I(x) for x in S3_[0])
      and tally_ok(L[7], T1, 100) and note(L[8]) == ['Unit %d was chosen %s in 100 samples.' % (u_in, pl(T1[u_in], 'time'))]
      and tally_ok(L[9], T2, 200) and G(h, 'SMP_S') == [float(x) for x in last],
      ([note(p) for p in L], [one(p, 162, 38) for p in L], numtext(L[1]), tally_ok(L[7], T1, 100)))

# ---- B5 lab 1's Size form: its refusals, Cancel, and a change
REF1 = ['The population N is a whole number from 2 to 1,000,000, so nothing was changed.'] * 3 + \
       ['The sample n is a whole number from 1 to 100, so nothing was changed.'] * 3 + \
       ['A sample cannot be larger than its population: n is at most N, so nothing was changed.']


def b5(h):
    h.choose(1)
    for a, b in ((1, 10), (1000001, 10), (2.5, 10), (100, 0), (100, 101), (100, 1.5), (5, 6)):
        h.tap(*K2).answer({'szN': float(a), 'szK': float(b)})
    h.tap(*K2).answer(CANCEL)
    h.tap(*K2).answer({'szN': 40., 'szK': 5.})


h, res, err = run(b5, seed=13)
L = labs(h); rng = random.Random(13); S0 = rep_pick(rng, 100, 10); S40 = rep_pick(rng, 40, 5)
check('B5 lab 1\'s Size asks "Population and sample" (N:, n:, with their ranges in the help lines); N of 1, 1,000,001 or 2.5, n of 0,'
      ' 101 or 1.5, and n above N are each refused with a sentence and change nothing, nor does Cancel; N = 40, n = 5 draws a new'
      ' sample of 5 from 40 (its replica\'s), each unit\'s chance 5/40 = 0.125',
      err is None and len(h.inputs) == 9 and h.inputs[0].title == 'Population and sample' and h.inputs[0].labels == ['N:', 'n:']
      and h.inputs[0].helps == ['A whole number from 2 to 1,000,000', 'A whole number from 1 to 100, and at most N']
      and boxes(h) == REF1 and len(L) == 10 and all(one(p, 6, 23) == one(L[0], 6, 23) and numtext(p) == numtext(L[0]) for p in L[1:9])
      and numtext(L[0]) == ', '.join(I(x) for x in S0[0]) and one(L[9], 6, 23) == 'Population: units 1 to 40.  Sample: n = 5.'
      and numtext(L[9]) == ', '.join(I(x) for x in S40[0]) and under(L[9])[1] == "Each unit's chance of being in it: 5/40 = 0.125.",
      (boxes(h), len(L), [one(p, 6, 23) for p in L], under(L[-1])))

# ---- B6 a population above 400: the band of twenty rows
N_B = 1750


def b6(h):
    h.choose(1).tap(*K2).answer({'szN': float(N_B), 'szK': 25.}).tap(10, 38 + 6 * 2 + 3).tap(*K4).tap(10, 38 + 6 * 10 + 2)


h, res, err = run(b6, seed=14)
L = labs(h); rng = random.Random(14); rep_pick(rng, 100, 10)
SB, OB, dB = rep_pick(rng, N_B, 25)
TB = [0] * 20
for _ in range(100):
    for x in rep_pick(rng, N_B, 25)[0]: TB[rowof(N_B, x) - 1] += 1
marks = []
for x in SB:
    w = 20 * (x - 1) / N_B; r_ = min(19, int(w)); y_ = 38 + r_ * 6 + 3; p_ = 6 + int(150 * (w - r_))
    marks.append((p_ - 1, y_ - 2))
a3, b3 = rowbounds(N_B, 3); k3 = sum(1 for x in SB if rowof(N_B, x) == 3)
a11, b11 = rowbounds(N_B, 11)
mx = max(125 * 1.6, max(TB))
bars = sorted((6, 38 + 6 * r_ + 1, 6 + int(min(150, 150 * TB[r_] / mx))) for r_ in range(20) if 6 + int(min(150, 150 * TB[r_] / mx)) > 6)
gotbars = sorted((int(s_.args[0]), int(s_.args[1]), int(s_.args[2])) for s_ in L[3].shapes if s_.cmd == 'RECT_P' and len(s_.args) >= 6 and s_.args[5] == BLUE and int(s_.args[0]) == 6)
shown = numtext(L[1], y0=51, y1=111)
check('B6 with N = 1,750 and n = 25 the picture is a band of twenty rows, each a twentieth of the units, read like a page'
      ' ("1 to 1,750, row by row"), each unit of the sample (its replica\'s) a red mark at its place in its row; RANDINT\'s'
      ' command is written as typed, "RANDINT(1, 1750)"; a tap on row 3 names its units, %d to %d, and how many of the sample'
      ' are in it (%d); %s100 counts each row\'s units chosen in 100 samples as bars (on average 125.0, fewest %d, most %d),'
      ' with the scale "0" to "%s times" under them, and a tap on row 11 gives its count ("Units %s to %s: chosen %s in 100'
      ' samples.")' % (a3, b3, k3, TIMES, min(TB), max(TB), I(mx), I(a11), I(b11), pl(TB[10], 'time')),
      err is None and one(L[1], 6, 23) == 'Population: units 1 to 1,750.  Sample: n = 25.' and one(L[1], 6, 162) == '1 to 1,750, row by row'
      and fills(L[1], RED) == sorted(marks) and shown == ', '.join(I(x) for x in SB)[:len(shown)]
      and under(L[1]) == ['%s of RANDINT(1, 1750): %s skipped.' % (pl(dB, 'draw'), pl(dB - 25, 'repeat')), "Each unit's chance of being in it: 25/1,750 = 0.01429."]
      and note(L[2]) == ['Units %s to %s: %s.' % (I(a3), I(b3), ('none of this sample' if k3 == 0 else '%d of this sample' % k3))]
      and one(L[3], 162, 50) == 'chosen (by twentieths)' and one(L[3], 162, 62) == 'in 100 samples:' and one(L[3], 162, 82) == 'on average 125.0 each'
      and one(L[3], 162, 102) == 'fewest: %d' % min(TB) and one(L[3], 162, 114) == 'most: %d' % max(TB) and one(L[3], 162, 134) == 'Red dashes: the average.'
      and [t.text for t in L[3].texts if t.y == 162] == ['0', I(mx) + ' times'] and gotbars == bars
      and note(L[4]) == ['Units %s to %s: chosen %s in 100 samples.' % (I(a11), I(b11), pl(TB[10], 'time'))],
      (one(L[1], 6, 162), fills(L[1], RED)[:3], sorted(marks)[:3], note(L[2]), [t.text for t in L[3].texts if t.y == 162], gotbars[:3], bars[:3], note(L[4])))

# ---- B7 the largest population: N = 1,000,000 and n = 100
h, res, err = run(lambda h: h.choose(1).tap(*K2).answer({'szN': 1e6, 'szK': 100.}), seed=15)
L = labs(h); rng = random.Random(15); rep_pick(rng, 100, 10); SM, OM, dM = rep_pick(rng, 1000000, 100)
shown = numtext(L[1]); k_shown = len(shown.rstrip(',').split(', '))      # numbers stand apart by a comma and a space
ctM, cdM = comb_text(1000000, 100)
check('B7 N = 1,000,000 and n = 100: the six lines show the sample\'s first %d numbers and then "... and %d more in SMP_S", which holds'
      ' all 100; the count of possible samples is "%s (%d digits)"; RANDINT\'s command reads RANDINT(1, 1000000)' % (k_shown, 100 - k_shown, ctM, cdM),
      err is None and one(L[1], 6, 23) == 'Population: units 1 to 1,000,000.  Sample: n = 100.' and shown.rstrip(',') == ', '.join(I(x) for x in SM[:k_shown])
      and one(L[1], 162, 123) == '... and %d more in SMP_S' % (100 - k_shown) and one(L[1], 162, 164) == '%s (%d digits)' % (ctM, cdM)
      and G(h, 'SMP_S') == [float(x) for x in SM] and under(L[1])[0] == '%s of RANDINT(1, 1000000): %s skipped.' % (pl(dM, 'draw'), pl(dM - 100, 'repeat')),
      (shown[-60:], one(L[1], 162, 123), one(L[1], 162, 164), ctM))

# ---- B8 the tally stops at 1,000 samples, and Draw starts again
h, res, err = run(lambda h: h.choose(1).tap(*K4).tap(*K4).tap(*K4).tap(*K4).tap(*K4).tap(*K4).tap(*K4).tap(*K4).tap(*K4).tap(*K4).tap(*K4).tap(*K1), seed=16)
L = labs(h)
check('B8 the tally stops at 1,000 samples: an eleventh %s100 adds none and says "1,000 samples is the most; Draw starts again.",'
      ' and Draw does start again, with a new sample in the order drawn' % TIMES,
      err is None and len(L) == 13 and one(L[10], 162, 50) == 'chosen in 1,000 samples:' and one(L[11], 162, 50) == 'chosen in 1,000 samples:'
      and note(L[11]) == ['1,000 samples is the most; Draw starts again.'] and one(L[12], 162, 38) == 'In the order drawn:' and note(L[12]) == [],
      ([one(p, 162, 50) for p in L], note(L[11])))

# ---- B9 lab 2 opens: 20 subjects in 2 groups, Again, Enter, a tap
GC = list(G(H0, 'smpGC'))
P20, GP20 = cells(20, 0)


def groups_shown(pg):
    """the right panel's lists: {'A': 'numbers', ...}, a label at x 162 and its lines at x 178"""
    out, cur = collections.OrderedDict(), None
    for t in sorted([t for t in pg.texts if t.x in (162, 178) and 38 <= t.y < 182], key=lambda t: (t.y, t.x)):
        if t.x == 162: cur = t.text[:-1]; out[cur] = []
        else: out[cur].append(t.text)
    return {k: ' '.join(v_) for k, v_ in out.items()}


def groups_want(Gs, k):
    return {GROUPN[g]: ', '.join(I(s_ + 1) for s_ in range(len(Gs)) if Gs[s_] == g + 1) for g in range(k)}


def groups_ok(pg, Gs, k):
    """every group's list, or as much of it as fits, ending in " ..." when cut"""
    got, want = groups_shown(pg), groups_want(Gs, k)
    if list(got) != list(want): return False
    for g in want:
        a = got[g]
        if a.endswith(' ...'):
            if not want[g].startswith(a[:-4].rstrip(',')): return False
        elif a != want[g]: return False
    return True


def cell_colours(pg, P):
    return sorted(((int(s_.args[0]), int(s_.args[1])), s_.args[5]) for s_ in pg.shapes if s_.cmd == 'RECT_P' and len(s_.args) >= 6 and s_.args[5] in GC
                  and (int(s_.args[0]), int(s_.args[1])) in P.values())


rng = random.Random(21)
A1_, A2_, A3_ = rep_assign(rng, 20, 2), rep_assign(rng, 20, 2), rep_assign(rng, 20, 2)
h, res, err = run(lambda h: h.choose(2).tap(P20[3][0] + 5, P20[3][1] + 5).tap(*K1).press('Enter').tap(*K4), seed=21)
L = labs(h)
check('B9 lab 2 opens with 20 subjects dealt at random to 2 groups, as its replica deals them ("20 subjects in 2 groups: A 10, B 10.",'
      ' each group\'s subjects listed at the right, each square in its group\'s colour), with the soft keys %s; a tap on subject 3'
      ' names its group ("Subject 3 is in group %s.") and rings it; Again deals again, and so does Enter; the empty fourth key does'
      ' nothing; SMP_G holds each subject\'s group, and the program returns "SampleLab: the groups of 20 subjects in SMP_G"' % (KEYS2, GROUPN[A1_[2] - 1]),
      err is None and len(L) == 5 and one(L[0], 6, 2) == 'Random assignment' and one(L[0], 6, 23) == '20 subjects in 2 groups: A 10, B 10.'
      and groups_ok(L[0], A1_, 2) and cell_colours(L[0], P20) == sorted((P20[s_ + 1], GC[A1_[s_] - 1]) for s_ in range(20))
      and note(L[1]) == ['Subject 3 is in group %s.' % GROUPN[A1_[2] - 1]] and len(lines_of(L[1], ORNG)) == 4
      and groups_ok(L[2], A2_, 2) and groups_ok(L[3], A3_, 2) and texts(L[4]) == texts(L[3]) and menus(h)[0] == KEYS2
      and under(L[0]) == ['Chance decides who gets which treatment, so the groups', 'differ only by chance, in age, in health and in all else.']
      and G(h, 'SMP_G') == [float(g) for g in A3_] and res == 'SampleLab: the groups of 20 subjects in SMP_G',
      (len(L), groups_shown(L[0]), groups_want(A1_, 2), note(L[1]), res))

# ---- B10 lab 2's Size form: refusals, Cancel, 31 in 4 groups, 200 in 4
REF2 = ['The number of subjects is a whole number from 2 to 200, so nothing was changed.'] * 3 + \
       ['The number of groups is a whole number from 2 to 4, so nothing was changed.'] * 3 + \
       ['Every group needs at least one subject, so there are at most as many groups as subjects: nothing was changed.']


def b10(h):
    h.choose(2)
    for a, b in ((1, 2), (201, 2), (2.5, 2), (20, 1), (20, 5), (20, 2.5), (3, 4)):
        h.tap(*K2).answer({'zaN': float(a), 'zaK': float(b)})
    h.tap(*K2).answer(CANCEL).tap(*K2).answer({'zaN': 31., 'zaK': 4.}).tap(*K2).answer({'zaN': 200., 'zaK': 4.})


h, res, err = run(b10, seed=22)
L = labs(h); rng = random.Random(22); rep_assign(rng, 20, 2); A31 = rep_assign(rng, 31, 4); A200 = rep_assign(rng, 200, 4)
check('B10 lab 2\'s Size asks "Subjects and groups" (Subjects:, Groups:, with their ranges); 1, 201 or 2.5 subjects, 1, 5 or 2.5 groups,'
      ' and more groups than subjects are each refused with a sentence and change nothing, nor does Cancel; 31 subjects in 4 groups'
      ' deals "A 8, B 8, C 8, D 7" as the replica does, and 200 in 4 lists the first of each group\'s 50 and ends with "..."',
      err is None and len(h.inputs) == 10 and h.inputs[0].title == 'Subjects and groups' and h.inputs[0].labels == ['Subjects:', 'Groups:']
      and h.inputs[0].helps == ['A whole number from 2 to 200', 'The treatments: a whole number from 2 to 4'] and boxes(h) == REF2
      and all(texts(p) == texts(L[0]) for p in L[1:9]) and one(L[9], 6, 23) == '31 subjects in 4 groups: A 8, B 8, C 8, D 7.' and groups_ok(L[9], A31, 4)
      and one(L[10], 6, 23) == '200 subjects in 4 groups: A 50, B 50, C 50, D 50.' and groups_ok(L[10], A200, 4)
      and all(v_.endswith(' ...') for v_ in groups_shown(L[10]).values()),
      (boxes(h), [one(p, 6, 23) for p in L], groups_shown(L[10])))

# ---- B11 the Rossi experiment: the men, View, x100, the re-runs, a tap, Own
P432, GP432 = cells(432, 0)
rng = random.Random(23); rep_assign(rng, 20, 2); AR = rep_assign(rng, 432, 2)
DA, DP = rep_rerun(rng, age, prio, 100)
RS = [sum(a for a, f in zip(age, fin) if f == 1) / 216, sum(a for a, f in zip(age, fin) if f == 0) / 216,
      sum(a for a, f in zip(prio, fin) if f == 1) / 216, sum(a for a, f in zip(prio, fin) if f == 0) / 216]
NOW = [sum(a for a, g in zip(age, AR) if g == 1) / 216, sum(a for a, g in zip(age, AR) if g == 2) / 216,
       sum(a for a, g in zip(prio, AR) if g == 1) / 216, sum(a for a, g in zip(prio, AR) if g == 2) / 216]
D_REAL = RS[0] - RS[1]
m_ = 100
man = lambda m: 'Man %d, age %d, %s: aid here %s, in the study %s.' % (m, age[m - 1], pl(prio[m - 1], 'prior'), 'yes' if AR[m - 1] == 1 else 'no', 'yes' if fin[m - 1] == 1 else 'no')
h, res, err = run(lambda h: h.choose(2).tap(*K3).tap(*K4).tap(*K3).tap(*K4).tap(P432[m_][0] + 2, P432[m_][1] + 2).tap(*K2), seed=23)
L = labs(h)
men = [(162, 38, 'Means'), (230, 38, 'Aid'), (272, 38, 'No aid'), (162, 54, 'This draw:'), (168, 66, 'age'), (226, 66, fx(NOW[0], 2)),
       (274, 66, fx(NOW[1], 2)), (168, 78, 'priors'), (226, 78, fx(NOW[2], 2)), (274, 78, fx(NOW[3], 2)), (162, 96, 'The real study:'),
       (168, 108, 'age'), (226, 108, '24.97'), (274, 108, '24.22'), (168, 120, 'priors'), (226, 120, '2.98'), (274, 120, '2.99'),
       (162, 138, 'priors = prior convictions'), (162, 154, 'Rossi, Berk and Lenihan'), (162, 166, '(1980), via Allison (1995)')]
panel = lambda pg: sorted((int(t.x), int(t.y), t.text) for t in pg.texts if t.x >= 162 and 30 <= t.y < 182)
k_lo = sum(1 for d_ in DA if d_ <= -abs(D_REAL)); k_hi = sum(1 for d_ in DA if d_ >= abs(D_REAL))
reruns = [(162, 38, '100 re-runs: the'), (162, 50, 'difference in mean age,'), (162, 62, 'aid minus no aid:'), (162, 78, 'from %s to %s' % (fx(min(DA), 2), fx(max(DA), 2))),
          (162, 94, 'The real study: 0.75'), (162, 110, MINUS + '0.75 or below: %d' % k_lo), (162, 122, '0.75 or above: %d' % k_hi),
          (162, 138, 'Prior convictions:'), (162, 150, 'from %s to %s' % (fx(min(DP), 2), fx(max(DP), 2))), (162, 162, 'real study: 0.00')]
sd_a = math.sqrt(np.var(age, ddof=1) * 432 / (216 * 216)); p_th = 2 * stats.norm.sf(abs(D_REAL) / sd_a)
check('B11 Rossi shows the 432 men dealt at random, 216 to aid, as the replica deals them: "432 men just out of prison: 216 to get aid,'
      ' 216 not.", this draw\'s mean age and prior convictions beside the real study\'s (24.97 and 24.22; 2.98 and 2.99), with the soft'
      ' keys %s; View before any re-run says "Press %s100 first, to re-run the assignment."; %s100 re-runs the assignment 100 times'
      ' (the replica\'s differences) and shows them: the real difference in mean age, 0.75, and both tails, %d re-runs at -0.75 or'
      ' below and %d at 0.75 or above; the prior convictions\' difference, -0.0046, shows as 0.00, as the Prime rounds it; the page'
      ' says the real difference is one that chance alone makes, which the theory bears out (a difference as far from 0 has a'
      ' chance of %.2f); View goes back to the men; a tap on man %d reads him ("%s"); Own goes back to the 20 subjects'
      % (KEYS2R, TIMES, TIMES, k_lo, k_hi, p_th, m_, man(m_)),
      err is None and len(L) == 7 and one(L[1], 6, 2) == 'Random assignment: Rossi' and one(L[1], 6, 23) == '432 men just out of prison: 216 to get aid, 216 not.'
      and panel(L[1]) == sorted(men) and menus(h)[1] == KEYS2R and note(L[2]) == ['Press %s100 first, to re-run the assignment.' % TIMES]
      and [x for x in panel(L[3]) if x[1] < 170] == sorted(reruns)
      and under(L[3]) == ["The real study's difference is one that chance alone makes,", 'so its two groups were as alike as random assignment makes them.']
      and p_th > 0.05 and panel(L[4]) == sorted(men) and note(L[5]) == [man(m_)] and one(L[6], 6, 2) == 'Random assignment'
      and one(L[6], 6, 23) == '20 subjects in 2 groups: A 10, B 10.',
      ([x for x in panel(L[3]) if x not in reruns][:4], [x for x in reruns if x not in panel(L[3])][:4], note(L[2]), note(L[5]), panel(L[1])[:3]))

# ---- B12 the re-runs stop at 1,000, and the sentence shows
h, res, err = run(lambda h: h.choose(2).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3), seed=24)
L = labs(h)
check('B12 the re-runs stop at 1,000: an eleventh %s100 adds none, and the page shows "1,000 re-runs is the most." (a note of the limit'
      ' or of a tap goes before the note of the dots\' scale, which would have taken its place)' % TIMES,
      err is None and one(L[-2], 162, 38) == '1,000 re-runs: the' and one(L[-1], 162, 38) == '1,000 re-runs: the'
      and note(L[-1]) == ['1,000 re-runs is the most.'] and len(G(h, 'smpRD')) == 1000,
      ([one(p, 162, 38) for p in L], note(L[-1])))

# ---- B13 the lab starts afresh when it opens
h, res, err = run(lambda h: h.choose(2).tap(*K3).tap(*K3).tap(*K3).tap(*K6).choose(2).tap(*K4).tap(*K3), seed=25)
L = labs(h)
check('B13 the re-runs belong to one visit: after 200 re-runs, Back and lab 2 again open on the men (Rossi stays chosen), View says'
      ' "Press %s100 first, to re-run the assignment.", and %s100 shows 100 re-runs, not 300' % (TIMES, TIMES),
      err is None and one(L[3], 162, 38) == '200 re-runs: the' and one(L[4], 6, 2) == 'Random assignment: Rossi' and one(L[4], 162, 38) == 'Means'
      and note(L[5]) == ['Press %s100 first, to re-run the assignment.' % TIMES] and one(L[6], 162, 38) == '100 re-runs: the',
      ([one(p, 162, 38) for p in L], [note(p) for p in L]))

# ---- B14 lab 3 opens: a simple random sample of 20 homes
HD = list(G(H0, 'smpHD'))
home_xy = lambda hh: (16 + 7 * ((hh - 1) % 20), 38 + 7 * ((hh - 1) // 20))
fearc = lambda f: BL[min(5, int(f / 2) + 1) - 1]


def signed(d):
    t_ = fx(d, 2)
    return ('+' + t_) if dround(d, 2) > 0 else t_


def town_panel(pg, m, Sx):
    mean = sum(v[hh - 1] for hh in Sx) / len(Sx)
    want = [(162, 36, WAYS[m - 1]), (162, 58, "This sample's mean:"), (162, 70, fx(mean, 2)), (162, 86, "The town's mean:"),
            (162, 98, fx(TOWN_MEAN, 2)), (162, 114, 'Off by ' + signed(mean - TOWN_MEAN))]
    if len(Sx) < 20 and m == 6: want.append((162, 126, 'Only %d answered.' % len(Sx)))
    if m == 5: want.append((162, 126, "Downtown's mean: " + fx(sum(v[:100]) / 100, 2)))
    got = sorted((int(t.x), int(t.y), t.text) for t in pg.texts if t.x == 162 and t.y < 140)
    return got == sorted(want) and under(pg) == HD[2 * m - 2:2 * m] \
        and fills(pg, RED) == sorted((home_xy(hh)[0] + 1, home_xy(hh)[1] + 1) for hh in Sx)


rng = random.Random(31); T0_ = rep_town(rng, 1, 20, v)
h, res, err = run(lambda h: h.choose(3), seed=31)
pg = labs(h)[0]
homes = sorted((home_xy(hh), fearc(v[hh - 1])) for hh in range(1, 401))
got_h = sorted(((int(s_.args[0]), int(s_.args[1])), s_.args[5]) for s_ in pg.shapes if s_.cmd == 'RECT_P' and len(s_.args) >= 6 and s_.args[5] in BL
               and int(s_.args[0]) < 160)
check('B14 lab 3 opens on the town, 400 homes in 20 streets of 20, each shaded by its fear of crime ("fear: darker = more afraid", with'
      ' the key 0, 2, 4, 6, 8), the parts D, R, W and H down the left, and a simple random sample of 20 homes, its replica\'s, marked'
      ' red: the sample\'s mean %s, the town\'s mean %s and how far off the sample is, the way\'s own two lines under the page, and the'
      ' soft keys %s' % (fx(sum(v[hh - 1] for hh in T0_) / 20, 2), fx(TOWN_MEAN, 2), KEYS3),
      err is None and one(pg, 6, 2) == 'Six ways to sample a town' and one(pg, 6, 23) == 'Fear of crime, 0 to 10, in 400 homes.  n = 20.'
      and town_panel(pg, 1, T0_) and got_h == homes and [one(pg, 4, y) for y in (50, 85, 120, 155)] == ['D', 'R', 'W', 'H']
      and [one(pg, 165 + 20 * i, 157) for i in range(5)] == ['0', '2', '4', '6', '8'] and one(pg, 162, 169) == 'fear: darker = more afraid'
      and menus(h)[0] == KEYS3, ([x for x in sorted((int(t.x), int(t.y), t.text) for t in pg.texts if t.x == 162)], under(pg), got_h[:2], homes[:2]))

# ---- B15 the six ways, from the Method menu; Esc at the menu
rng = random.Random(32); rep_town(rng, 1, 20, v)
TW = {m: rep_town(rng, m, 20, v) for m in (2, 3, 4, 5, 6)}
h, res, err = run(lambda h: h.choose(3).tap(*K2).choose(2).tap(*K2).choose(3).tap(*K2).choose(4).tap(*K2).choose(5).tap(*K2).choose(6).tap(*K2).choose(0), seed=32)
L = labs(h)
mc = [c for c in h.chooses if c.title == 'How to sample the town']
check('B15 Method lists the six ways (%s); each one chosen draws its sample as the replica does, names the way, gives the sample\'s mean'
      ' and how far off it is, and puts the way\'s two lines under the page (convenience adds "Downtown\'s mean: %s"); Esc at the menu'
      ' changes nothing' % (', '.join(WAYS_MENU), fx(sum(v[:100]) / 100, 2)),
      err is None and len(mc) == 6 and mc[0].items == WAYS_MENU and all(town_panel(L[i], m, TW[m]) for i, m in zip(range(1, 6), (2, 3, 4, 5, 6)))
      and texts(L[6]) == texts(L[5]),
      [(m, town_panel(L[i], m, TW[m]), [t.text for t in L[i].texts if t.x == 162][:7]) for i, m in zip(range(1, 6), (2, 3, 4, 5, 6))])

# ---- B16 n, from its menu; Esc at the menu; a new n empties the means
rng = random.Random(33); rep_town(rng, 1, 20, v); T80 = rep_town(rng, 1, 80, v)
h, res, err = run(lambda h: h.choose(3).tap(*K4).choose(0).tap(*K4).choose(3), seed=33)
L = labs(h)
nc = [c for c in h.chooses if c.title == 'How many homes in a sample']
check('B16 n lists 20, 40, 80 and 100 homes (each a multiple of 4 and of 20 that divides 400, so every way can take it); Esc there'
      ' changes nothing; 80 draws a sample of 80 by the way chosen, its replica\'s',
      err is None and len(nc) == 2 and nc[0].items == ['20 homes', '40 homes', '80 homes', '100 homes'] and texts(L[1]) == texts(L[0])
      and one(L[2], 6, 23) == 'Fear of crime, 0 to 10, in 400 homes.  n = 80.' and town_panel(L[2], 1, T80), (one(L[2], 6, 23),))

# ---- B17 x100 and the means, a tap on a row, Draw, a tap on a home
rng = random.Random(34); rep_town(rng, 1, 20, v)
MS = [sum(v[hh - 1] for hh in rep_town(rng, 1, 20, v)) / 20 for _ in range(100)]
TD = rep_town(rng, 1, 20, v)
h_in, h_out = TD[0], min(set(range(1, 401)) - set(TD))
sd_ms = float(np.std(MS, ddof=1))
hnote = lambda hh, ins: 'Street %d, home %d (%s): fear %d%s' % ((hh - 1) // 20 + 1, (hh - 1) % 20 + 1, PARTN[(hh - 1) // 100], v[hh - 1], '; in the sample.' if ins else '.')
h, res, err = run(lambda h: h.choose(3).tap(*K3).tap(100, 55).tap(100, 75).tap(*K1).tap(home_xy(h_in)[0] + 2, home_xy(h_in)[1] + 2)
                  .tap(home_xy(h_out)[0] + 2, home_xy(h_out)[1] + 2), seed=34)
L = labs(h)
mv = L[1]
rows = [(2, 54 + 19 * i, WAYS[i]) for i in range(6)] + [(260, 36, 'off by'), (294, 36, 'SD'), (260, 56, signed(np.mean(MS) - TOWN_MEAN)), (294, 56, fx(sd_ms, 2))]
gotrows = sorted((int(t.x), int(t.y), t.text) for t in mv.texts if (t.x in (2, 260, 294)) and t.y < 160)
check('B17 %s100 draws 100 samples by the way chosen (its replica\'s) and shows the means of each way in a row of its own: simple random'
      ' off by %s, SD %s, the other rows empty yet; "Each row: the means of one way\'s samples.  The red line is the town\'s mean.  Off'
      ' by: where they center (bias).  SD: their spread."; a tap on the first row reads it ("Simple random: 100 means, from %s to %s."),'
      ' and on the second "Systematic: no samples yet (choose it, then %s100)."; Draw goes back to the town with a new sample, and a'
      ' tap on a home reads it ("%s", "%s")' % (TIMES, signed(np.mean(MS) - TOWN_MEAN), fx(sd_ms, 2), fx(min(MS), 2), fx(max(MS), 2), TIMES,
                                               hnote(h_in, True), hnote(h_out, False)),
      err is None and len(L) == 7 and gotrows == sorted(rows)
      and under(mv) == ["Each row: the means of one way's samples.  The red line is the", "town's mean.  Off by: where they center (bias).  SD: their spread."]
      and note(L[2]) == ['Simple random: 100 means, from %s to %s.' % (fx(min(MS), 2), fx(max(MS), 2))]
      and note(L[3]) == ['Systematic: no samples yet (choose it, then %s100).' % TIMES] and town_panel(L[4], 1, TD)
      and note(L[5]) == [hnote(h_in, True)] and note(L[6]) == [hnote(h_out, False)] and len(lines_of(L[5], ORNG)) == 4,
      ([x for x in gotrows if x not in rows], [x for x in rows if x not in gotrows], [note(p) for p in L]))

# ---- B18 the means stop at 1,000 a way; a new n and a new visit start them afresh
h, res, err = run(lambda h: h.choose(3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3).tap(*K3)
                  .tap(100, 55).tap(*K4).choose(2).tap(*K3).tap(100, 55).tap(*K6).choose(3).tap(*K3).tap(100, 55), seed=35)
L = labs(h)
nts = [note(p) for p in L]
check('B18 the means stop at 1,000 for one way: an eleventh %s100 adds none and the page says "1,000 samples of one way is the most.";'
      ' a new n empties the means, which belong to the n they were drawn with (100 again after %s100); and so does leaving the lab, so'
      ' that with a seed the same keys do not count the same samples twice (100 again)' % (TIMES, TIMES),
      err is None and nts[11] == ['1,000 samples of one way is the most.'] and nts[12][0].startswith('Simple random: 1,000 means, from')
      and one(L[13], 6, 23) == 'Fear of crime, 0 to 10, in 400 homes.  n = 40.' and nts[15][0].startswith('Simple random: 100 means, from')
      and nts[18][0].startswith('Simple random: 100 means, from'),
      [(i, x) for i, x in enumerate(nts) if x])

# ---- B19 lab 4 opens: 50 values from Normal(100, 15); a tap on a bar; New; Enter
def hist_of(m, a, b, data, app=None):
    """the program's own window and bars for these data (A17 holds smpHist to the model and to every value)"""
    hq = fresh(app=app); set_model(hq, m, a, b, len(data)); S(hq, 'smpX', [float(x) for x in data]); hq.execute('smpHist()')
    return G(hq, 'smpDLo'), G(hq, 'smpDW'), int(G(hq, 'smpDB')), [int(c) for c in G(hq, 'smpDC')], list(G(hq, 'smpDE'))


def tw(s_):
    """smpTW written again: the program's estimate of a text's width in font 1"""
    return sum(6 if c in '0123456789' else 3 if c in '.,: ()' else 5 if c == MINUS else 5.5 for c in s_)


def fit(p_, x, w=80):
    """smpFit written again: smpGs's number, or smpG's when that is too wide for the column"""
    t_ = p_ + gsref(x)
    return t_ if tw(t_) <= w else p_ + gref(x)


def endref(p_, x, d_):
    """smpEnd written again: six significant digits, rounded toward the inside of the data, as the Prime rounds"""
    if x == 0: return p_ + '0'
    if abs(x) < 1e-6: return p_ + gref(x)
    dd = max(0, min(10, 5 - math.floor(math.log10(abs(x)) + 1e-9)))
    r_ = float(dround(x, dd))
    if d_ < 0 and r_ > x: r_ = float(dround(r_ - 10 ** -dd, dd))
    if d_ > 0 and r_ < x: r_ = float(dround(r_ + 10 ** -dd, dd))
    t_ = fx(r_, dd)
    if '.' in t_: t_ = t_.rstrip('0').rstrip('.')
    return p_ + t_ if tw(p_ + t_) <= 76 else p_ + gref(x)


def panel4(pg, data, mu, sg, n):
    m_ = sum(data) / n
    s_ = 's: none, n = 1' if n == 1 else 's = ' + gref((sum((x - m_) ** 2 for x in data) / (n - 1)) ** 0.5)
    want = [(236, 38, 'This sample'), (236, 50, 'n = %s' % I(n)), (236, 62, XB + ' = ' + gref(m_)), (236, 74, s_),
            (236, 86, endref('min ', min(data), 1)), (236, 98, endref('max ', max(data), -1)), (236, 118, 'The model'),
            (236, 130, fit(MU + ' = ', mu)), (236, 142, fit(SG + ' = ', sg))]
    got = sorted((int(t.x), int(t.y), t.text) for t in pg.texts if t.x == 236)
    return got == sorted(want), [x for x in got if x not in want], [x for x in want if x not in got]


def barnote(lo, w, k, dc, de):
    a_ = lo + (k - 1) * w
    head = ('Value ' + tref(a_ + 0.5)) if (w == 1 and (a_ + 0.5) == int(a_ + 0.5)) else ('From %s to %s' % (tref(a_), tref(a_ + w)))
    return '%s: %s; the model gives %s.' % (head, pl(dc[k - 1], 'value'), fx(de[k - 1], 1))


UNDER4 = ['Bars: this sample.  Red: what the model gives on average.', 'New: other numbers, so %s and s move around %s and %s.' % (XB, MU, SG)]
rng = random.Random(41)
X1 = rep_gen(rng, 1, 100., 15., 50); X2 = rep_gen(rng, 1, 100., 15., 50); X3 = rep_gen(rng, 1, 100., 15., 50)
lo1, w1, B1_, dc1, de1 = hist_of(1, 100., 15., X1)
kb = max(range(1, B1_ + 1), key=lambda k: dc1[k - 1])
xb = 34 + int((kb - 0.5) * 196 / B1_)
h, res, err = run(lambda h: h.choose(4).tap(xb, 150).tap(*K1).press('Enter'), seed=41)
L = labs(h)
ok1 = panel4(L[0], X1, 100, 15, 50)
check('B19 lab 4 opens with 50 values from Normal(100, 15), its replica\'s: "Normal: %s = 100, %s = 15.  n = 50.", this sample\'s x-bar,'
      ' s, min and max beside the model\'s %s and %s, the two lines under the page, and the soft keys %s; a tap on the tallest bar reads'
      ' it ("%s"); New draws 50 more and so does Enter; SMP_X holds the last 50, and the program returns "SampleLab: 50 values in SMP_X"'
      % (MU, SG, MU, SG, KEYS4, barnote(lo1, w1, kb, dc1, de1)),
      err is None and len(L) == 4 and one(L[0], 6, 2) == 'Synthetic data: Normal' and one(L[0], 6, 23) == 'Normal: %s = 100, %s = 15.  n = 50.' % (MU, SG)
      and ok1[0] and under(L[0]) == UNDER4 and menus(h)[0] == KEYS4 and note(L[1]) == [barnote(lo1, w1, kb, dc1, de1)]
      and panel4(L[2], X2, 100, 15, 50)[0] and panel4(L[3], X3, 100, 15, 50)[0] and G(h, 'SMP_X') == [float(x) for x in X3]
      and res == 'SampleLab: 50 values in SMP_X', (ok1[1:], note(L[1]), barnote(lo1, w1, kb, dc1, de1), res))

# ---- B20 the models' forms: each refusal, Cancel, Esc at the menu, and a change to each
REF4 = [((1, {'paA': 10001., 'paB': 15.}), 'The mean is from -10,000 to 10,000'), ((1, {'paA': 100., 'paB': 0.}), 'The SD is from 0.001 to 1,000'),
        ((1, {'paA': 100., 'paB': 1001.}), 'The SD is from 0.001 to 1,000'),
        ((1, {'paA': 10000., 'paB': 0.001}), "The SD must be at least a millionth of the mean's size, or 12 digits cannot draw it"),
        ((2, {'paA': -10001., 'paB': 0.}), 'a and b are from -10,000 to 10,000'), ((2, {'paA': 0., 'paB': 10001.}), 'a and b are from -10,000 to 10,000'),
        ((2, {'paA': 5., 'paB': 5.}), 'b must be above a by 0.001 or more'),
        ((2, {'paA': 9999.995, 'paB': 10000.}), 'b - a must be at least a millionth of their size, or 12 digits cannot draw it'),
        ((3, {'paA': 0.}), 'The mean is from 0.001 to 1,000'), ((3, {'paA': 1001.}), 'The mean is from 0.001 to 1,000'),
        ((4, {'paA': 0., 'paB': 0.5}), 'The trials are a whole number from 1 to 1,000'), ((4, {'paA': 1001., 'paB': 0.5}), 'The trials are a whole number from 1 to 1,000'),
        ((4, {'paA': 2.5, 'paB': 0.5}), 'The trials are a whole number from 1 to 1,000'), ((4, {'paA': 10., 'paB': -0.1}), 'p is a chance, from 0 to 1'),
        ((4, {'paA': 10., 'paB': 1.1}), 'p is a chance, from 0 to 1'), ((5, {'paA': 0.}), LAM + ' is above 0 and at most 1,000'),
        ((5, {'paA': 1001.}), LAM + ' is above 0 and at most 1,000')]


def b20(h):
    h.choose(4)
    for (m, ans), _ in REF4: h.tap(*K2).choose(m).answer(ans)
    for m in (1, 2, 3, 4, 5): h.tap(*K2).choose(m).answer(CANCEL)
    h.tap(*K2).choose(0)


h, res, err = run(b20, seed=42)
L = labs(h)
FORMS = {'Normal model': ([MU + ':', SG + ':'], ['The mean, from -10,000 to 10,000', 'The SD: from 0.001 to 1,000']),
         'Uniform model': (['From a:', 'To b:'], ['The lowest value, from -10,000 to 10,000', 'The highest value, above a, up to 10,000']),
         'Exponential model': (['Mean:'], ['The mean (also the SD): from 0.001 to 1,000']),
         'Binomial model': (['Trials:', 'p:'], ['Trials: a whole number from 1 to 1,000', 'The chance of a success: from 0 to 1']),
         'Poisson model': ([LAM + ':'], ['The mean count: above 0, at most 1,000'])}
seen = {i.title: (i.labels, i.helps) for i in h.inputs}
check('B20 Model lists the six models; each model\'s form asks for its numbers with their ranges (%s); every number out of range is refused'
      ' with a sentence that says the range and "so the model was not changed." (%d refusals, each of them below), Cancel on each form'
      ' and Esc at the menu change nothing: the page stays Normal(100, 15) with the same 50 values throughout' % ('; '.join(FORMS), len(REF4)),
      err is None and [c.title for c in h.chooses if c.title != 'SampleLab'] == ['Choose a model'] * (len(REF4) + 6)
      and h.chooses[1].items == ['Normal', 'Uniform', 'Exponential', 'Binomial', 'Poisson', 'Your table in C1 and C2']
      and seen == FORMS and boxes(h) == [r + ', so the model was not changed.' for _, r in REF4] and all(texts(p) == texts(L[0]) for p in L[1:]),
      ([b for b in boxes(h) if b not in [r + ', so the model was not changed.' for _, r in REF4]], [x for x in seen if seen[x] != FORMS.get(x)], len(L)))

# ---- B21 a change to each model: its data, its line, its numbers
CH = [(1, {'paA': 50., 'paB': 5.}, 'Normal: %s = 50, %s = 5' % (MU, SG), 50., 5.),
      (2, {'paA': -3., 'paB': 7.5}, 'Uniform from %s3 to 7.5' % MINUS, 2.25, 10.5 / math.sqrt(12)),
      (3, {'paA': 10.}, 'Exponential, mean 10', 10., 10.),
      (4, {'paA': 10., 'paB': 0.3}, 'Binomial: 10 trials, p = 0.3', 3., math.sqrt(2.1)),
      (5, {'paA': 4.}, 'Poisson: %s = 4' % LAM, 4., 2.)]


def b21(h):
    h.choose(4)
    for m, ans, _, _, _ in CH: h.tap(*K2).choose(m).answer(ans)
    h.tap(*K2).choose(6)


h, res, err = run(b21, seed=43, app={'C1': TAB_V, 'C2': TAB_W})
L = labs(h)
rng = random.Random(43); rep_gen(rng, 1, 100., 15., 50)
bad = []
for i, (m, ans, line, mu, sg) in enumerate(CH):
    hq = fresh(); set_model(hq, m, ans['paA'], ans.get('paB', 0.), 50)
    xs = rep_gen(rng, m, ans['paA'], ans.get('paB', 0.), 50, G(hq, 'smpCV'), G(hq, 'smpCF'))
    if not (one(L[i + 1], 6, 2) == 'Synthetic data: ' + MODELN[m - 1] and one(L[i + 1], 6, 23) == line + '.  n = 50.' and panel4(L[i + 1], xs, mu, sg, 50)[0]):
        bad.append((m, one(L[i + 1], 6, 23), panel4(L[i + 1], xs, mu, sg, 50)[1:]))
hq = fresh(app={'C1': TAB_V, 'C2': TAB_W}); set_model(hq, 6, 0, 0, 50)
xs = rep_gen(rng, 6, 0, 0, 50, G(hq, 'smpCV'), G(hq, 'smpCF'))
if not (one(L[6], 6, 2) == 'Synthetic data: Your table' and one(L[6], 6, 23) == 'Your table: 6 values in C1.  n = 50.' and panel4(L[6], xs, 3.5, math.sqrt(35 / 12), 50)[0]):
    bad.append((6, one(L[6], 6, 23), panel4(L[6], xs, 3.5, math.sqrt(35 / 12), 50)[1:]))
check('B21 a change to each model draws its 50 values as the replica does and shows its line (%s; "Your table: 6 values in C1" for'
      ' a die in C1 and C2) and its own mean and SD beside the sample\'s' % '; '.join(c[2] for c in CH), err is None and len(L) == 7 and not bad, bad)

# ---- B22 your table: every refusal of C1 and C2
TABS = [({}, "Put the values in C1 and their weights in C2 (the Statistics 2Var app's first two columns) first, so the model was not changed."),
        ({'C1': TAB_V, 'C2': TAB_W[:5]}, 'C1 and C2 must hold the same number of entries, from 1 to 1,000: C1 has 6 and C2 5, so the model was not changed.'),
        ({'C1': [], 'C2': []}, 'C1 and C2 must hold the same number of entries, from 1 to 1,000: C1 has 0 and C2 0, so the model was not changed.'),
        ({'C1': list(range(1001)), 'C2': [1.] * 1001}, 'C1 and C2 must hold the same number of entries, from 1 to 1,000: C1 has 1,001 and C2 1,001, so the model was not changed.'),
        ({'C1': [1., 1e9], 'C2': [1., 1.]}, 'A value in C1 is 1,000,000,000 or more in size, which is too large to draw here, so the model was not changed.'),
        ({'C1': [1., 2.], 'C2': [1., -1.]}, 'The weights in C2 must be 0 or more, below 1E50, and not all 0, so the model was not changed.'),
        ({'C1': [1., 2.], 'C2': [0., 0.]}, 'The weights in C2 must be 0 or more, below 1E50, and not all 0, so the model was not changed.'),
        ({'C1': [1., 2.], 'C2': [1., 1e50]}, 'The weights in C2 must be 0 or more, below 1E50, and not all 0, so the model was not changed.')]
bad = []
for app_, msg in TABS:
    h, res, err = run(lambda h: h.choose(4).tap(*K2).choose(6), seed=44, app=app_)
    L = labs(h)
    if err is not None or boxes(h) != [msg] or len(L) != 2 or texts(L[1]) != texts(L[0]): bad.append((app_ and {k: len(x) for k, x in app_.items()}, err, boxes(h)))
h, res, err = run(lambda h: h.choose(4).tap(*K2).choose(6), seed=45, app={'C1': [7.], 'C2': [2.]})
L = labs(h)
check('B22 your table is read from C1 and C2 and checked before anything changes: no lists, lists of different sizes, none, more than'
      ' 1,000, a value of 1E9, a weight below 0, weights all 0, or a weight of 1E50 are each refused with a sentence that says why, and'
      ' the model stays as it was; one value in C1 gives "Your table: 1 value in C1" and 50 sevens (a string in C1 cannot be typed in'
      ' the PC harness, whose lists hold numbers, so that sentence waits for the calculator)',
      not bad and err is None and one(L[1], 6, 23) == 'Your table: 1 value in C1.  n = 50.' and G(h, 'smpX') == [7.] * 50, bad)

# ---- B23 n: its form, refusals, Cancel, one value, 2,000 values
h, res, err = run(lambda h: h.choose(4).tap(*K3).answer({'n4V': 0.}).tap(*K3).answer({'n4V': 2001.}).tap(*K3).answer({'n4V': 1.5})
                  .tap(*K3).answer(CANCEL).tap(*K3).answer({'n4V': 1.}).tap(*K3).answer({'n4V': 2000.}), seed=46)
L = labs(h)
rng = random.Random(46); rep_gen(rng, 1, 100., 15., 50); X1_ = rep_gen(rng, 1, 100., 15., 1); X2k = rep_gen(rng, 1, 100., 15., 2000)
check('B23 n asks "How many values" ("n:", "A whole number from 1 to 2,000"); 0, 2,001 and 1.5 are refused with "n is a whole number'
      ' from 1 to 2,000, so nothing was changed.", and Cancel changes nothing; n = 1 draws one value, whose page says "s: none, n = 1"'
      ' (one value has no SD), and n = 2,000 draws 2,000, the replica\'s; the program returns "SampleLab: 2,000 values in SMP_X"',
      err is None and h.inputs[0].title == 'How many values' and h.inputs[0].labels == ['n:'] and h.inputs[0].helps == ['A whole number from 1 to 2,000']
      and boxes(h) == ['n is a whole number from 1 to 2,000, so nothing was changed.'] * 3 and all(texts(p) == texts(L[0]) for p in L[1:5])
      and one(L[5], 6, 23) == 'Normal: %s = 100, %s = 15.  n = 1.' % (MU, SG) and panel4(L[5], X1_, 100, 15, 1)[0]
      and panel4(L[6], X2k, 100, 15, 2000)[0] and res == 'SampleLab: 2,000 values in SMP_X',
      (boxes(h), panel4(L[5], X1_, 100, 15, 1)[1:], res))

# ---- B24 Store: into an empty list, over a list that holds data (Keep, Esc, Replace), one value ("it"), Esc at the menu
h, res, err = run(lambda h: h.choose(4).tap(*K4).choose(1).choose(2).tap(*K4).choose(1).choose(0).tap(*K4).choose(1).choose(1)
                  .tap(*K4).choose(2).choose(2).tap(*K4).choose(5).tap(*K4).choose(0), seed=47, app={'D1': [1., 2., 3.], 'D2': [5.]})
L = labs(h)
rng = random.Random(47); X47 = [float(x) for x in rep_gen(rng, 1, 100., 15., 50)]
sm = [c for c in h.chooses if c.title != 'SampleLab']
check('B24 Store lists D1 to D9 (nine items: the ninth scrolls into sight on the calculator); a list that holds data is replaced only'
      ' when the student says so: "D1 holds 3 values" offers "Replace them" and "Keep them", and Keep or Esc there leaves it ("D1 was'
      ' kept as it was."), Replace stores the 50 values ("Stored in D1: 50 values, for the Statistics 1Var app and the rest."); "D2'
      ' holds 1 value" offers "Replace it" and "Keep it"; an empty D5 takes the values at once; Esc at the menu stores nothing',
      err is None and [c.title for c in sm] == ['Store the data in', 'D1 holds 3 values', 'Store the data in', 'D1 holds 3 values', 'Store the data in',
                                                 'D1 holds 3 values', 'Store the data in', 'D2 holds 1 value', 'Store the data in', 'Store the data in']
      and sm[0].items == ['D%d' % k for k in range(1, 10)] and sm[1].items == ['Replace them', 'Keep them'] and sm[7].items == ['Replace it', 'Keep it']
      and [note(p) for p in L[1:]] == [['D1 was kept as it was.'], ['D1 was kept as it was.'], ['Stored in D1: 50 values, for the Statistics 1Var app and the rest.'],
                                        ['D2 was kept as it was.'], ['Stored in D5: 50 values, for the Statistics 1Var app and the rest.'], []]
      and G(h, 'D1') == X47 and G(h, 'D2') == [5.] and G(h, 'D5') == X47 and not any(k_.upper() in ('D3', 'D4', 'D6', 'D7', 'D8', 'D9') for k_ in h.globals_),
      ([c.title for c in sm], [note(p) for p in L]))

# ---- B25 the seed: its form, refusals, Cancel, a seed, the same samples, seed 0
SEEDMSG = 'Seed 7: every lab now starts from the same random numbers when it opens, so the same keys give the same samples.'
h, res, err = run(lambda h: h.choose(5).answer({'sfV': -1.}).choose(5).answer({'sfV': 10000.}).choose(5).answer({'sfV': 1.5}).choose(5).answer(CANCEL)
                  .choose(5).answer({'sfV': 7.}).choose(1).tap(*K6).choose(1).tap(*K6).choose(5).answer({'sfV': 0.}).choose(1), seed=51)
L = labs(h)
S7 = rep_pick(random.Random(7), 100, 10)[0]
sd_txt = lambda pg: [t.text for t in pg.texts if t.y == 5]
check('B25 Seed asks "Seed for the random numbers" ("Seed:", "0 = new numbers each time, or 1 to 9,999"); -1, 10,000 and 1.5 are'
      ' refused with "A seed is 0, or a whole number from 1 to 9,999, so the seed was not changed.", and Cancel changes nothing; seed 7'
      ' says "%s", shows "seed 7" in the title bar, and lab 1 opened twice draws the same sample both times, the one RANDSEED(7)'
      ' gives (%s); seed 0 says "Seed 0: every sample is new, and no two calculators draw the same." and takes "seed 7" away' % (SEEDMSG, S7),
      err is None and h.inputs[0].title == 'Seed for the random numbers' and h.inputs[0].labels == ['Seed:']
      and h.inputs[0].helps == ['0 = new numbers each time, or 1 to 9,999']
      and boxes(h) == ['A seed is 0, or a whole number from 1 to 9,999, so the seed was not changed.'] * 3 + [SEEDMSG, 'Seed 0: every sample is new, and no two calculators draw the same.']
      and len(L) == 3 and sd_txt(L[0]) == ['seed 7'] and sd_txt(L[1]) == ['seed 7'] and numtext(L[0]) == ', '.join(I(x) for x in S7)
      and numtext(L[1]) == numtext(L[0]) and sd_txt(L[2]) == [] and numtext(L[2]) != numtext(L[0]),
      (boxes(h), [sd_txt(p) for p in L], [numtext(p) for p in L]))

# ---- B26 with a seed, the same keys give the same samples, and a lab that opens starts afresh
h, res, err = run(lambda h: h.choose(5).answer({'sfV': 7.}).choose(2).tap(*K3).tap(*K6).choose(2).tap(*K3).tap(*K6).choose(2).tap(*K3)
                  .tap(*K6).choose(3).tap(*K3).tap(*K6).choose(3).tap(*K3), seed=52)
L = labs(h)
rr = [p for p in L if one(p, 162, 38) == '100 re-runs: the']
mv = [p for p in L if one(p, 260, 36) == 'off by']
check('B26 with seed 7, lab 2 opened twice on Rossi with %s100 pressed shows the same 100 re-runs both times, and lab 3 opened twice'
      ' with %s100 the same means, never the same ones counted twice (a lab starts afresh when it opens: kept re-runs and the same'
      ' re-runs drawn again would have made 200 copies of 100)' % (TIMES, TIMES),
      err is None and len(rr) == 2 and texts(rr[0]) == texts(rr[1]) and len(mv) == 2 and texts(mv[0]) == texts(mv[1])
      and len(G(h, 'smpRD')) == 100 and len(G(h, 'smpHMs')[0]) == 100,
      ([one(p, 162, 38) for p in L], len(G(h, 'smpRD'))))

# ---- B27 RANDSEED refused: the note, and a tap's note before it
def b27(h):
    def no_seed(a, site): raise RUN.PPLError('RANDSEED refused (a test of SampleLab\'s IFERR)')
    h._table['RANDSEED'] = no_seed
    h.choose(5).answer({'sfV': 3.}).choose(1).tap(P100[1][0] + 3, P100[1][1] + 3).tap(*K1)


h, res, err = run(b27, seed=53)
L = labs(h)
check('B27 when RANDSEED raises an error (made to, in the harness), the lab still opens and says "RANDSEED did not work here: numbers'
      ' will not repeat." under every page, but for a frame in which a tap has a note of its own',
      err is None and len(L) == 3 and note(L[0]) == ['RANDSEED did not work here: numbers will not repeat.'] and note(L[1])[0].startswith('Unit 1 ')
      and note(L[2]) == ['RANDSEED did not work here: numbers will not repeat.'], ([note(p) for p in L], err))

# ---- B28 the help: eight pages from the menu, each lab's own, a key or a tap for the next, Esc to leave
HELPT = ['What SampleLab does', 'A simple random sample', 'Random assignment', 'The Rossi experiment', 'Six ways to sample a town',
         'Bias and spread', 'Synthetic data', 'Seeds, and how it is made']
hp = lambda h: [p for p in h.pages if p.func == 'smpPgEnd']
htitle = lambda p: one(p, 12, 8)
h, res, err = run(lambda h: h.choose(6).press('Enter').tap(100, 100).press('Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter')
                  .choose(6).press('Enter', 'Esc').choose(1).tap(*K5).press('Enter').tap(*K6).choose(2).tap(*K5).press('Enter', 'Enter')
                  .tap(*K6).choose(3).tap(*K5).press('Esc').tap(*K6).choose(4).tap(*K5).press('Enter'), seed=54)
pp = hp(h)
want_t = ['SampleLab help %d/8: %s' % (k, HELPT[k - 1]) for k in (1, 2, 3, 4, 5, 6, 7, 8, 1, 2, 2, 3, 4, 5, 7)]
check('B28 Help, from the menu, shows the eight pages in order (%s), a key or a tap for the next, each with "k/8, tap or key = next'
      ' page, Esc = back" at its foot, and goes back to the menu after the eighth; Esc leaves at once (page 2); in a lab, Help shows'
      ' that lab\'s own pages and goes back to the lab: lab 1 page 2, lab 2 pages 3 and 4, lab 3 pages 5 and 6 (Esc on page 5 leaves'
      ' them), lab 4 page 7' % '; '.join(HELPT),
      err is None and [htitle(p) for p in pp] == want_t and all(one(p, 12, 220) == '%s/8, tap or key = next page, Esc = back' % t_.split(' ')[2].split('/')[0] for p, t_ in zip(pp, want_t))
      and [c.title for c in h.chooses].count('SampleLab') == 7,
      ([htitle(p) for p in pp], [one(p, 12, 220) for p in pp][:3]))

# ---- B29 every lab: Enter draws again, Esc and Back go back to the menu
rows_ = []
for lab, first in ((1, 'A simple random sample'), (2, 'Random assignment'), (3, 'Six ways to sample a town'), (4, 'Synthetic data: Normal')):
    h, res, err = run(lambda h: h.choose(lab).press('Enter').press('Esc').choose(lab).tap(*K6), seed=60 + lab)
    L = labs(h)
    rows_.append((lab, err is None and len(L) == 3 and all(one(p, 6, 2) == first for p in L) and texts(L[1]) != texts(L[0])
                  and [c.title for c in h.chooses] == ['SampleLab'] * 3, [one(p, 6, 2) for p in L]))
check('B29 in every lab Enter draws again (a new sample, assignment or set of values), Esc goes back to the menu, and so does Back',
      all(r_[1] for r_ in rows_), rows_)

# ---- B30 what the program returns, in the Program Catalog's box of five lines of about 26 characters
def box_lines(name, res_, width=26):
    out, cur = [], ''
    for w_ in ('%s "%s"' % (name, res_)).split(' '):
        if cur and len(cur) + 1 + len(w_) > width: out.append(cur); cur = w_
        else: cur = (cur + ' ' + w_) if cur else w_
    return out + [cur]


h, res, err = run(lambda h: h.choose(1).tap(*K2).answer({'szN': 1e6, 'szK': 100.}).tap(*K6).choose(2).tap(*K3).tap(*K6).choose(4).tap(*K3).answer({'n4V': 2000.}), seed=70)
bl = box_lines('SampleLab_beta_ver01', res)
h1, res1, err1 = run(lambda h: h.choose(4).tap(*K3).answer({'n4V': 1.}), seed=71)
check('B30 the longest line SampleLab returns, %r (%d characters), fits the five lines of the Program Catalog\'s box (%d lines at 26'
      ' characters, under the name SampleLab_beta_ver01); one value is "1 value in SMP_X"' % (res, len(res), len(bl)),
      err is None and res == 'SampleLab: a sample of 100 in SMP_S, the groups of 432 subjects in SMP_G, 2,000 values in SMP_X' and len(bl) <= 5
      and res1 == 'SampleLab: 1 value in SMP_X', (res, bl, res1))


# ======================================================================================== D: layout
print('==== D: layout over every screen drawn in part B', flush=True)


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


# the help pages from the menu, and every lab's pages in its rarer states, so that D sees them too
run(lambda h: h.choose(6).press(*(['Enter'] * 8)), seed=80)
run(lambda h: h.choose(1).tap(*K2).answer({'szN': 401., 'szK': 1.}).tap(*K4).tap(*K4).tap(10, 40).tap(*K2).answer({'szN': 2., 'szK': 2.}).tap(*K4), seed=81)
run(lambda h: h.choose(2).tap(*K2).answer({'zaN': 2., 'zaK': 2.}).tap(*K2).answer({'zaN': 200., 'zaK': 2.}).tap(*K2).answer({'zaN': 200., 'zaK': 3.}), seed=82)
run(lambda h: h.choose(3).tap(*K4).choose(4).tap(*K2).choose(6).tap(*K3).tap(*K2).choose(4).tap(*K3).tap(100, 150).tap(*K1), seed=83)
for m_, ans_ in ((1, {'paA': -10000., 'paB': 1000.}), (2, {'paA': -10000., 'paB': 10000.}), (3, {'paA': 0.001}), (3, {'paA': 1000.}),
                 (4, {'paA': 1000., 'paB': 0.5}), (4, {'paA': 1., 'paB': 0.}), (5, {'paA': 1000.}), (5, {'paA': 0.000001})):
    run(lambda h: h.choose(4).tap(*K2).choose(m_).answer(ans_).tap(*K3).answer({'n4V': 2000.}).tap(60, 120).tap(*K3).answer({'n4V': 1.}), seed=84)
run(lambda h: h.choose(4).tap(*K2).choose(6), seed=85, app={'C1': [-123456789., 0.5, 999999999.], 'C2': [1., 2., 3.]})
firm = []
for t, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d'
      ' different screens)' % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v_ in LF.clipped(OV.RECORDS).values() for x in v_))
cut = [(t, px(t, int(f)), w) for t, f, w in rep_ if px(t, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width'
      ' argument at the measured glyph widths)' % len(rep_), not cut, cut[:4])
_new = os.path.basename(PROG); _cut = sorted(set(t for t, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)'
      % (len(titles_), max(titles_, key=len), max(len(t) for t in titles_)),
      not _cut and len(titles_) >= 7 and max(len(t) for t in titles_) <= 31, _cut[:4])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t, f, w, px(t, f)) for t, f, w, x in dist if w is not None and px(t, f) > w]
off = [(t, f, x, px(t, f)) for t, f, w, x in dist if x + px(t, f) > 320 or x < 0]
unk = sorted(set(c_ for t, f, w, x in dist for c_ in unknown_glyphs(t)))
check('D4 every text drawn above (%d different ones, on %d runs of the whole program) is no wider than its width argument and ends'
      ' inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph used was measured there' % (len(dist), RUNS[0]),
      not over and not off and not unk and len(dist) > 500, (over[:4], off[:4], unk))
allitems = set(i for c_ in ALLC for i in c_.items)
longi = sorted(i for i in allitems if len(i) > 30)
big = sorted(set(c_.title for c_ in ALLC if len(c_.items) > 8))
labs_ = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item is longer than 30 characters (%d different items, the longest %d); one menu has more than eight'
      ' items, Store\'s nine (D1 to D9), whose ninth scrolls into sight; no form label is longer than 14 characters (%d labels) and no'
      ' help line longer than 47 (%d lines, the longest %d); no form title is longer than 31 (%d different titles); no message is'
      ' longer than the 131 characters of TDist3D\'s longest (%d different messages, the longest %d)'
      % (len(allitems), max(len(i) for i in allitems), len(labs_), len(helps), max(len(x) for x in helps), len(ititles), len(set(ALLM)),
         max(len(m_) for m_ in ALLM)),
      not longi and big == ['Store the data in'] and max(len(l) for l in labs_) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 9 and max(len(m_) for m_ in ALLM) <= 131,
      (longi, big, [l for l in labs_ if len(l) > 14], [x for x in helps if len(x) > 47], sorted(ALLM, key=len)[-1], ititles))
hl = [(t.text, px(t.text, 1)) for p in ALLPAGES if p.func == 'smpPgEnd' for t in p.texts if t.x == 12 and 30 <= t.y < 220]
check('D6 every help line fits the page: %d lines, the widest %d pixels of the 296 its TEXTOUT_P allows' % (len(set(hl)), max(w for _, w in hl)),
      len(set(hl)) > 80 and max(w for _, w in hl) <= 296, sorted(set(hl), key=lambda x: -x[1])[:3])
counts = [sorted(t.text for t in p.texts if t.x < 30 and 30 <= t.y <= 165) for p in ALLPAGES if p.func == 'smpShow' and one(p, 6, 2) and one(p, 6, 2).startswith('Synthetic data')]
twice = [c_ for c_ in counts if len(set(c_)) != len(c_) or any(not x.replace(',', '').isdigit() for x in c_)]
check('D7 the count up the left of every histogram (%d pages of lab 4) is whole numbers, each shown once (a step of 0.5 printed'
      ' "1" twice with one value; the step is 1 or more now)' % len(counts), counts and not twice, twice[:3])
check('D8 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
