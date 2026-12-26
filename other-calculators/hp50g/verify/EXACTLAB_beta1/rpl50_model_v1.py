"""rpl50_model_v1.py: a small PC model of the HP 50g's User RPL (26 December 2026).

It runs the text of a program written for the HP 50g, with a list of key presses, and
keeps every screen that the program draws. It is NOT an emulator: it holds none of HP's
code and knows only the commands listed below, as HP's Advanced User's Reference
describes them. It stops with an error on any command, type or name that it does not
know, so a slip in the program shows up as an error and is not guessed at. In
particular it refuses to mix an ordinary number with an exact whole number, which the
calculator would allow, because a program that does so may lose digits.

What it cannot show: the calculator's speed, its real fonts, its menus and forms as
drawn, its memory use, or any behavior that the manual does not describe.

Ordinary numbers have 12 digits (Python decimal, rounding half to even); exact whole
numbers are Python integers. Local variables are found at run time from the innermost
program outward, as on the calculator, so a helper that reads a name that its caller
has reused gets the caller's value here too. Used by verify_EXACTLAB_beta1.py.
"""
import re
from decimal import Decimal, Context, ROUND_HALF_EVEN, ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_UP

CTX = Context(prec=12, rounding=ROUND_HALF_EVEN, Emax=499, Emin=-499)

class RPLError(Exception): pass
class Abort(Exception): pass
class R:                                    # an ordinary (real) number
    __slots__ = ("v",)
    def __init__(s, v): s.v = CTX.plus(Decimal(v))
    def __repr__(s): return f"R({s.v})"
class Z:                                    # an exact whole number
    __slots__ = ("v",)
    def __init__(s, v): s.v = int(v)
    def __repr__(s): return f"Z({s.v})"
class B:                                    # a binary integer, # 24d
    __slots__ = ("v",)
    def __init__(s, v): s.v = int(v)
    def __repr__(s): return f"#{s.v}d"
class Name:
    def __init__(s, n): s.n = n
    def __repr__(s): return f"'{s.n}'"
class Tag:
    def __init__(s, t, o): s.t, s.o = t, o
    def __repr__(s): return f":{s.t}:{s.o}"
class NoVal:
    def __repr__(s): return "NOVAL"
NOVAL = NoVal()
class Prog:
    def __init__(s, body): s.body = body
    def __repr__(s): return "<<...>>"
class Grob:
    """w by h dots, with the pieces of text that were put in it"""
    def __init__(s, w, h, dots=None, texts=None):
        s.w, s.h = w, h
        s.dots = dots if dots is not None else bytearray(w * h)
        s.texts = texts or []
    def copy(s): return Grob(s.w, s.h, bytearray(s.dots), list(s.texts))

