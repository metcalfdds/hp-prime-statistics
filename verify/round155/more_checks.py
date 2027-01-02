"""more_checks.py -- three checks that the Virtual Calculator asked for on January 2, 2027, for the five programs of round 155: a name that a file declares twice ("Syntax Error" at Check: AlarmLab's first
file), a soft key whose word is too wide for its button ("Headline" was shown as "Headlin"), and a page after very many draws (LaunchLab's sentence lost its last letter at 1,000 shuffles)"""
import re
from declared_twice_v1 import dup
from labkit import px
def more(R, P):
    b, n = dup(P.path); R.check('E1 none of the %d names that the file declares outside its routines is declared twice' % n, not b and n > 20, b)
    W = {w for m in re.finditer(r'DRAWMENU\((.*?)\);', P.src, re.S) for w in re.findall(r'"([^"]*)"', m.group(1))} | set(P.soft)
    R.check('E2 the word of every soft key fits its button (50 pixels of the largest font)', all(px(w, 3) <= 50 for w in W) and len(W) > 6, [(w, px(w, 3)) for w in W if px(w, 3) > 50])
def big(R, P, init, sets, calls, what):
    """the pages after very many draws: the counts are put in, the page is drawn, and its texts are looked at with the others"""
    h = P.new(); [h.execute(c) for c in ([init] if isinstance(init, str) else init)]; h.globals_.update(sets); n = len(h.screens)
    for c in calls: h.execute(c)
    w = [t for s in h.screens[n:] for t in P.words(s)]; P.look(h); R.check('E3 ' + what, len(h.screens) > n, w[:4]); return w
