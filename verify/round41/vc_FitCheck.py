# -*- coding: utf-8 -*-
"""vc_FitCheck.py -- round 41: FitCheck beta ver03 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round41/vc/ and the
log says what tesseract read.  Round 40's vc_BenfordLab.py was the model.

    VC=/tmp/vc python3 verify/round41/vc_FitCheck.py STAGE
        start, darwin, lineup, found, rossi, crimtab, help, quit

start opens the program to its menu; darwin loads Darwin's differences and shows the Q-Q page and the Outlier page with
the first row of soft keys (for the book's Figures A.24 and A.25), and the second row; lineup draws Darwin's lineup and
takes a pick, Hist, Q-Q, New, Show and Why, and goes back to the menu; found draws a new lineup of Darwin's data, finds
the data's plot in the capture (vc_lineup.py: the one plot whose points are the data's, for some scale of the values)
and taps it; rossi draws Rossi's lineup (432 values, whole years, rounded made-up samples), its Why page and its
histograms; crimtab shows the refusal for a sample in bins; help shows the lineup's two help pages; quit leaves and
captures the returned box.  A step that does not do what it should stops the tour (vcdrive.must).

Places on the screen (FitCheck's own): plot j of the lineup is the box from x = 2 + 64 c to 61 + 64 c and from
y = 32 + 40 r to 68 + 40 r, c = (j - 1) mod 5, r = int((j - 1) / 5); its centre is a safe place to tap.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2')); sys.path.insert(0, HERE)
import vcdrive as V  # noqa: E402
OUT = os.environ.get('FC_VCD', os.path.join(HERE, 'vc')) + os.sep
os.makedirs(OUT, exist_ok=True)
STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
LAST = ['']


def strip(path):
    """the soft keys' labels: the strip at y 218 to 239, white on dark, read negated"""
    import subprocess
    tmp = path + '.strip.png'
    subprocess.run(['convert', path, '-crop', '320x22+0+218', '+repage', '-negate', '-filter', 'Lanczos', '-resize', '400%',
                    '-colorspace', 'Gray', tmp])
    r = subprocess.run(['tesseract', tmp, '-', '--psm', '7'], capture_output=True, text=True)
    try: os.remove(tmp)
    except OSError: pass
    return r.stdout.strip()


def shot(name, say=None, x3=False):
    LAST[0] = name
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    if x3:
        V.cap(OUT + '%s_%s_x3.png' % (STAGE, name), x3=True)
    k = strip(p)
    t = V.norm(V.ocr(p, None, 6)) + ' KEYS ' + V.norm(k)
    print('%-8s %-22s %s' % (STAGE, name, (say + ': ' if say else '') + t[:170] + ' | keys: ' + k), flush=True)
    return t


def press(k, what=None, change=True):
    V.must(V.act(V.key, k, must_change=change) or not change, what or k)


def soft(n, what):
    V.must(V.act(V.soft, n), what)
    time.sleep(0.8); V.settle(25)


def tap(x, y, what):
    V.must(V.act(V.tap, x, y), what)
    time.sleep(0.5); V.settle(25)


def pick(n, what):
    V.must(V.pick(n), what)
    time.sleep(1.0); V.settle(25)


def has(t, *words):
    return all(w.lower() in t.lower() for w in words)


def centre(j):
    c, r = (j - 1) % 5, (j - 1) // 5
    return 2 + 64 * c + 30, 32 + 40 * r + 18


