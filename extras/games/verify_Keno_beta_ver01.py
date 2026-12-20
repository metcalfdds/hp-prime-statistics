#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_Keno_beta_ver01.py -- checks Keno beta ver01 (17 Dec 2026), a bonus game just for fun, not one of the Statisticles:
pick 1 to 10 of 80 numbers, the house draws 20, and our own pay table pays; a page of the pay table as an expected value,
a histogram of the student's catches beside the hypergeometric probabilities, and a histogram of many players' nets with
the mean, the median and the 98th percentile.

Roger, 17 Dec 2026, 07:26 to 08:11 (the header of the program quotes him).

What it checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as Roulette's script.
  A  arithmetic: the pay table against extras/games/build/keno_model.py, keProb and keRet against exact fractions, keOdds,
     1,500 draws (20 different numbers, the pay, the record, the fit to the hypergeometric), the sampler of many players,
     and the numbers of the pages of many players and of the pay table worked out again.
  B  behaviour: taps on the board, the 11th spot, Quick, Clear, Draw with no spots, the settings with every Cancel and
     refusal, the seed, the record page, many players with Esc in the middle, the menu, the nine help pages, what the
     program returns, and the pages at their widest numbers.
  D  layout, as Roulette's script.

    python3 extras/games/verify_Keno_beta_ver01.py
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

