# -*- coding: utf-8 -*-
"""vc_BenfordLab.py -- round 40: BenfordLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round40/vc/ and the
log says what tesseract read.  Round 38's vc_NetLab.py was the model.

    VC=/tmp/vc python3 verify/round40/vc_BenfordLab.py STAGE
        start, nelson, units, every, growth, made, mine, help, quit, seeded

start opens the program on the checks of Arizona v. Nelson; nelson, units and every end there, on the first digit;
growth ends on the growth set; made ends on 200 made-up amounts with the seed 1 (HP's own random numbers, which the
PC harness does not have, so vc_numbers.py checks that page against itself); mine reads whatever D1 holds on this
calculator (it was empty); help and quit begin wherever the stage before left the program.  seeded, a second run from
the Program Catalog, first runs diagnostics/BjSeed_beta1.txt, which puts 23 values into D1, and then reads them with
My values in D1, on every page of every test.  A step that does not do what it should
stops the tour (vcdrive.must), because keys sent on after a miss go anywhere.

Places on the screen (BenfordLab's own): the main chart's bars run from x = 40 to 312, nine of 30.2 pixels for the
first digit, and a tap from y = 28 to 158 picks one; the page that changes the units has its track at y = 180, the
factor f at x = 40 + 272 log10(f).
"""
import os, sys, time, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.environ.get('BJ_VCD', os.path.join(HERE, 'vc')) + os.sep
os.makedirs(OUT, exist_ok=True)
STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
LAST = ['']


def shot(name, say=None):
    LAST[0] = name
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    print('%-8s %-22s %s' % (STAGE, name, (say + ': ' if say else '') + t[:170]), flush=True)
    return t


def press(k, what=None, change=True):
    V.must(V.act(V.key, k, must_change=change) or not change, what or k)


def soft(n, what):
    V.must(V.act(V.soft, n), what)
    time.sleep(0.8); V.settle(25)


def tap(x, y, what):
    V.must(V.act(V.tap, x, y), what)


def menu(n, what):
    soft(6, 'Menu')
    V.must(V.pick(n), what)
    time.sleep(1.0); V.settle(25)


def typed(text, enter=True):
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    if enter:
        V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)
    V.settle(20)


def ok_form():
    V.must(V.act(V.soft, 6), 'OK on the form'); V.settle(20)


def ok_box(what='OK on the box'):
    V.must(V.act(V.key, 'Enter'), what); V.settle(20)


