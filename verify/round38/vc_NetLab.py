# -*- coding: utf-8 -*-
"""vc_NetLab.py -- round 38: NetLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round38/vc/ (or into
the folder that NW_VCD names), and verify/round38/vc_record.txt says what was seen.  Round 37's vc_LineupLab.py was
the model.

    VC=/tmp/vc python3 verify/round38/vc_NetLab.py STAGE
        start, cab, steps, every, tables, dna, help, quit

start leaves the hit-and-run cab's network with nothing known; cab ends with the eyewitness's "blue" and the paint
flake's "blue" known, which steps and every use and leave as they are; tables begins by forgetting them and ends on
the cab's network again, with the Handbook's tables and nothing known; dna ends on the DNA network with numbers of the
tour's own; help and quit begin wherever the stage before left the program.  A step that does not do what it should
stops the tour (vcdrive.must), because keys sent on after a miss go anywhere.  NetLab draws no random numbers, so
every number on every screen can be set beside the PC harness's for the same keys: vc_numbers.py does that from the
captures, and its STAGES are these stages, step for step.

Places on the screen (NetLab's own, nwBox and nwTables): a box is 85 pixels wide and 53 high; a tap 13 to 32 pixels
below its top is its upper state, and one 33 or more below, its lower state.  The cab's boxes stand at (4, 72), (117,
72), (230, 30) and (230, 110), the DNA network's at (4, 72), (117, 72) and (230, 72).  On the page of the tables, the
cab's tables begin at y = 30, 48, 90 and 132, the DNA network's at 30, 48 and 90.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.environ.get('NW_VCD', os.path.join(HERE, 'vc')) + os.sep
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
    """digits and a decimal point into the field that is highlighted, then Enter (which closes a form of one field
    and goes on to the next field of a longer one)"""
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


def refused(t, what):
    """a refusal's box: every refusal says that nothing was changed, which is looked for in what tesseract read of the
    whole screen and then, if it is not there, in what it read of the box alone"""
    if has(t, 'nothingwas'): return
    V.must(has(V.norm(boxtext(OUT + '%s_%s.png' % (STAGE, LAST[0]))), 'nothingwas'), what)


def has(t, *words):
    """every word is in what tesseract read, letters and digits only, in either case (it read "TapaState" for "Tap a
    state" on the first tour)"""
    return all(w.lower() in t.lower() for w in words)


def on_net(t, which='cab'):
    """the network's page: its title line says "tap what is known" after the network's name"""
    return has(t, 'tapwhatisknown', 'hitandruncab' if which == 'cab' else 'reportedDNAmatch')


if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('NetLab_beta_ver01'), 'NetLab_beta_ver01 highlighted, and Run')
    time.sleep(2.5); V.settle(25)
    t = shot('welcome')
    V.must(has(t, 'NetLab') and has(t, 'betaver01'), 'the opening page')
    press('Enter', 'a key on the opening page'); time.sleep(1.5); V.settle(25)
    t = shot('cab')
    V.must(on_net(t) and has(t, '380'), 'the cab\'s network, nothing known: blue 38.0%')
elif STAGE == 'cab':
    tap(272, 73, 'a tap on blue in Eye witness says'); t = shot('witness_blue'); V.must(has(t, '682'), 'blue 68.2%')
    tap(272, 153, 'a tap on blue in Paint flake'); t = shot('flake_blue'); V.must(has(t, '951'), 'blue 95.1%')
    tap(272, 153, 'the same tap again'); t = shot('flake_forgot'); V.must(has(t, '682'), 'back to 68.2%')
    tap(150, 8, 'a tap on the title'); t = shot('tap_title'); V.must(has(t, 'Tapastate'), 'the note to tap a state')
    tap(160, 78, 'a tap on the name of Cab color'); shot('name_tap')
    press('Right', 'Right: the next box'); shot('right')
    press('Up', 'Up: white in place of blue'); shot('up_white')
    press('Up', 'Up again: forgotten'); shot('up_again')
    press('Down', 'Down: blue again'); t = shot('down_blue'); V.must(has(t, '682'), 'blue 68.2% again')
    press('Left'); press('Left'); press('Left', 'Left from the first box'); shot('left_wrap')
    press('Down', 'Down: the flake blue'); t = shot('down_flake'); V.must(has(t, '951'), 'blue 95.1% again')
elif STAGE == 'steps':
    soft(2, 'Steps'); t = shot('steps'); V.must(has(t, 'Stepbystep'), 'the page of steps')
    press('Enter', 'back'); t = shot('back'); V.must(on_net(t) and has(t, '951'), 'back on the network')
elif STAGE == 'every':
    soft(4, 'Every'); t = shot('every_1'); V.must(has(t, 'Everynumber13'), 'every number 1/3')
    press('Enter', 'page 2'); t = shot('every_2'); V.must(has(t, 'Everynumber23'), 'every number 2/3')
    press('Enter', 'page 3'); t = shot('every_3'); V.must(has(t, 'Everynumber33'), 'every number 3/3')
    press('Enter', 'back to the network'); t = shot('back'); V.must(on_net(t) and has(t, '951'), 'back on the network')
