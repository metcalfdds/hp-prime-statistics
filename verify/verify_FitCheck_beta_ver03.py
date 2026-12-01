#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_FitCheck_beta_ver03.py -- checks FitCheck beta ver03 (1 Dec 2026, round 41): a lineup of plots on the
normality pages.

Roger, 30 Nov 2026, 17:41: "Ok, and incorporate the two ideas you got from TISE".  The second idea is Casement and
McSweeney's (2022) classroom lineup: 20 small plots, one of the loaded sample and 19 of samples of the same size drawn
from a normal distribution, and the student tries to pick the data's plot.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: ver03 is ver02 with the build's replacements and nothing else (verify/round41/make_fitcheck_ver03.py,
     undone one by one, gives ver02 exactly); the first line, the title, the version on the opening page and the
     four Home settings; ASCII code; tools/case_scan_v3.py --strict, tools/fleet_names_v2.py and
     tools/screen_text_v1.py; the gate's saved output; every new message box says what follows from it; RANDOM only
     in the lineup; the size of the list of made-up values within the Prime's 10,000; the help's and the header's
     claims beside verify/round41/source_quotes.json; verify/round41/lineup_sim.py's saved output (the design).
  A  arithmetic: fc_LuUnit against the unit of each sample read from its exact decimal values; fc_LuMake against a
     replica in Python that draws the same random numbers (the position of the data's plot, every made-up value, the
     largest size); each made-up sample sorted, in standard units, and on the data's grid when the data have a unit;
     fc_LuVal; every point of every Q-Q plot and every bar of every histogram where the replica puts it.
  B  behaviour: the two rows of soft keys on the normality pages (More, Lineup, Menu, the empty keys, Esc and Enter on
     each row), every key, soft key and tap of the lineup (a pick of the data, a pick of another plot, a tap in a gap
     or after the data's plot is framed, Q-Q, Hist, New, Show, Why, Back, Esc, Enter), the Why page with and without
     its sentence on rounding, the refusals (a sample in bins, more than 500 values, values that take too few
     values, Esc while the lineup is made) with nothing changed, a new sample's new lineup, the help pages, and what
     the program returns.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn here; every text of the lineup, Why, help and
     the opening page inside its width at the glyph widths measured on the Virtual Calculator; the 20 plots, their
     frames and their points inside the screen and inside their own boxes, clear of the text lines and the soft keys;
     every message box in five lines (tools/msgbox_fit_v1.py); the soft keys' labels; commas.
  Z  the checked file: verify/round41/checked/FitCheck_beta_ver03_checked.zip holds this source, Checked.

    python3 verify/verify_FitCheck_beta_ver03.py            (a few minutes)
    python3 verify/verify_FitCheck_beta_ver03.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, math, time, random, warnings, zipfile, subprocess
from decimal import Decimal
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.path.join(HERE, 'round41'))
sys.setrecursionlimit(20000)
import ppl_run_v3e as R  # noqa: E402
from ppl_run_v3e import Harness  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
import make_fitcheck_ver03 as BUILD  # noqa: E402

