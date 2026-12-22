"""kit_python.py -- runs a program's own #PYTHON block, with the calculator's two modules replaced: hpprime (eval reads and writes the
PPL variables given in V) and urandom.  This urandom starts with the same numbers at every run, as the calculator's does each time it is
switched on (Virtual Calculator, 22 Dec 2026); only seed() changes them.  The arithmetic is the PC's, not the calculator's MicroPython."""
import glob, os, random, re, sys, types
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
def newest(name): return max(glob.glob(os.path.join(REPO, 'programs', name + '_beta_ver*.txt')))
def block(path, name=r'\w+'): return re.search(r'(?ms)^#PYTHON %s[^\n]*\n(.*?)^#END' % name, open(path, encoding='utf-8').read().replace('\r\n', '\n'))[1]
def functions(code):
    "the block's functions, without its last line main()"
    return run(re.sub(r'(?m)^main\(\)\s*\Z', '', code), {})[1]
def run(code, V, ticks=123456):
    "the variables afterwards, and the block's own names"
    V = {k: list(v) if isinstance(v, list) else v for k, v in V.items()}; V['TICKS'] = ticks
    def ev(s):
        if ':=' not in s: return repr(float(V[s]))
        a, b = s.split(':=', 1); b = b.strip(); m = re.fullmatch(r'(\w+)\((\d+)\)', a)
        b = b[1:-1] if b[0] == '"' else [float(x) for x in b[1:-1].split(',')] if b[0] == '{' else float(b)
        if m: V.setdefault(m[1], {}); V[m[1]][int(m[2])] = b
        else: V[a] = b
    q = random.Random(1); u = types.ModuleType('urandom'); u.random = q.random; u.getrandbits = q.getrandbits; u.seed = q.seed
    h = types.ModuleType('hpprime'); h.eval = ev; h.fillrect = lambda *a: None; old = {m: sys.modules.get(m) for m in ('hpprime', 'urandom')}; sys.modules.update(hpprime=h, urandom=u); g = {'__name__': 'x'}
    try: exec(compile(code, 'the #PYTHON block', 'exec'), g)
    finally:
        for m, x in old.items(): sys.modules.pop(m) if x is None else sys.modules.__setitem__(m, x)
    return V, g
