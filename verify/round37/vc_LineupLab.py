# -*- coding: utf-8 -*-
"""vc_LineupLab.py -- round 37: LineupLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round37/vc/ (or into
the folder that LU_VCD names), and verify/round37/vc_record.txt says what was seen.  Round 36's vc_TippettLab.py was
the model.

    VC=/tmp/vc python3 verify/round37/vc_LineupLab.py STAGE
        start, roc, sure, every, study2, own, help, quit

Each stage after start begins on the ROC curve of the US and UK study at its lowest level of confidence, the way start
leaves it, and ends there, but for quit.  A step that does not do what it should stops the tour (vcdrive.must),
because keys sent on after a miss go anywhere.  LineupLab draws no random numbers, so every number on every screen can
be set beside the PC harness's for the same keys: vc_numbers.py does that from the captures, and its STAGES are these
stages, step for step.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.environ.get('LU_VCD', os.path.join(HERE, 'vc')) + os.sep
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


def typed(text, enter=True):
    """digits into the field that is highlighted, then Enter (which closes a form of one field)"""
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    if enter:
        V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)
    V.settle(20)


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


def on_roc(t):
    return 'culprit' in t and 'Confidenceof' in t


def on_sure(t):
    return 'Guiltysuspects' in t


if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('LineupLab_beta_ver01'), 'LineupLab_beta_ver01 highlighted, and Run')
    time.sleep(2.5); V.settle(25)
    t = shot('welcome')
    V.must('LineupLab' in t and 'betaver01' in t, 'the opening page')
    press('Enter', 'a key on the opening page'); time.sleep(1.5); V.settle(25)
    t = shot('first')
    V.must(on_roc(t) and '0ormore' in t, 'the ROC curve of the US and UK study, at 0 or more')
elif STAGE == 'roc':
    press('Left'); shot('left_1')
    press('Left'); press('Left'); shot('left_3')
    press('Right'); shot('right_1')
    tap(47, 131, 'a tap beside the US point of 90 or more'); t = shot('tap_us90'); V.must('90ormore' in t, 'the rings at 90')
    soft(3, 'Area'); shot('area_off')
    soft(3, 'Area'); shot('area_on')
    for k in range(9): press('Right', 'Right, back to the lowest level')
    t = shot('back'); V.must(on_roc(t) and '0ormore' in t, 'back at 0 or more')
elif STAGE == 'sure':
    soft(2, 'Sure'); t = shot('sure'); V.must(on_sure(t), 'page 2')
    press('Left'); shot('left_1')
    press('Left'); shot('left_2')
    press('Right'); press('Right'); shot('right_2')
    press('Up'); shot('up_1')
    press('Down'); press('Down'); shot('down_2')
    soft(3, 'Each'); shot('each')
    press('Left'); shot('each_left')
    soft(3, 'Groups'); shot('groups')
    soft(4, 'Guilty'); shot('guilty_menu')
    V.must(V.pick(2), 'type a share'); shot('guilty_form')
    typed('37'); t = shot('guilty_37'); V.must(on_sure(t) and '37' in t, 'the shares at 37%')
    soft(4, 'Guilty'); V.must(V.pick(2), 'type a share'); typed('0')
    t = shot('guilty_0_refused'); refused(t, 'the refusal of 0%'); ok_box()
    tap(230, 30, 'a tap on the top of the panel'); V.must(V.pick(1), 'as in the study')
    t = shot('as_in_study'); V.must(on_sure(t) and 'asinthestudy' in t, 'as in the study again')
    press('Esc', 'Esc goes back to the ROC curve'); t = shot('esc'); V.must(on_roc(t), 'back on the ROC curve')
elif STAGE == 'every':
    soft(4, 'Every'); t = shot('every_1'); V.must('Everynumber' in t, 'every number 1/3')
    press('Enter', 'page 2'); t = shot('every_2'); V.must('Everynumber' in t, 'page 2/3')
    press('Enter', 'page 3'); t = shot('every_3'); V.must('Everynumber' in t, 'page 3/3')
    press('Enter', 'back to the chart'); t = shot('back'); V.must(on_roc(t), 'back on the ROC curve')
elif STAGE == 'study2':
    soft(1, 'Data'); V.must(V.pick(2), 'a look-alike suspect'); time.sleep(1.0); V.settle(25)
    t = shot('roc'); V.must(on_roc(t) and 'lookalike' in t, 'the look-alike study')
    press('Left'); press('Left'); shot('left_2')
    soft(2, 'Sure'); t = shot('sure'); V.must(on_sure(t), 'page 2 of the look-alike study')
    soft(3, 'Each'); shot('each')
    soft(5, 'Every'); t = shot('every_1'); V.must('Everynumber' in t, 'every number 1/3')
    press('Enter', 'page 2'); shot('every_2')
    press('Enter', 'page 3'); shot('every_3')
    press('Enter', 'back to page 2'); t = shot('back'); V.must(on_sure(t), 'back on page 2')
    soft(2, 'ROC'); t = shot('roc_again'); V.must(on_roc(t), 'the ROC curve again')
    soft(1, 'Data'); V.must(V.pick(1), 'the US and UK study'); time.sleep(1.0); V.settle(25)
    t = shot('study1'); V.must(on_roc(t) and 'USandUK' in t and '0ormore' in t, 'the US and UK study again')
elif STAGE == 'own':
    soft(1, 'Data'); V.must(V.pick(3), 'your own counts'); shot('kinds')
    V.must(V.pick(1), 'one kind'); shot('levels_form')
    typed('7'); t = shot('d7_refused'); refused(t, 'D7 holds no levels'); ok_box()
    soft(1, 'Data'); V.must(V.pick(3), 'your own counts'); V.must(V.pick(1), 'one kind'); typed('12')
    t = shot('d12_refused'); refused(t, 'there is no D12'); ok_box()
    t = shot('after'); V.must(on_roc(t) and 'USandUK' in t, 'the ROC curve, unchanged')
elif STAGE == 'help':
    soft(5, 'Help')
    for k in range(1, 9):
        t = shot('help_%d' % k); V.must('help%d8' % k in t, 'help page %d' % k)
        press('Enter', 'the next page')
    t = shot('after_help'); V.must(on_roc(t), 'back on the ROC curve')
elif STAGE == 'quit':
    soft(6, 'Menu'); V.must(V.pick(7), 'Quit'); time.sleep(1.5); V.settle(20)
    t = shot('returned', 'what LineupLab returns')
    V.must('LineupLab' in t, 'the returned line')
else:
    sys.exit(__doc__)