elif STAGE == 'tables':
    soft(1, 'Forget'); t = shot('forget'); V.must(has(t, 'Nothingisknownnow'), 'the note that nothing is known')
    tap(272, 73, 'a tap on blue in Eye witness says'); t = shot('witness'); V.must(has(t, '682'), 'blue 68.2%')
    soft(3, 'Tables'); t = shot('tables'); V.must(has(t, 'Thetablesofchances'), 'the tables')
    tap(100, 35, 'a tap on the fleet\'s table'); shot('fleet_form')
    typed('0.5'); t = shot('tables_05'); V.must(has(t, 'Thetablesofchances'), 'the tables, with the fleet at 0.5')
    press('Enter', 'back to the network'); t = shot('witness_05'); V.must(on_net(t) and has(t, '778'), 'blue 77.8%')
    soft(3, 'Tables'); tap(100, 66, 'a tap on the table of Cab color'); shot('cab_form')
    typed('2'); ok_form(); t = shot('cab_refused'); refused(t, 'the refusal of a chance of 2'); ok_box()
    t = shot('tables_after'); V.must(has(t, 'Thetablesofchances'), 'the tables again')
    tap(100, 66, 'the table of Cab color again'); press('Esc', 'Cancel on the form'); V.settle(20)
    t = shot('tables_cancel'); V.must(has(t, 'Thetablesofchances'), 'the tables after Cancel')
    press('Enter', 'back to the network'); t = shot('network_after'); V.must(on_net(t) and has(t, '778'), 'blue 77.8%, unchanged')
    soft(6, 'Menu'); V.must(V.pick(1), 'Another network'); shot('which_menu')
    V.must(V.pick(1), 'the hit-and-run cab'); time.sleep(0.8); V.settle(25)
    t = shot('cab_again'); V.must(on_net(t) and has(t, '380'), 'the cab\'s network again, nothing known')
elif STAGE == 'dna':
    soft(6, 'Menu'); V.must(V.pick(2), 'A row of Table 13.8'); shot('rows_menu')
    V.must(V.pick(1), 'row 1'); time.sleep(0.8); V.settle(25)
    t = shot('row1'); V.must(on_net(t, 'dna') and has(t, 'Row1ofTable138'), 'the DNA network at row 1')
    tap(160, 115, 'a tap on no in Profiles match'); t = shot('no_refused'); refused(t, 'the refusal of profiles that differ'); ok_box()
    t = shot('row1_after'); V.must(on_net(t, 'dna') and has(t, 'Row1ofTable138'), 'row 1, unchanged')
    soft(6, 'Menu'); V.must(V.pick(2), 'A row of Table 13.8'); V.must(V.pick(2), 'row 2'); time.sleep(0.8); V.settle(25)
    t = shot('row2'); V.must(on_net(t, 'dna') and has(t, 'Row2ofTable138'), 'the DNA network at row 2')
    soft(2, 'Steps'); t = shot('steps_row2'); V.must(has(t, 'Stepbystep'), 'the page of steps')
    press('Enter', 'back'); shot('back_row2')
    tap(160, 95, 'a tap on yes in Profiles match'); shot('profiles_yes')
    soft(2, 'Steps'); t = shot('steps_chain'); V.must(has(t, 'Stepbystep'), 'the page of steps, the report and then the profiles')
    press('Enter', 'back'); shot('back_chain')
    soft(4, 'Every'); t = shot('every_1'); V.must(has(t, 'Everynumber12'), 'every number 1/2')
    press('Enter', 'page 2'); t = shot('every_2'); V.must(has(t, 'Everynumber22'), 'every number 2/2')
    press('Enter', 'back to the network'); shot('back_every')
    soft(3, 'Tables'); t = shot('tables'); V.must(has(t, 'Thetablesofchances'), 'the tables of the DNA network')
    tap(100, 108, 'a tap on the table of Match reported'); shot('fpp_form')
    typed('1'); typed('0.01'); ok_form(); t = shot('tables_own'); V.must(has(t, 'Thetablesofchances'), 'the tables with an FPP of 0.01')
    press('Enter', 'back to the network'); t = shot('own'); V.must(on_net(t, 'dna') and has(t, 'Yourownnumbers'), 'your own numbers')
elif STAGE == 'help':
    soft(5, 'Help')
    for k in range(1, 11):
        t = shot('help_%d' % k); V.must(has(t, 'help%d10' % k), 'help page %d' % k)
        press('Enter', 'the next page')
    t = shot('after_help'); V.must(has(t, 'tapwhatisknown'), 'back on the network')
elif STAGE == 'quit':
    soft(6, 'Menu'); V.must(V.pick(8), 'Quit'); time.sleep(1.5); V.settle(20)
    t = shot('returned', 'what NetLab returns')
    V.must(has(t, 'NetLab'), 'the returned line')
else:
    sys.exit(__doc__)
