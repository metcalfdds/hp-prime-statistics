#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_FinanceLab_beta_ver02.py -- checks FinanceLab beta ver02 (6 Dec 2026, round 57), a candidate: Beyond the 12C, whose first page,
Classic 12C, keeps the five numbers of a loan or a savings plan (n, i, PV, PMT, FV) as HP's 12C financial calculator does, and works
out any one of them from the other four by the 12C's rules: i a rate per period, n rounded up to a whole number (down below a
fraction of 0.005), an odd first period with simple or compound interest, End or Begin, and Error 5 as a sentence.

Roger, 6 Dec 2026: he approved the Classic 12C screen (docs/statisticles/CLASSIC_12C_UI_MOCKUP.md) and the title Beyond the 12C, and
at 08:48 answered Claude's plan with "Great! Go!".  He merged beta ver01 (pull request #80) at 10:41.  Beta ver02 is built from it by
verify/round57/make_financelab_ver02.py: Roger's "LX" in the top line (10:40), the four findings of Codex's review of pull request
#80, and a rate shown with the decimals that its bound decides.  This script is beta ver01's with its names changed, the build read
back (R1), and Codex's four examples (C1 to C5).

What this script checks, in the PC harness (ppl_run_v3e with tools/prime_facts_v1.py; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, ASCII code, LOCAL lines, the forms' number fields, the names against the
     built-ins and every word of the other programs, the helpers that are MontyLab's word for word, every routine called, the
     soft keys drawn after the page, the menus' lengths, the two constants of the rate search, no "!=".
  A  arithmetic: the worked examples of HP's 12c platinum user's guide (Edition 4, 2005) and of the HP Prime User Guide and
     hp-prime-kit, through the program's own routines, to the cent; random problems for each register against mpmath at 50
     digits (the answer within the bound the program works out for itself); the rule for rounding n and its refusals against
     the guide's Error 5; every interest rate found against the roots of a polynomial (numpy), an independent way; the last,
     smaller payment against the guide's own way and against a payment-by-payment balance; the program's numbers as text;
     a model of the Prime's 12 digits (verify/round56/digits12_model_v1.py); every number of the help pages worked again.
  B  behaviour: every soft key and row, the arrows, typing with Cancel and every refusal, every menu item with Cancel, the
     settings, the six examples solved through the keys, the last payment in its three cases, Clear, every refusal of Solve
     (registers unchanged), a stale answer shown as "?", the help pages, FinanceLab's own menu, FIN_VALS and the returned line.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen, the pages at their widest numbers, the dialogs' lengths, every
     message box in five lines, the returned line in the Program Catalog's box, the soft keys' labels, screen_text_v1, commas.
  C  the four examples of Codex's review of pull request #80, and an ordinary rate's six decimals.
  R  the build: make_financelab_ver02.py's 49 replacements, applied to beta ver01 as it was merged, give this file.
  Z  the checked file: candidates/FinanceLab_beta_ver02_checked.zip holds this source, Checked.

    python3 verify/verify_FinanceLab_beta_ver02.py            (several minutes)
    python3 verify/verify_FinanceLab_beta_ver02.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('candidates', 'FinanceLab_beta_ver02.txt')
NAME = 'FinanceLab_beta_ver02'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
KEYS = [K1, K2, K3, K4, K5]
ROW = [(100, 37), (100, 60), (100, 83), (100, 106), (100, 129)]      # the rows' middles: 23 px apart from y = 26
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
    """a whole run of FinanceLab(): the opening page takes the first key, then the script on Classic 12C; when the script is
    used up the harness presses Esc whenever the program waits, which goes back to FinanceLab's menu, whose CHOOSE is then
    cancelled, which quits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    h.press('Enter')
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
check('S1 the first line is the pragma; the header names FinanceLab beta ver02, its date, Roger\'s words, the disclaimer and this script, '
      'and keeps beta ver01\'s paragraph; the welcome page says "beta ver02"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FINANCELAB - beta ver02' in SRC
      and '// beta ver01 (6 Dec 2026): first version, round 56.' in SRC and '// beta ver02 (6 Dec 2026): round 57' in SRC
      and '"Great! Go!"' in SRC and 'I\n//   should have said 95/100/200 LX Financial Solver' in SRC
      and 'verify_FinanceLab_beta_ver02.py checks every' in SRC and 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, fyGRAY, 64);' in SRC
      and '// DISCLAIMER: a teaching and demonstration aid.' in SRC and 'Claude Opus 5.5 (Anthropic)' in SRC
      and not re.findall(r'beta ver0[3-9]', SRC))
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
check('S5 every field of the five INPUTs is a number field, {name,[0]} (%s), each a local of its routine' % fnames,
      len(forms) == 4 and fnames == ['tyV', 'yrV', 'ysV', 'peV'] and all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'FinanceLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only FinanceLab() and FIN_VALS are EXPORTed; the other %d routines begin with fy, none spelled like a built-in or the program\'s '
      'name ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and FinanceLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['FIN_VALS', 'FinanceLab'] and all(n.startswith('fy') for n in heads if n != 'FinanceLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'FinanceLab')
theirs = {}
for p_ in sorted(glob.glob('programs/*.txt') + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', io.open(p_, encoding='utf-8', errors='ignore').read())):
        if w_.lower() in mine or w_.lower() in ('fin_vals', 'financelab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
locals_ = set(v.strip() for l in lines if re.match(r'  LOCAL ', l) for v in l.split('//')[0].replace('LOCAL', '').rstrip().rstrip(';').split(','))
check('S7 none of FinanceLab\'s %d routines, %d variables of the file, FIN_VALS and FinanceLab is spelled, ignoring case, like any word of '
      'the other %d programs and the extras; no local (%d) is spelled like a built-in' % (len(heads), len(fvars),
      len(glob.glob('programs/*.txt') + others), len(locals_)),
      not theirs and not [v for v in locals_ if v.lower() in names_b], (theirs, [v for v in locals_ if v.lower() in names_b]))
msgs = re.findall(r'fyMsg\((.*)\);', SRC)
check('S8 every message box is a refusal that says nothing was changed, but the two of the last payment, which say why there is none '
      '(%d of %d); MSGBOX is called only in fyMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),
      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 2 and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(fy[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('fy'))
late = [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]
check('S9 every routine is called somewhere, and every routine is defined before its first call (%d routines)' % len(defined),
      called >= defined and not late, (defined - called, late))
ml = io.open(os.path.join('candidates', 'MontyLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Drain', 'After', 'WaitAny', 'Msg', 'Page', 'Ln', 'PgEnd']
         if body(SRC, 'fy' + nm) is None or body(SRC, 'fy' + nm).replace('fy', 'mh') != body(ml, 'mh' + nm)]
check('S10 the helpers (fyCm the comma routine, fyF, fyPw, fyTW, the waits, the box and the pages) are MontyLab\'s word for word but '
      'the prefix', not diff_, diff_)
dw = body(SRC, 'fyDraw')
check('S11 fyDraw calls DRAWMENU after its BLIT_P (Lessons Learned rule 89), with the six labels n, i, PV, PMT, FV and Solve',
      dw.index('DRAWMENU({"n", "i", "PV", "PMT", "FV", "Solve"});') > dw.index('BLIT_P(G0, 0, 0, G1);'))
x0 = mp.log(mp.mpf('0.9')); x1 = mp.log(2)
check('S12 the rate search\'s two constants are LNP1(-0.1) = %s and LNP1(1) = %s to 12 digits, and it reads the sign at 301 rates '
      '(siX0 and 300 steps), as its comment says' % (mp.nstr(x0, 12), mp.nstr(x1, 12)),
      'siX0 := ' + mp.nstr(x0, 12) + ';' in SRC and '(' + mp.nstr(x1, 12) + ' - siX0) / 300' in SRC and 'FOR siK FROM 1 TO 300 DO' in SRC
      and 'read at 301 rates' in SRC)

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

# ---- the build: beta ver01 as merged, through make_financelab_ver02.py's replacements, is this file ----
sys.path.insert(0, os.path.join(HERE, 'round57'))
import make_financelab_ver02 as MK  # noqa: E402
_v1 = MK.ver01_text()
_built, _nrep = MK.build(_v1)
check('R1 make_financelab_ver02.py\'s %d replacements, each matching once, turn beta ver01 as merged (pull request #80) into this file, '
      'character for character' % _nrep, _built == SRC and _nrep == 49, (len(_built), len(SRC)))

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
    'It opens on a mortgage of 250,000 for 30 years at 5.25%': 360 / 12 == 30,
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
      [c.title for c in h.chooses][:3] == ['Classic 12C'] * 3 and h.chooses[0].items[0] == 'Type a value for PMT'
      and len(h.chooses[0].items) == 8 and G(h, 'fyR')[3] == -1500.5 and G(h, 'fySt') == 2 and not err, (h.chooses[0].items, G(h, 'fyR')))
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
h, res_, err = run(lambda h: (h.tap(*K6), h.press('Esc'), h.choose(2), h.press('Esc'), h.choose(1), h.tap(*K1), h.press('Esc'), h.choose(3)))
fv_ = list(G(h, 'FIN_VALS'))
check('B12 Esc goes to FinanceLab\'s menu (Classic 12C, Help, Quit); Help there shows the help pages; Classic 12C goes back to the page as '
      'it was; Quit returns "%s" and FIN_VALS %s' % (res_, fv_),
      [c.title for c in h.chooses] == ['FinanceLab'] * 3 and h.chooses[0].items == ['Classic 12C (money over time)', 'Help', 'Quit']
      and res_ == 'FinanceLab: last answer, PMT 1,380.51; the five registers are in FIN_VALS'
      and len(fv_) == 7 and fv_[0] == 360 and abs(fv_[3] - 1380.5092553547) < 1e-6 and fv_[5:] == [0, 12] and not err, (res_, fv_, err))
h, res_, err = run()
check('B13 a run that solves nothing returns "FinanceLab: no answer worked out; the five registers are in FIN_VALS"',
      res_ == 'FinanceLab: no answer worked out; the five registers are in FIN_VALS' and not err, (res_, err))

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
sweep = ['FinanceLab: last answer, %s; the five registers are in FIN_VALS' % s_ for s_ in
         ['PMT ' + MINUS + '999,999,999.99', 'FV ' + MINUS + '9.99999E8', 'i ' + MINUS + '9.999999%', 'i 99.999999%', 'n 36,500',
          'PV ' + MINUS + '999,999,999']] + ['FinanceLab: no answer worked out; the five registers are in FIN_VALS']
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
check('D8 what FinanceLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d '
      'returns of the runs and %d built at their widest' % (len(RETS), len(sweep)), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['n', 'i', 'PV', 'PMT', 'FV', 'Solve']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'2005', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('candidates', 'FinanceLab_beta_ver02_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('FinanceLab_beta_ver02.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 candidates/FinanceLab_beta_ver02_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before '
          'anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