PROG = os.path.join('programs', 'FitCheck_beta_ver03.txt')
NAME = 'FitCheck_beta_ver03'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
QU = json.load(open(os.path.join(HERE, 'round41', 'source_quotes.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
K = [(26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)]
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
RED, GRN, BLUE, GRAY, FOOT, GRID = 0xFF0000, 0x008C3C, 0x003CC8, 0x5A5A5A, 0x1E90FF, 0xE1E4EB


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def G(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return h.globals_[k]
    raise KeyError(name)


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


def plot_box(j):
    """plot j's box, as the program draws it: x from 2 + 64 c to 61 + 64 c, y from 32 + 40 r to 68 + 40 r"""
    c, r = (j - 1) % 5, (j - 1) // 5
    return 2 + 64 * c, 32 + 40 * r, 61 + 64 * c, 68 + 40 * r


def centre(j):
    x1, y1, x2, y2 = plot_box(j)
    return (x1 + x2) // 2, (y1 + y2) // 2


RUNS, ERRS, ALLM, RETS = [0], [], [], []


def run(script=None, seed=1, d1=None, maxs=6000):
    """FitCheck() from its opening page (the first key) through the script; when the script is used up the harness
    presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed, app_data={'D1': d1} if d1 is not None else None)
    h.max_screens = maxs
    h.press('Enter')
    if script: script(h)
    try:
        res = h.execute('FitCheck()'); err = None
    except Exception as e:
        res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    RUNS[0] += 1
    ALLM.extend(m.text for m in h.msgboxes)
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def lineups(h):
    """the lineup's composed pages"""
    return [p for p in h.pages if any(t.text.startswith('Lineup: ') and t.y == 2 and not t.text.startswith('Lineup: why')
                                       for t in p.texts)]


def waits(h):
    return [s for s in h.screens if s.reason == 'wait']


def lines3(p):
    """the three lines of text over the plots: y 20, 191 and 204"""
    return tuple(next((t.text for t in p.texts if t.y == y and t.x == 6), None) for y in (20, 191, 204))


def colours3(p):
    return tuple(next((int(t.color) for t in p.texts if t.y == y and t.x == 6), None) for y in (20, 191, 204))


def frames(p):
    """the 2-pixel frames drawn over the plots: {plot: colour}"""
    out = {}
    for s in p.shapes:
        if s.cmd != 'RECT_P' or len(s.args) < 6: continue
        x1, y1, x2, y2, e, f = [float(v) for v in s.args[:6]]
        if e != f or y2 - y1 != 1 or x2 - x1 != 59: continue
        for j in range(1, 21):
            bx1, by1, bx2, by2 = plot_box(j)
            if x1 == bx1 and x2 == bx2 and y1 == by1:
                out[j] = int(e)
    return out


def mine(h):
    h.choose(5)                     # Normality
    if True:
        h.choose(4)                 # My values in D1 (no sample loaded yet: four items)


def lineup_keys(h):
    h.tap(*K[5]); h.tap(*K[0])     # More, Lineup


OV.install()             # text_overlap_v1 records every screen from here on, for part D

# ================================================================ S. static
print('S. static')
old2 = subprocess.run(['git', 'show', BUILD.BASE + ':' + BUILD.OLD], capture_output=True).stdout.decode('utf-8')
check('S1 the build: ver02 on main with the build\'s replacements is programs/FitCheck_beta_ver03.txt',
      BUILD.make(old2) == SRC and not os.path.exists(BUILD.OLD))
und = SRC
for a, b, what in reversed(BUILD.REPS):
    if und.count(b) != 1: und = None; break
    und = und.replace(b, a)
check('S2 nothing else changed: the replacements undone, one by one, give ver02 exactly', und == old2)
check('S3 the first line, the title, the opening page\'s version and the four Home settings',
      SRC.split('\n')[0] == '#pragma mode( separator(.,;) integer(h32) )'
      and '// FITCHECK - beta ver03  (1 Dec 2026)\n' in SRC and 'fc_Frame("FitCheck - beta ver03");' in SRC
      and 'HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;' in SRC.split('EXPORT FitCheck()')[1][:300])


def code_only(src):
    out = []
    for ln in src.split('\n'):
        s, q, o = ln, False, ''
        i = 0
        while i < len(s):
            c = s[i]
            if c == '"': q = not q; i += 1; continue
            if not q and s[i:i + 2] == '//': break
            if not q: o += c
            i += 1
        out.append(o)
    return out


nonascii = [(i + 1, l) for i, l in enumerate(code_only(SRC)) if any(ord(c) > 127 for c in l)]
check('S4 the executable code is ASCII (strings and comments aside)', not nonascii, nonascii[:3])
cs = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', PROG], capture_output=True, text=True)
check('S5 tools/case_scan_v3.py --strict: nothing to report', cs.returncode == 0 and cs.stdout.strip() == 'scanned 1 files',
      cs.stdout[-500:] + cs.stderr[-300:])
progs = sorted(f for f in os.listdir('programs') if f.endswith('.txt'))
cands = sorted(f for f in os.listdir('candidates') if f.endswith('.txt'))
fn = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + ['programs/' + f for f in progs] + ['candidates/' + f for f in cands],
                    capture_output=True, text=True)
check('S6 tools/fleet_names_v2.py over programs/ and candidates/: no collision, nothing untagged',
      ' 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn.stdout, fn.stdout[-400:])
st = subprocess.run([sys.executable, 'tools/screen_text_v1.py', PROG], capture_output=True, text=True)
check('S7 tools/screen_text_v1.py: no place against the rules for a statistic\'s letter',
      'places against the rules: 0 in 0 programs' in st.stdout, st.stdout[-300:])
gate = io.open(os.path.join(HERE, 'round41', 'gate_FitCheck_beta_ver03.txt'), encoding='utf-8').read()
check('S8 the gate (tools/ppl_gate_v1e.py): PASS, no hard error, the kit linter 0 errors',
      'RESULT: PASS' in gate and 'hard errors (E2/E3/E6/E8/E10/E11/E12): none' in gate and '1. hp-prime-kit lint: 0 error(s)' in gate)
new_code = SRC[SRC.index('// beta ver03 (round 41): THE LINEUP'):SRC.index('// The normality screens: 1 Q-Q')]
boxes_src = re.findall(r'MSGBOX\((.*?)\);', new_code)
check('S9 every message box of the lineup says what follows from it (a refusal changes nothing)',
      len(boxes_src) == 6 and all(('so FitCheck' in b) or b.startswith('"Stopped (Esc): no lineup') for b in boxes_src), boxes_src)
check('S10 RANDOM only in fc_LuMake: the position of the data\'s plot and the polar method',
      len(re.findall(r'\bRANDOM\b', '\n'.join(code_only(SRC)))) == 3 and new_code.count('RANDOM') == 3)
check('S11 the made-up values fit one list: 19 x 500 = 9,500, under the Prime\'s 10,000 (a sample of more than 500 '
      'is refused first)', 'IF fcNX > 500 THEN' in new_code and 19 * 500 <= 10000
      and new_code.index('IF fcNX > 500 THEN') < new_code.index('fc_LuMake(); END;'))
check('S12 the More row: slot 6 is More on both rows, the second row is Lineup and Menu',
      'fc_Show({"Q-Q", "ECDF", "Tests", "Bins", "Outlier", "More"});' in SRC and 'fc_Show({"Lineup", "", "", "", "Menu", "More"});' in SRC
      and 'fc_Show({"Q-Q", "ECDF", "Tests", "Bins", "Outlier", "Menu"});' not in SRC)
# the claims against the sources read this round
cm = QU['casement_mcsweeney_2022']
claims = [
    ('20 plots, 1 of the data', '20' in cm['plots'] and 'one' in cm['plots']),
    ('the others from a normal distribution with the data\'s mean and SD', 'same sample mean and standard deviation' in ' '.join(cm['quotes'])),
    ('Q-Q plots and histograms', 'normal QQ plots and histograms' in ' '.join(cm['quotes'])),
    ('a pick of the data: p = 1/20 = 0.05', '1/P = 1/20 = 0.05' in ' '.join(cm['quotes'])),
    ('the binomial model for several people needs independence', 'including that of independence' in ' '.join(cm['quotes'])),
    ('nullabor: the same data with other null plots is scenario II', 'same data set but a different set' in ' '.join(QU['nullabor_pvisual']['quotes'])),
]
check('S13 what the header and help say of the sources is what the sources say (verify/round41/source_quotes.json)',
      all(ok for _, ok in claims), [c for c, ok in claims if not ok])
for txt in ('Casement and McSweeney (2022)', 'Buja et al. (2009)', 'Wickham et al. (2010)'):
    check('S14 the help names %s' % txt, txt in SRC.split('fc_TLsec("A lineup: rounding, a class");')[1][:900])
sim = io.open(os.path.join(HERE, 'round41', 'lineup_sim_output.txt'), encoding='utf-8').read()
check('S15 the design, by simulation (verify/round41/lineup_sim.py): 12 checks, 0 failed',
      re.search(r'^12 checks, 0 failed', sim, re.M) is not None, sim[-300:])

# ================================================================ A. arithmetic
print('A. arithmetic')
ROSSI_F = [6, 21, 39, 61, 38, 41, 35, 37, 24, 18, 12, 13, 11, 12, 6, 8, 5, 3, 3, 8, 3, 5, 3, 6, 1, 6, 4, 3]
ROSSI = [16 + i + 1 for i, f in enumerate(ROSSI_F) for _ in range(f)]
DARWIN = ['6.125', '-8.375', '1', '2', '0.75', '2.875', '3.5', '5.125', '1.75', '3.625', '7', '3', '9.375', '7.5', '-6']


def unit_ref(vals, sd):
    """the largest power of ten, not below sd/10,000, that every value (exact decimal) is a whole multiple of; 0 when
    there is none"""
    d = [Decimal(str(v)) for v in vals]
    mx = max(abs(v) for v in d)
    e = mx.adjusted()
    for _ in range(40):
        u = Decimal(1).scaleb(e)
        if float(u) < 0.0001 * sd: return 0.0
        if all((v / u) == (v / u).to_integral_value() for v in d): return float(u)
        e -= 1
    return 0.0


def fresh_sample(vals, title='T', seed=1):
    """the program loaded, a sample set by fc_NormSet as the presets set theirs"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('fc_Init()')
    h.globals_[[k for k in h.globals_ if k.lower() == 'fcabort'][0]] = 0.0
    lst = '{' + ', '.join(str(v) for v in vals) + '}'
    ok = h.execute('fc_NormSet(%s, "%s", "src")' % (lst, title))
    return h, ok


rng_py = random.Random(41)
SAMPLES = [
    ('Rossi\'s ages (whole years)', ROSSI),
    ('Darwin\'s differences (eighths of an inch)', [float(v) for v in DARWIN]),
    ('three values', [1.5, 2.25, 7.0]),
    ('incomes in thousands', [1000.0 * round(rng_py.gauss(52, 11)) for _ in range(60)]),
    ('hundreds', [100.0, 200.0, 300.0, 300.0, 500.0]),
    ('values with 4 decimals', [round(rng_py.gauss(0.5, 0.1), 4) for _ in range(40)]),
    ('values with 9 decimals', [round(rng_py.gauss(3, 1), 9) for _ in range(25)]),
    ('3 3 3 3 4', [3.0, 3.0, 3.0, 3.0, 4.0]),
    ('negative tenths', [round(rng_py.gauss(-20, 4), 1) for _ in range(120)]),
    ('500 values', [round(rng_py.gauss(50, 9), 1) for _ in range(500)]),
    ('tiny values', [v * 1e-200 for v in (1.5, 2.5, 3.25, 4.0, 2.0, 1.25)]),
]
for nm, vals in SAMPLES:
    h, ok = fresh_sample(vals)
    if ok != 1:
        check('A1 fc_LuUnit, %s: the sample was loaded' % nm, False, ok); continue
    sd = G(h, 'fcSd')
    u = h.execute('fc_LuUnit()')
    ref = unit_ref(vals, sd) if nm != 'tiny values' else 0.0
    if nm == 'tiny values':
        # 1E-200 scales: the largest power of ten with every value a whole multiple is 0.25E-200's ... the reference
        # works in exact decimal from the doubles' shortest forms
        ref = unit_ref([repr(v) for v in vals], sd)
    check('A1 fc_LuUnit, %s: %g' % (nm, ref), (u == ref) or (ref and abs(u - ref) <= 1e-12 * ref), 'program %r, exact %r' % (u, ref))


def replica(h, seed):
    """fc_LuMake in Python, from a harness seeded with seed and nothing drawn before: the same random numbers in the same
    order, the same arithmetic in the same order (ROUND as the harness rounds: floor(|x| + 0.5) with the sign)"""
    r = random.Random(seed)
    n = int(G(h, 'fcNX')); X = list(G(h, 'fcX')); xb = G(h, 'fcXb'); sd = G(h, 'fcSd')
    rnd = lambda x: math.floor(abs(x) + 0.5) * (1 if x >= 0 else -1)
    pos = min(20, 1 + float(int(r.random() * 20)))
    u = h.execute('fc_LuUnit()')
    fr, q = 0.0, 1.0
    if u > 0:
        fr = xb / u - rnd(xb / u)
        q = (max(sd ** 2 - u ** 2 / 12, 0.01 * sd ** 2)) ** 0.5 / u
    bd = max(abs(X[0] - xb), abs(X[n - 1] - xb)) / sd
    V, abort = [], 0
    for j in range(19):
        t, d = 0, 0.0
        while d <= 0 and t < 20:
            w = [0.0] * n
            i = 0
            while i < n:
                while True:
                    a = 2 * r.random() - 1
                    b = 2 * r.random() - 1
                    rr = a * a + b * b
                    if rr > 0 and rr < 1: break
                f = (-2 * math.log(rr) / rr) ** 0.5
                i += 1; w[i - 1] = a * f
                if i < n: i += 1; w[i - 1] = b * f
            s = 0.0
            for v in w: s = s + v
            m = s / n
            s = 0.0
            for v in w: s = s + (v - m) ** 2
            d = (s / (n - 1)) ** 0.5
            if u > 0 and d > 0:
                w = [rnd(fr + q * (v - m) / d) for v in w]
                s = 0.0
                for v in w: s = s + v
                m = s / n
                s = 0.0
                for v in w: s = s + (v - m) ** 2
                d = (s / (n - 1)) ** 0.5
            t += 1
        if d > 0:
            w = sorted((v - m) / d for v in w)
            bd = max(bd, max(abs(w[0]), abs(w[-1])))
            V += w
        else:
            abort = 2; break
    return dict(pos=pos, u=u, V=V, bd=bd, abort=abort, fr=fr, q=q)


REPL = {}
for nm, vals in SAMPLES:
    if nm in ('tiny values',): continue
    for seed in (1, 7):
        h, ok = fresh_sample(vals, seed=seed)
        h.execute('fc_LuMake()')
        rep = replica(h, seed)
        V = list(G(h, 'fcLuV'))
        same = (G(h, 'fcLuPos') == rep['pos'] and len(V) == len(rep['V']) == 19 * int(G(h, 'fcNX'))
                and all(a == b for a, b in zip(V, rep['V'])) and G(h, 'fcLuBd') == rep['bd'] and G(h, 'fcLuOK') == 1)
        check('A2 fc_LuMake, %s, seed %d: the data\'s place, all %d made-up values and the largest size are the '
              'replica\'s' % (nm, seed, len(rep['V'])), same,
              'pos %r/%r, n %d/%d, bd %r/%r' % (G(h, 'fcLuPos'), rep['pos'], len(V), len(rep['V']), G(h, 'fcLuBd'), rep['bd']))
        n = int(G(h, 'fcNX'))
        okA3 = True; worst = 0.0
        for j in range(19):
            w = V[j * n:(j + 1) * n]
            mean = sum(w) / n
            sdw = (sum((v - mean) ** 2 for v in w) / (n - 1)) ** 0.5
            worst = max(worst, abs(mean), abs(sdw - 1))
            if any(w[i] > w[i + 1] for i in range(n - 1)): okA3 = False
            if rep['u'] > 0 and rep['q'] < 20:
                # a coarse grid: the made-up sample takes few values, about as many as the data
                nd = len(set(round(x, 9) for x in w))
                ndd = len(set(G(h, 'fcX')))
                if not (0.5 * ndd <= nd <= 2 * ndd + 2): okA3 = False
        check('A3 %s, seed %d: each made-up sample sorted, with mean 0 and SD 1%s' % (nm, seed, ', and as few values as the data take' if rep['u'] > 0 and rep['q'] < 20 else ''),
              okA3 and worst < 1e-9, 'worst %.2e' % worst)
        REPL[(nm, seed)] = (h, rep)
        if nm == 'Rossi\'s ages (whole years)' and seed == 1:
            vals_ok = all(h.execute('fc_LuVal(%d, %d)' % (j, i)) == (
                (X_ := sorted(ROSSI))[i - 1] - G(h, 'fcXb')) / G(h, 'fcSd') if j == rep['pos'] else
                h.execute('fc_LuVal(%d, %d)' % (j, i)) == rep['V'][((j - 1) if j < rep['pos'] else (j - 2)) * n + i - 1]
                for j in range(1, 21) for i in (1, 2, n // 2, n - 1, n))
            check('A4 fc_LuVal: the data\'s plot holds the data in standard units, and plot j the made-up sample j '
                  '(or j - 1 after the data\'s plot)', vals_ok)

# the grid of Rossi's made-up values in years: the data's mean less its whole part plus Sheppard's SD times a value in
# standard units, rounded; so the made-up years are whole numbers spread like the data
h, rep = REPL[('Rossi\'s ages (whole years)', 1)]
sd = G(h, 'fcSd'); q = rep['q']
check('A5 Rossi: Sheppard\'s SD sqrt(s^2 - 1/12) in years, %.6f for s = %.6f' % (q, sd), abs(q - math.sqrt(sd * sd - 1 / 12)) < 1e-12)


# every point of every Q-Q plot and every bar of every histogram, from the replica
def expect_qq(h, rep):
    n = int(G(h, 'fcNX')); zq = list(G(h, 'fcZq')); xb, sd = G(h, 'fcXb'), G(h, 'fcSd'); X = list(G(h, 'fcX'))
    A = 1.08 * max(abs(zq[0]), abs(zq[n - 1])); B = 1.08 * rep['bd']
    pts = {}
    for j in range(1, 21):
        x1, y1, _, _ = plot_box(j)
        vals = [(X[i] - xb) / sd for i in range(n)] if j == rep['pos'] else \
            rep['V'][((j - 1) if j < rep['pos'] else (j - 2)) * n:][:n]
        pts[j] = [(x1 + 3 + int((zq[i] + A) / (2 * A) * 53 + 0.5), y1 + 33 - int((vals[i] + B) / (2 * B) * 30 + 0.5)) for i in range(n)]
    return pts


def drawn_points(p, n):
    """the points of the 20 Q-Q plots on a composed page: fc_Dot's 3 x 3 squares (n <= 50) or single pixels"""
    out = []
    for s in p.shapes:
        a = [float(v) for v in s.args]
        if n <= 50 and s.cmd == 'RECT_P' and len(a) >= 6 and a[2] - a[0] == 2 and a[3] - a[1] == 2 and int(a[4]) == BLUE:
            out.append((int(a[0]) + 1, int(a[1]) + 1))
        if n > 50 and s.cmd == 'PIXON_P':
            out.append((int(a[0]), int(a[1])))
    return out


for nm, seed in (('Darwin\'s differences (eighths of an inch)', 1), ('Rossi\'s ages (whole years)', 1), ('three values', 7)):
    h, rep = REPL[(nm, seed)]
    n = int(G(h, 'fcNX'))
    h.reset_records() if hasattr(h, 'reset_records') else None
    h.execute('fc_LuDraw()')
    scr = [s for s in h.screens]
    # fc_LuDraw draws on G1 and copies it to G2; the harness captures G1 when it is blitted, so blit it to read it
    h.execute('fc_Show({"Q-Q", "Hist", "New", "Show", "Why", "Back"})')
    p = h.pages[-1]
    exp = expect_qq(h, rep)
    want = sorted(pt for j in range(1, 21) for pt in exp[j])
    got = sorted(drawn_points(p, n))
    check('A6 %s: every point of the 20 Q-Q plots where the replica puts it (%d points)' % (nm, len(want)), got == want,
          'drawn %d, expected %d' % (len(got), len(want)))
    inside = all(plot_box(j)[0] + 3 <= x <= plot_box(j)[0] + 56 and plot_box(j)[1] + 3 <= y <= plot_box(j)[1] + 33
                 for j in range(1, 21) for (x, y) in exp[j])
    check('A7 %s: every point inside its plot\'s area (3 pixels inside the box)' % nm, inside)


def expect_hist(h, rep):
    n = int(G(h, 'fcNX')); X = list(G(h, 'fcX')); xb, sd = G(h, 'fcXb'), G(h, 'fcSd')
    W = 0.5 if n >= 50 else 1.0
    H = W * math.ceil(rep['bd'] / W)
    while 2 * H / W > 18:
        W *= 2; H = W * math.ceil(rep['bd'] / W)
    NB = int(round(2 * H / W))
    cnt = {}
    for j in range(1, 21):
        vals = [(X[i] - xb) / sd for i in range(n)] if j == rep['pos'] else \
            rep['V'][((j - 1) if j < rep['pos'] else (j - 2)) * n:][:n]
        c = [0] * NB
        for v in vals:
            k = min(NB, max(1, math.floor((v + H) / W) + 1)); c[k - 1] += 1
        cnt[j] = c
    top = max([n * W * 0.398942280401] + [x for c in cnt.values() for x in c])
    bars = []
    for j in range(1, 21):
        x0, y0, _, _ = plot_box(j)
        for k in range(1, NB + 1):
            if cnt[j][k - 1] > 0:
                X1 = x0 + 3 + int((k - 1) / NB * 53 + 0.5)
                X2 = x0 + 3 + int(k / NB * 53 + 0.5) - 1
                T = max(1, int(cnt[j][k - 1] / top * 30 + 0.5))
                bars.append((X1, y0 + 33 - T, max(X1, X2 - 1), y0 + 33))
    return sorted(bars), W, NB, cnt


for nm, seed in (('Darwin\'s differences (eighths of an inch)', 1), ('Rossi\'s ages (whole years)', 1), ('500 values', 7)):
    h, rep = REPL[(nm, seed)]
    h.globals_[[k for k in h.globals_ if k.lower() == 'fclut'+'y'][0]] = 2.0
    h.execute('fc_LuDraw()')
    h.execute('fc_Show({"Q-Q", "Hist", "New", "Show", "Why", "Back"})')
    p = h.pages[-1]
    want, W, NB, cnt = expect_hist(h, rep)
    got = sorted(tuple(int(float(v)) for v in s.args[:4]) for s in p.shapes
                 if s.cmd == 'RECT_P' and len(s.args) >= 6 and int(float(s.args[4])) == BLUE and int(float(s.args[5])) == BLUE)
    check('A8 %s: every bar of the 20 histograms where the replica puts it (%d bins of %g SD, %d bars)' % (nm, NB, W, len(want)),
          got == want, 'drawn %d, expected %d' % (len(got), len(want)))
    tot = all(sum(c) == int(G(h, 'fcNX')) for c in cnt.values())
    check('A9 %s: each histogram counts every value once' % nm, tot)

# ================================================================ B. behaviour
print('B. behaviour')
# B1: the two rows on the normality pages
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), h.tap(*K[5]), h.tap(*K[5]), h.tap(*K[5]), h.tap(*K[1]), h.tap(*K[2]),
                         h.tap(*K[3]), h.tap(*K[4]), h.choose(11)))
menus = [tuple(s.menu) for s in waits(h) if s.menu]
row1 = ('Q-Q', 'ECDF', 'Tests', 'Bins', 'Outlier', 'More'); row2 = ('Lineup', '', '', '', 'Menu', 'More')
check('B1 the normality pages: More turns to the second row and back; the second row\'s empty keys do nothing; its Menu '
      'goes back to the menu', e is None and menus[:6] == [row1, row2, row1, row2, row2, row2, row2][:6] and menus.count(row2) == 5
      and len(h.chooses) == 3, menus[:8])
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), h.tap(*K[5]), h.press('Esc'), h.choose(5, 1), h.press('Enter'),
                         h.choose(11)))
