# -*- coding: utf-8 -*-
"""vc_LRLab.py -- round 34: LRLab beta ver02 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the Program
Catalog from its Checked file, one stage at a time; every screen is captured into verify/round34/vc/, and
verify/round34/vc_record.txt says what was seen.  Round 32's vc_LRLab.py for beta ver01, with three stages more for what
beta ver02 changed: digits (an LR, odds and the page of every number from 10,000 and from 1,000,000 up), far (x 10,000 SDs
from both means, where beta ver01's LR had another fourth digit and beta ver02's is the exact LR's) and cross (two SDs
that differ only in their last digits, where beta ver01's points where the LR is 1 were wrong).

    VC=/tmp/vc python3 verify/round34/vc_LRLab.py STAGE
        start, chart, forms, value, odds (odds_rest), table, every, examples, counted (counted_rest), zero, huge,
        digits, far, cross, help, quit

Each stage after start begins on the measurement's chart of Lucy's eyewitness example (12.5), the way start leaves it,
and ends there, but for quit.  A step that does not do what it should stops the tour (vcdrive.must), because keys sent on
after a miss go anywhere.  LRLab draws no random numbers, so every number on every screen can be set beside the PC
harness's for the same keys: vc_numbers.py does that from the captures.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep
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


def tap(x, y, what):
    V.must(V.act(V.tap, x, y), what)


def typed(text, enter=True):
    """digits, a decimal point and a minus sign (the +/- key's place is not on the driver's list, so a negative
    number is not typed here) into the field that is highlighted, then Enter (which closes a form of one field and
    goes to the next field of a longer one)"""
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    if enter:
        V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)


def ok_form():
    V.must(V.act(V.soft, 6), 'OK on the form'); V.settle(20)


def cancel_form():
    V.must(V.act(V.soft, 5), 'Cancel on the form'); V.settle(20)


def ok_box(what='OK on the box'):
    V.must(V.act(V.key, 'Enter'), what); V.settle(20)


def boxtext(path):
    """the words of a message box alone: the box's inside is the one place on the screen in its fill, RGB(232,241,246),
    so the capture is cut to that fill's extent before tesseract reads it.  Read whole, a refusal over the Program
    Catalog comes back with the catalog's rows between its lines, or not at all (counted_k_above_n, 19:12)"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts: return ''
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)


def refused(t, what):
    """a refusal's box: every refusal ends with the words "nothing was changed", which are looked for, without case, in
    what tesseract read of the whole screen and then, if they are not there, in what it read of the box alone (boxtext)"""
    if 'nothingwas' in t.lower(): return
    V.must('nothingwas' in V.norm(boxtext(OUT + '%s_%s.png' % (STAGE, LAST[0]))).lower(), what)


def on_chart():
    t = V.norm(V.ocr(V.cap(V.TMP + 'pg.png'), None, 6))
    return 'heightsatx' in t


if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('LRLab_beta_ver02'), 'LRLab_beta_ver02 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('welcome')
    V.must('LRLab' in t and 'betaver02' in t, 'the opening page')
    press('Enter', 'a key on the opening page'); time.sleep(1.0); V.settle(25)
    t = shot('chart')
    V.must('x1855cm' in t, 'the chart of Lucy\'s eyewitness example')
elif STAGE == 'chart':
    press('Right', 'Right'); shot('right_1')
    press('Right', 'Right'); shot('right_2')
    press('Left', 'Left'); shot('left_1')
    press('Up', 'Up'); shot('up_10')
    press('Down', 'Down'); press('Down', 'Down'); shot('down_10')
    tap(150, 70, 'a tap on the chart'); shot('tap_150')
    tap(40, 70, 'a tap in the tail'); shot('tap_40')
    tap(30, 70, 'a tap farther out'); shot('tap_30')
    soft(3, 'Value'); shot('value_form'); typed('185.5'); V.settle(25)
    t = shot('back_185_5'); V.must('x1855cm' in t, 'back at 185.5 cm')
