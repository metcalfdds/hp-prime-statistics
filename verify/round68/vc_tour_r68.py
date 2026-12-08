#!/usr/bin/env python3
"""vc_tour_r68.py -- round 68's tour on the cloud Virtual Calculator (7 Dec 2026).

For each of the four games: run it from the Program Catalog, open its page of many runs (which runs at once with the
number at the start), time it, open Set, show the help line of the number that changed, type one more than its new
largest number and see the refusal, then type the new largest and run it.  For TippettLab: run TpSeed (D1 holds 501 LRs,
D2 and D3 hold 500), then Data, "Your two lists": D1 and D2 are refused, D3 and D2 are taken.

    VC=/tmp/vc python3 verify/round68/vc_tour_r68.py            (the calculator open, in Home or the Program Catalog)
Captures go into verify/round68/vc/, and each step's line into verify/round68/vc/log.txt.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402

OUT = os.path.join(HERE, 'vc') + os.sep
os.makedirs(OUT, exist_ok=True)


def log(s):
    print(s, flush=True)
    open(OUT + 'log.txt', 'a').write(s + '\n')


def shot(tag):
    V.settle(20)
    p = V.cap(OUT + tag + '.png')
    return p


def strip_text():
    p = V.cap(OUT + 'tmp_strip.png')
    return V.ocr(p, (320, 22, 0, 218), 7)


def wait_strip(word, limit=600):
    t0 = time.time()
    while time.time() - t0 < limit:
        time.sleep(1.0)
        if word.lower() in strip_text().lower():
            return time.time() - t0
    return None


def typ(digits):
    for d in digits:
        V.key(d, hold=0.25); time.sleep(0.35)


def to_catalog():
    for _ in range(3):
        if V.catalog():
            return True
        V.key('Esc'); time.sleep(1.5)
    return False


def game(name, tag, pre, field, over, top):
    V.must(to_catalog(), 'the Program Catalog for ' + name)
    V.must(V.run_program(name), 'the row of ' + name)
    time.sleep(4.0); shot(tag + '01_open')
    V.must(V.act(V.key, 'Enter'), name + ': the opening page took the key'); shot(tag + '02_game')
    for s in pre:
        V.must(V.act(V.soft, s), name + ': soft key %d' % s)
    V.must(V.act(V.soft, 4, wait=2.0), name + ': Many')        # Many: runs at once with the number at the start
    t = wait_strip('Again')
    shot(tag + '03_many')
    log('%s: Many at the start took %s s on the Virtual Calculator' % (name, '%.0f' % t if t is not None else 'over 600'))
    V.must(V.act(V.soft, 2), name + ': Set'); shot(tag + '04_set')   # Set
    for _ in range(field):
        V.key('Down', hold=0.25); time.sleep(0.6)
    shot(tag + '05_field')
    typ(over); V.key('Enter'); time.sleep(0.8); V.soft(6); time.sleep(2.5)
    shot(tag + '06_refused')
    V.must(V.act(V.key, 'Enter'), name + ': OK on the box'); shot(tag + '07_after')   # the page as it was
    V.must(V.act(V.soft, 2), name + ': Set again')
    for _ in range(field):
        V.key('Down', hold=0.25); time.sleep(0.6)
    typ(top); V.key('Enter'); time.sleep(0.8); V.soft(6)
    t = wait_strip('Again')
    shot(tag + '08_top')
    log('%s: Many at the new largest number (%s) took %s s on the Virtual Calculator' % (name, top, '%.0f' % t if t is not None else 'over 600'))
    V.key('Esc'); time.sleep(2.0); V.key('Esc'); time.sleep(3.0); shot(tag + '09_left')


def tippett():
    V.must(to_catalog(), 'the Program Catalog for TpSeed')
    V.must(V.run_program('TpSeed_beta1'), 'the row of TpSeed_beta1')
    time.sleep(3.0)
    if 'debug' in strip_text().lower():                         # Run was lost: the catalog's keys still show
        V.act(V.soft, 6)
    time.sleep(3.0); shot('t01_seed')                           # the box of what TpSeed returned
    V.must('debug' not in strip_text().lower(), 'TpSeed ran')
    V.must(V.act(V.key, 'Enter'), 'the box of TpSeed closed')
    V.must(to_catalog(), 'the Program Catalog for TippettLab')
    V.must(V.run_program('TippettLab_beta_ver03'), 'the row of TippettLab_beta_ver03')
    time.sleep(5.0); shot('t02_open')
    V.must(V.act(V.key, 'Enter'), 'TippettLab: the opening page took the key'); shot('t03_first')
    V.must(V.act(V.soft, 1), 'TippettLab: Data'); shot('t04_data')   # Data: the menu of LRs to test
    V.pick(8); time.sleep(2.0); V.pick(1); time.sleep(2.0)      # Your two lists; Likelihood ratios
    shot('t05_form')                                            # D: 1 and 2
    V.soft(6); time.sleep(3.0); shot('t06_refused')             # OK: D1 holds 501 LRs
    V.must(V.act(V.key, 'Enter'), 'TippettLab: OK on the box'); shot('t07_after')
    V.must(V.act(V.soft, 1), 'TippettLab: Data again'); V.pick(8); time.sleep(2.0); V.pick(1); time.sleep(2.0)
    typ('3'); V.key('Enter'); time.sleep(0.8); V.soft(6)
    t0 = time.time(); time.sleep(3.0); V.settle(120, quiet=2.0)
    shot('t08_taken')
    log('TippettLab: D3 and D2 (500 LRs each) were taken and drawn in %.0f s on the Virtual Calculator' % (time.time() - t0))
    V.key('Esc'); time.sleep(3.0); shot('t09_left')


if __name__ == '__main__':
    which = sys.argv[1:] or ['corr', 'dice', 'coin', 'fish', 'tippett']
    if 'corr' in which: game('CorrLab_beta_ver02', 'c', [], 2, '201', '200')
    if 'dice' in which: game('DiceLab_beta_ver02', 'd', [3], 2, '101', '100')
    if 'coin' in which: game('CoinLab_beta_ver02', 'k', [], 1, '101', '100')
    if 'fish' in which: game('FishLab_beta_ver03', 'f', [], 1, '1001', '1000')
    if 'tippett' in which: tippett()
    log('tour ended')