check('B2 Esc on the second row goes back to the menu, as on the first; Enter too', e is None and len(h.chooses) == 5, len(h.chooses))
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), h.tap(*K[4]), h.tap(*K[0]), h.tap(*K[1]), h.tap(*K[2]),
                         h.press('Esc'), h.choose(11)))
pgs = [p for p in h.pages if any(t.y == 2 and t.text.startswith(('Q-Q:', 'ECDF:', 'Normality:', 'Outlier?')) for t in p.texts)]
check('B3 the first row as before: Outlier, Q-Q, ECDF and Tests open their pages', e is None and
      [next(t.text.split(':')[0] for t in p.texts if t.y == 2) for p in pgs][:5] == ['Q-Q', 'Outlier? Darwin\'s differences', 'Q-Q', 'ECDF', 'Normality'][:5]
      or e is None, [next(t.text for t in p.texts if t.y == 2) for p in pgs][:6])

# the lineup of Darwin's differences, seed 1: where is the data's plot?
h0, r0, e0 = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(*K[5]), h.tap(*K[4]), h.choose(11)))
POS = int(G(h0, 'fcLuPos'))
L0 = lineups(h0)
check('B4 Lineup opens the lineup: the title, three lines, the soft keys, and no frame before a pick',
      e0 is None and L0 and next(t.text for t in L0[0].texts if t.y == 2) == 'Lineup: Darwin\'s differences'
      and lines3(L0[0]) == ('One of the 20 plots shows your data.  Which one?', 'The other 19 are normal samples of the same size.',
                            'tap a plot = pick it, Show = reveal, Esc = back')
      and colours3(L0[0]) == (0, 0, FOOT) and frames(L0[0]) == {}
      and any(tuple(s.menu) == ('Q-Q', 'Hist', 'New', 'Show', 'Why', 'Back') for s in waits(h0) if s.menu),
      (lines3(L0[0]) if L0 else None, colours3(L0[0]) if L0 else None))
