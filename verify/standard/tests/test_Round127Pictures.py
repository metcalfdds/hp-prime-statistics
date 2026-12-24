"""test_Round127Pictures.py -- round 127, pictures that the tests of EpiStats and BurrLab read as words only: where the box on
Fisher's page stands, and where BurrLab writes "x = ..." beside its red line.
Reference: Fisher's bars are worked out here from the hypergeometric formula.  The runner is a simulation on a PC."""
from kit_lab import *
import random
PLUS = K(50); RT = K(8); RED = None
E = Lab('programs/EpiStats_beta_ver09.txt', 'EPISTATS')
def rects(V): return [z for z in V if z[0] == 'R']
print("1. Fisher's page: the box never covers the bar of your own table")
rng = random.Random(127); q = []; n = near = 0
T4 = [(3, 1, 1, 3), (8, 2, 1, 5), (1, 9, 11, 3), (10, 12, 14, 9), (2, 3, 4, 3), (4, 4, 5, 5), (5, 5, 4, 4)] + [tuple(rng.randint(0, 14) for _ in range(4)) for _ in range(60)]
for a, b, c, d in T4:
    if min(a + b, c + d, a + c, b + d) < 1: continue
    r = E.run([P(1), PLUS, F(a, b, c, d), RT, RT, RT, K(4), P(0)], tmax=60)
    pg = [i for i in range(len(r.screens)) if any('red = your table' in t for t in txt(r, i))]
    if not pg: q.append((a, b, c, d, 'no page', r.err)); continue
    n += 1; V = r.screens[pg[-1]][1]; R = rects(V); lo = max(0, a + b - (b + d)); hi = min(a + b, a + c); box = [z for z in R if z[2] == 48 and z[4] == 116]
    if not box: continue
    pr = [math.comb(a + c, k) * math.comb(b + d, a + b - k) for k in range(max(0, a + b - b - d), min(a + b, a + c) + 1)]; k = a - max(0, a + b - b - d); m = len(pr); h = 104 * pr[k] / (1.08 * max(pr)); w = 272 / m; x = 34 + (k + .5) * w
    if h > 40: near += 1; q += [(a, b, c, d, round(x), round(h), box[-1][1:5])] if box[-1][1] <= x <= box[-1][3] else []
C.ok('%d tables, %d with a tall bar of their own: the box stands beside it' % (n, near), n > 50 and near > 10 and not q, q[:4])
print('2. BurrLab, How rare is this?: the red line and its label')
B = Lab('programs/BurrLab_beta_ver10.txt', 'BURRLAB', quiet=('bu_Fit',)); q = []; n = 0
for v in (.001, 1, 3.5, 7.664, 25, 60, 99, 300, 1234.5, 9999, 10000):
    r = B.run([K(30), P(5), S(3), F(v), K(4), P(0)], tmax=60)
    for i in range(len(r.screens)):
        V = r.screens[i][1]; L_ = [z for z in V if z[0] == 'T' and z[1].startswith('x = ') and 50 <= z[3] <= 54]; ln = [z for z in V if z[0] == 'L' and z[1] == z[3] and {z[2], z[4]} == {36, 153}]
        if L_ and ln: n += 1; x = ln[-1][1]; t = L_[-1]; q += [(v, x, t[1:4])] if t[2] <= x <= t[2] + tw(t[1], 1) or t[2] + tw(t[1], 1) > 320 or t[2] < 0 else []
C.ok('%d pictures: the line does not run through "x = ..."' % n, n > 8 and not q, (n, q[:4]))
C.end()
