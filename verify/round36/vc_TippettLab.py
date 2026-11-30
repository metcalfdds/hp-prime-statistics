# -*- coding: utf-8 -*-
"""vc_TippettLab.py -- round 36: TippettLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from
the Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round36/vc/
(or into the folder that TP_VCD names), and verify/round36/vc_record.txt says what was seen.  Round 35's
vc_GlassLab.py was the model.

    VC=/tmp/vc python3 verify/round36/vc_TippettLab.py STAGE
        start, line, views, lineform, cost, adjust, examples, lists, help, quit

Each stage after start begins on the Tippett plot of practice set 1 with the red line at LR = 1, the way start
leaves it, and ends there, but for quit.  A step that does not do what it should stops the tour (vcdrive.must),
because keys sent on after a miss go anywhere.  TippettLab draws no random numbers, so every number on every screen
can be set beside the PC harness's for the same keys: vc_numbers.py does that from the captures.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.environ.get('TP_VCD', os.path.join(HERE, 'vc')) + os.sep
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
    """digits and a decimal point into the field that is highlighted, then Enter (which closes a form of one field
    and goes to the next field of a longer one)"""
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    if enter:
        V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)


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


def refused(t, what):
    """a refusal's box: every refusal says that nothing was changed, which is looked for in what tesseract read of the
    whole screen and then, if it is not there, in what it read of the box alone"""
    if 'nothingwas' in t.lower(): return
    V.must('nothingwas' in V.norm(boxtext(OUT + '%s_%s.png' % (STAGE, LAST[0]))).lower(), what)


def on_tippett(t):
    return 'Misleading' in t


def back_to_first():
    """practice set 1 again, which puts the shift and the stretch back to 0 and 1, and the red line at LR = 1"""
    soft(1, 'Data'); V.must(V.pick(1), 'practice set 1'); time.sleep(0.8); V.settle(25)
    tap(230, 30, 'a tap on LR = at the right'); typed('1'); V.settle(25)
    t = shot('first_again'); V.must(on_tippett(t) and 'set1' in t, 'the Tippett plot of practice set 1 again')


if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('TippettLab_beta_ver01'), 'TippettLab_beta_ver01 highlighted, and Run')
    time.sleep(2.5); V.settle(25)
    t = shot('welcome')
    V.must('TippettLab' in t and 'betaver01' in t, 'the opening page')
    press('Enter', 'a key on the opening page'); time.sleep(1.5); V.settle(25)
    t = shot('first')
    V.must(on_tippett(t), 'the Tippett plot of practice set 1')
elif STAGE == 'line':
    press('Right', 'Right'); shot('right_1')
    press('Up', 'Up'); shot('up_1')
    press('Left', 'Left'); shot('left_1')
    press('Down', 'Down'); press('Down', 'Down'); shot('down_2')
    tap(150, 90, 'a tap on the chart at x = 150'); shot('tap_150')
    tap(60, 90, 'a tap on the chart at x = 60'); shot('tap_60')
    back_to_first()
elif STAGE == 'views':
    soft(4, 'Style'); time.sleep(0.8); V.settle(25); shot('morrison')
    soft(3, 'Bars'); time.sleep(0.8); V.settle(25); shot('bars_morrison')
    soft(4, 'Style'); time.sleep(0.8); V.settle(25); shot('bars')
    press('Right', 'Right'); press('Right', 'Right'); shot('bars_right_2')
    soft(3, 'Curves'); time.sleep(0.8); V.settle(25); t = shot('curves')
    V.must(on_tippett(t), 'the curves again')
    back_to_first()
elif STAGE == 'lineform':
    tap(230, 30, 'a tap on LR = at the right'); shot('form')
    typed('1000'); V.settle(25); shot('lr_1000')
    tap(230, 30, 'a tap on LR ='); typed('10000000'); t = shot('lr_refused'); refused(t, 'the refusal of 10,000,000'); ok_box()
    tap(230, 30, 'a tap on LR ='); typed('0'); t = shot('zero_refused'); refused(t, 'the refusal of 0'); ok_box()
    back_to_first()
elif STAGE == 'cost':
    soft(5, 'Cost'); time.sleep(0.8); V.settle(25); t = shot('cost'); V.must('Average' in t, 'the cost page')
    press('Right', 'Right'); press('Right', 'Right'); press('Right', 'Right'); shot('right_3')
    tap(80, 90, 'a tap on the chart at x = 80'); shot('tap_80')
    press('Up', 'Up'); press('Up', 'Up'); press('Up', 'Up'); shot('up_3')
    soft(4, 'Every'); t = shot('every_1'); V.must('Everynumber' in t, 'the page of every number 1/2')
    press('Enter', 'the next page'); t = shot('every_2'); V.must('Everynumber' in t, 'page 2/2')
    press('Enter', 'back to the chart'); t = shot('back'); V.must('Average' in t, 'back on the cost page')
    press('Esc', 'Esc goes back to the Tippett plot'); t = shot('esc'); V.must(on_tippett(t), 'Esc back to the Tippett plot')
    back_to_first()
elif STAGE == 'adjust':
    soft(2, 'Adjust'); shot('menu')
    V.must(V.pick(1), 'type a shift and a stretch'); shot('form')
    typed('1'); typed('2'); ok_form(); t = shot('shift1_stretch2')
    soft(5, 'Cost'); time.sleep(0.8); V.settle(25); shot('shift1_stretch2_cost')
    soft(2, 'Adjust'); V.must(V.pick(2), 'calibrate'); time.sleep(1.0); V.settle(25); shot('calibrated_cost')
    soft(4, 'Every'); shot('calibrated_every_1'); press('Enter', 'page 2'); shot('calibrated_every_2'); press('Enter', 'back')
    soft(5, 'Tippett'); time.sleep(0.8); V.settle(25); shot('calibrated')
    soft(2, 'Adjust'); V.must(V.pick(3), 'back to the LRs as they were'); time.sleep(0.8); V.settle(25); shot('as_given')
    soft(2, 'Adjust'); V.must(V.pick(1), 'the form again'); typed('6'); typed('1'); ok_form()
    t = shot('shift_refused'); refused(t, 'the refusal of a shift of 6'); ok_box()
    back_to_first()
elif STAGE == 'examples':
    for n in range(1, 8):
        soft(1, 'Data'); V.must(V.pick(n), 'practice set %d' % n); time.sleep(1.0); V.settle(25)
        t = shot('set_%d' % n)
        if n in (2, 3, 4, 5, 6, 7):
            soft(5, 'Cost'); time.sleep(0.8); V.settle(25); shot('set_%d_cost' % n)
            soft(4, 'Every'); shot('set_%d_every_1' % n); press('Enter', 'page 2'); shot('set_%d_every_2' % n)
            press('Enter', 'back to the cost page')
            soft(5, 'Tippett'); time.sleep(0.8); V.settle(25)
        if n in (6, 7):
            soft(2, 'Adjust'); V.must(V.pick(2), 'calibrate'); time.sleep(1.0)
            t = shot('set_%d_calibrate' % n); refused(t, 'the refusal to calibrate set %d' % n); ok_box()
    back_to_first()
elif STAGE == 'lists':
    soft(1, 'Data'); V.must(V.pick(8), 'your two lists'); shot('kinds')
    V.must(V.pick(1), 'likelihood ratios'); shot('form')
    typed('7'); typed('8'); ok_form(); t = shot('empty_refused'); refused(t, 'D7 and D8 have no values'); ok_box()
    soft(1, 'Data'); V.must(V.pick(8), 'your two lists'); V.must(V.pick(2), 'their logarithms')
    typed('12'); typed('1'); ok_form(); t = shot('d12_refused'); refused(t, 'there is no D12'); ok_box()
    t = shot('after'); V.must(on_tippett(t), 'the Tippett plot, unchanged')
elif STAGE == 'help':
    soft(6, 'Menu'); shot('menu'); V.must(V.pick(6), 'Help')
    for k in range(1, 9):
        t = shot('help_%d' % k); V.must('help%d8' % k in t, 'help page %d' % k)
        press('Enter', 'the next page')
    shot('after_help')
elif STAGE == 'quit':
    soft(6, 'Menu'); V.must(V.pick(7), 'Quit'); time.sleep(1.5); V.settle(20)
    t = shot('returned', 'what TippettLab returns')
    V.must('TippettLab' in t, 'the returned line')
else:
    sys.exit(__doc__)
