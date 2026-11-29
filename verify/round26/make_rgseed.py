#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_rgseed.py -- round 26 (29 Nov 2026): writes diagnostics/RgSeed_beta1.txt, a small program for the Virtual
Calculator that fills the Statistics lists C0-C9 and D0-D9 with the data of RegressLab's tour, so that the tour can
take RegressLab's Data path (its own lists) on the calculator itself.  The numbers are written here, never typed, and
verify/round26/vc_numbers.py reads them from this script (DATA) to work out the exact answers for the tour's screens.

    python3 verify/round26/make_rgseed.py

The lists (every other list is emptied, so that the menus of the tour are known):
  C1 y, and C2, C3, C4 three predictors, 12 points       several predictors
  C5 y and C6 x, 10 points                               a curve (it bends: the quadratic earns its place)
  C7 501 numbers                                         refused: more than 500 points
  C8 2 C2 + 1, 12 points                                 refused: a combination of C2
  C9 C6 squared, 10 points                               a curve through every point at degree 2
  D1 {1E50, 1, 2, 3}                                     not offered: a number of 50 digits
  D2 {1, 2}                                              not offered: fewer than 3 numbers
"""
import io, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'diagnostics', 'RgSeed_beta1.txt')

X6 = [1.5, 2.25, 3.0, 4.5, 5.25, 6.0, 7.5, 8.25, 9.0, 10.5]
Y5 = [3.96, 5.32, 5.71, 7.47, 7.62, 8.11, 8.66, 8.12, 8.43, 7.94]
C2 = [12.1, 14.6, 9.8, 17.3, 11.2, 15.9, 13.4, 18.8, 10.5, 16.2, 12.9, 14.0]
C3 = [3.2, 4.1, 2.7, 5.5, 3.9, 4.4, 2.2, 6.1, 3.3, 5.0, 4.8, 2.9]
C4 = [55.0, 61.0, 48.0, 70.0, 52.0, 66.0, 59.0, 73.0, 50.0, 64.0, 57.0, 62.0]
C1 = [41.3, 49.8, 33.5, 60.2, 39.1, 53.0, 42.7, 64.9, 36.0, 55.6, 46.1, 45.2]
DATA = {'C1': C1, 'C2': C2, 'C3': C3, 'C4': C4, 'C5': Y5, 'C6': X6,
        'C7': [float(k % 37) + 0.5 * (k % 3) for k in range(501)],
        'C8': [2 * v + 1 for v in C2], 'C9': [v * v for v in X6],
        'D1': [1e50, 1.0, 2.0, 3.0], 'D2': [1.0, 2.0]}


def num(v):
    if v == 1e50: return '1E50'
    s = repr(float(v))
    return s[:-2] if s.endswith('.0') else s


def plist(vals, per=10):
    vs = [num(v) for v in vals]
    rows = [', '.join(vs[k:k + per]) for k in range(0, len(vs), per)]
    return '{' + ',\n    '.join(rows) + '}'


if __name__ == '__main__':
    out = ['#pragma mode( separator(.,;) integer(h32) )', '',
           '// RgSeed beta1 -- round 26 (29 Nov 2026): a diagnostic, not one of the',
           '//   Statisticles.  It fills the Statistics lists C0-C9 and D0-D9 with',
           '//   the data of RegressLab\'s tour on the Virtual Calculator (and empties',
           '//   the lists it does not use), so that RegressLab can read them.',
           '//   Written by verify/round26/make_rgseed.py; do not edit by hand.',
           '//   Run it once from the Program Catalog, then RegressLab.', '',
           'EXPORT RgSeed()', 'BEGIN']
    for k in range(10):
        for L in ('C', 'D'):
            n = '%s%d' % (L, k)
            out.append('  %s := %s;' % (n, plist(DATA[n]) if n in DATA else '{}'))
    out += ['  RETURN "RgSeed: C1-C9, D1 and D2 hold the lists of RegressLab\'s tour";', 'END;', '']
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    print('wrote %s: %d lines' % (os.path.relpath(OUT, ROOT), len(out)))
