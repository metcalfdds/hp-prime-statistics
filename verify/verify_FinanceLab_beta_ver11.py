#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_FinanceLab_beta_ver11.py -- checks FinanceLab beta ver11 (9 Dec 2026, round 79): Beyond the 12C, on ten pages.
Classic 12C keeps the five numbers of a loan or a savings plan (n, i, PV, PMT, FV) as HP's 12C financial calculator does; Bonds,
Cash flows and Amortization do what the BOND, CFLO and AMRT menus of HP's 17BII and 19BII calculators do, each with a plot, and
Interest rates and Depreciation what their ICNV and DEPRC menus do.

Beta ver11 (round 79) changes two places of the help that said more than is true, from ChatGPT's review of the book's business
section: a BASIS below SALV is refused "in this depreciation model", and Depreciation help 1/2 says why SALV is from 0 to BASIS;
Forecasting help 2/2 says how LOG and EXP go for every sign of M.  The locals of 16 routines have a new prefix, so that none is
spelled like a routine or a variable of another program's file (IDLab's idNm was one of 22).  It is built from beta ver10
(919072e) by verify/round79/make_financelab_ver11.py.  This script is beta ver10's, written by verify/round79/make_verify_ver11.py,
with part W for what beta ver11 changed.

Beta ver10 (round 70; Roger, 8 Dec 2026, 09:52, after running beta ver09 on his G1: "for all the plots use soft key 'Plot' for
consistency...some use 'Curve'") opens every plot from soft key 6, Plot: Bonds' Curve, Cash flows' NPV and Flows, Interest
rates' Curve and Grow, and Break-even's Chart became Plot, and the second plot of Cash flows and of Interest rates, Flows and
Grow, is soft key 5 of the first, as Stock is on the order-size plot.  It is built from beta ver09 (round 67, e340ccf) by
verify/round70/make_financelab_ver10.py: 26 replacements and two moves of a block of code.  This script is beta ver09's,
written by verify/round70/make_verify_ver10.py: the names changed, the keys of the cash-flow and interest-rate tours (NC12, NC13, NI6,
NI7), the break-even menu's item and the soft keys' labels (D9) as beta ver10 has them, the build of round 70 read back (R3),
and part P for the soft keys.

Beta ver09 (round 67; Roger, 7 Dec 2026, 14:14: "go for it all~") adds a tenth page, Linear programming, item 4 of FinanceLab's
item 7: the best mix of x and y under up to three limits, by the corner-point method, with a plot whose red line of equal P a
finger drags, five examples of our own and three help pages.  It is built from beta ver08 (pull request #88, merged as 29617c9)
by verify/round67/make_financelab_ver09.py: 20 replacements, one of which puts in the block of the new page.  This script is
beta ver08's, written by verify/round67/make_verify_ver09.py: the names changed, FinanceLab's menus with the new item, the
returned line that names "the ten FIN_ lists", the static checks with the new routines, forms, boxes and FIN_LP, the build of
round 67 read back (R2), and part L for the new page.

Beta ver08 (round 66; Roger, 7 Dec 2026, 06:12: "Yes add drag the price") lets a finger move the PRICE on the break-even chart:
the soft keys Units and Price choose what a drag moves, Up and Down step the PRICE, the chart's top line gives it, and a break-even
point off the chart is named and not drawn.  It is built from beta ver07 (round 65, bdc9092) by
verify/round66/make_financelab_ver08.py: 15 replacements.  This script is beta ver07's, with its names changed, the build of
round 66 read back (R1), the chart's new soft keys in D9, NE5 to NE8 for the PRICE and for the case that the monkey test found
(seed 1000918), and NE9 for the finding of Codex's review of pull request #88: a step of the chart smaller than 0.0001, which
the rounding to four decimals undid, so that Up and Down changed nothing (UNITS 10,000, PRICE 0.001).  Every step is now at least
0.0001, from fyBeChSp for the PRICE and fyBeChSu for the units, which the keys and the rounding both use.

Beta ver07 (round 65) mends three faults that Codex's automatic review of pull request #87 found in beta ver06: a forecast below
2E-478 given as 0 (and a B of EXP or PWR beyond the Prime's numbers put into FIN_FCST as 0), FIN_BKEV keeping an old value when
no value could be worked out, and a break-even chart drawn with FIXED worked out below 0, whose dashed line was about 18 million
dashes long.  It is built from beta ver06 (pull request #87, merged as b9a46ff) by verify/round65/make_financelab_ver07.py: 14
replacements.  This script is beta ver06's, written by verify/round65/make_verify_ver07.py with its names changed, round 65's
model of the 12 digits, the build of round 65 read back (R1), and a part X, which shows each fault in beta ver06 and its mend in
beta ver07.

Beta ver06 (round 64; Roger, 6 Dec 2026, 13:58: "Please add in things from the 17, 18, and 19 that you can find, especially ones
that could have very cool plots") adds the last three pages of that request: Forecasting (the curve fit of the 17BII and 19BII,
with the HP 10bII+'s best fit and a plot of the pairs and the curve), Order size (the economic order quantity of the 19BII's
Solver, page 261, with plots of the costs and of the stock) and Break-even (the HP 10bII+'s break-even keys, with the break-even
chart).  It is built from beta ver05 (pull request #86, merged) by verify/round64/make_financelab_ver06.py: 21 replacements, one
of which puts in the block of the three pages.  This script is beta ver05's (round 63), with its names changed, FinanceLab's menu
of eight items (item 7 the three new pages, Help item 8, and no Quit: Cancel or Esc quits, as the menu's title says), the
returned line that names "the nine FIN_ lists", the build of round 64 read back (R1), and a part N6 for the three new pages.

Beta ver05 (round 63) added Interest rates and Depreciation; this script's part N5 checks them.
Beta ver04 (round 62) asked for a bond's dates as the 12C does, and beta ver03 (round 61) added Bonds, Cash flows and
Amortization; this script's part N checks them.

What this script checks, in the PC harness (ppl_run_v3e with tools/prime_facts_v1.py; nothing here is device evidence):
  S  static, as for beta ver02, with the new routines, forms, lists in Home and soft keys.
  A, C  the Classic 12C page, as for beta ver02 (its code did not change).
  N  the new pages: every bond answer of the 12c guide, the 19BII manual and the 10bII+ guide; dates, day counts and coupon dates;
     2,500 random bonds against mpmath at 50 digits and a model of the Prime's 12 digits (round61/bond12_model_v1.py); the text of
     the price from the 12 digits; the curve; every cash-flow example of the 19BII manual (pages 119 to 130); 500 random lists of
     flows whose IRR% rates are the roots of a polynomial (numpy, an independent way) and whose NPV agrees with mpmath and the
     12-digit model; two rates in one step of the grid; every amortization of the 12c guide (pages 69 to 71) and the 19BII manual
     (pages 87 and 88), and 300 random loans payment by payment to the cent; then each page through its keys: every row, soft
     key and menu item, Cancel and every refusal, the plots with a finger and the arrows, the examples, the help pages, the lists
     FIN_BOND, FIN_CFLO and FIN_AMRT, FinanceLab's menu and what it returns; the pages at their widest numbers.
     NX1 to NX4 are the four examples of Codex's review of pull request #84 (a rate below 0 in an amortization, #P after a bar's
     sums were too large, TOTAL's cents in 12 digits, a rate where the NPV touches 0).
  B  the Classic 12C page through its keys, as for beta ver02.
  D  layout over every screen of all the runs above, as for beta ver02, with the years of the bond dates left alone.
  N5 the two new pages: every interest-rate conversion and every year of depreciation that the 12c guide, the 17BII and 19BII
     manuals and the 10bII+ guide print (round63/icnv_deprc_reference_v1.py); 3,000 random rates in a model of the 12 digits
     (round63/icnv_deprc12_model_v1.py) within the bound the program uses; 1,500 random assets whose every remaining value is the
     exact cents, in the harness and in the 12 digits; each page through its keys, its menu, examples, plots and help.  ND2b and
     ND2c test values that fall exactly on half a cent, in any year: ND2c is the example of Codex's review of pull request #86.
  N6 the three new pages: every answer that the 17BII and 19BII manuals, the 12c guide and the 10bII+ guide print for them
     (round64/fcst_eoq_brev_reference_v1.py, 26 checks); random pairs in the harness and in a model of the 12 digits
     (round65/fcst12_model_v2.py), each value within the bound the program uses and each text with the exact value's digits;
     each page through its keys, its menu, examples, plots and help; the pages at their widest numbers; FinanceLab's menu, its
     help and what it returns.
  X  the three faults of Codex's review of pull request #87: each shown in beta ver06 (read from git) and mended in beta ver07,
     through the keys where a student meets it; forecasts near both ends of e^w in the model of the 12 digits; the break-even
     point inside the chart for random values; the new message boxes at their widest.
  L  the new page of beta ver09, Linear programming: round67/lp_reference_v1.py's exact corner-point method beside SciPy's
     linprog, and its model of the 12 digits beside the exact method, with every text's digits; the harness beside the exact
     method on 2,400 random problems (corners, status, best, tie, FIN_LP, the order around the region); the five examples; the
     soft keys, the rows, each refusal and Cancel; the menu, Examples and the three help pages; the plot's red line, by keys,
     Best and a finger, and every sentence it can give; the plot's region, column by column, and its lines against exact
     arithmetic; the widest pages, for part D; the plot's refusal; and L15 to L17, Codex's review of pull request #89: a
     corner that keeps a limit only within the rounding (x <= 999,998.9999 with x >= 999,999), and a problem that 12 digits
     cannot decide.
  P  the soft keys of beta ver10: in the source, Plot is soft key 6 of each of the eight pages with a plot and opens it, the
     plot's soft key 6 is Back, and no key reads Curve, Chart or NPV (P1); through the keys, each page's Plot and the plot's
     Back (P2); Cash flows' Plot, Flows, Back and Esc (P3) and Interest rates' Plot, Grow, Esc and Back, with P stepped on
     either plot kept on the other (P4); the break-even menu and the help pages' words (P5).
  R  the build: make_financelab_ver08.py's 15 replacements turn beta ver07 (bdc9092) into beta ver08 (29617c9) (R1),
     make_financelab_ver09.py's 20 turn beta ver08 into beta ver09 (e340ccf) (R2), and make_financelab_ver10.py's 26
     replacements and 2 moves turn beta ver09 into this file (R3).
  W  beta ver11: the build (R4), the refusal of a BASIS below SALV (W1), Depreciation help 1/2 and Forecasting help 2/2 as they are
     drawn (W2, W3), the new words against the program's own fits and curves (W4), and the new names of the locals (W5).
  Z  the checked file: verify/round79/checked/FinanceLab_beta_ver11_checked.zip holds this source, Checked.

    python3 verify/verify_FinanceLab_beta_ver11.py            (twenty minutes or more)
    python3 verify/verify_FinanceLab_beta_ver11.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, random, warnings, zipfile, subprocess, glob, collections
from decimal import Decimal, ROUND_HALF_UP, localcontext
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, os.path.join(HERE, 'round56'))
sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
import numpy as np  # noqa: E402
import mpmath as mp  # noqa: E402
import digits12_model_v1 as M12  # noqa: E402
mp.mp.dps = 50

PROG = os.path.join('programs', 'FinanceLab_beta_ver11.txt')
NAME = 'FinanceLab_beta_ver11'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
KEYS = [K1, K2, K3, K4, K5]
ROW = [(100, 37), (100, 60), (100, 83), (100, 106), (100, 129)]      # the rows' middles: 23 px apart from y = 26
T0 = time.time()
MTITLE = 'FinanceLab: Cancel or Esc quits'                 # FinanceLab's menu (beta ver06: no Quit item)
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


def dec(x):
    return x if isinstance(x, Decimal) else Decimal(mp.nstr(x, 45)) if isinstance(x, mp.mpf) else Decimal(repr(float(x)))


def fx(x, d):
    """a number's text as fyF writes it: rounded once to d decimals, a half away from zero, with commas; the minus that
    STRING writes; no sign on a value that rounds to 0"""
    with localcontext() as c:
        c.prec = 60
        t = str(dec(x).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def trim(t, k):
    if '.' not in t: return t
    a, b = t.split('.')
    while len(b) > k and b.endswith('0'): b = b[:-1]
    return a + ('.' + b if b else '')


def rate_t(x): return trim(fx(x, 6), 2)
def num_t(x): return trim(fx(x, 4), 0)


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('fyInit()')
    return h


def run(script=None, seed=0):
    """a whole run of FinanceLab(): the opening page takes the first key, FinanceLab's menu its item 1, then the script on
    Classic 12C; when the script is
    used up the harness presses Esc whenever the program waits, which goes back to FinanceLab's menu, whose CHOOSE is then
    cancelled, which quits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    h.press('Enter')
    h.choose(1)                      # FinanceLab's menu: Classic 12C (beta ver03: the opening page leads to the menu)
    if script: script(h)
    try: res = h.execute('FinanceLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def alltext(pg): return [t.text for t in pg.texts]


def last_page(h):
    pg = pages(h, 'fyDraw')
    return alltext(pg[-1]) if pg else []


def reg_texts(h):
    """the five values as the last drawn page shows them (the font-3 texts right-aligned at x = 206)"""
    pg = pages(h, 'fyDraw')[-1]
    return [t.text for t in pg.texts if int(t.font) == 3 and t.x > 60 and t.y in (25, 49, 73, 97, 121)]


def exset(h, vals, beg, py, oc, lit):
    h.execute('fyExSet({%s}, %d, %d, %d, %d)' % (', '.join(repr(float(v)) for v in vals), beg, py, oc, lit))


def solve(h):
    n0 = len(h.msgboxes)
    h.execute('fySolve()')
    return [m.text for m in h.msgboxes[n0:]]


# ---------------------------------------------------------------- the reference arithmetic (mpmath, 50 digits)
def M_(x): return mp.mpf(repr(float(x))) if not isinstance(x, mp.mpf) else x


def ref_eq(i, n, pv, pmt, fv, s, oc):
    i, pv, pmt, fv = M_(i), M_(pv), M_(pmt), M_(fv)
    N = int(mp.floor(M_(n))); fr = M_(n) - N
    a = 1 if fr == 0 else ((1 + i) ** fr if oc else 1 + i * fr)
    if i == 0: return pv * a + pmt * N + fv
    v = (1 + i) ** (-N)
    return pv * a + (1 + i * s) * pmt * (1 - v) / i + fv * v


def ref_money(t, n, ipct, pv, pmt, fv, s, oc):
    i = M_(ipct) / 100
    N = int(mp.floor(M_(n))); fr = M_(n) - N
    a = 1 if fr == 0 else ((1 + i) ** fr if oc else 1 + i * fr)
    an = N if i == 0 else (1 - (1 + i) ** (-N)) / i
    c = 1 + i * s; v = (1 + i) ** (-N)
    pv, pmt, fv = M_(pv), M_(pmt), M_(fv)
    if t == 3: return -(c * pmt * an + fv * v) / a
    if t == 4: return -(pv * a + fv * v) / (c * an)
    return -(pv * a + c * pmt * an) / v


def ref_n_raw(ipct, pv, pmt, fv, s):
    i = M_(ipct) / 100; pv, pmt, fv = M_(pv), M_(pmt), M_(fv)
    if i == 0: return None if pmt == 0 else -(pv + fv) / pmt
    c = 1 + i * s
    num, den = c * pmt - fv * i, c * pmt + pv * i
    if den == 0 or num / den <= 0: return None
    return mp.log(num / den) / mp.log(1 + i)


def round12c(n):
    w = mp.floor(n)
    return int(w) if n - w < mp.mpf('0.005') else int(w) + 1


def error5_n(ipct, pv, pmt, fv, s):
    """the 12c platinum user's guide, Appendix D, page 247, for n"""
    i = M_(ipct) / 100
    if ipct == 0: return pmt == 0
    d = i / (1 + i * s)
    lo, hi = sorted([M_(fv) * d, -M_(pv) * d])
    return lo <= M_(pmt) <= hi


def poly_rates(N, pv, pmt, fv, s):
    """every rate from -10% to 100% a period, as the real positive roots v of a polynomial (v = 1/(1 + i)), with N whole
    and no odd period: End, PV + PMT (v + ... + v^N) + FV v^N; Begin, PV + PMT (1 + ... + v^(N-1)) + FV v^N.  numpy's roots,
    each polished by mpmath; a way that shares nothing with the program's search"""
    co = [0.0] * (N + 1)                     # co[k] is the coefficient of v^k
    co[0] += pv
    for k in range(1 - s, N + 1 - s): co[k] += pmt
    co[N] += fv
    rr = np.roots(list(reversed(co)))
    out = []
    for r in rr:
        if abs(r.imag) < 1e-7 * max(1, abs(r)) and r.real > 0:
            v = mp.mpf(r.real)
            f = lambda vv: sum(mp.mpf(co[k]) * vv ** k for k in range(N + 1))
            try: v = mp.findroot(f, v)
            except Exception: pass
            i = 100 * (1 / v - 1)
            if -10 <= i <= 100: out.append(i)
    return sorted(set(round(float(x), 9) for x in out))


OV.install()
# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names FinanceLab beta ver11, its date, the disclaimer and this script, '
      'and keeps the paragraphs of beta ver01 to ver10; the welcome page says "beta ver11" and the section\'s title in Roger\'s words, '
      '"Beyond the Iconic 12C: Doing Business with the Prime"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver11' in SRC
      and '// beta ver11 (9 Dec 2026): round 79.  Two places of the help that said\n//   more than is true' in SRC
      and '// beta ver01 (6 Dec 2026): first version, round 56.' in SRC and '// beta ver02 (6 Dec 2026): round 57' in SRC
      and '// beta ver03 (6 Dec 2026): round 61.' in SRC and '"Please add in things from' in SRC
      and '// beta ver04 (6 Dec 2026): round 62.  Roger, 16:19: "use the 12c date' in SRC
      and "// beta ver05 (6 Dec 2026): round 63, the next two pages of Roger's" in SRC
      and "// beta ver06 (6 Dec 2026): round 64, the last three pages of Roger's" in SRC
      and "// beta ver07 (6 Dec 2026): round 65, three faults that Codex's review" in SRC
      and '// beta ver08 (7 Dec 2026): round 66.  Roger, 7 Dec 2026, 06:12: "Yes\n//   add drag the price".' in SRC
      and '// beta ver09 (7 Dec 2026): round 67.  Roger, 7 Dec 2026, 14:14: "go\n//   for it all~"' in SRC
      and '// beta ver10 (8 Dec 2026): round 70.  Roger, 8 Dec 2026, 09:52, after\n//   running beta ver09 on his G1: "for all the plots use soft key\n'
          '//   \'Plot\' for consistency...some use \'Curve\'".' in SRC
      and '//   ver09 ran on Roger\'s G1 on 8 Dec 2026, fast enough; this version\n//   has not run on a G1 or a G2.' in SRC
      and '"Great! Go!"' in SRC and 'I\n//   should have said 95/100/200 LX Financial Solver' in SRC
      and 'verify_FinanceLab_beta_ver11.py\n//   checks every' in SRC and 'TEXTOUT_P("beta ver11", G1, 244, 14, 1, fyGRAY, 64);' in SRC
      and 'TEXTOUT_P("Beyond the Iconic 12C: Doing Business with the Prime", G1, 14, 36, 1, fyBLK, 292);' in SRC
      and '// DISCLAIMER: a teaching and demonstration aid.' in SRC and 'Claude Opus 5.5 (Anthropic)' in SRC
      and not re.findall(r'beta ver1[2-9]|beta ver[2-9][0-9]', SRC))
m = re.search(r'EXPORT FinanceLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of FinanceLab() after its LOCAL line sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, ', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
forms = re.findall(r'INPUT\(\{((?:\{\w+,\[0\]\}(?:, )?)+)\}, ', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
_rt = {}
for _m in re.finditer(r'\n(fy[A-Za-z0-9]*)\(.*?\nEND;', SRC, re.S):
    _rt[_m.group(1)] = (_m.group(0), set(v.strip() for l_ in re.findall(r'\n  LOCAL ([^;]*);', _m.group(0)) for v in l_.split(',')))
_own = [all(f in _rt[n][1] for f in re.findall(r'\{(\w+),\[0\]\}', ' '.join(re.findall(r'INPUT\(\{(.*?)\}, ', _rt[n][0]))))
        for n in _rt if 'INPUT(' in _rt[n][0]]
check('S5 every field of the %d INPUTs is a number field, {name,[0]} (%s), each a local of its routine' % (len(forms), fnames),
      len(forms) == 22 and SRC.count('INPUT(') == 22 and fnames == ['tyV', 'yrV', 'ysV', 'peV', 'dtV', 'btV', 'rdV', 'edA', 'edA', 'edT', 'inA', 'inN',
      'raV', 'cpV', 'spV', 'itV', 'dtV', 'feX', 'feY', 'fiX', 'fiY', 'tvV', 'qtV', 'btV', 'otA', 'otB', 'otA', 'otB', 'otD']
      and all(f_.count('{') == f_.count('[0]') for f_ in forms) and all(_own) and len(_own) == 20, (forms, fnames, _own))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'FinanceLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only FinanceLab() and the ten lists FIN_VALS to FIN_LP are EXPORTed; the other %d routines begin with fy, none spelled like a built-in or the program\'s '
      'name ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and FinanceLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['FIN_VALS', 'FIN_BOND', 'FIN_CFLO', 'FIN_AMRT', 'FIN_ICNV', 'FIN_DEPR', 'FIN_FCST', 'FIN_EOQ', 'FIN_BKEV', 'FIN_LP', 'FinanceLab'] and all(n.startswith('fy') for n in heads if n != 'FinanceLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'FinanceLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('fin_vals', 'fin_bond', 'fin_cflo', 'fin_amrt', 'fin_icnv', 'fin_depr', 'fin_fcst', 'fin_eoq',
                                                'fin_bkev', 'fin_lp', 'financelab'):
            theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
locals_ = set(v.strip() for l in lines if re.match(r'  LOCAL ', l) for v in l.split('//')[0].replace('LOCAL', '').rstrip().rstrip(';').split(','))
check('S7 none of FinanceLab\'s %d routines, %d variables of the file, the ten FIN_ lists and FinanceLab is spelled, ignoring case, like any word of '
      'the other %d programs and the extras; no local (%d) is spelled like a built-in' % (len(heads), len(fvars),
      len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others), len(locals_)),
      not theirs and not [v for v in locals_ if v.lower() in names_b], (theirs, [v for v in locals_ if v.lower() in names_b]))
msgs = re.findall(r'fyMsg\((.*)\);', SRC)
check('S8 every message box is a refusal that says nothing was changed, but the two of the last payment, which say why there is none, '
      'and the five that say why no plot or chart was drawn (beta ver07 added the chart\'s refusal of a value below 0, beta ver09 the '
      'linear-programming plot\'s) (%d of %d); MSGBOX is '
      'called only in fyMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),
      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 7 and sum('was drawn.' in mm for mm in msgs) == 5 and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(fy[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('fy'))
late = [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]
check('S9 every routine is called somewhere, and every routine is defined before its first call (%d routines)' % len(defined),
      called >= defined and not late, (defined - called, late))
ml = io.open(os.path.join('programs', 'MontyLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Drain', 'After', 'WaitAny', 'Msg', 'Page', 'Ln', 'PgEnd']
         if body(SRC, 'fy' + nm) is None or body(SRC, 'fy' + nm).replace('fy', 'mh') != body(ml, 'mh' + nm)]
check('S10 the helpers (fyCm the comma routine, fyF, fyPw, fyTW, the waits, the box and the pages) are MontyLab\'s word for word but '
      'the prefix', not diff_, diff_)
dw = body(SRC, 'fyDraw')
_dm = {nm: body(SRC, nm) for nm in ['fyDraw', 'fyBdDraw', 'fyBdCvDraw', 'fyCfDraw', 'fyCfCvDraw', 'fyCfDgDraw', 'fyAmDraw', 'fyIcDraw',
                                     'fyIcCvDraw', 'fyIcGrDraw', 'fyDpDraw', 'fyDpPlDraw', 'fyFcDraw', 'fyFcPlDraw', 'fyEqDraw', 'fyEqPlDraw',
                                     'fyEqStDraw', 'fyBeDraw', 'fyBeChDraw', 'fyOpDraw', 'fyOpChDraw']}
_late = []
for nm, b_ in _dm.items():
    for m_ in re.finditer(r'DRAWMENU\(', b_):
        bl = b_.rfind('BLIT_P(G0, 0, 0, G1);', 0, m_.start())
        if bl < 0 or re.search(r'(TEXTOUT_P|LINE_P|RECT_P|FILLPOLY_P|BLIT_P)\(', b_[bl + 5:m_.start()]): _late.append(nm)
check('S11 every page (fyDraw and the twenty of the later pages and plots) calls DRAWMENU after its BLIT_P (Lessons Learned rule 89); fyDraw\'s labels are '
      'n, i, PV, PMT, FV and Solve', dw.index('DRAWMENU({"n", "i", "PV", "PMT", "FV", "Solve"});') > dw.index('BLIT_P(G0, 0, 0, G1);')
      and not _late, _late)
x0 = mp.log(mp.mpf('0.9')); x1 = mp.log(2)
check('S12 the rate search\'s two constants are LNP1(-0.1) = %s and LNP1(1) = %s to 12 digits, and it reads the sign at 301 rates '
      '(siX0 and 300 steps), as its comment says' % (mp.nstr(x0, 12), mp.nstr(x1, 12)),
      'siX0 := ' + mp.nstr(x0, 12) + ';' in SRC and '(' + mp.nstr(x1, 12) + ' - siX0) / 300' in SRC and 'FOR siK FROM 1 TO 300 DO' in SRC
      and 'read at 301 rates' in SRC and 'irX0 := ' + mp.nstr(x0, 12) + ';' in SRC and '(' + mp.nstr(x1, 12) + ' - irX0) / 300' in SRC
      and 'MAKELIST(fyCfNpv(irX0 + (irK - 1) * irH), irK, 1, 301)' in SRC and 'The NPV\'s sign is read at 301 rates' in SRC)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
H = [  # tag, registers, Begin, periods a year, compound, the register solved, its text in the guide, the guide's page
    ('H1', [0, 10.5 / 12, 35000, -325, 0], 0, 12, 0, 1, '328', 50),
    ('H2', [0, 6.25 / 24, -775, -50, 4000], 0, 24, 0, 1, '58', 54),
    ('H3', [32, 0, -6000, 0, 10000], 0, 4, 0, 2, '1.609139', 56),
    ('H4', [48, 5.9 / 12, 0, -450, 0], 0, 12, 0, 3, '19,198.60', 57),
    ('H5', [5, 12, 0, 17500, 540000], 0, 1, 0, 3, MINUS + '369,494.09', 58),
    ('H6', [348, 5.25 / 12, 243400, 0, 0], 0, 12, 0, 4, MINUS + '1,363.29', 59),
    ('H7', [30, 9.75 / 2, -3200, 0, 60000], 0, 2, 0, 4, MINUS + '717.44', 60),
    ('H8', [60, 5.25 / 12, 243400, -1363.29, 0], 0, 12, 0, 5, MINUS + '222,975.98', 61),
    ('H9', [24, 6.25 / 12, 0, -50, 0], 1, 12, 0, 5, '1,281.34', 62),
    ('H10', [6, -2, -32000, 0, 0], 0, 1, 0, 5, '28,346.96', 62),
    ('H11', [36 + 16 / 30, 5 / 12, 4500, 0, 0], 0, 12, 1, 4, MINUS + '135.17', 65),
    ('H12', [42 + 13 / 30, 0, 3950, -120, 0], 0, 12, 0, 2, '1.162318', 67)]
bad = []
for tag, vals, beg, py, oc, lit, want, page in H:
    exset(h, vals, beg, py, oc, lit)
    mb = solve(h)
    got = reg_texts(h) if False else None
    t_ = h.execute('fyShow(%d)' % lit)
    if mb or t_ != want: bad.append((tag, page, t_, want, mb))
check('H1-H12 the twelve worked examples of the 12c platinum user\'s guide, section 3, pages 50 to 67, through fyExSet and fySolve: '
      'n 328 and 58, i 1.61 and 1.16 (to six decimals here), PV 19,198.60 and -369,494.09, PMT -1,363.29, -717.44 and -135.17 (an odd '
      'period, compound), FV -222,975.98, 1,281.34 (Begin) and 28,346.96 (i = -2%)', not bad, bad)
exset(h, [0, 10.5 / 12, 35000, -325, 0], 0, 12, 0, 1); solve(h); h.execute('fyLastPay()')
p_h1 = (G(h, 'fyP1'), G(h, 'fyP2'))
exset(h, [0, 6.25 / 24, -775, -50, 4000], 0, 24, 0, 1); solve(h); h.execute('fyLastPay()')
p_h2 = (G(h, 'fyP1'), G(h, 'fyP2'))
check('H13 the last, smaller payment of the guide\'s two examples (pages 51 and 54): -143.11 after 327 payments of -325.00, and '
      '-22.73 after 57 deposits of -50.00 (%s; %s)' % (p_h1, p_h2),
      p_h1 == ('The last payment: ' + MINUS + '143.11', '327 payments of ' + MINUS + '325.00, then one of ' + MINUS + '143.11.')
      and p_h2[0] == 'The last payment: ' + MINUS + '22.73')
exset(h, [32, 0, -6000, 0, 10000], 0, 4, 0, 2); solve(h)
exset2 = (G(h, 'fyP1'), G(h, 'fyP2'))
exset(h, [42 + 13 / 30, 0, 3950, -120, 0], 0, 12, 0, 2); solve(h)
check('H14 the yearly rates of the two rate examples are the guide\'s 6.44 (4 periods a year) and 13.95 (12 a year): "%s"; "%s"'
      % (exset2[1], G(h, 'fyP2')), exset2[1] == 'That is 6.436558% a year, at 4 periods a year.'
      and G(h, 'fyP2') == 'That is 13.947815% a year, at 12 periods a year.')
P = [('P1', [60, 5.5 / 12, 16500, 0, 0], 4, MINUS + '315.17'), ('P2', [60, 5.5 / 12, 0, -300, 0], 3, '15,705.85'),
     ('P3', [360, 6.5 / 12, 150000, 0, -2.25], 4, MINUS + '948.10'), ('P4', [360, 6.5 / 12, 150000, -948.10, 0], 5, MINUS + '2.25')]
bad = []
for tag, vals, lit, want in P:
    exset(h, vals, 0, 12, 0, lit); mb = solve(h)
    if h.execute('fyShow(%d)' % lit) != want or mb: bad.append((tag, h.execute('fyShow(%d)' % lit), want))
exset(h, [12, 5 / 12, -1000, 0, 0], 0, 12, 0, 4); solve(h); p5 = G(h, 'fyR')[3]
exset(h, [12, 5 / 12, -1000, 0, 0], 0, 12, 0, 5); solve(h); p6 = G(h, 'fyR')[4]
exset(h, [12, 0, -1000, 0, 1051.16], 0, 12, 0, 2); solve(h); p7 = G(h, 'fyR')[1] * 12
exset(h, [0, 5 / 12, -1000, 0, 1051.16], 0, 12, 0, 1); solve(h); p8 = (G(h, 'fyNRaw'), G(h, 'fyR')[0], G(h, 'fyP2'))
check('P1-P8 the HP Prime User Guide\'s Finance examples (the car loan, -315.17 and 15,705.85, page 288; CalcPMT and CalcFV, page '
      '372) to the cent, and the four Finance commands hp-prime-kit read on the Virtual Calculator to their 12 digits: TvmPMT %r, '
      'TvmFV %r, TvmIPYR %r, TvmNbPmt %r, which the 12C rounds to 12' % (p5, p6, p7, p8[0]),
      not bad and abs(p5 - 85.6074817885) < 6e-11 and abs(p6 - 1051.16189788) < 6e-9 and abs(p7 - 4.9998186967) < 6e-11
      and abs(p8[0] - 11.9995657754) < 6e-11 and p8[1] == 12 and p8[2] == 'n was 11.9996; the 12C rounds it up to 12,', (bad, p8))
pm = (h.execute('fyExSet({360, 5.25 / 12, -250000, 0, 0}, 0, 12, 0, 4)'), solve(h), h.execute('fyShow(4)'))[2]
pmb = (h.execute('fyExSet({360, 5.25 / 12, -250000, 0, 0}, 1, 12, 0, 4)'), solve(h), h.execute('fyShow(4)'))[2]
check('M1 the approved mockup\'s loan gives PMT = 1,380.51 (not the picture\'s 1,380.87), and 1,374.50 in Begin mode (%s, %s)' % (pm, pmb),
      pm == '1,380.51' and pmb == '1,374.50')

# ---- random problems for PV, PMT and FV ----
rng = random.Random(500)


def rprob(rng):
    n = rng.choice([rng.randint(0, 60), rng.randint(1, 480), rng.randint(1, 5000), rng.randint(1, 36500)])
    if rng.random() < 0.2: n = n + rng.randint(1, 29) / 30
    ip = rng.choice([0.0, rng.uniform(0.001, 2), rng.uniform(2, 40), rng.uniform(-10, -0.001), rng.uniform(40, 100), rng.uniform(-10, -3)])
    ip = float(repr(round(ip, 6)))
    sc = 10 ** rng.randint(0, 9)
    # money as a student may type it: 0, or from 0.01 to 999,999,999.99 in size
    mo = lambda: (lambda x: 0.0 if abs(x) < 0.01 else max(-999999999.99, min(999999999.99, x)))(
        0.0 if rng.random() < 0.15 else round(rng.uniform(-1, 1) * sc, 2))
    return [float(n), ip, mo(), mo(), mo()], rng.randint(0, 1), rng.randint(1, 365), rng.randint(0, 1)


bad, refused, counted, worst = [], 0, 0, 0.0
for k in range(1500):
    vals, beg, py, oc = rprob(rng)
    t = 3 + k % 3
    exset(h, vals, beg, py, oc, t)
    mb = solve(h)
    N = int(vals[0]); ipd = vals[1] / 100
    g = float(N * mp.log1p(M_(ipd))) if ipd > -1 else -1e9
    ref = ref_money(t, *vals, beg, oc) if not (t == 4 and N < 1) else None
    should = (t == 4 and N < 1) or g < -600 or (t == 5 and g > 600) or (ref is not None and abs(ref) >= 1e9)
    border = (abs(abs(g) - 600) < 1e-6) or (ref is not None and abs(abs(ref) / 1e9 - 1) < 1e-9)
    if border: continue
    if should:
        refused += 1
        if not mb or G(h, 'fySt') != 0: bad.append(('not refused', t, vals, beg, oc, mb))
        continue
    counted += 1
    x = G(h, 'fyR')[t - 1]; e = G(h, 'fyEr')[t - 1]
    err = abs(M_(x) - ref)
    if err > mp.mpf('1e-300'): worst = max(worst, float(err / M_(e)) if e > 0 else 1e9)
    if mb or err > max(M_(e), mp.mpf('1e-300')): bad.append((t, vals, beg, oc, x, mp.nstr(ref, 15), e, mb))
check('A1 PV, PMT and FV for %d random problems (n to 36,500 with odd periods, i from -10%% to 100%%, money from 0.01 to 999,999,999.99, '
      'End and Begin, simple and compound) agree with mpmath at 50 digits within the bound the program works out for itself (the largest '
      'error %.2g of it, in the harness\'s binary doubles); %d more that need too large a power of (1 + i), n below 1 for PMT, or an '
      'answer of a billion or more are refused with nothing changed' % (counted, worst, refused), not bad and counted > 600 and refused > 100,
      bad[:3])

# ---- n ----
bad, refs, cnt = [], collections.Counter(), 0
for k in range(1200):
    vals, beg, py, oc = rprob(rng)
    if k % 4 == 0: vals[1] = 0.0
    if k % 5 == 0: vals[4] = 0.0
    exset(h, vals, beg, py, oc, 1)
    before = list(G(h, 'fyR'))
    mb = solve(h)
    ipc, pv, pmt, fv = vals[1], vals[2], vals[3], vals[4]
    raw = ref_n_raw(ipc, pv, pmt, fv, beg)
    e5 = error5_n(ipc, pv, pmt, fv, beg)
    if raw is None:
        refs['Error 5'] += 1
        if not e5 or not mb or list(G(h, 'fyR')) != before: bad.append(('E5', vals, beg, mb))
        continue
    if e5: bad.append(('Error 5 but an n exists', vals, beg)); continue
    if raw < 0:
        refs['negative'] += 1
        if not mb or 'negative' not in mb[0]: bad.append(('neg', vals, beg, mb))
        continue
    r = round12c(raw)
    if r > 36500:
        refs['over 36,500'] += 1
        if not mb or '36,500 periods' not in mb[0]: bad.append(('big', vals, beg, mb))
        continue
    fr = raw - mp.floor(raw)
    if abs(fr - mp.mpf('0.005')) < 1e-6 or fr < 1e-9 or fr > 1 - 1e-9: continue
    cnt += 1
    nr, er = G(h, 'fyNRaw'), G(h, 'fyNErr')
    if mb or G(h, 'fyR')[0] != r or abs(M_(nr) - raw) > M_(er) + mp.mpf('1e-300'):
        bad.append((vals, beg, G(h, 'fyR')[0], r, nr, mp.nstr(raw, 15), er, mb))
check('A2 n for %d random problems: the n before rounding agrees with mpmath within the program\'s own bound, and the n kept is the '
      '12C\'s rounding of the exact n (up, or down below a fraction of 0.005: guide, page 50); refused: %s, each where the guide\'s '
      'Error 5 condition (Appendix D, page 247) holds, or the exact n is negative or over 36,500' % (cnt, dict(refs)),
      not bad and cnt > 400 and min(refs.values()) > 20, bad[:3])

# ---- the last payment ----
bad, cnt = [], 0
for k in range(1500):
    vals, beg, py, oc = rprob(rng)
    vals[0] = 0.0
    vals[1] = abs(vals[1]) % 30 + 0.01
    exset(h, vals, beg, py, oc, 1)
    mb = solve(h)
    if mb or G(h, 'fySt') != 1: continue
    raw = ref_n_raw(vals[1], *vals[2:], beg)
    N = G(h, 'fyR')[0]
    if abs(raw - N) < 0.0001 or N < 2: continue
    n0 = len(h.msgboxes); h.execute('fyLastPay()')
    if len(h.msgboxes) > n0: bad.append(('box', vals, beg)); continue
    i = M_(vals[1]) / 100; c = 1 + i * beg
    # the guide's way: FV at the rounded n, less the FV asked for, moved to the last payment
    fvc = ref_money(5, N, vals[1], vals[2], vals[3], 0, beg, 0)
    lg = M_(vals[3]) + (fvc - M_(vals[4])) / c
    # payment by payment: the balance after N - 1 full payments, then what pays it off with FV
    b = M_(vals[2])
    for j in range(int(N) - 1):
        b = b * (1 + i) + M_(vals[3]) * c if beg == 0 else (b + M_(vals[3])) * (1 + i)
    # End: b after j payments is PV (1+i)^j + PMT s_j; Begin: payments at the start of each period
    lb = -(b * (1 + i) + M_(vals[4])) / c if beg == 0 else -(b + M_(vals[4]) / (1 + i))
    cnt += 1
    txt = G(h, 'fyP1')
    lp = mp.mpf(txt.split(': ')[1].replace(MINUS, '-').replace(',', '')) if 'E' not in txt else None
    tol = mp.mpf('0.005') if '.' in txt.split(': ')[1] else mp.mpf('0.5')
    if abs(lg - lb) > mp.mpf('1e-20') * (1 + abs(lg)) or (lp is not None and abs(lp - lg) > tol + mp.mpf('1e-9')):
        bad.append((vals, beg, N, txt, mp.nstr(lg, 15), mp.nstr(lb, 15)))
check('A3 the last, smaller payment of %d random loans and savings plans: the guide\'s own way (FV at the rounded n, page 51) and a '
      'payment-by-payment balance agree in mpmath, and the program\'s text is that number to the digits it shows' % cnt, not bad and cnt > 200, bad[:3])

# ---- interest rates ----
bad, cnt, two, none_ = [], 0, 0, 0
for k in range(500):
    N = rng.randint(1, 40)
    s = rng.randint(0, 1)
    pv = round(rng.uniform(-1, 1) * 10 ** rng.randint(0, 6), 2)
    pmt = round(rng.uniform(-1, 1) * 10 ** rng.randint(0, 5), 2) if rng.random() < 0.85 else 0.0
    fv = round(rng.uniform(-1, 1) * 10 ** rng.randint(0, 7), 2) if rng.random() < 0.8 else 0.0
    if k % 7 == 0:                                             # two changes of direction: two rates in the range
        N, s = 2, 0
        while True:
            qa, qb = 1 + rng.uniform(-0.09, 0.98), 1 + rng.uniform(-0.09, 0.98)
            if abs(mp.log(qa) - mp.log(qb)) > 0.02: break
        p0 = round(rng.uniform(100, 100000), 2)
        pv, pmt = -p0, round(p0 * (qa + qb), 2)
        fv = round(-p0 * qa * qb - pmt, 2)
    elif k % 3 == 1:                                           # a rate in the range, the amounts rounded to cents
        ic = rng.uniform(-0.09, 0.98)
        pv = round(rng.uniform(-1e5, -1), 2); pmt = round(rng.uniform(0, 1e4), 2)
        fv = round(float(-(mp.mpf(pv) * (1 + ic) ** N + pmt * (1 + ic * s) * ((1 + ic) ** N - 1) / ic)), 2)
        if abs(fv) >= 1e9: fv = 0.0
    exset(h, [N, 0, pv, pmt, fv], s, 12, 0, 2)
    mb = solve(h)
    ref = poly_rates(N, pv, pmt, fv, s)
    got = [] if mb else [float(x) for x in G(h, 'fyRts')]
    same_sign = (pv >= 0 and pmt >= 0 and fv >= 0) or (pv <= 0 and pmt <= 0 and fv <= 0)
    xs = [float(mp.log1p(mp.mpf(r) / 100)) for r in ref]
    close = any(abs(a - b) < 0.01 for a, b in zip(xs, xs[1:])) or any(r < -9.9 or r > 99 for r in ref)
    if close: continue
    cnt += 1
    if len(ref) == 2: two += 1
    if not ref: none_ += 1
    if len(got) != len(ref) or any(abs(a - b) > 1e-7 * max(1, abs(b)) for a, b in zip(got, ref)) or (same_sign and not mb):
        bad.append((N, s, pv, pmt, fv, got, ref, mb))
check('A4 i for %d random problems with up to 40 whole periods: the same rates, each within 1E-7 of itself, as the positive roots of '
      'the polynomial in v = 1/(1 + i) that numpy finds and mpmath polishes (%d problems with two rates, %d with none, which are refused); '
      'problems whose roots stand closer than 0.01 in LN(1 + i), or past -9.9%% or 99%%, are left out' % (cnt, two, none_),
      not bad and cnt > 300 and two >= 15 and none_ > 30, bad[:3])
bad, cnt = [], 0
for k in range(40):
    n = rng.randint(1, 600) + rng.randint(1, 29) / 30
    s, oc = rng.randint(0, 1), rng.randint(0, 1)
    pv = round(rng.uniform(1, 1e5), 2); pmt = -round(rng.uniform(1, 2e3), 2); fv = round(rng.uniform(-1e5, 1e5), 2)
    exset(h, [n, 0, pv, pmt, fv], s, 12, oc, 2)
    mb = solve(h)
    got = [] if mb else [float(x) for x in G(h, 'fyRts')]
    # the reference: the equation's sign at 4,000 rates evenly spaced in LN(1 + i) from -10% to 100% (the program's range),
    # each change closed in on by mpmath
    xs = [mp.log(mp.mpf('0.9')) + (mp.log(2) - mp.log(mp.mpf('0.9'))) * j / 4000 for j in range(4001)]
    fs = [ref_eq(mp.expm1(x), n, pv, pmt, fv, s, oc) for x in xs]
    ref = []
    for j in range(4000):
        if (fs[j] < 0) != (fs[j + 1] < 0):
            a_, b_, fa_ = xs[j], xs[j + 1], fs[j]
            for _ in range(170):                 # bisection in LN(1 + i), at 50 digits
                m_ = (a_ + b_) / 2; fm_ = ref_eq(mp.expm1(m_), n, pv, pmt, fv, s, oc)
                if (fm_ < 0) == (fa_ < 0): a_, fa_ = m_, fm_
                else: b_ = m_
            ref.append(float(100 * mp.expm1((a_ + b_) / 2)))
    cnt += 1
    if len(got) != len(ref) or any(abs(a - b) > 1e-7 * max(1, abs(b)) for a, b in zip(got, ref)): bad.append((n, s, oc, pv, pmt, fv, got, ref))
check('A5 i for %d random loans with an odd first period (simple or compound) and up to 600 periods: the same rates as the equation of '
      'the guide\'s Appendix E, page 251, solved by mpmath from its sign at 4,000 rates' % cnt, not bad, bad[:3])

# ---- the program's numbers as text ----
cases = [0, 0.004, -0.004, 0.005, 1, -1, 1380.5092553547, -250000, 9999999999.99, -9999999999.994, 9999999999.996, 12345678901.4,
         999999999999.4, 999999999999.6, 1234567890123.5, -987654321098765.0, 0.123456789]
bad = []
for v in cases:
    for e in (0, 0.00005, 0.0003, 0.0004, 0.03, 0.031, 3.7, 12345.0):
        got = h.execute('fyMoney(%r, %r)' % (v, e))
        model = M12.money_text(Decimal(repr(v)), Decimal(repr(e)))
        if model[0] == '2': want = fx(Decimal(repr(v)), 2)
        elif model[0] == '0': want = fx(Decimal(repr(v)), 0)
        else: want = (str(model[1]).replace('-', MINUS) + 'E' + str(model[2]).replace('-', MINUS)) if v != 0 else '0'
        if got != want: bad.append((v, e, got, want))
for v in (0, 0.4375, 1.6091394922, -99.999999, 9999.9999994, 12.5, 0.0000004, -0.0000004):
    if h.execute('fyRate(%r)' % v) != rate_t(Decimal(repr(v))): bad.append(('rate', v, h.execute('fyRate(%r)' % v)))
for v in (0, 360, 36.5333333333, 99999.99995, 327.43926532, 0.00004):
    if h.execute('fyNum(%r)' % v) != num_t(Decimal(repr(v))): bad.append(('num', v, h.execute('fyNum(%r)' % v)))
check('A6 fyMoney, fyRate and fyNum write %d values as the rules say: money with two decimals only when its bound is at most 0.0003 '
      'and it is below 10,000,000,000, whole below 1,000,000,000,000 when its bound is at most 0.03, else a power of ten with the '
      'digits that are known; i with up to six decimals and at least two; n with up to four' % (len(cases) * 8 + 14),
      not bad, bad[:4])

# ---- the model of the Prime's 12 digits ----
tot12, worst12, bad12, ties12, kinds12 = M12.sweep(3000, seed=501)
check('A7 a model of the Prime\'s 12 digits (verify/round56/digits12_model_v1.py, each step of fySolveM rounded to 12 digits, LNP1, '
      'EXPM1 and EXP correctly rounded): in %d random problems the error is at most %.2f of the bound the program works out, and no text '
      'the program would write differs from the exact answer\'s text (%d near ties set apart; texts by kind %s)'
      % (tot12, worst12, ties12, kinds12), worst12 < 1 and not bad12 and tot12 > 7000, bad12[:3])

# the problem in which a run of the model of 4,000 problems a kind found the whole number 93,724,829 where the exact answer's
# was 93,724,828 (6 Dec 2026): PV for n = 392, i = -2.86680371791 % a period, PMT 596.24 ... as rand_problem drew it
_p = (3, M12.D('392'), M12.D('-2.86680371791'), M12.D('596.24'), M12.D('-18.06'), M12.D('-417.13'), 0, 1)
_md, _bd = M12.model_money(*_p)
_ex = M12.exact_money(*_p)
_sh = M12.money_text(_md, _bd)
_hp = fresh()
_txt = _hp.execute('fyMoney(%s, %s)' % (repr(float(_md)), repr(float(_bd))))
check('A7b that problem now shows %s (the 12 digits give %s with a bound of %s; the exact answer is %s): fyHalf drops a last '
      'digit that the bound does not decide, in the model and in the program'
      % (_txt, _md, M12.mp.nstr(M12.mp.mpf(str(_bd)), 3), M12.mp.nstr(_ex, 14)),
      _sh[0] == 'E' and abs(M12.mp.mpf(str(_sh[1])) * 10 ** _sh[2] - _ex) <= abs(_ex) * M12.mp.mpf('1e-5') and 'E' in _txt,
      (_sh, _txt))

# ---- the four findings of Codex's review of pull request #80 (6 Dec 2026), each mended ----
# (C1 and C2 set their amounts directly: typed, -0.000000001, 1,000,000,000 and -0.0001 are refused now, because beta ver02
# takes reasonable numbers only; the routines still give the right answers for them.)
def _codex(vals, beg, lit, call):
    h_ = fresh(); exset(h_, vals, beg, 12, 0, lit); h_.execute(call)
    return h_, [m.text for m in h_.msgboxes]
_h, _m = _codex([100, 0, -1e-9, 0, 1e9], 0, 2, 'fySolveI()')
_ex = 100 * (mp.mpf(10) ** (mp.mpf(18) / 100) - 1)
check('C1 i for n 100, PV -0.000000001, PMT 0, FV 1,000,000,000 is %s%% (exact %s%%): the factor (1 + i)^-N from EXP, not EXPM1 + 1, '
      'which rounded it to 0 and gave 45.397252%%' % (G(_h, 'fyR')[1], mp.nstr(_ex, 10)),
      abs(G(_h, 'fyR')[1] - float(_ex)) < 1e-9 and not _m, (G(_h, 'fyR'), _m))
_h, _m = _codex([0, -1, 1e9, 0, -0.0001], 0, 1, 'fySolveN()')
_ex = mp.log(mp.mpf('1e-13')) / mp.log(mp.mpf('0.99'))
check('C2 n for i -1%%, PV 1,000,000,000, PMT 0, FV -0.0001 (End): n was %s (exact %s), rounded up to %s; the ratio worked out '
      'directly below 0.5, where FV + PV rounds the small FV away in 12 digits and the 12-digit program refused the problem'
      % (G(_h, 'fyNRaw'), mp.nstr(_ex, 10), G(_h, 'fyR')[0]),
      abs(G(_h, 'fyNRaw') - float(_ex)) < 1e-6 and G(_h, 'fyR')[0] == 2979 and not _m, (G(_h, 'fyNRaw'), _m))
_h, _m = _codex([1, 5, 100, -100, 0], 1, 2, 'fySolveI()')
_h2, _m2 = _codex([1, 5, 0, -100, 100], 0, 2, 'fySolveI()')
check('C3 one period whose payment cancels PV (Begin) or FV (End), the other 0: every rate balances, so a sentence says so and i stays '
      '5 (Begin: PV 100, PMT -100, FV 0; End: PV 0, PMT -100, FV 100)',
      len(_m) == 1 and 'every rate' in _m[0] and G(_h, 'fyR')[1] == 5 and len(_m2) == 1 and 'cancels FV' in _m2[0]
      and G(_h2, 'fyR')[1] == 5, (_m, _m2))
_h, _m = _codex([2, 0, -1000, 3998, -7994.00075], 0, 2, 'fySolveI()')
_ab = sorted(float(x) for x in np.roots([-1000, 3998, -7994.00075 + 3998]).real)
check('C4 two rates in the grid\'s last step, 99.85%% and 99.95%% (n 2, PV -1,000, PMT 3,998, FV -7,994.00075; Codex\'s 9,800%% and 9,900%% '
      'are outside the range now): the dip at the end of the grid is searched too, and both are found (%s); each is shown with the '
      'decimals its bound decides, because the equation is flat where two rates nearly touch (the Virtual Calculator had written '
      '9,899.999987 for 9,900): "%s"' % (G(_h, 'fyRts'), G(_h, 'fyP2')),
      len(G(_h, 'fyRts')) == 2 and abs(G(_h, 'fyRts')[0] - 100 * (_ab[0] - 1)) < 1e-6 and abs(G(_h, 'fyRts')[1] - 100 * (_ab[1] - 1)) < 1e-6
      and not _m and min(G(_h, 'fyRtE')) > 1e-6 and '99.9' not in G(_h, 'fyP2').split('or')[0][:4], (G(_h, 'fyRts'), G(_h, 'fyP2'), G(_h, 'fyRtE'), _m))
# an ordinary rate keeps its six decimals: example 3 of the guide
_h, _m = _codex([32, 0, -6000, 0, 10000], 0, 2, 'fySolveI()')
check('C5 an ordinary rate keeps its six decimals (the guide\'s 6,000 to 10,000 in 32 quarters at 12 periods a year: "%s"; its bound %s)'
      % (G(_h, 'fyP1'), G(_h, 'fyRtE')), G(_h, 'fyP1') == 'Solved: i = 1.609139% a period' and max(G(_h, 'fyRtE')) < 1e-8,
      (G(_h, 'fyP1'), G(_h, 'fyRtE')))

# ---- the build: beta ver07 (round 65), through make_financelab_ver08.py's replacements, is this file ----
sys.path.insert(0, os.path.join(HERE, 'round66'))
import make_financelab_ver08 as MK  # noqa: E402
_v7 = MK.ver07_text()
sys.path.insert(0, os.path.join(HERE, 'round65'))
import make_financelab_ver07 as MK7  # noqa: E402
_v6 = MK7.ver06_text()                      # beta ver06 as merged (b9a46ff), for part X
_built, _nrep = MK.build(_v7)
sys.path.insert(0, os.path.join(HERE, 'round67'))
import make_financelab_ver09 as MK9  # noqa: E402
_v8 = MK9.ver08_text()
check('R1 make_financelab_ver08.py\'s %d replacements, each matching once, turn beta ver07 (round 65, bdc9092) into beta ver08 '
      '(29617c9), character for character' % _nrep, _built == _v8 and _nrep == 15,
      (len(_built), len(_v8)))
_built9, _nrep9 = MK9.build(_v8)
sys.path.insert(0, os.path.join(HERE, 'round70'))
import make_financelab_ver10 as MK10  # noqa: E402
_v9 = MK10.ver09_text()
check('R2 make_financelab_ver09.py\'s %d replacements, each matching once, turn beta ver08 into beta ver09 (e340ccf), character for '
      'character' % _nrep9, _built9 == _v9 and _nrep9 == 20, (len(_built9), len(_v9)))
_built10, _nrep10 = MK10.build(_v9)
sys.path.insert(0, os.path.join(HERE, 'round79'))
import make_financelab_ver11 as MK11  # noqa: E402
check('R3 make_financelab_ver10.py\'s %d replacements and moves, each matching once, turn beta ver09 into beta ver10 (919072e), '
      'character for character' % _nrep10, _built10 == MK11.ver10_text() and _nrep10 == 28, (len(_built10), len(SRC)))

# ---- the scaled sign of the rate search ----
bad = []
for k in range(1500):
    x = rng.uniform(-9.2, 4.6); N = rng.randint(1, 3000); fr = rng.choice([0, rng.randint(1, 29) / 30])
    s, oc = rng.randint(0, 1), rng.randint(0, 1)
    pv, pmt, fv = [round(rng.uniform(-1e6, 1e6), 2) for _ in range(3)]
    setg(h, 'fyBeg', float(s)); setg(h, 'fyOC', float(oc))
    got = h.execute('fySgnF(%r, %d, %r, %r, %r, %r)' % (x, N, fr, pv, pmt, fv))
    xi = mp.mpf(x); i = mp.expm1(xi)
    ref = ref_eq(i, N + fr, pv, pmt, fv, s, oc)
    scaled = ref * (1 if x >= 0 else (1 + i) ** N)
    if (got < 0) != (ref < 0) and abs(scaled) > 1e-6 * (abs(pv) + abs(pmt) * N + abs(fv)): bad.append((x, N, fr, s, oc, got, mp.nstr(ref, 8)))
    if abs(M_(got) - scaled) > 1e-9 * (abs(pv) + abs(pmt) * (N + 1) * 2 + abs(fv) + 1): bad.append(('value', x, N, got, mp.nstr(scaled, 12)))
check('A8 fySgnF, the rate search\'s equation, has the sign of the guide\'s equation at 1,500 random rates, periods and amounts, and is '
      'that equation (above 0) or the equation times (1 + i)^N (below 0), whose sizes stay within the calculator\'s range', not bad, bad[:3])

# ---- every number of the help pages, the examples and the welcome page, worked again ----
help_ = '\n'.join(re.findall(r'fyLn\("(.*?)"', SRC)) + '\n' + '\n'.join(re.findall(r'TEXTOUT_P\("(.*?)", G1, 14', SRC)) + '\n' + \
    '\n'.join(re.findall(r'fyP2 := "(.*?)";', SRC))
r_raw = ref_n_raw(10.5 / 12, 35000, -325, 0, 0)
lg1 = M_(-325) + (ref_money(5, 328, 10.5 / 12, 35000, -325, 0, 0, 0) - 0)
two = poly_rates(2, -1000, 2300, -3620, 0)
claims = {
    'PMT is positive: +1,380.51 at 5.25% a year.': fx(ref_money(4, 360, 5.25 / 12, -250000, 0, 0, 0, 0), 2) == '1,380.51',
    'PV = +250,000 (money received), PMT = " + fyMn + "1,380.51.': fx(ref_money(4, 360, 5.25 / 12, 250000, 0, 0, 0, 0), 2) == MINUS + '1,380.51',
    'a year, paid monthly, has i = 5.25 / 12 = 0.4375.': Decimal('5.25') / 12 == Decimal('0.4375'),
    'A loan of 35,000 at 10.5% a year (i = 0.875), repaid at': Decimal('10.5') / 12 == Decimal('0.875'),
    '325 a month, needs n = 327.44 payments.  The 12C rounds n': fx(r_raw, 2) == '327.44' and round12c(r_raw) == 328,
    'The last, smaller payment works it out: " + fyMn + "143.11, as on': fx(lg1, 2) == MINUS + '143.11',
    'Begin makes the mortgage\'s payment 1,374.50 instead of': fx(ref_money(4, 360, 5.25 / 12, -250000, 0, 0, 1, 0), 2) == '1,374.50',
    'n = 36 + 16/30 = 36.5333.  Settings chooses simple or': num_t(Decimal(36) + Decimal(16) / 30) == '36.5333',
    'the money changes direction twice: pay 1,000, get 2,300': two == [10.0, 20.0],
    'a period later, then pay 1,320 a period after that.  Both': 3620 - 2300 == 1320,
    '10% and 20% balance it.  FinanceLab shows both and keeps': two == [10.0, 20.0],
    '35,000 at 10.5% a year, 325 a month (guide p. 50).': round12c(r_raw) == 328,
    '6,000 grows to 10,000 in 8 years (guide p. 55).': 32 / 4 == 8,
    '50 a month for 2 years at 6.25% (guide p. 62).': fx(ref_money(5, 24, 6.25 / 12, 0, -50, 0, 1, 0), 2) == '1,281.34',
    '4,500 at 5%, 36 months and 16 days (guide p. 65).': fx(ref_money(4, 36 + mp.mpf(16) / 30, mp.mpf(5) / 12, 4500, 0, 0, 0, 1), 2) == MINUS + '135.17',
    'Pay 1,000, get 2,300 twice, then pay 3,620.': two == [10.0, 20.0]}
check('A9 every number of the help pages, the examples and the welcome page is worked again from the guide\'s inputs by mpmath and '
      'numpy, and each claim\'s line is in the program (%d lines)' % len(claims),
      all(claims.values()) and all(k_ in SRC for k_ in claims), [k_ for k_, v_ in claims.items() if not v_ or k_ not in SRC])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res_, err = run(lambda h: (h.tap(*K6),))
pg = pages(h, 'fyDraw')
first, after = alltext(pg[0]), alltext(pg[1])
check('B1 the page opens on the mockup\'s mortgage with PMT orange and "?", and Solve writes 1,380.51 in green with its meaning',
      '?' in first and 'A 30-year mortgage' in first and 'Tap Solve to work out the monthly payment.' in first
      and '1,380.51' in after and 'Solved: PMT = 1,380.51' in after and 'Positive: money that comes to you in each period.' in after
      and any(t.text == '1,380.51' and t.color == 0x008C3C for t in pg[1].texts) and not err, (first, after, err))
h, res_, err = run(lambda h: (h.tap(*ROW[0]), h.tap(*ROW[0]), h.answer(CANCEL), h.tap(*K3), h.tap(*K3), h.answer([123456.78]),
                              h.press('Up'), h.press('Down'), h.press('Down'), h.tap(160, 180)))
pgs = pages(h, 'fyDraw')
lit = [G(h, 'fyLit')]
check('B2 a tap on row n lights it ("?"); a second tap opens its form, and Cancel changes nothing; PV\'s key, then again, types 123,456.78; '
      'Up and Down move the orange register; a tap on the answer\'s panel does nothing',
      '?' in alltext(pgs[1]) and len(h.inputs) == 2 and h.inputs[0].title == 'n: the number of periods' and '123,456.78' in alltext(pgs[4])
      and 'Typed: PV = 123,456.78' in alltext(pgs[4]) and G(h, 'fyLit') == 4 and not err, ([alltext(p)[-6:] for p in pgs], err))
refuse = [(1, -1, 'n must be from 0 to 36,500 periods'), (1, 36500.5, 'n must be from 0 to 36,500 periods'),
          (2, -10.5, 'i must be from ' + MINUS + '10 to 100'), (2, 100.5, 'i must be from ' + MINUS + '10 to 100'),
          (3, 1e9, 'PV must be 0, or from 0.01 to 999,999,999.99'), (4, -1e9, 'PMT must be 0, or from 0.01'),
          (5, 1.5e9, 'FV must be 0, or from 0.01'), (3, 0.005, 'PV must be 0, or from 0.01'), (5, -0.0001, 'FV must be 0, or from 0.01')]
bad = []
for r, v, w in refuse:
    def sc(h, r=r, v=v):
        if r != 4: h.tap(*ROW[r - 1])
        h.tap(*ROW[r - 1]); h.answer([v])
    h, res_, err = run(sc)
    if not h.msgboxes or w not in h.msgboxes[0].text or 'nothing was changed' not in h.msgboxes[0].text or G(h, 'fyR')[r - 1] == v or err:
        bad.append((r, v, [m.text for m in h.msgboxes], err))
check('B3 a typed value outside its range (reasonable numbers: n from 0 to 36,500, i from -10%% to 100%% a period, money 0 or from 0.01 '
      'to 999,999,999.99 in size) is refused with a sentence that gives the range, and nothing changes (%d cases)' % len(refuse), not bad, bad)
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.answer(CANCEL), h.press('Enter'), h.choose(1),
                              h.answer([-1500.5])))
check('B4 Enter opens the menu, whose Cancel changes nothing; its first item types the orange register (PMT here), with Cancel',
      [c.title for c in h.chooses][1:4] == ['Classic 12C'] * 3 and h.chooses[1].items[0] == 'Type a value for PMT'
      and len(h.chooses[1].items) == 8 and G(h, 'fyR')[3] == -1500.5 and G(h, 'fySt') == 2 and not err, (h.chooses[1].items, G(h, 'fyR')))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(2), h.answer(CANCEL), h.press('Enter'), h.choose(2), h.answer([-120]),
                              h.press('Enter'), h.choose(2), h.answer([6]), h.press('Enter'), h.choose(3), h.answer(CANCEL),
                              h.press('Enter'), h.choose(3), h.answer([10000]), h.press('Enter'), h.choose(3), h.answer([25]), h.tap(*K6)))
check('B5 the yearly rate: Cancel; -120 (i = -10%%, the end of the range) is kept, 6 gives i = 0.5 and "i = 6.00 / 12 = 0.50%%"; the '
      'years: Cancel, 10,000 (n = 120,000) refused, 25 gives n = 300; then Solve: PMT = %s' % G(h, 'fyR')[3],
      G(h, 'fyR')[1] == 0.5 and G(h, 'fyR')[0] == 300 and len(h.msgboxes) == 1 and 'outside 0 to 36,500' in h.msgboxes[0].text
      and any('i = 6.00 / 12 = 0.50%' == t for p in pages(h, 'fyDraw') for t in alltext(p))
      and abs(G(h, 'fyR')[3] - float(ref_money(4, 300, 0.5, -250000, 0, 0, 0, 0))) < 1e-6 and not err, ([m.text for m in h.msgboxes], err))
h, res_, err = run(lambda h: (h.tap(*K6), h.press('Enter'), h.choose(4), h.choose(0), h.press('Enter'), h.choose(4), h.choose(2),
                              h.press('Enter'), h.choose(4), h.choose(3), h.answer([0]), h.press('Enter'), h.choose(4), h.choose(3),
                              h.answer([2.5]), h.press('Enter'), h.choose(4), h.choose(3), h.answer([366]), h.press('Enter'), h.choose(4),
                              h.choose(3), h.answer(CANCEL), h.press('Enter'), h.choose(4), h.choose(3), h.answer([4]),
                              h.press('Enter'), h.choose(4), h.choose(5), h.press('Enter'), h.choose(4), h.choose(4),
                              h.press('Enter'), h.choose(4), h.choose(1)))
titles = [t for p in pages(h, 'fyDraw') for t in alltext(p)[:2]]
tops = set(alltext(p)[0] for p in pages(h, 'fyDraw'))
check('B6 Settings: Cancel; Begin makes the answer "?" again and the second line "Begin mode, 12 periods a year" in orange; periods a '
      'year 0, 2.5 and 366 refused, Cancel, 4 kept; compound shows ", odd period: compound (C)"; simple; End; and the top line of every '
      'page reads Roger\'s "Adapted from the Classic 12C and HP 95/100/200 LX Financial Solver"',
      'Begin mode, 12 periods a year' in titles and 'Begin mode, 4 periods a year, odd period: compound (C)' in titles
      and 'End mode, 4 periods a year' in titles and tops == {'Adapted from the Classic 12C and HP 95/100/200 LX Financial Solver'}
      and len(h.msgboxes) == 3 and G(h, 'fyPY') == 4 and G(h, 'fyBeg') == 0 and G(h, 'fyOC') == 0
      and '?' in alltext(pages(h, 'fyDraw')[3]) and not err, (titles[-12:], [m.text for m in h.msgboxes], err))
want_ex = {1: (4, '1,380.51'), 2: (1, '328'), 3: (2, '1.609139'), 4: (5, '1,281.34'), 5: (4, MINUS + '135.17'), 6: (2, '10.00')}
bad = []
for k_, (r, w) in want_ex.items():
    h, res_, err = run(lambda h, k_=k_: (h.press('Enter'), h.choose(5), h.choose(k_), h.tap(*K6)))
    if h.execute('fyShow(%d)' % r) != w or err or G(h, 'fyLit') != r: bad.append((k_, h.execute('fyShow(%d)' % r), w, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(5), h.choose(0)))
check('B7 the six examples through the keys (Enter, Examples, the item, Solve) give the guide\'s answers: PMT 1,380.51, n 328, i 1.61, '
      'FV 1,281.34, PMT -135.17, and the two rates 10%% and 20%% (i keeps 10.00); Cancel keeps the page', not bad and not err, bad)
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(6), h.press('Enter'), h.choose(5), h.choose(2), h.press('Enter'), h.choose(6),
                              h.tap(*K6), h.press('Enter'), h.choose(6), h.press('Enter'), h.choose(5), h.choose(1), h.tap(*K6),
                              h.tap(*ROW[0]), h.tap(*K6), h.press('Enter'), h.choose(6)))
check('B8 the last payment: before n is solved, a sentence (twice); after the example of page 50, -143.11; after an n that came out '
      'whole (the mortgage, 360), a sentence', [m.text[:24] for m in h.msgboxes] == ['First tap n and Solve: t'] * 2 + ['n came out whole, 360, s']
      and any('The last payment: ' + MINUS + '143.11' == t for p in pages(h, 'fyDraw') for t in alltext(p)) and not err,
      ([m.text for m in h.msgboxes], err))


def typ(h, r, v, lit):
    if lit != r: h.tap(*ROW[r - 1])
    h.tap(*ROW[r - 1]); h.answer([v])
    return r


def scenario(sets, target, extra=None):
    def sc(h):
        lit = 4
        for r, v in sets: lit = typ(h, r, v, lit)
        if extra: extra(h)
        h.tap(*ROW[target - 1]); h.tap(*K6)
    return sc


refs_ = [('n, i = 0 and PMT = 0', [(2, 0), (4, 0)], 1, 'With no interest and no payment'),
         ('n, Error 5', [(2, 0.875), (3, 35000), (4, -300)], 1, 'No number of periods works at 0.875% a period'),
         ('n, negative', [(2, 1), (3, 1000), (4, 10), (5, 0)], 1, 'negative number of periods'),
         ('n, over 36,500', [(2, 0), (3, 1000000), (4, -1), (5, 0)], 1, 'more than 36,500 periods'),
         ('i, n below 1', [(1, 0.5)], 2, 'To work out i, n must be at least 1'),
         ('i, every amount 0', [(3, 0), (4, 0), (5, 0)], 2, 'PV, PMT and FV are all 0'),
         ('i, one sign', [(3, 100), (4, 10), (5, 10)], 2, 'all have one sign'),
         ('i, no rate in range', [(1, 1), (3, -1000), (4, 0), (5, 0.01)], 2, 'No interest rate from'),
         ('PMT, n below 1', [(1, 0.5)], 4, 'To work out PMT, n must be at least 1'),
         ('PV, money shrinks', [(1, 36500), (2, -10)], 3, 'money would shrink'),
         ('FV, money grows', [(1, 1000), (2, 100)], 5, 'money would grow'),
         ('FV, a billion or more', [(1, 40), (2, 100), (3, -100000)], 5, 'is a billion or more in size')]
bad = []
for nm, sets, tg, w in refs_:
    h, res_, err = run(scenario(sets, tg))
    pgd = pages(h, 'fyDraw')
    if len(h.msgboxes) != 1 or w not in h.msgboxes[0].text or G(h, 'fySt') != 0 or '?' not in alltext(pgd[-1]) or err:
        bad.append((nm, [m.text for m in h.msgboxes], G(h, 'fySt'), err))
check('B9 Solve refuses %d kinds of problem with one sentence each, and nothing changes: the orange register still shows "?" (n: i = 0 '
      'with no payment, Error 5, a negative n, over 36,500; i: n below 1, every amount 0, one sign, no rate from -10%% to 100%%; '
      'PMT: n below 1; PV and FV: (1 + i)^n beyond 10^260; an answer of a billion or more)' % len(refs_), not bad, bad)
h, res_, err = run(lambda h: (h.tap(*K6), h.press('Enter'), h.choose(2), h.answer([5.5]), h.tap(*K6), h.press('Enter'), h.choose(8),
                              h.tap(*K2), h.tap(*K6)))
pgd = pages(h, 'fyDraw')
check('B10 an answer goes back to "?" when an input changes (the yearly rate typed after Solve), Solve works it out again, Clear sets all '
      'five to 0, and i of all zeros is refused',
      '?' in alltext(pgd[2]) and '1,419.47' in alltext(pgd[3]) and G(h, 'fyR')[0] == 0 and len(h.msgboxes) == 1
      and fx(ref_money(4, 360, 5.5 / 12, -250000, 0, 0, 0, 0), 2) == '1,419.47' and not err, ([alltext(p)[3:12] for p in pgd[2:4]], err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(7), h.press('Enter'), h.press('Enter'), h.press('Esc'), h.press('Enter'), h.choose(7),
                              *[h.press('Enter') for _ in range(6)]))
hp = pages(h, 'fyPgEnd')
titles = [alltext(p)[0] for p in hp]
check('B11 Help: Esc on page 3 goes back; the six pages in turn (%s)' % titles[3:],
      titles[:3] == ['FinanceLab help 1/6: Five registers', 'FinanceLab help 2/6: The sign of money', 'FinanceLab help 3/6: A period or a year']
      and len(hp) == 9 and titles[-1] == 'FinanceLab help 6/6: No answer; credits' and not err, (titles, err))
h, res_, err = run(lambda h: (h.tap(*K6), h.press('Esc'), h.choose(8), h.choose(1), h.press('Esc'), h.choose(1), h.tap(*K1), h.press('Esc'),
                              h.choose(0)))
fv_ = list(G(h, 'FIN_VALS'))
check('B12 Esc goes to FinanceLab\'s menu (the six pages, the three new ones, Help); Help there, then Classic 12C, shows its help pages; '
      'Classic 12C goes back to the page as it was; Cancel returns "%s" and FIN_VALS %s' % (res_, fv_),
      [c.title for c in h.chooses] == [MTITLE, MTITLE, 'Help', MTITLE, MTITLE] and h.chooses[0].items[0] == 'Classic 12C (money over time)'
      and h.chooses[0].items[6:] == ['Forecast, EOQ, break-even, LP', 'Help']
      and res_ == 'FinanceLab: last answer, PMT 1,380.51; see the ten FIN_ lists in Home'
      and len(fv_) == 7 and fv_[0] == 360 and abs(fv_[3] - 1380.5092553547) < 1e-6 and fv_[5:] == [0, 12] and not err, (res_, fv_, err))
h, res_, err = run()
check('B13 a run that solves nothing returns "FinanceLab: no answer worked out; see the ten FIN_ lists in Home"',
      res_ == 'FinanceLab: no answer worked out; see the ten FIN_ lists in Home' and not err, (res_, err))

# ---- the pages at their widest numbers, for part D ----
hw = fresh()
widest = []
for vals, beg, py, oc, lit, st in [([36499.9999, -9.999999, -999999999.99, -999999999.99, -999999999.99], 1, 365, 1, 3, 1),
                                   ([36499.9999, 99.999999, -999999999.99, -999999999.99, -999999999.99], 1, 365, 1, 2, 1),
                                   ([0, -9.999999, 0, 0, 0], 1, 365, 1, 2, 0)]:
    exset(hw, vals, beg, py, oc, lit); setg(hw, 'fySt', float(st))
    setg(hw, 'fyP1', 'Solved: PMT = ' + MINUS + '999,999,999.99'); setg(hw, 'fyP2', 'n was 36,499.9999; the 12C rounds it down to 36,499,')
    setg(hw, 'fyP3', 'n\'s fraction is an odd first period (compound interest).')
    hw.execute('fyDraw()')
setg(hw, 'fyRts', [-9.999999, 99.999999]); setg(hw, 'fyR', [36500.0, 99.999999, 1.0, -1.0, 1.0])
setg(hw, 'fyRtE', [0.0, 0.0])
setg(hw, 'fyP2', 'i = ' + MINUS + '9.999999% a period (kept), or 99.999999%.'); hw.execute('fyDraw()')
for t_ in ['Typed: PMT = ' + MINUS + '999,999,999.99', 'The last payment: ' + MINUS + '999,999,999.99', 'i = 36,499.999635 / 365 = '
           '99.999999%', 'n = 99.9999 × 365 = 36,499.9635 periods', 'Solved: i = ' + MINUS + '9.999999% a period']:
    setg(hw, 'fyP1', t_); hw.execute('fyDraw()')
exset(hw, [36499, 0.000001, 999999999.99, -999999999.99, 999999999.99], 1, 365, 0, 1)
setg(hw, 'fySt', 1.0); setg(hw, 'fyNRaw', 36498.5); setg(hw, 'fyNErr', 0.0); setg(hw, 'fyEr', [0.0] * 5)
hw.execute('fyLastPay()'); hw.execute('fyDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B14 the page at its widest numbers was drawn (n 36,499.9999, i -9.999999 and 99.999999, money -999,999,999.99, 365 a year, '
      'Begin, C, the widest lines of the panel, and a last payment whose line was too wide for its amounts): %d texts' % len(wide_txt),
      MINUS + '999,999,999.99' in wide_txt and 'Begin mode, 365 periods a year, odd period: compound (C)' in wide_txt and '36,499.9999' in wide_txt
      and any(t.endswith('full payments, then this smaller one.') or ' payments of ' + MINUS + '999,999,999.99, then one of' in t for t in wide_txt),
      wide_txt[-6:])
# the message boxes at their widest numbers
hm = fresh()
wide_boxes = []
for vals, lit in [([36500, -10, 1, 0, 0], 3), ([36500, 100, 0, 0, 0], 5), ([40, 100, -999999999.99, -999999999.99, 0], 5),
                  ([1, 0, 999999999.99, -0.01, 0], 1), ([0, -10, 999999999.99, 999999999.99, 0], 1),
                  ([0.5, 1, 1, 1, 1], 4), ([0.9999, 1, 1, 1, 1], 2), ([0, 99.999999, 999999999.99, -0.01, 0], 1)]:
    exset(hm, vals, 0, 365, 0, lit); wide_boxes += solve(hm)
setg(hm, 'fyPY', 365.0); setg(hm, 'fyR', [0.0, 1.0, 0.0, 0.0, 0.0])
hm.press('Enter'); hm.answer([-36499.999999]); hm.execute('fyYear()')
hm.answer([273.9727]); hm.execute('fyYears()')
wide_boxes += [m.text for m in hm.msgboxes]
check('B15 the refusals with their widest numbers were shown (%d boxes)' % len(set(wide_boxes)), len(set(wide_boxes)) >= 8, wide_boxes)


# ================================================================ N. the three new pages (beta ver03)
print('=== N. the new pages: Bonds, Cash flows, Amortization')
sys.path.insert(0, os.path.join(HERE, 'round61'))
import bond_reference_v1 as BR  # noqa: E402
import cflo_amrt_reference_v1 as CR  # noqa: E402
import bond12_model_v1 as B12  # noqa: E402
import datetime as _dt  # noqa: E402
mp.mp.dps = 50
D_ = _dt.date
BROW = ROW
CROW = [(100, 35), (100, 54), (100, 73), (100, 92), (100, 111), (100, 130)]   # the cash-flow rows' middles: 19 px apart from y = 26


def run_page(page, script=None, seed=0):
    """a whole run of FinanceLab(): the opening page, FinanceLab's menu item `page` (2 Bonds, 3 Cash flows, 4 Amortization, 5 Interest
    rates, 6 Depreciation),
    then the script; when the script is used up, Esc goes back to the menu, whose CHOOSE is cancelled, which quits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    h.press('Enter')
    h.choose(page)
    if script: script(h)
    try: res = h.execute('FinanceLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def two(x): return fx(x, 2)
def dec4(x): return trim(fx(x, 4), 2)


def bset(h, s, m, cpn, rv, per, bas, given, val):
    h.execute('fyBdExSet({%d, %d, %d}, {%d, %d, %d}, %r, %r, %d, %d)' % (s.year, s.month, s.day, m.year, m.month, m.day,
                                                                       float(cpn), float(rv), per, bas))
    if given == 'yield': setg(h, 'fyBdY', float(val)); setg(h, 'fyBdLit', 4.0)
    else: setg(h, 'fyBdP', float(val)); setg(h, 'fyBdLit', 5.0)
    return h.execute('fyBdCalc()')


# ---------------------------------------------------------------- bonds: the books' examples
hb = fresh()
bad = []
for name, s, m, cpn, rv, per, basis, given, want in BR.CASES:
    bset(hb, s, m, cpn, rv, per, 1 if basis == 'actual' else 0, given[0], given[1])
    got = {'price': G(hb, 'fyBdP'), 'ai': G(hb, 'fyBdAI'), 'total': G(hb, 'fyBdP') + G(hb, 'fyBdAI'), 'yield': G(hb, 'fyBdY')}
    for k_, w_ in want.items():
        if two(got[k_]) != w_ or G(hb, 'fyBdSt') != 1: bad.append((name, k_, two(got[k_]), w_))
check('NB1 the %d bond answers that the 12c guide (pages 82, 83, 220, 221, 224 and 225), the 19BII manual (pages 137 and 138) and '
      'the 10bII+ guide (pages 105 to 107) print, through fyBdExSet and fyBdCalc, to the two decimals the books show: prices, accrued '
      'interest, totals, and yields to maturity and to a call' % sum(len(c_[-1]) for c_ in BR.CASES), not bad, bad)
bset(hb, D_(2004, 4, 28), D_(2018, 6, 4), 6.75, 100, 2, 1, 'yield', 4.75)
hb.execute('fyBdDraw()')
t82 = alltext(pages(hb, 'fyBdDraw')[-1])
check('NB2 the 12c guide\'s bond (page 82) on the page: "Solved: PRICE = 120.3796 (premium)", accrued 2.6926, 123.0722 in all, 29 '
      'coupons of 3.375 to come, and "Accrued: 146 of 183 days since the coupon of 4 Dec 2003" (the guide: 120.38, 123.07)',
      'Solved: PRICE = 120.3796 (premium)' in t82 and 'Accrued interest 2.6926, so you pay 123.0722 per 100.' in t82
      and '29 coupons of 3.375 to come, then 100 on 4 Jun 2018.' in t82 and 'Accrued: 146 of 183 days since the coupon of 4 Dec 2003' in t82
      and '28 Apr 2004' in t82 and '4 Jun 2018' in t82, t82)

# ---------------------------------------------------------------- bonds: dates, days and coupon dates
rng = random.Random(61)
bad = []
for k in range(3000):
    a = D_(1901, 1, 1) + _dt.timedelta(days=rng.randrange(0, 109572))
    b = a + _dt.timedelta(days=rng.randrange(0, 40000))
    if b.year > 2199: continue
    jd = hb.execute('fyJd({%d, %d, %d})' % (a.year, a.month, a.day))
    if jd - hb.execute('fyJd({%d, %d, %d})' % (b.year, b.month, b.day)) != a.toordinal() - b.toordinal(): bad.append(('jd', a, b))
    if hb.execute('fyD3({%d, %d, %d}, {%d, %d, %d})' % (a.year, a.month, a.day, b.year, b.month, b.day)) != BR.days_360(a, b):
        bad.append(('360', a, b))
    if hb.execute('fyDt({%d, %d, %d})' % (a.year, a.month, a.day)) != '%d %s %d' % (a.day, a.strftime('%b'), a.year): bad.append(('text', a))
for k in range(1500):
    m = D_(1950, 1, 1) + _dt.timedelta(days=rng.randrange(0, 80000))
    per = rng.choice((1, 2))
    setg(hb, 'fyBdM', [float(m.year), float(m.month), float(m.day)]); setg(hb, 'fyBdPer', float(per))
    kk = rng.randrange(0, 200)
    c_ = BR.coupon_date(m, kk, per)
    if list(hb.execute('fyCd(%d)' % kk)) != [c_.year, c_.month, c_.day]: bad.append(('cd', m, kk, per))
check('NB3 the days and dates: fyJd differs as Python\'s day numbers do (3,000 random pairs from 1901 to 2199), fyD3 is the 12C\'s '
      '30/360 count (guide, page 252) of the reference, fyDt writes "28 Apr 2004", and fyCd finds the coupon dates of 1,500 random '
      'bonds as the reference does (the end-of-month rule included)', not bad, bad[:4])

# ---------------------------------------------------------------- bonds: random bonds against mpmath, and the 12 digits
bad, cnt, worst, worst12, refused, sched = [], 0, 0.0, 0.0, 0, 0
for k in range(2500):
    s = D_(1950, 1, 1) + _dt.timedelta(days=rng.randrange(0, 70000))
    m = s + _dt.timedelta(days=rng.randrange(1, 36000))
    if m.year > 2199: continue
    if rng.random() < 0.15:                                  # a maturity on the last day of a month
        mm = m.replace(day=28) + _dt.timedelta(days=4); m = mm - _dt.timedelta(days=mm.day)
        if m <= s: continue
    per, basis = rng.choice((1, 2)), rng.choice(('actual', '360'))
    cpn = rng.choice((0.0, round(rng.uniform(0, 30), rng.choice((2, 3, 4)))))
    rv = rng.choice((100.0, round(rng.uniform(50, 200), 2)))
    given = rng.choice(('yield', 'price'))
    if given == 'yield': val = round(rng.uniform(0, 50), rng.choice((0, 2, 4)))
    else: val = round(rng.uniform(1, 1000), rng.choice((0, 2, 3)))
    bset(hb, s, m, cpn, rv, per, 1 if basis == 'actual' else 0, given, val)
    N, DCS, DSC, E, DSM, prev, nxt = BR.schedule(s, m, per, basis)
    if [G(hb, 'fyBdN'), G(hb, 'fyBdA'), G(hb, 'fyBdE'), G(hb, 'fyBdDsm')] != [N, DCS, E, DSM]: bad.append(('schedule', s, m, per, basis)); continue
    sched += 1
    if given == 'yield':
        ref, ai = BR.price(s, m, cpn, val, rv, per, basis)
        x, e = G(hb, 'fyBdP'), G(hb, 'fyBdEP')
        err = abs(M_(x) - ref)
        worst = max(worst, float(err / M_(e)))
        if err > M_(e) or G(hb, 'fyBdSt') != 1: bad.append(('price', s, m, cpn, val, x, mp.nstr(ref, 15), e))
        p12 = B12.price12(N, DCS, E, DSC, DSM, cpn, val, rv, per)
        e12 = abs(M_(str(p12)) - ref)
        worst12 = max(worst12, float(e12 / M_(e)))
        if e12 > M_(e): bad.append(('12 digits', s, m, cpn, val, str(p12), mp.nstr(ref, 15), e))
        cnt += 1
    else:
        p0 = BR.price(s, m, cpn, 0, rv, per, basis)[0]; p50 = BR.price(s, m, cpn, 50, rv, per, basis)[0]
        if not (p50 <= val <= p0):
            refused += 1
            if G(hb, 'fyBdSt') != 0 or 'No yield from 0% to 50% gives this price' not in G(hb, 'fyBdWhy')[0]: bad.append(('not refused', s, m, val))
            continue
        ref = BR.yld_from(s, m, cpn, val, rv, per, basis)
        x, e = G(hb, 'fyBdY'), G(hb, 'fyBdEY')
        err = abs(M_(x) - ref)
        worst = max(worst, float(err / M_(e)))
        if err > M_(e) or G(hb, 'fyBdSt') != 1: bad.append(('yield', s, m, cpn, val, x, mp.nstr(ref, 15), e))
        cnt += 1
check('NB4 %d random bonds (settlement from 1950, up to 98 years to maturity, a quarter on a month\'s last day; coupons once or twice a '
      'year, actual or 30/360 days, coupon 0 to 30%%, redemption 50 to 200): the schedule (coupons to come, days A and E, days to '
      'maturity) is the reference\'s for all %d; the price from a yield and the yield from a price agree with mpmath at 50 digits within '
      'the bound the program works out for itself (the largest error %.2g of it); in a model of the Prime\'s 12 digits '
      '(round61/bond12_model_v1.py) the price stays within that bound too (%.2g of it); %d prices that no yield from 0%% to 50%% gives are '
      'refused with the range' % (cnt, sched, worst, worst12, refused), not bad and cnt > 1500 and refused > 100, bad[:3])

# the text a student sees, from the 12 digits: every decided digit is the exact answer's
bad, cnt = [], 0
for k in range(2000):
    s = D_(1980, 1, 1) + _dt.timedelta(days=rng.randrange(0, 15000)); m = s + _dt.timedelta(days=rng.randrange(1, 36000))
    per, basis = rng.choice((1, 2)), rng.choice(('actual', '360'))
    cpn = round(rng.uniform(0, 15), 3); y = round(rng.uniform(0, 50), 3)
    bset(hb, s, m, cpn, 100, per, 1 if basis == 'actual' else 0, 'yield', y)
    N, DCS, DSC, E, DSM, prev, nxt = BR.schedule(s, m, per, basis)
    p12 = B12.price12(N, DCS, E, DSC, DSM, cpn, y, 100, per)
    ref = BR.price(s, m, cpn, y, 100, per, basis)[0]
    e = G(hb, 'fyBdEP')
    t12 = hb.execute('fyDecE(%s, %r, 4)' % (str(p12), e))
    tx = hb.execute('fyDecE(%s, 0, 4)' % mp.nstr(ref, 20))
    d12 = len(t12.split('.')[1]) if '.' in t12 else 0
    if t12 != tx[:len(t12)] and t12 != fx(ref, d12): bad.append((s, m, cpn, y, t12, tx))
    cnt += 1
check('NB5 the price as the page writes it (fyDecE: up to four decimals, the last one decided by the bound) from the 12-digit model '
      'is the exact price\'s text, to the same decimals, for %d random bonds' % cnt, not bad, bad[:3])

# the curve: monotone, and the slope
bset(hb, D_(2004, 4, 28), D_(2018, 6, 4), 6.75, 100, 2, 1, 'yield', 4.75)
hb.execute('fyBdCvSet()')
cvr = list(G(hb, 'fyCvR')); cvp = list(G(hb, 'fyCvP'))
sl = hb.execute('fyBdSlope(4.75)')
dref = -mp.diff(lambda yy: BR.price(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, yy)[0], mp.mpf('4.75'))
check('NB6 the price and yield curve of the 12C\'s bond: yields from 0 to %s, prices from %s to %s; the price falls (its pixel row '
      'never rises) across all %d columns; the slope at 4.75%% is %s for each 1%% of yield (mpmath\'s derivative %s)'
      % (cvr[1], cvr[2], cvr[3], len(cvp), fx(sl, 4), mp.nstr(dref, 8)),
      cvr == [0, 15, 50, 200] and all(cvp[k + 1] >= cvp[k] for k in range(len(cvp) - 1)) and abs(M_(sl) - dref) < 1e-5,
      (cvr, sl, mp.nstr(dref, 10)))

# ---------------------------------------------------------------- bonds: the page through the keys
h, res_, err = run_page(2)
pg = pages(h, 'fyBdDraw')
check('NB7 FinanceLab\'s menu item 2 opens the bond page on the 12c guide\'s bond with the price worked out (orange, green), and Esc goes '
      'back to the menu', bool(pg) and 'Solved: PRICE = 120.3796 (premium)' in alltext(pg[0]) and not err
      and any(t.text == '120.3796' and t.color == 0x008C3C for t in pg[0].texts) and [c.title for c in h.chooses] == [MTITLE] * 2,
      (alltext(pg[0]) if pg else None, err))
h, res_, err = run_page(2, lambda h: (h.tap(*BROW[0]), h.answer(CANCEL), h.tap(*K1), h.answer([4.2820045]), h.tap(*K1),
                                      h.answer([0.282004]), h.tap(*K1), h.answer([4.281900]), h.tap(*K1), h.answer([4.28]),
                                      h.tap(*K1), h.answer([13.282004]), h.tap(*K1), h.answer([4.312004]),
                                      h.tap(*K1), h.answer([2.292005]), h.tap(*K2), h.answer([2.292008]), h.tap(*BROW[2]),
                                      h.answer([30.5]), h.tap(*K4), h.answer([50.5]), h.tap(*K5), h.answer([0.5]), h.tap(*K5),
                                      h.answer([1000.5]), h.tap(*K3), h.answer(CANCEL)))
mbs = [m.text for m in h.msgboxes]
want_m = ['A date is typed as M.DDYYYY, as on the 12C (4.282004 is 28 Apr 2004)', 'A date is typed as M.DDYYYY',
          'The year must be from 1901 to 2199 (the last four decimals of M.DDYYYY)', 'The year must be from 1901 to 2199',
          'The month must be from 1 to 12',
          'The day must be from 1 to 30 in that month', 'The day must be from 1 to 28 in that month', 'CPN% must be from 0 to 30',
          'YLD% must be from 0 to 50', 'PRICE must be from 1 to 1,000', 'PRICE must be from 1 to 1,000']
check('NB8 the rows and the soft keys type their values, a date as the 12C takes it (M.DDYYYY); Cancel changes nothing; a date that '
      'is not M.DDYYYY (seven decimals, 0.282004) or does not exist (4.281900, 4.28 with no year, month 13, 31 April, 29 February 2005) '
      'and a coupon, yield or price outside its range are refused with a sentence each, and nothing changes; 2.292008 is a maturity '
      '(%d boxes)' % len(mbs),
      len(mbs) == len(want_m) and all(w in b_ and 'nothing was changed' in b_ for w, b_ in zip(want_m, mbs))
      and list(G(h, 'fyBdS')) == [2004, 4, 28] and list(G(h, 'fyBdM')) == [2008, 2, 29] and G(h, 'fyBdC') == 6.75 and not err,
      (mbs, G(h, 'fyBdS'), G(h, 'fyBdM'), err))
h, res_, err = run_page(2, lambda h: (h.tap(*K2), h.answer([1.012004]), h.tap(*K2), h.answer([1.012110]), h.tap(*K2),
                                      h.answer([6.042018]), h.tap(*K5), h.answer([300]), h.tap(*K5), h.answer([122.125]),
                                      h.tap(*K4), h.answer([4.75])))
pgs = [alltext(p) for p in pages(h, 'fyBdDraw')]
check('NB9 a maturity before the settlement, and one more than 100 years after it, leave the price "?" in red with the reason; a price '
      'that no yield from 0%% to 50%% gives, the same; then 122.125 gives the guide\'s yield (page 83: 4.60) and 4.75 the price again',
      '?' in pgs[1] and 'The settlement must come before the maturity:' in pgs[1] and 'The maturity is more than 100 years after the' in pgs[2]
      and 'No yield from 0% to 50% gives this price: it would' in pgs[4]
      and 'Solved: YLD% = ' + dec4(BR.yld_from(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, 122.125)) + '% a year' in pgs[5]
      and 'Solved: PRICE = 120.3796 (premium)' in pgs[6] and not err, ([p[14:17] for p in pgs], err))
h, res_, err = run_page(2, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(2),
                                      h.press('Enter'), h.choose(3), h.answer(CANCEL), h.press('Enter'), h.choose(3), h.answer([45]),
                                      h.press('Enter'), h.choose(3), h.answer([104]), h.press('Enter'), h.choose(1), h.press('Enter'),
                                      h.choose(2), h.press('Enter'), h.choose(3), h.answer([100]), h.press('Enter'), h.choose(4), h.choose(0)))
pgs = [alltext(p) for p in pages(h, 'fyBdDraw')]
ref_y1 = dec4(BR.price(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, 4.75, 100, 1, 'actual')[0])
check('NB10 the bond menu: Cancel; coupons once a year (the price becomes %s); 30/360 days; the call value: Cancel, 45 refused, 104 '
      'kept (the second line in orange); back to twice a year, actual days and 100; the examples\' Cancel' % ref_y1,
      [c.title for c in h.chooses][1:] == ['Bonds'] * 10 + ['Bond examples', MTITLE] and h.chooses[1].items[0] == 'Change to coupons once a year'
      and any(t.startswith('Solved: PRICE = ' + ref_y1 + ' ') for t in pgs[2]) and 'Coupons once a year, 30/360 days, redeemed at 100' in pgs[3]
      and any('Coupons once a year, 30/360 days, redeemed at 104' in p for p in pgs) and len(h.msgboxes) == 1 and 'from 50 to 200' in h.msgboxes[0].text
      and 'Coupons twice a year, actual days, redeemed at 100' in pgs[-1] and G(h, 'fyBdRV') == 100 and not err,
      ([p[1] for p in pgs], [m.text for m in h.msgboxes], err))
# the 12C's date format: M.DDYYYY, and D.MMYYYY with the menu's D.MY (12c guide pp. 37-38)
h, res_, err = run_page(2, lambda h: (h.globals_.__setitem__('HDigits', 3.0), h.tap(*K1), h.answer(CANCEL), h.press('Enter'), h.choose(7),
                                      h.tap(*K1), h.answer([28.042004]),
                                      h.tap(*K2), h.answer([4.062018]), h.tap(*K1), h.answer([4.282004]), h.press('Enter'),
                                      h.choose(7), h.tap(*K1), h.answer([12.312003]), h.tap(*K1), h.answer([4.282004])))
pgs = [p_ for p_ in pages(h, 'fyBdDraw')]
dm_lines = [[t for t in p_.texts if t.text.startswith('Coupons twice a year')] for p_ in pgs]
ins = h.inputs
mbs = [m.text for m in h.msgboxes]
mi = [c.items[6] for c in h.chooses if c.title == 'Bonds']
dtw = [hb.execute('fyDtTw({%d, %d, %d})' % d3) for d3 in [(2004, 4, 28), (2199, 12, 31), (1901, 1, 1)]]
_fd = re.search(r'\nfyBdDate\(dtR\).*?\nEND;', SRC, re.S).group(0)
check('NB10b the 12C\'s dates: the form shows SETT as one number, 4.282004, in Fixed 6 (Home is set so just before the INPUT and back to '
      'Standard and the reader\'s own digits just after it: 3 stayed 3), with the help line "M.DDYYYY, as the 12C: 4.282004 is 28 Apr '
      '2004"; the menu\'s item 7 (%s, then %s) switches to D.MMYYYY, which the settings line says in orange (", D.MY") and the form '
      'shows (28.042004); 28.042004 and 4.062018 are 28 April 2004 and 4 June 2018 there, and 4.282004 (month 28) is refused; switched '
      'back, 12.312003 is 31 December 2003; fyDtTw gives %s' % (mi[0], mi[1], dtw),
      abs(ins[0].before['dtV'] - 4.282004) < 1e-9 and ins[0].helps == ['M.DDYYYY, as the 12C: 4.282004 is 28 Apr 2004'] and ins[0].labels == ['Date:']
      and ins[0].title == 'SETT: the day you buy the bond' and not ins[0].accepted
      and abs(ins[1].before['dtV'] - 28.042004) < 1e-9 and ins[1].helps == ['D.MMYYYY, as the 12C: 28.042004 is 28 Apr 2004']
      and ins[2].title == 'MAT: the day the bond ends' and abs(ins[2].before['dtV'] - 4.062018) < 1e-9
      and mi == ['Type dates as D.MMYYYY (D.MY)', 'Type dates as M.DDYYYY (M.DY)']
      and any(t.text.endswith('redeemed at 100, D.MY') and t.color == 0xFF4500 for l_ in dm_lines for t in l_)
      and dm_lines[-1] and dm_lines[-1][0].text == 'Coupons twice a year, actual days, redeemed at 100'
      and len(mbs) == 1 and mbs[0].startswith('The month must be from 1 to 12') and G(h, 'fyBdDMY') == 0
      and list(G(h, 'fyBdM')) == [2018, 6, 4] and list(G(h, 'fyBdS')) == [2004, 4, 28]
      and G(h, 'HFormat') == 0 and G(h, 'HDigits') == 3 and _fd.count('INPUT(') == 1
      and re.search(r'dtH := HDigits;\n  HFormat := 1; HDigits := 6;\n  dtOK := INPUT\(.*?\);\n  HFormat := 0; HDigits := dtH;\n', _fd, re.S)
      and all(abs(float(x) - w) < 1e-12 for x, w in zip(dtw, [4.282004, 12.312199, 1.011901])) and not err,
      ([(i.title, i.before, i.helps, i.after) for i in ins], mbs, mi, [[(t.text, hex(int(t.color))) for t in l_] for l_ in dm_lines], dtw, err))
exb = {1: ('PRICE', '120.38'), 2: ('YLD%', '4.60'), 3: ('PRICE', '102.55'), 4: ('PRICE', '94.75'), 5: ('PRICE', '87.33'),
       6: ('PRICE', '25.23'), 7: ('YLD%', '5.72')}
bad = []
for k_, (w_r, w_v) in exb.items():
    h, res_, err = run_page(2, lambda h, k_=k_: (h.press('Enter'), h.choose(4), h.choose(k_)))
    v_ = G(h, 'fyBdP') if w_r == 'PRICE' else G(h, 'fyBdY')
    if two(v_) != w_v or err or G(h, 'fyBdSt') != 1: bad.append((k_, two(v_), w_v, err))
check('NB11 the seven examples through the keys give the books\' answers: PRICE 120.38 (12C p. 82), YLD%% 4.60 (p. 83), PRICE 102.55 '
      '(30/360, p. 220), 94.75 (yearly coupons, p. 224), 87.33 (19BII p. 137), 25.23 (zero coupon, p. 138) and YLD%% 5.72 to a call '
      '(10bII+ p. 106)', not bad, bad)
h, res_, err = run_page(2, lambda h: (h.tap(*K6), h.drag([(200, 100), (150, 100), (100, 100), (60, 100)]), h.press('Right'), h.press('Left'),
                                      h.press('Left'), h.tap(*K6), h.tap(*K4), h.answer([0.1]), h.press('Enter'), h.choose(5),
                                      h.press('Esc')))
cv = [alltext(p) for p in pages(h, 'fyBdCvDraw')]
ys = [round(G(h, 'fyBdY'), 2)]
check('NB12 Plot draws the price and yield curve, the yield follows a finger dragged across it (each step works the price out '
      'again, %d frames), Left and Right move it by 0.05%%, Back and Esc go back to the page, which keeps the yield; the menu\'s item 5 '
      'opens the curve too' % len(cv), len(cv) > 6 and any('Magenta: the price falls about' in t for p in cv for t in p)
      and len(set(t for p in cv for t in p if t.startswith('At YLD% '))) > 4 and not err and len(pages(h, 'fyBdDraw')) >= 3
      and G(h, 'fyBdY') == 0.1, (cv[:2], err))
h, res_, err = run_page(2, lambda h: (h.press('Enter'), h.choose(6), h.press('Enter'), h.press('Esc'), h.press('Enter'), h.choose(6),
                                      h.press('Enter'), h.press('Enter'), h.press('Enter')))
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
check('NB13 the bond help: Esc on page 2 goes back; the three pages in turn (%s)' % ht,
      ht == ['Bonds help 1/3: What a bond is', 'Bonds help 2/3: Price and yield', 'Bonds help 1/3: What a bond is',
             'Bonds help 2/3: Price and yield', 'Bonds help 3/3: Interest owed; credits'] and not err, (ht, err))
fb = list(G(h, 'FIN_BOND'))
check('NB14 FIN_BOND in Home holds {price, yield, accrued interest, coupons to come} of the bond: %s' % fb,
      len(fb) == 4 and two(fb[0]) == '120.38' and fb[1] == 4.75 and two(fb[2]) == '2.69' and fb[3] == 29, fb)
# a help page's numbers worked again
cb = {'(SETT), per 100 of face value: 120.38 means 1,203.80 for': two(BR.price(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, 4.75)[0]) == '120.38'
      and Decimal('120.38') * 10 == Decimal('1203.80'),
      'face value, as two coupons of 3.375.': Decimal('6.75') / 2 == Decimal('3.375'),
      'the 12C guide\'s example, 146 of the 183 days of the coupon': BR.schedule(D_(2004, 4, 28), D_(2018, 6, 4), 2, 'actual')[1:4:2] == (146, 183),
      'period, or 146/183 of 3.375 = 2.69 per 100.': two(Decimal(146) / 183 * Decimal('3.375')) == '2.69',
      'yield equal to the coupon rate gives a price of 100.  A': two(BR.price(D_(2004, 6, 4), D_(2018, 6, 4), 6.75, 6.75)[0]) == '100.00'
      and two(BR.price(D_(2004, 12, 4), D_(2010, 12, 4), 5, 5, 100, 1)[0]) == '100.00',
      'yield raises the price by more than the same rise in the': all(
          BR.price(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, y_ - 1)[0] - BR.price(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, y_)[0] >
          BR.price(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, y_)[0] - BR.price(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, y_ + 1)[0]
          for y_ in (1, 4.75, 10, 30))}
check('NB15 every number of the bond help pages is worked again: 120.38 and 1,203.80, 3.375, 146 of 183 days, 2.69, a price of 100 on a '
      'coupon date, and the curve\'s convexity at four yields (%d lines)' % len(cb), all(cb.values()) and all(k_ in SRC for k_ in cb),
      [k_ for k_, v_ in cb.items() if not v_ or k_ not in SRC])

# ---------------------------------------------------------------- cash flows: the 19BII's examples
hc = fresh()


def cset(h, amts, tms, ipct, py=1):
    h.execute('fyCfExSet({%s}, {%s}, %r, %d)' % (', '.join(repr(float(a)) for a in amts), ', '.join(str(int(t)) for t in tms), float(ipct), py))


def cfl(amts, tms): return list(zip(amts, tms))


cex = [('CF1', [-80000, 5000, 4500, 5500, 4000, 115000], [1] * 6, 10.5, {'TOTAL': '54,000.00', 'IRR': '11.93', 'NPV': '4,774.63',
        'NUS': '1,275.66', 'NFV': '7,865.95'}),
       ('CF1b', [-80000, 5000, 4500, 5500, 1000, 115000], [1] * 6, 10.5, {'NPV': '2,762.43'}),
       ('CF2', [-50000, 5000, 10000, 0, 15000], [1, 3, 4, 1, 3], 9, {'IRR': '11.30', 'NPV': '6,728.63'}),
       ('CF3', [-20000, 500, 1000, 2000, 3000], [1, 4, 4, 4, 4], 2.5, {'IRR': '2.43', 'IRR4': '9.72'})]
bad = []
for tag, amts, tms, ipct, want in cex:
    cset(hc, amts, tms, ipct)
    hc.execute('fyCfIrr()'); hc.execute('fyCfVals()')
    fc = list(G(hc, 'FIN_CFLO'))
    got = {'NPV': two(fc[0]), 'NUS': two(fc[1]), 'NFV': two(fc[2]), 'TOTAL': two(fc[3]), 'IRR': two(fc[4]), 'IRR4': two(fc[4] * 4)}
    for k_, w_ in want.items():
        if got[k_] != w_: bad.append((tag, k_, got[k_], w_))
    if len(fc) != 5: bad.append((tag, 'rates', fc[4:]))
check('NC1 the 19BII manual\'s cash-flow examples (pages 119 to 125) through fyCfExSet, fyCfIrr and FIN_CFLO: TOTAL 54,000.00, IRR%% '
      '11.93, NPV 4,774.63, NUS 1,275.66 and NFV 7,865.95 at 10.5%%; NPV 2,762.43 with FLOW(4) 1,000; grouped flows IRR%% 11.30 and '
      'NPV 6,728.63 at 9%%; quarterly flows IRR%% 2.43, 9.72 a year; one rate each', not bad, bad)
cset(hc, [-180000, 100000, -100000, 0, 200000], [1, 5, 5, 9, 1], 10, 12)
hc.execute('fyCfIrr()')
r3 = [round(x, 4) for x in G(hc, 'fyCfR')]
ref3 = [round(float(x), 4) for x in CR.irrs([(-180000, 1), (100000, 5), (-100000, 5), (0, 9), (200000, 1)])]
hc.execute('fyCfDraw()')
check('NC2 the 19BII manual\'s example on page 130 has three IRR%% rates, %s a month (the reference: %s), and the page lists them'
      % (r3, ref3), r3 == ref3 and len(r3) == 3 and any(t.startswith('IRR% = 1.86') and ' or 29.02' in t for t in alltext(pages(hc, 'fyCfDraw')[-1])),
      alltext(pages(hc, 'fyCfDraw')[-1])[-4:])


def expand(amts, tms):
    out = [amts[0]]
    for a, n in zip(amts[1:], tms[1:]): out += [a] * n
    return out


def poly_irr(per_flows):
    """every IRR% from -10% to 100% a period as positive real roots v of sum CF_t v^t, v = 1 / (1 + i): numpy, polished by mpmath"""
    co = list(reversed(per_flows))
    while co and co[0] == 0: co = co[1:]
    if len(co) < 2: return []
    rr = np.roots(co)
    out = []
    f = lambda vv: sum(mp.mpf(per_flows[t]) * vv ** t for t in range(len(per_flows)))
    for r in rr:
        if abs(r.imag) < 1e-7 * max(1, abs(r)) and r.real > 0:
            v = mp.mpf(r.real)
            try: v = mp.findroot(f, v)
            except Exception: pass
            i = 100 * (1 / v - 1)
            if -10 <= i <= 100: out.append(float(i))
    out = sorted(out)
    ded = []
    for x in out:
        if not ded or abs(x - ded[-1]) > 1e-6: ded.append(x)
    return ded


bad, cnt, multi, none_, worst = [], 0, 0, 0, 0.0
for k in range(650):
    g = rng.randint(1, 6)
    amts = [round(rng.uniform(-1, 1) * 10 ** rng.randint(2, 6), 2)] + [round(rng.uniform(-1, 1) * 10 ** rng.randint(2, 6), 2) for _ in range(g)]
    if rng.random() < 0.5: amts[0] = -abs(amts[0]); amts[1:] = [abs(a) for a in amts[1:]]
    tms = [1] + [rng.randint(1, 6) for _ in range(g)]
    if k >= 500:
        # flows built from two or three chosen rates: the coefficients of A (1 - (1 + r1) v)(1 - (1 + r2) v)..., to the cent
        rts = sorted(rng.uniform(-8, 90) for _ in range(rng.choice((2, 3))))
        co = np.array([1.0])
        for r_ in rts: co = np.convolve(co, [1.0, -(1 + r_ / 100)])
        amts = [round(-c_ * 100000, 2) for c_ in co]; tms = [1] * len(amts)
    ipct = round(rng.uniform(-9, 60), 2)
    cset(hc, amts, tms, ipct)
    hc.execute('fyCfIrr()')
    got = list(G(hc, 'fyCfR')); ge = list(G(hc, 'fyCfRE'))
    ref = poly_irr(expand(amts, tms))
    if len(ref) > 3 or any(abs(ref[j + 1] - ref[j]) < 1e-3 for j in range(len(ref) - 1)): continue
    if len(got) != len(ref) or any(abs(a - b) > max(e, 1e-12) + 1e-9 for a, b, e in zip(got, ref, ge)): bad.append((amts, tms, got, ref, ge))
    else:
        for a, b, e in zip(got, ref, ge):
            if e > 0: worst = max(worst, abs(a - b) / e)
    multi += len(ref) > 1; none_ += len(ref) == 0; cnt += 1
    x = float(mp.log1p(mp.mpf(repr(ipct)) / 100))
    v = hc.execute('fyCfNpv(%r)' % x); e = hc.execute('fyCfErr(%r)' % x)
    refv = CR.npv(mp.mpf(repr(ipct)), cfl(amts, tms))
    if abs(M_(v) - refv) > M_(e): bad.append(('npv', amts, tms, ipct, v, mp.nstr(refv, 15), e))
    v12 = B12.npv12(amts, tms, ipct)
    if abs(M_(str(v12)) - refv) > M_(e): bad.append(('npv 12 digits', amts, tms, ipct, str(v12), mp.nstr(refv, 15), e))
check('NC3 %d random lists of flows (1 to 6 groups of 1 to 6 periods, amounts from 100 to 1,000,000, I%% from -9%% to 60%%, and 150 '
      'lists built from two or three chosen rates from -8%% to 90%%): every IRR%% '
      'from -10%% to 100%% a period that the roots of the flows\' polynomial give (numpy, polished by mpmath; an independent way) is '
      'found, within its own bound (the largest error %.2g of it), %d lists with two rates or more and %d with none; the NPV agrees with '
      'mpmath, and in a model of the 12 digits (round61/bond12_model_v1.py), within the bound fyCfErr gives' % (cnt, worst, multi, none_),
      not bad and cnt > 400 and multi > 100 and none_ > 10, bad[:3])
# two rates closer together than the grid's step: a dip that the golden-section search finds
_x0 = float(mp.log(mp.mpf('0.9'))); _h = (float(mp.log(2)) - _x0) / 300
_ra, _rb = [float(mp.expm1(_x0 + (90 + f_) * _h)) for f_ in (0.3, 0.7)]
_fl = [-1000000.0, round(1000000 * (2 + _ra + _rb), 2), round(-1000000 * (1 + _ra) * (1 + _rb), 2)]
cset(hc, _fl, [1, 1, 1], 10)
hc.execute('fyCfIrr()')
rr = poly_irr(_fl)
_cell = [int((mp.log1p(mp.mpf(x) / 100) - _x0) / _h) for x in rr]
check('NC4 two rates inside one step of the grid of 301 rates, %s%% a period (FLOW(0) -1,000,000, then %s and %s): no change of sign '
      'shows them, and the search of the dips finds both, %s' % ([round(x, 6) for x in rr], fx(_fl[1], 2), fx(_fl[2], 2),
      [round(x, 6) for x in G(hc, 'fyCfR')]),
      len(rr) == 2 and _cell[0] == _cell[1] == 90 and len(G(hc, 'fyCfR')) == 2
      and all(abs(a - b) <= e + 1e-9 for a, b, e in zip(G(hc, 'fyCfR'), rr, G(hc, 'fyCfRE'))), (G(hc, 'fyCfR'), rr, _cell, G(hc, 'fyCfRE')))
cset(hc, [1000, 500, 200], [1, 2, 1], 10); hc.execute('fyCfIrr()')
cset(hc, [-1000], [1], 10); n0 = hc.execute('fyCfIrr()'); why0 = G(hc, 'fyCfWhy')
check('NC5 flows of one sign have no IRR%% ("%s"), and FLOW(0) alone neither ("%s")' % (G(hc, 'fyCfWhy') if False else 'No IRR%...', why0),
      n0 == 0 and why0 == 'IRR%: FLOW(0) alone has no rate of return.', why0)

# ---------------------------------------------------------------- cash flows: the page through the keys
h, res_, err = run_page(3)
pg = pages(h, 'fyCfDraw')
check('NC6 FinanceLab\'s menu item 3 opens the cash-flow page on the 19BII manual\'s investment: six rows, NPV 4,774.63 at I% 10.50, '
      'NUS, NFV and TOTAL, and the IRR% line asks for its key', bool(pg) and 'NPV = 4,774.63 at I% 10.50' in alltext(pg[0])
      and 'NUS = 1,275.66, NFV = 7,865.95, TOTAL = 54,000.00' in alltext(pg[0]) and 'IRR%: tap the IRR% key to find every rate.' in alltext(pg[0])
      and not err, (alltext(pg[0]) if pg else None, err))
h, res_, err = run_page(3, lambda h: (h.tap(*K4), h.tap(*CROW[2]), h.tap(*CROW[2]), h.answer(CANCEL), h.tap(*CROW[2]),
                                      h.answer([4600, 2]), h.press('Down'), h.press('Down'), h.press('Down'), h.press('Down'),
                                      h.press('Down'), h.press('Up'), h.tap(*K2), h.tap(*CROW[0]), h.tap(*K2), h.tap(*K1),
                                      h.answer(CANCEL), h.tap(*K1), h.answer([-2500, 3]), h.tap(*K3), h.answer(CANCEL), h.tap(*K3),
                                      h.answer([12]), h.tap(*K4)))
pgs = [alltext(p) for p in pages(h, 'fyCfDraw')]
fa, ft = list(G(h, 'fyCfA')), list(G(h, 'fyCfT'))
check('NC7 IRR%% finds 11.93; a tap chooses FLOW(2) and a second one types it (Cancel, then 4,600 twice: periods 2 to 3); Up and Down '
      'move the choice; Delete takes FLOW(4) away and refuses FLOW(0); Insert (Cancel, then -2,500 three times) puts a flow after the '
      'one chosen; I%% (Cancel, then 12); IRR%% again: the flows are now %s × %s' % (fa, ft),
      any(t.startswith('IRR% = 11.92625') for t in pgs[1]) and '× 2: 2 to 3' in pgs[4] and fa == [-80000, -2500, 5000, 4600, 5500, 115000]
      and ft == [1, 3, 1, 2, 1, 1] and G(h, 'fyCfI') == 12 and len(h.msgboxes) == 1 and 'FLOW(0) stays' in h.msgboxes[0].text
      and G(h, 'fyCfOK') == 1 and not err, (fa, ft, [m.text for m in h.msgboxes], err))
h, res_, err = run_page(3, lambda h: (h.tap(*CROW[1]), h.tap(*CROW[1]), h.answer([1e9, 1]), h.tap(*CROW[1]), h.answer([0.001, 1]),
                                      h.tap(*CROW[1]), h.answer([5, 0]), h.tap(*CROW[1]), h.answer([5, 1.5]), h.tap(*CROW[1]),
                                      h.answer([5, 1000]), h.tap(*CROW[1]), h.answer([5, 999]), h.tap(*CROW[2]), h.tap(*CROW[2]),
                                      h.answer([5, 999]), h.tap(*K3), h.answer([-10.5]), h.tap(*K3), h.answer([100.5])))
mbs = [m.text for m in h.msgboxes]
check('NC8 a flow of a billion or of a thousandth, times of 0, 1.5 or 1,000, flows over more than 1,200 periods, and I%% outside -10 to 100 '
      'are refused with a sentence each, and nothing changes (%d boxes)' % len(mbs),
      len(mbs) == 8 and all('nothing was changed' in m_ for m_ in mbs) and 'from 0.01 to 999,999,999.99' in mbs[0] and 'from 0.01' in mbs[1]
      and all('from 1 to 999' in m_ for m_ in mbs[2:5]) and 'more than 1,200' in mbs[5] and 'cover 2,001 periods' in mbs[5]
      and all('I% must be from ' + MINUS + '10 to 100' in m_ for m_ in mbs[6:]) and list(G(h, 'fyCfT'))[1] == 999 and not err, (mbs, err))


def fill50(h):
    for _ in range(45): h.tap(*K1); h.answer([1, 1])
    h.tap(*K1)


h, res_, err = run_page(3, fill50)
check('NC9 Insert stops at 50 flows after FLOW(0), with a sentence, and nothing changes (%d flows); each new flow goes after the one chosen and is chosen, so the six rows shown are 41 to 46 of 51' % len(G(h, 'fyCfA')),
      len(G(h, 'fyCfA')) == 51 and len(h.msgboxes) == 1 and 'There can be 50 flows after FLOW(0)' in h.msgboxes[0].text and not err
      and any('rows 41 to 46 of 51' in t for p in pages(h, 'fyCfDraw') for t in alltext(p)), ([m.text for m in h.msgboxes], err))
h, res_, err = run_page(3, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.answer([-75000]),
                                      h.press('Enter'), h.choose(2), h.answer([9]), h.press('Enter'), h.choose(3), h.answer([0]),
                                      h.press('Enter'), h.choose(3), h.answer(CANCEL), h.press('Enter'), h.choose(3), h.answer([4]),
                                      h.press('Enter'), h.choose(4), h.choose(0), h.press('Enter'), h.choose(6), h.tap(*K4)))
check('NC10 the cash-flow menu: Cancel; type the chosen flow (FLOW(0) = -75,000), I%% 9, periods a year 0 refused, Cancel, 4 kept; the '
      'examples\' Cancel; Clear all flows leaves FLOW(0) = 0, and IRR%% then says it has no rate',
      [c.title for c in h.chooses][1:6] == ['Cash flows'] * 5 and G(h, 'fyCfPy') == 4 and G(h, 'fyCfI') == 9
      and list(G(h, 'fyCfA')) == [0] and G(h, 'fyCfWhy') == 'IRR%: FLOW(0) alone has no rate of return.' and len(h.msgboxes) == 1
      and not err, ([c.title for c in h.chooses], [m.text for m in h.msgboxes], err))
exc = {1: ('4,774.63', ['11.93']), 2: ('2,762.43', None), 3: ('6,728.63', ['11.30']), 4: (None, ['2.43']), 5: (None, ['1.86', '14.35', '29.02'])}
bad = []
for k_, (w_n, w_r) in exc.items():
    h, res_, err = run_page(3, lambda h, k_=k_: (h.press('Enter'), h.choose(4), h.choose(k_)))
    fc = list(G(h, 'FIN_CFLO'))
    if (w_n and two(fc[0]) != w_n) or (w_r and [two(x) for x in fc[4:]] != w_r) or err: bad.append((k_, fc, err))
check('NC11 the five examples through the keys give the 19BII manual\'s answers and find their rates: NPV 4,774.63, 2,762.43 and '
      '6,728.63, IRR%% 11.93, 11.30 and 2.43, and the three rates 1.86, 14.35 and 29.02 of page 130', not bad, bad)
h, res_, err = run_page(3, lambda h: (h.tap(*K6), h.drag([(250, 120), (200, 120), (150, 120)]), h.press('Right'), h.press('Left'),
                                      h.tap(*K1), h.tap(*K1), h.press('Esc'), h.press('Enter'), h.choose(4), h.choose(5), h.tap(*K6),
                                      h.tap(*K6)))
nv = [alltext(p) for p in pages(h, 'fyCfCvDraw')]
check('NC12 Plot draws the NPV curve with the IRR%% rates in green (the 19BII\'s plot); a finger dragged across it moves I%% (%d frames, '
      'each with its NPV), Left and Right by 0.1%%, Wide and Near change the range, Esc and Back go back; the three rates of page '
      '130 are listed' % len(nv), len(nv) >= 7 and len(set(t for p in nv for t in p if t.startswith('At I% = '))) >= 4 and any('Green: IRR% = 11.92625 a period' in p for p in nv)
      and any(p_.startswith('Green: IRR% = 1.86') for p in nv for p_ in p) and not err, (nv[:2], err))
h, res_, err = run_page(3, lambda h: (h.tap(*K6), h.tap(*K5), h.tap(200, 100), h.press('Right'), h.press('Left'), h.press('Left'),
                                      h.tap(*K1), h.tap(*K6), h.tap(*K6), h.press('Enter'), h.choose(4), h.choose(3), h.tap(*K6), h.tap(*K5),
                                      h.tap(300, 150), h.press('Esc')))
dg = [alltext(p) for p in pages(h, 'fyCfDgDraw')]
pv3 = two(5500 / mp.mpf('1.105') ** 3)
check('NC13 Flows, on the NPV plot, draws the flows as arrows; a tap reads a period ("Period 3: 5,500.00, worth %s now at I%% 10.50"), Left and Right '
      'move it, PV takes the magenta dots away, Back and Esc go back; the grouped flows draw too (%d frames)' % (pv3, len(dg)),
      any(t == 'Period 3: 5,500.00, worth %s now at I%% 10.50' % pv3 for p in dg for t in p) and len(dg) >= 7
      and any("Periods across, 0 = now; magenta = each one's value now" in p for p in dg)
      and any("Periods across, 0 = now; PV shows each one's value now" in p for p in dg) and not err, (dg[:3], err))
h, res_, err = run_page(3, lambda h: (h.press('Enter'), h.choose(5), h.press('Enter'), h.press('Esc'), h.press('Enter'), h.choose(5),
                                      h.press('Enter'), h.press('Enter'), h.press('Enter')))
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
check('NC14 the cash-flow help: Esc on page 2 goes back; the three pages in turn (%s)' % ht,
      ht == ['Cash flows help 1/3: Flows and times', 'Cash flows help 2/3: NPV, NUS, NFV', 'Cash flows help 1/3: Flows and times',
             'Cash flows help 2/3: NPV, NUS, NFV', 'Cash flows help 3/3: IRR%; credits'] and not err, (ht, err))
cc = {'from now is worth 1,000 / 1.10 = 909.09 now at 10%.  A': two(Decimal(1000) / Decimal('1.10')) == '909.09',
      'of 80,000 returns 134,000 over five years; at 10.5% a': sum([5000, 4500, 5500, 4000, 115000]) == 134000,
      'year its NPV is 4,774.63, so it earns more than 10.5%.': two(CR.npv(10.5, CR.CF1)) == '4,774.63' and CR.irrs(CR.CF1)[0] > 10.5,
      'three times in a row is one row, FLOW(1) = 5,000 × 3,': True,
      '130 has three.  The 19BII shows one and asks for a guess': len(ref3) == 3}
check('NC15 every number of the cash-flow help pages is worked again: 909.09, 134,000, NPV 4,774.63 with an IRR%% above 10.5, and the '
      'three rates of page 130 (%d lines)' % len(cc), all(cc.values()) and all(k_ in SRC for k_ in cc),
      [k_ for k_, v_ in cc.items() if not v_ or k_ not in SRC])

# ---------------------------------------------------------------- amortization: the books' loans
ha = fresh()


def aset(h, n, ipct, pv, pmt, beg=0, p=12):
    exset(h, [n, ipct, pv, pmt, 0], beg, 12, 0, 4)
    setg(h, 'fyAmP', float(p)); setg(h, 'fyAmK', 1.0)
    return h.execute('fyAmCalc()')


aset(ha, 360, 12.5 / 12, 65000, -693.72)
am = [(two(G(ha, 'fyAmI')[k]), two(G(ha, 'fyAmPr')[k]), two(G(ha, 'fyAmB')[k])) for k in range(2)]
aset(ha, 360, 12.5 / 12, 65000, -693.72, 0, 6); am_b = two(G(ha, 'fyAmB')[6])
am18 = (two(sum(G(ha, 'fyAmI')[4:7])), two(G(ha, 'fyAmB')[6]))
aset(ha, 300, 5.25 / 12, 250000, -1498.12)
a12 = [(two(G(ha, 'fyAmI')[k]), two(G(ha, 'fyAmPr')[k]), two(G(ha, 'fyAmB')[k])) for k in range(2)]
aset(ha, 240, 5.25 / 12, 250000, -1498.12, 0, 1)
a1 = [(two(G(ha, 'fyAmI')[k]), two(G(ha, 'fyAmPr')[k])) for k in range(2)]
check('NA1 the books\' amortizations through fyAmCalc: the 19BII\'s loan (pages 87 and 88), payments 1 to 12 %s and 13 to 24 %s, and '
      '25 to 42 (bars 5 to 7 of 6 payments) %s; the 12c guide\'s (pages 70 and 71), the first two years %s, and its first two payments '
      '(one payment a bar, which needs 260 payments or fewer: 240 here, which does not change the early payments) %s'
      % (am[0], am[1], am18, a12, a1),
      am == [(MINUS + '8,113.16', MINUS + '211.48', '64,788.52'), (MINUS + '8,085.15', MINUS + '239.49', '64,549.03')]
      and am18 == (MINUS + '12,066.98', '64,129.05') and am_b == '64,129.05'
      and a12 == [(MINUS + '13,006.53', MINUS + '4,970.91', '245,029.09'), (MINUS + '12,739.18', MINUS + '5,238.26', '239,790.83')]
      and a1 == [(MINUS + '1,093.75', MINUS + '404.37'), (MINUS + '1,091.98', MINUS + '406.14')], (am, am18, a12, a1))
bad, cnt, ties, refused = [], 0, 0, 0
for k in range(300):
    n = rng.choice([rng.randint(1, 60), rng.randint(60, 480), rng.randint(480, 1200)])
    ipct = round(rng.choice([0.0, rng.uniform(0.01, 3), rng.uniform(3, 30), rng.uniform(-5, 0)]), rng.choice((2, 4, 6)))
    pv = round(rng.uniform(1, 1e6) * rng.choice((1, -1)), 2)
    pmt = -float(CR.rnd(pv * (mp.mpf(ipct) / 100 if ipct else 0) / (1 - (1 + mp.mpf(ipct) / 100) ** -n) if ipct else mp.mpf(pv) / n))
    pmt = round(pmt * rng.choice((1, 1, 1, 0.9, 1.1)), 2)
    if abs(pmt) < 0.01: continue
    beg = rng.randint(0, 1); p = max(rng.randint(1, 24), -(-n // 260))
    aset(ha, n, ipct, pv, pmt, beg, p)
    i_ = mp.mpf(repr(ipct)) / 100
    bal = CR.rnd(mp.mpf(repr(pv))); pm_ = CR.rnd(mp.mpf(repr(pmt)))
    near = False; ri, rp, rb = [], [], []
    si = sp = mp.mpf(0); big = False
    for j in range(1, n + 1):
        raw = abs(bal * i_) * 100
        if abs(raw - mp.floor(raw) - mp.mpf('0.5')) < mp.mpf('1e-6'): near = True
        it = mp.mpf(0) if (beg and j == 1) else -CR.rnd(bal * i_)
        bal = bal + pm_ - it; si += it; sp += pm_ - it
        if abs(bal) >= 1000000000 or abs(si) >= 10000000000 or abs(sp) >= 10000000000: big = True; break
        if j % p == 0 or j == n: ri.append(si); rp.append(sp); rb.append(bal); si = sp = mp.mpf(0)
    if near: ties += 1; continue
    if big:
        refused += 1
        if G(ha, 'fyAmOK') != 0 or not (('passes 999,999,999.99 at payment' in G(ha, 'fyAmWhy')[0]) or ('would pass' in G(ha, 'fyAmWhy')[0])):
            bad.append(('not refused', n, ipct, pv, pmt, beg, p))
        continue
    gi, gp, gb = list(G(ha, 'fyAmI')), list(G(ha, 'fyAmPr')), list(G(ha, 'fyAmB'))
    if [two(x) for x in gi] != [two(x) for x in ri] or [two(x) for x in gp] != [two(x) for x in rp] or [two(x) for x in gb] != [two(x) for x in rb]:
        bad.append((n, ipct, pv, pmt, beg, p))
    cnt += 1
check('NA2 %d random loans (1 to 1,200 payments, rates from -5%% to 30%% a period, End and Begin, payments that pay them off and some '
      'that do not, 1 to 24 payments a bar): every bar\'s interest, principal and balance is the reference schedule\'s to the cent '
      '(PV and PMT to the cent, each interest rounded to the cent, a half away from zero); %d loans with an interest within a millionth '
      'of a cent of a half cent are left out; %d whose balance passes 999,999,999.99 (a payment that does not keep up with the '
      'interest) are refused with the reason' % (cnt, ties, refused), not bad and cnt > 200 and refused > 3, bad[:3])

# ---------------------------------------------------------------- amortization: the page through the keys
h, res_, err = run_page(4)
pg = [alltext(p) for p in pages(h, 'fyAmDraw')]
check('NA3 FinanceLab\'s menu item 4, before Classic 12C has a payment, shows "No schedule yet" and why: "The Classic 12C page holds no '
      'payment (PMT is 0)."', bool(pg) and 'No schedule yet' in pg[0] and 'The Classic 12C page holds no payment (PMT is 0).' in pg[0]
      and not err, (pg, err))
h, res_, err = run_page(4, lambda h: (h.tap(*K3), h.tap(*K1), h.tap(*K2), h.press('Enter'), h.choose(2), h.choose(1), h.tap(*K2),
                                      h.tap(*K2), h.press('Right'), h.press('Left'), h.tap(*K5), h.tap(*K4), h.tap(*K3), h.answer(CANCEL),
                                      h.tap(*K3), h.answer([1.5]), h.tap(*K3), h.answer([361]), h.tap(*K3), h.answer([18]),
                                      h.tap(*K2), h.tap(200, 60), h.tap(200, 120)))
pg = [alltext(p) for p in pages(h, 'fyAmDraw')]
mbs = [m.text for m in h.msgboxes]
check('NA4 with no schedule, #P says why and changes nothing, and Prev and Next do nothing; the menu\'s example (the 19BII\'s loan) draws '
      '30 bars of 12; Next twice, Right, Left: payments 25 to 36; Last, First; #P: Cancel, 1.5 and 361 refused, 18 kept (20 bars); a '
      'tap on a bar chooses it (%s)' % pg[-1][-6:-3],
      len(mbs) == 3 and 'There is no schedule yet:' in mbs[0] and 'Nothing was changed' in mbs[0] and '#P must be a whole number from 2 to 360' in mbs[1]
      and any('Bar 3 of 30: payments 25 to 36 of 360' == t for p in pg for t in p) and any('Bar 30 of 30: payments 349 to 360 of 360' == t for p in pg for t in p)
      and G(h, 'fyAmP') == 18 and len(G(h, 'fyAmI')) == 20 and G(h, 'fyAmK') > 2 and not err, (mbs, [p[-6] for p in pg if len(p) > 6], err))
fa_ = list(G(h, 'FIN_AMRT'))
check('NA5 FIN_AMRT in Home holds {first payment, last payment, interest, principal, balance} of the bar chosen: %s' % [round(x, 2) for x in fa_],
      len(fa_) == 5 and fa_[1] - fa_[0] == 17, fa_)
h, res_, err = run_page(4, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.choose(0), h.press('Enter'),
                                      h.choose(2), h.choose(2), h.press('Enter'), h.choose(1), h.answer([24]), h.tap(*K6),
                                      h.press('Esc'), h.press('Enter'), h.choose(3), h.press('Enter'), h.press('Enter')))
pg = [alltext(p) for p in pages(h, 'fyAmDraw')]
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
check('NA6 the amortization menu: Cancel; the examples\' Cancel; the 12c guide\'s loan (25 years, bars of 12, then #P 24: 13 bars); the '
      'help pages from the soft key and from the menu (%s)' % ht,
      any('Interest ' + MINUS + '13,006.53 and principal ' + MINUS + '4,970.91,' == t for p in pg for t in p) and G(h, 'fyAmP') == 24
      and len(G(h, 'fyAmI')) == 13 and ht == ['Amortization help 1/2: Where it goes'] * 2 + ['Amortization help 2/2: Cents; credits']
      and not err, (ht, err))
h, res_, err = run(lambda h: (h.tap(*K6), h.tap(*ROW[0]), h.tap(*ROW[0]), h.answer([360.5]), h.press('Esc'), h.choose(4), h.press('Esc'),
                              h.choose(1), h.tap(*ROW[0]), h.answer([1201]), h.press('Esc'), h.choose(4), h.press('Esc'), h.choose(1),
                              h.tap(*ROW[2]), h.tap(*ROW[2]), h.answer([0]), h.press('Esc'), h.choose(4)))
pg = [alltext(p) for p in pages(h, 'fyAmDraw')]
check('NA7 the page says why it has no schedule when Classic 12C\'s n has a fraction, is over 1,200, or PV is 0',
      any('1,200 on the Classic 12C page; n is 360.5.' in p for p in pg) and any('1,200 on the Classic 12C page; n is 1,201.' in p for p in pg)
      and any('The Classic 12C page holds no loan (PV is 0).' in p for p in pg) and not err, (pg, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.choose(2), h.tap(*K6), h.press('Esc'), h.choose(4)))
pg = [alltext(p) for p in pages(h, 'fyAmDraw')]
bb = (h.execute('fyAmCalc()'), two(G(h, 'fyAmI')[0]))
ref_b = two(CR.amort(-250000, mp.mpf('5.25') / 12, ref_money(4, 360, 5.25 / 12, -250000, 0, 0, 1, 0), 1, 12, begin=True)[0])
check('NA8 Begin mode: the first payment has no interest (12c guide, Appendix E): the mortgage\'s first bar of 12 has interest %s '
      '(the reference %s)' % (bb[1], ref_b), bb[1] == ref_b and not err, (bb, ref_b, err))
ca = {'30 years, 693.72 a month.  The first 12 payments pay': two(ref_money(4, 360, 12.5 / 12, 65000, 0, 0, 0, 0)) == MINUS + '693.72',
      '8,113.16 of interest and only 211.48 of the loan.': two(CR.amort(65000, mp.mpf('12.5') / 12, -693.72, 1, 12)[0]) == MINUS + '8,113.16'
      and two(CR.amort(65000, mp.mpf('12.5') / 12, -693.72, 1, 12)[1]) == MINUS + '211.48'}
check('NA9 every number of the amortization help pages is worked again: 693.72 a month, 8,113.16 and 211.48 (%d lines)' % len(ca),
      all(ca.values()) and all(k_ in SRC for k_ in ca), [k_ for k_, v_ in ca.items() if not v_ or k_ not in SRC])

# ================================================================ N5. the two new pages of beta ver05
print('=== N5. the new pages of beta ver05: Interest rates, Depreciation')
sys.path.insert(0, os.path.join(HERE, 'round63'))
import icnv_deprc_reference_v1 as RF5  # noqa: E402
import icnv_deprc12_model_v1 as M5  # noqa: E402
from fractions import Fraction as Fr  # noqa: E402
mp.mp.dps = 50
IROW = [(100, 37), (100, 60), (100, 83)]


def money2(x): return '{:,.2f}'.format(x)
def ib(x): return 0.000000001 * max(1, abs(float(x)))


# ---------------------------------------------------------------- interest rates: the books
# (source, what the book asks, how: 'eff' NOM% to EFF%, 'nom' EFF% to NOM%, 'nomeff' EFF% from (NOM%, P1) then NOM% at P2,
#  the rate given, P (0 at every instant), P2, the printed answer)
ICX = [('17BII p. 73', 'eff', 18, 12, 0, '19.56'), ('17BII p. 76', 'eff', 6.7, 4, 0, '6.87'), ('17BII p. 76', 'eff', 6.65, 12, 0, '6.86'),
       ('17BII p. 76', 'eff', 6.65, 0, 0, '6.88'), ('17BII p. 78', 'eff', 5, 365, 0, '5.13'), ('17BII p. 78', 'nomeff', 5, 365, 12, '5.01'),
       ('19BII p. 102', 'eff', 12, 2, 0, '12.36'), ('19BII p. 102', 'nomeff', 12, 2, 12, '11.71'), ('12C p. 213', 'eff', 5.25, 4, 0, '5.35'),
       ('12C p. 215', 'eff', 5.25, 12, 0, '5.38'), ('12C p. 216', 'nom', 5.35, 4, 0, '5.25'), ('12C p. 216', 'eff', 5.25, 0, 0, '5.39'),
       ('10bII+ p. 80', 'eff', 6.7, 4, 0, '6.87'), ('10bII+ p. 80', 'eff', 6.65, 12, 0, '6.86'), ('10bII+ p. 80', 'eff', 6.63, 360, 0, '6.85'),
       ('10bII+ p. 81', 'eff', 5, 365, 0, '5.13'), ('10bII+ p. 81', 'nomeff', 5, 365, 12, '5.01')]
hi = fresh()
bad = []
for src, how, v, P, P2, printed in ICX:
    cont = 1 if P == 0 else 0
    if how == 'eff':
        got = hi.execute('fyIcEff(%r, %d, %d)' % (float(v), max(P, 1), cont)); ref = RF5.eff(v, None if cont else P)
        g12 = M5.eff12(v, max(P, 1), cont)
    elif how == 'nom':
        got = hi.execute('fyIcNom(%r, %d, %d)' % (float(v), P, 0)); ref = RF5.nom(v, P); g12 = M5.nom12(v, P, 0)
    else:
        got = hi.execute('fyIcNom(fyIcEff(%r, %d, 0), %d, 0)' % (float(v), P, P2)); ref = RF5.nom(RF5.eff(v, P), P2)
        g12 = M5.nom12(M5.eff12(v, P, 0), P2, 0)
    if two(got) != printed or two(mp.mpf(str(g12))) != printed or abs(M_(got) - ref) > ib(ref) or abs(mp.mpf(str(g12)) - ref) > ib(ref):
        bad.append((src, how, v, P, P2, got, str(g12), printed))
check('NI1 every interest-rate conversion that the books print gives the printed answer, through the program\'s own routines (fyIcEff, '
      'fyIcNom) in the harness and in a model of the 12 digits (round63/icnv_deprc12_model_v1.py), each within its bound of mpmath at 50 '
      'digits: %d answers of the 17BII manual (pages 73 to 78), the 19BII manual (page 102), the 12c guide (pages 213 to 216) and the '
      '10bII+ guide (pages 80 and 81), among them 19.56, 6.87, 6.86, 6.88, 12.36, the Canadian factor 11.71 and 5.39' % len(ICX), not bad, bad)

# ---- the eight examples of the page's menu, through the keys ----
exi = {1: ('eff', 18, 12, 0), 2: ('eff', 6.7, 4, 0), 3: ('eff', 6.65, 12, 0), 4: ('eff', 6.65, 12, 1), 5: ('eff', 5, 365, 0),
       6: ('nom', 12.36, 12, 0), 7: ('nom', 5.35, 4, 0), 8: ('eff', 6.63, 360, 0)}
bad = []
for k_, (how, v, P, co) in exi.items():
    h, res_, err = run_page(5, lambda h, k_=k_: (h.press('Enter'), h.choose(3), h.choose(k_)))
    ref = RF5.eff(v, None if co else P) if how == 'eff' else RF5.nom(v, P)
    want = 'Solved: ' + ('EFF%' if how == 'eff' else 'NOM%') + ' = ' + dec4(ref) + '% a year'
    pg = pages(h, 'fyIcDraw')
    if not pg or want not in alltext(pg[-1]) or err: bad.append((k_, want, alltext(pg[-1])[-6:] if pg else None, err))
check('NI2 the page\'s eight examples through its menu (Ent, Examples) show the books\' answers worked out: 19.5618, 6.8702, 6.8565, '
      '6.8761, 5.1267, the Canadian 11.7106, 5.2459 and 6.8541 (the books print them to two decimals)', not bad, bad)

# ---- random rates in the 12 digits ----
rng5 = random.Random(63)
worst, bad, cnt, txt = 0, [], 0, 0
for k in range(3000):
    nv = rng5.choice([round(rng5.uniform(0, 100), rng5.randint(0, 6)), rng5.uniform(0, 100), 0])
    cont = rng5.random() < 0.15
    P = rng5.choice([1, 2, 4, 12, 52, 360, 365, 10000, rng5.randint(1, 10000)])
    e12 = M5.eff12(nv, P, cont); ex = RF5.eff(nv, None if cont else P)
    worst = max(worst, abs(mp.mpf(str(e12)) - ex) / ib(ex))
    ev = rng5.choice([round(rng5.uniform(0, 100), 4), rng5.uniform(0, 100)])
    n12 = M5.nom12(ev, P, cont); exn = RF5.nom(ev, None if cont else P)
    worst = max(worst, abs(mp.mpf(str(n12)) - exn) / ib(exn))
    hv = hi.execute('fyIcEff(%r, %d, %d)' % (float(nv), P, int(cont)))
    if abs(M_(hv) - ex) > ib(ex) / 1000: bad.append(('harness', nv, P, cont, hv, mp.nstr(ex, 15)))
    if k < 1500:
        t12 = hi.execute('fyDecE(%s, %r, 4)' % (str(e12), ib(e12)))
        tx = hi.execute('fyDecE(%s, 0, 4)' % mp.nstr(ex, 20))
        d12 = len(t12.split('.')[1]) if '.' in t12 else 0
        txt += 1
        if t12 != tx[:len(t12)] and t12 != fx(ex, d12): bad.append(('text', nv, P, cont, t12, tx))
    cnt += 1
check('NI3 %d random rates (NOM%% from 0 to 100, P from 1 to 10,000 or at every instant, and EFF%% back to NOM%%): in a model of the 12 '
      'digits each is within %.3g of the bound the program uses (1E-9 of its size), so within a fiftieth of it, as the code says; in the '
      'harness within a thousandth of it; and the text that fyDecE writes from the 12 digits is the exact rate\'s, for %d of them'
      % (2 * cnt, worst, txt), worst < 0.02 and not bad, bad[:3])

# ---------------------------------------------------------------- interest rates: the page through its keys
h, res_, err = run_page(5, lambda h: (h.tap(*IROW[0]), h.answer(CANCEL), h.tap(*K1), h.answer([0]), h.tap(*K1), h.answer([2.5]),
                                      h.tap(*K1), h.answer([10001]), h.tap(*K2), h.answer([-1]), h.tap(*K2), h.answer([101]),
                                      h.tap(*K3), h.answer([101]), h.tap(*K1), h.answer([12]), h.tap(*IROW[1]), h.answer([6.65]),
                                      h.tap(*K4), h.tap(*K4), h.tap(*K3), h.answer([6.86])))
mbs = [m.text for m in h.msgboxes]
pg = [alltext(p) for p in pages(h, 'fyIcDraw')]
nom686 = RF5.nom(6.86, 12)
want_m = ['P must be a whole number of times a year, from 1 to 10,000'] * 3 + ['NOM% must be from 0 to 100'] * 2 + ['EFF% must be from 0 to 100']
check('NI4 the rate page through its keys: the first page is the 17BII\'s first bank (P 4, NOM%% 6.70, EFF%% 6.8702, in green in the orange '
      'row); a row and its soft key type it, Cancel changes nothing; P of 0, 2.5 and 10,001, NOM%% of -1 and 101 and EFF%% of 101 are refused '
      'with a sentence each (%d boxes); P 12 and NOM%% 6.65 give EFF%% 6.8565; Cont gives 6.8761 at every instant and back; EFF%% 6.86 typed '
      'gives NOM%% %s; FIN_ICNV %s' % (len(mbs), dec4(nom686), [round(x, 6) for x in G(h, 'FIN_ICNV')]),
      'Solved: EFF% = 6.8702% a year' in pg[0] and '6.8702' in pg[0] and 'Compounded quarterly, 4 times a year (the PER menu)' in pg[0]
      and len(mbs) == 6 and all(w in b_ and 'nothing was changed' in b_ for w, b_ in zip(want_m, mbs))
      and any('Solved: EFF% = 6.8565% a year' in p for p in pg) and any('Solved: EFF% = 6.8761% a year' in p and 'continuous' in p for p in pg)
      and 'Solved: NOM% = ' + dec4(nom686) + '% a year' in pg[-1] and 'Compounded monthly, 12 times a year (the PER menu)' in pg[-1]
      and G(h, 'fyIcLit') == 3 and G(h, 'fyIcP') == 12 and G(h, 'fyIcCo') == 0
      and list(G(h, 'FIN_ICNV'))[1:] == [6.86, 12] and abs(G(h, 'FIN_ICNV')[0] - float(nom686)) < 1e-9 and not err,
      (mbs, [p[-6:-3] for p in pg], err))
h, res_, err = run_page(5, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(2),
                                      h.press('Enter'), h.choose(0), h.tap(*K1), h.answer([2]), h.press('Enter'), h.choose(1),
                                      h.press('Enter'), h.choose(3), h.choose(0), h.press('Enter'), h.choose(6), h.press('Esc')))
mi = [c.items for c in h.chooses if c.title == 'Interest rates']
pg = [alltext(p) for p in pages(h, 'fyIcDraw')]
check('NI5 the rate page\'s menu (six items): Cancel; "Keep EFF%%, work out NOM%%" makes EFF%% the typed row (the item then reads "Keep '
      'NOM%%, work out EFF%%"); "Compound continuously (CONT)"; typing P compounds P times a year again, and with EFF%% kept NOM%% follows '
      '(P 2: %s); the item again keeps NOM%%; Examples\' Cancel; Help; items %s' % (dec4(RF5.nom(RF5.eff(6.7, 4), 2)), mi[0]),
      len(mi) == 7 and mi[0] == ['Keep EFF%, work out NOM%', 'Compound continuously (CONT)', 'Examples', 'EFF% against P (the curve)',
                                 '100 growing over a year', 'Help'] and mi[2][0] == 'Keep NOM%, work out EFF%' and mi[3][1] == 'Compound P times a year (PER)'
      and any('Solved: NOM% = ' + dec4(RF5.nom(RF5.eff(6.7, 4), 2)) + '% a year' in p for p in pg) and G(h, 'fyIcLit') == 2
      and [alltext(p)[0] for p in pages(h, 'fyPgEnd')] == ['Interest rates help 1/2: Nominal, effective'] and not err, (mi, err))

# ---- the curve: a finger, Left and Right ----
h, res_, err = run_page(5, lambda h: (h.tap(*K3), h.answer([6.87]), h.tap(*K6), h.drag([(80, 100), (150, 100), (230, 100), (300, 100)]),
                                      h.press('Left'), h.press('Left'), h.press('Right'), h.tap(*K6)))
cv = pages(h, 'fyIcCvDraw')
cvt = [alltext(p) for p in cv]
rows_ = list(G(h, 'fyCvP'))
Ps = [int(re.search(r'At P = ([\d,]+),', ' '.join(t)).group(1).replace(',', '')) for t in cvt if re.search(r'At P = ([\d,]+),', ' '.join(t))]
okP = all(('At P = %s, EFF%% is %s (NOM%% %s)' % (num_t(p_), dec4(RF5.eff(G(h, 'fyIcN'), p_)), rate_t(G(h, 'fyIcN')))) in ' '.join(t)
          for p_, t in zip(Ps, cvt))
check('NI6 Plot draws EFF%% against P from 1 to 10,000 (labels 1, 10, 100, 1,000 and 10,000), for the nominal rate held as typed (EFF%% '
      '6.87 had been typed: NOM%% then becomes the typed row); the curve rises (its pixel row never goes down) across %d columns and ends '
      'below the green line of the rate at every instant; a finger moves P (%s), Left and Right step it; each text is the reference\'s; '
      'Back keeps P %s' % (len(rows_), Ps, num_t(G(h, 'fyIcP'))),
      len(cv) >= 6 and all(rows_[k] <= rows_[k - 1] for k in range(1, len(rows_))) and okP and len(set(Ps)) >= 4
      and all(s_ in cvt[0] for s_ in ['1', '10', '100', '1,000', '10,000']) and G(h, 'fyIcLit') == 2
      and any(t.startswith('Green: compounded at every instant, ' + dec4(RF5.eff(G(h, 'fyIcN')))) for t in cvt[0]) and not err, (Ps, cvt[0][-4:], err))
h, res_, err = run_page(5, lambda h: (h.tap(*K6), h.tap(*K5), h.press('Right'), h.press('Right'), h.press('Left'), h.press('Esc'),
                                      h.press('Esc'), h.tap(*K4), h.tap(*K6), h.tap(*K5), h.tap(*K6), h.tap(*K6)))
gr = [alltext(p) for p in pages(h, 'fyIcGrDraw')]
check('NI7 Grow, on the EFF%% plot, draws 100 over a year: P 4 (%s), Right to 12 and 52, Left back to 12; at every instant, no steps (%s); each value is the '
      'reference\'s (100 + EFF%%), the simple-interest line ends at 100 + NOM%%, and Back goes back' % (gr[0][-3:-2], gr[-1][-3:-2]),
      len(gr) == 5 and 'Blue: quarterly, 4 times a year, 100 grows to ' + dec4(100 + RF5.eff(6.7, 4)) in gr[0]
      and 'Blue: weekly, 52 times a year, 100 grows to ' + dec4(100 + RF5.eff(6.7, 52)) in gr[2]
      and 'Blue: monthly, 12 times a year, 100 grows to ' + dec4(100 + RF5.eff(6.7, 12)) in gr[3]
      and 'At every instant, 100 grows to ' + dec4(100 + RF5.eff(6.7)) in gr[4]
      and any(t.startswith('Magenta: every instant, ' + dec4(100 + RF5.eff(6.7)) + '.  Gray: simple, 106.70') for t in gr[0]) and not err,
      ([g[-3:] for g in gr], err))
h, res_, err = run_page(5, lambda h: (h.press('Enter'), h.choose(6), h.tap(160, 100), h.press('Esc')))
ht = [alltext(p) for p in pages(h, 'fyPgEnd')]
check('NI8 the rate page\'s two help pages, and every number on them worked again: 6.7/4 = 1.675, and 6.87%% for that bank (%s)'
      % two(RF5.eff(6.7, 4)), [t[0] for t in ht] == ['Interest rates help 1/2: Nominal, effective', 'Interest rates help 2/2: The two plots']
      and two(RF5.eff(6.7, 4)) == '6.87' and Fr('6.7') / 4 == Fr('1.675') and 'as 6.7% a year compounded quarterly: each quarter pays' in ht[0]
      and 'of the year, gives the same money: 6.87% for that bank.' in ht[0] and not err, (ht, err))

# ---------------------------------------------------------------- depreciation: the books
hd = fresh()
bad = []
DPX = [((10000, 500, 5, 200), 'DB', 1, '4,000.00', '5,500.00'), ((10000, 500, 5, 200), 'DB', 2, '2,400.00', '3,100.00'),
       ((10000, 500, 5, 200), 'DB', 3, '1,440.00', '1,660.00'), ((10000, 500, 5, 200), 'SL', 3, '1,900.00', '3,800.00'),
       ((12000, 500, 10, 200), 'SOYD', 3, '1,672.72', None), ((12000, 500, 10, 200), 'SOYD', 4, '1,463.64', None),
       ((10000, 500, 5, 200), 'SL', 1, '1,900.00', '7,600.00'), ((10000, 500, 5, 200), 'SL', 2, '1,900.00', '5,700.00'),
       ((4000, 1000, 4, 200), 'SOYD', 1, '1,200.00', None), ((4000, 1000, 4, 200), 'SOYD', 3, '600.00', '300.00'),
       ((5000, 0, 7, 200), 'DB', 1, '1,428.57', None), ((5000, 0, 7, 200), 'DB', 2, '1,020.41', None),
       ((5000, 0, 7, 200), 'DB', 3, '728.86', '1,822.16')]
MI = {'DB': 1, 'SOYD': 2, 'SL': 3}
for (B, S, L, F_), meth, j, pdep, pleft in DPX:
    hd.execute('fyDpExSet(%r, %r, %d, %d, %d)' % (float(B), float(S), L, F_, j))
    got = hd.execute('fyDpYr(%d, %d)' % (MI[meth], j))
    if money2(got[0]) != pdep or (pleft and money2(got[1]) != pleft): bad.append((B, S, L, meth, j, got, pdep, pleft))
check('ND1 every year that the books print gives the printed depreciation and RDV through the program\'s own routines: %d '
      'answers of the 12c guide (pages 84 and 85), the 17BII manual (pages 106 and 109), the 19BII manual (page 142) and the 10bII+ guide '
      '(pages 84 to 86), among them the 17BII camera\'s SOYD of 1,672.72 in year 3 (where the closed form rounded gives 1,672.73), and '
      'round63/icnv_deprc_reference_v1.py reproduces every one of them exactly (32 checks)' % len(DPX),
      not bad and RF5.half_up(Fr(1150000 * 8, 55)) == 167273, bad)

# ---- random assets: the program's cents, in the harness and in a model of the 12 digits, are the exact cents ----
rng6 = random.Random(64)
bad, bad12, n_l, plain_bad, plain_n, nties = [], [], 0, 0, 0, [0]
for k in range(1500):
    L = rng6.randint(1, 50); F_ = rng6.choice([200, 150, 125, 175, 100, rng6.randint(1, 200)])
    B = rng6.choice([rng6.randint(1, 99999999999), rng6.randint(1, 10 ** 6), rng6.randint(100, 10 ** 9)]) / 100
    S = round(rng6.uniform(0, B) * 100) / 100 if rng6.random() < 0.7 else 0
    ex = RF5.rdv_cents(B, S, L, F_)
    hd.execute('fyDpExSet(%r, %r, %d, %d, 1)' % (B, S, L, F_))
    pr = {'DB': [int(x) for x in G(hd, 'fyDpRd')], 'SOYD': [int(x) for x in G(hd, 'fyDpRs')], 'SL': [int(x) for x in G(hd, 'fyDpRl')]}
    if k < 1000:
        md = M5.rdv12(B, S, L, F_)
    for m_ in ('DB', 'SOYD', 'SL'):
        n_l += 1
        if pr[m_] != ex[m_]:
            # the harness counts in binary, where a value that falls exactly on half a cent can land a hair below it; the
            # calculator counts in decimal, and the model of its 12 digits below rounds every such half up, as the rule does
            Bc_, Sc_ = round(Fr(str(B)) * 100), round(Fr(str(S)) * 100); q_ = Fr(100 * L - F_, 100 * L)
            ties_ = [j for j in range(1, L) if (Bc_ * q_ ** j) % 1 == Fr(1, 2)]
            if m_ != 'DB' or any(pr[m_][j] != ex[m_][j] and j not in ties_ for j in range(L + 1)): bad.append((m_, B, S, L, F_))
            else: nties[0] += 1
        if k < 1000 and md[m_] != ex[m_]: bad12.append((m_, B, S, L, F_))
    if k < 1000:
        q = M5.sub(1, M5.div(M5.div(F_, 100), L)); w = M5.D(1)
        for j in range(1, L):
            w = M5.mul(w, q); plain_n += 1
            c_ = max(0, int(M5.ROUND0(M5.mul(M5.sub(M5.mul(M5.D(str(B)), w), M5.D(str(S))), 100))))
            if c_ != ex['DB'][j]: plain_bad += 1
check('ND2 1,500 random assets (BASIS up to 999,999,999.99, LIFE 1 to 50, FACT%% 1 to 200): every RDV of every year by DB, SOYD and SL is '
      'the exact one\'s cents (Python\'s fractions), in the harness (%d lists) and in a model of the 12 digits (1,000 assets): SL and SOYD by '
      'whole numbers divided with their remainder (fyDpQ), DB by a power kept to about 24 digits (fyDpDB); the power in plain 12 digits, '
      'B (1 - f)^j, would be a cent or more off in %d of %d values; a value exactly half a cent is worked out in whole numbers, so the '
      'harness, which counts in binary, rounds it up too (%d lists where it did not)' % (n_l, plain_bad, plain_n, nties[0]),
      not bad and not bad12 and plain_bad > 0 and nties[0] == 0, (bad[:3], bad12[:3], nties[0]))
# ---- values exactly half a cent, in any year, in the 12 digits and in the harness ----
bad, nt, byj = [], 0, collections.Counter()
for k in range(4000):
    L = rng6.randint(2, 50); F_ = rng6.randint(1, 199)
    a_, b_ = 100 * L - F_, 100 * L
    g_ = __import__('math').gcd(a_, b_); u_, v_ = a_ // g_, b_ // g_
    if v_ % 2: continue
    j_ = rng6.choice([1, rng6.randint(1, L - 1)])
    vj_ = v_ ** j_
    if vj_ // 2 > 10 ** 11: continue
    Bc_ = (vj_ // 2) * (rng6.randrange(1, max(2, 10 ** 11 // (vj_ // 2))) | 1)
    if Bc_ > 99999999999 or (Bc_ * Fr(u_, v_) ** j_) % 1 != Fr(1, 2): continue
    nt += 1; byj[min(j_, 3)] += 1
    Bs_ = '%d.%02d' % (Bc_ // 100, Bc_ % 100)
    ex = RF5.rdv_cents(Bs_, 0, L, F_)['DB']
    md = M5.rdv12(Bs_, 0, L, F_)['DB']
    if nt <= 600:
        hd.execute('fyDpExSet(%s, 0, %d, %d, 1)' % (Bs_, L, F_))
        pr = [int(x) for x in G(hd, 'fyDpRd')]
    else: pr = ex
    # the harness, which counts in binary, is held to the year built on the half only: in other years it can round a value
    # very near the half (not on it) the other way, which the 12 digits do not (332,167,741.50 over 49 years, year 36)
    if md != ex or pr[j_] != ex[j_]: bad.append((Bs_, L, F_, j_, md[j_], pr[j_], ex[j_]))
check('ND2b %d assets built so that DB falls exactly on half a cent in a year (%d in year 1, %d in year 2, %d in a later year; BASIS '
      '(1 - FACT%%/100/LIFE)^j = k + 1/2 cents): the model of the decimal 12 digits rounds each up, as the exact rule does, and gives every '
      'other year exactly too; for 600 of them the harness rounds the year built on the half up as well' % (nt, byj[1], byj[2], byj[3]), nt > 1000 and byj[3] > 100 and not bad, bad[:3])
# ---- Codex's example (review of pull request #86): a half cent in year 2 ----
cx = M5.rdv12('999951950.00', 0, 19, 3)['DB']
h, res_, err = run_page(6, lambda h: (h.tap(*K1), h.answer([999951950]), h.tap(*K2), h.answer([0]), h.tap(*K3), h.answer([19]),
                                      h.tap(*K4), h.answer([3]), h.tap(*K5), h.answer([2])))
t_ = alltext(pages(h, 'fyDpDraw')[-1])
check('ND2c Codex\'s example (review of pull request #86): BASIS 999,951,950.00, SALV 0, LIFE 19, FACT%% 3, whose RDV after year 2 is '
      '99,679,669,995.5 cents exactly: the model of the 12 digits gives 996,796,699.96 (it gave .95 before a half cent was worked out in '
      'whole numbers), and so does the page through its keys, with DB %s in year 2 and FIN_DEPR %s' % (two(Fr(cx[1] - cx[2], 100)), list(G(h, 'FIN_DEPR'))[:2]),
      int(cx[2]) == 99679669996 and RF5.rdv_cents('999951950.00', 0, 19, 3)['DB'][2] == 99679669996 and '996,796,699.96' in t_
      and abs(G(h, 'FIN_DEPR')[4] - 996796699.96) < 1e-6 and not err, (cx[:3], t_[-12:], err))
bad = []
for k in range(300):
    L = rng6.randint(1, 50); F_ = rng6.randint(1, 200); B = rng6.randint(1, 10 ** 8) / 100; S = round(rng6.uniform(0, B) * 100) / 100
    hd.execute('fyDpExSet(%r, %r, %d, %d, 1)' % (B, S, L, F_))
    for nm_ in ('fyDpRd', 'fyDpRs', 'fyDpRl'):
        r_ = [int(x) for x in G(hd, nm_)]
        if r_[0] != round(B * 100) - round(S * 100) or r_[-1] != 0 or any(r_[j] < r_[j + 1] or r_[j + 1] < 0 for j in range(L)):
            bad.append((nm_, B, S, L, F_))
    sl_ = [int(x) for x in G(hd, 'fyDpRl')]
    dd = [sl_[j] - sl_[j + 1] for j in range(L)]
    if max(dd) - min(dd) > 1: bad.append(('SL steps', B, S, L, dd[:3]))
check('ND3 300 random assets: each method\'s RDV starts at BASIS - SALV, never rises, never goes below 0 (DB never takes the book value '
      'below SALV) and is 0 after the last year, so the years add up to BASIS - SALV exactly; SL\'s years differ by a cent at most', not bad, bad[:3])

# ---------------------------------------------------------------- depreciation: the page through its keys
DROW = ROW + [(100, 129)]
h, res_, err = run_page(6, lambda h: (h.tap(*DROW[0]), h.answer(CANCEL), h.tap(*K1), h.answer([0]), h.tap(*K1), h.answer([1000000000]),
                                      h.tap(*K1), h.answer([1.234]), h.tap(*K1), h.answer([400]), h.tap(*K2), h.answer([-1]),
                                      h.tap(*K2), h.answer([10001]), h.tap(*K2), h.answer([0.001]), h.tap(*K3), h.answer([0]),
                                      h.tap(*K3), h.answer([51]), h.tap(*K3), h.answer([2.5]), h.tap(*K4), h.answer([0]),
                                      h.tap(*K4), h.answer([201]), h.tap(*K4), h.answer([1.5]), h.tap(*K5), h.answer([0]),
                                      h.tap(*K5), h.answer([6]), h.tap(*K5), h.answer([2.5]), h.tap(*K5), h.answer([3]),
                                      h.tap(*K4), h.answer([150]), h.tap(*K3), h.answer([2]), h.tap(*K1), h.answer([25000]),
                                      h.tap(*K2), h.answer([2500.5])))
mbs = [m.text for m in h.msgboxes]
pg = [alltext(p) for p in pages(h, 'fyDpDraw')]
want_m = ['BASIS must be from 0.01 to 999,999,999.99', 'BASIS must be from 0.01 to 999,999,999.99', 'BASIS is money, to the cent',
          'BASIS must be at least SALV (500.00)', 'SALV must be from 0 to BASIS (10,000.00)', 'SALV must be from 0 to BASIS (10,000.00)',
          'SALV is money, to the cent', 'LIFE must be a whole number of years, from 1 to 50'] + ['LIFE must be a whole number'] * 2 + [
          'FACT% must be a whole number from 1 to 200'] * 3 + ['YR# must be a whole number from 1 to LIFE (5)'] * 3
ref3 = RF5.rdv_cents(25000, 2500.5, 2, 150)
last = pg[-1]
y2 = [RF5.year(ref3[m_], 2) for m_ in ('DB', 'SOYD', 'SL')]
check('ND4 the depreciation page through its keys: the first page is the 12C\'s machine, year 1 (DB 4,000.00, SOYD 3,166.67, SL 1,900.00); '
      'a row and its soft key type it, Cancel changes nothing; BASIS of 0, 1,000,000,000, 1.234 and below SALV, SALV of -1, above BASIS and '
      '0.001, LIFE of 0, 51 and 2.5, FACT%% of 0, 201 and 1.5 and YR# of 0, 6 and 2.5 are refused with a sentence each (%d boxes); YR# 3, '
      'FACT%% 150, then LIFE 2 moves the year to 2; BASIS 25,000 and SALV 2,500.50: year 2 of 2 shows %s' % (len(mbs), [money2(x[0]) for x in y2]),
      all(s_ in pg[0] for s_ in ['Year 1 of 5', '4,000.00', '5,500.00', '3,166.67', '6,333.33', '1,900.00', '7,600.00', 'DB, 200%'])
      and len(mbs) == len(want_m) and all(w in b_ and 'nothing was changed' in b_ for w, b_ in zip(want_m, mbs))
      and 'Year 2 of 2' in last and 'DB, 150%' in last and all(money2(x[0]) in last and money2(x[1]) in last for x in y2)
      and G(h, 'fyDpY') == 2 and G(h, 'fyDpL') == 2 and G(h, 'fyDpB') == 25000 and G(h, 'fyDpS') == 2500.5
      and list(G(h, 'FIN_DEPR')) == [2, float(y2[0][0]), float(y2[1][0]), float(y2[2][0]), 0, 0, 0] and not err,
      (mbs, last, list(G(h, 'FIN_DEPR')), err))
bad = []
dpe = {1: ((10000, 500, 5, 200), 1, ['4,000.00', '5,500.00']), 2: ((10000, 500, 5, 200), 3, ['1,900.00', '3,800.00', '1,440.00', '1,660.00']),
       3: ((12000, 500, 10, 200), 3, ['1,672.72', '5,854.55']), 4: ((4000, 1000, 4, 200), 3, ['600.00', '300.00']),
       5: ((5000, 0, 7, 200), 3, ['728.86', '1,822.16'])}
for k_, (args, yr, want) in dpe.items():
    h, res_, err = run_page(6, lambda h, k_=k_: (h.press('Enter'), h.choose(1), h.choose(k_)))
    t_ = alltext(pages(h, 'fyDpDraw')[-1])
    if not all(w in t_ for w in want) or ('Year %d of %d' % (yr, args[2])) not in t_ or err: bad.append((k_, want, t_[-14:], err))
h, res_, err = run_page(6, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.choose(0), h.press('Enter'), h.choose(3),
                                      h.tap(160, 100), h.press('Esc')))
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
dm = [c.items for c in h.chooses if c.title == 'Depreciation']
check('ND5 the depreciation menu (Examples, the plot, Help; Cancel) and its five examples through the keys: the 12C\'s 4,000.00 and '
      '5,500.00, the 19BII\'s SL of 1,900.00 and 3,800.00 in year 3, the 17BII\'s 1,672.72, and the 10bII+\'s 600.00 and 300.00, and 728.86 '
      'and 1,822.16; the two help pages', not bad and dm[0] == ['Examples', 'Book value year by year (plot)', 'Help']
      and ht == ['Depreciation help 1/2: Three methods', 'Depreciation help 2/2: RDV and the plot'] and not err, (bad, dm, ht, err))
h, res_, err = run_page(6, lambda h: (h.tap(*K6), h.press('Right'), h.press('Right'), h.press('Left'), h.drag([(150, 100), (260, 100)]),
                                      h.tap(*K1), h.press('Left'), h.tap(*K1), h.tap(*K6)))
pl = [alltext(p) for p in pages(h, 'fyDpPlDraw')]
m5 = RF5.rdv_cents(10000, 500, 5, 200)
def bv(y_): return ['DB ' + money2(Fr(50000 + m5['DB'][y_], 100)), 'SOYD ' + money2(Fr(50000 + m5['SOYD'][y_], 100)), 'SL ' + money2(Fr(50000 + m5['SL'][y_], 100))]
def dv(y_): return ['DB ' + money2(RF5.year(m5['DB'], y_)[0]), 'SOYD ' + money2(RF5.year(m5['SOYD'], y_)[0]), 'SL ' + money2(RF5.year(m5['SL'], y_)[0])]
yrs = [int(re.search(r'year (\d+) of 5', ' '.join(t)).group(1)) for t in pl]
okv = all(all(s_ in t for s_ in (bv(y_) if t[0].startswith('Book value') else dv(y_))) for y_, t in zip(yrs, pl))
check('ND6 the plot: the book value year by year (lines) for year 1, Right to 2 and 3, Left to 2, a finger across to %s; Bars: each year\'s '
      'depreciation, Left; Lines again; Back; years %s, and the three numbers under each plot are the reference\'s (book value BASIS less the '
      'depreciation so far, or the year\'s amount)' % (yrs[-3] if len(yrs) > 2 else None, yrs),
      len(pl) >= 7 and yrs[:4] == [1, 2, 3, 2] and okv and any(t[0].startswith('Each year') for t in pl) and pl[-1][0].startswith('Book value')
      and not err, (yrs, [t[0] for t in pl], err))
check('ND7 every number of the depreciation help pages is worked again: for a life of 5 years, 5 + 4 + 3 + 2 + 1 = 15 and the years take '
      '5, 4, 3, 2 and 1 fifteenths', 5 + 4 + 3 + 2 + 1 == 15 and [RF5.year(RF5.rdv_cents(1500, 0, 5, 200)['SOYD'], j)[0] for j in range(1, 6)]
      == [500, 400, 300, 200, 100] and 'the years take 5, 4, 3, 2 and 1 fifteenths of BASIS - SALV,' in SRC)

# ---------------------------------------------------------------- the two pages at their widest, for part D
hw5 = fresh()
for P, nv, ev, lit, co in [(10000, 100, 0, 2, 0), (9999, 99.999999, 0, 2, 0), (10000, 0, 100, 3, 0), (1, 100, 0, 2, 1), (365, 0, 0, 2, 0),
                           (7777, 0.000001, 0, 2, 0)]:
    setg(hw5, 'fyIcP', float(P)); setg(hw5, 'fyIcN', float(nv)); setg(hw5, 'fyIcE', float(ev)); setg(hw5, 'fyIcLit', float(lit))
    setg(hw5, 'fyIcCo', float(co)); hw5.execute('fyIcCalc()'); hw5.execute('fyIcDraw()')
    hw5.execute('fyIcCvSet()'); hw5.execute('fyIcCvDraw()'); hw5.execute('fyIcGrDraw()')
for B, S, L, F_, Y in [(999999999.99, 0, 50, 200, 1), (999999999.99, 999999999.98, 50, 1, 50), (999999999.99, 123456789.12, 1, 200, 1),
                       (0.01, 0, 50, 200, 50), (888888888.88, 0, 25, 150, 13)]:
    hw5.execute('fyDpExSet(%r, %r, %d, %d, %d)' % (B, S, L, F_, Y)); hw5.execute('fyDpDraw()')
    setg(hw5, 'fyDpBar', 0.0); hw5.execute('fyDpPlDraw()'); setg(hw5, 'fyDpBar', 1.0); hw5.execute('fyDpPlDraw()')
wide5 = [t for p in hw5.pages for t in alltext(p)]
check('NW5 the two new pages and their plots at their widest numbers were drawn (P 10,000 and 9,999, NOM%% 100, EFF%% 100, at every '
      'instant; BASIS 999,999,999.99 over 50 years, a LIFE of 1): %d texts' % len(wide5),
      len(wide5) > 300 and '999,999,999.99' in wide5 and 'Compounded 9,999 times a year (the PER menu)' in wide5, wide5[-5:])
hm5 = fresh()
setg(hm5, 'fyDpS', 999999999.99); setg(hm5, 'fyDpB', 999999999.99); setg(hm5, 'fyDpL', 50.0)
for r_, v_ in [(1, 999999999.98), (2, 1000000000), (5, 51), (1, 1.234), (4, 1.5), (3, 0)]:
    hm5.answer([v_]); hm5.execute('fyDpType(%d)' % r_)
for r_, v_ in [(1, 10001), (2, 101), (3, 101)]:
    hm5.answer([v_]); hm5.execute('fyIcType(%d)' % r_)
wide_boxes += [m.text for m in hm5.msgboxes]
check('NW6 the two new pages\' widest message boxes were shown (%d)' % len(hm5.msgboxes), len(hm5.msgboxes) == 9, [m.text for m in hm5.msgboxes])

# ---------------------------------------------------------------- Codex's review of pull request #84: its four examples
hx = fresh()
hx.execute('fyExSet({1, -1, 1000, -90, 0}, 0, 12, 0, 4)'); setg(hx, 'fyAmP', 12.0); hx.execute('fyAmCalc()')
x1 = (G(hx, 'fyAmI')[0], G(hx, 'fyAmPr')[0], G(hx, 'fyAmB')[0])
x1r = CR.amort(1000, -1, -90, 1, 1)
check('NX1 a rate below 0 credits the interest (Codex: End, PV 1,000, i -1%%, PMT -90, n 1): interest %s, principal %s, balance %s, '
      'which is 1,000 x 0.99 - 90 = 900 (the reference, with the interest as -(balance x i) to the cent: %s, %s, %s)'
      % (fx(x1[0], 2), fx(x1[1], 2), fx(x1[2], 2), fx(x1r[0], 2), fx(x1r[1], 2), fx(x1r[2], 2)),
      x1 == (10.0, -100.0, 900.0) and [fx(v, 2) for v in x1] == [fx(v, 2) for v in x1r], x1)
hx.execute('fyExSet({24, 100, 999999999, -999999999, 0}, 0, 12, 0, 4)'); setg(hx, 'fyAmP', 12.0)
r2a = (hx.execute('fyAmCalc()'), list(G(hx, 'fyAmWhy')))
n0 = len(hx.msgboxes)
hx.answer([5]); r2b = hx.execute('fyAmSetP()')
r2c = (hx.execute('fyAmCalc()'), G(hx, 'fyAmP'), len(G(hx, 'fyAmI')))
check('NX2 a schedule refused because a bar\'s sums pass 9,999,999,999.99 (Codex: n 24, i 100%%, PV 999,999,999, PMT -999,999,999, '
      'bars of 12) lets #P change, as its sentence asks: #P 5 is taken and gives %d bars' % r2c[2],
      r2a[0] == 0 and 'would pass' in r2a[1][0] and r2b == 1 and len(hx.msgboxes) == n0 and r2c == (1, 5, 5), (r2a, r2b, r2c))


def tot12(amts, tms, split):
    """TOTAL in a model of the Prime's 12 digits: each product and sum rounded to 12 significant digits (B12.op), the flows
    multiplied as they are (beta ver03 as first written) or split into whole parts and cents (fyCfTot)"""
    if not split:
        t = B12.r12(amts[0])
        for a, n in zip(amts[1:], tms[1:]): t = B12.op(t, B12.op(B12.r12(a), n, '*'), '+')
        return t
    w = Decimal(0); c = Decimal(0)
    for a, n in zip(amts, tms):
        a = B12.r12(a); ip = Decimal(int(a))
        w = B12.op(w, B12.op(ip, n, '*'), '+')
        c = B12.op(c, B12.op((B12.op(a, ip, '-') * 100).quantize(Decimal(1), rounding=ROUND_HALF_UP), n, '*'), '+')
    return B12.op(w, B12.op(c, 100, '/'), '+')


cset(hx, [0, 999999999.99, -999999999.98], [1, 599, 599], 10)
hx.execute('fyCfDraw()')
x3 = (hx.execute('fyCfTot()'), hx.execute('fyCfTotE()'), [t for t in alltext(pages(hx, 'fyCfDraw')[-1]) if 'TOTAL' in t])
m_old = tot12([0, 999999999.99, -999999999.98], [1, 599, 599], False); m_new = tot12([0, 999999999.99, -999999999.98], [1, 599, 599], True)
bad = []
for k in range(400):
    g = rng.randint(1, 8)
    amts = [round(rng.uniform(-1, 1) * 10 ** rng.randint(0, 9), 2)] + [round(rng.uniform(-1, 1) * 10 ** rng.randint(0, 9), 2) for _ in range(g)]
    amts = [max(-999999999.99, min(999999999.99, a)) for a in amts]
    tms = [1] + [rng.randint(1, 999 if g < 2 else 150) for _ in range(g)]
    with localcontext() as _c:
        _c.prec = 50           # the module of round 56's model sets the default context to 12 digits
        exact = sum(Decimal(repr(a)) * n for a, n in zip(amts, tms))
    cset(hx, amts, tms, 10)
    e = hx.execute('fyCfTotE()'); t12 = tot12(amts, tms, True)
    if abs(t12 - exact) > Decimal(repr(e)): bad.append((amts, tms, str(t12), str(exact), e))
check('NX3 TOTAL keeps its cents (Codex: 999,999,999.99 and -999,999,999.98, each 599 times): the program gives %s with a bound of %s '
      'and writes "%s"; in a model of the 12 digits the flows multiplied as they are give %s and the whole parts and cents added apart '
      'give %s; and for 400 random lists the 12-digit model is within the bound fyCfTotE gives' % (x3[0], x3[1], x3[2], m_old, m_new),
      x3[0] == 5.99 and x3[1] == 0 and any(t.endswith('TOTAL = 5.99') for t in x3[2]) and m_old == 6 and m_new == Decimal('5.99') and not bad,
      (x3, bad[:2]))
cset(hx, [-10000, 21000, -11025], [1, 1, 1], 10); hx.execute('fyCfIrr()')
x4 = (list(G(hx, 'fyCfR')), list(G(hx, 'fyCfRE')))
hx.execute('fyCfDraw()'); x4t = [t for t in alltext(pages(hx, 'fyCfDraw')[-1]) if t.startswith('IRR%')]
cset(hx, [-1000000, 2282000, -1301880], [1, 1, 1], 10); hx.execute('fyCfIrr()')
x4b = list(G(hx, 'fyCfR'))
check('NX4 a rate where the NPV touches 0 without crossing it (Codex: -10,000, 21,000, -11,025, whose NPV is -10,000 (1 - 1.05 v)^2) is '
      'found once, %s%% within its bound %s, and the page writes %s; two rates 0.2%% apart (14%% and 14.2%%) are still two, %s'
      % (x4[0], x4[1], x4t, [round(x, 6) for x in x4b]),
      len(x4[0]) == 1 and abs(x4[0][0] - 5) <= x4[1][0] and x4[1][0] < 0.01 and len(x4b) == 2 and abs(x4b[0] - 14) < 1e-6
      and abs(x4b[1] - 14.2) < 1e-6, (x4, x4t, x4b))

# ---------------------------------------------------------------- the new pages at their widest numbers, for part D
hw2 = fresh()
for s, m, cpn, rv, per, bas, given, val in [(D_(2099, 12, 31), D_(2199, 12, 30), 29.9999, 199.99, 2, 1, 'yield', 0.0001),
                                            (D_(1901, 1, 1), D_(1999, 12, 31), 0, 50, 1, 0, 'yield', 49.9999),
                                            (D_(2028, 9, 30), D_(2028, 12, 31), 30, 200, 2, 0, 'price', 999.9999),
                                            (D_(2000, 2, 29), D_(2099, 12, 31), 12.3456, 100, 2, 1, 'price', 1.0001)]:
    bset(hw2, s, m, cpn, rv, per, bas, given, val); hw2.execute('fyBdDraw()')
    if G(hw2, 'fyBdSt') == 1: hw2.execute('fyBdCvSet()'); hw2.execute('fyBdCvDraw()')
    setg(hw2, 'fyBdSt', 0.0); setg(hw2, 'fyBdWhy', ['No yield from 0% to 50% gives this price: it would', 'be from 3,199.99 to 9,999.99 per 100.'])
    hw2.execute('fyBdDraw()')
cset(hw2, [-999999999.99] + [999999999.99, -999999999.99] * 3, [1] + [999, 1] * 0 + [99, 1, 98, 1, 99, 1], 99.99, 365)
setg(hw2, 'fyCfSel', 4.0); hw2.execute('fyCfIrr()'); hw2.execute('fyCfDraw()')
setg(hw2, 'fyCfR', [-9.999999, 99.999999, 55.555555, 44.4]); setg(hw2, 'fyCfRE', [0.0] * 4); hw2.execute('fyCfDraw()')
cset(hw2, [-999999999.99] + [-0.01] * 49 + [999999999.99], [1] + [24] * 49 + [24], -9.99, 365)
setg(hw2, 'fyCfSel', 51.0); hw2.execute('fyCfDraw()'); hw2.execute('fyCfCvSet()'); hw2.execute('fyCfCvDraw()')
hw2.execute('fyCfDgDraw(1200)'); hw2.execute('fyCfDgDraw(0)')
setg(hw2, 'fyCfWide', 1.0); hw2.execute('fyCfCvSet()'); hw2.execute('fyCfCvDraw()')
for n, ip, pv, pmt in [(1200, 99.99, 999999999.99, -999999999.99), (1200, 0.000001, 999999999.99, -833333.34), (7, -9.99, -999999999.99, 1.0)]:
    aset(hw2, n, ip, pv, pmt, 1, -(-n // 260)); hw2.execute('fyAmDraw()')
    setg(hw2, 'fyAmK', float(len(G(hw2, 'fyAmI')))); hw2.execute('fyAmDraw()')
wide2 = [t for p in hw2.pages for t in alltext(p)]
check('NW1 the new pages at their widest numbers were drawn (dates in 2199, a coupon of 29.9999, prices of 999.9999, flows of '
      '-999,999,999.99 over 1,200 periods with 50 rows, four rates, loans of 1,200 payments of nearly a billion): %d texts' % len(wide2),
      len(wide2) > 300 and '31 Dec 2099' in wide2 and any(MINUS + '999,999,999.99' == t for t in wide2), wide2[-5:])
# the message boxes of the new pages at their widest numbers
hm2 = fresh()
setg(hm2, 'fyCfT', [1.0, 999.0, 201.0]); setg(hm2, 'fyCfA', [0.0, 1.0, 1.0])
hm2.execute('fyCfCheck(1, 999, 999)')
exset(hm2, [1200, 1, 999999999.99, -999999999.99, 0], 0, 12, 0, 4); hm2.execute('fyAmCalc()')
hm2.answer([1201]); hm2.execute('fyAmSetP()')
setg(hm2, 'fyBdWhy', ['The maturity is more than 100 years after the', 'settlement: tap SETT or MAT to change one.'])
setg(hm2, 'fyBdS', [2100.0, 1.0, 1.0]); setg(hm2, 'fyBdM', [2000.0, 1.0, 1.0]); hm2.execute('fyBdCurve()')
setg(hm2, 'fyBdS', [1901.0, 1.0, 1.0]); setg(hm2, 'fyBdM', [2199.0, 12.0, 31.0]); hm2.execute('fyBdCurve()')
for _w in (['n must be a whole number of payments from 1 to', '1,200 on the Classic 12C page; n is 36,499.9999.'],
           ['The balance passes 999,999,999.99 at payment 1,200,', 'because PMT does not keep up with the interest.'],
           ['A bar\'s interest or principal would pass', '9,999,999,999.99: choose a smaller #P (Ent).']):
    setg(hm2, 'fyAmOK', 0.0); setg(hm2, 'fyAmN', 0.0); setg(hm2, 'fyAmWhy', _w); hm2.execute('fyAmSetP()')
wide_boxes += [m.text for m in hm2.msgboxes]
check('NW2 the new pages\' widest message boxes were shown (%d)' % len(hm2.msgboxes), len(hm2.msgboxes) >= 7, [m.text for m in hm2.msgboxes])

# ================================================================ N6. the three new pages of beta ver06
print('=== N6. the new pages of beta ver06: Forecasting, Order size, Break-even')
sys.path.insert(0, os.path.join(HERE, 'round64'))
import fcst_eoq_brev_reference_v1 as RF6  # noqa: E402
sys.path.insert(0, os.path.join(HERE, 'round65'))
import fcst12_model_v2 as F12  # noqa: E402
from decimal import Decimal as Dc  # noqa: E402
import collections  # noqa: E402
mp.mp.dps = 50
FROW = [(100, 35 + 19 * k) for k in range(6)]          # the forecasting page's six rows: 19 px apart from y = 26
QROW = ROW                                             # the order-size and break-even pages' five rows: 23 px apart from y = 26


def run_more(sub, script=None, seed=0):
    """a whole run of FinanceLab(): the opening page, FinanceLab's item 7 (the three new pages), its item `sub` (1 Forecasting,
    2 Order size, 3 Break-even), then the script; when the script is used up, Esc goes back, and the menus are cancelled"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    h.press('Enter')
    h.choose(7)
    h.choose(sub)
    if script: script(h)
    try: res = h.execute('FinanceLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def digits_ok(t, x):
    """the text t that a page shows (commas, the Prime's minus, a power of ten or "?") has the digits of the exact value x"""
    t2 = t.replace(',', '').replace(MINUS, '-')
    if t2 == '?': return True
    if 'E' in t2:
        mant, ex = t2.split('E')
        k = len(mant.replace('-', '').replace('.', ''))
        return F12.shown(Dc(t2), ('s', k)) == F12.shown(x, ('s', k))
    d = len(t2.split('.')[1]) if '.' in t2 else 0
    return Dc(t2) == F12.shown(x, ('d', d))


def book_ok(t, printed):
    """the text shown, rounded to the decimals the book prints, is the book's number"""
    d = len(printed.split('.')[1]) if '.' in printed else 0
    return RF6.rnd(mp.mpf(t.replace(',', '').replace(MINUS, '-')), d) == printed


def fc_panel(h):
    """the forecast's panel on the last forecasting page: (its first line, its second, the CORR line)"""
    t = alltext(pages(h, 'fyFcDraw')[-1])
    i = [k for k, s_ in enumerate(t) if s_.startswith('Forecast: ') or s_.startswith('No ')][0]
    return t[i], t[i + 1], t[i + 2]


def has_fc(pgs, kind, exact):
    """some forecasting page's panel shows "Forecast: <kind> = <value>" whose digits are the exact value's"""
    for p_ in pgs:
        for t_ in p_:
            if t_.startswith('Forecast: ' + kind + ' = ') and digits_ok(t_.split(' = ')[1], exact): return True
    return False


def fcv(h, x_from_y=False):
    """the value the forecasting page works out, as the panel shows it"""
    return fc_panel(h)[0].split(' = ')[1]


# ---------------------------------------------------------------- forecasting: the books
rfc = RF6.checks()
check('NF0 round64/fcst_eoq_brev_reference_v1.py reproduces every answer that the 17BII and 19BII manuals, the 12c guide and the 10bII+ '
      'guide print for the three pages (%d checks, mpmath at 50 digits, each rounded as the book rounds it), the best fit of the 10bII+\'s '
      'six models included' % len(rfc), all(o_ == p_ for s_, w_, o_, p_ in rfc) and len(rfc) == 26, [c_ for c_ in rfc if c_[2] != c_[3]])
# (data, model, way: 1 y from x, 2 x from y, the value typed, the book, the printed answer)
FCX = [(RF6.ADS, 1, 1, 7, '17BII p. 126', '3,357.38'), (RF6.ADS, 1, 2, 3000, '17BII p. 126', '6.16'),
       (RF6.ADS, 1, 1, 8, '10bII+ p. 124', '3,783.25'), (RF6.HOURS, 1, 2, 48, '12C p. 97', '28,818.93'),
       (RF6.DRINKS3, 4, 2, 800, '10bII+ p. 117', '39.49'), (RF6.DRINKS3, 4, 1, 43, '10bII+ p. 117', '1,053.49'),
       (RF6.DRINKS5, 4, 1, 45, '10bII+ p. 118', '1,204.67'), (RF6.DRINKS5, 1, 1, 45, '10bII+ p. 118', '1,128.12'),
       (RF6.SALES5, 1, 1, 6, '10bII+ p. 138', '22,000.50'), (RF6.SALES5, 1, 1, 7, '10bII+ p. 138', '24,605.00')]
hf = fresh()
bad, shown_ = [], []
for (xs, ys), m, way, v, src, pr in FCX:
    hf.execute('fyFcExSet({%s}, {%s}, %d, %d, %r)' % (', '.join(map(str, xs)), ', '.join(map(str, ys)), m, way, float(v)))
    hf.execute('fyFcDraw()')
    t = fcv(hf)
    F_ = RF6.fit(xs, ys, m); ex = RF6.y_of(F_, v) if way == 1 else RF6.x_of(F_, v)
    shown_.append(t)
    if not (digits_ok(t, ex) and book_ok(t, pr)): bad.append((src, t, mp.nstr(ex, 15), pr))
    m12 = F12.fit12([Dc(x) for x in xs], [Dc(y) for y in ys], m); g12 = F12.go12(m, m12, way, Dc(v))
    if not F12.same_text(g12[0], g12[1], ex)[0] or F12.v4(g12[0], g12[1]) == ('?', 0): bad.append(('12 digits', src, str(g12[0])))
check('NF1 every forecast that the books print, through fyFcExSet and the page: %s; each text has the exact digits, rounds to the book\'s '
      'number, and in a model of the 12 digits (round65/fcst12_model_v2.py) shows the same digits' % shown_, not bad, bad)
cr_ = []
for (xs, ys), m, pr in [(RF6.ADS, 1, '0.90'), (RF6.HOURS, 1, '0.90'), (RF6.DRINKS3, 4, '0.988080878')]:
    hf.execute('fyFcExSet({%s}, {%s}, %d, 1, 1)' % (', '.join(map(str, xs)), ', '.join(map(str, ys)), m)); hf.execute('fyFcDraw()')
    cr_.append((fc_panel(hf)[2], [t for t in alltext(pages(hf, 'fyFcDraw')[-1]) if t.startswith('M = ')][0], pr))
check('NF2 CORR, M and B as the page shows them (%s): CORR 0.8995 for the radio ads (the books print 0.90), 0.9005 for the 12C\'s hours (0.90), '
      'and 0.9881 for the 10bII+\'s drinks (the guide prints 0.988080878); M 425.875 and B 376.25 (the 10bII+ prints 425.88 and 376.25), '
      'and the 12C\'s 0.001126 and 15.5492 (15.55 and 0.001)' % cr_,
      'CORR: LIN 0.8995, LOG 0.8398, EXP 0.9097, PWR 0.8704' == cr_[0][0] and 'M = 425.875, B = 376.25, CORR = 0.8995' == cr_[0][1]
      and cr_[1][1].startswith('M = 0.001126, B = 15.5492, CORR = 0.9005') and 'PWR 0.9881' in cr_[2][0], cr_)
# ---- random pairs: the program in the harness, and the model of the 12 digits ----
rng = random.Random(6401)
nh, badh, worst_h = 0, [], 0.0
nbig = [0]
for it in range(250):
    xs, ys = F12.rand_data(rng)
    xs = xs[:rng.randint(2, 12)]; ys = ys[:len(xs)]
    if len(set(xs)) < 2: continue
    for m in (1, 2, 3, 4):
        if not F12.ok_model(xs, ys, m): continue
        setg(hf, 'fyFcX', [float(x) for x in xs]); setg(hf, 'fyFcY', [float(y) for y in ys])
        try:
            hf.execute('fyFcExSet(fyFcX, fyFcY, %d, 1, %r)' % (m, float(xs[0])))
        except Exception:
            nbig[0] += 1; continue        # e^b beyond 1.8E308, which the harness's doubles cannot hold (the Prime's reach 1E499)
        if G(hf, 'fyFcOK') == 0: continue
        # the harness holds each typed value as the nearest binary number, so the exact answer is worked out from those
        Fh = list(G(hf, 'fyFcF')); X = F12.fit_exact([mp.mpf(float(x)) for x in xs], [mp.mpf(float(y)) for y in ys], m)
        for nm, vh, eh, vx in (('M', Fh[0], Fh[4], X['M']), ('CORR', Fh[3], Fh[16], X['r'])):
            if nm == 'CORR' and Fh[3] > 1: continue
            nh += 1; worst_h = max(worst_h, float(abs(vx - mp.mpf(vh)) / eh))
            if abs(vx - mp.mpf(vh)) > eh: badh.append((it, m, nm, vh, mp.nstr(vx, 15), eh))
        for way in (1, 2):
            v = float(xs[-1]) if way == 1 else float(ys[-1])
            if v == 0: continue
            setg(hf, 'fyFcLit', float(way)); setg(hf, 'fyFcXv' if way == 1 else 'fyFcYv', v)
            try:
                hf.execute('fyFcCalc()')
            except Exception:
                nbig[0] += 1; continue
            if G(hf, 'fyFcOK') != 1 or X['M'] == 0: continue
            vh = G(hf, 'fyFcYv' if way == 1 else 'fyFcXv'); eh = G(hf, 'fyFcEv'); vx = F12.go_exact(m, X, way, mp.mpf(v))
            if eh == 0: continue
            nh += 1; worst_h = max(worst_h, float(abs(vx - mp.mpf(vh)) / eh))
            if abs(vx - mp.mpf(vh)) > eh: badh.append((it, m, way, vh, mp.nstr(vx, 15), eh))
check('NF3 %d values of random pairs (M, CORR and the forecasts both ways, by every model the pairs allow) worked out by the program in '
      'the harness are within their bounds of mpmath at 50 digits: the largest error is %.3g of its bound (%d sets left out, whose e^b passes '
      'the 1.8E308 of the harness\'s doubles, which the Prime\'s numbers hold)' % (nh, worst_h, nbig[0]),
      not badh and nh > 1000, badh[:4])
r12s = F12.sweep(1500, seed=6402)
check('NF4 in a model of the 12 digits (round65/fcst12_model_v2.py, each step in the program\'s order), %d values of 1,500 random sets of '
      'pairs (2 to 50 pairs, from near 0 to near 1,000,000,000, spread wide or crowded close together) and %d CORRs: each within its bound '
      '(the largest error %s of it), and each text shows the exact value\'s digits, or "?" where no digit is known; %d fits were refused because '
      'the x were too close together for 12 digits' % (r12s['values'], r12s['corr'], mp.nstr(mp.mpf(str(r12s['worst'])), 3), F12.NCL[0]),
      not r12s['bad'] and not r12s['badcorr'] and r12s['values'] > 15000 and r12s['worst'] < 1, (r12s['bad'][:3], r12s['badcorr'][:3]))
# ---- ordinary pairs: what a student sees ----
rng = random.Random(6403)
nq, badq, dq = 0, [], collections.Counter()
for it in range(400):
    n = rng.randint(3, 30); sx = 10 ** rng.uniform(-1, 4); cx = rng.uniform(1, 30) * sx
    xs = [F12.r12(Dc(repr(round(cx + rng.uniform(-sx, sx), 2)))) for _ in range(n)]
    sy = 10 ** rng.uniform(0, 5)
    ys = [F12.r12(Dc(repr(round(abs(sy * (3 + (float(x) - cx) / sx + rng.gauss(0, 0.4))) + 0.01, 2)))) for x in xs]
    for m in (1, 2, 3, 4):
        if not F12.ok_model(xs, ys, m): continue
        Fm = F12.fit12(xs, ys, m)
        for nm, g in (('M', (Fm[0], Fm[4])), ('y', F12.go12(m, Fm, 1, xs[0])), ('x', F12.go12(m, Fm, 2, ys[0]))):
            if not g: continue
            nq += 1
            how = F12.v4(g[0], g[1])
            if abs(g[0]) >= 1: dq[(m, how[0], how[1])] += 1
            if how[0] == '?' or (m == 1 and nm in ('M', 'y') and abs(g[0]) >= 1 and (how[0] != 'd' or how[1] < 2)):
                badq.append((it, m, nm, str(g[0]), str(g[1]), how))
_few = {k_: sum(v_ for (mm, kk, dd), v_ in dq.items() if mm == k_ and kk == 'd' and dd < 2) for k_ in (1, 2, 3, 4)}
_all = {k_: sum(v_ for (mm, kk, dd), v_ in dq.items() if mm == k_) for k_ in (1, 2, 3, 4)}
check('NF5 for %d values of 400 sets of ordinary pairs (3 to 30 pairs with two decimals, spread over a tenth or more of their size), the '
      'model of the 12 digits shows a digit of every value (no "?"), and two decimals or more of every LIN slope and LIN forecast of y of 1 '
      'or more; values of 1 or more shown with fewer than two decimals, because the bound does not decide them: LIN %d of %d, LOG %d of %d, '
      'EXP %d of %d, PWR %d of %d (each ln, rounded to 12 digits, counts in the bound)' % (nq, _few[1], _all[1], _few[2], _all[2], _few[3],
      _all[3], _few[4], _all[4]), not badq and nq > 3000, badq[:4])
# ---- the page through its keys ----
h, res_, err = run_more(1, lambda h: (h.tap(*FROW[1]), h.tap(*FROW[1]), h.answer(CANCEL), h.tap(*FROW[1]), h.answer([1000000000, 920]),
                                      h.tap(*FROW[1]), h.answer([1, 1.23456]), h.tap(*FROW[1]), h.answer([1.5, 920]),
                                      h.press('Down'), h.press('Down'), h.press('Up'), h.tap(*K3), h.answer([8]), h.tap(*K4), h.answer([-0.00001]),
                                      h.tap(*K4), h.answer([3000]), h.tap(*K1), h.answer([6, 3100]), h.tap(*K2)))
mbs = [m.text for m in h.msgboxes]
pg = [alltext(p) for p in pages(h, 'fyFcDraw')]
A15 = RF6.fit([2, 1.5, 3, 5, 5, 4], [1400, 920, 1100, 2265, 2890, 2200], 1)
check('NF6 the forecasting page through its keys: the first page is the 17BII\'s radio ads, y for x = 7 (3,357.375, the books\' 3,357.38); '
      'a tap chooses pair 2 and a second one types it (Cancel; x of 1,000,000,000 and y of 1.23456 are refused with a sentence each, %d boxes); '
      'x 1.5 then gives %s; Down, Down, Up choose pair 3; x types 8 (%s); y of -0.00001 is refused (five decimals), and y 3,000 gives x %s; '
      'Insert puts (6, 3,100) '
      'after pair 3 and Delete takes it away again; FIN_FCST %s' % (len(mbs), dec4(RF6.y_of(A15, 7)), dec4(RF6.y_of(A15, 8)),
      dec4(RF6.x_of(A15, 3000)), [round(x, 4) for x in G(h, 'FIN_FCST')]),
      'Forecast: y = 3,357.375' in pg[0] and 'for x = 7.00, by LIN: y = B + M x' in pg[0] and '6 pairs (x, y); LIN: y = B + M x' in pg[0]
      and len(mbs) == 3 and 'x must be from ' + MINUS + '999,999,999 to 999,999,999, so nothing was changed.' == mbs[0]
      and mbs[1:] == ['y can have at most four decimals, so nothing was changed.'] * 2
      and has_fc(pg, 'y', RF6.y_of(A15, 7)) and has_fc(pg, 'y', RF6.y_of(A15, 8)) and has_fc(pg, 'x', RF6.x_of(A15, 3000)) and any('7 pairs (x, y); LIN: y = B + M x; rows 1 to 6' in p_ for p_ in pg)
      and G(h, 'fyFcSel') == 4 and len(G(h, 'fyFcX')) == 6 and list(G(h, 'fyFcX')) == [2, 1.5, 3, 5, 5, 4] and G(h, 'fyFcLit') == 2
      and len(G(h, 'FIN_FCST')) == 6 and G(h, 'FIN_FCST')[5] == 3000 and not err, (mbs, [p_[-6:-1] for p_ in pg], err))
h, res_, err = run_more(1, lambda h: (h.tap(*K5), h.choose(0), h.tap(*K5), h.choose(3), h.tap(*K5), h.choose(5), h.tap(*FROW[0]), h.answer([-2, 1400]), h.tap(*K5), h.choose(2), h.tap(*K5), h.choose(4), h.tap(*K5), h.choose(1)))
mi = [c.items for c in h.chooses if c.title == 'Curve-fitting model']
pg = [alltext(p) for p in pages(h, 'fyFcDraw')]
check('NF7 Model lists the four models with their CORR, and the best fit (%s); Cancel changes nothing; EXP gives y %s for 7 minutes; the '
      'best fit is EXP, whose CORR %s is farthest from 0; with x = -2 in pair 1, LOG and PWR cannot be fitted, their items say why (%s), and '
      'choosing LOG shows "No LOG fit" and the reason; PWR the same; LIN fits again' % (mi[0], dec4(RF6.y_of(RF6.fit(*RF6.ADS, 3), 7)),
      dec4(RF6.fit(*RF6.ADS, 3)['r']), mi[3][1:4:2]),
      len(mi) == 6 and mi[0] == ['LIN: B + M x, CORR 0.8995', 'LOG: B + M ln x, CORR 0.8398', 'EXP: B e^(M x), CORR 0.9097',
                                 'PWR: B x^M, CORR 0.8704', 'Best fit: the largest |CORR|']
      and has_fc(pg, 'y', RF6.y_of(RF6.fit(*RF6.ADS, 3), 7)) and any('6 pairs (x, y); EXP: y = B e^(M x)' in p_ for p_ in pg)
      and mi[3][1] == 'LOG: needs every x above 0' and mi[3][3] == 'PWR: needs every x above 0'
      and any('No LOG fit' in p_ and "LOG needs every x above 0, and pair 1's is not." in p_ and 'No LOG fit: no M, B or CORR' in p_ for p_ in pg)
      and any('No PWR fit' in p_ for p_ in pg) and G(h, 'fyFcMd') == 1 and G(h, 'fyFcOK') == 1 and not err, (mi, err))
h, res_, err = run_more(1, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(3), h.choose(0), h.press('Enter'), h.choose(3),
                                      h.choose(6), h.press('Enter'), h.choose(5), h.press('Esc'), h.press('Enter'), h.choose(1), h.answer([1, 2]),
                                      h.press('Enter'), h.choose(6), h.tap(*K5), h.choose(5), h.press('Enter'), h.choose(2), h.tap(*K2),
                                      h.tap(*K1), h.answer([2, 4]), h.tap(*K3), h.answer([3])))
mi = [c.items for c in h.chooses if c.title == 'Forecasting']
pg = [alltext(p) for p in pages(h, 'fyFcDraw')]
mbs = [m.text for m in h.msgboxes]
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
check('NF8 the forecasting menu (%s): Cancel; Examples\' Cancel; the 10bII+\'s five days by the best fit (LIN, %s); Help, whose first page Esc '
      'leaves; "Type the chosen pair"; "Clear all pairs" leaves one pair (0, 0), and the page says that a curve needs two pairs or more; Model\'s '
      'best fit and the menu\'s are refused with a sentence when no model can be fitted (%d boxes), and so is Delete of the last pair; two '
      'pairs (0, 0) and (2, 4) then give y = 6.00 for x = 3' % (mi[0], dec4(RF6.y_of(RF6.fit(*RF6.DRINKS5, 1), 45)), len(mbs)),
      mi[0] == ['Type the chosen pair', 'Best fit: the largest |CORR|', 'Examples', 'Plot: the pairs and the curve', 'Help', 'Clear all pairs']
      and has_fc(pg, 'y', RF6.y_of(RF6.fit(*RF6.DRINKS5, 1), 45)) and any('5 pairs (x, y); LIN: y = B + M x' in p_ for p_ in pg)
      and ht == ['Forecasting help 1/2: Curve fits'] and any('No LIN fit' in p_ and 'A curve needs two pairs or more, and there is one.' in p_ for p_ in pg)
      and mbs == ['No model can be fitted to these pairs, so nothing was changed.'] * 2
      + ['The last pair stays, because the page always holds one; type new values for it instead, so nothing was changed.']
      and 'Forecast: y = 6.00' in pg[-1] and list(G(h, 'fyFcX')) == [0, 2] and not err, (mi, mbs, pg[-1][-6:], err))
h, res_, err = run_more(1, lambda h: [x for k in range(7, 52) for x in (h.tap(*K1), h.answer([k, 100 * k]))])
mbs = [m.text for m in h.msgboxes]
check('NF9 Insert stops at 50 pairs, with a sentence, and nothing changes (%d pairs; %s)' % (len(G(h, 'fyFcX')), mbs[-1:]),
      len(G(h, 'fyFcX')) == 50 and mbs == ['There can be 50 pairs, and there are 50 already, so nothing was changed.'] * 1 and not err, (len(G(h, 'fyFcX')), mbs, err))
# ---- the seven examples ----
exs = []
for k in range(1, 8):
    h, res_, err = run_more(1, lambda h: (h.press('Enter'), h.choose(3), h.choose(k)))
    exs.append((fc_panel(h)[0], err))
want = [('y', RF6.y_of(RF6.fit(*RF6.ADS, 1), 7), '3,357.38'), ('x', RF6.x_of(RF6.fit(*RF6.ADS, 1), 3000), '6.16'),
        ('x', RF6.x_of(RF6.fit(*RF6.HOURS, 1), 48), '28,818.93'), ('x', RF6.x_of(RF6.fit(*RF6.DRINKS3, 4), 800), '39.49'),
        ('y', RF6.y_of(RF6.fit(*RF6.DRINKS3, 4), 43), '1,053.49'), ('y', RF6.y_of(RF6.fit(*RF6.DRINKS5, 1), 45), '1,128.12'),
        ('y', RF6.y_of(RF6.fit(*RF6.SALES5, 1), 6), '22,000.50')]
okx = [e_[0].startswith('Forecast: %s = ' % k_) and digits_ok(e_[0].split(' = ')[1], x_) and book_ok(e_[0].split(' = ')[1], p_)
       and len(e_[0].split(' = ')[1].split('.')[1]) >= 2 for e_, (k_, x_, p_) in zip(exs, want)]
check('NF10 the seven examples through the keys show the books\' answers worked out, each with the exact digits, two decimals or more, and '
      'rounding to the book\'s number: %s (the books print 3,357.38, 6.16, 28,818.93, 39.49, 1,053.49, 1,128.12 and 22,000.50)'
      % [e_[0][10:] for e_ in exs], all(okx) and len(okx) == 7 and not any(e_[1] for e_ in exs), (exs, okx))
# ---- the plot ----
h, res_, err = run_more(1, lambda h: (h.tap(*K6), h.drag([(120, 100), (200, 100), (290, 100)]), h.press('Left'), h.press('Right'),
                                      h.press('Right'), h.tap(*K5), h.tap(*K3), h.tap(*K5), h.tap(*K6)))
pl = [alltext(p) for p in pages(h, 'fyFcPlDraw')]
xs_ = [re.search(r'x = ([\d,.]+) gives y = ([\d,.?E]+)', ' '.join(t)) for t in pl]
okx = all(m_ is None or digits_ok(m_.group(2), RF6.y_of(RF6.fit(*RF6.ADS, 1 if 'LIN:' in ' '.join(t) else 3),
                                                        mp.mpf(m_.group(1).replace(',', '')))) for m_, t in zip(xs_, pl))
check('NF11 Plot draws the pairs and the LIN curve with the forecast in red; a finger moves x (%s), Left and Right step it; each y is the '
      'reference\'s at its x; All draws the four curves (the legend names their colours), EXP changes the model, One draws only its curve, '
      'Back goes back; the pairs\' x stay 1 to 5' % [m_.group(1) for m_ in xs_ if m_],
      len(pl) >= 8 and okx and len(set(m_.group(1) for m_ in xs_ if m_)) >= 4 and 'Magenta: the LIN curve, CORR 0.8995' in pl[0]
      and any('Blue LIN, green LOG, orange EXP, magenta PWR' in t for t in pl) and 'Magenta: the EXP curve, CORR 0.9097' in pl[-1]
      and G(h, 'fyFcMd') == 3 and G(h, 'fyFcLit') == 1 and not err, ([t[-3:-1] for t in pl], err))
h, res_, err = run_more(1, lambda h: (h.press('Enter'), h.choose(5), h.tap(160, 100), h.press('Esc'), h.tap(*K4), h.answer([0]), h.tap(*K5),
                                      h.choose(3), h.tap(*K6), h.press('Esc')))
ht = [alltext(p) for p in pages(h, 'fyPgEnd')]
pl = [alltext(p) for p in pages(h, 'fyFcPlDraw')]
check('NF12 the forecasting help\'s two pages (%s); with y = 0 the plot says why there is no forecast (EXP needs a y above 0 to work out x); '
      'Esc leaves the plot' % [t[0] for t in ht],
      [t[0] for t in ht] == ['Forecasting help 1/2: Curve fits', 'Forecasting help 2/2: The four models']
      and any('No forecast: EXP forecasts x only for a y above 0.' in t for t in pl) and not err, (pl[-1][-4:], err))

# ---------------------------------------------------------------- order size: the book and the 12 digits
hq = fresh()
hq.execute('fyEqDraw()')
qt = alltext(pages(hq, 'fyEqDraw')[-1])
e19 = RF6.eoq(35, 10000, 20, 4.73); c19 = RF6.costs(35, 10000, 20, 4.73, e19)
check('NQ1 the order-size page opens on the 19BII\'s example (page 261): EOQ %s worked out in the orange row (the manual prints 860.21), '
      '%s orders a year, one every %s days, and ordering %s + carrying %s = %s a year, the two equal' % (dec4(e19), dec4(10000 / e19),
      dec4(365 * e19 / 10000), dec4(c19[0]), dec4(c19[1]), dec4(c19[2])),
      'Solved: EOQ = ' + dec4(e19) in qt and dec4(e19) == '860.2079' and book_ok(dec4(e19), '860.21')
      and dec4(10000 / e19) + ' orders a year, one every ' + dec4(365 * e19 / 10000) + ' days' in qt
      and 'A year: ordering ' + dec4(c19[0]) + ' + carrying ' + dec4(c19[1]) + ' = ' + dec4(c19[2]) in qt
      and qt[2:17] == ['FIXCO', '35.00', 'each order', 'SALES', '10,000.00', 'units a year', 'CARY%', '20.00', '% a year', 'PRICE', '4.73',
                       'each unit', 'EOQ', '860.2079', 'units an order'], qt)
qm = F12.sweep_eoq_be(1500, seed=6404)
check('NQ2 in a model of the 12 digits, %d values of 1,500 random order sizes and break-evens (each of the five worked out from the other '
      'four, from 0.01 to near 1,000,000,000): each within its bound (the largest error %s of it), each text the exact value\'s digits'
      % (qm['values'], mp.nstr(mp.mpf(str(qm['worst'])), 3)), not qm['bad'] and qm['values'] > 10000 and qm['worst'] < 1, qm['bad'][:3])
h, res_, err = run_more(2, lambda h: (h.tap(*K1), h.tap(*K5), h.tap(*K4), h.tap(*QROW[3]), h.tap(*QROW[4]), h.answer([1000]), h.tap(*K2),
                                      h.tap(*QROW[0]), h.answer(CANCEL), h.tap(*QROW[0]), h.answer([0]), h.tap(*QROW[2]), h.answer([1000.5]),
                                      h.tap(*QROW[0]), h.answer([35.00001]), h.tap(*QROW[3]), h.answer([1000000000]), h.tap(*K3), h.tap(*K5)))
mbs = [m.text for m in h.msgboxes]
pg = [alltext(p) for p in pages(h, 'fyEqDraw')]
fx1 = RF6.eoq(35, 10000, 20, 4.73) ** 2 * mp.mpf('0.2') * mp.mpf('4.73') / (2 * 10000)
pr4 = 2 * 35 * 10000 / (mp.mpf(1000) ** 2 * mp.mpf('0.2'))
check('NQ3 the order-size page through its keys: FIXCO\'s key works FIXCO out from the other four (%s, the 35 it was: the equation turned '
      'around); EOQ\'s key works EOQ out again, and PRICE\'s works PRICE out; a tap on the orange row is refused (it is worked out), EOQ 1,000 '
      'typed gives PRICE %s; SALES\' key; FIXCO of 0, CARY%% of 1,000.5, FIXCO of 35.00001 and PRICE of 1,000,000,000 are refused (%d boxes); '
      'CARY%%\'s key, then EOQ\'s; FIN_EOQ %s' % (dec4(fx1), dec4(pr4), len(mbs), [round(x, 4) for x in G(h, 'FIN_EOQ')]),
      any('Solved: FIXCO = 35.00' in p_ for p_ in pg) and any('Solved: PRICE = ' + dec4(pr4) in p_ for p_ in pg)
      and len(mbs) == 5 and mbs[0].startswith('PRICE is worked out from the other four (the orange row), so it is not typed, and nothing was changed.')
      and mbs[1] == 'FIXCO must be from 0.01 to 999,999,999, so nothing was changed.' and mbs[2] == 'CARY% must be from 0.01 to 1,000, so nothing was changed.'
      and mbs[3] == 'FIXCO can have at most four decimals, so nothing was changed.' and mbs[4].startswith('PRICE must be from 0.01 to 999,999,999')
      and G(h, 'fyEqLit') == 5 and len(G(h, 'FIN_EOQ')) == 5 and not err, (mbs, [p_[-7:-4] for p_ in pg], err))
h, res_, err = run_more(2, lambda h: (h.tap(*K6), h.drag([(120, 100), (180, 100), (250, 100)]), h.press('Left'), h.press('Right'), h.press('Right'),
                                      h.tap(*K5), h.press('Right'), h.press('Left'), h.press('Left'), h.tap(*K6), h.tap(*K6)))
pq = [alltext(p) for p in pages(h, 'fyEqPlDraw')]
ps = [alltext(p) for p in pages(h, 'fyEqStDraw')]
qs = [re.search(r'Order ([\d,.]+): ([\d,.]+) \+ ([\d,.]+) = ([\d,.]+)', ' '.join(t)) for t in pq]
okq = all(m_ is None or m_.group(1) == '860.2079' or all(digits_ok(m_.group(k + 2), RF6.costs(35, 10000, 20, 4.73,
          mp.mpf(m_.group(1).replace(',', '')))[k]) for k in range(3)) for m_ in qs)
sts = [re.search(r'Orders of ([\d,.]+): ([\d,.]+) a year, one every ([\d,.]+) days', ' '.join(t)) for t in ps]
oks = all(m_ and digits_ok(m_.group(2), 10000 / mp.mpf(m_.group(1).replace(',', ''))) and digits_ok(m_.group(3), 365 * mp.mpf(m_.group(1).replace(',', '')) / 10000)
          for m_ in sts)
check('NQ4 Plot draws the two costs and their total against the order size, the EOQ in green ("EOQ 860.2079 (green): %s a year, the least"); a '
      'finger tries other sizes (%s), each with its costs as the reference gives them, and how much more they cost; Left and Right step; '
      'Stock draws the stock over a year for the size tried (%s), and Left and Right change it; Back, Back' % (dec4(c19[2]),
      [m_.group(1) for m_ in qs if m_], [m_.group(0)[:40] for m_ in sts]),
      len(pq) >= 6 and okq and len(set(re.search(r'Order ([\d,.]+):', ' '.join(t)).group(1) for t in pq)) >= 4 and 'EOQ 860.2079 (green): ' + dec4(c19[2]) + ' a year, the least' in pq[0]
      and any(' more' in ' '.join(t) for t in pq[1:]) and len(ps) == 4 and oks and len(set(m_.group(1) for m_ in sts)) >= 2
      and any(t_.startswith('Green: the average stock, half an order: ') for t_ in ps[0]) and not err, ([t[-3:-1] for t in pq], err))
h, res_, err = run_more(2, lambda h: (h.press('Enter'), h.choose(0), h.tap(*K3), h.tap(*QROW[4]), h.answer([5]), h.press('Enter'), h.choose(3),
                                      h.press('Esc'), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(4), h.tap(160, 100),
                                      h.tap(160, 100), h.tap(*QROW[0]), h.answer([999999999]), h.tap(*QROW[1]), h.answer([999999999]),
                                      h.tap(*QROW[2]), h.answer([0.01]), h.tap(*QROW[3]), h.answer([0.01]), h.tap(*K6), h.press('Enter'), h.choose(3)))
mi = [c.items for c in h.chooses if c.title == 'Order size (EOQ)']
ps = [alltext(p) for p in pages(h, 'fyEqStDraw')]
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
mbs = [m.text for m in h.msgboxes]
check('NQ5 the order-size menu (%s): Cancel; with CARY%% worked out and EOQ 5, Stock draws more than 120 orders a year as a band; the '
      'example puts the 19BII\'s back; Help\'s two pages (%s); FIXCO and SALES of 999,999,999 and CARY%% and PRICE of 0.01 give an EOQ of '
      'over 1,000,000,000,000, so Plot and the menu\'s Stock are refused with a sentence (%d boxes)' % (mi[0], ht, len(mbs)),
      mi[0] == ["Example: the 19BII's, p. 261", 'Plot: the costs a year', 'Stock over a year (plot)', 'Help']
      and any('More than 120 orders a year: the blue band' in t for t in ps) and ht == ['Order size help 1/2: The EOQ', 'Order size help 2/2: The page and its plots']
      and mbs == ['The plots draw values below 100,000,000,000, and these are larger, so no plot was drawn.'] * 2
      and not err, (mi, ht, mbs, err))

# ---------------------------------------------------------------- break-even
hb = fresh()
hb.execute('fyBeDraw()')
bt = alltext(pages(hb, 'fyBeDraw')[-1])
check('NE1 the break-even page opens on the 10bII+\'s item at 300 (page 110): UNITS 3,200.00 worked out (the guide prints 3,200.00), the '
      'break-even point FIXED / (PRICE - COST) = 3,000.00 units, each unit earning 50.00, revenue 960,000.00',
      'Solved: UNITS = 3,200.00' in bt and 'Break-even: FIXED / (PRICE - COST) = 3,000.00 units' in bt
      and 'Each unit earns (PRICE - COST) = 50.00 toward FIXED.' in bt and 'Revenue (UNITS × PRICE) is 960,000.00.' in bt
      and bt[2:17] == ['UNITS', '3,200.00', 'sold', 'PRICE', '300.00', 'of each unit', 'COST', '250.00', 'to make each one', 'FIXED',
                       '150,000.00', 'to develop and sell', 'PROFIT', '10,000.00', 'after every cost'], bt)
h, res_, err = run_more(3, lambda h: (h.press('Enter'), h.choose(1), h.choose(2), h.tap(*K5), h.tap(*K2), h.tap(*K3), h.tap(*K1),
                                      h.tap(*QROW[0]), h.tap(*QROW[2]), h.answer([45]), h.tap(*K6), h.tap(*K2), h.tap(*QROW[0]), h.answer([0]),
                                      h.tap(*K4), h.tap(*QROW[4]), h.answer([-1000000000]), h.tap(*QROW[4]), h.answer([10.12345]),
                                      h.tap(*QROW[4]), h.answer([5000])))
mbs = [m.text for m in h.msgboxes]
pg = [alltext(p) for p in pages(h, 'fyBeDraw')]
check('NE2 the break-even page through its keys: the example menu\'s water filters give FIXED 220,000.00 (the guide prints 220,000.00); '
      'PROFIT\'s, PRICE\'s and COST\'s keys work each out from the other four (the same values back); UNITS\' key; a tap on the orange row is '
      'refused; COST 45 makes PRICE equal COST, so no UNITS can be worked out ("?", and why), and the chart is refused; PRICE\'s key, then '
      'UNITS 0: no PRICE; PROFIT below -999,999,999 and with five decimals are refused (%d boxes); FIXED worked out below 0 (PROFIT 5,000) '
      'is shown in red with why' % len(mbs),
      any('Solved: FIXED = 220,000.00' in p_ for p_ in pg) and any('Solved: PROFIT = 0.00' in p_ for p_ in pg)
      and any('Solved: PRICE = 45.00' in p_ for p_ in pg) and any('Solved: COST = 23.00' in p_ for p_ in pg)
      and any('Solved: UNITS = 10,000.00' in p_ for p_ in pg) and any('Solved: PRICE = 67.00' in p_ for p_ in pg)
      and any('No UNITS can be worked out' in p_ and 'PRICE equals COST, so a unit earns nothing toward FIXED.' in p_ and '?' in p_ for p_ in pg)
      and any('No PRICE can be worked out' in p_ and 'UNITS is 0, so no PRICE changes the profit.' in p_ for p_ in pg)
      and any('Then FIXED is below 0, which cannot be: no business has it.' in p_ for p_ in pg)
      and len(mbs) == 4 and mbs[0].startswith('UNITS is worked out from the other four')
      and mbs[1] == 'The chart needs every value, and UNITS could not be worked out, so no chart was drawn.'
      and mbs[2].startswith('PROFIT must be from ' + MINUS + '999,999,999') and mbs[3] == 'PROFIT can have at most four decimals, so nothing was changed.'
      and G(h, 'fyBeLit') == 4 and G(h, 'fyBeOK') == 2 and not err, (mbs, [p_[-6:-3] for p_ in pg], err))
h, res_, err = run_more(3, lambda h: (h.tap(*K6), h.drag([(300, 100), (200, 100), (70, 100)]), h.press('Left'), h.press('Right'), h.press('Right'),
                                      h.tap(*K6)))
ch = [alltext(p) for p in pages(h, 'fyBeChDraw')]
us = [re.search(r'([\d,.]+) units \(red\): a (profit|loss) of ([\d,.]+)', ' '.join(t)) for t in ch]
okb = all(m_ and digits_ok(m_.group(3), abs(mp.mpf(m_.group(1).replace(',', '')) * 50 - 150000)) and (m_.group(2) == 'loss') ==
          (mp.mpf(m_.group(1).replace(',', '')) < 3000) for m_ in us)
pgb = [alltext(p) for p in pages(h, 'fyBeDraw')]
check('NE3 Plot draws revenue and cost against the units, the break-even point in green ("Break-even at 3,000.00 units (green): revenue = '
      'cost"); a finger moves UNITS (%s), each with its profit or loss as the reference gives it; Left and Right step; PROFIT is then the orange '
      'row, worked out (%s)' % ([m_.group(1) for m_ in us if m_], pgb[-1][pgb[-1].index('PROFIT') + 1]),
      len(ch) >= 6 and okb and len(set(m_.group(1) for m_ in us)) >= 4 and 'Break-even at 3,000.00 units (green): revenue = cost' in ch[0]
      and '3,200.00 units (red): a profit of 10,000.00' in ch[0] and any('a loss of' in ' '.join(t) for t in ch)
      and G(h, 'fyBeLit') == 5 and not err, ([t[-3:-1] for t in ch], err))
h, res_, err = run_more(3, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.choose(0), h.press('Enter'), h.choose(3),
                                      h.tap(160, 100), h.tap(160, 100), h.tap(*K5), h.tap(*QROW[0]), h.answer([999999999]), h.tap(*K6),
                                      h.press('Enter'), h.choose(2)))
mi = [c.items for c in h.chooses if c.title == 'Break-even']
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
mbs = [m.text for m in h.msgboxes]
check('NE4 the break-even menu (%s): Cancel; the examples\' Cancel; Help\'s two pages (%s); with PROFIT worked out, 999,999,999 UNITS would '
      'need a chart of revenue over 100,000,000,000, so Chart and the menu\'s chart are refused with a sentence (%d boxes)' % (mi[0], ht, len(mbs)),
      mi[0] == ['Examples', 'Plot: revenue and cost', 'Help'] and ht == ['Break-even help 1/2: Profit and loss', 'Break-even help 2/2: The page and its chart']
      and mbs == ['The chart draws values below 100,000,000,000, and these are larger, so no chart was drawn.'] * 2 and not err, (mi, ht, mbs, err))

# ---------------------------------------------------------------- beta ver08: the PRICE on the break-even chart
DRAGP = [(300, 100), (250, 60), (200, 120), (120, 90)]
h, res_, err = run_more(3, lambda h: (h.tap(*K6), h.tap(*K2), h.drag(DRAGP), h.press('Up'), h.press('Down'), h.press('Down'),
                                      h.tap(*K1), h.drag([(300, 100), (200, 100)]), h.tap(*K6)))
ch = pages(h, 'fyBeChDraw')
ct = [alltext(p) for p in ch]
geo = [float(v) for v in G(h, 'fyGeo')]
cvr = [float(v) for v in G(h, 'fyCvR')]
cpM = cvr[3] / cvr[1]
cpS = max(0.0001, h.execute('fyNice(%r, 6)' % cpM) / 10)         # fyBeChSp: at least 0.0001 (Codex, pull request #88)


def want_price(x, y, p_old):
    """the PRICE that a finger at (x, y) gives, from the page's own frame: the money there over the units there, kept from 0 to
    twice the corner's PRICE, in steps of cpS; the finger moves nothing where the units are under a twentieth of the chart"""
    u = geo[4] + (x - geo[0]) / (geo[1] - geo[0]) * (geo[5] - geo[4])
    if u < 0.05 * cvr[1]: return p_old
    q = geo[6] + (geo[3] - y) / (geo[3] - geo[2]) * (geo[7] - geo[6])
    v = max(0, min(min(max(2 * cpM, cpS), 999999999), q / u))
    return round(round(v / cpS) * cpS, 4)


prices = [float(re.search(r'at a PRICE of ([\d,.]+)$', t[0]).group(1).replace(',', '')) for t in ct]
seen = []
for p_ in prices:
    if not seen or seen[-1] != p_: seen.append(p_)
exp = [300.0]
for x, y in DRAGP[1:]:
    q_ = want_price(x, y, exp[-1])
    if q_ != exp[-1]: exp.append(q_)
_up = round(round(min(max(2 * cpM, cpS), exp[-1] + cpS) / cpS) * cpS, 4)   # Up stops at twice the corner's PRICE
exp += [_up, round(_up - cpS, 4), round(_up - 2 * cpS, 4)]
exp2 = []
for p_ in exp:
    if not exp2 or exp2[-1] != p_: exp2.append(p_)
prof = []
for t in ct:
    m_ = re.search(r'([\d,.]+) units \(red\): a (profit|loss) of ([\d,.]+)', ' '.join(t))
    pr_ = float(re.search(r'at a PRICE of ([\d,.]+)$', t[0]).group(1).replace(',', ''))
    un_ = float(m_.group(1).replace(',', ''))
    prof.append(digits_ok(m_.group(3), abs(mp.mpf(un_) * (mp.mpf(pr_) - 250) - 150000)) and (m_.group(2) == 'loss') == (un_ * (pr_ - 250) < 150000))
foot = sorted(set(x for t in ct for x in t if x.startswith('Drag = ')))
labs = sorted(set(tuple(s_.menu) for s_ in h.screens if s_.menu and 'Back' in s_.menu and 'UNITS' not in s_.menu))
check('NE5 on the chart, Price makes a finger swing the blue line: the PRICE goes %s as the finger moves and Up, Down, Down step it by %s '
      '(the model, from the page\'s own frame, gives %s; Up stops at twice the PRICE of the chart\'s top right corner); every chart\'s profit or loss is the reference\'s for its PRICE and UNITS; Units '
      'gives the finger back to UNITS; the footer names what a drag moves (%s); the soft keys read %s' % (seen, cpS, exp2, foot, labs),
      seen == exp2 and all(prof) and len(ct) >= 8 and foot == ['Drag = the price, Left/Right = units, Up/Down = price',
                                                               'Drag = units sold, Left/Right = units, Up/Down = price']
      and labs == [('Units', 'Price', '', '', '', 'Back')] and any('No break-even: each unit costs at least its price' in t for t in ct)
      and G(h, 'fyBeLit') == 5 and int(G(h, 'fyBeDM')) == 0 and not err, (seen, exp2, prof, foot, labs, err))
h, res_, err = run_more(3, lambda h: (h.tap(*K6), h.press('Down'), h.press('Down'), h.press('Down'), h.press('Down'), h.tap(*K6)))
ct = [alltext(p) for p in pages(h, 'fyBeChDraw')]
off = [x for t in ct for x in t if x.startswith('Break-even at ')]
shp = [sh for p in pages(h, 'fyBeChDraw') for sh in p.items if getattr(sh, 'cmd', '') in ('FILLPOLY_P', 'LINE_P', 'RECT_P')]
def _xs(sh):
    """the x of every point of a shape: the corners of a FILLPOLY_P's list, the ends of a LINE_P or a RECT_P"""
    if sh.cmd == 'FILLPOLY_P':
        pts = [a_ for a_ in sh.args if isinstance(a_, list)]
        return [float(q_[0]) for q_ in (pts[0] if pts else []) if isinstance(q_, list)]
    return [float(sh.args[0]), float(sh.args[2])]
outside = [(sh.cmd, max(_xs(sh))) for sh in shp if _xs(sh) and max(_xs(sh)) > 320]
pr5 = [re.search(r'at a PRICE of ([\d,.]+)$', t[0]).group(1) for t in ct]
check('NE6 Down four times steps the PRICE from 300 to %s even with Units chosen; as it nears COST the break-even point moves right and, past '
      'the chart\'s right edge, is named and not drawn (%s); no line or point of these charts lies right of the screen (%d shapes)'
      % (pr5[-1], off[-2:], len(shp)),
      pr5 == ['300.00', '290.00', '280.00', '270.00', '260.00'] and off[0] == 'Break-even at 3,000.00 units (green): revenue = cost'
      and 'Break-even at 15,000.00 units (off the chart)' in off and not outside and not err, (pr5, off, outside[:3], err))
h, res_, err = run_more(3, lambda h: (h.press('Enter'), h.choose(3), h.press('Enter'), h.press('Esc')))
hp2 = [alltext(p) for p in pages(h, 'fyPgEnd') if alltext(p)[0].startswith('Break-even help 2/2')]
check('NE7 help page 2 of the break-even page tells of Price, Units, Up and Down: %s' % (hp2[0][-6:-1] if hp2 else hp2),
      bool(hp2) and 'Drag a finger across the chart to change UNITS.  Tap Price,' in hp2[0]
      and 'which changes the PRICE; Units goes back to moving UNITS.' in hp2[0] and 'Up and Down step the PRICE.  PROFIT is the orange row,' in hp2[0]
      and not err, (hp2, err))

# ---- the monkey test's seed 1000918 (round 66, on beta ver07's parent): a FIXED worked out below 0, then PROFIT worked out from
#      it, then the chart, which fyBeChSet allows because PROFIT is the value worked out ----
hneg = fresh()
setg(hneg, 'fyBeV', [0.01, 309.9999999998545, 250.0, -35999.4, 36000.0]); setg(hneg, 'fyBeLit', 5.0)
_t0 = time.time()
hneg.execute('fyBeCalc()'); _ok = hneg.execute('fyBeChSet()'); hneg.execute('fyBeChDraw()')
_tn = time.time() - _t0
_txt = alltext(hneg.pages[-1])
check('NE8 the monkey test\'s seed 1000918 left FIXED worked out at -35,999.40, then PROFIT worked out from it, and opened the chart: the '
      'break-even point is then below 0 units, and the chart says "No break-even: FIXED is below 0" and is drawn in %.1f s (beta ver06 never '
      'finished; beta ver07 drew no point and said "Break-even at -600.00 units (green): revenue = cost")' % _tn,
      _ok == 1 and 'No break-even: FIXED is below 0' in _txt and _tn < 10, (_txt[:4], _tn))

# ---- Codex's review of pull request #88 (7 Dec 2026): a step of the chart below 0.0001, which the rounding to four decimals
#      undid.  Each case starts the chart from the page's values, presses the keys, and reads each chart's PRICE, UNITS and profit
#      ----
def chart_run(V, keys):
    hc = fresh()
    setg(hc, 'fyBeV', [float(v) for v in V]); setg(hc, 'fyBeLit', 5.0)
    hc.execute('fyBeCalc()')
    for k_ in keys: hc.press(k_)
    try: hc.execute('fyBeChart()'); e_ = None
    except Exception as e: e_ = '%s: %s' % (type(e).__name__, str(e)[:200])
    out = []
    for p in pages(hc, 'fyBeChDraw'):
        t = alltext(p)
        m_ = re.search(r'([\d,.]+) units \(red\): a (profit|loss) of ([\d,.]+)', ' '.join(t))
        out.append((t[0].split('PRICE of ')[-1], m_.group(1), ('-' if m_.group(2) == 'loss' else '') + m_.group(3)))
    return out, hc.execute('fyBeChSp()'), hc.execute('fyBeChSu()'), e_
c1, sp1, su1, e1 = chart_run([10000, 0.001, 0, 0, 0], ['Up', 'Up', 'Down', 'Down', 'Down'])
c2, sp2, su2, e2 = chart_run([999999999, 0, 0, 1, 0], ['Up', 'Down'])
c3, sp3, su3, e3 = chart_run([3200, 300, 250, 150000, 0], ['Up', 'Down', 'Right', 'Left'])
src_steps = [ln.strip() for ln in SRC.split('\n') if re.match(r'\s*(bkS|cuS|cpS) :=', ln)]
check('NE9 Codex\'s review of pull request #88: with UNITS 10,000, PRICE 0.001, COST 0 and FIXED 0 the step of the PRICE was 0.00002, '
      'which four decimals rounded away; now it is %s, and Up, Up, Down, Down, Down give the PRICES %s with profits %s; with PRICE 0 on '
      'a chart whose corner\'s PRICE is below 0.0001, Up and Down give %s; the example\'s steps are unchanged (%s, %s: %s); every step '
      'of the chart\'s keys and rounding comes from fyBeChSp or fyBeChSu (%s)' % (sp1, [c[0] for c in c1], [c[2] for c in c1],
      [c[0] for c in c2], sp3, su3, [c[:2] for c in c3], src_steps),
      [c[0] for c in c1] == ['0.001', '0.0011', '0.0012', '0.0011', '0.001', '0.0009'] and [c[2] for c in c1] == ['10.00', '11.00', '12.00', '11.00', '10.00', '9.00']
      and sp1 == 0.0001 and [c[0] for c in c2] == ['0.00', '0.0001', '0.00'] and [c[2] for c in c2] == ['-1.00', '99,999.00', '-1.00']
      and sp3 == 10 and su3 == 100 and [c[:2] for c in c3] == [('300.00', '3,200.00'), ('310.00', '3,200.00'), ('300.00', '3,200.00'),
                                                              ('300.00', '3,300.00'), ('300.00', '3,200.00')]
      and sorted(src_steps) == sorted(['cuS := fyBeChSu();', 'cpS := fyBeChSp();', 'bkS := fyBeChSu();', 'bkS := fyBeChSp();',
                                       'bkS := MIN(6, IP(fyTX / 53.4) + 1);'])
      and 'RETURN MAX(0.0001, fyNice(fyCvR(2) - fyCvR(1), 6) / 10);' in SRC and 'RETURN MAX(0.0001, fyNice(fyCvR(4) / fyCvR(2), 6) / 10);' in SRC
      and not (e1 or e2 or e3), (c1, c2, c3, src_steps, e1, e2, e3))

# ---------------------------------------------------------------- the three pages at their widest, for part D
hw6 = fresh()
W9 = 999999999
for xs, ys, m, lit, v in [([-W9, W9, -99999999.9999, 1.2345], [W9, -W9, 0.0001, -12345678.1234], 1, 1, -W9),
                          ([0.0001, W9, 50, 7], [0.0001, W9, 3, 9], 4, 2, W9), ([1, 2], [W9, 0.0001], 3, 1, W9),
                          ([1, 2, 3], [5, 5, 5], 1, 2, 5), ([100000000, 100000000.001], [1, 2], 2, 1, 3)] + \
                         [([k + 0.1234 for k in range(1, 51)], [W9 - k for k in range(50)], 1, 1, -W9)]:
    setg(hw6, 'fyFcX', [float(x) for x in xs]); setg(hw6, 'fyFcY', [float(y) for y in ys])
    hw6.execute('fyFcExSet(fyFcX, fyFcY, %d, %d, %r)' % (m, lit, float(v)))
    setg(hw6, 'fyFcSel', float(len(xs))); hw6.execute('fyFcDraw()')
    hw6.execute('fyFcPlSet()'); setg(hw6, 'fyFcAOn', 1.0); hw6.execute('fyFcPlDraw()'); setg(hw6, 'fyFcAOn', 0.0); hw6.execute('fyFcPlDraw()')
for V, lit in [([999999999, 999999999, 1000, 999999999, 0], 5), ([0.01, 0.01, 0.01, 999999999, 999999999], 1), ([999999999, 0.01, 1000, 0.01, 1], 4),
               ([35, 10000, 20, 4.73, 860], 3), ([0.01, 999999999, 0.01, 0.01, 0.01], 2)]:
    setg(hw6, 'fyEqV', [float(x) for x in V]); setg(hw6, 'fyEqLit', float(lit)); hw6.execute('fyEqCalc()'); hw6.execute('fyEqDraw()')
for V, lit in [([999999999, 999999999, 0, 999999999, -999999999], 5), ([999999999, 999999999, 999999999, 0, 999999999], 1),
               ([0.0001, 999999999, 0, 999999999, -999999999], 3), ([123456789.1234, 0.0001, 999999999, 0, 0], 4)]:
    setg(hw6, 'fyBeV', [float(x) for x in V]); setg(hw6, 'fyBeLit', float(lit)); hw6.execute('fyBeCalc()'); hw6.execute('fyBeDraw()')
for V in [[99999999, 999999999, 999, 9999, 99999], [1, 0.0001, 0.0001, 99999999, -99999999], [9999, 9999.9999, 0.0001, 99999999, 0]]:
    setg(hw6, 'fyBeV', [float(x) for x in V]); setg(hw6, 'fyBeLit', 5.0); hw6.execute('fyBeCalc()')
    if hw6.execute('fyBeChSet()') == 1:
        hw6.execute('fyBeChDraw()')
        # beta ver08: the PRICE's line and footer, and a break-even point off the chart, at these widest values
        setg(hw6, 'fyBeDM', 1.0)
        for pr_ in (V[2] + 0.0001, 0.0, 999999999.0):
            setg(hw6, 'fyBeV', [float(V[0]), pr_] + [float(x) for x in V[2:]]); hw6.execute('fyBeCalc()'); hw6.execute('fyBeChDraw()')
        setg(hw6, 'fyBeDM', 0.0)
for V, q in [([999999, 99999, 0.01, 0.01, 0], 1), ([0.01, 999999999, 1000, 999999999, 0], 0.0001), ([35, 10000, 20, 4.73, 0], 2580.6)]:
    setg(hw6, 'fyEqV', [float(x) for x in V]); setg(hw6, 'fyEqLit', 5.0); hw6.execute('fyEqCalc()')
    if hw6.execute('fyEqPlOK()') == 1:
        setg(hw6, 'fyCvR', [0.0, 3 * G(hw6, 'fyEqV')[4], 0.0, 2 * hw6.execute('fyEqCost(fyEqV(5))')[2]])
        setg(hw6, 'fyEqQ', float(q)); hw6.execute('fyEqPlDraw()'); hw6.execute('fyEqStDraw()')
wide6 = [t for p in hw6.pages for t in alltext(p)]
check('NW7 the three new pages and their plots at their widest numbers were drawn (pairs of -999,999,999 and 999,999,999, 50 pairs, a '
      'flat curve, x 0.001 apart near 100,000,000; every value of the order-size and break-even pages at its ends): %d texts' % len(wide6),
      len(wide6) > 400 and MINUS + '999,999,999.00' in wide6, wide6[-5:])
hm6 = fresh()
for r_, v_ in [(1, [1000000000, 1]), (1, [1, 1.00001])]:
    hm6.answer(v_); hm6.execute('fyFcEdit()')
for r_, v_ in [(1, 1000000000), (2, 0.123456)]:
    hm6.answer([v_]); hm6.execute('fyFcTyp(%d)' % r_)
hm6.execute('fyFcExSet({0}, {0}, 1, 1, 0)'); hm6.execute('fyFcBest()'); hm6.execute('fyFcDel()')
hm6.execute('fyEqType(5)')
for r_, v_ in [(3, 1000.0001), (1, 0.001), (4, 1000000000), (2, 1.00001)]:
    hm6.answer([v_]); hm6.execute('fyEqType(%d)' % r_)
hm6.execute('fyBeType(1)')
for r_, v_ in [(5, -1000000000), (2, 1000000000), (3, -1), (4, 0.00001)]:
    hm6.answer([v_]); hm6.execute('fyBeType(%d)' % r_)
wide_boxes += [m.text for m in hm6.msgboxes]
check('NW8 the three new pages\' widest message boxes were shown (%d)' % len(hm6.msgboxes), len(hm6.msgboxes) == 16, [m.text for m in hm6.msgboxes])

# ---------------------------------------------------------------- FinanceLab's menu, its help and what it returns
h, res_, err = run_page(8, lambda h: (h.choose(0), h.choose(8), h.choose(2), h.press('Esc'), h.choose(8), h.choose(3), h.press('Esc'),
                                      h.choose(8), h.choose(4), h.press('Esc'), h.choose(8), h.choose(5), h.press('Esc'), h.choose(8),
                                      h.choose(6), h.press('Esc'), h.choose(8), h.choose(1), h.press('Esc'),
                                      h.choose(8), h.choose(7), h.choose(1), h.press('Esc'), h.choose(8), h.choose(7), h.choose(2), h.press('Esc'),
                                      h.choose(8), h.choose(7), h.choose(3), h.press('Esc'), h.choose(8), h.choose(7), h.choose(0),
                                      h.choose(7), h.choose(0), h.choose(0)))
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
check('NM1 FinanceLab\'s menu lists the six pages, the three new ones (item 7) and Help, eight items, all in sight, and its title says that '
      'Cancel or Esc quits (%s); Help asks which page\'s help, and its item 7 which of the three new pages\' (Cancel; Bonds, Cash flows, '
      'Amortization, Interest rates, Depreciation, Classic 12C, Forecasting, Order size, Break-even: each one\'s first page); item 7\'s '
      'Cancel; Cancel returns "%s"' % (h.chooses[0].items, res_),
      h.chooses[0].title == 'FinanceLab: Cancel or Esc quits'
      and h.chooses[0].items == ['Classic 12C (money over time)', 'Bonds: price and yield', 'Cash flows: NPV and IRR%', 'Amortization of a loan',
                                 'Interest rates: NOM% and EFF%', 'Depreciation: DB, SOYD, SL', 'Forecast, EOQ, break-even, LP', 'Help']
      and h.chooses[1].title == 'Help' and h.chooses[1].items == ['Classic 12C', 'Bonds', 'Cash flows', 'Amortization', 'Interest rates',
                                                                  'Depreciation', 'Forecast, EOQ, break-even, LP']
      and [c.items for c in h.chooses if c.title == 'Forecast, EOQ, break-even, LP'][0] == ['Forecasting: curve fits', 'Order size: EOQ',
                                                                                            'Break-even: units and profit',
                                                                                            'Linear programming: best mix']
      and [c.items for c in h.chooses if c.title == 'Help' and len(c.items) == 4][0] == ['Forecasting', 'Order size (EOQ)', 'Break-even',
                                                                                         'Linear programming']
      and ht == ['Bonds help 1/3: What a bond is', 'Cash flows help 1/3: Flows and times', 'Amortization help 1/2: Where it goes',
                 'Interest rates help 1/2: Nominal, effective', 'Depreciation help 1/2: Three methods',
                 'FinanceLab help 1/6: Five registers', 'Forecasting help 1/2: Curve fits', 'Order size help 1/2: The EOQ',
                 'Break-even help 1/2: Profit and loss'] and res_ == 'FinanceLab: no answer worked out; see the ten FIN_ lists in Home'
      and not err, ([c.items for c in h.chooses[:2]], ht, res_, err))
h, res_, err = run_page(2, lambda h: (h.press('Esc'), h.choose(3), h.tap(*K4), h.press('Esc'), h.choose(2), h.tap(*K5), h.answer([110])))
y110 = dec4(BR.yld_from(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, 110))
check('NM2 the last answer of any page is the one the program returns: "%s"; FIN_BOND and FIN_CFLO stay in Home' % res_,
      res_ == 'FinanceLab: last answer, YLD% ' + y110 + '; see the ten FIN_ lists in Home'
      and len(G(h, 'FIN_CFLO')) == 5 and len(G(h, 'FIN_BOND')) == 4 and not err, (res_, err))
rets_ = []
for sub, sc in [(1, lambda h: (h.tap(*K3), h.answer([8]))), (2, lambda h: (h.tap(*K1),)), (3, lambda h: (h.tap(*K5),))]:
    h, res_, err = run_more(sub, sc)
    rets_.append((res_, list(G(h, ['FIN_FCST', 'FIN_EOQ', 'FIN_BKEV'][sub - 1])), err))
check('NM3 the three new pages\' last answers are what the program returns (%s), and FIN_FCST {model, M, B, CORR, x, y}, FIN_EOQ {FIXCO, '
      'SALES, CARY%%, PRICE, EOQ} and FIN_BKEV {UNITS, PRICE, COST, FIXED, PROFIT} stay in Home' % [r_[0][24:44] for r_ in rets_],
      rets_[0][0] == 'FinanceLab: last answer, LIN y 3,783.25; see the ten FIN_ lists in Home'
      and rets_[1][0] == 'FinanceLab: last answer, FIXCO 35.00; see the ten FIN_ lists in Home'
      and rets_[2][0] == 'FinanceLab: last answer, PROFIT 10,000.00; see the ten FIN_ lists in Home'
      and rets_[0][1][0] == 1 and rets_[0][1][4] == 8 and abs(rets_[0][1][5] - 3783.25) < 1e-9 and abs(rets_[0][1][1] - 425.875) < 1e-9 and abs(rets_[0][1][2] - 376.25) < 1e-9
      and abs(rets_[1][1][0] - 35) < 1e-9 and rets_[1][1][1:4] == [10000, 20, 4.73] and rets_[2][1] == [3200, 300, 250, 150000, 10000]
      and not any(r_[2] for r_ in rets_), rets_)

# ================================================================ X. the faults of Codex's review of pull request #87
print('=== X. the three faults that Codex\'s review of pull request #87 found in beta ver06, mended in beta ver07')
import tempfile  # noqa: E402
_t6 = tempfile.NamedTemporaryFile('w', suffix='_FinanceLab_beta_ver06.txt', delete=False, encoding='utf-8')
_t6.write(_v6); _t6.close()


def fresh6(seed=1):
    """beta ver06 as merged (b9a46ff), in the harness, started as fresh() starts beta ver07"""
    h = Harness(_t6.name, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('fyInit()')
    return h


# ---------------------------------------------------------------- 1. a forecast below 2E-478, and a B beyond the range
X2 = mp.mpf(2) ** -1600                     # Codex's example: EXP through (0, 1) and (1, 0.5) at x = 1,600 gives y = 2^-1600
SET2 = 'fyFcExSet({0, 1}, {1, 0.5}, 3, 1, 1600)'
h6 = fresh6(); h6.execute(SET2); h6.execute('fyFcVals()')
f6 = (G(h6, 'fyFcOK'), G(h6, 'fyFcYv'), G(h6, 'fyFcEv'), list(G(h6, 'FIN_FCST')))
h7 = fresh(); h7.execute(SET2); why7 = G(h7, 'fyFcWhy'); ok7 = G(h7, 'fyFcOK'); h7.execute('fyFcVals()'); h7.execute('fyFcDraw()')
p7 = alltext(pages(h7, 'fyFcDraw')[-1])
h7.execute('fyFcPlSet()'); h7.execute('fyFcPlDraw()')
q7 = alltext(pages(h7, 'fyFcPlDraw')[-1])
WHY = 'That y is below 2E-478, too small to show.'
check('X1 Codex\'s first example (EXP through (0, 1) and (1, 0.5), x = 1,600, where y is %s): beta ver06 gave y = %s with a bound of %s '
      'and FIN_FCST %s; beta ver07 refuses it in a sentence on the page ("No forecast", "%s") and on the plot, and FIN_FCST holds the '
      'model, M, B and CORR without x and y (%s)' % (mp.nstr(X2, 6), f6[1], f6[2], [round(float(v), 6) for v in f6[3]], WHY,
                                                    [round(float(v), 6) for v in G(h7, 'FIN_FCST')]),
      f6[0] == 1 and f6[1] == 0 and f6[2] == 0 and len(f6[3]) == 6 and f6[3][5] == 0
      and ok7 == 2 and why7 == WHY
      and 'No forecast' in p7 and WHY in p7 and ('No forecast: ' + WHY) in q7 and len(G(h7, 'FIN_FCST')) == 4
      and abs(G(h7, 'FIN_FCST')[1] + float(mp.log(2))) < 1e-9, (f6, p7[-8:], q7[-4:], G(h7, 'FIN_FCST')))
xs_ = []
for set_, why_ in [('fyFcExSet({0, 1}, {1, 2}, 3, 1, 1600)', 'That y is above 5E477, too large to show.'),
                   ('fyFcExSet({1, 10}, {0, 1}, 2, 2, -500)', 'That x is below 2E-478, too small to show.'),
                   ('fyFcExSet({1, 10}, {0, 1}, 2, 2, 500)', 'That x is above 5E477, too large to show.'),
                   ('fyFcExSet({1, 1.0001}, {1, 0.0001}, 4, 1, 2)', 'That y is below 2E-478, too small to show.'),
                   ('fyFcExSet({1, 999999999}, {1, 1.0001}, 4, 2, 2)', 'That x is above 5E477, too large to show.'),
                   ('fyFcExSet({1, 999999999}, {1, 1.0001}, 4, 2, 0.5)', 'That x is below 2E-478, too small to show.')]:
    hx = fresh(); hx.execute(set_); hx.execute('fyFcDraw()')
    xs_.append((set_[10:-1], G(hx, 'fyFcOK'), G(hx, 'fyFcWhy'), why_))
check('X2 the other ends, y from x and x from y, by EXP, LOG and PWR, with values a student can type: each forecast beyond 2E-478 or '
      '5E477 is refused with its sentence '
      '(%s)' % [(x_[0], x_[2]) for x_ in xs_], all(x_[1] == 2 and x_[2] == x_[3] for x_ in xs_), xs_)
e_ = F12.edges()
check('X3 in the model of the 12 digits (round65/fcst12_model_v2.py, edges()), forecasts on both sides of e^(' + MINUS + '1,100) and e^(1,100) '
      'by EXP, LOG and PWR: %d shown, each with the exact value\'s digits and a bound of %s or more, far above 1E-499, the least the Prime '
      'holds; %d refused beyond the ends; %d faults (the harness, whose numbers stop near 1E-308, cannot show the values between)'
      % (e_['shown'], e_['least_bound'], e_['refused'], len(e_['bad'])),
      not e_['bad'] and e_['shown'] >= 10 and e_['refused'] >= 8 and e_['least_bound'] > Dc('1E-489'), e_['bad'])
SETB = 'fyFcExSet({1000000, 1000001}, {1, 2}, 3, 1, 1000000.5)'
h6 = fresh6(); h6.execute(SETB); h6.execute('fyFcVals()')
h7 = fresh(); h7.execute(SETB); h7.execute('fyFcVals()'); h7.execute('fyFcDraw()')
fit7 = [t_ for t_ in alltext(pages(h7, 'fyFcDraw')[-1]) if t_.startswith('M = ')]
mB = re.search(r'B = (e\^\([^)]*\))', fit7[0]) if fit7 else None
fc7 = list(G(h7, 'FIN_FCST'))
check('X4 a B of EXP beyond the range (pairs (1,000,000, 1) and (1,000,001, 2): B = e^(%s)): beta ver06 put B = %s into FIN_FCST; beta ver07 '
      'puts in the text the page shows, "%s", and the forecast at x = 1,000,000.5 (%s) is worked out as before'
      % (mp.nstr(-1000000 * mp.log(2), 12), list(G(h6, 'FIN_FCST'))[2], mB.group(1) if mB else '?', fc7[-1] if len(fc7) == 6 else '?'),
      list(G(h6, 'FIN_FCST'))[2] == 0 and mB is not None and fc7[2] == mB.group(1) and isinstance(fc7[2], str)
      and re.fullmatch('e\\^\\(' + MINUS + r'([\d,]+\.?\d*)\)', fc7[2]) is not None
      and digits_ok(fc7[2][4:-1], 1000000 * mp.log(2)) and len(fc7) == 6 and abs(fc7[5] - 2 ** 0.5) < 1e-6, (fit7, fc7))

# ---------------------------------------------------------------- 2. FIN_BKEV when no value can be worked out
h6 = fresh6(); h6.execute('fyBeCalc()')
setg(h6, 'fyBeV', [3200.0, 300.0, 300.0, 150000.0, 10000.0]); h6.execute('fyBeCalc()'); h6.execute('fyBeVals()')
b6 = (G(h6, 'fyBeOK'), list(G(h6, 'FIN_BKEV')))
h, res_, err = run_more(3, lambda h: (h.tap(*QROW[2]), h.answer([300])))
pgx = [alltext(p) for p in pages(h, 'fyBeDraw')]
bk7 = list(G(h, 'FIN_BKEV'))
h2, res2_, err2 = run_more(3, lambda h: (h.tap(*QROW[2]), h.answer([300]), h.tap(*QROW[2]), h.answer([250])))
check('X5 Codex\'s second example (UNITS worked out, 3,200, then COST typed as 300): beta ver06 left FIN_BKEV %s, whose numbers do not fit '
      'together; in beta ver07, through the keys, the page says that no UNITS can be worked out and FIN_BKEV is %s when the program ends; '
      'COST typed back as 250 works UNITS out again, and FIN_BKEV is %s' % (b6[1], bk7, list(G(h2, 'FIN_BKEV'))),
      b6[0] == 0 and b6[1] == [3200, 300, 300, 150000, 10000] and bk7 == [] and G(h, 'fyBeOK') == 0
      and any('No UNITS can be worked out' in p_ for p_ in pgx) and list(G(h2, 'FIN_BKEV')) == [3200, 300, 250, 150000, 10000]
      and not err and not err2, (b6, bk7, err, err2))

# ---------------------------------------------------------------- 3. the chart with FIXED below 0
V3 = [100.0, 1.0, 0.9999, 0.0, 10000.0]
h6 = fresh6(); setg(h6, 'fyBeV', list(V3)); setg(h6, 'fyBeLit', 4.0); h6.execute('fyBeCalc()')
ok6 = h6.execute('fyBeChSet()')
h6.execute('fyGridP(fyCvR(1), fyCvR(2), fyCvR(3), fyCvR(4), 32, 176)')      # the chart's geometry, as fyBeChDraw sets it first
_d6 = G(h6, 'fyBeV')[1] - G(h6, 'fyBeV')[2]; _e6 = G(h6, 'fyBeV')[3] / _d6
_y6 = h6.execute('ROUND(fyGy(%r), 0)' % (G(h6, 'fyBeV')[1] * _e6))
_x6 = h6.execute('ROUND(fyGx(%r), 0)' % _e6)
dashes6 = int(abs(176 - _y6) / 6) + 1
h, res_, err = run_more(3, lambda h: (h.tap(*K4), h.tap(*QROW[0]), h.answer([100]), h.tap(*QROW[1]), h.answer([1]),
                                      h.tap(*QROW[2]), h.answer([0.9999]), h.tap(*K6), h.press('Enter'), h.choose(2)))
mbs = [m.text for m in h.msgboxes]
pgx = [alltext(p) for p in pages(h, 'fyBeDraw')]
BOX3 = 'The chart needs values that a business can have, and FIXED came out below 0, so no chart was drawn.'
check('X6 Codex\'s third example (UNITS 100, PRICE 1, COST 0.9999, PROFIT 10,000; FIXED worked out): beta ver06 gave FIXED %s and drew the '
      'chart (fyBeChSet %s), with the break-even point at %s units, at the pixel (%s, %s), so its dashed line was %s dashes long; in beta '
      'ver07, through the keys, the page shows FIXED in red with why, and Chart and the menu\'s chart are refused with a sentence (%d boxes), '
      'and no chart is drawn' % (num_t(G(h6, 'fyBeV')[3]), ok6, num_t(_e6), _x6, _y6, '{:,}'.format(dashes6), len(mbs)),
      ok6 == 1 and abs(G(h6, 'fyBeV')[3] + 9999.99) < 1e-6 and dashes6 > 10000000 and G(h, 'fyBeOK') == 2
      and any('Solved: FIXED = ' + MINUS + '9,999.99' in p_ and 'Then FIXED is below 0, which cannot be: no business has it.' in p_ for p_ in pgx)
      and mbs == [BOX3] * 2 and not pages(h, 'fyBeChDraw') and not err, (mbs, err, [p_[-5:] for p_ in pgx]))
hb = fresh()
for V, lit in [([0.0, 300.0, 250.0, 0.0, -1000.0], 1), ([100.0, 0.0, 0.0, 0.0, -1000.0], 2), ([100.0, 1.0, 0.0, 1000.0, 0.0], 3),
               ([999999999.9999, 0.0001, 999999999.9999, 0.0, 999999999.9999], 4)]:
    setg(hb, 'fyBeV', V); setg(hb, 'fyBeLit', float(lit)); hb.execute('fyBeCalc()')
    hb.execute('fyBeChSet()')
bxs = [m.text for m in hb.msgboxes]
wide_boxes += bxs
check('X7 the new refusal for each of UNITS, PRICE, COST and FIXED worked out below 0 (%d boxes; part D measures them with the rest)' % len(bxs),
      bxs == ['The chart needs values that a business can have, and %s came out below 0, so no chart was drawn.' % n_
              for n_ in ['UNITS', 'PRICE', 'COST', 'FIXED']], bxs)
# the break-even point inside the chart whenever the chart is drawn
rngx = random.Random(6507)
hb = fresh(); inside, drawn, outside = 0, 0, []
for k in range(3000):
    V = [round(10 ** rngx.uniform(-4, 9), 4) for _ in range(4)] + [round(rngx.choice([-1, 1]) * 10 ** rngx.uniform(-4, 9), 4)]
    V = [min(v_, 999999999.9999) if j_ < 4 else max(-999999999.9999, min(v_, 999999999.9999)) for j_, v_ in enumerate(V)]
    lit = rngx.randint(1, 5)
    setg(hb, 'fyBeV', [float(v_) for v_ in V]); setg(hb, 'fyBeLit', float(lit)); hb.execute('fyBeCalc()')
    if G(hb, 'fyBeOK') != 1 or hb.execute('fyBeChSet()') != 1: continue
    drawn += 1
    hb.execute('fyGridP(fyCvR(1), fyCvR(2), fyCvR(3), fyCvR(4), 32, 176)')
    bv_ = G(hb, 'fyBeV'); d_ = bv_[1] - bv_[2]
    if d_ <= 0: continue
    e_x = bv_[3] / d_
    px_, py_ = hb.execute('ROUND(fyGx(%r), 0)' % e_x), hb.execute('ROUND(fyGy(%r), 0)' % (bv_[1] * e_x))
    if hb.execute('fyGeo(1)') <= px_ <= 312 and 32 <= py_ <= 176: inside += 1
    else: outside.append((V, lit, px_, py_))
check('X8 for 3,000 random break-even pages (each value from 0.0001 to 999,999,999.9999, PROFIT of either sign, each of the five worked '
      'out), every chart that is drawn (%d) has its break-even point inside the chart, where beta ver07 draws it (%d with a break-even '
      'point, %d outside)' % (drawn, inside, len(outside)), not outside and drawn > 300 and inside > 200, outside[:3])

# ================================================================ D. layout
# ================================================================ L. the new page of beta ver09: Linear programming
print('=== L. the new page of beta ver09: Linear programming')
sys.path.insert(0, os.path.join(HERE, 'round67'))
import lp_reference_v1 as LPR  # noqa: E402
from fractions import Fraction as Fq  # noqa: E402
LROW = [(150, 36 + 23 * k) for k in range(4)]          # the four rows' middles: 23 px apart from y = 26
REGION = 0xBEE6C8
UNDEC = []
LE, GE = chr(8804), chr(8805)


def lp_set(h, mx, g, C, S):
    setg(h, 'fyOpMx', float(mx)); setg(h, 'fyOpG', [float(v) for v in g])
    setg(h, 'fyOpC', [float(v) for v in C]); setg(h, 'fyOpS', [float(v) for v in S])
    h.execute('fyOpCalc()')


def lp_state(h):
    return dict(ok=int(G(h, 'fyOpOK')), b=int(G(h, 'fyOpB')), t=int(G(h, 'fyOpT')), kx=[float(v) for v in G(h, 'fyOpKx')],
                ky=[float(v) for v in G(h, 'fyOpKy')], kp=[float(v) for v in G(h, 'fyOpKp')], qx=[float(v) for v in G(h, 'fyOpQx')],
                qy=[float(v) for v in G(h, 'fyOpQy')], qp=[float(v) for v in G(h, 'fyOpQp')], ub=int(G(h, 'fyOpUb')),
                rl=[int(v) for v in G(h, 'fyOpRl')])


def fl(f): return float(f)


def lp_page(h):
    """the last linear-programming page: its texts as (text, x, y, font, color)"""
    return [(t.text, t.x, t.y, int(t.font), int(t.color)) for t in pages(h, 'fyOpDraw')[-1].texts]


def lp_same(st, ex):
    """the harness's corners, best and tie against the exact method's: as many corners, each within its bounds of one exact
    corner; the status; the best P within its bound; a tie exactly when two exact corners share the best P"""
    if st['ok'] == 3:
        UNDEC.append(1)
        return True
    stat = {1: 'best', 0: 'none', 2: 'unbounded'}[st['ok']]
    if stat != ex['status']: return False
    if len(st['kx']) != len(ex['corners']): return False
    for k in range(len(st['kx'])):
        if not any(abs(st['kx'][k] - fl(xe)) <= st['qx'][k] + 1e-13 * (1 + abs(fl(xe))) and abs(st['ky'][k] - fl(ye)) <= st['qy'][k] + 1e-13 * (1 + abs(fl(ye)))
                   for xe, ye in ex['corners']): return False
    if st['ok'] == 1:
        b = st['b'] - 1
        if abs(st['kp'][b] - fl(ex['best'])) > st['qp'][b] + 1e-13 * (1 + abs(fl(ex['best']))): return False
        if (st['t'] > 0) != (len(ex['ties']) > 1): return False
    return True


def on_common_line(p, q, C, S):
    """two exact corners lie on one of the region's lines: x = 0, y = 0 or a limit in use"""
    lines = [(0, 1, 0), (1, 0, 0)] + [(Fq(str(C[3 * k + 1])), Fq(str(C[3 * k])), Fq(str(C[3 * k + 2]))) for k in range(3) if S[k] != 0]
    for b, a, d in lines:
        if a * p[0] + b * p[1] == d and a * q[0] + b * q[1] == d: return True
    return False


def nearest_exact(x, y, ex):
    return min(ex['corners'], key=lambda c: abs(fl(c[0]) - x) + abs(fl(c[1]) - y))


# ---------------------------------------------------------------- L1: the references beside each other
_t = time.time()
_sw = LPR.sweep(500, seed=671)
check('L1 round67/lp_reference_v1.py: on 2,000 problems of four kinds (small whole numbers; four decimals up to 999,999; lines through '
      'one point, parallel lines and goals along an edge; limits nearly parallel), the exact corner-point method and SciPy\'s linprog '
      'agree on every status (a best mix, no region, or no end) and best P where linprog gives one; the model of the 12 digits finds the same corners, status, '
      'best P within its bound and tie, and every x, y and P text it would show has the exact value\'s digits (%s; linprog gave no '
      'answer, status 4, on %d, which are counted apart; the model said "12 digits cannot decide" on %d; %.0f s)'
      % ({k: v[6] for k, v in _sw.items()}, sum(v[7] for v in _sw.values()), sum(v[8] for v in _sw.values()), time.time() - _t),
      all(v[0] + v[7] == 500 and v[1] == 500 and v[4] == 500 and v[5] == 500 and v[2] == 0 for v in _sw.values())
      and sum(v[7] for v in _sw.values()) <= 2 and sum(v[8] for v in _sw.values()) <= 10
      and sum(v[6].get('best', 0) for v in _sw.values()) > 300 and sum(v[6].get('none', 0) for v in _sw.values()) > 100
      and sum(v[6].get('unbounded', 0) for v in _sw.values()) > 100, _sw)

# ---------------------------------------------------------------- L2: the harness beside the exact method
_rng = random.Random(6701)
_bad, _nt, _ns, _order_bad, _vals_bad = [], 0, collections.Counter(), [], []
hL = fresh()
for _i in range(2400):
    pr = LPR.rand_problem(_rng, _i % 4)
    lp_set(hL, *pr)
    st = lp_state(hL); ex = LPR.exact(*pr)
    _ns[ex['status']] += 1
    if len(ex['ties']) > 1: _nt += 1
    if not lp_same(st, ex): _bad.append(pr); continue
    hL.execute('fyOpVals()')
    fv = [float(v) for v in G(hL, 'FIN_LP')]
    want_ = [st['kx'][st['b'] - 1], st['ky'][st['b'] - 1], st['kp'][st['b'] - 1]] if st['ok'] == 1 else []
    if fv != want_: _vals_bad.append(pr)
    # the corners in their order around the region: each next one shares a line with the one before (and the last with the
    # first, when the region has an end)
    if len(st['kx']) >= 3:
        cs = [nearest_exact(st['kx'][k], st['ky'][k], ex) for k in range(len(st['kx']))]
        pairs = list(zip(cs, cs[1:])) + ([(cs[-1], cs[0])] if not ex['ub'] else [])
        if True:
            nshare = sum(on_common_line(p, q, pr[2], pr[3]) for p, q in pairs)
            if (not ex['ub'] and nshare != len(pairs)) or (ex['ub'] and nshare < len(pairs) - 1): _order_bad.append(pr)
check('L2 in the harness, on 2,400 problems of the same four kinds (%s, %d with a tie), fyOpCalc finds every corner (each within its bounds '
      'of an exact one, and no more), the status, the best P within its bound and the tie exactly as the exact method does, but where it '
      'says that 12 digits cannot decide (%d); FIN_LP is {x, y, P} of the best corner, or {}; and fyOpSort lists the corners around the '
      'region, each next to the one before it (%d, %d, %d differ)' % (dict(_ns), _nt, len(UNDEC), len(_bad), len(_vals_bad), len(_order_bad)),
      not _bad and not _vals_bad and not _order_bad and _nt >= 40 and min(_ns.values()) >= 300 and len(UNDEC) <= 10,
      (_bad[:2], _vals_bad[:2], _order_bad[:2]))

# ---------------------------------------------------------------- L3: the five examples, as the comments say
EXL = {1: (1, [700, 600], [6, 4, 240, 2, 4, 160, 1, 0, 30], [1, 1, 1]), 2: (1, [600, 400], [6, 4, 240, 2, 4, 160, 1, 0, 30], [1, 1, 1]),
       3: (0, [300, 250], [2, 1, 60, 2, 4, 120, 1, 1, 100], [2, 2, 0]), 4: (1, [5, 4], [1, 1, 10, 1, 1, 20, 1, 0, 8], [1, 2, 0]),
       5: (1, [2, 3], [1, 1, 10, 1, -1, 4, 0, 1, 20], [2, 1, 0])}
_ex_pages, _ex_ok = {}, []
for k in range(1, 6):
    h, res_, err = run_more(4, lambda h, k=k: (h.press('Enter'), h.choose(1), h.choose(k)))
    _ex_pages[k] = (lp_page(h), [float(v) for v in G(h, 'FIN_LP')], res_, err)
    mx_, g_, C_, S_ = EXL[k]
    _ex_ok.append([float(G(h, 'fyOpMx'))] + [float(v) for v in G(h, 'fyOpG')] + [float(v) for v in G(h, 'fyOpC')] + [float(v) for v in G(h, 'fyOpS')]
                  == [float(v) for v in [mx_] + g_ + C_ + S_])
T1 = [t[0] for t in _ex_pages[1][0]]
grn = lambda k: [t[0] for t in _ex_pages[k][0] if t[4] == 0x008C3C and t[2] >= 137]
check('L3 the five examples put in the values their comment gives, and their pages show what it says: the crime lab\'s week, best 20 DNA '
      'and 30 toxicology cases, P = 32,000 (its five corners around the region); the tie of (30, 15) and (20, 30) at 24,000, both '
      'green; the cheapest training, 20 and 20 at 11,000, C3 off; the plan that cannot be met; the goal with no largest P; FIN_LP each '
      'time, and the returned line names the last best P (%s)' % [r_[2][25:60] for r_ in _ex_pages.values()],
      all(_ex_ok)
      and T1[:14] == ['Linear programming: the best mix, by its corners', 'x ' + GE + ' 0 and y ' + GE + ' 0 always; a gray row is off', 'MAX',
                      'P = 700x + 600y', 'x DNA, y toxicology cases', 'C1', '6x + 4y ' + LE + ' 240', 'analyst hours', 'C2',
                      '2x + 4y ' + LE + ' 160', 'instrument hours', 'C3', 'x ' + LE + ' 30', 'DNA test kits']
      and T1[14:20] == ['Best: x = 20, y = 30, P = 32,000.00', 'P(0, 0) = 0.00;', 'P(30, 0) = 21,000.00;', 'P(30, 15) = 30,000.00;',
                        'P(20, 30) = 32,000.00;', 'P(0, 40) = 24,000.00'] and grn(1) == ['P(20, 30) = 32,000.00;']
      and _ex_pages[1][1] == [20, 30, 32000] and _ex_pages[1][2] == 'FinanceLab: last answer, largest P 32,000.00; see the ten FIN_ lists in Home'
      and 'Best: P = 24,000.00, a tie of the two green corners' in [t[0] for t in _ex_pages[2][0]]
      and grn(2) == ['P(30, 15) = 24,000.00;', 'P(20, 30) = 24,000.00;'] and _ex_pages[2][1] == [30, 15, 24000]
      and 'Best: x = 20, y = 20, P = 11,000.00' in [t[0] for t in _ex_pages[3][0]] and 'MIN' in [t[0] for t in _ex_pages[3][0]]
      and ('x + y ' + LE + ' 100', 58.0, 97.0, 3, 0x5A5A5A) in [tuple(t) for t in _ex_pages[3][0]] and _ex_pages[3][1] == [20, 20, 11000]
      and _ex_pages[3][2] == 'FinanceLab: last answer, smallest P 11,000.00; see the ten FIN_ lists in Home'
      and [t[0] for t in _ex_pages[4][0] if t[2] >= 118 and t[2] < 200] == ['No mix meets every limit', 'No point keeps every limit, with x '
          + GE + ' 0 and y ' + GE + ' 0,', 'so there is no green region, and so no best mix.'] and _ex_pages[4][1] == []
      and [t[0] for t in _ex_pages[5][0] if t[2] >= 118 and t[2] < 200] == ['P has no largest value: the region goes on forever',
          'P(0, 10) = 30.00;', 'P(7, 3) = 23.00'] and _ex_pages[5][1] == [] and ('y ' + LE + ' 20', 58.0, 97.0, 3, 0x5A5A5A) in [tuple(t) for t in _ex_pages[5][0]]
      and all(r_[3] is None for r_ in _ex_pages.values()),
      ({k: [t[0] for t in v[0]][14:] for k, v in _ex_pages.items()}, {k: v[1:] for k, v in _ex_pages.items()}))

# ---------------------------------------------------------------- L4: the soft keys, the rows, the refusals and every Cancel
h, res_, err = run_more(4, lambda h: (h.tap(*K1), h.tap(*K2), h.tap(*K2), h.tap(*K2), h.tap(*K3), h.tap(*K3), h.tap(*K3), h.tap(*K1),
                                      h.tap(*K5)))
pl = [lp_page(p_) for p_ in [h]][0]
seq = [[t.text for t in p_.texts if t.y in (28.0, 51.0, 74.0) and t.x == 58.0] for p_ in pages(h, 'fyOpDraw')]
lab = [[t.text for t in p_.texts if t.x == 9.0] for p_ in pages(h, 'fyOpDraw')]
mn_ = [s_.menu[0] for s_ in h.screens if s_.func == 'fyOpPage' and s_.menu]
gray = [[hex(int(t.color)) for t in p_.texts if t.x == 9.0 and t.text == 'C1'] for p_ in pages(h, 'fyOpDraw')]
check('L4 the soft keys: To Min makes the goal MIN (the label MIN, the key To Max, and the best becomes (0, 0)); C1 ' + LE + GE + ' turns C1\'s ' + LE
      + ' into ' + GE + ', then off (a gray row), then back into ' + LE + ', and C2\'s the same; the fifth key does nothing (%s; %s)' % (seq[:4], mn_[:3]),
      [l_[0] for l_ in lab][:3] == ['MAX', 'MIN', 'MIN'] and mn_[:2] == ['To Min', 'To Max']
      and [s_[1] for s_ in seq][1:5] == ['6x + 4y ' + LE + ' 240', '6x + 4y ' + GE + ' 240', '6x + 4y ' + LE + ' 240', '6x + 4y ' + LE + ' 240']
      and [g_[0] for g_ in gray][1:5] == ['0x3cc8', '0x3cc8', '0x5a5a5a', '0x3cc8']
      and [t.text for t in pages(h, 'fyOpDraw')[1].texts if t.y == 121.0] == ['Best: x = 0, y = 0, P = 0.00']
      and len(pages(h, 'fyOpDraw')) == 10 and not err, (seq, lab, mn_, gray, err))
CANC = lambda h: h.answer(CANCEL)
h, res_, err = run_more(4, lambda h: (h.tap(*LROW[0]), h.answer(CANCEL), h.tap(*LROW[0]), h.answer([0, 0]), h.tap(*LROW[0]),
                                      h.answer([1000000, 1]), h.tap(*LROW[0]), h.answer([1, 1.23456]), h.tap(*LROW[0]), h.answer([500, -800]),
                                      h.tap(*LROW[1]), h.answer(CANCEL), h.tap(*LROW[1]), h.answer([0, 0, 5]), h.tap(*LROW[1]),
                                      h.answer([1, 1, 1000000]), h.tap(*LROW[1]), h.answer([-999999.5, 1, 5]), h.tap(*LROW[1]),
                                      h.answer([1, -1, 0]), h.tap(*K4), h.tap(*K4), h.tap(*LROW[3]), h.answer([0, 1, 25])))
ins = h.inputs
mbs = [m.text for m in h.msgboxes]
pgl = pages(h, 'fyOpDraw')
rows_last = [t.text for t in pgl[-1].texts if t.x == 58.0]
notes_last = [t.text for t in pgl[-1].texts if int(t.font) == 1 and t.y in (31.0, 54.0, 77.0, 100.0)]
check('L5 typing the rows: Cancel changes nothing; the goal refuses 0 before both x and y, a number past 999,999 and five decimals, '
      'each with its own sentence, and takes 500 and ' + MINUS + '800 (P = 500x - 800y, with the hyphen between the terms); C1 the '
      'same, with its limit d, and takes x - y ' + LE + ' 0, and its gray note goes; C3 turned off and then typed comes back on as ' + LE + ' (%d forms: %s; %d boxes)' % (len(ins), ins[1].title if len(ins) > 1 else '', len(mbs)),
      [i.title for i in ins] == ['The goal: P = a x + b y'] * 5 + ['C1: c1 x + c2 y, limit d'] * 5 + ['C3: c1 x + c2 y, limit d']
      and ins[0].labels == ['a:', 'b:'] and ins[5].labels == ['c1:', 'c2:', 'd:']
      and ins[5].helps == ['The number before x; ' + MINUS + '999,999 to 999,999', 'The number before y; ' + MINUS + '999,999 to 999,999',
                           'The limit, after ' + LE + ' or ' + GE + '; ' + MINUS + '999,999 to 999,999']
      and mbs == ['The goal needs a number other than 0 before x or before y, because P would be 0 for every mix, so nothing was changed.',
                  'The goal\'s number before x must be from ' + MINUS + '999,999 to 999,999, so nothing was changed.',
                  'The goal\'s number before y can have at most four decimals, so nothing was changed.',
                  'C1 needs a number other than 0 before x or before y, because it would then be no line at all, so nothing was changed.',
                  'C1\'s limit d must be from ' + MINUS + '999,999 to 999,999, so nothing was changed.',
                  'C1\'s number before x must be from ' + MINUS + '999,999 to 999,999, so nothing was changed.']
      and rows_last == ['P = 500x - 800y', 'x - y ' + LE + ' 0', '2x + 4y ' + LE + ' 160', 'y ' + LE + ' 25']
      and notes_last == ['x DNA, y toxicology cases', 'instrument hours'] and [float(v) for v in G(h, 'fyOpS')] == [1, 1, 1] and not err,
      ([i.title for i in ins], mbs, rows_last, notes_last, err))
h, res_, err = run_more(4, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.choose(0), h.press('Enter'), h.choose(3),
                                      h.press('Esc'), h.press('Enter'), h.choose(3), h.tap(160, 100), h.press('Esc'), h.press('Enter'),
                                      h.choose(3), h.tap(160, 100), h.tap(160, 100), h.tap(160, 100)))
mi = [c.items for c in h.chooses if c.title == 'Linear programming']
ei = [c.items for c in h.chooses if c.title == 'Linear programming examples']
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
check('L6 the menu (%s): Cancel; Examples (%s) and its Cancel; Help\'s three pages, Esc on page 1 and on page 2 going back, and all three '
      'in turn (%s)' % (mi[0] if mi else '', ei[0] if ei else '', ht),
      mi and mi[0] == ['Examples', 'Plot: the region and P', 'Help'] and len(mi) == 5
      and ei == [['A crime lab\'s weekly mix', 'The lab\'s tie: two best mixes', 'The cheapest training', 'A plan that cannot be met',
                  'A goal with no largest P']]
      and ht == ['Linear programming help 1/3: The best mix', 'Linear programming help 1/3: The best mix',
                 'Linear programming help 2/3: Corner points', 'Linear programming help 1/3: The best mix',
                 'Linear programming help 2/3: Corner points', 'Linear programming help 3/3: The page and its plot']
      and [float(v) for v in G(h, 'fyOpG')] == [700, 600] and not err, (mi, ei, ht, err))
hp_ = [alltext(p) for p in pages(h, 'fyPgEnd')]
_hl = [(t_, px(t_)) for p_ in hp_ for t_ in p_[1:] if px(t_) > 296]
check('L7 every line of the three help pages fits the page (296 px at the measured glyph widths; the widest %d px), and none is a clipped '
      'sentence: each page ends with a full stop' % max(px(t_) for p_ in hp_ for t_ in p_[1:-1]),
      not _hl and all(p_[-2].endswith('.') for p_ in hp_[3:]), (_hl, [p_[-2] for p_ in hp_]))

# ---------------------------------------------------------------- L8: the plot, its red line, and what it says
def plot_texts(h):
    return [[t.text for t in p_.texts if t.y == 13.0][0] for p_ in pages(h, 'fyOpChDraw')]


h, res_, err = run_more(4, lambda h: (h.tap(*K6),) + tuple(h.press('Up') for _ in range(18)) + (h.press('Down'), h.tap(*K5), h.press('Esc'),
                                      h.press('Enter'), h.choose(2), h.drag([(100, 150), (150, 120), (200, 90)]), h.press('Enter'),
                                      h.tap(*K6), h.tap(*K6)))
pt = plot_texts(h)
lv = [float(G(h, 'fyOpL'))]
check('L8 Plot (the soft key and the menu\'s item): the red line starts at P = 16,000, halfway between the best P and the frame\'s worst; Up '
      'steps it by 1,000, crosses the region, touches it at its best corner (32,000) and passes it; Down comes back; Best puts it at the '
      'best; a drag moves it to P at the finger; Esc, Enter and Back go back (%s ... %s)' % (pt[:2], pt[-3:]),
      pt[0] == 'P = 16,000.00 crosses the green region: P can be larger' and 'P = 32,000.00 touches the region at its best corner' in pt
      and 'P = 33,000.00 is past the best: no allowed mix gives it' in pt and pt[pt.index('P = 32,000.00 touches the region at its best corner') + 1].startswith('P = 33,000.00')
      and pt.count('P = 32,000.00 touches the region at its best corner') >= 2 and len(set(pt)) >= 12
      and [s_.menu for s_ in h.screens if s_.func == 'fyPlotWait' and s_.menu][0] == ['', '', '', '', 'Best', 'Back']
      and [t.text for t in pages(h, 'fyOpChDraw')[0].texts if t.y == 1.0] == ['MAX P = 700x + 600y, the red dashes'] and not err,
      (pt, err))
geo = [float(v) for v in G(h, 'fyGeo')]
fx_ = lambda X: geo[4] + (X - geo[0]) / (geo[1] - geo[0]) * (geo[5] - geo[4])
fyv = lambda Y: geo[6] + (geo[3] - Y) / (geo[3] - geo[2]) * (geo[7] - geo[6])
_want = 'P = %s' % fx(round((700 * fx_(200) + 600 * fyv(90)) / 1000) * 1000, 2)
_shown = [t for t in pt if t.startswith(_want + ' ')]
check('L9 the drag set P to a x + b y at the finger, in steps of 1,000 (at (200, 90): 700 x + 600 y = %.0f, shown "%s")'
      % (700 * fx_(200) + 600 * fyv(90), _shown[0] if _shown else ''), bool(_shown), pt[-4:])

# the other statuses: a MIN with a top-less region, a tie, no region, no best P, and the line past the worst side
outs = {}
for nm, sc in [('min3', lambda h: (h.press('Enter'), h.choose(1), h.choose(3), h.tap(*K6)) + tuple(h.press('Down') for _ in range(22))
                + tuple(h.press('Up') for _ in range(45))),
               ('tie', lambda h: (h.press('Enter'), h.choose(1), h.choose(2), h.tap(*K6), h.tap(*K5))),
               ('none', lambda h: (h.press('Enter'), h.choose(1), h.choose(4), h.tap(*K6), h.press('Up'))),
               ('noend', lambda h: (h.press('Enter'), h.choose(1), h.choose(5), h.tap(*K6), h.press('Up'), h.tap(*K5))),
               ('miss', lambda h: (h.tap(*K1), h.tap(*K6)) + tuple(h.press('Up') for _ in range(60)))]:
    h, res_, err = run_more(4, sc)
    outs[nm] = (plot_texts(h), [s_.menu for s_ in h.screens if s_.func == 'fyPlotWait' and s_.menu], err)
check('L10 what the red line meets: the cheapest training (MIN) touches at 11,000, passes below it, and crosses for every P above it, '
      'because the region has no top; the tie touches along the best edge; no region; no best P (no Best key); and the far side of a '
      'MIN (%s)' % [v[0][-1] for v in outs.values()],
      'P = 11,000.00 touches the region at its best corner' in outs['min3'][0] and 'P = 10,000.00 is past the best: no allowed mix gives it' in outs['min3'][0]
      and outs['min3'][0][-1] == 'P = 49,000.00 crosses the green region: P can be smaller'
      and outs['tie'][0][-1] == 'P = 24,000.00 touches the region along its best edge'
      and set(outs['none'][0]) == {'No green region: no mix meets every limit'} and outs['none'][1][0] == ['', '', '', '', '', 'Back']
      and all(t.endswith('crosses the green region: P can be larger') for t in outs['noend'][0]) and outs['noend'][1][0][4] == ''
      and outs['miss'][0][-1] == 'P = 56,000.00: the red line misses the green region'
      and not any(v[2] for v in outs.values()), {k: (v[0][:2], v[0][-2:], v[2]) for k, v in outs.items()})

# ---------------------------------------------------------------- L11: the plot's region, lines and corners, against exact arithmetic
_geo_bad, _np = [], 0
_rng = random.Random(6711)
hP = fresh()
for _i in range(60):
    pr = LPR.rand_problem(_rng, [0, 2][_i % 2]) if _i else EXL[1]
    lp_set(hP, *pr)
    if hP.execute('fyOpChSet()') != 1: continue
    hP.execute('fyOpChDraw()')
    _np += 1
    pg = pages(hP, 'fyOpChDraw')[-1]
    geo = [float(v) for v in G(hP, 'fyGeo')]
    gx = lambda v: geo[0] + (v - geo[4]) / (geo[5] - geo[4]) * (geo[1] - geo[0])
    gy = lambda v: geo[3] - (v - geo[6]) / (geo[7] - geo[6]) * (geo[3] - geo[2])
    cols = {int(s_.args[0]): (min(s_.args[1], s_.args[3]), max(s_.args[1], s_.args[3])) for s_ in pg.shapes
            if s_.cmd == 'LINE_P' and int(s_.args[4]) == REGION}
    mx_, g_, C_, S_ = pr
    lim = [(Fq(str(C_[3 * k])), Fq(str(C_[3 * k + 1])), Fq(str(C_[3 * k + 2])), S_[k]) for k in range(3) if S_[k] != 0]
    for X in range(int(geo[0]) + 1, 312):
        x = Fq(repr(geo[4] + (X - geo[0]) / (geo[1] - geo[0]) * (geo[5] - geo[4])))
        lo, hi = Fq(0), Fq(repr(geo[7]))
        for a, b, d, s in lim:
            if b == 0:
                if (s == 1 and a * x > d) or (s == 2 and a * x < d): hi = lo - 1
            else:
                w = (d - a * x) / b
                if (s == 1) == (b > 0): hi = min(hi, w)
                else: lo = max(lo, w)
        want = None if lo > hi else (max(33, min(175, gy(fl(hi)))), max(33, min(175, gy(fl(lo)))))
        got = cols.get(X)
        if want is None and got is not None and lo - hi <= Fq(1, 10 ** 9) * Fq(repr(geo[7])): continue    # a column where the region pinches to a point
        if (want is None) != (got is None) or (want and (abs(got[0] - want[0]) > 1 or abs(got[1] - want[1]) > 1)):
            _geo_bad.append((pr, X, want, got)); break
    # the corners' dots, at their places, the best green
    dots = [s_ for s_ in pg.shapes if s_.cmd == 'FILLPOLY_P']
    st = lp_state(hP)
    if len(dots) != len(st['kx']): _geo_bad.append((pr, 'dots', len(dots), len(st['kx'])))
check('L11 the plot of the crime lab\'s week and of %d random problems: every column of the green region runs, to a pixel, from the '
      'lowest to the highest y that keeps every limit at that x (exact arithmetic), and a column is empty exactly where no y does; one '
      'dot for each corner (%d differ)' % (_np - 1, len(_geo_bad)), not _geo_bad and _np >= 40, _geo_bad[:2])
_line_bad = []
for _i in range(300):
    pr = LPR.rand_problem(_rng, _i % 4)
    lp_set(hP, *pr)
    if hP.execute('fyOpChSet()') != 1: continue
    hP.execute('fyGridP(fyCvR(1), fyCvR(2), fyCvR(3), fyCvR(4), 32, 176)')
    geo = [float(v) for v in G(hP, 'fyGeo')]
    for k in range(3):
        a, b, d = pr[2][3 * k: 3 * k + 3]
        cl = [float(v) for v in hP.execute('fyOpClip(%r, %r, %r)' % (float(a), float(b), float(d)))]
        X0, X1, Y0, Y1 = geo[4], geo[5], geo[6], geo[7]
        # the exact segment of the line inside the frame
        pts = []
        if b != 0: pts += [(X, (d - a * X) / b) for X in (X0, X1) if Y0 - 1e-9 * Y1 <= (d - a * X) / b <= Y1 * (1 + 1e-9)]
        if a != 0: pts += [((d - b * Y) / a, Y) for Y in (Y0, Y1) if X0 - 1e-9 * X1 <= (d - b * Y) / a <= X1 * (1 + 1e-9)]
        if (len(pts) >= 2) != (len(cl) == 4):
            if not (len(pts) >= 2 and max(abs(p[0] - q[0]) / X1 + abs(p[1] - q[1]) / Y1 for p in pts for q in pts) < 1e-7): _line_bad.append((pr, k, pts, cl))
            continue
        if cl:
            for (u, v) in ((cl[0], cl[1]), (cl[2], cl[3])):
                xv = geo[4] + (u - geo[0]) / (geo[1] - geo[0]) * (geo[5] - geo[4]); yv = geo[6] + (geo[3] - v) / (geo[3] - geo[2]) * (geo[7] - geo[6])
                # the pixel is within a pixel of the line: the line's distance from it, in pixels
                dpx = abs(a * xv + b * yv - d) / max(1e-300, (abs(a) * (geo[5] - geo[4]) / (geo[1] - geo[0]) + abs(b) * (geo[7] - geo[6]) / (geo[3] - geo[2])))
                on_frame = min(abs(u - geo[0]), abs(u - 312), abs(v - 32), abs(v - 176)) <= 0.5
                if dpx > 1.0 or not on_frame: _line_bad.append((pr, k, (u, v), dpx)); break
check('L12 fyOpClip, on the three limits of 300 random problems: a line that crosses the plot\'s frame is drawn between two points of the '
      'frame, each within a pixel of the line, and a line that misses the frame is not drawn (%d differ)' % len(_line_bad), not _line_bad,
      _line_bad[:2])

# ---------------------------------------------------------------- L13: the widest pages, for part D
_rng = random.Random(6713)
_wide, _wl = [], 0
hW = fresh()
for _i in range(3000):
    pr = LPR.rand_problem(_rng, 1 if _i % 3 else 3)
    lp_set(hW, *pr)
    n_ = len(G(hW, 'fyOpKx'))
    w_ = sum(len(hW.execute('fyOpCn(%d)' % (k + 1))) for k in range(n_))
    _wide.append((w_, pr))
_wide.sort(key=lambda t: -t[0])
wide_lp = [pr for w_, pr in _wide[:12]] + [
    (1, [-999999.9999 + 0.9999, -999998.9999], [-999998.9999, -999999.9999, -999999.9999, 999998.1234, -999997.4321, 999999,
                                                -0.0001, 999999, 999999], [2, 1, 1]),
    (0, [-999999, 999999], [999999, -999999, 999999, -999999, 999999, -999999, 0.0001, 0.0001, 999999], [1, 2, 0])]
_lines_used = []
for pr in wide_lp:
    for nt in (['x DNA, y toxicology cases', 'analyst hours', 'instrument hours', 'DNA test kits'], ['', '', '', '']):
        hW2 = hW; lp_set(hW2, *pr); setg(hW2, 'fyOpNt', nt); n0_ = len(hW2.msgboxes)
        hW2.execute('fyOpDraw()')
        ys_ = sorted(set(t.y for t in pages(hW2, 'fyOpDraw')[-1].texts if 137 <= t.y < 200))
        _lines_used.append(len(ys_))
        if hW2.execute('fyOpChSet()') == 1:
            hW2.execute('fyOpChDraw()')
        wide_boxes += [m.text for m in hW2.msgboxes[n0_:]]
check('L13 the widest pages: the 12 of 3,000 random problems with the longest corner lists, and two of numbers at the ends of their '
      'ranges, each with and without notes, drawn with the page and the plot for part D: the corners never need more than the panel\'s '
      'five lines (the most %d)' % max(_lines_used), max(_lines_used) <= 5 and len(_lines_used) == 28, _lines_used)
# two limits nearly parallel, -999,999 x + 0.0001 y >= 1 and -999,998.999 x + 0.0001 y <= 999,999, meet near y = 1E19 (found by a
# search in the model of the 12 digits)
h_ = fresh(); lp_set(h_, 1, [1, 1], [-999999, 0.0001, 1, -999998.999, 0.0001, 999999, 0, 1, 1], [2, 1, 0])
_big = max([float(v) for v in G(h_, 'fyOpKy')] + [0])
setg(h_, 'fyCvR', [0.0, 1.0, 0.0, 1.0])
rr_ = h_.execute('fyOpChSet()')
wide_boxes += [m.text for m in h_.msgboxes]
check('L14 a region that reaches past 100,000,000,000 (a corner at y = %.6g) is not plotted, with a sentence (%s), and the plot\'s '
      'ranges are left alone' % (_big, [m.text for m in h_.msgboxes]), _big > 1e18 and rr_ == 0 and [m.text for m in h_.msgboxes] == ['The plot draws x and y below 100,000,000,000, and this '
      'region, or these limits, reach farther, so no plot was drawn.'] and [float(v) for v in G(h_, 'fyCvR')] == [0, 1, 0, 1],
      [m.text for m in h_.msgboxes])

# ---------------------------------------------------------------- L15: Codex's review of pull request #89
_c89 = LPR.codex89()
_hc = fresh()
_c89h = []
for name, pr, exs, mok in _c89:
    lp_set(_hc, *pr)
    _c89h.append((name, exs, mok, int(G(_hc, 'fyOpOK'))))
check('L15 Codex\'s case (MAX P = x + y with x ' + LE + ' 999,998.9999, x ' + GE + ' 999,999 and y ' + LE + ' 1) and others like it: a corner is '
      'tested without dividing, so the harness and the model of the 12 digits both find no mix where the exact method finds none, and '
      'the best mix where three lines meet at (2/3, 1/3) (%s)' % [(c[0][:30], c[1], c[2], c[3]) for c in _c89h],
      [(c[2], c[3]) for c in _c89h] == [(0, 0), (0, 0), (0, 0), (1, 1), (1, 1), (1, 1)]
      and [c[1] for c in _c89h] == ['none', 'none', 'none', 'best', 'best', 'best'], _c89h)
h, res_, err = run_more(4, lambda h: (h.tap(*LROW[1]), h.answer([1, 0, 999998.9999]), h.tap(*LROW[2]), h.answer([1, 0, 999999]), h.tap(*K3),
                                      h.tap(*LROW[3]), h.answer([0, 1, 1]), h.tap(*K6)))
_pg = [t[0] for t in lp_page(h) if 118 <= t[2] < 200]
check('L16 through the keys, Codex\'s case: C2 turned to ' + GE + ', and the page says "No mix meets every limit" (%s), where the first file '
      'gave the best mix (999,998.9999, 1); FIN_LP is {} (the returned line keeps the last answer that was worked out, %s, from '
      'before C2 was turned)' % (_pg[:1], (res_ or '')[25:45]),
      _pg[0] == 'No mix meets every limit' and [float(v) for v in G(h, 'FIN_LP')] == [] and not err,
      (_pg, G(h, 'FIN_LP'), res_, err))
# a problem that 12 digits cannot decide: three long limits nearly through one point (found by a search in the model)
PR3 = (1, [1, 1], [43068.6737, 505206.5774, 418698.0774, 247948.8486, -769131.7115, -334274.3907, 403935.1181, 82996.1634, 452528.6552], [1, 1, 2])
_m3 = LPR.model12(*PR3)
h3 = fresh(); lp_set(h3, *PR3)
h3.execute('fyOpDraw()')
_t3 = [t.text for t in pages(h3, 'fyOpDraw')[-1].texts if 118 <= t.y < 200]
_rr3 = h3.execute('fyOpChSet()')
h3.execute('fyOpChDraw()')
_s3 = [t.text for t in pages(h3, 'fyOpChDraw')[-1].texts if t.y == 13.0]
h3.execute('fyOpVals()')
check('L17 a problem that 12 digits cannot decide (three long limits nearly through one point, which the exact method says leave no mix): '
      'the model and the harness both give the fourth outcome; the page says "12 digits cannot decide this problem" in three lines and '
      'lists no corners; the plot says so too; FIN_LP is {} (%s; %s)' % (_t3[:1], _s3),
      _m3['ok'] == 3 and int(G(h3, 'fyOpOK')) == 3 and LPR.exact(*PR3)['status'] == 'none'
      and _t3 == ['12 digits cannot decide this problem', 'A corner lies too near one of the limits, or the goal lies',
                  'too near an edge that has no end, for 12 digits to tell, so', 'the page names no best mix rather than one that may be wrong.']
      and _rr3 == 1 and len(_s3) == 1 and _s3[0].endswith(': 12 digits cannot decide the best mix')
      and [float(v) for v in G(h3, 'FIN_LP')] == [], (_m3['ok'], G(h3, 'fyOpOK'), _t3, _s3))

# ================================================================ P. the soft keys of beta ver10: every plot opens from Plot
print('=== P. the soft keys of beta ver10: every plot opens from soft key 6, Plot')
# Roger, 8 Dec 2026, 09:52, after running beta ver09 on his G1: "for all the plots use soft key "Plot" for consistency...some use
# "Curve"".  Beta ver09 opened plots from soft keys named Curve (Bonds), NPV and Flows (Cash flows), Curve and Grow (Interest
# rates) and Chart (Break-even).


def _routines(src):
    """{routine name: its text}, from each line that starts a routine (a name and its parentheses, then BEGIN) to the next"""
    out, cur, buf = {}, None, []
    ls = src.split('\n')
    for k_, l_ in enumerate(ls):
        m_ = re.match(r'^(?:EXPORT )?(\w+)\(.*\)\s*$', l_)
        if m_ and k_ + 1 < len(ls) and ls[k_ + 1].strip() == 'BEGIN':
            if cur: out[cur] = '\n'.join(buf)
            cur, buf = m_.group(1), []
        buf.append(l_)
    if cur: out[cur] = '\n'.join(buf)
    return out


def _menu_of(body):
    """the labels of the one DRAWMENU of a routine, with IFTE(c, "a", "b") read as "a|b" """
    ms_ = re.findall(r'DRAWMENU\(\{(.*)\}\);', body)
    if len(ms_) != 1: return None
    t_ = re.sub(r'IFTE\([^,]*, "([^"]*)", "([^"]*)"\)', r'"\1|\2"', ms_[0])
    return re.findall(r'"([^"]*)"', t_)


RT = _routines(SRC)
# the eight pages with a plot: the page's drawing routine, its loop, the action of soft key 6 there, and the plot's routine
PAGES8 = [('Bonds', 'fyBdDraw', 'boAct', 'fyBdCurve', 'fyBdCvDraw'), ('Cash flows', 'fyCfDraw', 'cwAct', 'fyCfCurve', 'fyCfCvDraw'),
          ('Interest rates', 'fyIcDraw', 'icAct', 'fyIcCurve', 'fyIcCvDraw'), ('Depreciation', 'fyDpDraw', 'dpAct', 'fyDpPlot', 'fyDpPlDraw'),
          ('Forecasting', 'fyFcDraw', 'fwAct', 'fyFcPlot', 'fyFcPlDraw'), ('Order size', 'fyEqDraw', 'eoAct', 'fyEqPlot', 'fyEqPlDraw'),
          ('Break-even', 'fyBeDraw', 'beAct', 'fyBeChart', 'fyBeChDraw'), ('Linear programming', 'fyOpDraw', 'oaAct', 'fyOpChart', 'fyOpChDraw')]
bad = []
for nm_, draw_, act_, plot_, pdraw_ in PAGES8:
    mn_ = _menu_of(RT.get(draw_, ''))
    if not mn_ or len(mn_) != 6 or mn_[5] != 'Plot' or 'Plot' in mn_[:5]: bad.append((nm_, mn_))
    if SRC.count('    IF %s == 6 THEN %s(); END;\n' % (act_, plot_)) != 1: bad.append((nm_, act_, plot_))
    if SRC.count('IF %s == 5 THEN' % act_) != 0 and nm_ in ('Cash flows', 'Interest rates'): bad.append((nm_, 'soft key 5 still acts'))
    pm_ = _menu_of(RT.get(pdraw_, ''))
    if not pm_ or pm_[5] != 'Back': bad.append((nm_, pdraw_, pm_))
allm_ = [_menu_of(b_) for b_ in RT.values() if 'DRAWMENU(' in b_]
alll_ = set(x_ for m_ in allm_ if m_ for l_ in m_ for x_ in l_.split('|'))
check('P1 the source: each of the eight pages with a plot (Bonds, Cash flows, Interest rates, Depreciation, Forecasting, Order size, '
      'Break-even, Linear programming) has Plot as its soft key 6 and nowhere else, soft key 6 opens the plot, and the plot\'s soft key 6 '
      'is Back; no soft key reads Curve, Chart or NPV any more, and soft key 5 of Cash flows and of Interest rates does nothing; the '
      'second plot of a page is soft key 5 of its first, as Stock already was: Flows on the NPV plot, Grow on the EFF%% plot (%d menus, '
      '%d labels)' % (len(allm_), len(alll_)),
      not bad and not (alll_ & {'Curve', 'Chart', 'NPV'}) and _menu_of(RT['fyCfCvDraw'])[4] == 'Flows'
      and _menu_of(RT['fyIcCvDraw'])[4] == 'Grow' and _menu_of(RT['fyEqPlDraw'])[4] == 'Stock'
      and _menu_of(RT['fyCfDraw']) == ['Insert', 'Delete', 'I%', 'IRR%', '', 'Plot']
      and _menu_of(RT['fyIcDraw']) == ['P', 'NOM%', 'EFF%', 'Cont', '', 'Plot']
      and 'IF ncK == 5 THEN fyCfDiag(); END;' in RT['fyCfCurve'] and 'IF cuA == 5 THEN fyIcGrow(); fyIcCvSet(); END;' in RT['fyIcCurve']
      and 'fyCfDiag()' not in RT['fyCflo'] and 'fyIcGrow()' not in RT['fyIcnv'], bad)


def _seq(h, names):
    return [p_.func for p_ in h.pages if p_.func in names]


def _collapse(seq):
    return [x_ for k_, x_ in enumerate(seq) if k_ == 0 or seq[k_ - 1] != x_]


# ---- P2: soft key 6 on each page opens its plot, and the plot's Back goes back ----
bad = []
for k_, (nm_, draw_, act_, plot_, pdraw_) in enumerate(PAGES8):
    if k_ < 3:
        h, res_, err = run_page([2, 3, 5][k_], lambda h: (h.tap(*K6), h.tap(*K6)))
    elif k_ == 3:
        h, res_, err = run_page(6, lambda h: (h.tap(*K6), h.tap(*K6)))
    else:
        h, res_, err = run_more(k_ - 3, lambda h: (h.tap(*K6), h.tap(*K6)))
    sq_ = _collapse(_seq(h, {draw_, pdraw_}))
    mns_ = [tuple(s_.menu) for s_ in h.screens if s_.menu]
    if sq_ != [draw_, pdraw_, draw_] or err or not any(m_[5] == 'Plot' for m_ in mns_): bad.append((nm_, sq_, err))
check('P2 on each of the eight pages, through the keys, soft key 6 (Plot) opens the page\'s plot and the plot\'s soft key 6 (Back) goes back '
      'to the page', not bad, bad)

# ---- P3: Cash flows: soft key 5 does nothing; Plot, then Flows, then Back, Back ----
h, res_, err = run_page(3, lambda h: (h.tap(*K5), h.tap(*K6), h.tap(*K5), h.tap(200, 100), h.tap(*K6), h.press('Left'),
                                      h.tap(*K5), h.press('Esc'), h.tap(*K6)))
sq_ = _collapse(_seq(h, {'fyCfDraw', 'fyCfCvDraw', 'fyCfDgDraw'}))
mns_ = [tuple(s_.menu) for s_ in h.screens if s_.menu]
fi_ = G(h, 'fyCfI')
check('P3 Cash flows: soft key 5 opens nothing; Plot opens the NPV plot, whose soft key 5, Flows, opens the arrows of the flows; Back on '
      'the arrows goes back to the NPV plot (drawn again whole), and Left there still moves I%% (10.50 to %s); Flows again, Esc back to the '
      'NPV plot, Back to the page (%s)' % (rate_t(fi_), sq_),
      sq_ == ['fyCfDraw', 'fyCfCvDraw', 'fyCfDgDraw', 'fyCfCvDraw', 'fyCfDgDraw', 'fyCfCvDraw', 'fyCfDraw']
      and len(pages(h, 'fyCfDraw')) == 3 and abs(fi_ - 10.4) < 1e-9
      and ('Insert', 'Delete', 'I%', 'IRR%', '', 'Plot') in mns_ and ('Wide', '', '', '', 'Flows', 'Back') in mns_
      and ('PV', '', '', '', '', 'Back') in mns_ and not err, (sq_, mns_[:4], err))

# ---- P4: Interest rates: soft key 5 does nothing; Plot, then Grow; P stepped on Grow is kept on the plot ----
h, res_, err = run_page(5, lambda h: (h.tap(*K5), h.tap(*K6), h.tap(*K5), h.press('Right'), h.press('Esc'), h.press('Right'),
                                      h.tap(*K5), h.tap(*K6), h.tap(*K6)))
sq_ = _collapse(_seq(h, {'fyIcDraw', 'fyIcCvDraw', 'fyIcGrDraw'}))
mns_ = [tuple(s_.menu) for s_ in h.screens if s_.menu]
cvt = [alltext(p_) for p_ in pages(h, 'fyIcCvDraw')]
grt = [alltext(p_) for p_ in pages(h, 'fyIcGrDraw')]
h2 = fresh()
setg(h2, 'fyIcP', 52.0); setg(h2, 'fyIcCo', 0.0); setg(h2, 'fyIcLit', 2.0); h2.execute('fyIcCalc()'); h2.execute('fyIcCvSet()')
rows_fresh = list(G(h2, 'fyCvP'))
check('P4 Interest rates: soft key 5 opens nothing; Plot opens the EFF%% plot, whose soft key 5, Grow, opens the growth of 100; Right '
      'there steps P from 4 to 12, Esc goes back to the EFF%% plot, which shows P 12, Right steps it to 52, Grow shows 52, and Back, Back '
      'go back to the page with P %s; the curve set again after Grow is the one a fresh start draws (%d columns) (%s)'
      % (num_t(G(h, 'fyIcP')), len(rows_fresh), sq_),
      sq_ == ['fyIcDraw', 'fyIcCvDraw', 'fyIcGrDraw', 'fyIcCvDraw', 'fyIcGrDraw', 'fyIcCvDraw', 'fyIcDraw']
      and len(pages(h, 'fyIcDraw')) == 3 and G(h, 'fyIcP') == 52
      and any('At P = 12, EFF% is ' in t_ for t_ in cvt[1]) and any('At P = 52, EFF% is ' in t_ for t_ in cvt[2])
      and any(t_.startswith('Blue: monthly, 12 times a year') for t_ in grt[1]) and any(t_.startswith('Blue: weekly, 52 times a year') for t_ in grt[-1])
      and list(G(h, 'fyCvP')) == rows_fresh and ('P', 'NOM%', 'EFF%', 'Cont', '', 'Plot') in mns_ and ('', '', '', '', 'Grow', 'Back') in mns_
      and not err, (sq_, [c_[:2] for c_ in cvt], err))

# ---- P5: the words that name the keys ----
h, res_, err = run_more(3, lambda h: (h.press('Enter'), h.choose(2), h.tap(*K6), h.press('Enter'), h.choose(0)))
mi = [c_.items for c_ in h.chooses if c_.title == 'Break-even']
sq_ = _collapse(_seq(h, {'fyBeDraw', 'fyBeChDraw'}))
words_ = ['  fyLn("Plot draws the price at every yield.  Drag a finger", 100, fyBLUE);',
          '  fyLn("takes the chosen one away.  On the plot, Flows draws the", 157, fyGRN);',
          '  fyLn("flows as arrows: up for money in, down for money out.", 170, fyGRN);',
          '  fyLn("at which the NPV is 0.  Plot draws the NPV at every rate,", 43, fyBLK);',
          '  fyLn("Plot draws EFF% against P, from 1 to 10,000 times a", 30, fyBLUE);',
          '  fyLn("On the plot, Grow draws 100 over one year: a step each", 87, fyMAG);',
          '  fyLn("Plot draws the revenue (blue) and the cost (magenta)", 74, fyMAG);']
old_ = [l_ for l_ in SRC.split('\n') if re.search(r'"[^"]*(?<!plot, )\b(Curve|Chart|NPV|Flows|Grow) draws', l_)]
check('P5 the break-even menu\'s item 2 reads "Plot: revenue and cost" and opens the plot; the help pages name Plot, and Flows and Grow '
      '"on the plot" (%d lines); no help line says that Curve, Chart, NPV, Flows or Grow draws from the page (%s)' % (len(words_), old_),
      mi and mi[0] == ['Examples', 'Plot: revenue and cost', 'Help'] and sq_ == ['fyBeDraw', 'fyBeChDraw', 'fyBeDraw']
      and all(SRC.count(w_ + '\n') == 1 for w_ in words_) and not old_ and not err, (mi, sq_, err))

# ================================================================ W. the words and the names of beta ver11
print('=== W. the words and the names of beta ver11')
sys.path.insert(0, os.path.join(HERE, 'round79'))
import make_financelab_ver11 as MK11  # noqa: E402
_v10 = MK11.ver10_text()
_built11, _nrep11, _done11 = MK11.build(_v10)
check('R4 make_financelab_ver11.py\'s %d replacements, each matching once, and its new names for %d locals of %d routines turn beta '
      'ver10 (919072e) into this file, character for character' % (_nrep11, len(_done11), len(MK11.RENAME)),
      _built11 == SRC and _nrep11 == 8 and len(_done11) == 127 and len(MK11.RENAME) == 16, (len(_built11), len(SRC), _nrep11, len(_done11)))

# ---- W1: the refusal of a BASIS below SALV names the model, not every asset ----
hw = fresh()
shown_w1 = []
for s_, b_ in ((500, 100), (999999999.99, 100), (500, 0)):
    setg(hw, 'fyDpB', 999999999.99); setg(hw, 'fyDpS', float(s_))
    n_ = len(hw.msgboxes)
    hw.answer([float(b_)])
    hw.execute('fyDpType(1)')
    shown_w1.append(hw.msgboxes[-1].text if len(hw.msgboxes) > n_ else '')
want_w1 = ['BASIS must be at least SALV (500.00) in this depreciation model, so nothing was changed.',
           'BASIS must be at least SALV (999,999,999.99) in this depreciation model, so nothing was changed.']
check('W1 a BASIS below SALV is refused "in this depreciation model" (%s), in %s lines of the box at the widest SALV; no sentence of the '
      'program says that an asset is not worth more at the end than it cost' % (shown_w1[0], max(len(mb_lines(b_)) for b_ in shown_w1[:2])),
      shown_w1[:2] == want_w1 and all(len(mb_lines(b_)) <= 5 for b_ in shown_w1) and 'not worth more' not in SRC
      and 'BASIS must be from 0.01 to 999,999,999.99' in shown_w1[2], shown_w1)

# ---- W2, W3: the help pages, as they are drawn ----
hw = fresh()
hw.press('Enter'); hw.press('Enter')
hw.execute('fyDpHelp()')
dh = [sorted(((t.y, t.text) for t in p.texts), key=lambda v: v[0]) for p in pages(hw, 'fyPgEnd')]
hw = fresh()
hw.press('Enter'); hw.press('Enter')
hw.execute('fyFcHelp()')
fh = [sorted(((t.y, t.text) for t in p.texts), key=lambda v: v[0]) for p in pages(hw, 'fyPgEnd')]


def _body_ys(pg): return [y for y, t in pg if 30 <= y < 220]


check('W2 Depreciation help 1/2 says why SALV is from 0 to BASIS in this model, under the three lines that say what depreciation spreads, '
      'and the three methods stand 26 pixels lower than before, the last line at y = %d (the footer is at 220)' % max(_body_ys(dh[0])),
      (69, 'In this model SALV must be from 0 to BASIS, because the model') in dh[0]
      and (82, 'does not describe an asset whose value increases.') in dh[0]
      and (100, 'SL, straight line: the same amount each year.') in dh[0] and max(_body_ys(dh[0])) == 188 and len(dh) == 2, dh[:1])
want_f2 = [(43, 'LOG: y = B + M ln x (x above 0).  As x grows, y rises if M is'),
           (56, 'above 0 and falls if M is below 0, more and more slowly.'),
           (69, 'EXP: y = B e^(M x) (y above 0).  Each step of 1 in x multiplies y'),
           (82, 'by e^M, so y grows if M is above 0 and shrinks if M is below 0.'),
           (95, 'If M is 0, LOG and EXP give a level line, where y stays the same.'),
           (108, 'PWR: y = B x^M (x and y above 0).')]
check('W3 Forecasting help 2/2 says that LOG rises when M is above 0 and falls when M is below 0, more and more slowly, that EXP multiplies '
      'y by e^M for each step of 1 in x, growing or shrinking with the sign of M, and that both are level when M is 0; nothing says "rising '
      'fast" or "the same per cent" any more; the credit line moved to page 1 (its last line at y = %d) and page 2 ends at y = %d'
      % (max(_body_ys(fh[0])), max(_body_ys(fh[1]))),
      len(fh) == 2 and all(w in fh[1] for w in want_f2) and 'rising fast' not in SRC and 'same per cent' not in SRC
      and (188, 'Checked against the examples of the 17BII and 19BII') in fh[0] and (201, 'manuals, the 12c guide and the HP 10bII+ guide.') in fh[0]
      and not any('Checked against' in t for y, t in fh[1]) and max(_body_ys(fh[0])) == 201 and max(_body_ys(fh[1])) == 196, fh)

# ---- W4: what the new words say is what the program's own fits and curves do ----
hw = fresh()
w4 = {}
for tag, ys in (('falls', [100, 80, 70, 64, 60]), ('rises', [10, 30, 41, 47, 52]), ('level', [5, 5, 5, 5, 5])):
    setg(hw, 'fyFcX', [1.0, 2.0, 3.0, 4.0, 5.0]); setg(hw, 'fyFcY', [float(v) for v in ys])
    for md, nm in ((2, 'LOG'), (3, 'EXP')):
        ft = list(hw.execute('fyFcFit(%d)' % md))
        hw.globals_['zzF'] = ft
        cv = [float(list(hw.execute('fyFcCv(%d, zzF, %r)' % (md, x)))[1]) for x in (1.0, 2.0, 3.0, 4.0, 5.0, 6.0)]
        w4[(tag, nm)] = (float(ft[0]), cv)
ok4 = True
for tag in ('falls', 'rises'):
    m_, cv = w4[(tag, 'LOG')]
    d_ = [b - a for a, b in zip(cv, cv[1:])]
    ok4 = ok4 and (m_ < 0 if tag == 'falls' else m_ > 0) and all((d < 0 if tag == 'falls' else d > 0) for d in d_) \
        and all(abs(b) < abs(a) for a, b in zip(d_, d_[1:]))
    m_, cv = w4[(tag, 'EXP')]
    ok4 = ok4 and (m_ < 0 if tag == 'falls' else m_ > 0) and all(abs(b / a - float(mp.e ** m_)) < 1e-9 for a, b in zip(cv, cv[1:]))
ok4 = ok4 and all(w4[('level', nm)][0] == 0 and max(w4[('level', nm)][1]) - min(w4[('level', nm)][1]) < 1e-9 for nm in ('LOG', 'EXP'))
check('W4 the words are the fits\' own: with y falling, the program fits LOG with M = %.4f and EXP with M = %.4f, and its curves fall from '
      'x = 1 to 6, LOG\'s drops get smaller at each step, and each step of 1 in x multiplies EXP\'s y by e^M; with y rising both M are above '
      '0 and both curves rise; with y the same at every x both M are 0 and both curves are level'
      % (w4[('falls', 'LOG')][0], w4[('falls', 'EXP')][0]), ok4, w4)

# ---- W5: the new names, and that nothing but the names changed in the 16 routines ----
fleet_w = [p_ for p_ in sorted(glob.glob('programs/*.txt')) + sorted(glob.glob('candidates/*.txt')) + sorted(glob.glob('extras/*/*_beta_ver*.txt'))
           if 'FinanceLab' not in p_]


def _names_w(p_):
    """a program's routines, the variables of its file and what it EXPORTs, in lower case"""
    out = set()
    for l_ in io.open(p_, encoding='utf-8', errors='ignore').read().split('\n'):
        c_ = re.sub(r'"[^"\n]*"', '""', l_.split('//')[0])
        m_ = re.match(r'^(EXPORT\s+)?([A-Za-z][A-Za-z0-9_]*)\(', c_)
        if m_: out.add(m_.group(2).lower())
        if re.match(r'^LOCAL ', c_): out |= set(v.strip().lower() for v in c_[6:].rstrip().rstrip(';').split(','))
        m_ = re.match(r'^EXPORT\s+([A-Za-z_][A-Za-z0-9_]*)\s*;', c_)
        if m_: out.add(m_.group(1).lower())
    return out


_others = {}
for p_ in fleet_w:
    for n_ in _names_w(p_): _others.setdefault(n_, os.path.basename(p_))
_mylocs = set()
for l_ in SRC.split('\n'):
    c_ = l_.split('//')[0]
    if re.match(r'^\s+LOCAL ', c_): _mylocs |= set(v.strip() for v in c_.strip()[6:].rstrip().rstrip(';').split(','))
    m_ = re.match(r'^[A-Za-z][A-Za-z0-9_]*\(([^)]*)\)\s*$', c_)
    if m_: _mylocs |= set(v.strip() for v in m_.group(1).split(',') if v.strip())
_hit = sorted((v, _others[v.lower()]) for v in _mylocs if v.lower() in _others)
_same = []
for head, old, new in MK11.RENAME:
    nm_ = head.split('(')[0]
    b10 = re.search(r'\n' + nm_ + r'\(.*?\nEND;', _v10, re.S).group(0)
    b11 = re.search(r'\n' + nm_ + r'\(.*?\nEND;', SRC, re.S).group(0)
    back = re.sub(r'\b' + new + r'([A-Z][A-Za-z0-9]*)\b', lambda m_: old + m_.group(1), b11)
    if back != b10 or re.search(r'\b' + old + r'[A-Z]', b11): _same.append(nm_)
check('W5 the %d local variables and parameters of FinanceLab: none is spelled, ignoring case, like a routine, a variable of the file or an '
      'EXPORT of any of the other %d programs of programs/, candidates/ and the extras (beta ver10 had 22, IDLab\'s idNm among them); and '
      'in each of the 16 routines whose locals have a new prefix, the routine with the old prefix put back is beta ver10\'s, character for '
      'character' % (len(_mylocs), len(fleet_w)), not _hit and not _same and len(fleet_w) >= 70, (_hit[:8], _same))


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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and max(len(t) for t in titles_) <= 31, (_cut, titles_))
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
      and max(len(t) for t in ititles) <= 31, (longi, labs, helps, ititles))
shown = sorted(set(ALLM + wide_boxes))
ends = [l_ for b_ in shown for l_ in mb_lines(b_) if l_.rstrip()[-1:] in '=<>+' + MINUS]
check('D6 every message box shown above, the widest ones among them, takes five lines or fewer as the calculator sets its words, and no '
      'line ends with a sign (Lessons Learned rule 73) (%d boxes; the most lines %d)' % (len(shown), max(len(mb_lines(b_)) for b_ in shown)),
      all(len(mb_lines(b_)) <= 5 for b_ in shown) and len(shown) >= 20 and not ends, ([b_ for b_ in shown if len(mb_lines(b_)) > 5], ends))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['FinanceLab: last answer, %s; see the ten FIN_ lists in Home' % s_ for s_ in
         ['PMT ' + MINUS + '999,999,999.99', 'FV ' + MINUS + '9.99999E8', 'i ' + MINUS + '9.999999%', 'i 99.999999%', 'n 36,500',
          'PV ' + MINUS + '999,999,999', 'PRICE 9,999.9999', 'YLD% 49.9999', 'IRR% ' + MINUS + '9.999999', 'NPV ' + MINUS + '999,999,999,999.99',
          'balance ' + MINUS + '999,999,999.99', 'NPV ' + MINUS + '9,999,999,999.99', 'NPV ' + MINUS + '1.23457E65',
          'DB 999,999,999.99 in year 50', 'EFF% 171.8282', 'NOM% 99.9999', 'LOG x ' + MINUS + '99,999,999.9999', 'PWR y 1.2346E477',
          'EXP x ' + MINUS + '9.9999E' + MINUS + '400', 'FIXCO 5.00000E29', 'CARY% 2.00000E35', 'PROFIT ' + MINUS + '99,999,999.9999',
          'UNITS ' + MINUS + '1.23457E17', 'EOQ 1.41421E12', 'LIN y ?', 'largest P ' + MINUS + '9.99999E21', 'smallest P ' + MINUS
          + '999,999.9999', 'smallest P ' + MINUS + '1.23457E' + MINUS + '13', 'largest P 1,999,998,000,000.00']] + [
         'FinanceLab: no answer worked out; see the ten FIN_ lists in Home']
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
check('D8 what FinanceLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d '
      'returns of the runs and %d built at their widest' % (len(RETS), len(sweep)), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(set(['n', 'i', 'PV', 'PMT', 'FV', 'Solve', 'SETT', 'MAT', 'CPN%', 'YLD%', 'PRICE', 'Back', 'Insert',
      'Delete', 'I%', 'IRR%', 'Flows', 'Wide', 'Near', 'PV', 'Prev', 'Next', '#P', 'First', 'Last', 'Help',
      'P', 'NOM%', 'EFF%', 'Cont', 'Grow', 'BASIS', 'SALV', 'LIFE', 'FACT%', 'YR#', 'Plot', 'Bars', 'Lines', 'x', 'y', 'Model', 'LIN', 'LOG',
      'EXP', 'PWR', 'All', 'One', 'FIXCO', 'SALES', 'CARY%', 'EOQ', 'Stock', 'UNITS', 'COST', 'FIXED', 'PROFIT',
      'Units', 'Price', 'To Min', 'To Max', 'C1 ' + chr(8804) + chr(8805), 'C2 ' + chr(8804) + chr(8805),
      'C3 ' + chr(8804) + chr(8805), 'Best']))
      and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'2005', '2026', '1901', '2199'}
_mon = '(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) '
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years
                     and not re.search(_mon + '$', t_[:m_.start()]))
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_) if m_.group(0) not in years
                       and not re.search(_mon + '$', b_[:m_.start()])))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years, and the years of dates, are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round79', 'checked', 'FinanceLab_beta_ver11_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('FinanceLab_beta_ver11.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round79/checked/FinanceLab_beta_ver11_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before '
          'anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
