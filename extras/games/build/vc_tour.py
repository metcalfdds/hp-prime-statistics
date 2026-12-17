#!/usr/bin/env python3
"""vc_tour.py -- a tour of Roulette, Blackjack and Keno beta ver01 on the cloud Virtual Calculator (17 Dec 2026).

Start it with the calculator open on Home and the three programs in its folder, Checked.  It runs each program from the
Program Catalog, plays it a little, opens every page and every help page, quits, and captures each screen into
extras/games/vc_2026-12-17/.  Every press is checked (vcdrive.act); a step that changed nothing stops the tour.

    python3 extras/games/build/vc_tour.py [roulette|blackjack|keno ...]
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(REPO, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402

OUT = os.path.join(REPO, 'extras', 'games', 'vc_2026-12-17')
os.makedirs(OUT, exist_ok=True)
LOG = []


def shot(name):
    V.settle(timeout=20)
    p = V.cap(os.path.join(OUT, name + '.png'))
    LOG.append(name)
    print('  captured', name, flush=True)
    return p


def soft(n, wait=30):
    V.must(V.act(V.soft, n, wait=wait), 'soft key %d' % n)


def key(k, must=True):
    ok = V.act(V.key, k)
    if must: V.must(ok, 'key %s' % k)


def pick(n):
    V.must(V.pick(n), 'menu item %d' % n)


def start(name):
    V.catalog(); time.sleep(1.5)
    V.must(V.run_program(name), 'run ' + name)
    time.sleep(2.5); V.settle(timeout=20)


def helps(prefix, menu_item, softkey=None):
    if softkey: soft(softkey)
    else:
        soft(6); pick(menu_item)
    for i in range(1, 10):
        shot('%s_help%d' % (prefix, i))
        key('Enter')


def roulette():
    start('Roulette_beta_ver01'); shot('r01_welcome')
    key('Enter'); shot('r02_table')
    soft(1); shot('r03_spin1')
    soft(2); pick(7); pick(2); shot('r04_bet_dozen')
    soft(3); V.must(V.act(V.key, '5'), 'type 5'); key('Enter'); shot('r05_stake5')
    for _ in range(3): soft(1)
    shot('r06_after_4_spins')
    soft(6); pick(1); shot('r07_spin10')
    soft(4); shot('r08_landed')
    soft(2); shot('r09_landed_1000'); soft(2); soft(2); shot('r10_landed_3000')
    soft(6)
    soft(5, wait=60); shot('r11_many')
    soft(6)
    soft(6); pick(4); shot('r12_why'); key('Enter')
    helps('r', 7)
    soft(6); pick(5); pick(2); key('Enter'); shot('r13_american')
    soft(1); shot('r14_american_spin')
    soft(4); soft(2); shot('r15_landed_american'); soft(6)
    soft(6); pick(8); time.sleep(2); shot('r16_return')
    key('Enter', must=False)


def strip():
    return V.ocr(V.cap('/tmp/b_keys.png'), (320, 22, 0, 218), 7)


def blackjack():
    start('Blackjack_beta_ver01'); shot('b01_welcome')
    key('Enter'); shot('b02_table')
    n = 0
    for i in range(6):
        if 'Deal' not in strip():
            soft(2, wait=30)
        soft(1, wait=30); n += 1; shot('b03_deal%d' % n)
        if 'Hint' in strip():
            soft(4); shot('b04_hint%d' % n)
            soft(2, wait=30); shot('b05_stand%d' % n)
    soft(2)
    V.must(V.act(V.key, '5'), 'type 5'); key('Enter'); shot('b06_bet5')
    for i in range(3):
        soft(1, wait=30)
        if 'Double' in strip():
            soft(3, wait=30); shot('b07_double%d' % (i + 1))
    soft(3); shot('b08_hands'); soft(6)
    soft(4, wait=60); shot('b09_many')
    soft(2); pick(2); soft(6, wait=60); time.sleep(3); shot('b10_many_copy')
    soft(6)
    soft(6); pick(3); shot('b11_why'); key('Enter')
    helps('b', 6)
    soft(6); pick(7); time.sleep(2); shot('b12_return')
    key('Enter', must=False)


def leave():
    """back to the Program Catalog from wherever a stopped tour left the calculator"""
    for _ in range(10):
        t = V.ocr(V.cap('/tmp/leave.png'), (320, 20, 0, 0), 7)
        if 'Catalog' in t:
            return
        V.key('Esc'); time.sleep(1.5); V.settle(timeout=10)


def cell(n):
    return 10 + 30 * ((n - 1) % 10) + 14, 22 + 17 * ((n - 1) // 10) + 7


def keno():
    start('Keno_beta_ver01'); shot('k01_welcome')
    key('Enter'); shot('k02_board')
    for n in (7, 17, 23, 42, 68):
        V.must(V.act(V.tap, *cell(n)), 'tap %d' % n)
    shot('k03_five_spots')
    soft(1, wait=30); shot('k04_draw1')
    for _ in range(4): soft(1, wait=30)
    shot('k05_draw5')
    soft(6); pick(2); shot('k06_paytable5'); key('Enter')
    soft(4); shot('k07_caught'); soft(6)
    soft(5, wait=60); shot('k08_many5'); soft(6)
    soft(3)
    for n in range(1, 10): V.must(V.act(V.tap, *cell(n * 8)), 'tap %d' % (n * 8))
    V.must(V.act(V.tap, *cell(1)), 'tap 1')
    shot('k09_ten_spots')
    V.tap(*cell(3)); time.sleep(1.5); shot('k09b_eleventh_refused')
    soft(1, wait=30); shot('k10_draw_ten')
    soft(6); pick(2); shot('k11_paytable10'); key('Enter')
    soft(5, wait=60); shot('k12_many10'); soft(6)
    soft(6); pick(4); shot('k13_why'); key('Enter')
    helps('k', 7)
    soft(6); pick(8); time.sleep(2); shot('k14_return')
    key('Enter', must=False)


if __name__ == '__main__':
    which = sys.argv[1:] or ['roulette', 'blackjack', 'keno']
    for w in which:
        print('==', w, flush=True)
        try:
            globals()[w]()
        except V.TourStop as e:
            print('TOUR STOPPED:', e, flush=True); shot('stop_' + w); leave()
    print('captures:', len(LOG))
