"""kit_games.py -- small helpers for the tests of CentralLimit, DiceLab, TankLab, BenfordLab and the three casino games (round 105).
old(path): the version before round 105, from git; run(path, events): a scripted session; shown(p, i): the texts on screen i;
T.ok(name, was, now, good): one check, which prints what the old version did, what the new one does, and PASS or FAIL."""
import os, sys, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ppl2 import *
import new_words
BASE = 'c0c778f'
def old(path):
    d = tempfile.mkdtemp(); f = os.path.join(d, os.path.basename(path))
    open(f, 'wb').write(new_words.source(path, subprocess.run(['git', 'show', BASE + ':' + path], cwd=ROOT, capture_output=True, check=True).stdout)); return f
K = lambda n: ('key', n); P = lambda n: ('pick', n); F = lambda *a: ('form', list(a)); S = lambda n: ('tap', int((n - 1) * 53.4 + 20), 230); TAP = lambda x, y: ('tap', x, y)
# WAIT(-1) and WAIT(0) take the next scripted event
def _next(s):
    if not s.q: return None
    return s.q.pop(0)
Prog.nextev = _next
def fresh(path, seed=1, init=None):
    p = Prog(path, seed=seed); p.prints = []; p.cur = {}; p.q = []; p.ln = 0; p.trace = []
    if init: p.ns['f_' + init.upper()]()
    return p
_gk = Prog.getkey; _ms = Prog.mouse
Prog.getkey = lambda s: -1 if getattr(s, 'busy', 0) else _gk(s)
Prog.mouse = lambda s: [[], []] if getattr(s, 'busy', 0) else _ms(s)
def run(path, ev, seed=1, call=None, H=None, quiet=()):
    """quiet: routines that look for Esc while they work; the scripted events wait until they are done"""
    p = Prog(path, seed=seed); p.prints = []; p.trace = []; p.busy = 0
    for q in quiet:
        def w(*a, f=p.ns['f_' + q.upper()]):
            p.busy += 1
            try: return f(*a)
            finally: p.busy -= 1
        p.ns['f_' + q.upper()] = w
    if H: p.H.update(H)
    call = call or [u for u, f in p.p.funcs.items() if f[4] is True and not f[1]][-1]
    p.run(ev, call); return p
def shown(p, i=-1):
    return [t[1] for t in visible(p.screens[i][1])]
def has(p, w, i=-1): return [t for t in shown(p, i) if w in t]
def frames(p): return [i for i, s in enumerate(p.screens) if not s[0].startswith(('CHOOSE', 'INPUT', 'MSGBOX'))]
class T:
    n = 0; bad = 0
    @classmethod
    def ok(c, name, was, now, good):
        c.n += 1; c.bad += (not good); print('%s  %s\n      before: %s\n      now:    %s' % ('PASS' if good else 'FAIL', name, was, now))
    @classmethod
    def end(c): print('%d checks, %d failed' % (c.n, c.bad)); sys.exit(1 if c.bad else 0)
# a session that waits for an event that never fits stops with an error instead of running on
import signal
def _late(*a): raise SystemExit('STOP: a scripted session did not end within its time')
signal.signal(signal.SIGALRM, _late)
_run = run
def run(*a, **k):
    signal.alarm(25); p = _run(*a, **k); signal.alarm(0); return p
