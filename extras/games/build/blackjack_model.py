#!/usr/bin/env python3
"""blackjack_model.py -- the exact game of Blackjack beta ver01, in fractions, for its build script and its verify script.

The rules of the bonus game: an endless shoe (each card 1 to 9 with probability 1/13, a ten-valued card 4/13, the ace
counted 1 or 11); the dealer peeks for blackjack, and stands on every 17, soft or hard; blackjack pays 3 to 2; the player
may double on the first two cards (one more card, the bet doubled); no splitting, no surrender, no insurance.

It gives the dealer's final totals, the expected value of every decision, the best strategy for these rules (basic
strategy), and the exact distribution of one hand's net (in bets: -2, -1, 0, +1, +1.5, +2) for three strategies:
basic strategy, copying the dealer (hit below 17, never double) and never busting (stand on any hard 12 or more).
Roger Metcalf & Claude, 17 Dec 2026."""
from fractions import Fraction as Fr
from functools import lru_cache

CARD = {v: Fr(1, 13) for v in range(1, 10)}
CARD[10] = Fr(4, 13)
OUT = (Fr(-2), Fr(-1), Fr(0), Fr(1), Fr(3, 2), Fr(2))


def add(t, s, c):
    """a hand of total t (soft s: an ace counted as 11) and a card c -> (total, soft)"""
    if s:
        t2 = t + c
        if t2 > 21: return t2 - 10, False
        return t2, True
    if c == 1 and t + 11 <= 21: return t + 11, True
    return t + c, False


@lru_cache(None)
def dealer_from(t, s):
    """the dealer's final total (22 = bust) from a hand of total t, soft s: a dict total -> probability"""
    if t >= 17:
        return {min(t, 22) if t <= 21 else 22: Fr(1)}
    out = {}
    for c, p in CARD.items():
        t2, s2 = add(t, s, c)
        for k, q in dealer_from(t2, s2).items():
            out[k] = out.get(k, 0) + p * q
    return out


@lru_cache(None)
def dealer_final(up):
    """the dealer's final total given the upcard, given that the dealer does not have blackjack (the peek)"""
    hole = dict(CARD)
    if up == 1: del hole[10]
    if up == 10: del hole[1]
    tot = sum(hole.values())
    out = {}
    t0, s0 = add(0, False, up)
    for c, p in hole.items():
        t, s = add(t0, s0, c)
        for k, q in dealer_from(t, s).items():
            out[k] = out.get(k, 0) + p / tot * q
    return out


def p_dealer_bj(up):
    return CARD[10] if up == 1 else CARD[1] if up == 10 else Fr(0)


def stand_ev(t, up):
    d = dealer_final(up)
    if t > 21: return Fr(-1)
    return sum(q * (1 if (k == 22 or t > k) else -1 if t < k else 0) for k, q in d.items())


@lru_cache(None)
def best_hit_ev(t, s, up):
    """the best expected value of a hand (no double) of total t, soft s, against up, after the dealer has no blackjack"""
    if t > 21: return Fr(-1)
    st = stand_ev(t, up)
    h = hit_ev(t, s, up)
    return max(st, h)


@lru_cache(None)
def hit_ev(t, s, up):
    ev = Fr(0)
    for c, p in CARD.items():
        t2, s2 = add(t, s, c)
        ev += p * (Fr(-1) if t2 > 21 else best_hit_ev(t2, s2, up))
    return ev


@lru_cache(None)
def double_ev(t, s, up):
    ev = Fr(0)
    for c, p in CARD.items():
        t2, s2 = add(t, s, c)
        ev += p * 2 * stand_ev(t2, up)
    return ev


def basic_action(t, s, up, first):
    """1 hit, 2 stand, 3 double: the best action for these rules"""
    if t >= 21: return 2
    opts = {1: hit_ev(t, s, up), 2: stand_ev(t, up)}
    if first: opts[3] = double_ev(t, s, up)
    return max(opts, key=lambda a: (opts[a], -a))


def copy_action(t, s, up, first): return 1 if t < 17 else 2
def nobust_action(t, s, up, first): return 1 if (t <= 11 or (s and t < 17)) else 2


STRATS = {'basic': basic_action, 'copy': copy_action, 'nobust': nobust_action}


def hand_dist(action):
    """the exact distribution of one hand's net, in bets, under a strategy: a dict over OUT"""
    dist = {o: Fr(0) for o in OUT}

    def player(t, s, up, first, mult, p):
        # p: probability of reaching this hand, after the dealer has no blackjack
        a = action(t, s, up, first) if t <= 21 else 2
        if t > 21:
            dist[Fr(-mult)] += p; return
        if a == 2:
            d = dealer_final(up)
            for k, q in d.items():
                r = 1 if (k == 22 or t > k) else -1 if t < k else 0
                dist[Fr(r * mult)] += p * q
            return
        if a == 3:
            for c, pc in CARD.items():
                t2, s2 = add(t, s, c)
                if t2 > 21: dist[Fr(-2)] += p * pc
                else:
                    d = dealer_final(up)
                    for k, q in d.items():
                        r = 1 if (k == 22 or t2 > k) else -1 if t2 < k else 0
                        dist[Fr(2 * r)] += p * pc * q
            return
        for c, pc in CARD.items():
            t2, s2 = add(t, s, c)
            player(t2, s2, up, False, mult, p * pc)

    for up, pu in CARD.items():
        pbj = p_dealer_bj(up)
        for c1, p1 in CARD.items():
            for c2, p2 in CARD.items():
                pp = pu * p1 * p2
                t, s = add(*add(0, False, c1), c2)
                player_bj = (t == 21)
                if player_bj:
                    dist[Fr(0)] += pp * pbj
                    dist[Fr(3, 2)] += pp * (1 - pbj)
                    continue
                dist[Fr(-1)] += pp * pbj
                player(t, s, up, True, 1, pp * (1 - pbj))
    assert sum(dist.values()) == 1
    return dist


def ev(dist): return sum(o * p for o, p in dist.items())
def var(dist):
    m = ev(dist)
    return sum((o - m) ** 2 * p for o, p in dist.items())


def basic_tables():
    """hard[t][up] for t 5..21 and soft[t][up] for t 13..21, with up 2..11 (11 = ace): 1 hit, 2 stand, 3 double;
    first-two-card decisions (double allowed)"""
    ups = list(range(2, 11)) + [1]
    hard = {t: [basic_action(t, False, u, True) for u in ups] for t in range(5, 22)}
    soft = {t: [basic_action(t, True, u, True) for u in ups] for t in range(13, 22)}
    hard_later = {t: [basic_action(t, False, u, False) for u in ups] for t in range(5, 22)}
    soft_later = {t: [basic_action(t, True, u, False) for u in ups] for t in range(13, 22)}
    return hard, soft, hard_later, soft_later


if __name__ == '__main__':
    for nm, a in STRATS.items():
        d = hand_dist(a)
        print(nm, 'EV %.6f' % float(ev(d)), 'SD %.4f' % float(var(d)) ** .5, {str(k): round(float(v), 6) for k, v in d.items()})
    h, s, hl, sl = basic_tables()
    code = {1: 'H', 2: 'S', 3: 'D'}
    print('hard (first two)'); [print(t, ''.join(code[x] for x in h[t])) for t in h]
    print('soft (first two)'); [print(t, ''.join(code[x] for x in s[t])) for t in s]
    print('later hard differs:', [(t, ''.join(code[x] for x in hl[t])) for t in hl if any(x == 3 for x in h[t])])