def boxtext(path):
    """the words of a message box alone: the capture cut to the extent of the box's fill, RGB(232,241,246)"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts: return ''
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)


def to_menu():
    """from a normality page on either row of soft keys: Esc goes back to the menu"""
    press('Esc', 'Esc: back to the menu'); time.sleep(1.0); V.settle(25)


if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('FitCheck_beta_ver03'), 'FitCheck_beta_ver03 highlighted, and Run')
    time.sleep(2.5); V.settle(25)
    t = shot('welcome', x3=True)
    V.must(has(t, 'FitCheck') and has(t, 'betaver03') and has(t, 'lineupofplots'), 'the opening page names the lineup')
    press('Enter', 'a key on the opening page'); time.sleep(1.5); V.settle(25)
    t = shot('menu'); V.must(has(t, 'goodnessoffit'), 'the menu')
elif STAGE == 'darwin2':
    t = shot('row2', x3=True); V.must(has(t, 'Lineup', 'Menu'), 'the second row: Lineup and Menu')
    soft(6, 'More'); t = shot('row1'); V.must(has(t, 'Outlier'), 'the first row again')
    soft(6, 'More'); t = shot('row2b'); V.must(has(t, 'Lineup'), 'the second row again')
elif STAGE == 'darwin':
    pick(5, 'Normality')
    t = shot('normality_menu'); V.must(has(t, 'Darwin'), 'the Normality menu')
    pick(3, 'Preset: Darwin\'s differences')
    t = shot('source'); press('Enter', 'past the page of notes'); time.sleep(1.0); V.settle(25)
    t = shot('qq', x3=True); V.must(has(t, 'QQDarwin', 'More'), 'the Q-Q page, More in slot 6')
    soft(5, 'Outlier'); t = shot('outlier', x3=True); V.must(has(t, 'Outlier', 'More'), 'the Outlier page')
    soft(1, 'Q-Q'); t = shot('qq_again')
    soft(6, 'More'); t = shot('row2', x3=True); V.must(has(t, 'Lineup', 'Menu'), 'the second row: Lineup and Menu')
    soft(6, 'More'); t = shot('row1'); V.must(has(t, 'Outlier'), 'the first row again')
    soft(6, 'More'); t = shot('row2b'); V.must(has(t, 'Lineup'), 'the second row again')
elif STAGE == 'lineup':
    soft(1, 'Lineup'); time.sleep(1.0); V.settle(25)
    t = shot('lineup', x3=True); V.must(has(t, 'LineupDarwin', 'Whichone'), 'Darwin\'s lineup')
    tap(*centre(1), 'a tap on plot 1'); t = shot('pick1', x3=True)
    V.must(has(t, 'Youpickedplot1'), 'the pick of plot 1 and what it means')
    soft(2, 'Hist'); t = shot('hist', x3=True); V.must(has(t, 'Youpickedplot1'), 'the histograms, the pick kept')
elif STAGE == 'lineup_b':
    soft(1, 'Q-Q'); t = shot('qq_back')
    soft(3, 'New'); time.sleep(0.5); V.settle(25); t = shot('new'); V.must(has(t, 'Whichone'), 'a new lineup, no pick')
    soft(4, 'Show'); t = shot('show', x3=True); V.must(has(t, 'Yourdataareplot', 'redframe'), 'Show: the data\'s plot framed')
    soft(5, 'Why'); t = shot('why', x3=True); V.must(has(t, 'WHYALINEUP', 'standardunits'), 'the Why page')
    V.must(not has(t, 'wholenumbers'), 'no sentence on rounding for Darwin')
    press('Enter', 'back to the lineup'); t = shot('after_why'); V.must(has(t, 'Yourdataareplot'), 'back on the lineup')
    soft(6, 'Back'); t = shot('back'); V.must(has(t, 'QQDarwin', 'Lineup', 'Menu'), 'back on the Q-Q page, the second row')
elif STAGE == 'lineup2':
    press('Enter', 'back to the lineup'); t = shot('after_why'); V.must(has(t, 'Yourdataareplot'), 'back on the lineup')
    soft(6, 'Back'); t = shot('back'); V.must(has(t, 'QQDarwin', 'Lineup', 'Menu'), 'back on the Q-Q page, the second row')
elif STAGE == 'found':
    import vc_lineup as VL
    soft(1, 'Lineup'); time.sleep(1.0); V.settle(25)
    soft(3, 'New'); time.sleep(1.0); V.settle(25)
    t = shot('before'); V.must(has(t, 'Whichone'), 'a new lineup, no pick')
    j = VL.data_plot(OUT + 'found_before.png', 'darwin')
    print('found    the data\'s plot by its points: %s' % j, flush=True)
    V.must(j is not None, 'one plot whose points are the data\'s')
    tap(*centre(j), 'a tap on plot %d' % j); t = shot('pick', x3=True)
    V.must(has(t, 'Youpickedplot%d' % j, 'isyourdata'), 'the data found: red lines')
    soft(6, 'Back'); to_menu(); t = shot('menu'); V.must(has(t, 'goodnessoffit'), 'the menu')
elif STAGE == 'rossi':
    pick(5, 'Normality'); t = shot('normality_menu'); V.must(has(t, 'Thelastsample'), 'the Normality menu with a sample')
    pick(2, 'Preset: Rossi ages'); t = shot('source'); press('Enter', 'past the page of notes'); time.sleep(1.0); V.settle(25)
    t = shot('qq'); V.must(has(t, 'QQRossi'), 'Rossi\'s Q-Q page')
    soft(6, 'More'); soft(1, 'Lineup'); time.sleep(2.0); V.settle(30)
    t = shot('lineup', x3=True); V.must(has(t, 'LineupRossi', 'roundedlikeyours'), 'Rossi\'s lineup, rounded like the data')
    soft(5, 'Why'); t = shot('why'); V.must(has(t, 'wholenumbers'), 'Why: whole numbers')
    press('Enter', 'back to the lineup')
    soft(2, 'Hist'); t = shot('hist', x3=True)
    import vc_lineup as VL
    soft(1, 'Q-Q'); t = shot('qq_lineup')
    j = VL.data_plot(OUT + 'rossi_qq_lineup.png', 'rossi')
    print('rossi    the data\'s plot by its points: %s' % j, flush=True)
    V.must(j is not None, 'one plot whose points are the data\'s')
    tap(*centre(j), 'a tap on plot %d' % j); t = shot('pick', x3=True); V.must(has(t, 'Youpickedplot%d' % j), 'the data found')
    soft(6, 'Back'); to_menu()
elif STAGE == 'crimtab':
    pick(5, 'Normality'); pick(3, 'Preset: crimtab heights'); t = shot('source'); press('Enter', 'past the page of notes')
    time.sleep(1.0); V.settle(25)
    t = shot('qq'); V.must(has(t, 'crimtab'), 'crimtab\'s Q-Q page')
    soft(6, 'More'); soft(1, 'Lineup'); t = shot('refused')
    b = V.norm(boxtext(OUT + 'crimtab_refused.png'))
    print('crimtab  box                    ' + b[:200], flush=True)
    V.must(has(t + b, 'inbins'), 'the refusal for a sample in bins')
    press('Enter', 'OK on the box'); t = shot('after'); V.must(has(t, 'crimtab', 'Lineup'), 'back on the Q-Q page, nothing changed')
    to_menu()
elif STAGE == 'help':
    pick(10, 'Help')
    for k in range(1, 15):
        t = shot('help_%d' % k, x3=(k in (10, 11)))
        V.must(has(t, 'help%d14' % k), 'help page %d of 14' % k)
        press('Enter', 'the next page' if k < 14 else 'back')
    time.sleep(1.0); V.settle(25); t = shot('back')
elif STAGE == 'quit':
    pick(11, 'Quit'); time.sleep(2.0); V.settle(25)
    p = V.cap(OUT + 'quit_returned.png'); V.cap(OUT + 'quit_returned_x3.png', x3=True); t = V.norm(V.ocr(p, None, 6))
    print('quit     returned               ' + t[:300], flush=True)
    V.must(has(t, 'FitCheck'), 'the returned box')
    press('Enter', 'OK on the returned box'); time.sleep(1.0); V.settle(25)
    p = V.cap(OUT + 'quit_catalog.png'); t = V.norm(V.ocr(p, None, 6))
    print('quit     catalog                ' + t[:200], flush=True)
else:
    print('stages: start, darwin, lineup, found, rossi, crimtab, help, quit')
