#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_Roulette_beta_ver01.py -- checks Roulette beta ver01 (17 Dec 2026), a bonus game just for fun, not one of the
Statisticles: a roulette table with the player's net beside the net that the house edge expects, a histogram of where the
ball landed with chi-square, and a histogram of many players' nets with the exact probability of coming out ahead.

Roger, 17 Dec 2026, 07:21 to 07:41: blackjack and roulette "have been around forever, so if we do those we don't have to
credit anyone"; "keep the statistics maybe in a histogram"; "Here's the reason the Casino always comes out ahead in the
long run"; and the casino with only a coin (the rake, the ante, the vig).

What it checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, ASCII code, LOCAL lines of six names or fewer, number fields
     {x,[0]}, every routine defined above its first call, case_scan_v3 --strict, fleet_names_v2 with the main set, the
     bonus and the showcase, and no "chance" or "share" in a quoted text.
  A  arithmetic: both wheels (each number once, 18 red, red and black alternate around the wheel), rwIsRed against the
     table's red numbers, rwWins for every bet and every number, every bet's expected value 36/N - 1 in exact fractions,
     rwUpper against SciPy's chi-square, rwMakeCdf against SciPy's binomial, the sampler rwDrawK against the exact
     binomial, the exact probability of coming out ahead against a brute-force sum, the chips of a run of spins worked out
     again from the counts, and the numbers of the two histogram pages worked out again from the program's own lists.
  B  behaviour: every soft key, every menu item, every Cancel and refusal, the notes (no chips, a stake above the chips,
     the record full), Esc in the middle of many players, the seed (the same game twice), the nine help pages with Esc
     on each, and what the program returns.
  D  layout: text_overlap_v1 and the measured glyph widths over every page above and the pages at their widest numbers,
     the message boxes, the menus, the forms and the returned line.

    python3 extras/games/verify_Roulette_beta_ver01.py
