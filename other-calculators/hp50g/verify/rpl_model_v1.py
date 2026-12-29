"""A small model of HP 50g User RPL, enough to run our 50g programs on a PC.

It reads the program's own text and runs it. It is NOT an emulator: no HP ROM
or HP code is in it, and it was written from HP's Advanced User's Reference and
our RPL Lessons Learned. It stops with an error at any command or any kind of
argument that it does not know, so a pass never rests on a guess made silently.

What it models: 12-digit decimal reals; exact whole numbers and fractions made
by dividing them; flags; local variables, found by name from the newest
environment outward as on the calculator; IFERR; the picture (131 x 80 or
131 x 64) with text, boxes and lines. Keys, menus and forms are answered by a
script that the test gives. What it cannot show: speed, memory, the look of
HP's own font, menus and forms, and anything HP's manual leaves out.

Python 3 with mpmath; Pillow only when pictures are wanted.
"""
import re
from decimal import Decimal, Context, ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_FLOOR, ROUND_CEILING, ROUND_DOWN
from fractions import Fraction
from math import gcd
import mpmath

C12 = Context(prec=12, rounding=ROUND_HALF_EVEN, Emin=-499, Emax=499)
TRI = {r'\->': '→', r'\<<': '«', r'\>>': '»', r'\v/': '√', r'\<=': '≤', r'\>=': '≥', r'\=/': '≠', r'\GS': 'Σ'}


class RPLError(Exception):
    def __init__(s, msg, num=0): s.msg, s.num = msg, num; super().__init__(msg)


class ModelGap(Exception):
    "the model does not know this: a fault of the model or a doubt about the program"


class B(int): "a binary integer, # 12d"


class Alg:
    "an exact fraction, shown as 'a/b'"
    def __init__(s, f): s.f = f
    def __eq__(s, o): return isinstance(o, Alg) and s.f == o.f
    def __hash__(s): return hash(s.f)
    def __repr__(s): return f"'{s.f.numerator}/{s.f.denominator}'"


class Sym(str): "a quoted name"


class Tag:
    def __init__(s, t, o): s.t, s.o = t, o
    def __repr__(s): return f':{s.t}:{show(s.o)}'


class NovalT:
    def __repr__(s): return 'NOVAL'
NOVAL = NovalT()


class Prog:
    def __init__(s, body): s.body = body


class Flags(tuple): "what RCLF gives"


class Grob:
    "w by h dots; items keep what was drawn, so tests can read the screen"
    def __init__(s, w, h, items=None, neg=False, bits=None): s.w, s.h, s.items, s.neg, s.bits = w, h, items or [], neg, bits
    def copy(s): return Grob(s.w, s.h, list(s.items), s.neg, s.bits)


def isz(x): return type(x) is int
def isr(x): return isinstance(x, Decimal)
def num(x): return isz(x) or isr(x)
def real(x): return C12.create_decimal(x) if isz(x) else x
def dec(x): return C12.create_decimal(repr(x) if isinstance(x, float) else mpmath.nstr(x, 30) if isinstance(x, mpmath.mpf) else x)


def std(x):
    "a real in STD format, as the calculator writes it"
    if x == 0: return '0.'
    x = x.normalize(C12); sg, dg, ex = x.as_tuple(); d = ''.join(map(str, dg)); e10 = len(d) + ex - 1
    s = '-' if sg else ''
    if ex >= 0 and e10 < 12: return s + d + '0' * ex + '.'
    if ex < 0 and e10 >= 0: return s + d[:e10 + 1] + '.' + d[e10 + 1:]
    if ex < 0 and -ex <= 12: return s + '.' + '0' * (-e10 - 1) + d
    return s + d[0] + '.' + d[1:] + f'E{e10}'