elif STAGE == 'forms':
    soft(1, 'Hp'); shot('hp_form')
    typed('10001'); ok_form(); t = shot('hp_refused'); refused(t, 'the refusal of a mean of 10,001'); ok_box()
    soft(1, 'Hp'); typed('9000'); typed('0.05'); ok_form(); t = shot('sd_small'); refused(t, 'an SD too small beside 9,000'); ok_box()
    soft(1, 'Hp'); cancel_form(); t = shot('hp_cancel'); V.must('heightsatx' in t, 'Cancel, back to the chart')
    soft(2, 'Hd'); shot('hd_form'); typed('177.5'); typed('1001'); ok_form(); t = shot('hd_refused'); refused(t, 'the refusal of an SD of 1,001'); ok_box()
    soft(1, 'Hp'); typed('181.6'); typed('9.76'); ok_form(); t = shot('equal_sds')
    soft(6, 'Menu'); V.must(V.pick(5), 'Show every number'); t = shot('every_equal'); ok_box('back from the page of every number')
    soft(1, 'Hp'); typed('181.6'); typed('5.41'); ok_form(); t = shot('lucy_again'); V.must('x1855cm' in t, 'Lucy\'s curves again')
elif STAGE == 'value':
    tap(260, 60, 'a tap on the numbers at the right'); shot('value_form')
    typed('10001'); t = shot('value_refused'); refused(t, 'the refusal of 10,001'); ok_box()
    soft(3, 'Value'); typed('5000'); V.settle(25); t = shot('x_5000')
    soft(3, 'Value'); typed('185.5'); V.settle(25); t = shot('x_back'); V.must('x1855cm' in t, 'back at 185.5 cm')
elif STAGE == 'odds':
    soft(4, 'Odds'); t = shot('ladder'); V.must('Oddsbeforeand' in t, 'the ladder of odds')
    press('Up', 'Up'); shot('up_1'); press('Up', 'Up'); shot('up_2')
    press('Down', 'Down'); press('Down', 'Down'); shot('down_back')
    tap(60, 60, 'a finger high on the ladder'); shot('tap_high')
    tap(60, 190, 'a finger low on the ladder'); shot('tap_low')
    soft(1, 'Prior'); shot('prior_form'); typed('1'); typed('100'); ok_form(); t = shot('typed_1_100')
    soft(1, 'Prior'); typed('0.5'); ok_form(); t = shot('prior_refused'); refused(t, 'the refusal of a = 0.5'); ok_box()
    soft(5, 'Table'); t = shot('table_from_ladder'); V.must('OneLRmany' in t, 'the table'); ok_box('back from the table')
    soft(4, 'Back'); t = shot('back'); V.must('heightsatx' in t, 'Back to the chart')
elif STAGE == 'odds_rest':
    # the odds stage from its refusal on: the first tour stopped there, with the box open, because tesseract read the
    # box's last line, "changed.", after a row of the catalog behind it (29 Nov 2026, 19:08)
    ok_box()
    soft(5, 'Table'); t = shot('table_from_ladder'); V.must('OneLRmany' in t, 'the table'); ok_box('back from the table')
    soft(4, 'Back'); t = shot('back'); V.must('heightsatx' in t, 'Back to the chart')
elif STAGE == 'table':
    soft(5, 'Table'); t = shot('table'); V.must('OneLRmany' in t, 'the table'); ok_box('back from the table')
elif STAGE == 'every':
    soft(6, 'Menu'); t = shot('menu'); V.must(V.pick(5), 'Show every number'); t = shot('every')
    V.must('Everynumber' in t, 'the page of every number'); ok_box('back from the page')
elif STAGE == 'examples':
    for n in range(2, 9):
        soft(6, 'Menu'); V.must(V.pick(6), 'Load an example'); V.must(V.pick(n), 'example %d' % n); time.sleep(0.5); V.settle(25)
        t = shot('example_%d' % n); V.must('Lucy' in t or 'PE' in t, 'example %d' % n)
        if n in (6, 7, 8):
            soft(4, 'Odds'); shot('example_%d_ladder' % n); soft(5, 'Table'); shot('example_%d_table' % n); ok_box('back from the table')
            soft(4, 'Back')
            soft(6, 'Menu'); V.must(V.pick(5), 'Show every number'); shot('example_%d_every' % n); ok_box('back from the page')
    soft(6, 'Menu'); V.must(V.pick(6), 'Load an example'); V.must(V.pick(1), 'the eyewitness again'); time.sleep(0.5); V.settle(25)
    t = shot('example_1'); V.must('x1855cm' in t, 'the eyewitness again')