PROG = os.path.join('extras', 'games', 'Keno_beta_ver01.txt')
NAME = 'Keno_beta_ver01'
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
    h.execute('keInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of Keno(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits, which leaves every page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('Keno()'); err = None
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
check('S1 the first line is the pragma, and the header names Keno beta ver01, Roger\'s words and the coin', lines[0] == '#pragma mode( separator(.,;) integer(h32) )'
      and 'KENO - beta ver01' in SRC and 'A casino with only a coin' in SRC and 'written new, from the rules' in SRC)
exp_body = SRC[SRC.index('EXPORT Keno()'):]
check('S2 the four Home settings are the first statement after the LOCAL lines of EXPORT Keno()',
      re.search(r'EXPORT Keno\(\)\nBEGIN\n  LOCAL [^\n]*\n  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;', SRC) is not None)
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
defs = [(m.start(), m.group(1)) for m in re.finditer(r'^(ke\w+)\(', SRC, re.M)]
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
check('S8 fleet_names_v2 over the main set, Sudoku, the showcase and Keno: 0 collisions (%s)' % (mcol.group(0) if mcol else '?'),
      mcol is not None and mcol.group(1) == '0', fn.stdout[-800:])
quoted = re.findall(r'"([^"]*)"', '\n'.join(l.split('//')[0] if not l.strip().startswith('//') else '' for l in lines))
bad_words = [q for q in quoted if re.search(r'\b(chances?|shares?)\b', q, re.I)]
check('S9 no quoted text says "chance" or "share" (%d texts)' % len(quoted), not bad_words, bad_words)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
sys.path.insert(0, os.path.join(HERE, 'build'))
import keno_model as KM  # noqa: E402
import random as _r
from math import comb as _comb


def cell(n):
    return (10 + 30 * ((n - 1) % 10) + 14, 22 + 17 * ((n - 1) // 10) + 7)


h = fresh()
pays = [L(x) for x in G(h, 'kePays')]
check('A1 the pay table in the program is keno_model.py\'s, for 1 to 10 spots and every number of catches',
      pays == [[float(KM.PAYS[k].get(c, 0)) for c in range(k + 1)] for k in range(1, 11)])
worst = max(abs(h.execute('keProb(%d, %d)' % (k, c)) - float(KM.p_catch(k, c))) / float(KM.p_catch(k, c)) for k in range(1, 11) for c in range(k + 1))
check('A2 keProb, the hypergeometric probability, agrees with the exact fractions for every k and c to a relative 1E-12 (worst %.1e)' % worst, worst < 1e-12)
worst = max(abs(h.execute('keRet(%d)' % k) - float(KM.ret(k))) for k in range(1, 11))
rets = [float(KM.ret(k)) for k in range(1, 11)]
check('A3 keRet, the chips that come back for a chip, agrees with the fractions (worst %.1e): from %.4f to %.4f, so the house keeps 25%% to 29%%' % (worst, min(rets), max(rets)),
      worst < 1e-12 and 0.705 < min(rets) and max(rets) < 0.755)
odds = [h.execute('keOdds(%r)' % p) for p in (0.2272, 0.0012, 1 / 1550.568, 1 / 8911711.18)]
check('A4 keOdds writes a probability as a percent, or as 1 in N: %s' % odds, odds == ['22.72%', '0.12%', '1 in 1,551', '1 in 8.9 million'])
h = fresh(seed=3)
setg(h, 'keBet', 2.0); setg(h, 'keChips', 1000.0)
h.execute('keQuick()')
picks = [i + 1 for i, x in enumerate(G(h, 'kePick')) if x == 1]
bad = []; caught = []
for g in range(600):
    ch0 = float(G(h, 'keChips')); setg(h, 'keChips', 1000.0); ch0 = 1000.0
    h.execute('keDraw()')
    dr = [i + 1 for i, x in enumerate(G(h, 'keDrawn')) if x == 1]
    c = len(set(dr) & set(picks)); caught.append(c)
    if len(dr) != 20 or float(G(h, 'keChips')) != ch0 - 2 + 2 * KM.PAYS[5].get(c, 0): bad.append((g, len(dr), c, G(h, 'keChips')))
rec = [int(x) for x in G(h, 'keRec')][44:50]
check('A5 Quick picks 5 numbers at random (%s); 600 draws each draw 20 different numbers of the 80, and pay the catches as the pay table says, '
      'for a bet of 2' % picks, len(picks) == 5 and not bad and rec == [caught.count(c) for c in range(6)], bad[:3])
obs = [caught.count(c) for c in range(6)]
pr = [float(KM.p_catch(5, c)) for c in range(6)]
obs2 = obs[:3] + [sum(obs[3:])]; pr2 = pr[:3] + [sum(pr[3:])]
x2 = sum((o - 600 * q) ** 2 / (600 * q) for o, q in zip(obs2, pr2))
check('A6 the catches of those 600 draws fit the hypergeometric distribution (chi-square %.2f with 3 df, p = %.3f)' % (x2, SS.chi2.sf(x2, 3)), SS.chi2.sf(x2, 3) > 0.001)
check('A7 the record counts 600 games and 1,200 chips bet, and the net the pay table expects is 1,200 times (return - 1) (%.2f)' % float(G(h, 'keExpT')),
      int(G(h, 'keGames')) == 600 and int(G(h, 'keBetT')) == 1200 and abs(float(G(h, 'keExpT')) - 1200 * (float(KM.ret(5)) - 1)) < 1e-6)
h = fresh(seed=41)
worst = 0
for k in range(1, 11):
    h.execute('keMakeCdf(%d)' % k)
    cdf = L(G(h, 'keCdf'))
    ref = [float(sum(KM.p_catch(k, c2) for c2 in range(c + 1))) for c in range(k + 1)]
    worst = max(worst, max(abs(a - b) for a, b in zip(cdf[:-1], ref[:-1])))
    if cdf[-1] != 1: worst = 1
setg(h, 'keK', 7.0); setg(h, 'keMP', 60.0); setg(h, 'keMG', 25.0)
st = h.rng.getstate()
h.execute('keManyRun()')
md = [int(x) for x in G(h, 'keMD')]
h.execute('keMakeCdf(7)'); cdf = L(G(h, 'keCdf'))
h.rng.setstate(st)
rep = []
for _ in range(60):
    n = -25
    for _ in range(25):
        u = h.rng.random(); c = next(i for i, x in enumerate(cdf) if x >= u); n += KM.PAYS[7].get(c, 0)
    rep.append(n)
check('A8 keMakeCdf builds the CDF of the catches for 1 to 10 spots within 1E-12 of the fractions (worst %.1e), its last value 1; and Many players '
      'takes each game\'s catches as the smallest c whose CDF reaches a random number: a replica with the same random numbers gives the same nets '
      'for 60 players of 25 games of 7 spots' % worst, worst < 1e-12 and md == rep, (md[:6], rep[:6]))
h = fresh(seed=7)
setg(h, 'keK', 5.0)
h.execute('keManyRun()'); h.execute('keManyDraw()')
mp = pages(h, 'keManyDraw')[0]
md = [float(x) for x in G(h, 'keMD')]
s_ = sorted(md); n_ = len(md)
med = s_[n_ // 2] if n_ % 2 else (s_[n_ // 2 - 1] + s_[n_ // 2]) / 2
m_ = sum(md) / n_; sd = (sum((x - m_) ** 2 for x in md) / (n_ - 1)) ** 0.5; hw = 1.959964 * sd / n_ ** 0.5
sg = lambda v, d=2: ('+%.*f' % (d, v)) if round(v, d) > 0 else (MINUS + '%.*f' % (d, -v)) if round(v, d) < 0 else '%.*f' % (d, 0)
e50 = 50 * (float(KM.ret(5)) - 1)
want = ['Average net %s; 95%% CI %s to %s' % (sg(m_), sg(m_ - hw), sg(m_ + hw)), 'Median net %s: half the players did worse.' % sg(med, 1),
        'Expected net %s (dashed); the CI %s it.' % (sg(e50), 'holds' if m_ - hw <= e50 <= m_ + hw else 'misses'),
        'Ahead: %d of 100 (%.1f%%).' % (sum(1 for x in md if x > 0), sum(1 for x in md if x > 0))]
check('A9 Many players (100 players of 50 games of 5 spots): the average net, its 95% CI, the median, the expected net and the players ahead, '
      'worked out again from the players\' nets', n_ == 100 and all(w in alltext(mp) for w in want), (alltext(mp), want))
import math
q = lambda f: s_[math.ceil(f * n_) - 1]
cap = math.floor(min(q(0.98), max(q(0.75) + 3 * (q(0.75) - q(0.25)), q(0.9))))
out = sum(1 for x in md if x > cap)
lab = [t for t in alltext(mp) if 'more up to' in t]
check('A10 the chart stops at the outer fence, Q3 + 3 IQR, kept from the 90th to the 98th percentile (%s), and says how many players are past it (%d): %s' % (cap, out, lab),
      (out == 0 and not lab) or (lab and ('and %d more up to %s' % (out, sg(max(md), 0))) in lab[0]))
h = fresh(seed=1)
setg(h, 'keK', 5.0)
h.execute('kePayPage()')
pp = [p for p in h.pages if p.func == 'kePgEnd'][0]
want = ['The pay table for 5 spots', 'Each chip bet comes back as %.4f chips, on average:' % float(KM.ret(5)),
        'would give back 1.0000, so the house keeps %.2f%%.' % (100 - 100 * float(KM.ret(5))), '500 for 1', '1 in 1,551', '18 for 1', '1.21%',
        'Any other catch pays nothing: %.2f%%.' % (100 * float(1 - sum(KM.p_catch(5, c) for c in KM.PAYS[5])))]
adds = sorted(float(t) for t in alltext(pp) if re.fullmatch(r'\d\.\d{4}', t))
wadd = sorted(round(float(KM.p_catch(5, c)) * v, 4) for c, v in KM.PAYS[5].items())
check('A11 the pay table page for 5 spots: each paying catch with its pay, its probability and what it adds (%s), the rest, and the return, '
      'worked out again' % adds, all(w in alltext(pp) for w in want) and adds == wadd, (alltext(pp), want, wadd))

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res, err = run(lambda h: (h.tap(*cell(1)), h.tap(*cell(80)), h.tap(*cell(45)), h.tap(*cell(45)), h.tap(*K1), h.tap(*cell(7)), h.tap(*K3), h.tap(*K1)), seed=4)
tb = pages(h, 'Keno')
check('B1 taps on the board pick 1, 80 and 45 and take 45 off; Draw plays 2 spots; a tap after the draw clears the draw and picks 7; Clear takes '
      'every spot off; Draw with no spots says to pick first', int(G(h, 'keGames')) == 1 and any('Spots 3 (up to 10)' in ' '.join(alltext(p)) or any(t.startswith('Spots 3') for t in alltext(p)) for p in tb)
      and any(t.startswith('Pick 1 to 10 numbers first') for p in tb for t in alltext(p)) and int(G(h, 'keK')) == 0 and not err, [alltext(p)[:1] for p in tb][-3:])
h, res, err = run(lambda h: ([h.tap(*cell(n)) for n in range(1, 12)],), seed=4)
check('B2 an 11th spot is refused with a note, and the spots stay 10', int(G(h, 'keK')) == 10 and any(t.startswith('10 spots at most') for p in pages(h, 'Keno') for t in alltext(p)) and not err)
h, res, err = run(lambda h: (h.tap(*K2), h.tap(*K1), h.tap(*K1), h.tap(*K2), h.tap(*K1)), seed=4)
res_ = [t for p in pages(h, 'Keno') for t in alltext(p) if t.startswith('You caught')]
check('B3 Quick with no spots picks 5; three draws each say what was caught and paid (%s)' % res_[-1:], int(G(h, 'keGames')) == 3 and int(G(h, 'keK')) == 5 and res_ and not err)
h, res, err = run(lambda h: (h.tap(*K6), h.choose(5), h.answer(CANCEL), h.tap(*K6), h.choose(5), h.answer([0, None]), h.tap(*K6), h.choose(5), h.answer([None, 0.5]),
                             h.tap(*K6), h.choose(5), h.answer([10, None]), h.tap(*K2), h.tap(*K1), h.tap(*K6), h.choose(5), h.answer([None, 42])), seed=4)
mb = [m.text for m in h.msgboxes]
check('B4 Settings: Cancel changes nothing; a bet of 0 and a seed of 0.5 are refused; a bet of 10 keeps the game; seed 42 starts a new game with a note',
      mb == ['The bet must be a whole number of chips from 1 to 100, so nothing was changed.', 'The seed must be a whole number from 0 to 9,999, so nothing was changed.']
      and int(G(h, 'keBet')) == 10 and int(G(h, 'keSeed')) == 42 and int(G(h, 'keGames')) == 0 and any('A new game with the new seed.' in alltext(p) for p in h.pages) and not err, mb)


def seeded(h):
    h.tap(*K6); h.choose(5); h.answer([None, 42])
    h.tap(*K2)
    for _ in range(4): h.tap(*K1)


h1, r1, e1 = run(seeded, seed=1); h2, r2, e2 = run(seeded, seed=2)
check('B5 the same seed (42) gives the same spots and draws on two runs whose own seeds differ', [int(x) for x in G(h1, 'keDrawn')] == [int(x) for x in G(h2, 'keDrawn')]
      and [int(x) for x in G(h1, 'kePick')] == [int(x) for x in G(h2, 'kePick')] and float(G(h1, 'keChips')) == float(G(h2, 'keChips')) and int(G(h1, 'keGames')) == 4)
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K5), h.press('Esc'), h.tap(*K6), h.tap(*K2), [h.tap(*K1) for _ in range(8)], h.tap(*K4), h.tap(*K6)), seed=4)
rp = pages(h, 'keRecDraw')
check('B6 Caught: with no games it says so; Help and Esc come back; after 8 games of 5 spots it draws them; Back goes back (%d pages)' % len(rp),
      len(rp) >= 3 and any(t.startswith('No games with 5 spots yet') for t in alltext(rp[0])) and any('Your catches with 5 spots: 8 games' in alltext(p) for p in rp) and not err)
recp = [p for p in rp if 'Your catches with 5 spots: 8 games' in alltext(p)][0]
rec = [int(x) for x in G(h, 'keRec')][44:50]
avgc = sum(c * n for c, n in enumerate(rec)) / 8
won = sum(n for c, n in enumerate(rec) if KM.PAYS[5].get(c, 0) > 0)
check('B7 the record page\'s average catches (%.2f against 5/4) and the games that paid (%d), worked out again from the counts' % (avgc, won),
      any(t.startswith('Your catches a game, on average: %.2f; expected 5/4 = 1.25.' % avgc) for t in alltext(recp))
      and any(t.startswith('Paid: %d of 8 games' % won) for t in alltext(recp)), alltext(recp))
h, res, err = run(lambda h: (h.tap(*K5), h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([19, None]), h.tap(*K2), h.answer([None, 501]),
                             h.tap(*K2), h.answer([500, 50]), h.tap(*K2), h.answer([200, 50]), h.tap(*K1), h.press('Enter'), h.tap(*K5), h.press('Esc'), h.tap(*K6)), seed=4)
mp = pages(h, 'keManyDraw'); mb = [m.text for m in h.msgboxes]
check('B8 Many: Cancel changes nothing; 19 players, 501 games and 500 times 50 are refused; 200 players of 50 games are played; Again and Enter; '
      'Help and Back (%d pages)' % len(mp), mb == ['The players must be a whole number from 20 to 500, so nothing was changed.',
      'Each player\'s games must be a whole number from 10 to 500, so nothing was changed.', 'The players times their games must be 10,000 or fewer, to keep the wait short, so nothing was changed.']
      and any('Many players: 200 players' in alltext(p) for p in mp) and len(mp) >= 4 and not err, (mb, [alltext(p)[:1] for p in mp]))
h, res, err = run(lambda h: (h.tap(*K5), h.tap(*K2), h.answer([500, 20]), h.press('Esc', anytime=True)), seed=4)
mk = int(G(h, 'keMK'))
check('B9 Esc in the middle of 500 players stops them after 20 or more, and the page counts the players who played (%d)' % mk,
      20 <= mk < 500 and any(('Many players: %d players' % mk) in alltext(p) for p in pages(h, 'keManyDraw')) and not err)
h, res, err = run(lambda h: (h.tap(*K6), h.choose(0), h.tap(*K6), h.choose(4), h.press('Esc'), h.tap(*K6), h.choose(2), h.press('Esc'), h.tap(*K6), h.choose(6),
                             h.tap(*K6), h.choose(1), h.press('Esc'), h.tap(*K6), h.choose(3), h.press('Esc'), h.tap(*K6), h.choose(7), h.press('Esc'), h.tap(*K6), h.choose(8)), seed=4)
check('B10 the menu: Esc closes it; Why (4); the pay table (2); Start a new game (6) with its note; Your catches (1); Many (3); Help (7); Quit (8) '
      'ends the program with its line', any('Why the casino comes out ahead' in alltext(p) for p in h.pages) and any('The pay table for 5 spots' in alltext(p) for p in h.pages)
      and any('A new game: 100 chips again.' in alltext(p) for p in h.pages) and bool(pages(h, 'keRecDraw')) and bool(pages(h, 'keManyDraw'))
      and res is not None and res.startswith('Keno: 0 games; chips 100') and not err, (res, err))
okh, hp_titles = True, []
for stop in range(1, 10):
    h, res, err = run(lambda h, s=stop: (h.tap(*K6), h.choose(7), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 9 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'kePgEnd' for t in alltext(p) if re.match(r'(Keno help )?\d/9:', t)]
    okh = okh and len(t_) == stop and not err
    hp_titles = t_
check('B11 the nine help pages, in order, each left by Esc: %s' % hp_titles, okh and len(hp_titles) == 9 and 'A casino with only a coin' in hp_titles[2]
      and 'Gosset and the brewery' in hp_titles[8])
h, res, err = run(lambda h: (h.press('Esc'),), seed=4)
check('B12 Esc on the table ends the program with its line (%r)' % res, res == 'Keno: 0 games; chips 100; net 0; expected net 0.00' and not err)
# the widest pages
h = fresh(seed=9)
setg(h, 'keChips', 1099999.0); setg(h, 'keBet', 100.0); setg(h, 'keGames', 99999.0); setg(h, 'keBetT', 9999900.0); setg(h, 'keExpT', -2919800.0)
setg(h, 'kePick', [1.0 if i in (80, 79, 78, 77, 76, 75, 74, 73, 72, 71) else 0.0 for i in range(1, 81)]); setg(h, 'keK', 10.0)
setg(h, 'keDrawn', [1.0 if i > 60 else 0.0 for i in range(1, 81)]); setg(h, 'keSt', 1)
setg(h, 'keRes', 'You caught 10 of 10: paid 10,000,000 for a bet of 100!'); setg(h, 'keResC', 0x008C3C)
setg(h, 'keNote', 'You broke the bank, 1,000,000 chips: a new game?')
h.execute('keTable()'); h.execute('BLIT_P(G0, 0, 0, G1)')
setg(h, 'keNote', ''); h.execute('keTable()'); h.execute('BLIT_P(G0, 0, 0, G1)')
for k in range(1, 11):
    setg(h, 'keK', float(k)); h.execute('kePayPage()')
setg(h, 'keRec', [9090.0] * 110); setg(h, 'keK', 10.0); h.execute('keRecDraw()')
for k, mp_, mg in ((10, 20, 500), (8, 500, 20), (1, 500, 20), (2, 20, 10)):
    setg(h, 'keK', float(k)); setg(h, 'keMP', float(mp_)); setg(h, 'keMG', float(mg))
    h.execute('keManyRun()'); h.execute('keManyDraw()')
h.execute('keWhy()')
wide_txt = [t for p in h.pages for t in alltext(p)]
check('B13 the pages at their widest numbers were drawn (1,099,999 chips, 9,999,900 chips bet, 10 spots all caught, every pay table, a record '
      'of 99,999 games, 20 players of 500 games of 10 spots): %d texts' % len(wide_txt), any('Chips 1,099,999   Bet 100' in t for t in wide_txt), wide_txt[-10:])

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
msgs = re.findall(r'keMsg\("([^"]*)"\)', SRC)
srcboxes = [(len(mb_lines(t_)), t_) for t_ in msgs]
shown = sorted(set(ALLM))
check('D4 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source (the most lines %d) and the %d '
      'different boxes shown' % (len(srcboxes), max(n for n, t in srcboxes), len(shown)), all(n <= 5 for n, t in srcboxes) and all(len(mb_lines(b)) <= 5 for b in shown),
      [t for n, t in srcboxes if n > 5])
check('D5 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['Keno: %s; chips %s; net %s; expected net %s' % (s, c, n, e) for s in ('0 games', '1 game', '99,999 games')
         for c, n in (('0', MINUS + '100'), ('1,099,999', '1,099,899'), ('100', '0')) for e in ('0.00', MINUS + '2,919,800.00')]
bad_sweep = [r for r in sweep + RETS if len(returned_lines(NAME, r)) > 5 or any(l.rstrip()[-1:] in '<>=' for l in returned_lines(NAME, r))]
check('D6 what Keno returns fits the Program Catalog\'s box (five lines or fewer, none ending in a sign), for the %d returns of the runs and %d '
      'built at their widest' % (len(RETS), len(sweep)), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D7 every soft key\'s label fits its slot, none wider than "Caught" at font 3: %s' % [(l_, px(l_, 3)) for l_ in labels_],
      all(px(l_, 3) <= 48 for l_ in labels_) and 'Caught' in labels_, labels_)
st = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D8 screen_text_v1 finds no text against the rules for a statistic\'s letter', st.returncode == 0, st.stdout[-500:])

print('\n%d passed, %d failed (%.0f s)' % (NPASS[0], len(FAIL), time.time() - T0))
for f in FAIL: print('  FAILED: ' + f)
sys.exit(1 if FAIL else 0)
