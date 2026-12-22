"""sess5.py -- round 105: fin5's scripted session for programs that empty the keys and wait for the finger after every menu, form
and box: the count of idle polls starts again there, so that no event is read by the emptying. Shared by the tests of TTestLab,
TTestLabG, ResampLab, ScatterLab, RegressLab and RankLab."""
from fin5 import *
import fin5
def rr(e):
    "numbers from R"
    p = subprocess.run(['Rscript', '-e', 'cat(sprintf("%.10g",c(' + e + ')))'], capture_output=True, text=True); assert p.stdout, p.stderr
    return [float(z) for z in p.stdout.split()]
class S(fin5.S):
    def d_choose(s, *a): r = super().d_choose(*a); s.pol = 0; return r
    def d_input(s, *a): r = super().d_input(*a); s.pol = 0; return r
    def b_MSGBOX(s, *a): s.pol = 0; return super().b_MSGBOX(*a)
def pg(p, i=-1): return p.pages[i][1]
SK = T_