elif STAGE == 'counted':
    soft(6, 'Menu'); V.must(V.pick(2), 'Counted evidence'); t = shot('counted')
    soft(2, 'Hd'); shot('hd_form'); typed('5'); typed('29'); typed('11880'); typed('2154000'); ok_form(); t = shot('two_parts')
    soft(2, 'Hd'); typed('0'); ok_form(); t = shot('k_refused'); refused(t, 'the refusal of k = 0'); ok_box()
    tap(260, 60, 'a tap on P(E | Hp)'); shot('hp_form'); typed('2'); typed('6'); ok_form(); t = shot('two_of_six')
    soft(1, 'Hp'); typed('7'); ok_form(); t = shot('k_above_n'); refused(t, 'the refusal of k above n'); ok_box()
    soft(6, 'Menu'); V.must(V.pick(1), 'the measurement again'); t = shot('measurement_again'); V.must('x1855cm' in t, 'the chart')
elif STAGE == 'counted_rest':
    # the counted stage from its last refusal on: the first tour stopped there, with the box open, because tesseract
    # read nothing of the box over the Program Catalog (19:12); refused() reads the box alone since then
    ok_box()
    soft(6, 'Menu'); V.must(V.pick(1), 'the measurement again'); t = shot('measurement_again'); V.must('x1855cm' in t, 'the chart')
elif STAGE == 'zero':
    soft(6, 'Menu'); V.must(V.pick(2), 'Counted evidence')
    soft(1, 'Hp'); typed('0'); typed('6'); ok_form(); t = shot('ruled_out')
    # the words "Hp is ruled out by the evidence" stand at the lower right, beside the hint's lines, and tesseract reads
    # them only from that corner alone (the first tour, 19:17, read the whole screen and stopped here)
    V.must('Hpisruledout' in V.norm(V.ocr(OUT + 'zero_ruled_out.png', (140, 40, 180, 170), 6)), 'Hp is ruled out')
    soft(4, 'Odds'); shot('ruled_out_ladder'); soft(5, 'Table'); shot('ruled_out_table'); ok_box('back from the table')
    soft(4, 'Back'); soft(6, 'Menu'); V.must(V.pick(5), 'Show every number'); shot('ruled_out_every'); ok_box('back from the page')
    soft(1, 'Hp'); typed('1'); typed('1'); ok_form()
    soft(6, 'Menu'); V.must(V.pick(1), 'the measurement again'); t = shot('measurement_again'); V.must('x1855cm' in t, 'the chart')
elif STAGE == 'huge':
    soft(1, 'Hp'); typed('0'); typed('0.0001'); ok_form()
    soft(2, 'Hd'); typed('50'); typed('1'); ok_form()
    soft(3, 'Value'); typed('0'); V.settle(25); t = shot('huge_chart')
    soft(4, 'Odds'); t = shot('huge_ladder'); V.must('toolarge' in t, 'too large to draw')
    soft(5, 'Table'); shot('huge_table'); ok_box('back from the table'); soft(4, 'Back')
    soft(6, 'Menu'); V.must(V.pick(5), 'Show every number'); shot('huge_every'); ok_box('back from the page')
    soft(6, 'Menu'); V.must(V.pick(6), 'Load an example'); V.must(V.pick(1), 'the eyewitness again'); time.sleep(0.5); V.settle(25)
    t = shot('lucy_again'); V.must('x1855cm' in t, 'the eyewitness again')
