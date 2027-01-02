"""skew_data.py -- the five made-up sets of 120 numbers of SkewLab, drawn once with numpy; a draw is taken when its best power is the intended one"""
import numpy as np, json, os
P = [round((i - 20) / 10, 1) for i in range(51)]
def u(x, p):
    x = np.asarray(x, float); a, b = x.min(), x.max()
    return np.log(x / a) / np.log(b / a) if p == 0 else (x ** p - a ** p) / (b ** p - a ** p)
def skew(v): v = v - v.mean(); return (v ** 3).mean() / (v ** 2).mean() ** 1.5
def best(x): s = [abs(skew(u(x, p))) for p in P]; return P[int(np.argmin(s))]
def kurt(v): v = v - v.mean(); return (v ** 4).mean() / (v ** 2).mean() ** 2
def make(seed0, f, p, dec, lo, hi, kmax=3.3):
    for s in range(seed0, seed0 + 4000):
        r = np.random.default_rng(s); x = np.round(f(r), dec); x = np.sort(x)
        if x[0] < lo or x[-1] > hi or best(x) != p: continue
        v = u(x, p); inside = (abs(v - v.mean()) <= v.std(ddof=1)).mean()
        if abs(skew(v)) < .04 and 2.5 < kurt(v) < kmax and .64 < inside < .72: return s, x
    raise SystemExit('no draw')
S = [make(100, lambda r: np.maximum(1, np.exp(np.log(20) + 1.3 * r.standard_normal(120))), 0.0, 0, 1, 700),
     make(200, lambda r: np.pi / 4 * np.clip(6 + 1.9 * r.standard_normal(120), 1.2, 12) ** 2, 0.5, 1, 1.5, 100),
     make(300, lambda r: 600 / np.clip(38 + 9.5 * r.standard_normal(120), 12, 66), -1.0, 1, 9, 50),
     make(400, lambda r: 100 * np.clip(.52 + .17 * r.standard_normal(120), .03, .985) ** (1 / 2.5), 2.5, 0, 25, 99),
     make(500, lambda r: 163 + 6.6 * r.standard_normal(120), 1.0, 0, 140, 185)]
if __name__ == '__main__':
    for s, x in S: print(s, x.min(), np.median(x), x.max(), 'skewness as it is %.2f' % skew(u(x, 1)), 'best', best(x), ['%.2f' % skew(u(x, p)) for p in (-2, -1, 0, .5, 1, 2, 3)], 'inside as it is %.2f' % (abs(x - x.mean()) <= x.std(ddof=1)).mean())
    json.dump([[float(v) for v in x] for _, x in S], open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'skew_data.json'), 'w'))
