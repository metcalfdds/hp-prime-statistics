"""kit_cipher.py -- what the tests of CipherLab 2 to 5 share: a stand-in for the few CAS commands these programs send, and one for hpprime, so that the MicroPython text inside a program runs here in Python. The calculator's own CAS and MicroPython are not tested by this; the Virtual Calculator check does that."""
import types
from kit_number import *
class Vec(list):
    def __mul__(s, o): return sum(a * b for a, b in zip(s, o))
def isprime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
MADE = set()     # the primes that made the keys, so that ifactors need not search for them
def nextprime(n):
    n += 1
    while not isprime(n): n += 1
    MADE.add(n); return n
def digits(n, b):
    o = Vec()
    while n: o.append(n % b); n //= b
    return o or Vec([0])
def egcd(a, b):
    x, y, u, v = 1, 0, 0, 1; A, B = a, b
    while b: q = a // b; a, b, x, u, y, v = b, a - q * b, u, x - q * u, v, y - q * v
    return Vec([x, y, a])
def rem(a, b): return a - b * (abs(a) // abs(b) * (1 if (a < 0) == (b < 0) else -1))     # the sign of a, the harder case
def rho(n):
    if n % 2 == 0: return 2
    c = 1
    while 1:
        x = y = 2; d = 1
        while d == 1: x = (x * x + c) % n; y = (y * y + c) % n; y = (y * y + c) % n; d = math.gcd(abs(x - y), n)
        if d != n: return d
        c += 1
FAC = {}
def ifac(n):
    if n in FAC: return FAC[n]
    f = {}; n0 = n
    def go(m):
        if m == 1: return
        if isprime(m): f[m] = f.get(m, 0) + 1; return
        d = rho(m); go(d); go(m // d)
    for p in [p for p in MADE if n % p == 0]:
        while n % p == 0: go(p); n //= p
    go(n); n = n0; FAC[n] = Vec(x for p in sorted(f) for x in (p, f[p])); return FAC[n]
def horner(l, x):
    v = 0
    for a in l: v = v * x + a
    return v
class CAS:
    def __init__(s, up=True): s.v = {}; s.up = up; s.log = []; s.fail = None
    def __call__(s, cmd):
        s.log.append(cmd)
        if not s.up or (s.fail and s.fail(cmd)): return 'ERR'
        m = re.fullmatch(r'purge\((\w+)\)', cmd)
        if m: s.v.pop(m[1], None); return '1'
        m = re.fullmatch(r'\((\w+):=(.*)\)\*0', cmd); name, body = (m[1], m[2]) if m else (None, cmd)
        env = dict(s.v, powmod=pow, gcd=math.gcd, iegcd=egcd, irem=rem, iquo=lambda a, b: a // b, nextprime=nextprime, horner=horner, size=len, ifactors=ifac, revlist=lambda l: Vec(l[::-1]), convert=lambda n, k, b: digits(n, b), base=0, sign=lambda a: (a > 0) - (a < 0), min=min, max=max, string=0)
        body = re.sub(r'\[([^\[\]]*)\]', r'Vec([\1])', body.replace('^', '**'))
        x = eval(body, {'__builtins__': {}, 'Vec': Vec}, env)
        if name: s.v[name] = x; return '0'
        return '[' + ','.join(map(str, x)) + ']' if isinstance(x, list) else str(x)
def python_block(path, name):
    return compile(re.search(r'(?ms)^#PYTHON %s\n(.*?)^#END' % name, open(path, encoding='utf-8').read())[1], name, 'exec')
def hook(L, C, name, path, extra=None, less=0.0):
    """the CAS and PYTHON of one program replaced. C is its prefix (C2); extra(text) answers the ppl() calls that are neither a text, TICKS nor a routine of the program. less: how far below itself a whole number arrives in MicroPython. In the answer, step is how many ms each look at the clock takes, and sha = True lends the program Python's own SHA-256 as uhashlib"""
    cas = CAS(); L.wrap(C + 'Cas', lambda f, s: cas(s)); code = python_block(path, name); st = NS(cas=cas, py=True, runs=0, calls=[], step=40, sha=False); b0 = L.p.builtin0
    def ppl(t):
        m = re.fullmatch(r'ASC\((\w+)\)', t)
        if m: l = [ord(c) - less for c in L.p.G[m[1].upper()]]; return l if len(l) != 1 else [l]
        if t == 'TICKS': L.p.ticks += st.step; return L.p.ticks
        if t == 'RANDOM': return random.random()
        m = re.fullmatch(r'(\w+)\((.*)\)', t, re.S)
        if m and ('f_' + m[1].upper()) in L.p.ns:
            a = list(eval('(' + m[2].replace('{', '[').replace('}', ']') + ',)', {'__builtins__': {}})); st.calls.append((m[1], a)); return L.f(m[1], *a)
        if extra: return extra(t)
        if t.upper() in L.p.G: x = L.p.G[t.upper()]; return x - less if isinstance(x, (int, float)) else x
        raise KeyError(t)
    def python(*a):
        if not st.py: raise PPLError('no answer')
        st.runs += 1; hp = types.ModuleType('hpprime'); hp.eval = ppl; hp.keyboard = lambda: 0; sys.modules['hpprime'] = hp; sys.modules['uhashlib'] = __import__('hashlib') if st.sha else None
        try: exec(code, {'__name__': 'zk'})
        finally: sys.modules.pop('hpprime'); sys.modules.pop('uhashlib')
        return 0
    L.p.b_PYTHON = python; L.p.builtin0 = lambda n: name if n == name.upper() else b0(n); st.code = code; return st