def show(x, fmt=('STD', 0)):
    if isinstance(x, str) and not isinstance(x, Sym): return x
    if isz(x): return str(x)
    if isr(x):
        k, n = fmt
        if k == 'STD': return std(x)
        if k == 'FIX':
            if abs(x) >= Decimal(10) ** 12: raise ModelGap('FIX of a number this large')
            q = x.quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP) if n else x.quantize(Decimal(1), rounding=ROUND_HALF_UP)
            t = f'{q:f}'
            if x != 0 and q == 0: raise ModelGap('FIX of a number that rounds to 0')
            if n == 0: t += '.'
            return t
        if k == 'SCI':
            m, e = f'{x:.{n}E}'.split('E'); return f'{m}E{int(e)}'
    if isinstance(x, (Alg, Tag, NovalT)): return repr(x)
    if isinstance(x, list): return '{ ' + ' '.join(('"%s"' % i if type(i) is str else show(i)) for i in x) + ' }'
    raise ModelGap(f'→STR of {type(x)}')


# ------------------------------------------------------------------- reading the text
TOK = re.compile(r'"[^"]*"|\{|\}|«|»|#\s*[0-9A-Fa-f]+[dh]|GROB\s+\d+\s+\d+\s+[0-9A-Fa-f]+|\'[^\' ]+\'|[^\s{}«»"]+')


def tokens(text):
    out, i = [], 0
    if text.startswith('%%HP'): text = text.split('\n', 1)[1]
    clean, ins = [], False          # take out @ comments, but not inside "text"
    for line in text.split('\n'):
        o = ''
        for ch in line:
            if ch == '"': ins = not ins
            if ch == '@' and not ins: break
            o += ch
        clean.append(o)
        assert not ins, 'a text runs over the end of its line: ' + line
    text = '\n'.join(clean)
    for a, b in TRI.items(): text = text.replace(a, b)
    return TOK.findall(text)


NUM = re.compile(r'^[+-]?(\d+\.?\d*|\.\d+)(E[+-]?\d+)?$')
STRUCT = {'IF', 'THEN', 'ELSE', 'END', 'CASE', 'IFERR', 'WHILE', 'REPEAT', 'FOR', 'NEXT', 'STEP', 'DO', 'UNTIL', 'START'}


