#!/usr/bin/env python3
"""Build candidates/GlassLab_beta_ver01.txt from GlassLab_template.txt (round 35).

The tables that the program needs are written here, never typed
(Lessons Learned rule 31):
  @@LE_Z@@, @@LE_C@@, @@LE_N@@  the refractive indices of Lambert and Evett (1984) and their
                                counts, from lambert_evett_1984.json;
  @@GL_X@@, @@GL_W@@            the 32 Gauss-Legendre nodes and weights on (-1, 1), from NumPy,
                                with 12 significant digits, as the Prime keeps them.
The verify script reads both tables back out of the program and compares them with these sources.
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(REPO, 'candidates', 'GlassLab_beta_ver01.txt')


def fmt12(v):
    s = '%.12g' % v
    if 'e' in s:
        raise SystemExit('a node needs a power of ten: %r' % s)
    return s


def build():
    t = open(os.path.join(HERE, 'GlassLab_template.txt'), encoding='utf-8').read()
    rec = json.load(open(os.path.join(HERE, 'lambert_evett_1984.json')))
    z = [r for r, c in rec['pairs']]
    c = [str(int(cnt)) for r, cnt in rec['pairs']]
    assert z == sorted(z, key=float), 'the values must be in increasing order'
    assert sum(int(x) for x in c) == 2269
    # 12 values to a line, so that no line of the program is very long
    def rows(vals):
        return (',\n    ').join(', '.join(vals[i:i + 12]) for i in range(0, len(vals), 12))
    x, w = np.polynomial.legendre.leggauss(32)
    for key, val in (('@@LE_Z@@', rows(z)), ('@@LE_C@@', rows(c)), ('@@LE_N@@', str(len(z))),
                     ('@@GL_X@@', rows([fmt12(v) for v in x])), ('@@GL_W@@', rows([fmt12(v) for v in w]))):
        if t.count(key) != 1:
            raise SystemExit('%s appears %d times' % (key, t.count(key)))
        t = t.replace(key, val)
    if '@@' in t:
        raise SystemExit('a placeholder is left: ' + t[t.index('@@') - 40:t.index('@@') + 40])
    # UTF-8 without a BOM, and line ends of one character, as the other candidates have
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
    return OUT


if __name__ == '__main__':
    p = build()
    print('wrote', os.path.relpath(p, REPO), sum(1 for _ in open(p, encoding='utf-8')), 'lines')
