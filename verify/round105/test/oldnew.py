"""oldnew.py -- round 105: plays one written session on a program, the old version (from git) or the new one, on the PC runner.

    from oldnew import S, src, T
    p = S('programs/X_beta_ver02.txt', [P(1), F(3, 4), K(30), TAP(300, 230)]).go()
    p.shots     [(event, [texts on the screen when the event came])], p.msgs, p.menus_ (titles and items), p.forms_, p.ret, p.err
The session stops when its events are used up.  A menu takes P(number or part of the item), a form F(values; None = leave) or F()
for Cancel, a screen K(key code) or TAP(x, y).  GO presses Enter on page after page until a menu or a form comes.  A message box needs no event; its text is kept."""
import os, sys, subprocess, tempfile, atexit, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ppl2, new_words
from ppl2 import Walker, Done, visible, PPLError
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
BASE = 'c0c778f'
_t = tempfile.mkdtemp(prefix='oldnew_'); atexit.register(shutil.rmtree, _t, True)
def src(path):
    "a path that can be read: the file itself, or the old version taken from git"
    f = os.path.join(ROOT, path)
    if os.path.exists(f): return f
    o = os.path.join(_t, os.path.basename(path))
    if not os.path.exists(o):
        open(o, 'wb').write(new_words.source(path, subprocess.run(['git', 'show', BASE + ':' + path], cwd=ROOT, capture_output=True, check=True).stdout))
    return o
P = lambda n: ('pick', n)
F = lambda *a: ('form', list(a) if a else None)
K = lambda n: ('key', n)
TAP = lambda x, y: ('tap', x, y)
GO = ('pages',)
RAW = lambda *a: ('raw', list(a))                      # what WAIT(-1) hands over for a touch: 0 press, 1 move, 2 lift, 3 click
class S(Walker):
    tmax = 50
    def __init__(s, path, ev, pre=None, **k):
        super().__init__(src(path), seed=1, maxst=10**9, events=10**6, **k)
        s.ev = list(ev); s.shots = []; s.msgs = []; s.menus_ = []; s.forms_ = []; s.t0 = []; s.pre = pre; s.ret = None
    def seen_(s): return [str(i[1]) for i in visible(s.cur.get('G0', []))]
    def enter(s, n):
        s.seen.add(n); s.pol = 0            # a drain at the head of a routine finds nothing
        if s.ends > 0: raise Done()            # one run of the program, not again
    def shot(s, e): s.shots.append((e, s.seen_())); s.t0.append(s.nst)
    def take(s, kind, what):
        if s.ev and s.ev[0] == GO: s.ev.pop(0)
        if not s.ev: raise Done()
        e = s.ev.pop(0)
        if e[0] != kind: raise PPLError('session: %s wanted for %s, next event is %s' % (kind, what, e))
        return e
    def nextev(s):
        if not s.ev: s.shot('end'); raise Done()
        if s.ev[0] == GO: s.shot(('key', 30)); return ('key', 30)
        if s.ev[0][0] not in ('key', 'tap', 'raw'): raise PPLError('session: the screen %s waits, next event is %s' % (s.seen_()[:3], s.ev[0]))
        s.shot(s.ev[0]); return s.ev.pop(0)
    def b_WAIT(s, n=0):
        if n not in (-1, 0): s.ticks += n * 1000; return 0
        e = s.nextev(); return e[1] if e[0] in ('key', 'raw') else [3, e[1], e[2]]
    def b_MSGBOX(s, t, *a): s.msgs.append(str(t)); s.shot('msg ' + str(t)); return 1
    def d_choose(s, title, *it):
        it = it[0] if len(it) == 1 and isinstance(it[0], list) else list(it)
        s.menus_.append((title, [str(z) for z in it])); s.shot('menu ' + title)
        n = s.take('pick', title)[1]
        if isinstance(n, str):
            c = [i + 1 for i, z in enumerate(it) if n in str(z)]
            if not c: raise PPLError('session: no item %r in %s' % (n, it))
            return c[0]
        return n
    def d_input(s, vs, title, *r):
        s.forms_.append((title, r, [v[1] for v in vs])); s.shot('form ' + title)
        v = s.take('form', title)[1]; cur = [q[1] for q in vs]
        if v is None: return 0, cur
        for i, q in enumerate(v):
            if q is not None: cur[i] = q
        return 1, cur
    def has(s, t): return any(t in q for _, l in s.shots for q in l)
    def find(s, t): return [q for _, l in s.shots for q in l if t in q]
class T:
    "prints PASS or FAIL lines and counts them"
    n = bad = 0
    @classmethod
    def ok(c, what, cond):
        c.n += 1; c.bad += not cond; print('  %s  %s' % ('PASS' if cond else 'FAIL', what))
    @classmethod
    def end(c): print('%d checks, %d failed' % (c.n, c.bad)); sys.exit(1 if c.bad else 0)