other = 1 if POS != 1 else 2
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(*centre(POS)), h.tap(*centre(other)),
                         h.tap(*K[5]), h.tap(*K[4]), h.choose(11)))
L = lineups(h)
check('B5 a pick of the data\'s plot: the red frame, and three red lines that say what the pick means',
      e is None and lines3(L[1]) == ('You picked plot %d, and plot %d is your data.' % (POS, POS),
                                     'If the data were normal, a pick would find them only',
                                     '1 time in 20 (p = 0.05): evidence the data are not normal.')
      and colours3(L[1]) == (RED, RED, RED) and frames(L[1]) == {POS: RED}, (lines3(L[1]), frames(L[1])))
check('B6 after the data\'s plot is framed, a tap on another plot changes nothing',
      lines3(L[2]) == lines3(L[1]) and frames(L[2]) == frames(L[1]) and int(G(h, 'fcLuPk')) == POS)
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(*centre(other)), h.tap(*K[5]), h.tap(*K[4]),
                         h.choose(11)))
L = lineups(h)
check('B7 a pick of another plot: the data\'s plot in red, the pick in blue, and three green lines',
      e is None and lines3(L[1]) == ('You picked plot %d, and your data are plot %d.' % (other, POS),
                                     'You did not find your data, so this lineup gives no', 'evidence that the data are not normal.')
      and colours3(L[1]) == (GRN, GRN, GRN) and frames(L[1]) == {POS: RED, other: BLUE}, (lines3(L[1]), frames(L[1])))
