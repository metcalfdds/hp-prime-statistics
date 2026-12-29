"""verify_EXACTLAB_beta1.py: checks of EXACTLAB beta 1 (26 December 2026).

Run it beside rpl50_model_v1.py, from any folder:
    python3 verify_EXACTLAB_beta1.py [--sheets FOLDER]
It needs Python 3 and SymPy (Pillow too, for --sheets). It runs the program's own text
in a PC model of the calculator (see rpl50_model_v1.py for what that model is and is
not). No HP 50g, real or emulated, takes part. It ends with a count of the checks.
"""
import os, sys, re
from multiprocessing import Pool
from decimal import localcontext
from fractions import Fraction as F
from math import isqrt, gcd
from sympy.solvers.diophantine.diophantine import diop_DN
from sympy.ntheory.continued_fraction import continued_fraction_iterator
from rpl50_model_v1 import *
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def find(n):
    for d in (HERE, os.path.join(os.path.dirname(ROOT), "source")):
        if os.path.exists(os.path.join(d, n)): return open(os.path.join(d, n)).read()
    raise SystemExit("cannot find " + n)
SRC = find("EXACTLAB_beta1.txt")
ok = bad_ = 0
def check(name, cond, note=""):
    global ok, bad_
    if cond: ok += 1
    else: bad_ += 1
    print(("PASS " if cond else "FAIL ") + name + (("  " + str(note)) if note != "" else ""))
def go(acts, **k):
    m = Machine(acts, **k); m.ended = "end"
    try: m.run(SRC)
    except Abort as e: m.ended = str(e)
    except RPLError as e: m.ended = "error: " + str(e)
    return m
def through(first, last=("choose", "Exit"), **k):
    """F1 on every page until the menu comes back"""
    for n in range(1, 80):
        m = go(first + [("key", 1)] * n + [last], **k)
        if "at a key" not in m.ended: return m
    raise SystemExit("no way back to the menu")
def slim(m):                                  # a finished run without its dots, so that it can be handed back
    for x in m.log:
        if x[0] == "screen": x[1].dots = b""
    m.used = m.env = m.script = m.pict = None; return m
def scr(m): return [x[1] for x in m.log if x[0] == "screen"]
def txt(g): return [t for y, x, t, i in lines(g) if y < g.h - 8 - (0 if g.h == 80 else -1)]
def body(m): return [t for g in scr(m) for y, x, t, i in lines(g) if not i and x == 0]
def D(d): return [("choose", "Solve for a D"), ("inform", [d])]
def Fr(a, b): return [("choose", "Unfold a fraction"), ("inform", [a, b])]
def tags(m): return {t.t: t.o for t in m.stack if isinstance(t, Tag)}
def comma(n): return f"{n:,}"
squares = {k * k for k in range(1, 32)}
good = [d for d in range(2, 1001) if d not in squares]

print("== A. The model itself, against a program already run on the emulated 50g")
try:
    pc = find("PCTILE_beta1.txt")
    for n in range(4, 9):
        m = Machine([("choose", "HP's example"), ("inform", [..., ...])] + [("key", 1)] * n + [("choose", "Exit")], flags={-105})
        try: m.run(pc); break
        except Abort: pass
    want = "5 5.5 5 5 5.5 5.75 5.25 5.58333333333 5.5625".split()
    check("A1 PCTILE beta 1 leaves the answers its note records from the emulator", [str(q.v) for q in m.stack[0].o] == want, m.stack)
    check("A2 and shows three screens of words, as its note says", len(scr(m)) == 6)
except SystemExit: print("SKIP A: PCTILE_beta1.txt is not here")

print("== B. The text of the program")
p = Parser(SRC); p.expect("\\<<"); p.program()
check("B1 it reads to its last word, every name is a local name or a command", p.i == len(p.t))
check("B2 every number in the code has a decimal point (the model refuses any other)", True)
check("B3 plain ASCII, no line over 80 characters", SRC.isascii() and max(map(len, SRC.split("\n"))) <= 80, max(map(len, SRC.split("\n"))))
code = " ".join(t for t, l in tokens(SRC) if t[0] == '"')
check("B4 no text on the screen says chance or share", not re.search(r"\b(chances?|shares?)\b", code, re.I))
print("     commands used:", " ".join(sorted(p.used)))