elif STAGE == 'digits':
    # an LR of e^15 = 3,269,017.37: x half an SD from mean_p and 5.5 SDs from mean_d, both SDs 1
    soft(1, 'Hp'); typed('10'); typed('1'); ok_form()
    soft(2, 'Hd'); typed('16'); typed('1'); ok_form()
    soft(3, 'Value'); typed('10.5'); V.settle(25); t = shot('chart_3e6')
    soft(4, 'Odds'); shot('ladder_3e6'); soft(5, 'Table'); shot('table_3e6'); ok_box('back from the table'); soft(4, 'Back')
    soft(6, 'Menu'); V.must(V.pick(5), 'Show every number'); shot('every_3e6'); ok_box('back from the page')
    # an LR of e^12 = 162,754.79 (from 10,000 the big type takes a power of ten, and the page of every number writes it in
    # full below 1,000,000): x = 11, 1 and 5 SDs out
    soft(3, 'Value'); typed('11'); V.settle(25); shot('chart_11')
    soft(6, 'Menu'); V.must(V.pick(5), 'Show every number'); shot('every_11'); ok_box('back from the page')
    soft(6, 'Menu'); V.must(V.pick(6), 'Load an example'); V.must(V.pick(1), 'the eyewitness again'); time.sleep(0.5); V.settle(25)
    t = shot('lucy_again'); V.must('x1855cm' in t, 'the eyewitness again')
elif STAGE == 'far':
    # x 10,000 SDs from both means: Hp a mean of 500 and an SD of 0.7, Hd 4,500 and 0.3; the exact LR at 7,500.0001 is
    # 2.87906068448 (beta ver01 would write 2.877), at 7,500.001 it is 80,223,393.7 (beta ver01: 8.017E7)
    soft(1, 'Hp'); typed('500'); typed('0.7'); ok_form()
    soft(2, 'Hd'); typed('4500'); typed('0.3'); ok_form()
    soft(3, 'Value'); typed('7500.0001'); V.settle(25); t = shot('chart_7500_0001')
    soft(6, 'Menu'); V.must(V.pick(5), 'Show every number'); shot('every_7500_0001'); ok_box('back from the page')
    soft(3, 'Value'); typed('7500.001'); V.settle(25); t = shot('chart_7500_001')
    soft(6, 'Menu'); V.must(V.pick(5), 'Show every number'); shot('every_7500_001'); ok_box('back from the page')
    soft(4, 'Odds'); shot('ladder_7500_001'); soft(4, 'Back')
    soft(6, 'Menu'); V.must(V.pick(6), 'Load an example'); V.must(V.pick(1), 'the eyewitness again'); time.sleep(0.5); V.settle(25)
    t = shot('lucy_again'); V.must('x1855cm' in t, 'the eyewitness again')
elif STAGE == 'cross':
    # two SDs that differ only in their last three digits, and the same mean: the LR is below 1 between two points about
    # 625 cm on either side of the mean, which beta ver01 put 0.7 cm out of place
    soft(1, 'Hp'); typed('5824'); typed('624.922485918'); ok_form()
    soft(2, 'Hd'); typed('5824'); typed('624.922485804'); ok_form()
    t = shot('chart_cross')
    soft(6, 'Menu'); V.must(V.pick(5), 'Show every number'); shot('every_cross'); ok_box('back from the page')
    soft(6, 'Menu'); V.must(V.pick(6), 'Load an example'); V.must(V.pick(1), 'the eyewitness again'); time.sleep(0.5); V.settle(25)
    t = shot('lucy_again'); V.must('x1855cm' in t, 'the eyewitness again')
elif STAGE == 'help':
    soft(6, 'Menu'); V.must(V.pick(7), 'Help')
    for k in range(1, 9):
        t = shot('help_%d' % k); V.must('help%d8' % k in t, 'help page %d' % k)
        press('Enter', 'the next page')
    shot('after_help')
elif STAGE == 'quit':
    soft(6, 'Menu'); V.must(V.pick(8), 'Quit'); time.sleep(1.5); V.settle(20)
    t = shot('returned', 'what LRLab returns')
    V.must('LRLab' in t, 'the returned line')
else:
    sys.exit(__doc__)