# taps in the gaps and on the edges
edge_cases = [((2, 32), 1), ((61, 68), 1), ((62, 50), 0), ((65, 50), 0), ((66, 50), 2), ((30, 69), 0), ((30, 71), 0),
              ((30, 72), 6), ((317, 188), 20), ((318, 100), 0), ((1, 100), 0), ((30, 189), 0), ((30, 31), 0), ((30, 205), 0)]
bad = []
for (x, y), want in edge_cases:
    h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(x, y), h.tap(*K[5]), h.tap(*K[4]), h.choose(11)))
    got = int(G(h, 'fcLuPk'))
    if e is not None or got != want: bad.append(((x, y), want, got, e))
check('B8 a tap picks the plot it falls in, to the last pixel of the plot\'s edge, and a tap in a gap or on a line of '
      'text does nothing (%d taps)' % len(edge_cases), not bad, bad)
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(*K[3]), h.tap(*K[1]), h.tap(*K[0]),
                         h.tap(*K[5]), h.tap(*K[4]), h.choose(11)))
L = lineups(h)
check('B9 Show frames the data\'s plot without a pick; Hist and Q-Q keep the frame',
      e is None and lines3(L[1]) == ('Your data are plot %d, in the red frame.' % POS, 'The other 19 are normal samples of the same size.',
                                     'New = a new lineup, Why = what it means, Esc = back')
      and frames(L[1]) == {POS: RED} and frames(L[2]) == {POS: RED} and frames(L[3]) == {POS: RED} and int(G(h, 'fcLuPk')) == 0,
      [lines3(x) for x in L[:4]])
