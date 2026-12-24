"""test_AllPrograms.py -- every current program (but the five parts of CipherLab, which have their own tests) used at random by the walking student of verify/round105/test/ppl2.py:
two sessions of up to 150 menus, forms, keys and taps each.  Four faults that the Virtual Calculator found in one program on 22 December
2026 are looked for in all: a stop (a STUDENT function with fewer than 1 degree of freedom among them), a form's help line past the edge
(the runner stops there), two texts on top of each other, and an answer of more than five lines in the box after the program ends.
Round 133 (23 December 2026): the walks run with the new first pages on (ppl.FIRST_RUN), as a student meets them."""
import glob, os, re, sys
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..', '..') + os.sep; sys.path[:0] = [HERE, os.path.join(R, 'verify', 'round105', 'test')]
import ppl, ppl2
ppl.FIRST_RUN = True
from kit_touch import touching
from kit_box import box
# known and left: two labels at one place because their numbers are the same; a message on its own ground; a label beside a moving line
KNOWN = {'AgreeLab': 'pe|po', 'DataLoad': 'Sorting', 'GaltonBoard': 'k =', 'StatDist': '^[ab]$', 'NormExplorer': '^μ₂?$|CDF|^[<>]? ?0\\.\\d+$', 'ErrorRate': 'your rate'}
STOPS = {'FirstDigitLab_Claude': 'STATISTICS_1VAR.D1'}          # a name of the Statistics app that the runner does not know
class W(ppl2.Walker):
    tmax = 60
    def __setattr__(s, k, v):
        if k == 'ret' and isinstance(v, str): s.__dict__.setdefault('allr', set()).add(v)
        object.__setattr__(s, k, v)
    def snapw(s, ev):
        s.__dict__.setdefault('lay', set()).update(touching(s.cur.get('G0', []))); return super().snapw(ev)
def one(f):
    n = os.path.basename(f)[:-4]; k = n.split('_beta')[0]; bad = []; ev = 0
    for sd in (1, 2):
        w = W(f, seed=sd, events=150)
        if k == 'Norm3': g = w.ns['f_NORM3']; w.ns['f_NORM3'] = lambda: g(100, 15, 112)          # it takes the mean, the SD and x from Home
        w.go(); ev += w.cnt
        if w.err and STOPS.get(n, '\0') not in w.err: bad.append(w.err)
        bad += [t for t in w.__dict__.get('lay', ()) if not (k in KNOWN and (re.search(KNOWN[k], t[0].strip()) or re.search(KNOWN[k], t[2].strip())))]
        bad += [r for r in w.__dict__.get('allr', ()) if len(box(n, r)) > 5]
    return n, bad, ev
if __name__ == '__main__':
    F = sorted(sum((glob.glob(R + p) for p in ('programs/*_beta_ver??.txt', 'extras/*/*_beta_ver??.txt', 'math-theory-claude/*_Claude.txt')), [])); nb = 0; ne = 0
    with ProcessPoolExecutor(2) as ex:
        for n, bad, ev in ex.map(one, F): ne += ev; nb += bool(bad); print('%s  %s, %d events at random%s' % ('FAIL' if bad else 'PASS', n, ev, ': %s' % (bad[:3],) if bad else ''))
    print('%d checks, %d failed' % (len(F), nb)); print('%d events' % ne); sys.exit(1 if nb else 0)
