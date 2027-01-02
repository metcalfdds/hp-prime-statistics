#!/usr/bin/env python3
"""band_table.py -- SlopeLab's light green band: half the width that holds 95% of the lines, for a scatter (SD) of 1, at 0, 2, 4, 6, 8, and 10 vacant houses from the middle
of the plot, for samples of 5, 10, 20, and 40 neighborhoods whose numbers of vacant houses are drawn evenly from 0 to 20. A million samples of each size, in numpy.
    python3 verify/round155/band_table.py        prints the table and compares it with the one in make_slopelab.py"""
import numpy as np
D = [0, 2, 4, 6, 8, 10]; M = 1000000
def table(seed=1):
    r = np.random.default_rng(seed); out = []
    for n in (5, 10, 20, 40):
        q = [[] for _ in D]
        for _ in range(10):
            x = r.uniform(-10, 10, (M // 10, n)); e = r.standard_normal((M // 10, n)); mx = x.mean(1, keepdims=True); d = x - mx
            b = (d * e).sum(1) / (d * d).sum(1); a = e.mean(1) - b * mx[:, 0]
            for i, z in enumerate(D): q[i].append(np.abs(a + b * z))
        out.append([round(float(np.quantile(np.concatenate(v), .95)), 3) for v in q])
    return out
if __name__ == '__main__':
    import make_slopelab as MK
    T = table(); worst = max(abs(a / b - 1) for p, q in zip(T, MK.W) for a, b in zip(p, q))
    for n, p, q in zip((5, 10, 20, 40), T, MK.W): print(n, p, 'in the program:', q)
    print('largest difference: %.2f%%' % (100 * worst))