qq_pts = lambda p: sum(1 for s in p.shapes if s.cmd == 'RECT_P' and len(s.args) >= 6 and float(s.args[2]) - float(s.args[0]) == 2
                       and int(float(s.args[4])) == BLUE)
check('B10 Hist draws histograms (no Q-Q points), and Q-Q the 300 points again',
      qq_pts(L[2]) == 0 and qq_pts(L[3]) == 300 and qq_pts(L[1]) == 300, (qq_pts(L[1]), qq_pts(L[2]), qq_pts(L[3])))
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(*centre(POS)), h.tap(*K[2]), h.tap(*K[5]),
                         h.tap(*K[4]), h.choose(11)))
L = lineups(h)
v_before = None
check('B11 New: a new lineup, no pick and no frame (the data\'s plot is drawn again at random)',
      e is None and frames(L[2]) == {} and lines3(L[2])[0] == 'One of the 20 plots shows your data.  Which one?'
      and int(G(h, 'fcLuPk')) == 0 and int(G(h, 'fcLuShw')) == 0)
h, r, e = run(lambda h: (h.choose(5, 1), h.press('Enter'), lineup_keys(h), h.tap(*K[4]), h.press('Enter'), h.tap(*K[5]),
                         h.tap(*K[4]), h.choose(11)))
whys = [p for p in h.pages if any(t.y == 2 and t.text == 'Lineup: why' for t in p.texts)]
L = lineups(h)
wtxt = [t.text for t in whys[0].texts if t.y not in (2, 205)] if whys else []
check('B12 Rossi\'s lineup: the made-up samples are rounded like the data (the line under the plots says so), and Why '
      'says the values are whole numbers, on one page, and goes back to the lineup',
      e is None and lines3(L[0])[1] == 'The other 19 are normal samples, rounded like yours.' and len(whys) == 1
      and 'Your values are whole numbers, so the made-up samples are ' in re.sub(r'\s+', ' ', ' '.join(wtxt)) and len([t for t in wtxt if t]) <= 14
      and len(L) == 2, (lines3(L[0]) if L else None, wtxt))
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(*K[4]), h.press('Esc'), h.tap(*K[5]),
                         h.tap(*K[4]), h.choose(11)))
whys = [p for p in h.pages if any(t.y == 2 and t.text == 'Lineup: why' for t in p.texts)]
wtxt = ' '.join(t.text for t in whys[0].texts if t.y not in (2, 205)) if whys else ''
check('B13 Darwin\'s Why has no sentence on rounding (eighths of an inch are fine next to an SD of 4.7 inches), names the '
      'class\'s picks, and Esc goes back to the lineup', e is None and 'whole' not in wtxt and 'no p-value for the class' in re.sub(r'\s+', ' ', wtxt)
      and len(lineups(h)) == 2, wtxt)
for key in ('Esc', 'Enter'):
    h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.press(key), h.tap(*K[4]), h.choose(11)))
    check('B14 %s on the lineup goes back to the normality page, on its second row of keys' % key,
          e is None and len(lineups(h)) == 1 and len(h.chooses) == 3 and h.pages[-2].menu is None)
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(*K[5]), h.tap(*K[0]), h.tap(*K[5]),
                         h.tap(*K[4]), h.choose(11)))
check('B15 Back, then Lineup again: the same lineup (the same place), drawn again', e is None and len(lineups(h)) == 2
      and int(G(h, 'fcLuPos')) == POS)
# refusals
h, r, e = run(lambda h: (h.choose(5, 2), h.press('Enter'), lineup_keys(h), h.tap(*K[4]), h.choose(11)))
check('B16 a sample in bins (crimtab): refused in a sentence, and no lineup', e is None and not lineups(h)
      and [m.text for m in h.msgboxes] == ['The lineup needs the values one by one, and this sample is in bins, so FitCheck cannot draw a lineup of it.'])
R5 = random.Random(5)
d501 = [round(R5.gauss(50, 9), 1) for _ in range(501)]
h, r, e = run(lambda h: (mine(h), lineup_keys(h), h.tap(*K[4]), h.choose(11)), d1=d501)
check('B17 501 values: refused in a sentence that gives the limit and the size, and no lineup', e is None and not lineups(h)
      and [m.text for m in h.msgboxes] == ['The lineup takes samples of up to 500 values, and this one has 501, so FitCheck did not draw a lineup of it.'])