class Parser:
    def __init__(s, text): s.t = tokens(text); s.i = 0; s.scope = []; s.cmds = set(); s.zints = []
    def parse(s):
        s.want('«'); p = s.prog(); assert s.i == len(s.t), 'text left over: ' + str(s.t[s.i:s.i + 5]); return p
    def peek(s): return s.t[s.i] if s.i < len(s.t) else None
    def next(s): s.i += 1; return s.t[s.i - 1]
    def want(s, w):
        g = s.next()
        if g != w: raise SyntaxError(f'wanted {w}, found {g} at token {s.i}: ' + ' '.join(s.t[max(0, s.i - 12):s.i + 3]))
    def prog(s): b = s.seq({'»'}); s.want('»'); return Prog(b)
    def visible(s, n): return any(n in f for f in s.scope)
    def seq(s, stop):
        out = []
        while s.peek() not in stop:
            if s.peek() is None: raise SyntaxError('the text ended early')
            out.append(s.item())
        return out
    def lit(s, k):
        if k[0] == '"': return ('lit', k[1:-1])
        if k[0] == '#': return ('lit', B(int(k[1:-1].strip(), 10 if k[-1] == 'd' else 16)))
        if k.startswith('GROB '):
            _, w, h, bits = k.split(); w, h = int(w), int(h)
            assert len(bits) == h * 2 * ((w + 7) // 8), 'GROB text of the wrong length'
            return ('lit', Grob(w, h, bits=bits))
        if NUM.match(k):
            if '.' in k or 'E' in k: return ('lit', C12.create_decimal(k))
            s.zints.append(k); return ('zlit', int(k))
        return None
    def item(s):
        k = s.next(); L = s.lit(k)
        if L: return L
        if k == '«': return ('lit', s.prog())
        if k == '{':
            v = []
            while s.peek() != '}':
                e = s.item()
                if e[0] == 'cmd' and e[1] == 'NOVAL': v.append(NOVAL); continue
                if e[0] not in ('lit', 'zlit'): raise SyntaxError(f'a name inside a list stays a name: {e}')
                v.append(e[1])
            s.next(); return ('lit', v)
        if k[0] == "'":
            n = k[1:-1]
            if not s.visible(n): raise SyntaxError(f"'{n}' is not a local variable here")
            return ('lit', Sym(n))
        if k == '→':
            names = []
            while s.peek() != '«': names.append(s.next())
            assert names and all(re.match(r'^[A-Za-z][A-Za-z0-9]*$', n) for n in names), names
            assert len(set(names)) == len(names), 'the same local name twice'
            for n in names:
                if n in CMDS or n in STRUCT: raise SyntaxError('local name is a command: ' + n)
            s.next(); s.scope.append(set(names)); p = s.prog(); s.scope.pop(); return ('loc', names, p.body)
        if k == 'IF':
            c = s.seq({'THEN'}); s.next(); a = s.seq({'ELSE', 'END'}); b = []
            if s.next() == 'ELSE': b = s.seq({'END'}); s.next()
            return ('if', c, a, b)
        if k == 'IFERR':
            c = s.seq({'THEN'}); s.next(); a = s.seq({'ELSE', 'END'}); b = []
            if s.next() == 'ELSE': b = s.seq({'END'}); s.next()
            return ('iferr', c, a, b)
        if k == 'WHILE':
            c = s.seq({'REPEAT'}); s.next(); a = s.seq({'END'}); s.next(); return ('while', c, a)
        if k == 'CASE':
            cl = []
            while True:
                c = s.seq({'THEN', 'END'})
                if s.next() == 'END': return ('case', cl, c)
                a = s.seq({'END'}); s.next(); cl.append((c, a))
        if k == 'FOR':
            n = s.next(); s.scope.append({n}); b = s.seq({'NEXT', 'STEP'}); e = s.next(); s.scope.pop(); return ('for', n, b, e)
        if k in STRUCT: raise SyntaxError(f'{k} out of place: ' + ' '.join(s.t[max(0, s.i - 12):s.i + 3]))
        if s.visible(k): return ('name', k)
        if k in CMDS: s.cmds.add(k); return ('cmd', k)
        raise SyntaxError(f'unknown word {k}: ' + ' '.join(s.t[max(0, s.i - 8):s.i + 3]))


# ------------------------------------------------------------------- running it
class Calc:
    def __init__(s, script, height=80, flags=None, fmt=('STD', 0)):
        s.st = []; s.env = []; s.script = script; s.H = height; s.log = []; s.err = 0
        s.flags = {-105: 0, -3: 0, -17: 0, -51: 0, -40: 1, -120: 0, -102: 0, -103: 0, -95: 0}; s.flags.update(flags or {})
        s.fmt = fmt; s.pict = Grob(131, height); s.n = 0; s.screens = []
        s.sigma = None; s.maxst = 0
    def exact(s): return not s.flags[-105]
    def ev(s):
        if not s.script: raise ModelGap('the script of keys ran out')
        return s.script.pop(0) if isinstance(s.script, list) else s.script(s)
    def pop(s):
        if not s.st: raise RPLError('Too Few Arguments', 0x201)
        return s.st.pop()
    def push(s, x):
        if isinstance(x, bool): x = Decimal(int(x))
        if isinstance(x, float): raise ModelGap('a float')
        s.st.append(x)
    def look(s, n):
        for f in reversed(s.env):
            if n in f: return f
        raise RPLError('Undefined Local Name', 3)
    def truth(s):
        x = s.pop()
        if not num(x): raise RPLError('Bad Argument Type', 0x202)
        return x != 0
    def run(s, body):
        for it in body: s.one(it)
    def one(s, it):
        k = it[0]; s.n += 1
        if k == 'lit':
            v = it[1]; s.push(list(v) if isinstance(v, list) else v)
        elif k == 'zlit': s.push(it[1] if s.exact() else C12.create_decimal(it[1]))
        elif k == 'name': s.push(s.look(it[1])[it[1]])
        elif k == 'cmd':
            snap = list(s.st)
            try: CMDS[it[1]](s)
            except RPLError: s.st = snap; raise
            except ModelGap: raise
            except (TypeError, ValueError, ArithmeticError, IndexError, AttributeError, AssertionError) as e:
                raise ModelGap(f'{it[1]} with {snap[-4:]}: {e!r}')
        elif k == 'loc':
            v = [s.pop() for _ in it[1]][::-1]; s.env.append(dict(zip(it[1], v))); d = len(s.env)
            try: s.run(it[2])
            finally: del s.env[d - 1:]
        elif k == 'if':
            s.run(it[1]); s.run(it[2] if s.truth() else it[3])
        elif k == 'case':
            for c, a in it[1]:
                s.run(c)
                if s.truth(): s.run(a); return
            s.run(it[2])
        elif k == 'while':
            while True:
                s.run(it[1])
                if not s.truth(): break
                s.run(it[2])
        elif k == 'iferr':
            d = len(s.env)
            try: s.run(it[1])
            except RPLError as e:
                del s.env[d:]; s.err = e.num; s.errm = e.msg; s.run(it[2])
            else: s.run(it[3])
        elif k == 'for':
            b = s.pop(); a = s.pop(); assert isr(a) and isr(b), 'FOR limits'
            s.env.append({it[1]: a}); d = len(s.env)
            try:
                while True:
                    s.run(it[2]); st = s.pop() if it[3] == 'STEP' else Decimal(1)
                    a = C12.add(s.env[d - 1][it[1]], st); s.env[d - 1][it[1]] = a
                    if (st > 0 and a > b) or (st < 0 and a < b): break
            finally: del s.env[d - 1:]
        else: raise ModelGap(k)


CMDS = {}
def cmd(name):
    def f(g): CMDS[name] = g; return g
    return f


def arith(name, op, zop=None):
    def g(s):
        b = s.pop(); a = s.pop()
        if name == '+':
            if isinstance(a, list) and isinstance(b, list): return s.push(a + b)
            if isinstance(a, list): return s.push(a + [b])
            if isinstance(b, list): return s.push([a] + b)
            if type(a) is str and type(b) is str: return s.push(a + b)
        if isinstance(a, list) or isinstance(b, list):
            n = len(a) if isinstance(a, list) else len(b); A = a if isinstance(a, list) else [a] * n; Bb = b if isinstance(b, list) else [b] * n
            if len(A) != len(Bb): raise RPLError('Invalid Dimension', 0x501)
            r = []
            for x, y in zip(A, Bb): s.st += [x, y]; g(s); r.append(s.pop())
            return s.push(r)
        if isinstance(a, B) or isinstance(b, B): raise ModelGap(name + ' on binary integers')
        if not (num(a) and num(b)):
            if isinstance(a, (Alg, Sym)) or isinstance(b, (Alg, Sym)): raise ModelGap(f'{name} on an algebraic: the 50g may leave it unsimplified')
            raise RPLError('Bad Argument Type', 0x202)
        if isz(a) and isz(b) and s.exact(): return s.push(zop(a, b))
        a, b = real(a), real(b)
        if name in '/' and b == 0: raise RPLError('Infinite Result', 0x305) if a else RPLError('Undefined Result', 0x304)
        s.push(op(a, b))
    CMDS[name] = g


def zdiv(a, b):
    if b == 0: raise RPLError('Infinite Result', 0x305)
    f = Fraction(a, b); return f.numerator if f.denominator == 1 else Alg(f)


def rpow(a, b): return dec(mpmath.mpf(str(a)) ** mpmath.mpf(str(b)))
def rmod(a, b):
    if b == 0: return a
    r = Fraction(a) % Fraction(b); return C12.divide(Decimal(r.numerator), Decimal(r.denominator))
arith('+', C12.add, lambda a, b: a + b); arith('-', C12.subtract, lambda a, b: a - b); arith('*', C12.multiply, lambda a, b: a * b)
arith('/', C12.divide, zdiv); arith('MOD', rmod, lambda a, b: a % b); arith('^', rpow, None)
arith('MAX', max, max); arith('MIN', min, min)


@cmd('ADD')
def _add(s):
    b = s.st[-1]; a = s.st[-2]
    if type(a) is list or type(b) is list:
        s.st[-2:] = []; n = len(a) if type(a) is list else len(b)
        r = [C12.add(real(x), real(y)) for x, y in zip(a if type(a) is list else [a] * n, b if type(b) is list else [b] * n)]
        s.push(r)
    else: CMDS['+'](s)


def fn1(name, f, zf=None):
    def g(s):
        x = s.pop()
        if isinstance(x, list): return s.push([(s.st.append(i), g(s), s.pop())[2] for i in x])
        if isz(x) and zf and s.exact(): return s.push(zf(x))
        if isz(x) and not zf: raise ModelGap(f'{name} of an exact whole number')
        if not num(x): raise RPLError('Bad Argument Type', 0x202)
        s.push(f(real(x)))
    CMDS[name] = g


def ip(x): return x.to_integral_value(rounding=ROUND_DOWN)
mp = lambda f: (lambda x: dec(f(mpmath.mpf(str(x)))))
fn1('ABS', abs, abs); fn1('NEG', lambda x: -x if x else x, lambda x: -x); fn1('SQ', lambda x: C12.multiply(x, x), lambda x: x * x)
fn1('IP', ip); fn1('FP', lambda x: x - ip(x)); fn1('INV', lambda x: C12.divide(Decimal(1), x))
fn1('FLOOR', lambda x: x.to_integral_value(rounding=ROUND_FLOOR)); fn1('CEIL', lambda x: x.to_integral_value(rounding=ROUND_CEILING))
fn1('EXP', mp(mpmath.exp)); fn1('COS', mp(mpmath.cos)); fn1('ATAN', mp(mpmath.atan)); fn1('!', mp(lambda x: mpmath.gamma(x + 1)))


@cmd('√')
def _sqrt(s):
    x = s.pop()
    if not isr(x): raise ModelGap('√ of something other than a real')
    if x < 0: raise ModelGap('√ of a number below 0')
    s.push(C12.sqrt(x))


@cmd('RND')
def _rnd(s):
    n = s.pop(); x = s.pop(); assert isr(n)
    if isinstance(x, list): return s.push([(s.st.extend([i, n]), _rnd(s), s.pop())[2] for i in x])
    if not isr(x): raise ModelGap('RND of a non-real')
    n = int(n)
    if n >= 0:
        q = Decimal(1).scaleb(-n); big = Context(prec=600, Emin=-999, Emax=999); s.push(C12.create_decimal(x.quantize(q, rounding=ROUND_HALF_UP, context=big)))
    else: s.push(C12.create_decimal(Context(prec=-n, rounding=ROUND_HALF_UP).create_decimal(x)))


def compare(name, f):
    def g(s):
        b = s.pop(); a = s.pop()
        if num(a) and num(b): return s.push(bool(f(a, b)))
        if name in ('==', '≠') and type(a) in (str, list) and type(b) in (str, list): return s.push(bool(f(a, b)))
        raise ModelGap(f'{name} of {a!r} and {b!r}')
    CMDS[name] = g
compare('==', lambda a, b: a == b); compare('≠', lambda a, b: a != b); compare('<', lambda a, b: a < b)
compare('>', lambda a, b: a > b); compare('≤', lambda a, b: a <= b); compare('≥', lambda a, b: a >= b)
CMDS['SAME'] = lambda s: s.push((lambda b, a: type(a) is type(b) and a == b)(s.pop(), s.pop()))
CMDS['AND'] = lambda s: s.push((lambda b, a: b != 0 and a != 0)(s.pop(), s.pop()))
CMDS['OR'] = lambda s: s.push((lambda b, a: b != 0 or a != 0)(s.pop(), s.pop()))
CMDS['NOT'] = lambda s: s.push(s.pop() == 0)


@cmd('R→I')
def _ri(s):
    x = s.pop()
    if s.flags[-3] or s.flags[-105]: raise ModelGap('R→I outside exact mode')
    if isz(x): return s.push(x)
    if not isr(x) or x != ip(x): raise RPLError('Bad Argument Value', 0x203)
    s.push(int(x))


@cmd('I→R')
def _ir(s):
    x = s.pop()
    if not num(x): raise ModelGap('I→R of ' + repr(x))
    s.push(real(x))


@cmd('GCD')
def _gcd(s):
    b = s.pop(); a = s.pop()
    if s.flags[-3] or s.flags[-105] or s.flags[-102]: raise ModelGap('GCD outside exact mode, or switched off')
    if not (isz(a) and isz(b) and a > 0 and b > 0): raise ModelGap(f'GCD of {a!r} and {b!r}')
    s.push(gcd(a, b))


@cmd('→NUM')
def _num(s): x = s.pop(); s.push(real(x) if num(x) else (_ for _ in ()).throw(ModelGap('→NUM')))


@cmd('UTPT')
def _utpt(s):
    x = s.pop(); v = s.pop(); assert isr(x) and isr(v)
    n = mpmath.mpf(int(v.to_integral_value(rounding=ROUND_HALF_UP))); x = mpmath.mpf(str(x))
    p = mpmath.betainc(n / 2, mpmath.mpf(1) / 2, 0, n / (n + x * x), regularized=True) / 2
    s.push(dec(p if x >= 0 else 1 - p))


# the stack
CMDS['DUP'] = lambda s: s.st.append(s.st[-1]) if s.st else s.pop()
CMDS['DROP'] = lambda s: s.pop()
CMDS['DROP2'] = lambda s: (s.pop(), s.pop())
def need(s, n):
    if len(s.st) < n: raise RPLError('Too Few Arguments', 0x201)
CMDS['SWAP'] = lambda s: (need(s, 2), s.st.insert(-1, s.st.pop()))
CMDS['OVER'] = lambda s: (need(s, 2), s.st.append(s.st[-2]))
CMDS['DUP2'] = lambda s: (need(s, 2), s.st.extend(s.st[-2:]))
CMDS['ROT'] = lambda s: (need(s, 3), s.st.append(s.st.pop(-3)))
CMDS['DEPTH'] = lambda s: s.push(Decimal(len(s.st)))
def _pick(s): n = int(s.pop()); need(s, n); s.st.append(s.st[-n])
CMDS['PICK'] = _pick
def _dropn(s):
    n = int(s.pop()); need(s, n)
    if n: del s.st[-n:]
CMDS['DROPN'] = _dropn


@cmd('EVAL')
def _eval(s):
    x = s.pop()
    if not isinstance(x, Prog): raise ModelGap('EVAL of something that is not a program')
    s.run(x.body)


@cmd('STO')
def _sto(s):
    n = s.pop(); v = s.pop()
    if isinstance(n, Pict): s.pict = v.copy(); return
    if not isinstance(n, Sym): raise RPLError('Bad Argument Type', 0x202)
    s.look(n)[str(n)] = v


# lists and text
@cmd('→LIST')
def _tolist(s):
    n = int(s.pop()); need(s, n); v = s.st[len(s.st) - n:]; del s.st[len(s.st) - n:]; s.push(v)


@cmd('OBJ→')
def _obj(s):
    x = s.pop()
    if type(x) is list: s.st += x; return s.push(Decimal(len(x)))
    raise ModelGap('OBJ→ of ' + repr(x))


@cmd('GET')
def _get(s):
    i = s.pop(); L = s.pop()
    if type(L) is not list: raise RPLError('Bad Argument Type', 0x202)
    if not isr(i) or i != ip(i) or not 1 <= i <= len(L): raise RPLError('Bad Argument Value', 0x203)
    s.push(L[int(i) - 1])


@cmd('SIZE')
def _size(s):
    x = s.pop()
    if isinstance(x, Grob): s.push(B(x.w)); s.push(B(x.h)); return
    if type(x) not in (str, list): raise ModelGap('SIZE of ' + repr(x))
    s.push(Decimal(len(x)))


@cmd('POS')
def _pos(s):
    b = s.pop(); a = s.pop()
    if type(a) is str: return s.push(Decimal(a.find(b) + 1))
    s.push(Decimal(next((i + 1 for i, x in enumerate(a) if type(x) is type(b) and x == b), 0)))


@cmd('SUB')
def _sub(s):
    b = s.pop(); a = s.pop(); x = s.pop()
    if isinstance(x, Grob):
        s.push(Grob(int(b[0]) - int(a[0]) + 1, int(b[1]) - int(a[1]) + 1, x.items, x.neg, x.bits)); return
    a, b = max(1, int(a)), min(len(x), int(b)); s.push(x[a - 1:b] if a <= b else x[:0])


@cmd('SORT')
def _sort(s): x = s.pop(); assert all(num(i) for i in x); s.push(sorted(x))
CMDS['ΣLIST'] = lambda s: s.push((lambda L: __import__('functools').reduce(C12.add, L))(s.pop()))
CMDS['→STR'] = lambda s: s.push(show(s.pop(), s.fmt))
CMDS['→TAG'] = lambda s: s.push((lambda t, o: Tag(t, o))(s.pop(), s.pop()))
CMDS['NOVAL'] = lambda s: s.push(NOVAL)


@cmd('TYPE')
def _type(s):
    x = s.pop()
    for t, c in ((28, isz), (0, isr), (2, lambda v: type(v) is str), (5, lambda v: type(v) is list), (8, lambda v: isinstance(v, Prog)), (9, lambda v: isinstance(v, Alg)), (10, lambda v: isinstance(v, B)), (11, lambda v: isinstance(v, Grob)), (12, lambda v: isinstance(v, Tag))):
        if c(x): return s.push(Decimal(t))
    raise ModelGap('TYPE of ' + repr(x))


# settings
def _sf(v):
    def g(s):
        f = s.pop(); assert isr(f); f = int(f)
        if f not in s.flags: raise ModelGap(f'flag {f}')
        s.flags[f] = v
    return g
CMDS['SF'] = _sf(1); CMDS['CF'] = _sf(0)
CMDS['RCLF'] = lambda s: s.push(Flags((tuple(sorted(s.flags.items())), s.fmt)))
def _stof(s): f = s.pop(); assert isinstance(f, Flags); s.flags = dict(f[0]); s.fmt = f[1]
CMDS['STOF'] = _stof
CMDS['RAD'] = lambda s: s.flags.__setitem__(-17, 1)
CMDS['STD'] = lambda s: setattr(s, 'fmt', ('STD', 0))
CMDS['FIX'] = lambda s: setattr(s, 'fmt', ('FIX', int(s.pop())))
CMDS['SCI'] = lambda s: setattr(s, 'fmt', ('SCI', int(s.pop())))
CMDS['ERRN'] = lambda s: s.push(B(s.err))
def _doerr(s): e = s.pop(); raise RPLError(getattr(s, 'errm', 'error'), int(e))
CMDS['DOERR'] = _doerr
def _rcls(s):
    if s.sigma is None: raise RPLError('Undefined Name', 0x204)
    raise ModelGap('RCLΣ with data')
CMDS['RCLΣ'] = _rcls
def _noway(n):
    def g(s): raise ModelGap(n)
    return g
CMDS['→COL'] = _noway('→COL')


# the picture
class Pict: pass
CMDS['PICT'] = lambda s: s.push(Pict())
CMDS['R→B'] = lambda s: s.push(B(int(s.pop().to_integral_value(rounding=ROUND_HALF_UP))))
CMDS['B→R'] = lambda s: s.push(C12.create_decimal(int(s.pop())))
CMDS['LCD→'] = lambda s: s.push(Grob(131, s.H))


@cmd('BLANK')
def _blank(s): h = s.pop(); w = s.pop(); assert isinstance(h, B) and isinstance(w, B) and h > 0 and w > 0; s.push(Grob(int(w), int(h)))


@cmd('→GROB')
def _togrob(s):
    n = s.pop(); x = s.pop(); assert n == 1
    if type(x) is not str: raise ModelGap('→GROB of ' + repr(x))
    if not x: raise ModelGap('→GROB of an empty text')
    h = 7 if s.H == 80 else 6; s.push(Grob(4 * len(x), h, [('t', 0, 0, x)]))


@cmd('NEG')
def _neg(s, old=CMDS['NEG']):
    if s.st and isinstance(s.st[-1], Grob): g = s.st.pop().copy(); g.neg = not g.neg; s.push(g)
    else: old(s)


def _repl(s):
    g = s.pop(); p = s.pop(); t = s.pop()
    d = s.pict if isinstance(t, Pict) else t.copy(); x, y = map(int, p)
    if x >= d.w or y >= d.h: raise RPLError('Bad Argument Value', 0x203)
    if x + g.w > d.w or y + g.h > d.h: raise ModelGap(f'drawn over the edge: {g.items} {x},{y} {g.w}x{g.h} on {d.w}x{d.h}')
    d.items.append(('g', x, y, g))
    if not isinstance(t, Pict): s.push(d)
CMDS['REPL'] = _repl; CMDS['GOR'] = _repl


@cmd('LINE')
def _line(s): b = s.pop(); a = s.pop(); s.pict.items.append(('l', *map(int, a), *map(int, b)))


def flat(g, x0=0, y0=0, neg=False):
    neg ^= g.neg
    for it in g.items:
        if it[0] == 't': yield (x0 + it[1], y0 + it[2], it[3], neg)
        elif it[0] == 'g': yield from flat(it[3], x0 + it[1], y0 + it[2], neg)


CMDS['PVIEW'] = lambda s: (s.pop(), s.screens.append(('page', s.pict.copy())))
CMDS['CLLCD'] = lambda s: None
CMDS['DISP'] = lambda s: (s.pop(), s.screens.append(('disp', s.pop())))
def _wait(s):
    assert s.pop() == 0; k = s.ev()
    if k == 'ON': raise RPLError('Interrupted', 0x13F)
    s.push(Decimal(k) if not isinstance(k, str) else dec(10 + 'F1 F2 F3 F4 F5 F6'.split().index(k) + 1 + Decimal('.1')))
CMDS['WAIT'] = _wait
CMDS['MSGBOX'] = lambda s: s.screens.append(('msg', s.pop()))


@cmd('CHOOSE')
def _choose(s):
    p = s.pop(); L = s.pop(); t = s.pop(); s.screens.append(('menu', (t, [i[0] for i in L]))); assert isr(p)
    k = s.ev()
    if k is None: return s.push(Decimal(0))
    v = [i[1] for i in L if i[0] == k]; assert len(v) == 1, (k, L); s.push(v[0]); s.push(Decimal(1))


@cmd('INFORM')
def _inform(s):
    ini = s.pop(); rst = s.pop(); f = s.pop(); fl = s.pop(); t = s.pop(); assert len(ini) == len(fl)
    if s.exact(): raise ModelGap('INFORM in exact mode')
    s.screens.append(('form', (t, [x[0] for x in fl], ini)))
    k = s.ev()
    if k is None: return s.push(Decimal(0))
    out = []
    for a, d, fd in zip(k, ini, fl):
        a = d if a == 'keep' else a
        out.append(a)
        ty = {Decimal: 0, list: 5}.get(type(a))
        if a is not NOVAL and ty not in fd[2:]: raise ModelGap(f'the form would refuse {a!r}')
    s.push(out); s.push(Decimal(1))


def compile_rpl(text): p = Parser(text); return p.parse(), p


def run(prog, script, stack=(), **kw):
    c = Calc(script, **kw); c.st = list(stack)
    c.run(prog.body); return c


def lines(g):
    "the texts of a page from top to bottom: [(x, y, text, white-on-black)]"
    return sorted(flat(g), key=lambda i: (i[1], i[0]))


def picture(g, scale=4):
    from PIL import Image, ImageChops, ImageDraw, ImageFont
    f = ImageFont.truetype('DejaVuSansMono.ttf', int(6.4 * scale))
    def draw(g):
        im = Image.new('L', (g.w * scale, g.h * scale), 255); d = ImageDraw.Draw(im)
        for it in g.items:
            if it[0] == 't':
                for i, ch in enumerate(it[3]): d.text(((it[1] + 4 * i) * scale, it[2] * scale - scale // 3), ch, font=f, fill=0)
            elif it[0] == 'g': im.paste(draw(it[3]), (it[1] * scale, it[2] * scale))
            elif it[0] == 'l': d.line([(it[1] * scale, it[2] * scale), (it[3] * scale, it[4] * scale)], fill=0, width=scale)
        if g.neg: im = ImageChops.invert(im)
        return im
    return draw(g).convert('RGB')