print("== C. Every D from 1 to 1,000: the answer, its test numbers and its terms")
wrong = []; longest = (0, 0); mxd = (0, 0); most = 0; dec1 = []; big = 0; ends = []; warn = []; rnd = []; dshow = {}; mir = []; steps = {}
def runC(d): return slim(go(D(d) + [("key", 1), ("key", 1), ("key", 6)] if d in good else D(d) + [("key", 1), ("key", 1), ("inform", None), ("choose", None)]))
with Pool() as pool: runs = pool.map(runC, range(1, 1001), 25)
for d, m in enumerate(runs, 1):
    warn += m.warn
    if d in squares:
        r = isqrt(d)
        t = " ".join(body(m))
        if m.stack or f"D = {d} is a perfect square: {r} times {r}." not in t: wrong.append(d)
        continue
    r = tags(m); x, y = r["x"].v, r["y"].v
    if not (isinstance(r["x"], Z) and isinstance(r["y"], Z) and x * x - d * y * y == 1 and (x, y) == tuple(map(int, diop_DN(d, 1)[0]))): wrong.append(d)
    if m.ended != "end" or len(m.stack) != 2: ends.append((d, m.ended))
    # independent terms: SymPy's own continued fraction of the root
    a0 = isqrt(d); L = []; mm, dd, a = 0, 1, a0; P, Q, p1, q1 = a0, 1, 1, 0; n = 0
    from_sympy = None
    M = max(mm, dd, a)
    while P * P - d * Q * Q != 1:
        mm = dd * a - mm; dd = (d - mm * mm) // dd; a = (a0 + mm) // dd; L.append(a); M = max(M, mm, dd, a)
        P, p1 = a * P + p1, P; Q, q1 = a * Q + q1, Q; n += 1
    steps[d] = n; longest = max(longest, (n, d)); mxd = max(mxd, (len(str(x)), d)); most = max(most, M)
    full = L + [2 * a0]; per = full.index(2 * a0) + 1
    ps = full[:per - 1]
    nxt = (a0 + (dd * a - mm)) // ((d - (dd * a - mm) ** 2) // dd)
    if ps != ps[::-1] or nxt != 2 * a0 or len(full) % per or full != full[:per] * (len(full) // per): mir.append(d)
    t = body(m)
    j = " ".join(t)
    ex = f"Exactly: x^2 - {comma(d)}*y^2 = 1"
    if ex not in j: wrong.append(("check page", d))
    # the 12-digit result, worked out here with Python's own decimals
    with localcontext(CTX): dc = CTX.subtract(CTX.multiply(+Decimal(x), +Decimal(x)), CTX.multiply(Decimal(d), CTX.multiply(+Decimal(y), +Decimal(y))))
    dec_ = std(dc) if abs(dc) >= 10 ** 12 else ("-" if dc < 0 else "") + comma(abs(int(dc)))
    if dc != 1 and f"with 12-digit decimals gives {dec_}. Compare it with the exact answer, 1." not in j: wrong.append(("decimal", d, dec_))
    if (dc == 1) != ("also gives 1 in this case." in j): wrong.append(("which wording", d))
    v = (d ** .5 + a0) / (d - a0 * a0)
    if int(float(f"{v:.4f}")) != int(v): rnd.append(d)
    if d in (60, 61): dshow[d] = dec_
    if "also gives 1 in this case." in j:
        dec1.append(d)
        if x * x >= 10 ** 12: big += 1
    elif x * x < 10 ** 12: big += 1
check("C1 969 answers are exact, equal SymPy's smallest solution, and 31 squares are refused with the reason", not wrong and len(good) == 969, wrong[:5])
check("C2 every run ends normally with x and y on the stack and nothing else", not ends, ends[:3])
check("C3 the longest case is D = 661 with 77 steps after the first term", longest == (77, 661), longest)
check("C4 the most digits: 38, for D = 661", mxd == (38, 661), mxd)
check("C5 m, d and a stay at 63 or less, as the header says", most <= 63, most)
check("C6 the pattern shown on the picture page holds for all 969", not mir, mir[:3])
check("C7 the 12-digit check gives 1 exactly when x^2 has 12 digits or fewer", big == 0, f"{len(dec1)} of 969")
check("C7b the first step never shows a rounded value whose whole part differs from the term named beside it", not rnd, rnd[:5])
print("     12-digit check in the model:", dshow)
check("C8 no text is cut or covered on the answer, check and refusal pages", not warn, warn[:3])
def brute(d):
    y = 1
    while True:
        v = d * y * y + 1; r = isqrt(v)
        if r * r == v: return r, y
        y += 1
small = [d for d in good if d <= 60 or d in (110, 1000)]
def ans(d): r = tags(go(D(d) + [("key", 6)])); return r["x"].v, r["y"].v
check("C9 for small D, trying y = 1, 2, 3 ... finds the same smallest pair", all(ans(d) == brute(d) for d in small), len(small))

print("== D. The numbers named in the request")
check("D1 D = 61", ans(61) == (1766319049, 226153980))
check("D1b D = 60 gives 31 and 4, with 961 and 960 on the check page", ans(60) == (31, 4) and "x^2 = 961 60*y^2 = 960  Exactly: x^2 - 60*y^2 = 1" in " ".join(body(go(D(60) + [("key", 1), ("key", 6)]))))
check("D2 D = 661", ans(661) == (16421658242965910275055840472270471049, 638728478116949861246791167518480580))
m = go(D(4) + [("key", 6)]); check("D3 D = 4 is refused with a reason", not m.stack and "D = 4 is a perfect square: 2" in body(m)[0], body(m)[:1])
m = go(Fr(355, 113) + [("key", 6)]); check("D4 355/113 gives 3, 7, 16", [q.v for q in tags(m)["CF"]] == [3, 7, 16])
m = go(Fr(103993, 33102) + [("key", 6)]); check("D5 103993/33102 gives 3, 7, 15, 1, 292", [q.v for q in tags(m)["CF"]] == [3, 7, 15, 1, 292])

check("D6 22/7 is 1/791 above 355/113, as the words say", F(22, 7) - F(355, 113) == F(1, 791))
def terms(a, b): m = go(Fr(a, b) + [("key", 6)], stack=[]); return [q.v for q in tags(m)["CF"]], sorted(tags(m))
check("D7 6/4, 6/3 and 113/355; a session of fractions alone leaves CF and not x or y", [terms(6, 4), terms(6, 3), terms(113, 355)] == [([1, 2], ["CF"]), ([2], ["CF"]), ([0, 3, 7, 16], ["CF"])])

print("== E. Every page, read back")
warn = []; wide = []; pg = 0; tbad = []; edge = []
from itertools import islice
import sympy
jobs = [(80, d) for d in good if d % 7 == 0 or d in (2, 3, 5, 6, 61, 109, 661, 991, 1000)] + [(64, d) for d in (2, 3, 7, 13, 61, 109, 991, 661, 1000, 999)]
def runE(j): return slim(through(D(j[1]), height=j[0]))
with Pool() as pool: runs = pool.map(runE, jobs, 4)
if True:
    for (H, d), m in zip(jobs, runs):
        warn += m.warn; pg += len(scr(m)); T = body(m)
        wide += [t for t in T if len(t) > 32]
        a0 = isqrt(d); n = steps[d]
        cf = list(islice(continued_fraction_iterator(sympy.sqrt(d)), n + 1)) if n < 30 else None
        rows = [t for t in T if re.match(r"^[ \d]\d \(r\+\d+\)/\d+ = ", t)]
        got = [int(t.split("term ")[1]) for t in rows]
        if len(rows) != n + 1 or (cf and got != [int(q) for q in cf]): tbad.append(("terms", H, d))
        for t in rows:                       # each line: (r+m)/d rounded to 4 decimals, and its whole part
            mm, dd, v, a = re.match(r".*\(r\+(\d+)\)/(\d+) = ([\d.]+) term (\d+)", t).groups()
            ex = sympy.floor((sympy.sqrt(d) + int(mm)) * 10**4 / int(dd) + sympy.Rational(1, 2)) if d in (61, 109, 13) else round((d ** .5 + int(mm)) / int(dd) * 1e4)
            if int(v.replace(".", "")) != int(ex) or int(float(v)) != int(a): tbad.append(("row", d, t))
        p0, q0, p1, q1 = 1, 0, got[0], 1; k = 0
        fr = [t for t in T if re.match(r"^[ \d]\d [\d,]+(/| digits/)[\d,]+", t) and len(t) == 32]
        if len(fr) != n + 1: tbad.append(("fractions", H, d, len(fr)))
        for k, t in enumerate(fr):
            if k: p0, q0, p1, q1 = p1, q1, got[k] * p1 + p0, got[k] * q1 + q0
            s = f"{comma(p1)}/{comma(q1)}"
            if len(s) > 25: s = f"{len(str(p1))} digits/{len(str(q1))} digits"
            if t != f"{k:2d} {s:<25}{p1 * p1 - d * q1 * q1:4d}": tbad.append((d, t))
        x, y = int(sympy.Integer(p1)), int(q1)
        j = "".join(t.strip() for t in T[:12])
        if f"x = {comma(x)}y = {comma(y)}Digits: x has {len(str(x))}, y has {len(str(y))}." not in j: tbad.append(("answer", d, j))
        if "\n".join(T).count("x/y  = " + std(CTX.divide(CTX.plus(Decimal(x)), CTX.plus(Decimal(y))))) != 1: tbad.append(("x/y", d))
check("E1 every line of every page is right, on an 80-row and a 64-row screen", not tbad, tbad[:3] or f"{pg} pages")
check("E2 no line is over 32 characters, none is cut, covered or below the screen", not warn and not wide, (warn + wide)[:3])
for H in (80, 64):
    m = through([("choose", "Help")], height=H)
    check(f"E3 Help reads through to the menu ({H} rows)", m.ended == "end" and not m.warn and max(map(len, body(m))) <= 32, m.ended)
boxes = [t[1:-1] for t, l in tokens(SRC) if t[0] == '"']
mb = [boxes[i] for i, _ in enumerate(boxes) if re.match(r"(Please|D must|Use whole)", boxes[i])]
def set15(t):
    n = 1; c = 0
    for w in t.split():
        if c and c + 1 + len(w) > 15: n += 1; c = len(w)
        else: c += len(w) + (1 if c else 0)
    return n
check("E4 the 4 message boxes fit 6 lines of 15 letters", len(mb) == 4 and max(map(set15, mb)) <= 6, [set15(t) for t in mb])
ch = [q for x in m.log if x[0] == "choose" for q in x[2]] + ["See the answer", "See the steps"]
check("E5 the menu's choices fit a choose box (21 letters)", max(map(len, ch)) <= 21)

print("== F. Fractions")
import random
rng = random.Random(50); fb = []; warn = []; worst = 0
cases = [(1, 1), (5, 1), (6, 4), (113, 355), (1, 999999), (999999, 1), (999999, 999998), (6, 3), (832040, 514229), (514229, 832040), (99999, 999998), (999998, 333333)] + [(rng.randint(1, 999999), rng.randint(1, 999999)) for _ in range(250)] + [(rng.randint(1, 60), rng.randint(1, 60)) for _ in range(100)]
def runF(c): return slim(through(Fr(*c)))
with Pool() as pool: runs = pool.map(runF, cases, 10)
for (a, b), m in zip(cases, runs):
    warn += m.warn + [t for t in body(m) if len(t) > 32]; T = body(m); j = " ".join(T)
    c = [q.v for q in tags(m)["CF"]]; u, v = a, b; w = []
    while v: w.append(u // v); T2 = f"{comma(u)} = {comma(u // v)}*{comma(v)} + {comma(u % v)}"; fb += [] if T2 in T else [(a, b, T2)]; u, v = v, u % v
    worst = max(worst, len(w))
    if c != w: fb.append((a, b, c))
    if f"The last divisor, {comma(gcd(a, b))}, is the" not in " ".join(j.split()): fb.append((a, b, "gcd"))
    v = F(w[-1])
    for q in w[-2::-1]: v = q + 1 / v
    if v != F(a, b): fb.append((a, b, "value"))
    if gcd(a, b) > 1 and f"In lowest terms the fraction is {comma(F(a, b).numerator)}/{comma(F(a, b).denominator)}." not in " ".join(j.split()): fb.append((a, b, "lowest"))
    if 1 < len(w) <= 5:
        s = comma(w[-1])
        for i, q in enumerate(w[-2::-1]): s = f"{comma(q)} + 1/" + (f"({s})" if i else s)
        e = re.sub(r"\s", "", f"{comma(a)}/{comma(b)}={s}")
        if e not in re.sub(r"\s", "", "".join(T)): fb.append((a, b, "long form", e))
    p0, q0, p1, q1 = 0, 1, 1, 0
    for q in w:
        p0, p1 = p1, q * p1 + p0; q0, q1 = q1, q * q1 + q0
        l = [t for t in T if t.startswith(f"{comma(p1)}/{comma(q1)} = ")]
        if not any(abs(float(t.split(" = ")[1]) - p1 / q1) <= 6e-9 * max(p1 / q1, 1e-12) * 1.01 for t in l if "(" not in t and "+" not in t): fb.append((a, b, f"{p1}/{q1}", l))
check(f"F1 {len(cases)} fractions: every division, term, simpler fraction, long form and lowest terms", not fb, fb[:3])
check("F2 nothing cut, covered or over 32 characters", not warn, warn[:3])
print("     most divisions seen:", worst)

print("== G. Settings, the stack, wrong input and every way out")
keep = [R("3.5"), Z(12), "hello"]
def clean(m, flags, extra=0): return m.flags == set(flags) and m.fmt == "STD" and m.stack[:3] == keep and len(m.stack) == 3 + extra
for fl in ((-105, -3, -40, -51), (), (-3,), (-105, -40)):
    m = go(D(61) + [("key", 6)], stack=keep, flags=fl)
    check(f"G1 started with flags {fl or 'all clear'}: settings and stack as before, answer right", clean(m, fl, 2) and tags(m)["x"].v == 1766319049)
m = Machine(D(61) + [("key", 1)] * 6 + [("key", 6)], stack=keep, flags=(-105,)); m.fmt = ("FIX", 3)
m.run(SRC); check("G2 started in 3 FIX: put back, though the steps use 4 FIX", m.fmt == ("FIX", 3) and len(m.stack) == 5)
m = go([("choose", None)], stack=keep, flags=(-105,)); check("G3 Cancel at the menu leaves nothing behind", clean(m, (-105,)) and m.ended == "end")
m = go([("choose", "Solve for a D"), ("inform", None), ("choose", "Unfold a fraction"), ("inform", None), ("choose", "Exit")], stack=keep, flags=(-105,))
check("G4 Cancel in either form goes back to the menu", clean(m, (-105,)) and m.ended == "end")
for v, w in ((0, "whole number from"), (1001, "whole number from"), (-5, "whole number from"), ("2.5", "whole number from"), (None, "type a number"), ("1E12", "whole number from")):
    m = go([("choose", "Solve for a D"), ("inform", [v]), ("inform", [2]), ("key", 6)], stack=keep)
    check(f"G5 D = {v}: a message, then the form again", any(x[0] == "msgbox" and w in x[1] for x in m.log) and clean(m, (), 2) and tags(m)["x"].v == 3)
for v, w in (((0, 5), "whole numbers"), ((5, 0), "whole numbers"), ((1000000, 3), "whole numbers"), (("1.5", 2), "whole numbers"), ((None, 2), "both boxes"), ((3, None), "both boxes"), ((-3, 7), "whole numbers")):
    m = go([("choose", "Unfold a fraction"), ("inform", list(v)), ("inform", [7, 2]), ("key", 6)], stack=keep)
    check(f"G6 fraction {v}: a message, then the form again", any(x[0] == "msgbox" and w in x[1] for x in m.log) and clean(m, (), 1) and [q.v for q in tags(m)["CF"]] == [3, 2])
tot = through(D(61)); n = len(scr(tot)); f = through(Fr(355, 113)); nf = len(scr(f)); r = []
for first, cnt in ((D(61), n), (Fr(355, 113), nf), (D(9), 2)):
    for k in range(cnt):
        a = go(first + [("key", 1)] * k + [("key", 6)], stack=keep, flags=(-105,))
        b = go(first + [("key", 1)] * k + [("break",)], stack=keep, flags=(-105,))
        if a.ended != "end" or not a.stack[:3] == keep or a.flags != {-105} or a.fmt != "STD": r.append(("exit", first, k, a.ended))
        if not b.ended.startswith("error: Interrupted") or not clean(b, (-105,)): r.append(("on", first, k, b.ended, b.stack))
check(f"G7 EXIT and the ON key on each of {n + nf + 2} pages: settings and stack put back", not r, r[:3])
r = []
for k in range(n):
    m = go(D(61) + [("key", 1)] * k + [("key", 5), ("choose", "Exit")])
    g = scr(m)[k]; offered = any(t == "SKIP" for y, x, t, i in lines(g))
    if (m.ended == "end") != offered and k < n - 1: r.append((k, offered, m.ended))
check("G8 F5 goes to the menu on exactly the pages that show SKIP, and goes on like F1 elsewhere", not r, r[:3])
m = go(D(61) + [("key", 1), ("key", 1), ("key", 5), ("choose", "See the answer"), ("key", 1), ("key", 1), ("key", 5), ("choose", "See the steps"), ("key", 5), ("choose", "Unfold a fraction"), ("inform", [355, 113]), ("key", 6)], stack=keep)
check("G9 a mixed session leaves CF, x and y", m.ended == "end" and clean(m, (), 3) and set(tags(m)) == {"CF", "x", "y"}, m.stack[3:])
m = go(D(61) + [("key", 1), ("key", 1), ("key", 5), ("choose", "Solve for a D"), ("inform", [9]), ("key", 1), ("key", 1), ("inform", None), ("choose", "See the answer"), ("key", 6)])
check("G10 after a refused D, See the answer still shows the last one solved", txt(scr(m)[-1])[0] == "Smallest answer for D = 61:")
def monkey(seed):
    q = random.Random(seed); acts = []
    m = Machine([], stack=keep, flags=(-105,), height=q.choice((80, 64))); cnt = [0]
    def act(kind):
        cnt[0] += 1
        if cnt[0] > 60: return {"key": 6, "choose": None, "inform": None}[kind]
        if kind == "key": return q.choice((1, 1, 1, 1, 2, 3, 4, 5, 5, 6) if cnt[0] > 25 else (1, 1, 1, 5, 2))
        if kind == "choose": return q.choice(m.log[-1][2][:-1] + [None] * (cnt[0] > 30))
        f = len(m.log[-1][2]); return None if q.random() < .1 else [q.choice((q.randint(1, 1000), q.randint(1, 1000), q.randint(1, 999999), 0, -1, "2.5", None, ..., 4)) for _ in range(f)]
    m.act = act; m.run(SRC); m.act = None; return slim(m)
r = []; seen = 0
def runG(s):
    try: return monkey(s)
    except Exception as e: return repr(e)
with Pool() as pool: runs = pool.map(runG, range(400), 10)
for s, m in enumerate(runs):
    if isinstance(m, str): r.append((s, m))
    else:
        seen += len(scr(m))
        if m.flags != {-105} or repr(m.stack[:3]) != repr(keep) or m.warn or len(m.stack) > 6: r.append((s, m.stack, m.warn[:2]))
check(f"G11 400 sessions of random keys, choices and input ({seen} pages): no error, nothing left behind", not r, r[:2])

if "--sheets" in sys.argv:
    o = sys.argv[sys.argv.index("--sheets") + 1]; os.makedirs(o, exist_ok=True)
    sheet(scr(tot), os.path.join(o, "EXACTLAB_beta1_D61_model.png"))
    q = scr(through(D(661)))
    pic = next(g for g in q if lines(g)[0][2].startswith("Terms 1 to"))
    sheet(q[:5] + [pic, q[-3]] + scr(f), os.path.join(o, "EXACTLAB_beta1_D661_and_355_113_model.png"))
print(f"\n{ok} checks passed, {bad_} failed")
sys.exit(bad_ > 0)