def boxtext(path):
    """the words of a message box alone: the capture cut to the extent of the box's fill, RGB(232,241,246)"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts: return ''
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)


def has(t, *words):
    return all(w.lower() in t.lower() for w in words)


def refused(t, what):
    if has(t, 'nothingwas'): return
    V.must(has(V.norm(boxtext(OUT + '%s_%s.png' % (STAGE, LAST[0]))), 'nothingwas'), what)


def bar(i, n=9):
    return int(40 + (i - 0.5) * 272 / n)


def track(f):
    return 40 + round(272 * math.log10(f))


if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('BenfordLab_beta_ver01'), 'BenfordLab_beta_ver01 highlighted, and Run')
    time.sleep(2.5); V.settle(25)
    t = shot('welcome')
    V.must(has(t, 'BenfordLab') and has(t, 'betaver01'), 'the opening page')
    press('Enter', 'a key on the opening page'); time.sleep(1.5); V.settle(25)
    t = shot('nelson')
    V.must(has(t, 'ArizonavNelson', '12995'), 'Arizona v. Nelson\'s first digits: chi-square 129.95')
elif STAGE == 'nelson':
    tap(bar(8), 100, 'a tap on the bar of 8'); t = shot('bar8'); V.must(has(t, 'Digit8', '693'), 'digit 8: z = 6.93')
    press('Right', 'Right: the bar of 9'); t = shot('bar9'); V.must(has(t, 'Digit9', '743'), 'digit 9: z = 7.43')
    press('Right', 'Right: back to the bar of 1'); t = shot('bar1'); V.must(has(t, 'Digit1', '247'), 'digit 1: z = 2.47')
    soft(2, '2nd'); t = shot('second'); V.must(has(t, 'Seconddigits', '636', '07033'), 'the second digit: 6.36, p = 0.7033')
    soft(3, '1st 2'); t = shot('firsttwo'); V.must(has(t, 'Firsttwodigits', '23994'), 'the first two digits: 239.94')
    press('Left', 'Left: the last bar, 99'); t = shot('bar99'); V.must(has(t, 'Digits99'), 'the bar of 99')
    soft(1, '1st'); t = shot('first'); V.must(has(t, 'Firstdigits', '12995'), 'back to the first digit')
elif STAGE == 'units':
    soft(4, 'Units'); t = shot('units_1'); V.must(has(t, '100', '12995'), 'the factor 1.00, chi-square 129.95')
    press('Right', 'Right: 1.02'); t = shot('units_102'); V.must(has(t, '102'), 'the factor 1.02')
    tap(track(2), 180, 'a tap on the track at 2'); t = shot('units_2'); V.must(has(t, '200'), 'the factor 2.00')
    tap(track(5), 180, 'a tap on the track at 5'); t = shot('units_5'); V.must(has(t, '499') or has(t, '500'), 'the factor near 5')
    press('Left', 'Left: a step back'); t = shot('units_left')
    press('Esc', 'Esc: back to the chart'); t = shot('back'); V.must(has(t, 'Firstdigits', '12995'), 'back on the chart')
elif STAGE == 'every':
    soft(5, 'Every'); t = shot('every_first'); V.must(has(t, 'Everynumber', '692'), 'every number of the first digit (expected 6.92)')
    press('Enter', 'back'); t = shot('back1'); V.must(has(t, 'Firstdigits'), 'back on the chart')
    soft(3, '1st 2'); soft(5, 'Every'); t = shot('every_two_1'); V.must(has(t, 'Everynumber', '1of9'), 'page 1 of 9')
    press('Enter', 'page 2'); t = shot('every_two_2'); V.must(has(t, '2of9'), 'page 2 of 9')
    press('Left', 'page 1 again'); t = shot('every_two_1b'); V.must(has(t, '1of9'), 'page 1 of 9 again')
    press('Esc', 'back'); t = shot('back2'); V.must(has(t, 'Firsttwodigits'), 'back on the chart')
    soft(1, '1st'); t = shot('first'); V.must(has(t, 'Firstdigits', '12995'), 'the first digit again')
elif STAGE == 'growth':
    menu(2, '$100 that grows 7% a year'); t = shot('growth'); V.must(has(t, '201values', '069', 'closeconformity'), 'the growth set: 0.69, close conformity')
    soft(2, '2nd'); t = shot('growth_second'); V.must(has(t, 'Seconddigits', '522'), 'the second digit: 5.22')
    soft(3, '1st 2'); t = shot('growth_firsttwo'); V.must(has(t, 'Firsttwodigits', '18508'), 'the first two digits: 185.08')
    soft(1, '1st'); t = shot('growth_first'); V.must(has(t, 'Firstdigits', '069'), 'the first digit again')
elif STAGE == 'made':
    menu(3, 'Made-up amounts'); t = shot('form'); V.must(has(t, 'Madeupamounts', 'Howmany'), 'the form')
    ok_form(); time.sleep(1.0); V.settle(25); t = shot('made'); V.must(has(t, 'Madeupamounts', '200values'), '200 made-up amounts')
    soft(5, 'Every'); t = shot('made_every'); V.must(has(t, 'Everynumber', 'seed1'), 'every number of the made-up amounts')
    press('Enter', 'back'); t = shot('made_back')
    menu(3, 'Made-up amounts again'); typed('19'); ok_form(); t = shot('refuse_n'); refused(t, 'How many 19 refused'); ok_box()
    t = shot('after_n'); V.must(has(t, 'Madeupamounts', '200values'), 'nothing changed')
    menu(3, 'Made-up amounts again'); press('Down', 'Down: the seed'); typed('10000', enter=False)
    V.must(V.act(V.key, 'Enter'), 'Enter after the seed'); V.settle(20)
    t = shot('refuse_s')
    if not (has(t, 'nothingwas') or has(V.norm(boxtext(OUT + '%s_%s.png' % (STAGE, LAST[0]))), 'nothingwas')):
        ok_form(); t = shot('refuse_s2')
    refused(t, 'seed 10,000 refused'); ok_box()
    t = shot('after_s'); V.must(has(t, 'Madeupamounts', '200values'), 'nothing changed')
    menu(3, 'Made-up amounts again'); press('Esc', 'Esc: Cancel'); t = shot('cancel'); V.must(has(t, 'Madeupamounts', '200values'), 'Cancel changed nothing')
elif STAGE == 'mine':
    menu(4, 'My values in D1'); t = shot('mine')
    if has(t, 'nothingwas') or has(V.norm(boxtext(OUT + '%s_%s.png' % (STAGE, LAST[0]))), 'nothingwas'):
        ok_box(); t = shot('mine_after')
    else:
        soft(5, 'Every'); t = shot('mine_every'); press('Enter', 'back'); t = shot('mine_back')
elif STAGE == 'help':
    menu(7, 'Help')
    for k in range(1, 9):
        t = shot('help_%d' % k); V.must(has(t, 'help%d8' % k), 'help page %d of 8' % k)
        press('Enter', 'the next page' if k < 8 else 'back')
    time.sleep(1.0); V.settle(25); t = shot('back')
elif STAGE == 'quit':
    menu(8, 'Quit'); time.sleep(2.0); V.settle(25)
    p = V.cap(OUT + 'quit_returned.png'); t = V.norm(V.ocr(p, None, 6))
    print('quit     returned               ' + t[:300], flush=True)
    V.must(has(t, 'BenfordLab', 'seeBJVALS') or has(t, 'BenfordLab', 'BJVALS'), 'the returned box')
elif STAGE == 'seeded':
    # diagnostics/BjSeed_beta1.txt (verify/round40/make_bjseed.py) puts 23 values into D1; then BenfordLab reads them
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('BjSeed_beta1'), 'BjSeed_beta1 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('bjseed'); V.must(has(t, 'BjSeedD1') or has(V.norm(boxtext(OUT + 'seeded_bjseed.png')), 'D1holds23values'), 'BjSeed\'s returned line')
    press('Enter', 'OK on the returned box'); time.sleep(1.0); V.settle(25)
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('BenfordLab_beta_ver01'), 'BenfordLab_beta_ver01 highlighted, and Run')
    time.sleep(2.5); V.settle(25)
    t = shot('welcome'); press('Enter', 'a key on the opening page'); time.sleep(1.5); V.settle(25)
    menu(4, 'My values in D1'); t = shot('mine'); V.must(has(t, 'MyvaluesinD1', '20values', '3valuesof0orbelow'), '20 values, 3 left out')
    soft(5, 'Every'); t = shot('mine_every1'); V.must(has(t, 'Everynumber', '20valuesfromD1'), 'every number of the first digit')
    press('Enter', 'back')
    soft(2, '2nd'); t = shot('mine_second'); V.must(has(t, 'Seconddigits'), 'the second digit')
    soft(5, 'Every'); t = shot('mine_every2'); V.must(has(t, 'Everynumber'), 'every number of the second digit')
    press('Enter', 'back')
    soft(3, '1st 2'); t = shot('mine_firsttwo'); V.must(has(t, 'Firsttwodigits'), 'the first two digits')
    soft(5, 'Every')
    for k in range(1, 10):
        t = shot('mine_every3_%d' % k); V.must(has(t, '%dof9' % k), 'page %d of 9' % k)
        press('Enter', 'the next page')
    press('Esc', 'back'); t = shot('mine_back3')
    soft(1, '1st'); soft(4, 'Units'); t = shot('mine_units1'); V.must(has(t, '100'), 'the factor 1.00')
    press('Right', 'Right: 1.02'); t = shot('mine_units2'); V.must(has(t, '102'), 'the factor 1.02')
    press('Esc', 'back'); t = shot('mine_back4')
    menu(8, 'Quit'); time.sleep(2.0); V.settle(25)
    p = V.cap(OUT + 'seeded_quit_returned.png'); t = V.norm(V.ocr(p, None, 6))
    print('seeded   returned               ' + t[:300], flush=True)
else:
    sys.exit(__doc__)
