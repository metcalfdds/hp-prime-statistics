# -*- coding: utf-8 -*-
"""vc_GlassLab.py -- round 35: GlassLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round35/vc/, and
verify/round35/vc_record.txt says what was seen.  Round 34's vc_LRLab.py was the model.

    VC=/tmp/vc python3 verify/round35/vc_GlassLab.py STAGE
        start, elements, kform, rule, every_e, errors, ri, riforms, ridata, examples, help, quit

Each stage after start begins on the first page, the match interval of the Handbook's Table 18.1 under ASTM E2330's
rule, the way start leaves it, and ends there, but for quit.  A step that does not do what it should stops the tour
(vcdrive.must), because keys sent on after a miss go anywhere.  GlassLab draws no random numbers, so every number on
every screen can be set beside the PC harness's for the same keys: vc_numbers.py does that from the captures.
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
    """digits and a decimal point into the field that is highlighted, then Enter (which closes a form of one field
    and goes to the next field of a longer one)"""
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


def on_first():
    t = V.norm(V.ocr(V.cap(V.TMP + 'pg.png'), None, 6))
    return 'SDused' in t


def back_to_first():
    """Menu, the match interval, and the rule of ASTM E2330 again, with Table 18.1 (the first example)"""
    soft(6, 'Menu'); V.must(V.pick(5), 'Load an example'); V.must(V.pick(1), 'Table 18.1'); time.sleep(0.5); V.settle(25)
    t = shot('first_again'); V.must('SDused' in t and 'distinguishable' in t, 'the first page again')


if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('GlassLab_beta_ver01'), 'GlassLab_beta_ver01 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('welcome')
    V.must('GlassLab' in t and 'betaver01' in t, 'the opening page')
    press('Enter', 'a key on the opening page'); time.sleep(1.0); V.settle(25)
    t = shot('first')
    V.must('SDused' in t, 'the match interval of Table 18.1')
elif STAGE == 'elements':
    press('Right', 'Right'); shot('right_1')
    press('Up', 'Up'); shot('up_1')
    press('Left', 'Left'); shot('left_1')
    press('Down', 'Down'); press('Down', 'Down'); shot('down_2')
    tap(170, 80, 'a tap at about 6.8 SDs'); shot('tap_170')
    tap(150, 80, 'a tap at about 4.3 SDs'); shot('tap_150')
    tap(120, 80, 'a tap near the mean (k = 0.5)'); shot('tap_120')
    back_to_first()
elif STAGE == 'kform':
    soft(1, 'k'); shot('k_form')
    typed('10.5'); t = shot('k_refused'); refused(t, 'the refusal of k = 10.5'); ok_box()
    tap(230, 34, 'a tap on k'); shot('k_form_tap'); typed('5.25'); V.settle(25); t = shot('k_5_25')
    soft(1, 'k'); cancel_form(); t = shot('k_cancel'); V.must('SDused' in t, 'Cancel, back to the page')
    back_to_first()
elif STAGE == 'rule':
    soft(2, 'Rule'); shot('rule_menu'); V.must(V.pick(2), 'E2926'); time.sleep(0.5); V.settle(25); t = shot('e2926')
    soft(2, 'Rule'); V.must(V.pick(4), 'your own k, the SD as measured'); time.sleep(0.5); V.settle(25); t = shot('own_sd')
    soft(2, 'Rule'); V.must(V.pick(3), 'your own k, at least 3%'); time.sleep(0.5); V.settle(25); t = shot('own_3')
    soft(2, 'Rule'); V.must(V.pick(1), 'E2330'); time.sleep(0.5); V.settle(25); t = shot('e2330')
    V.must('distinguishable' in t, 'E2330 again')
elif STAGE == 'every_e':
    soft(5, 'Every'); t = shot('every_1'); V.must('Everynumber' in t, 'the page of every number 1/2')
    press('Enter', 'the next page'); t = shot('every_2'); V.must('Everynumber' in t, 'page 2/2')
    press('Enter', 'back to the chart'); t = shot('back'); V.must('SDused' in t, 'back')
elif STAGE == 'errors':
    soft(4, 'Errors'); t = shot('errors'); V.must('Howoften' in t, 'the page of errors')
    press('Right', 'Right'); shot('right_1')
    press('Up', 'Up'); shot('up_10')
    tap(100, 90, 'a tap on the chart'); shot('tap_100')
    soft(1, 'Set'); shot('set_form'); typed('31'); ok_form(); t = shot('r_refused'); refused(t, 'the refusal of r = 31'); ok_box()
    soft(1, 'Set'); typed('9'); typed('2'); typed('14'); ok_form(); t = shot('r9_2_14')
    soft(5, 'Every'); shot('every_9'); press('Enter', 'back from the page')
    soft(1, 'Set'); typed('3'); typed('4'); typed('10'); ok_form(); t = shot('r3_4_10')
    soft(2, 'Rule'); V.must(V.pick(2), 'E2926'); time.sleep(0.5); V.settle(25); t = shot('errors_e2926')
    soft(5, 'Every'); shot('every_e2926'); press('Enter', 'back from the page')
    soft(2, 'Rule'); V.must(V.pick(1), 'E2330'); time.sleep(0.5); V.settle(25); t = shot('errors_e2330')
    soft(3, 'Back'); t = shot('back'); V.must('SDused' in t, 'Back to the match interval')
elif STAGE == 'ri':
    soft(6, 'Menu'); V.must(V.pick(2), 'the refractive index'); time.sleep(0.5); V.settle(25)
    t = shot('ri'); V.must('Widthofthebumps' in t, 'the refractive index page')
    press('Up', 'Up'); shot('up_1')
    press('Down', 'Down'); press('Down', 'Down'); shot('down_2')
    press('Right', 'Right'); shot('right_1')
    press('Left', 'Left'); shot('left_1')
    tap(77, 80, 'a tap on the chart near the window'); shot('tap_77')
    tap(150, 170, 'a tap on the slider'); shot('slider_150')
    tap(40, 170, 'a tap low on the slider'); shot('slider_40')
    soft(5, 'Every'); t = shot('every'); V.must('Everynumber' in t, 'the page of every number'); press('Enter', 'back from the page')
    back_to_first()
elif STAGE == 'riforms':
    soft(6, 'Menu'); V.must(V.pick(2), 'the refractive index'); time.sleep(0.5); V.settle(25)
    soft(1, 'Window'); shot('window_form'); typed('10001'); ok_form(); t = shot('mean_refused'); refused(t, 'the refusal of 10,001'); ok_box()
    soft(1, 'Window'); typed('1.52'); typed('4'); typed('0.00005'); ok_form(); t = shot('window_typed')
    soft(2, 'Found'); shot('found_form'); typed('1.52003'); typed('2'); ok_form(); t = shot('found_typed')
    soft(3, 'Width'); shot('width_form'); typed('0.12'); V.settle(25); t = shot('width_typed')
    soft(3, 'Width'); typed('11'); t = shot('width_refused'); refused(t, 'the refusal of 11'); ok_box()
    soft(5, 'Every'); shot('every_typed'); press('Enter', 'back from the page')
    back_to_first()
elif STAGE == 'ridata':
    soft(6, 'Menu'); V.must(V.pick(2), 'the refractive index'); time.sleep(0.5); V.settle(25)
    soft(4, 'Data'); shot('data_menu'); V.must(V.pick(3), 'Lucy\'s three values'); time.sleep(0.5); V.settle(25); t = shot('lucy')
    soft(5, 'Every'); shot('lucy_every'); press('Enter', 'back from the page')
    soft(4, 'Data'); V.must(V.pick(2), 'a list of yours'); shot('list_form'); typed('7'); time.sleep(0.5); t = shot('list_refused')
    refused(t, 'D7 has no values'); ok_box()
    soft(4, 'Data'); V.must(V.pick(1), 'Lambert and Evett'); time.sleep(0.5); V.settle(25); t = shot('lambert_evett')
    back_to_first()
elif STAGE == 'examples':
    for n in range(1, 8):
        soft(6, 'Menu'); V.must(V.pick(5), 'Load an example'); V.must(V.pick(n), 'example %d' % n); time.sleep(0.8); V.settle(25)
        t = shot('example_%d' % n)
        if n in (2, 3, 4, 5, 6, 7):
            soft(5, 'Every'); shot('example_%d_every' % n); press('Enter', 'back from the page')
    back_to_first()
elif STAGE == 'help':
    soft(6, 'Menu'); V.must(V.pick(6), 'Help')
    for k in range(1, 10):
        t = shot('help_%d' % k); V.must('help%d9' % k in t, 'help page %d' % k)
        press('Enter', 'the next page')
    shot('after_help')
elif STAGE == 'quit':
    soft(6, 'Menu'); V.must(V.pick(7), 'Quit'); time.sleep(1.5); V.settle(20)
    t = shot('returned', 'what GlassLab returns')
    V.must('GlassLab' in t, 'the returned line')
else:
    sys.exit(__doc__)
