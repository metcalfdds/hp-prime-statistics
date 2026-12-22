"""kit_play.py -- the standard's tests of EpiStats, AnovaLab, BurrLab and TestChooser: the scripted sessions of
verify/round105/test/play_beta.py, with one program loaded once and run many times (each run starts as from the Program Catalog)."""
import os, sys, glob, copy
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'round105', 'test'))
from play_beta import *
import play_beta
def latest(name):
    "the newest file of a program: NAME_beta_verNN.txt"
    if os.environ.get('STD_FILE'): return os.environ['STD_FILE']          # to see what an older version does
    return sorted(glob.glob(os.path.join(REPO, 'programs', name + '_beta_ver*.txt')))[-1]
class Many:
    "one program, loaded once; run(ev) plays a session and gives the Play object with its screens, boxes and forms"
    def __init__(s, name, mute=(), seed=1):
        s.p = Play(latest(name), seed=seed, maxst=1e9, events=10 ** 9); quiet(s.p, mute); s.G0 = {k: s.p.cp(v) for k, v in s.p.G.items()}; s.H0 = dict(s.p.H)
    def run(s, ev, home=None, pre=None):
        p = s.p; p.G.update({k: p.cp(v) for k, v in s.G0.items()}); p.H = dict(s.H0); p.H.update(home or {}); p.nst = p.ticks = p.pol = p.last = 0
        p.pend = None; p.down = False; p.overs = {}; p.hush = 0; p.lastq = ''
        if pre: pre(p)
        c = [u for u, f in p.p.funcs.items() if f[4] is True and not f[1]][-1]; g = p.ns['f_' + c]; k = [0]
        def once():
            k[0] += 1
            if k[0] > 1: raise Done()
            return g()
        p.ret = None; p.ns['f_' + c] = once
        try:
            p.setup(ev).go(); r = copy.copy(p); r.G = {a: p.cp(v) for a, v in p.G.items()}; r.H = dict(p.H); return r
        finally: p.ns['f_' + c] = g
class Tally(T):
    "PASS and FAIL lines as in play_beta.T; tried counts the entries"
    tried = 0
    def ok(s, name, c, note='', n=1): s.tried += n; T.ok(s, name, c, note)
    def end(s): print('%d checks, %d FAIL, %d entries tried' % (s.n, s.bad, s.tried)); sys.exit(1 if s.bad else 0)
def near(a, b, r=1e-6): return abs(a - b) <= r * max(1e-300, abs(b))