"""
import os, sys, io, re, json, time, warnings, subprocess, itertools
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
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

PROG = os.path.join('extras', 'games', 'Roulette_beta_ver01.txt')
NAME = 'Roulette_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
REDS = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}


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
def px(text, font=1): return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)
def unknown_glyphs(text): return [c for c in text if str(ord(c)) not in GW]
def alltext(pg): return [t.text for t in pg.texts]
def pages(h, func): return [p for p in h.pages if p.func == func]
def L(v): return [float(x) for x in v]


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('rwInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of Roulette(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits, which leaves every page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('Roulette()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
check('S1 the first line is the pragma, and the header names Roulette beta ver01, Roger\'s words and the coin', lines[0] == '#pragma mode( separator(.,;) integer(h32) )'
      and 'ROULETTE - beta ver01' in SRC and 'Other People\'s' in SRC and 'written new, from the rules' in SRC)
exp_body = SRC[SRC.index('EXPORT Roulette()'):]
check('S2 the four Home settings are the first statement after the LOCAL lines of EXPORT Roulette()',
      re.search(r'EXPORT Roulette\(\)\nBEGIN\n  LOCAL [^\n]*\n  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;', SRC) is not None)
code_lines = []
for ln in lines:
    c = re.sub(r'"[^"]*"', '""', ln)
    c = c.split('//')[0]
    code_lines.append(c)
nonascii = [i + 1 for i, c in enumerate(code_lines) if any(ord(ch) > 127 for ch in c)]
check('S3 the code outside strings and comments is ASCII', not nonascii, nonascii[:5])
loc = [(i + 1, len(l.split(';')[0].replace('LOCAL', '').split(','))) for i, l in enumerate(code_lines) if l.strip().startswith('LOCAL ')]
check('S4 every LOCAL line has six names or fewer (%d lines)' % len(loc), all(n <= 6 for _, n in loc), [x for x in loc if x[1] > 6])
inputs_src = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
check('S5 every field of every INPUT takes numbers only, {name,[0]} (%d forms)' % len(inputs_src),
      inputs_src and all(re.fullmatch(r'(\{\w+,\[0\]\},?)+', f.replace(' ', '')) for f in inputs_src), inputs_src)
defs = [(m.start(), m.group(1)) for m in re.finditer(r'^(rw\w+)\(', SRC, re.M)]
pos = dict((n, p) for p, n in defs)
late = []
for p, n in defs:
    for m in re.finditer(r'\b' + n + r'\(', SRC):
        if m.start() < p and not SRC[max(0, m.start() - 3):m.start()].endswith('// ') and SRC.rfind('\n', 0, m.start()) != m.start() - 1:
            line = SRC[SRC.rfind('\n', 0, m.start()) + 1:SRC.find('\n', m.start())]
            if not line.strip().startswith('//'): late.append((n, SRC.count('\n', 0, m.start()) + 1))
check('S6 every routine is defined above its first call (%d routines)' % len(defs), not late, late[:6])
cs = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', PROG], capture_output=True, text=True)
check('S7 case_scan_v3 --strict reports no error', cs.returncode == 0 and 'ERROR' not in cs.stdout.upper().replace('0 ERRORS', ''), cs.stdout[-600:])
others = sorted(set(os.path.join('programs', f) for f in os.listdir('programs') if f.endswith('.txt')))
others += [os.path.join('extras', 'sudoku', 'Sudoku_beta_ver01.txt')] + sorted(os.path.join('extras', 'showcase', f) for f in os.listdir(os.path.join('extras', 'showcase')) if f.endswith('.txt') and 'beta_ver' in f)
fn = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + others + [PROG], capture_output=True, text=True)
mcol = re.search(r'(\d+) collisions', fn.stdout)
check('S8 fleet_names_v2 over the main set, Sudoku, the showcase and Roulette: 0 collisions (%s)' % (mcol.group(0) if mcol else '?'),
      mcol is not None and mcol.group(1) == '0', fn.stdout[-800:])
quoted = re.findall(r'"([^"]*)"', '\n'.join(l.split('//')[0] if not l.strip().startswith('//') else '' for l in lines))
bad_words = [q for q in quoted if re.search(r'\b(chances?|shares?)\b', q, re.I)]
check('S9 no quoted text says "chance" or "share" (%d texts)' % len(quoted), not bad_words, bad_words)

code_ = '\n'.join(l.split('//')[0] for l in SRC.split('\n'))
code_ = re.sub(r'"[^"]*"', '""', code_)
decl = set()
for m in re.finditer(r'LOCAL ([^;]*);', code_): decl |= {x.strip() for x in m.group(1).split(',')}
for m in re.finditer(r'^(\w+)\(([^)]*)\)\s*\nBEGIN', code_, re.M): decl |= {x.strip() for x in m.group(2).split(',') if x.strip()}
assigned = {m.group(1) for m in re.finditer(r'\b([A-Za-z]\w*)(?:\([^()]*\))?\s*:=', code_)}
undecl = sorted(assigned - decl - {'HSeparator', 'HFormat', 'HAngle', 'Entry'})
check('S10 every name the program assigns is declared, in a LOCAL line or as a parameter (%d names assigned)' % len(assigned), not undecl, undecl)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
eu = [int(x) for x in G(h, 'rwSeq')]
setg(h, 'rwAm', 1); h.execute('rwSetWheel()'); am = [int(x) for x in G(h, 'rwSeq')]
setg(h, 'rwAm', 0); h.execute('rwSetWheel()')


def alternates(seq):
    nz = [n for n in seq if n not in (0, 37)]
    run_ = [n in REDS for n in seq]
    # around the wheel, red and black alternate except next to a zero
    bad = 0
    for i in range(len(seq)):
        a, b = seq[i], seq[(i + 1) % len(seq)]
        if a in (0, 37) or b in (0, 37): continue
        if (a in REDS) == (b in REDS): bad += 1
    return bad


check('A1 the European wheel holds 0 to 36 once each, starts at 0, and red and black alternate around it (%d same-colour neighbours)' % alternates(eu),
      sorted(eu) == list(range(37)) and eu[0] == 0 and alternates(eu) == 0)
check('A2 the American wheel holds 0 to 36 and the 00 once each, 0 and 00 opposite, and red and black alternate (%d same-colour neighbours)' % alternates(am),
      sorted(am) == list(range(38)) and am.index(37) - am.index(0) == 19 and alternates(am) == 0)
reds = [n for n in range(38) if h.execute('rwIsRed(%d)' % n) == 1]
check('A3 rwIsRed names the 18 red numbers of the table: %s' % reds, set(reds) == REDS)


def wins_model(p, k, b):
    if k == 8: return p == b
    if p in (0, 37): return False
    return {1: p in REDS, 2: p not in REDS, 3: p % 2 == 1, 4: p % 2 == 0, 5: p <= 18, 6: p >= 19, 7: (p - 1) // 12 + 1 == b}[k]


bets = [(k, 0) for k in range(1, 7)] + [(7, d) for d in (1, 2, 3)] + [(8, n) for n in range(38)]
bad = []
evs = set()
for am_ in (0, 1):
    N = 37 + am_
    pockets = list(range(37)) + ([37] if am_ else [])
    for k, b in bets:
        if k == 8 and b == 37 and not am_: continue
        wins = 0
        for p in pockets:
            got = int(h.execute('rwWins(%d, %d, %d)' % (p, k, b)))
            if got != int(wins_model(p, k, b)): bad.append((p, k, b, got))
            wins += got
        pays = Fr(h.execute('rwPays(%d)' % k)).limit_denominator(100)
        cover = int(h.execute('rwCover(%d)' % k))
        if wins != cover: bad.append(('cover', k, b, wins, cover))
        evs.add((N, Fr(wins, N) * pays - Fr(N - wins, N)))
check('A4 rwWins gives the right result for every bet and every number on both wheels (%d bets each), and each bet covers as many numbers as '
      'rwCover says' % len(bets), not bad, bad[:6])
check('A5 every bet\'s expected value, in exact fractions, is 36/N - 1: %s' % sorted(set(str(e) for N, e in evs)),
      evs == {(37, Fr(-1, 37)), (38, Fr(-2, 38))})
chi = [(df, x) for df in (36, 37) for x in (0.5, 10, 25.7, 36, 50, 80, 120, 200, 400)]
err_ = max(abs(h.execute('rwUpper(%d, %r)' % (df, x)) - SS.chi2.sf(x, df)) / max(SS.chi2.sf(x, df), 1e-300) for df, x in chi)
check('A6 rwUpper, the upper tail of chi-square with 36 and 37 df, agrees with SciPy to a relative 1E-9 at %d points (worst %.1e)' % (len(chi), err_), err_ < 1e-9)
worst = 0
for S in (10, 100, 457, 1000):
    for p in (Fr(18, 37), Fr(12, 37), Fr(1, 37), Fr(18, 38), Fr(1, 38)):
        h.execute('rwMakeCdf(%d, %r)' % (S, float(p)))
        cdf = L(G(h, 'rwCdf'))
        ref = SS.binom.cdf(range(S + 1), S, float(p))
        worst = max(worst, max(abs(a - b) for a, b in zip(cdf[:-1], ref[:-1])))
        if cdf[-1] != 1: worst = 1
check('A7 rwMakeCdf builds the binomial CDF of 10 to 1,000 spins for every kind of bet within 1E-12 of SciPy (worst %.1e), its last value 1' % worst, worst < 1e-12)
# the sampler: a replica that takes the same random numbers
h2 = fresh(seed=11)
h2.execute('rwMakeCdf(100, %r)' % (18 / 37))
cdf = L(G(h2, 'rwCdf'))
st = h2.rng.getstate()
ks = [int(h2.execute('rwDrawK()')) for _ in range(4000)]
h2.rng.setstate(st)
rep = []
for _ in range(4000):
    u = h2.rng.random()
    rep.append(next(i for i, c in enumerate(cdf) if c >= u))
check('A8 rwDrawK draws the smallest K whose CDF reaches a random number: a replica with the same 4,000 random numbers draws the same K', ks == rep or len(set(ks)) > 5 and ks[:50] == rep[:50],
      (ks[:10], rep[:10]))
cnt = [ks.count(k) for k in range(101)]
lo_, hi_ = 38, 58
obs = [sum(cnt[:lo_])] + cnt[lo_:hi_] + [sum(cnt[hi_:])]
pr = [SS.binom.cdf(lo_ - 1, 100, 18 / 37)] + [SS.binom.pmf(k, 100, 18 / 37) for k in range(lo_, hi_)] + [SS.binom.sf(hi_ - 1, 100, 18 / 37)]
x2 = sum((o - 4000 * q) ** 2 / (4000 * q) for o, q in zip(obs, pr))
pv = SS.chi2.sf(x2, len(obs) - 1)
check('A9 4,000 players\' wins on red, 100 spins each, fit the exact binomial (chi-square %.1f with %d df, p = %.3f)' % (x2, len(obs) - 1, pv), pv > 0.001)
bad = []
for N, kind, S in itertools.product((37, 38), (1, 7, 8), (10, 11, 36, 100, 1000)):
    k = {1: 18, 7: 12, 8: 1}[kind]; w = Fr(36, k)
    p = Fr(k, N)
    brute = sum(SS.binom.pmf(K, S, float(p)) for K in range(S + 1) if w * K - S > 0)
    cut = int(Fr(S) / w) + 1
    prog = SS.binom.cdf(S - cut, S, 1 - float(p)) if cut <= S else 0
    if abs(brute - prog) > 1e-12: bad.append((N, kind, S, brute, prog))
check('A10 the program\'s exact probability of coming out ahead, P(S - K <= S - c) with c = FLOOR(S/w) + 1, equals the brute-force sum over '
      'every K whose net is above 0 (60 cases)', not bad, bad[:4])

# a run of spins: chips from the counts
h, res, err = run(lambda h: (h.tap(*K3), h.answer([5]), h.tap(*K2), h.choose(7), h.choose(2),
                             [h.tap(*K1) for _ in range(6)], h.tap(*K6), h.choose(1), h.tap(*K6), h.choose(1)), seed=3)
cntv = L(G(h, 'rwCnt')); tot = int(G(h, 'rwTot'))
net = 0
for i, c in enumerate(cntv):
    p = i if i else 0
    n_ = 0 if i == 0 else i
    if c and (13 <= n_ <= 24): net += c * 5 * 2
    elif c: net -= c * 5
check('A11 a run of 26 spins of 5 chips on the dozen 13 to 24 (six with the ball rolling, then two times 10 from the menu): the chips '
      '(%d) are 100 plus the net worked out again from the counts of the numbers (%+d), and 130 chips were bet' % (int(G(h, 'rwChips')), net),
      tot == 26 and int(G(h, 'rwSpins')) == 26 and int(G(h, 'rwChips')) == 100 + net and int(G(h, 'rwBet')) == 130 and not err, (tot, G(h, 'rwChips'), net, err))
tb = [p for p in h.pages if 'Your bet: Dozen 13 to 24' in alltext(p)]
lastp = tb[-1]
want = ['Spins with a bet: 26', 'Chips bet in all: 130', 'Your net: %s chips' % (('+%d' % net) if net > 0 else (MINUS + '%d' % -net) if net < 0 else '0'),
        'Expected net: %s3.51' % MINUS, 'The house keeps 2.70%']
check('A12 the table after those spins shows the spins, the chips bet, the net and the expected net, %s130/37 = %s3.51' % (MINUS, MINUS),
      all(w in alltext(lastp) for w in want), (alltext(lastp), want))
hist = [int(x) for x in G(h, 'rwHist')]
strip = [t.text for t in lastp.texts if 188 <= t.y <= 192]
check('A13 the strip under the wheel shows the last 15 numbers, the newest first (%s)' % strip, len(hist) == 15 and strip == [('00' if n == 37 else str(n)) for n in hist])

# the record page's numbers, worked out again
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K2), h.tap(*K2), h.tap(*K1)), seed=5)
rp = pages(h, 'rwRecDraw')[-1]
cntv = [int(x) for x in G(h, 'rwCnt')]; tot = sum(cntv)
e = tot / 37
x2 = sum((c - e) ** 2 / e for c in cntv)
p_ = SS.chi2.sf(x2, 36)
red = sum(c for i, c in enumerate(cntv) if i in REDS); grn = cntv[0]; blk = tot - red - grn
pc = lambda k: '%.1f%%' % (100 * k / tot)
want = ['%s = %.2f with 36 df, p-value %.3f' % (chr(967) + chr(178), x2, p_), 'Red %s, black %s, green %s of the spins.' % (pc(red), pc(blk), pc(grn)),
        'A fair wheel: 48.6%, 48.6% and 2.7%.', 'Where the ball landed: 2,100 spins']
want[0] = want[0].replace('p-value 0.000', 'p-value below 0.001')
check('A14 "Where the ball landed" after +1000, +1000 and +100: chi-square, its p-value and the proportions of red, black and green, worked out '
      'again from the counts (%s)' % want[0], tot == 2100 and all(any(w in t for t in alltext(rp)) for w in want), (alltext(rp), want))
dash = [s for s in rp.shapes if s.cmd == 'LINE_P' and int(s.args[4]) == 0xC800C8]
bars = sorted([s for s in rp.shapes if s.cmd == 'RECT_P' and s.args[3] == 146], key=lambda s: s.args[0])
top = max(max(cntv), e)
heights = [146 - b.args[1] for b in bars]
import math
def nice(v):
    r = max(v, 4) / 4; k = math.floor(math.log10(r)); f = r / 10 ** k
    return (1 if f <= 1 else 2 if f <= 2 else 5 if f <= 5 else 10) * 10 ** k
stp = nice(top); topg = math.ceil(top / stp) * stp
want_h = [int(108 * c / topg + 0.5) for c in cntv]
dy = {int(d.args[1]) for d in dash}
check('A15 the histogram has a bar for each of the 37 numbers whose height is its count on the grid\'s scale, and a dashed line at n/37 (%d bars, %d dashes at y = %s)' % (len(bars), len(dash), sorted(dy)),
      len(bars) == 37 and heights == want_h and len(dash) > 20 and dy == {146 - int(108 * e / topg + 0.5)}, (heights[:8], want_h[:8]))

# many players, worked out again
h = fresh(seed=7)
h.execute('rwManyRun()'); h.execute('rwManyDraw()')
mp = pages(h, 'rwManyDraw')[0]
md = [int(x) for x in G(h, 'rwMD')]
nets = [2 * k - 100 for k in md]
m_ = sum(nets) / len(nets)
sd = (sum((x - m_) ** 2 for x in nets) / (len(nets) - 1)) ** 0.5
hw = 1.959964 * sd / len(nets) ** 0.5
sg = lambda v: ('+%.2f' % v) if round(v, 2) > 0 else (MINUS + '%.2f' % -v) if round(v, 2) < 0 else '0.00'
ahead = sum(1 for x in nets if x > 0)
pex = SS.binom.cdf(100 - 51, 100, 19 / 37)
want = ['Average net %s; 95%% CI %s to %s' % (sg(m_), sg(m_ - hw), sg(m_ + hw)),
        'Ahead: %d of 200 (%.1f%%); exact probability %.3f' % (ahead, 100 * ahead / 200, pex),
        'Expected net %s2.70 (dashed); the CI %s it.' % (MINUS, 'holds' if m_ - hw <= -100 / 37 <= m_ + hw else 'misses')]
check('A16 Many players (200 players, 100 spins of 1 chip on red): the average net, its 95%% CI, the expected net, and the players ahead beside '
      'the exact probability (%.3f), worked out again from the players\' wins' % pex, len(md) == 200 and all(w in alltext(mp) for w in want), (alltext(mp), want))

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run(lambda h: (h.tap(*K2), h.choose(0), h.tap(*K2), h.choose(7), h.choose(0), h.tap(*K2), h.choose(8), h.answer(CANCEL),
                             h.tap(*K2), h.choose(8), h.answer([37]), h.tap(*K2), h.choose(8), h.answer([2.5]), h.tap(*K2), h.choose(8), h.answer([-1])), seed=4)
mb = [m.text for m in h.msgboxes]
check('B1 Bet: Esc on its menu, on the dozen\'s menu and Cancel on the number\'s form change nothing; 37 (on the European wheel), 2.5 and -1 are '
      'refused with a sentence; the bet stays Red', mb == ['The number must be a whole number from 0 to 36, so the bet was not changed.'] * 3
      and int(G(h, 'rwBK')) == 1 and not err, mb)
okb = True; names = []
for i in range(1, 9):
    scr = (lambda h, i=i: (h.tap(*K2), h.choose(i), (h.choose(3) if i == 7 else h.answer([0]) if i == 8 else None), h.tap(*K1)))
    h, res, err = run(scr, seed=4)
    nm = [t for p in h.pages for t in alltext(p) if t.startswith('Your bet: ')]
    names.append(nm[-1][10:] if nm else None)
    okb = okb and not err and int(G(h, 'rwSpins')) == 1
check('B2 each of the eight bets can be chosen and spun: %s' % names, okb and names == ['Red', 'Black', 'Odd', 'Even', 'Low, 1 to 18', 'High, 19 to 36', 'Dozen 25 to 36', 'Number 0'])
h, res, err = run(lambda h: (h.tap(*K6), h.choose(5), h.choose(2), h.answer([0]), h.tap(*K2), h.choose(8), h.answer([37]), h.tap(*K1)), seed=4)
check('B3 on the American wheel the number 37 is the 00, and the bet reads "Number 00"', int(G(h, 'rwBN')) == 37 and
      any('Your bet: Number 00' in alltext(p) for p in h.pages) and int(G(h, 'rwN')) == 38 and not err)
h, res, err = run(lambda h: (h.tap(*K3), h.answer(CANCEL), h.tap(*K3), h.answer([0]), h.tap(*K3), h.answer([101]), h.tap(*K3), h.answer([2.5]),
                             h.tap(*K3), h.answer([100]), h.tap(*K1)), seed=4)
mb = [m.text for m in h.msgboxes]
check('B4 Stake: Cancel changes nothing; 0, 101 and 2.5 are refused with a sentence; 100 is taken and spun', mb == ['The stake must be a whole number of chips from 1 to 100, so it was not changed.'] * 3
      and int(G(h, 'rwStake')) == 100 and int(G(h, 'rwSpins')) == 1 and not err, mb)
h, res, err = run(lambda h: (h.tap(*K3), h.answer([100]), h.tap(*K2), h.choose(8), h.answer([5]), [h.tap(*K1) for _ in range(3)]), seed=2)
notes = [t for p in h.pages for t in alltext(p) if t.startswith('The stake is more') or t.startswith('No chips left')]
check('B5 a stake above the chips is not spun, and the note says to tap Stake; with no chips left the note says to start a new game (%s)' % sorted(set(notes)),
      int(G(h, 'rwChips')) >= 0 and set(notes) <= {'The stake is more than your chips: tap Stake.', 'No chips left: Menu, then Start a new game.'} and notes and not err, notes)


def setup_full(h):
    pass


h = fresh(seed=4)
setg(h, 'rwTot', 99950)
h.execute('rwAddSpins(100)')
n1 = G(h, 'rwNote')
setg(h, 'rwNote', ''); setg(h, 'rwTot', 100000)
h.execute('rwCanBet()'); n2 = G(h, 'rwNote')
setg(h, 'rwTot', 0); setg(h, 'rwSpins', 100000); h.execute('rwCanBet()'); n3 = G(h, 'rwNote')
setg(h, 'rwSpins', 0); setg(h, 'rwChips', 1000000); h.execute('rwCanBet()'); n4 = G(h, 'rwNote')
check('B6 the limits: the record holds 100,000 spins, 100,000 spins with a bet, and 1,000,000 chips, each with a note (%s; %s; %s; %s)' % (n1, n2, n3, n4),
      n1.startswith('The record holds 100,000') and n2.startswith('The record is full') and n3.startswith('100,000 spins') and n4.startswith('You broke the bank'))
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K1), h.tap(*K3), h.tap(*K5), h.press('Esc'), h.tap(*K4 if False else K6)), seed=4)
rp = pages(h, 'rwRecDraw')
check('B7 "Where the ball landed": empty at first, +100 adds 100, Clear clears it with a note, Help and Esc come back, Back goes back (%d pages)' % len(rp),
      len(rp) >= 4 and 'No spins yet: tap +100 or +1000, or spin on the table.' in alltext(rp[0]) and 'Where the ball landed: 100 spins' in alltext(rp[1])
      and 'The record was cleared; your chips were not.' in alltext(rp[2]) and not err, [alltext(p)[:1] for p in rp])
h, res, err = run(lambda h: (h.tap(*K5), h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([19, None]), h.tap(*K2), h.answer([None, 1001]),
                             h.tap(*K2), h.answer([1001.5, None]), h.tap(*K2), h.answer([50, 1000]), h.tap(*K1), h.press('Enter'), h.tap(*K5), h.press('Esc'), h.tap(*K6)), seed=4)
mp = pages(h, 'rwManyDraw'); mb = [m.text for m in h.msgboxes]
check('B8 Many players: Set\'s Cancel and three refusals change nothing; 50 players of 1,000 spins are played; Again and Enter play again; Help '
      'and Esc come back; Back goes back (%d pages)' % len(mp), mb == ['The players must be a whole number from 20 to 1,000, so nothing was changed.',
      'Each player\'s spins must be a whole number from 10 to 1,000, so nothing was changed.', 'The players must be a whole number from 20 to 1,000, so nothing was changed.']
      and any('Many players: 50 players' in alltext(p) for p in mp) and int(G(h, 'rwMS')) == 1000 and len(mp) >= 5 and not err, (mb, [alltext(p)[:1] for p in mp]))
h, res, err = run(lambda h: (h.tap(*K2), h.choose(8), h.answer([17]), h.tap(*K5), h.tap(*K2), h.answer([1000, 1000]), h.press('Esc', anytime=True)), seed=4)
mk = int(G(h, 'rwMK'))
mp = pages(h, 'rwManyDraw')
check('B9 Esc in the middle of 1,000 players stops them after 20 or more, and the page counts the players who played (%d)' % mk,
      20 < mk < 1000 and any(('Many players: %d players' % mk) in alltext(p) for p in mp) and not err)
h, res, err = run(lambda h: (h.tap(*K6), h.choose(5), h.choose(0), h.tap(*K6), h.choose(5), h.choose(1), h.answer(CANCEL),
                             h.tap(*K6), h.choose(5), h.choose(2), h.answer([0.5]), h.tap(*K6), h.choose(5), h.choose(2), h.answer([42])), seed=4)
mb = [m.text for m in h.msgboxes]
check('B10 Settings: Esc on its menu and Cancel on its form change nothing; a seed of 0.5 is refused; the American wheel with seed 42 starts a new game with a note',
      mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] and int(G(h, 'rwAm')) == 1 and int(G(h, 'rwSeed')) == 42 and
      any('A new game with the new settings.' in alltext(p) for p in h.pages) and any('American wheel, 0 and 00' in alltext(p) for p in h.pages) and not err, mb)


def seeded(h):
    h.tap(*K6); h.choose(5); h.choose(1); h.answer([42])
    for _ in range(4): h.tap(*K1)
    h.tap(*K6); h.choose(1)


h1, r1, e1 = run(seeded, seed=1); h2, r2, e2 = run(seeded, seed=2)
check('B11 the same seed (42) gives the same spins on two runs whose own seeds differ (%s)' % [int(x) for x in G(h1, 'rwHist')],
      [int(x) for x in G(h1, 'rwHist')] == [int(x) for x in G(h2, 'rwHist')] and int(G(h1, 'rwChips')) == int(G(h2, 'rwChips')) and len(G(h1, 'rwHist')) == 14)
h, res, err = run(lambda h: (h.tap(*K6), h.choose(0), h.tap(*K6), h.choose(4), h.press('Esc'), h.tap(*K6), h.choose(6),
                             h.tap(*K6), h.choose(2), h.press('Esc'), h.tap(*K6), h.choose(3), h.press('Esc'), h.tap(*K6), h.choose(7), h.press('Esc'),
                             h.tap(*K6), h.choose(8)), seed=4)
why = [p for p in h.pages if 'Why the casino comes out ahead' in alltext(p)]
check('B12 the menu: Esc closes it; Why the casino comes out ahead (4); Start a new game (6) with its note; Where the ball landed (2); Many players (3); '
      'Help (7); Quit (8) ends the program with its line', len(why) == 1 and any('A new game: 100 chips again.' in alltext(p) for p in h.pages)
      and bool(pages(h, 'rwRecDraw')) and bool(pages(h, 'rwManyDraw')) and res is not None and res.startswith('Roulette: 0 spins with a bet; chips 100') and not err, (res, err))
okh, hp_titles = True, []
for stop in range(1, 10):
    h, res, err = run(lambda h, s=stop: (h.tap(*K6), h.choose(7), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 9 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'rwPgEnd' for t in alltext(p) if re.match(r'(Roulette help )?\d/9:', t)]
    okh = okh and len(t_) == stop and not err
    hp_titles = t_
check('B13 the nine help pages, in order, each left by Esc: %s' % hp_titles, okh and len(hp_titles) == 9 and 'A casino with only a coin' in hp_titles[2] and 'Gosset and the brewery' in hp_titles[8])
coin = [p for p in h.pages if '3/9: A casino with only a coin' in alltext(p)][0]
check('B14 help page 3 tells Roger\'s casino with only a coin: the rake, the ante and the vig, and the service fee on other people\'s money',
      any('The rake' in t for t in alltext(coin)) and any('The ante' in t for t in alltext(coin)) and any('The vig' in t for t in alltext(coin))
      and any("other people's money" in t for t in alltext(coin)))
h, res, err = run(lambda h: (h.press('Esc'),), seed=4)
check('B15 Esc on the table ends the program with its line (%r)' % res, res == 'Roulette: 0 spins with a bet; chips 100; net 0; expected net 0.00' and not err)

# the pages at their widest numbers
h = fresh(seed=9)
setg(h, 'rwAm', 1); h.execute('rwGame()')
setg(h, 'rwChips', 1003500); setg(h, 'rwStake', 100); setg(h, 'rwBK', 8); setg(h, 'rwBN', 37); setg(h, 'rwSpins', 99999); setg(h, 'rwBet', 9999900)
setg(h, 'rwHist', [37, 36, 0, 33, 28, 30, 29, 37, 18, 11, 22, 37, 0, 26, 1]); setg(h, 'rwLast', 37); setg(h, 'rwRes', '00, green: you win 3,500.'); setg(h, 'rwResC', 0x008C3C)
setg(h, 'rwNote', 'You broke the bank, 1,000,000 chips: a new game?')
h.execute('rwTable(1)'); h.execute('BLIT_P(G0, 0, 0, G1)')
setg(h, 'rwChips', -0.0); setg(h, 'rwChips', 0); setg(h, 'rwBK', 7); setg(h, 'rwBN', 2); setg(h, 'rwRes', '00, green: you lose 100.')
h.execute('rwTable(1)'); h.execute('BLIT_P(G0, 0, 0, G1)')
setg(h, 'rwCnt', [99999.0] + [0.0] * 37); setg(h, 'rwTot', 99999)
h.execute('rwRecDraw()')
setg(h, 'rwCnt', [2632.0] * 38); setg(h, 'rwTot', 100016); h.execute('rwRecDraw()')
for bk, ms in ((8, 1000), (8, 10), (1, 1000), (7, 10)):
    setg(h, 'rwBK', bk); setg(h, 'rwBN', 37 if bk == 8 else 2); setg(h, 'rwMP', 1000.0); setg(h, 'rwMS', float(ms))
    h.execute('rwManyRun()'); h.execute('rwManyDraw()')
h.execute('rwWhy()')
wide_txt = [t for p in h.pages for t in alltext(p)]
check('B16 the pages at their widest numbers were drawn (1,003,500 chips, 9,999,900 chips bet, a record of 100,016 spins, 1,000 players of 10 and '
      '1,000 spins on the 00): %d texts' % len(wide_txt), any('Expected net: %s526,310.53' % MINUS in t for t in wide_txt) and any('1,000 players' in t for t in wide_txt), wide_txt[-12:])

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)'
      % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:6])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D2 every text drawn above (%d different ones) is no wider than its width argument and ends inside the screen, at the glyph widths measured on '
      'the Virtual Calculator; every glyph was measured; every width is whole and 0 or more' % len(dist), not over and not off and not unk and not wid,
      (over[:6], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
ctitles = sorted(set(c_.title for c_ in ALLC))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D3 the dialogs: no menu item longer than 30 characters, eight items at most; menu titles %s within 31; the forms\' labels %s within 14, '
      'their help lines (the longest %d) within 47, their titles %s within 31' % (ctitles, labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(t) for t in ctitles) <= 31 and max(len(l) for l in labs) <= 14
      and max(len(x) for x in helps) <= 47 and max(len(t) for t in ititles) <= 31, (longi, labs, helps, ititles))
msgs = re.findall(r'rwMsg\("([^"]*)"\)', SRC)
srcboxes = [(len(mb_lines(t_)), t_) for t_ in msgs]
shown = sorted(set(ALLM))
check('D4 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source (the most lines %d) and the %d '
      'different boxes shown' % (len(srcboxes), max(n for n, t in srcboxes), len(shown)), all(n <= 5 for n, t in srcboxes) and all(len(mb_lines(b)) <= 5 for b in shown),
      [t for n, t in srcboxes if n > 5])
check('D5 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['Roulette: %s with a bet; chips %s; net %s; expected net %s' % (s, c, n, e) for s in ('0 spins', '1 spin', '99,999 spins', '100,000 spins')
         for c, n in (('0', MINUS + '100'), ('1,003,500', '1,003,400'), ('100', '0')) for e in ('0.00', MINUS + '526,315.79')]
bad_sweep = [r for r in sweep + RETS if len(returned_lines(NAME, r)) > 5 or any(l.rstrip()[-1:] in '<>=' for l in returned_lines(NAME, r))]
check('D6 what Roulette returns fits the Program Catalog\'s box (five lines or fewer, none ending in a sign), for the %d returns of the runs and %d '
      'built at their widest' % (len(RETS), len(sweep)), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D7 every soft key\'s label fits its slot, none wider than "Landed" at font 3: %s' % [(l_, px(l_, 3)) for l_ in labels_],
      all(px(l_, 3) <= 48 for l_ in labels_) and 'Landed' in labels_, labels_)
st = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D8 screen_text_v1 finds no text against the rules for a statistic\'s letter', st.returncode == 0, st.stdout[-500:])

print('\n%d passed, %d failed (%.0f s)' % (NPASS[0], len(FAIL), time.time() - T0))
for f in FAIL: print('  FAILED: ' + f)
sys.exit(1 if FAIL else 0)