# a 3 x 5 letter shape for the pictures (drawn for this file; not HP's font)
FONT = {
 ' ':"000000000000000",'A':"010101111101101",'B':"110101110101110",'C':"011100100100011",'D':"110101101101110",
 'E':"111100110100111",'F':"111100110100100",'G':"011100101101011",'H':"101101111101101",'I':"111010010010111",
 'J':"001001001101010",'K':"101101110101101",'L':"100100100100111",'M':"101111111101101",'N':"110101101101101",
 'O':"010101101101010",'P':"110101110100100",'Q':"010101101010001",'R':"110101110101101",'S':"011100010001110",
 'T':"111010010010010",'U':"101101101101111",'V':"101101101101010",'W':"101101111111101",'X':"101101010101101",
 'Y':"101101010010010",'Z':"111001010100111",
 'a':"000011101101011",'b':"100110101101110",'c':"000011100100011",'d':"001011101101011",'e':"000010111100011",
 'f':"001010111010010",'g':"000011101011110",'h':"100110101101101",'i':"010000010010010",'j':"001000001001110",
 'k':"100101110101101",'l':"110010010010111",'m':"000111111101101",'n':"000110101101101",'o':"000010101101010",
 'p':"000110101110100",'q':"000011101011001",'r':"000011100100100",'s':"000011110011110",'t':"010111010010001",
 'u':"000101101101011",'v':"000101101101010",'w':"000101101111111",'x':"000101010010101",'y':"000101101011110",
 'z':"000111011110111",
 '0':"010101101101010",'1':"010110010010111",'2':"110001010100111",'3':"110001010001110",'4':"101101111001001",
 '5':"111100110001110",'6':"011100110101010",'7':"111001010010010",'8':"010101010101010",'9':"010101011001110",
 '.':"000000000000010",',':"000000000010100",'-':"000000111000000",'+':"000010111010000",'*':"101010111010101",
 '/':"001001010100100",'^':"010101000000000",'=':"000111000111000",'(':"001010010010001",')':"100010010010100",
 ':':"000010000010000",'?':"110001010000010","'":"010010000000000",'>':"100010001010100",'<':"001010100010001",
 '"':"101101000000000",'%':"101001010100101",
}
def text_grob(t):
    g = Grob(4 * len(t), 6)
    for k, c in enumerate(t):
        if c not in FONT: raise RPLError(f"character {c!r} is not in the model's font")
        for i, b in enumerate(FONT[c]):
            if b == '1': g.dots[(i // 3 + 1) * g.w + 4 * k + i % 3] = 1
    g.texts.append((0, 0, t, False))
    return g

def std(v):
    """STD format of an ordinary number, as ->STR gives it"""
    v = CTX.plus(v)
    if v == 0: return "0."
    sign, digs, ex = v.normalize(CTX).as_tuple()
    s = "".join(map(str, digs)); pt = len(s) + ex          # value = 0.s * 10^pt
    if 0 < pt <= 12: out = s.ljust(pt, "0")[:pt] + "." + s[pt:]
    elif pt <= 0 and -pt + len(s) <= 12: out = "." + "0" * -pt + s
    else: out = s[0] + "." + s[1:] + "E" + str(pt - 1)
    return ("-" if sign else "") + out

TOK = re.compile(r'''\s+|@[^\n]*|"(?:[^"\\]|\\.)*"|\#\s*\d+d|'[^']+'|\\<<|\\>>|[{}]|[^\s{}"@']+''', re.X)
NUM = re.compile(r'^-?(\d+\.?\d*|\.\d+)(E-?\d+)?$')
STRUCT = {"IF","THEN","ELSE","END","CASE","FOR","NEXT","STEP","WHILE","REPEAT","IFERR"}

def tokens(src):
    if src.startswith("%%HP"): src = src.split("\n", 1)[1]
    out, i, line = [], 0, 2
    while i < len(src):
        m = TOK.match(src, i)
        if not m: raise SyntaxError(f"line {line}: cannot read {src[i:i+30]!r}")
        t = m.group()
        if not t[0].isspace() and t[0] != "@": out.append((t, line))
        line += t.count("\n"); i = m.end()
    return out

class Parser:
    def __init__(s, src): s.t = tokens(src); s.i = 0; s.scopes = []; s.used = set()
    def peek(s): return s.t[s.i][0]
    def next(s): s.i += 1; return s.t[s.i - 1]
    def expect(s, w):
        t, l = s.next()
        if t != w: raise SyntaxError(f"line {l}: expected {w}, found {t}")
    def declared(s, n): return any(n in x for x in s.scopes)
    def program(s):                            # the opening << has been read
        body = s.block({"\\>>"}); s.expect("\\>>"); return Prog(body)
    def block(s, stop):
        out = []
        while s.peek() not in stop: out.append(s.item())
        return out
    def item(s):
        t, l = s.next()
        if t == "\\<<": return ("push", s.program(), l)
        if t == "{": return ("push", s.lst(), l)
        if t[0] == '"': return ("push", t[1:-1], l)
        if t[0] == "#": return ("push", B(t[1:-1].strip()), l)
        if t[0] == "'":
            if not s.declared(t[1:-1]): raise SyntaxError(f"line {l}: {t} is not a local name here")
            return ("push", Name(t[1:-1]), l)
        if NUM.match(t): return ("push", s.number(t, l), l)
        if t == "GROB":
            w, h, hx = s.next()[0], s.next()[0], s.next()[0]; return ("push", hexgrob(int(w), int(h), hx), l)
        if t == "\\->":
            names = []
            while s.peek() != "\\<<": names.append(s.next()[0])
            for n in names:
                if n in CMDS or n in STRUCT: raise SyntaxError(f"line {l}: {n} is a command, not a name")
            if len(set(names)) != len(names): raise SyntaxError(f"line {l}: a name is given twice")
            s.next(); s.scopes.append(names); p = s.program(); s.scopes.pop()
            return ("let", names, p, l)
        if t == "IF":
            c = s.block({"THEN"}); s.next(); a = s.block({"ELSE", "END"}); b = []
            if s.next()[0] == "ELSE": b = s.block({"END"}); s.next()
            return ("if", c, a, b, l)
        if t == "IFERR":
            c = s.block({"THEN"}); s.next(); a = s.block({"ELSE", "END"}); b = []
            if s.next()[0] == "ELSE": b = s.block({"END"}); s.next()
            return ("iferr", c, a, b, l)
        if t == "CASE":
            cl = []
            while True:
                c = s.block({"THEN", "END"})
                if s.next()[0] == "END": return ("case", cl, c, l)
                b = s.block({"END"}); s.next(); cl.append((c, b))
        if t == "WHILE":
            c = s.block({"REPEAT"}); s.next(); b = s.block({"END"}); s.next(); return ("while", c, b, l)
        if t == "FOR":
            v = s.next()[0]; s.scopes.append([v]); b = s.block({"NEXT", "STEP"}); s.scopes.pop()
            return ("for", v, b, s.next()[0], l)
        if t in STRUCT: raise SyntaxError(f"line {l}: {t} out of place")
        if t in CMDS: s.used.add(t); return ("cmd", t, l)
        if s.declared(t): return ("name", t, l)
        raise SyntaxError(f"line {l}: {t} is neither a command of the model nor a local name")
    def number(s, t, l):
        if "." not in t and "E" not in t: raise SyntaxError(f"line {l}: the number {t} has no decimal point")
        return R(t)
    def lst(s):
        out = []
        while s.peek() != "}":
            t, l = s.next()
            if t == "{": out.append(s.lst())
            elif t[0] == '"': out.append(t[1:-1])
            elif NUM.match(t): out.append(s.number(t, l))
            else: raise SyntaxError(f"line {l}: {t} in a list is not known to the model")
        s.next(); return out

def hexgrob(w, h, hx):
    g = Grob(w, h); per = 2 * ((w + 7) // 8)
    for y in range(h):
        for x in range(w):
            if int(hx[y * per + x // 4], 16) >> (x % 4) & 1: g.dots[y * w + x] = 1
    return g

def typ(o):
    return {R: 0, str: 2, list: 5, Name: 6, Prog: 8, B: 10, Grob: 11, Tag: 12, Z: 28, NoVal: 19}[type(o)]
def same(a, b):
    if type(a) is not type(b): return False
    if isinstance(a, list): return len(a) == len(b) and all(map(same, a, b))
    if isinstance(a, str): return a == b
    if a is NOVAL: return True
    return a.v == b.v

class Machine:
    """script: what the person does, in order: ('choose', label or None), ('inform', [values] or None),
    ('key', 1 to 6) or ('break',), which is the ON key at a wait"""
    def __init__(s, script, height=80, stack=(), flags=()):
        s.stack = list(stack); s.env = []; s.flags = set(flags); s.fmt = "STD"
        s.script = list(script); s.H = height; s.pict = Grob(131, 64); s.log = []; s.errn = None
        s.steps = 0; s.line = 0; s.warn = []
    # ---- helpers
    def pop(s, *types):
        if not s.stack: raise RPLError("Too Few Arguments")
        o = s.stack.pop()
        if types and not isinstance(o, types):
            s.stack.append(o); raise RPLError(f"Bad Argument Type: {o!r}")
        return o
    def push(s, o): s.stack.append(o)
    def real(s): return s.pop(R).v
    def int(s):
        v = s.real()
        if v != int(v): raise RPLError(f"the model wants a whole number here, not {v}")
        return int(v)
    def look(s, n):
        for f in reversed(s.env):
            if n in f: return f
        raise RPLError(f"no local variable {n}")
    def true(s):
        o = s.pop(R, Z); return o.v != 0
    def act(s, kind):
        if not s.script: raise Abort(f"the script ended at a {kind}")
        a = s.script.pop(0)
        if a[0] == "break" and kind == "key": raise RPLError("Interrupted")
        if a[0] != kind: raise Abort(f"the script has {a}, the program is at a {kind}")
        return a[1]
    # ---- running
    def run(s, src):
        p = Parser(src); p.expect("\\<<"); prog = p.program()
        if p.i != len(p.t): raise SyntaxError("text after the end of the program")
        s.used = p.used; s.ev(prog); return s
    def ev(s, prog):
        for it in prog.body: s.do(it)
    def blk(s, b):
        for it in b: s.do(it)
    def do(s, it):
        s.steps += 1
        if s.steps > 50_000_000: raise Abort("too long")
        k = it[0]; s.line = it[-1]
        if k == "push": s.push(it[1])
        elif k == "cmd": CMDS[it[1]](s)
        elif k == "name": s.push(s.look(it[1])[it[1]])
        elif k == "let":
            f = {}
            if len(s.stack) < len(it[1]): raise RPLError("Too Few Arguments")
            for n in reversed(it[1]): f[n] = s.stack.pop()
            s.env.append(f)
            try: s.ev(it[2])
            finally: s.env.pop()
        elif k == "if":
            s.blk(it[1]); s.blk(it[2] if s.true() else it[3])
        elif k == "case":
            for c, b in it[1]:
                s.blk(c)
                if s.true(): s.blk(b); return
            s.blk(it[2])
        elif k == "while":
            while True:
                s.blk(it[1])
                if not s.true(): break
                s.blk(it[2])
        elif k == "for":
            hi = s.real(); lo = s.real(); f = {it[1]: R(lo)}; s.env.append(f)
            try:
                while True:
                    s.blk(it[2]); st = Decimal(1) if it[3] == "NEXT" else s.real()
                    f[it[1]] = R(f[it[1]].v + st)
                    if (st > 0 and f[it[1]].v > hi) or (st < 0 and f[it[1]].v < hi): break
            finally: s.env.pop()
        elif k == "iferr":
            depth = len(s.env)
            try: s.blk(it[1])
            except RPLError as e:
                del s.env[depth:]; s.errn = str(e); s.errline = s.line; s.blk(it[2])
            else: s.blk(it[3])

# ---- the commands ---------------------------------------------------------------
CMDS = {}
def cmd(*names):
    def d(f):
        for n in names: CMDS[n] = f
        return f
    return d
def arith(name, rf, zf):
    def f(m):
        b, a = m.pop(), m.pop()
        if isinstance(a, list) or isinstance(b, list):
            if name == "+":
                m.push((a if isinstance(a, list) else [a]) + (b if isinstance(b, list) else [b])); return
            if isinstance(a, list) and isinstance(b, R): m.push([R(rf(q.v, b.v)) if isinstance(q, R) else bad(q) for q in a]); return
            raise RPLError("Bad Argument Type")
        if name == "+" and (isinstance(a, str) or isinstance(b, str)):
            if not (isinstance(a, str) and isinstance(b, str)):
                raise RPLError("the model wants two texts for +")
            m.push(a + b); return
        if isinstance(a, R) and isinstance(b, R): m.push(R(rf(a.v, b.v)))
        elif isinstance(a, Z) and isinstance(b, Z):
            if -105 in m.flags: raise RPLError("exact numbers in approximate mode")
            m.push(Z(zf(a.v, b.v)))
        else: raise RPLError(f"Bad Argument Type for {name}: {a!r} {b!r} (exact and ordinary numbers mixed?)")
    CMDS[name] = f
def bad(q): raise RPLError(f"Bad Argument Type {q!r}")
def zdiv(a, b): raise RPLError("the model does not divide exact numbers")
arith("+", CTX.add, lambda a, b: a + b)
arith("-", CTX.subtract, lambda a, b: a - b)
arith("*", CTX.multiply, lambda a, b: a * b)
def rdiv(a, b):
    if b == 0: raise RPLError("Infinite Result")
    return CTX.divide(a, b)
arith("/", rdiv, zdiv)
for _n, _f in {"<": lambda a, b: a < b, ">": lambda a, b: a > b, "\\<=": lambda a, b: a <= b, "\\>=": lambda a, b: a >= b}.items():
    def _g(m, f=_f):
        b, a = m.pop(R), m.pop(R); m.push(R(int(f(a.v, b.v))))
    CMDS[_n] = _g
@cmd("==")
def _(m):
    b, a = m.pop(), m.pop()
    if {type(a), type(b)} == {R, Z}: raise RPLError("exact and ordinary numbers compared")
    m.push(R(int(same(a, b))))
@cmd("\\=/")
def _(m): CMDS["=="](m); m.push(R(int(not m.true())))
CMDS["SAME"] = CMDS["=="]
@cmd("AND")
def _(m): b, a = m.real(), m.real(); m.push(R(int(a != 0 and b != 0)))
@cmd("OR")
def _(m): b, a = m.real(), m.real(); m.push(R(int(a != 0 or b != 0)))
@cmd("NOT")
def _(m): m.push(R(int(m.real() == 0)))
def one(name, f):
    def g(m): m.push(R(f(m.real())))
    CMDS[name] = g
one("IP", lambda v: v.to_integral_value(rounding="ROUND_DOWN")); one("FP", lambda v: v - v.to_integral_value(rounding="ROUND_DOWN"))
one("FLOOR", lambda v: v.to_integral_value(rounding=ROUND_FLOOR)); one("CEIL", lambda v: v.to_integral_value(rounding=ROUND_CEILING))
one("ABS", abs); one("NEGR", lambda v: -v); one("INV", lambda v: rdiv(Decimal(1), v)); one("SQ", lambda v: CTX.multiply(v, v))
@cmd("\\v/")
def _(m):
    v = m.real()
    if v < 0: raise RPLError("the model has no square root of a negative number")
    m.push(R(v.sqrt(CTX)))
@cmd("NEG")
def _(m):
    o = m.pop(R, Grob)
    if isinstance(o, R): m.push(R(-o.v)); return
    g = o.copy(); g.dots = bytearray(1 - b for b in g.dots); g.texts = [(x, y, t, not i) for x, y, t, i in g.texts]; m.push(g)
@cmd("MOD")
def _(m): b, a = m.real(), m.real(); m.push(R(a - b * (a / b).to_integral_value(rounding=ROUND_FLOOR) if b else a))
@cmd("MIN")
def _(m): m.push(R(min(m.real(), m.real())))
@cmd("MAX")
def _(m): m.push(R(max(m.real(), m.real())))
@cmd("RND")
def _(m):
    d, v = m.int(), m.real()
    if d >= 0: m.push(R(v.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP) if d < 12 else v))
    else: m.push(R(Context(prec=-d, rounding=ROUND_HALF_UP).plus(v)))
@cmd("R\\->I")
def _(m):
    if -3 in m.flags: raise RPLError("R->I with flag -3 set")
    v = m.real()
    if v != int(v): raise RPLError("R->I of a number that is not whole")
    m.push(Z(v))
@cmd("I\\->R")
def _(m): m.push(R(m.pop(Z).v))
@cmd("\\->NUM")
def _(m): m.push(R(m.pop(R, Z).v))
@cmd("R\\->B")
def _(m):
    v = m.real()
    if v < 0 or v != int(v): m.warn.append((m.line, f"R->B of {v}"))
    m.push(B(max(0, int(v.to_integral_value()))))
@cmd("B\\->R")
def _(m): m.push(R(m.pop(B).v))
@cmd("\\->STR")
def _(m):
    o = m.pop()
    if isinstance(o, str): m.push(o)
    elif isinstance(o, Z): m.push(str(o.v))
    elif isinstance(o, R):
        if m.fmt == "STD": m.push(std(o.v))
        elif m.fmt[0] == "FIX":
            d = m.fmt[1]; t = f"{o.v.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP):f}"
            m.push(t + ("." if d == 0 else ""))
        else: raise RPLError("the model writes numbers in STD and FIX only")
    else: raise RPLError("the model does not turn this into text")
# stack
@cmd("DUP")
def _(m): m.push(m.stack[-1]) if m.stack else m.pop()
@cmd("DROP")
def _(m): m.pop()
@cmd("SWAP")
def _(m): b, a = m.pop(), m.pop(); m.stack += [b, a]
@cmd("OVER")
def _(m):
    if len(m.stack) < 2: raise RPLError("Too Few Arguments")
    m.push(m.stack[-2])
@cmd("ROT")
def _(m): c, b, a = m.pop(), m.pop(), m.pop(); m.stack += [b, c, a]
@cmd("DEPTH")
def _(m): m.push(R(len(m.stack)))
@cmd("DROPN")
def _(m):
    n = m.int()
    if n > len(m.stack): raise RPLError("Too Few Arguments")
    if n > 0: del m.stack[-n:]
@cmd("EVAL")
def _(m): m.ev(m.pop(Prog))
@cmd("STO")
def _(m):
    n = m.pop(Name, Grob if False else Name); o = m.pop(); m.look(n.n)[n.n] = o
@cmd("TYPE")
def _(m): m.push(R(typ(m.pop())))
# lists and text
@cmd("\\->LIST")
def _(m):
    n = m.int()
    if n > len(m.stack) or n < 0: raise RPLError("Too Few Arguments")
    l = m.stack[len(m.stack) - n:]; del m.stack[len(m.stack) - n:]; m.push(l)
@cmd("OBJ\\->")
def _(m): l = m.pop(list); m.stack += l; m.push(R(len(l)))
@cmd("GET")
def _(m):
    k, l = m.int(), m.pop(list)
    if not 1 <= k <= len(l): raise RPLError("Bad Argument Value: GET")
    m.push(l[k - 1])
@cmd("SIZE")
def _(m):
    o = m.pop(list, str, Grob)
    if isinstance(o, Grob): m.stack += [B(o.w), B(o.h)]
    else: m.push(R(len(o)))
@cmd("POS")
def _(m):
    k, l = m.pop(), m.pop(list, str)
    if isinstance(l, str): m.push(R(l.find(k) + 1))
    else: m.push(R(next((i for i, q in enumerate(l, 1) if same(q, k)), 0)))
@cmd("SUB")
def _(m):
    if isinstance(m.stack[-1], list):
        b, a, g = m.pop(list), m.pop(list), m.pop(Grob); x0, y0, x1, y1 = a[0].v, a[1].v, min(b[0].v, g.w - 1), min(b[1].v, g.h - 1)
        n = Grob(x1 - x0 + 1, y1 - y0 + 1)
        for y in range(n.h): n.dots[y * n.w:(y + 1) * n.w] = g.dots[(y0 + y) * g.w + x0:(y0 + y) * g.w + x1 + 1]
        m.push(n); return
    b, a, o = m.int(), m.int(), m.pop(list, str); a = max(a, 1); m.push(o[a - 1:b] if b >= a else o[:0])
@cmd("SORT")
def _(m): m.push(sorted(m.pop(list), key=lambda q: q.v))
@cmd("\\GSLIST")
def _(m):
    t = Decimal(0)
    for q in m.pop(list):
        if not isinstance(q, R): raise RPLError("Bad Argument Type")
        t = CTX.add(t, q.v)
    m.push(R(t))
@cmd("\\->TAG")
def _(m): t, o = m.pop(str), m.pop(); m.push(Tag(t, o))
# settings
@cmd("SF")
def _(m): m.flags.add(m.int())
@cmd("CF")
def _(m): m.flags.discard(m.int())
@cmd("RCLF")
def _(m): m.push(["flags", frozenset(m.flags), m.fmt])
@cmd("STOF")
def _(m): l = m.pop(list); m.flags = set(l[1]); m.fmt = l[2]
@cmd("STD")
def _(m): m.fmt = "STD"
@cmd("FIX")
def _(m): m.fmt = ("FIX", m.int())
@cmd("SCI")
def _(m): m.fmt = ("SCI", m.int())
# pictures
class PictName: pass
PICT = PictName()
@cmd("PICT")
def _(m): m.push(PICT)
@cmd("LCD\\->")
def _(m): m.push(Grob(131, m.H))
@cmd("BLANK")
def _(m):
    h, w = m.pop(B).v, m.pop(B).v; m.push(Grob(w, h))
@cmd("\\->GROB")
def _(m):
    if m.int() != 1: raise RPLError("only the small font is in the model")
    m.push(text_grob(m.pop(str)))
def place(m, how):
    g, xy, t = m.pop(Grob), m.pop(list), m.pop(Grob, PictName)
    x, y = xy[0].v, xy[1].v; d = m.pict if t is PICT else t.copy()
    if x >= d.w or y >= d.h: raise RPLError(f"Bad Argument Value: position {x} {y} is outside the picture")
    if x + g.w > d.w and g.texts: m.warn.append((m.line, f"text cut at the right: {g.texts}"))
    if y + g.h > d.h: m.warn.append((m.line, "a picture is cut at the bottom"))
    for j in range(min(g.h, d.h - y)):
        for i in range(min(g.w, d.w - x)):
            k = (y + j) * d.w + x + i; b = g.dots[j * g.w + i]; d.dots[k] = b if how == "REPL" else d.dots[k] | b
    if how == "REPL":                     # text under the new piece is gone; text half under it is an overlap
        keep = []
        for tx, ty, s, inv in d.texts:
            a, b_, c, e = tx, ty, tx + 4 * len(s) - 1, ty + 5
            if a < x + g.w and c > x and b_ < y + g.h and e > y:
                if a >= x and c < x + g.w: continue
                m.warn.append((m.line, f"{s!r} is partly covered"))
            keep.append((tx, ty, s, inv))
        d.texts = keep
    d.texts += [(x + a, y + b_, s, inv) for a, b_, s, inv in g.texts]
    if t is not PICT: m.push(d)
@cmd("REPL")
def _(m): place(m, "REPL")
@cmd("GOR")
def _(m): place(m, "GOR")
_sto = CMDS["STO"]
@cmd("STO")
def _(m):
    if m.stack and m.stack[-1] is PICT: m.stack.pop(); m.pict = m.pop(Grob).copy()
    else: _sto(m)
@cmd("PVIEW")
def _(m): m.pop(list)
# talking with the person
@cmd("WAIT")
def _(m):
    m.pop(R); m.log.append(("screen", m.pict.copy()))
    k = m.act("key"); m.push(R(Decimal(10 + k) + Decimal("0.1")))
@cmd("CHOOSE")
def _(m):
    m.pop(R); it, title = m.pop(list), m.pop(str); m.log.append(("choose", title, [q[0] for q in it])); c = m.act("choose")
    if c is None: m.push(R(0)); return
    m.push(next(q[1] for q in it if q[0] == c)); m.push(R(1))
@cmd("INFORM")
def _(m):
    init, res, col, flds, title = m.pop(list), m.pop(list), m.pop(R), m.pop(list), m.pop(str)
    if -105 not in m.flags: raise RPLError("a form opened in exact mode: what is typed would be an exact number")
    if len(init) not in (0, len(flds)): raise RPLError("Bad Argument Value: INFORM")
    m.log.append(("inform", title, [tuple(f[:2]) for f in flds], list(init))); a = m.act("inform")
    if a is None: m.push(R(0)); return
    m.push([i if q is Ellipsis else NOVAL if q is None else q if isinstance(q, (list, R)) else R(str(q)) for q, i in zip(a, init)]); m.push(R(1))
@cmd("NOVAL")
def _(m): m.push(NOVAL)
@cmd("MSGBOX")
def _(m): m.log.append(("msgbox", m.pop(str)))
@cmd("CLLCD")
def _(m): m.log.append(("clear",))
@cmd("DISP")
def _(m): m.pop(R); m.log.append(("disp", m.pop(str)))
@cmd("ERRN")
def _(m): m.push(m.errn)
@cmd("DOERR")
def _(m): raise RPLError(m.pop(str))

# ---- reading and drawing the screens that were kept -----------------------------
def lines(g):
    """the text of a screen, row by row: [(y, x, text, white on black)]"""
    return sorted((y, x, t, i) for x, y, t, i in g.texts)
def sheet(screens, path, cols=4, z=3, gap=10):
    from PIL import Image
    w, h = max(g.w for g in screens), max(g.h for g in screens); rows = -(-len(screens) // cols)
    im = Image.new("RGB", (cols * (w * z + gap) + gap, rows * (h * z + gap) + gap), (90, 96, 104))
    for n, g in enumerate(screens):
        a = Image.new("RGB", (g.w, g.h)); a.putdata([(24, 28, 24) if b else (206, 217, 196) for b in g.dots])
        im.paste(a.resize((g.w * z, g.h * z), 0), (gap + (n % cols) * (w * z + gap), gap + (n // cols) * (h * z + gap)))
    im.save(path)

# known to exist on the calculator, but outside this model: only an error if reached
def _outside(m): raise Abort("a command that the model does not have was reached")
for _n in ("RCL\\GS", "\\->COL"): CMDS[_n] = _outside