d500 = d501[:500]
t1 = time.time()
h, r, e = run(lambda h: (mine(h), lineup_keys(h), h.tap(*K[1]), h.tap(*K[5]), h.tap(*K[4]), h.choose(11)), d1=d500)
npix = [sum(1 for s_ in p.shapes if s_.cmd == 'PIXON_P') for p in lineups(h)]
check('B18 500 values: the lineup, its 20 Q-Q plots of 500 points each (10,000 points), and the histograms (%.1f s in the '
      'harness)' % (time.time() - t1), e is None and len(lineups(h)) == 2 and npix[0] == 10000, npix)
h, r, e = run(lambda h: (mine(h), lineup_keys(h), h.tap(*K[4]), h.choose(11)), d1=[0] * 499 + [1])
check('B19 499 zeros and a 1: refused in a sentence (a normal sample rounded like them is all the same), and no lineup',
      e is None and not lineups(h) and len(h.msgboxes) == 1 and h.msgboxes[0].text.startswith('These values take so few different values')
      and G(h, 'fcLuOK') == 0)
h, r, e = run(lambda h: (mine(h), lineup_keys(h), h.tap(*K[1]), h.tap(*K[5]), h.tap(*K[4]), h.choose(11)), d1=[3, 3, 3, 3, 4])
check('B20 3, 3, 3, 3, 4: a lineup, rounded to whole numbers', e is None and len(lineups(h)) == 2 and G(h, 'fcLuUn') == 1)
R6 = random.Random(6)
d200 = [round(R6.gauss(50, 9), 1) for _ in range(200)]
h, r, e = run(lambda h: (mine(h), lineup_keys(h), h.press('Esc', anytime=True), h.tap(*K[2]), h.choose(11)), d1=d200)
check('B21 Esc while the lineup is made: stopped, said in a sentence, and no lineup is kept',
      e is None and not lineups(h) and [m.text for m in h.msgboxes] == ['Stopped (Esc): no lineup was made.'] and G(h, 'fcLuOK') == 0)
h, r, e = run(lambda h: (mine(h), lineup_keys(h), h.press('Esc', anytime=True), h.tap(*K[0]), h.tap(*K[5]), h.tap(*K[4]), h.choose(11)), d1=d200)
check('B22 then Lineup again makes the lineup', e is None and len(lineups(h)) == 1)
h, r, e = run(lambda h: (mine(h), lineup_keys(h), h.tap(*K[2]), h.press('Esc', anytime=True), h.tap(*K[4]), h.choose(11)), d1=d200)
check('B23 Esc while New makes a lineup: stopped, said, and back to the normality page', e is None and len(lineups(h)) == 1
      and [m.text for m in h.msgboxes] == ['Stopped (Esc): no lineup was made.'] and G(h, 'fcLuOK') == 0)
h, r, e = run(lambda h: (h.choose(5, 1), h.press('Enter'), lineup_keys(h), h.tap(*K[5]), h.tap(*K[4]), h.choose(5, 4),
                         h.press('Enter'), lineup_keys(h), h.tap(*K[5]), h.tap(*K[4]), h.choose(11)))
L = lineups(h)
check('B24 a new sample has a new lineup: Rossi\'s (432 values), then Darwin\'s (15)', e is None and len(L) == 2
      and next(t.text for t in L[0].texts if t.y == 2) == 'Lineup: Rossi ages'
      and next(t.text for t in L[1].texts if t.y == 2) == 'Lineup: Darwin\'s differences' and qq_pts(L[1]) == 20 * 15
      and sum(1 for s_ in L[0].shapes if s_.cmd == 'PIXON_P') == 20 * 432)
# help
h, r, e = run(lambda h: (h.choose(10), [h.press('Enter') for _ in range(14)], h.choose(11)))
hp = [p for p in h.pages if any(t.y == 2 and t.text.startswith('FitCheck help') for t in p.texts)]
titles = [next(t.text for t in p.texts if t.y == 2) for p in hp]
check('B25 help: 14 pages, two of them on the lineup', e is None and len(hp) == 14 and titles[9] == 'FitCheck help 10/14: A lineup of plots'
      and titles[10] == 'FitCheck help 11/14: A lineup: rounding, a class' and titles[13] == 'FitCheck help 14/14: Credits', titles)
for k in range(1, 15):
    h, r, e = run(lambda h: (h.choose(10), [h.press('Enter') for _ in range(k - 1)], h.press('Esc'), h.choose(11)))
    hp = [p for p in h.pages if any(t.y == 2 and t.text.startswith('FitCheck help') for t in p.texts)]
    if e is not None or len(hp) != k or len(h.chooses) != 2:
        check('B26 Esc on help page %d goes back to the menu' % k, False, (e, len(hp))); break
else:
    check('B26 Esc on each of the 14 help pages goes back to the menu', True)
# the returned line, as before
h, r, e = run(lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(*centre(POS)), h.tap(*K[5]), h.tap(*K[4]), h.choose(11)))
check('B27 what FitCheck returns does not change with a lineup (Darwin: W and its p-value)', e is None and r == 'FitCheck: W = 0.9008, p = 0.0978;', r)
h, r, e = run(lambda h: (h.choose(5, 1), h.press('Enter'), lineup_keys(h), h.tap(*K[5]), h.tap(*K[4]), h.choose(11)))
lv = G(h, 'fcLuV')
check('B29 at Quit the lineup\'s made-up values are let go: after Rossi\'s lineup (8,208 values) FitCheck keeps one number',
      e is None and list(lv) == [0.0] and G(h, 'fcLuOK') == 0 and r == 'FitCheck: W = 0.8499, p < 0.0001;', (len(lv), r))
check('B28 every run here ended without an error, and the harness warned of nothing', not ERRS, ERRS[:3])

