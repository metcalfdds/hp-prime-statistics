"""play_beta.py -- a scripted session on the runner (ppl2.py): the entries are given in order and every screen, box and form is kept.
Used by test_TestChooser.py, test_AnovaLab.py, test_BurrLab.py and test_EpiStats.py.

    from play_beta import *
    p = play(NEW, [K(30), P(2), F(5, 20), F(None), SOFT(3)])     # a key, a menu's item, a form filled in, a form left by Esc, a soft key
    p.scr                                                        # the texts on the last screen; p.shots, p.boxes, p.formsq, p.err
"""
import os, sys, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ppl2, new_words
from ppl2 import *
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..')); BASE = 'c0c778f'
K = lambda k: ('key', k)
P = lambda n: ('pick', n)
F = lambda *v: ('form', None if v == (None,) else list(v))
SOFT = lambda n: ('tap', int((n - 1) * 53.3 + 26), 230)
TAP = lambda x, y: ('tap', x, y)
def old(name):
    f = os.path.join(tempfile.gettempdir(), 'r105_' + name + '.txt')
    open(f, 'wb').write(new_words.source(name + '.txt', subprocess.run(['git', 'show', BASE + ':programs/' + name + '.txt'], cwd=REPO, capture_output=True, check=True).stdout)); return f
def new(name):
    """The file of today: the one named, or, when a later round has replaced it, the newest beta version of the same program."""
    import glob, re
    q = os.path.join(REPO, 'programs', name + '.txt')
    return q if os.path.exists(q) else (sorted(glob.glob(re.sub(r'_beta_ver\d+\.txt$', '_beta_ver[0-9][0-9].txt', q))) or [q])[-1]
class Play(Walker):
    tmax = 55
    def setup(s, ev): s.ev = list(ev); s.shots = []; s.boxes = []; s.formsq = []; s.menusq = []; s.cost = []; s.mark = 0; return s
    def snap(s, *a): pass
    def snapw(s, e): pass
    def shot(s):
        t = [i[1] for i in visible(s.cur.get('G0', []))]; s.shots.append(t); s.cost.append(s.nst - s.mark); s.mark = s.nst
        for b in overs(s.cur.get('G0', [])): s.overs.setdefault(b, len(s.shots))
        return t
    def want(s, kind):
        if not s.ev: s.shot(); raise Done()
        if s.ev[0][0] != kind: s.shot(); raise PPLError('SCRIPT: a %s came, the script has %r (%s)' % (kind, s.ev[0], s.lastq))
        return s.ev.pop(0)
    lastq = ''; hush = 0
    def poll(s, kind):
        "an event comes only after 40 looks, so the short loops that empty the keys do not take it, and none is ever dropped"
        s.ticks += 1; s.pol += 1
        if s.pol < 40: return None
        if s.pend is None: s.pend = s.nextev()
        if (s.pend[0] == 'key') == (kind == 'key'): e = s.pend; s.pend = None; s.pol = 0; return e
    def getkey(s): return -1 if s.hush else super().getkey()
    def mouse(s): return [[], []] if s.hush else super().mouse()
    def nextev(s):
        if not s.ev: s.shot(); raise Done()
        if s.ev[0][0] not in ('key', 'tap'): s.shot(); raise PPLError('SCRIPT: a key is awaited, the script has %r; screen %r' % (s.ev[0], s.shots[-1][:3]))
        s.shot(); return s.ev.pop(0)
    def b_MSGBOX(s, t, *a): s.boxes.append(str(t)); return 1
    def d_choose(s, title, *it):
        it = it[0] if len(it) == 1 and isinstance(it[0], list) else list(it); s.lastq = 'menu ' + str(title); s.menusq.append([title] + list(it)); return s.want('pick')[1]
    def d_input(s, vs, title, *r):
        s.lastq = 'form ' + str(title); s.formsq.append([title] + list(r)); v = s.want('form')[1]
        return (0, [x[1] for x in vs]) if v is None else (1, v)
    scr = property(lambda s: s.shots[-1] if s.shots else [])
    def has(s, t, k=-1): return any(t in str(x) for x in s.shots[k])
    def ever(s, t): return any(t in str(x) for sh in s.shots for x in sh)
def quiet(p, names):
    "no key is read while one of these routines runs (a fit looks for Esc; the script's keys are for the pages)"
    p.hush = 0
    for n in names:
        k = 'f_' + n.upper(); g = p.ns[k]
        def w(*a, g=g):
            p.hush += 1
            try: return g(*a)
            finally: p.hush -= 1
        p.ns[k] = w
def play(path, ev, seed=1, home=None, maxst=3e7, mute=(), pre=None):
    p = Play(path, seed=seed, maxst=maxst, events=10 ** 9); quiet(p, mute)
    if pre: pre(p)
    if home: p.H.update(home)
    return p.setup(ev).go()
def fn(path, seed=1):
    "the program loaded, its routines callable as p.f('name', args)"
    p = Play(path, seed=seed, maxst=1e9, events=10 ** 9).setup([]); p.cur = {}; p.q = []; p.ln = 0; p.err = None
    p.f = lambda n, *a: p.ns['f_' + n.upper()](*a); return p
class T:
    n = bad = 0
    def ok(s, name, c, note=''): s.n += 1; s.bad += not c; print(('PASS ' if c else 'FAIL ') + name + ('   [' + str(note) + ']' if note != '' else ''))
    def old(s, t): print('     old: ' + str(t))
    def end(s): print('%d checks, %d FAIL' % (s.n, s.bad)); sys.exit(1 if s.bad else 0)
