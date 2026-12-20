#!/usr/bin/env python3
"""keno_model.py -- the exact game of Keno beta ver01, in fractions: 80 numbers, 20 drawn, 1 to 10 spots, and this
game's own pay table (not any casino's).  Roger Metcalf & Claude, 17 Dec 2026."""
from fractions import Fraction as Fr
from math import comb

# PAYS[k] = {catch: chips returned for a bet of 1 chip}; a catch not listed returns nothing
PAYS = {
    1: {1: 3},
    2: {2: 12},
    3: {2: 1, 3: 42},
    4: {2: 1, 3: 4, 4: 120},
    5: {3: 2, 4: 18, 5: 500},
    6: {3: 1, 4: 5, 5: 75, 6: 1800},
    7: {3: 1, 4: 2, 5: 15, 6: 300, 7: 5000},
    8: {5: 10, 6: 90, 7: 1500, 8: 25000},
    9: {5: 4, 6: 45, 7: 350, 8: 4000, 9: 40000},
    10: {5: 2, 6: 20, 7: 150, 8: 1000, 9: 5000, 10: 100000},
}


def p_catch(k, c):
    return Fr(comb(k, c) * comb(80 - k, 20 - c), comb(80, 20))


def ret(k):
    return sum(p_catch(k, c) * v for c, v in PAYS[k].items())


def var(k):
    m = ret(k)
    return sum(p_catch(k, c) * (PAYS[k].get(c, 0) - m) ** 2 for c in range(k + 1))


if __name__ == '__main__':
    for k in PAYS:
        assert abs(sum(p_catch(k, c) for c in range(k + 1)) - 1) == 0
        print(k, 'return %.4f' % float(ret(k)), 'edge %.2f%%' % (100 - 100 * float(ret(k))), 'SD %.2f' % float(var(k)) ** .5,
              'P(win anything) %.4f' % float(sum(p_catch(k, c) for c in PAYS[k])))
    print('P(10 of 10) = 1 in', float(1 / p_catch(10, 10)))