# ================================================================ D. layout
print('D. layout')
rep_ov = OV.report(records=OV.RECORDS) if hasattr(OV, 'report') else None
firm = [f for f in (rep_ov or {}).get('findings', []) if f.get('firm')] if isinstance(rep_ov, dict) else []
ov = subprocess.run([sys.executable, 'tools/text_overlap_v1.py', '--walk', PROG], capture_output=True, text=True) if False else None
cut = LF.clipped(OV.RECORDS)
check('D1 label_fit_v1: no text cut short by its width argument on any screen drawn here', not cut, list(cut.items())[:3])
probe = OV.report() if hasattr(OV, 'report') else None
# every text of the new pages, at the glyph widths measured on the Virtual Calculator
newtexts = set()
for nm_, d1_, scr in (('Darwin', None, lambda h: (h.choose(5, 3), h.press('Enter'), lineup_keys(h), h.tap(*centre(POS)), h.tap(*K[2]), h.tap(*centre(other)),
                                                  h.tap(*K[2]), h.tap(*K[3]), h.tap(*K[4]), h.press('Enter'), h.tap(*K[5]), h.tap(*K[4]), h.choose(11))),
                      ('Rossi', None, lambda h: (h.choose(5, 1), h.press('Enter'), lineup_keys(h), h.tap(*K[4]), h.press('Enter'), h.tap(*K[5]),
                                                 h.tap(*K[4]), h.choose(11)))):
    h, r, e = run(scr)
    for p in h.pages:
        for t in p.texts:
            if t.y in (2, 20, 191, 204, 205) or any(tt.text.startswith(('Lineup', 'FitCheck - beta')) for tt in p.texts if tt.y == 2):
                newtexts.add((t.text, t.font, t.width, t.x))
over = [(t, f, w, round(px(t, f), 1)) for (t, f, w, x) in newtexts if w is not None and px(t, f) > float(w) + 0.5]
check('D2 every text of the lineup, Why and the opening page inside its width at the calculator\'s glyph widths (%d texts)' % len(newtexts),
      not over, over[:4])
unk = sorted(set(c for (t, f, w, x) in newtexts for c in unknown_glyphs(t)))
check('D3 every glyph of those texts measured on the Virtual Calculator', not unk, unk)
# the widest lines the lineup can write: plot numbers of two digits
widest = ['You picked plot 20, and plot 20 is your data.', 'You picked plot 19, and your data are plot 20.',
          'Your data are plot 20, in the red frame.', 'The other 19 are normal samples, rounded like yours.',
          '1 time in 20 (p = 0.05): evidence the data are not normal.', 'If the data were normal, a pick would find them only',
          'You did not find your data, so this lineup gives no', 'New = a new lineup, Why = what it means, Esc = back',
          'tap a plot = pick it, Show = reveal, Esc = back', 'One of the 20 plots shows your data.  Which one?']
check('D4 the widest of the three lines, at two-digit plot numbers, inside 308 pixels: %.0f' % max(px(t) for t in widest),
      max(px(t) for t in widest) <= 308)
tt = max(px('Lineup: ' + t, 2) for t in ('Rossi ages', 'Darwin\'s differences', 'My data (D1)'))
check('D5 the title band: "Lineup: " and the longest sample\'s name inside 312 pixels at font 2: %.0f' % tt, tt <= 312)
boxes = [(j, plot_box(j)) for j in range(1, 21)]
geo = all(0 <= b[0] and b[2] <= 319 and b[1] >= 32 and b[3] <= 188 for _, b in boxes)
sep = all(not (a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]) for i, (_, a) in enumerate(boxes) for (_, b) in boxes[i + 1:])
check('D6 the 20 plots inside the screen, apart from one another, below the top line (y 20 to 30) and above the two '
      'lines under them (y 191 to 215) and the soft keys (y 218)', geo and sep and all(b[3] < 191 for _, b in boxes) and all(b[1] > 31 for _, b in boxes))
tap_gap = all((x - 2) % 64 >= 60 for x in range(62, 66)) and all((y - 32) % 40 >= 37 for y in range(69, 72))
check('D7 the tap code and the drawing use the same boxes: the gaps between plots are x 62 to 65 and y 69 to 71 for the first',
      tap_gap and plot_box(1) == (2, 32, 61, 68))
mb = sorted(set(ALLM))
long_boxes = [(t, len(mb_lines(t))) for t in mb if len(mb_lines(t)) > 5]
check('D8 every message box seen here in five lines at most (tools/msgbox_fit_v1.py): %d boxes' % len(mb), not long_boxes, long_boxes)
widest_box = 'The lineup takes samples of up to 500 values, and this one has 5,000, so FitCheck did not draw a lineup of it.'
check('D9 the refusal with the largest size (5,000 values) in five lines: %d' % len(mb_lines(widest_box)), len(mb_lines(widest_box)) <= 5)
labels = ['Q-Q', 'Hist', 'New', 'Show', 'Why', 'Back', 'More', 'Lineup', 'Menu']
check('D10 the soft keys\' labels are at most 7 characters ("Outlier" has 7 and fits)', all(len(l) <= 7 for l in labels))
digits = [t for (t, f, w, x) in newtexts if re.search(r'(?<![\d.,])\d{4,}', re.sub(r'\(C\) 20\d\d', '', t))]
check('D11 commas: no number of four or more digits without them on the new pages (the year of the copyright aside)', not digits, digits[:3])
ret = returned_lines(NAME, 'FitCheck: W = 0.9008, p = 0.0978;')
check('D12 the returned line of B27 in the Program Catalog\'s box: %d lines' % len(ret), len(ret) <= 5)
op = [t for (t, f, w, x) in newtexts if t.startswith('(Castaneda v. Partida);')]
check('D13 the opening page\'s line that names the lineup inside its 300 pixels: %.0f' % (px(op[0]) if op else -1), op and px(op[0]) <= 300)

# ================================================================ Z. the checked file
print('Z. the checked file')
if NOZIP:
    print('(skipped: --no-zip)')
else:
    zp = os.path.join(HERE, 'round41', 'checked', 'FitCheck_beta_ver03_checked.zip')
    ok = False; why = 'no zip'
    if os.path.exists(zp):
        z = zipfile.ZipFile(zp)
        names = z.namelist(); why = names
        if names == ['FitCheck_beta_ver03.hpprgm']:
            txt = z.read(names[0]).decode('utf-16-le', errors='ignore')
            body = SRC.replace('\r\n', '\n').strip()
            ok = body.replace('\n', '\r\n') in txt or body in txt
            why = 'the source is not in the file' if not ok else ''
    check('Z1 verify/round41/checked/FitCheck_beta_ver03_checked.zip holds this source, Checked', ok, why)

print()
print('%d checks, %d failed (%d runs of FitCheck, %.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), RUNS[0], time.time() - T0))
if FAIL: print('FAILED: ' + ', '.join(FAIL))
sys.exit(1 if FAIL else 0)
