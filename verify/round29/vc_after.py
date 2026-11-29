# -*- coding: utf-8 -*-
"""vc_after.py -- round 29: the four programs' new boxes on the cloud Virtual Calculator (tools/vc_cloud_v2), each program
run from the Program Catalog from its Checked file (collected before this tour ran anything), and every box captured
into verify/round29/vc_after/, so that what the calculator shows can be set beside verify/round29/vc_before/ and beside
the model (tools/msgbox_fit_v1.py): vc_after_check.py does that from the captures.  The tours of the earlier files,
which the round Checked and toured before it corrected a comment in each (their code is the final files' line for
line), are in vc_after_earlier_files/, with what they saw in vc_after_record_earlier_files.txt there.

    VC=/tmp/vc python3 verify/round29/vc_after.py STAGE        (powerviz, agreelab, dnamixlr, binorm3d)

Each stage begins at Home or in the Program Catalog and ends there.  A step that does not do what it should stops the
tour (vcdrive.must), because keys sent on after a miss go anywhere.  What each step saw (tesseract's reading, spaces
taken out) is printed and added to vc_after_record.txt.

  powerviz   each of the five tests: the test from the opening menu, OK on its form, then Esc on the page; the result's
             box and the box that names what PowerViz stored in Home (round 29 split the one box of six lines in two)
  agreelab   Load a preset, Shrout-Fleiss: 4 judges, and a tap on each of the six ICC rows: what the ICC measures, then
             its F-test (round 29 split them in two boxes)
  dnamixlr   Coancestry theta = 0.000000025 (the value of vc_before/) and 0.0000000099 (one of the longest forms of
             theta, ten decimals), each followed by Load the worked example: its note, which now ends ", as Results
             shows."  (The first file's tour, vc_after_earlier_files/, typed 0.00000000003 for the longest and was shown
             0.000: a theta less than 0.000000001 from a whole thousandth shows as that thousandth, which the note on
             dmThS did not say.  It says so now, and that file was Checked again before this tour.)
  binorm3d   Menu, Frame timing (G1 test): the box of the times, five lines (it needed six)
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc_after') + os.sep
os.makedirs(OUT, exist_ok=True)
STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
REC = open(os.path.join(HERE, 'vc_after_record.txt'), 'a', encoding='utf-8')


def shot(name, say=None):
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    line = '%-9s %-24s %s' % (STAGE, name, (say + ': ' if say else '') + t[:200])
    print(line, flush=True); REC.write(line + '\n'); REC.flush()
    return t


def shot_box(name):
    """a capture of a message box: the text of the box's own region (its background, (232, 241, 246)), which tesseract
    reads far better than the whole screen with the catalog or a page behind it"""
    from PIL import Image
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    im = Image.open(p).convert('RGB')
    pts = [(x, y) for y in range(22, 220) for x in range(0, 320, 2) if im.getpixel((x, y)) == (232, 241, 246)]
    t = ''
    if pts:
        x0, x1 = min(q[0] for q in pts), max(q[0] for q in pts); y0, y1 = min(q[1] for q in pts), max(q[1] for q in pts)
        t = V.ocr(p, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)
    line = '%-9s %-24s box: %s' % (STAGE, name, ' / '.join(s.strip() for s in t.splitlines() if s.strip())[:300])
    print(line, flush=True); REC.write(line + '\n'); REC.flush()
    return V.norm(t)


def press(k, what=None, change=True):
    V.must(V.act(V.key, k, must_change=change) or not change, what or k)


def tap(x, y, what):
    V.must(V.act(V.tap, x, y), what)


def typed(text):
    """digits and a decimal point into the field that is highlighted, then Enter (which closes a form of one field)"""
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)


def wait_for(words, timeout=180.0, step=2.0):
    """capture until tesseract reads one of words (spaces out) on the screen; for a page that takes long to come"""
    t0 = time.time()
    while time.time() - t0 < timeout:
        t = V.norm(V.ocr(V.cap(V.TMP + 'wait.png'), None, 6))
        if any(w in t for w in words):
            V.settle(20)
            return True
        time.sleep(step)
    return False


def start(name):
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program(name), '%s highlighted, and Run' % name)
    V.settle(20)


def end(tag=''):
    """after the program's last box: the Program Catalog shows the returned line in a box of its own (with the "i"
    icon), which OK closes"""
    shot('end' + tag)
    press('Enter', 'OK on the returned line')
    shot('end' + tag + '_ok')


if STAGE == 'powerviz':
    for t in range(1, 6):
        start('PowerViz_beta_ver02')
        m = shot('t%d_menu' % t); V.must('SelectTest' in m, 'the opening menu, Select Test')
        V.must(V.pick(t), 'test %d' % t); shot('t%d_form' % t)
        V.must(V.act(V.soft, 6), 'OK on the form, its values as they stand'); shot('t%d_page' % t)
        press('Esc', 'Esc on the page')
        b1 = shot_box('t%d_box1' % t); V.must('POWER' in b1 or 'effect' in b1, 'the box of the result')
        press('Enter', 'OK on the box of the result')
        b2 = shot_box('t%d_box2' % t); V.must('storeditsresults' in b2, 'the box of what was stored')
        press('Enter', 'OK on the box of what was stored')
        end('_t%d' % t)

elif STAGE == 'agreelab':
    start('AgreeLab_beta_ver02')
    t = shot('welcome'); V.must('AgreeLab' in t, 'the opening page')
    press('Enter', 'Enter on the opening page'); t = shot('menu'); V.must('Loadapreset' in t, 'the menu')
    V.must(V.pick(5), 'Load a preset'); t = shot('presets'); V.must('Shrout' in t, 'the presets')
    V.must(V.pick(7), 'Shrout-Fleiss: 4 judges'); t = shot('icc'); V.must('ICC' in t and 'Shrout' in t, 'the ICC page')
    for row in range(1, 7):
        tap(100, 36 + 19 * (row - 1) + 9, 'a tap on row %d' % row)
        b1 = shot_box('row%d_box1' % row); V.must('ICC' in b1, 'row %d: what the ICC measures' % row)
        press('Enter', 'OK on row %d\'s first box' % row)
        b2 = shot_box('row%d_box2' % row); V.must('Ftest' in b2, 'row %d: its F-test' % row)
        press('Enter', 'OK on row %d\'s second box' % row)
        t = shot('row%d_back' % row); V.must('ICC' in t and 'Shrout' in t, 'back on the ICC page')
    press('Esc', 'Esc on the ICC page'); t = shot('menu_again'); V.must('Loadapreset' in t, 'the menu again')
    V.must(V.pick(9), 'Quit')
    end()

elif STAGE == 'dnamixlr':
    start('DNAMixLR_beta_ver02')
    t = shot('menu'); V.must('Coancestry' in t, 'the menu')
    for k, th in enumerate(('0.000000025', '0.0000000099'), 1):
        V.must(V.pick(3), 'Coancestry theta'); shot('th%d_form' % k)
        typed(th)
        t = shot('th%d_menu' % k); V.must('Coancestry' in t, 'the menu with theta = %s' % th)
        V.must(V.pick(9), 'Load the worked example')
        b = shot_box('th%d_box' % k); V.must('Loaded' in b, 'the note of the worked example')
        press('Enter', 'OK on the note')
        t = shot('th%d_after' % k)
    V.must(V.pick(12), 'Quit')
    end()

elif STAGE == 'binorm3d':
    start('BiNorm3D_beta_ver02')
    shot('open')
    press('Enter', 'Enter on the opening page'); shot('page')
    press('Enter', 'Enter = Menu'); t = shot('menu'); V.must('timing' in t and ('Contour' in t or 'Grid' in t), 'the menu')
    V.must(V.pick(6), 'Frame timing (G1 test)')
    V.must(wait_for(['3-Dframe', '3Dframe', 'Adragfeels']), 'the box of the times')
    b = shot_box('box'); V.must('ms' in b, 'the times')
    press('Enter', 'OK on the box of the times'); shot('after')
    press('Esc', 'Esc = quit')
    end()

else:
    sys.exit(__doc__)
