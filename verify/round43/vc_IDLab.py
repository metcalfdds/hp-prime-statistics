# -*- coding: utf-8 -*-
"""vc_IDLab.py -- round 43: IDLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the Program
Catalog from its Checked file, one stage at a time; every screen is captured into verify/round43/vc/ and the log says what
tesseract read.  Round 42's vc_MetaLab.py was the model.

    VC=/tmp/vc python3 verify/round43/vc_IDLab.py STAGE
        start, chart, detail, prior, help, quit, seeded

start opens the program on W. Johnson's case; chart picks pieces with Down, Up and taps, drops and puts back the teeth
with the soft key and with the minus and plus keys, drops four pieces and is refused a fifth, then puts the case back
from the menu; detail opens the page of each of the five pieces and changes the femur, the matches and the sample there,
then puts the case back; prior opens the prior page and changes N with the keys and a tap, ending at 40,479 again; help
shows the twelve help pages; quit leaves the program with Esc and reads the returned line.  seeded, two more runs from
the Program Catalog, first runs diagnostics/IdSeedA_beta1.txt (four LRs in D1) and reads them with My LRs in D1, drops one
and is refused its Detail; then diagnostics/IdSeedZ_beta1.txt (ten LRs of 1E20) and reads them, sets N to one billion on
the prior page, and leaves with Esc.  A step that does not do what it should stops the tour (vcdrive.must), because keys
sent on after a miss go anywhere.

Places on the screen (IDLab's own): the rows of the chart begin at y = 24, MIN(20, IP(132/(k + 1))) pixels apart for k
pieces, and a tap on a row picks that piece; the plots of the stature and prior pages run from x = 40 to 310.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.environ.get('ID_VCD', os.path.join(HERE, 'vc')) + os.sep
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
    time.sleep(0.6); V.settle(25)


def soft(n, what):
    V.must(V.act(V.soft, n), what)
    time.sleep(0.8); V.settle(25)


def tap(x, y, what, change=True):
    V.must(V.act(V.tap, x, y, must_change=change) or not change, what)
    time.sleep(0.6); V.settle(25)


def menu(n, what):
    soft(6, 'Menu')
    V.must(V.pick(n), what)
    time.sleep(1.0); V.settle(25)


def ok_box(what='OK on the box'):
    V.must(V.act(V.key, 'Enter'), what); time.sleep(0.8); V.settle(25)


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


def boxed(t, *words):
    """the words are on the screen, or in the message box read alone"""
    return has(t, *words) or has(V.norm(boxtext(OUT + '%s_%s.png' % (STAGE, LAST[0]))), *words)


def row(k, i):
    p = min(20, 132 // (k + 1))
    return 24 + (i - 1) * p + p // 2


def start_idlab():
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('IDLab_beta_ver01'), 'IDLab_beta_ver01 highlighted, and Run')
    time.sleep(2.5); V.settle(25)
    t = shot('welcome')
    V.must(has(t, 'IDLab') and has(t, 'betaver01'), 'the opening page')
    press('Enter', 'a key on the opening page'); time.sleep(1.0); V.settle(25)


def seed(name, words):
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program(name), '%s highlighted, and Run' % name)
    time.sleep(2.0); V.settle(25)
    t = shot(name.lower()); V.must(boxed(t, *words), '%s\'s returned line' % name)
    press('Enter', 'OK on the returned box'); time.sleep(1.0); V.settle(25)


CASE = 'WJohnsonscase5of5inuse'
if STAGE == 'start':
    start_idlab()
    t = shot('case'); V.must(has(t, CASE, 'Productof5LR316million', '987'), 'the case: 5 of 5, LR 3.16 million, 98.7%')
elif STAGE == 'chart':
    press('Down', 'Down: Age'); t = shot('age'); V.must(has(t, 'Agebothjoints'), 'Age picked')
    press('Up', 'Up: Sex'); t = shot('sex'); V.must(has(t, 'Sexmalebythepelvis'), 'Sex picked')
    press('Up', 'Up: around to Fracture'); t = shot('fracture'); V.must(has(t, 'Fracture258of8147'), 'Fracture picked')
    tap(150, row(5, 4), 'a tap on the row of the teeth'); t = shot('teeth'); V.must(has(t, 'Teeth0of29152'), 'Teeth picked')
    soft(1, 'Drop'); t = shot('drop_teeth'); V.must(has(t, '4of5inuse', 'leftout', 'Productof4LR108'), 'the teeth left out: LR 108')
    soft(1, 'Put in'); t = shot('putin_teeth'); V.must(has(t, CASE), 'the teeth put back')
    press('Minus', 'the minus key: Drop'); t = shot('minus'); V.must(has(t, '4of5inuse'), 'the minus key drops the teeth')
    press('Plus', 'the plus key: Put in'); t = shot('plus'); V.must(has(t, CASE), 'the plus key puts them back')
    for i, nm in ((1, 'Sex'), (2, 'Age'), (3, 'Stature'), (4, 'Teeth')):
        tap(150, row(5, i), 'a tap on %s' % nm); soft(1, 'Drop %s' % nm)
    t = shot('one_left'); V.must(has(t, '1of5inuse'), 'only the fracture left')
    tap(150, row(5, 5), 'a tap on Fracture'); soft(1, 'Drop the last piece'); time.sleep(0.5); t = shot('refuse_drop')
    V.must(boxed(t, 'Atleastonepiece', 'wasnotleftout'), 'the last drop refused')
    ok_box(); t = shot('after_refuse'); V.must(has(t, '1of5inuse'), 'nothing changed')
    menu(1, "W. Johnson's case"); t = shot('case_again'); V.must(has(t, CASE, 'Productof5LR316million'), 'the case put back')
elif STAGE == 'detail':
    soft(2, 'Detail: Sex'); t = shot('sex'); V.must(has(t, 'Sexthe', 'Phenice'), 'the sex page')
    press('Enter', 'back'); press('Down', 'Down: Age')
    soft(2, 'Detail: Age'); t = shot('age'); V.must(has(t, 'Agetwojoints'), 'the age page')
    tap(160, 120, 'a tap: back'); press('Down', 'Down: Stature')
    soft(2, 'Detail: Stature'); t = shot('stature'); V.must(has(t, 'Femur476mm'), 'the stature page, 476 mm')
    press('Right', 'Right: 477 mm'); t = shot('stature477'); V.must(has(t, 'Femur477mm'), '477 mm')
    press('Up', 'Up: 487 mm'); t = shot('stature487'); V.must(has(t, 'Femur487mm'), '487 mm')
    tap(175, 100, 'a tap at 470 mm'); t = shot('stature_tap'); V.must(has(t, 'Femur470mm'), 'a tap sets 470 mm')
    for _ in range(3): press('Up', 'Up')
    t = shot('stature500'); V.must(has(t, 'Femur500mm'), '500 mm')
    press('Esc', 'Esc: back'); t = shot('stature_chart'); V.must(has(t, 'Statureafemur500mmlong'), 'the chart with 500 mm')
    press('Down', 'Down: Teeth'); soft(2, 'Detail: Teeth'); t = shot('teeth'); V.must(has(t, 'Teeththeupperjaw', 'Of29152people0had'), 'the teeth page')
    press('Right', 'Right: 1 match'); t = shot('teeth1'); V.must(has(t, 'Of29152people1had'), '1 match')
    press('Up', 'Up: 11 matches'); t = shot('teeth11'); V.must(has(t, 'Of29152people11had'), '11 matches')
    press('Esc', 'Esc: back'); t = shot('teeth_chart'); V.must(has(t, 'Teeth11of29152'), 'the chart with 11 matches')
    press('Down', 'Down: Fracture'); soft(2, 'Detail: Fracture'); t = shot('fracture'); V.must(has(t, 'Fracturehowcommon'), 'the fracture page')
    press('Down', 'Down: Raunds'); press('Down', 'Down: St. Helen'); t = shot('fracture3')
    press('Esc', 'Esc: back'); t = shot('fracture_chart'); V.must(has(t, 'Fracture6of864'), 'the chart with St. Helen-on-the-Walls')
    menu(1, "W. Johnson's case"); t = shot('case_again'); V.must(has(t, CASE, 'Productof5LR316million'), 'the case put back')
elif STAGE == 'prior':
    soft(3, 'Prior'); t = shot('prior'); V.must(has(t, 'Thepriorandtheposterior', 'N40479'), 'the prior page, N = 40,479')
    press('Right', 'Right: 50,000'); t = shot('n50000'); V.must(has(t, 'N50000'), 'N = 50,000')
    press('Up', 'Up: 2'); t = shot('n2'); V.must(has(t, 'N2prior'), 'N = 2')
    press('Up', 'Up: 40,479'); press('Up', 'Up: 105,847'); t = shot('n105847'); V.must(has(t, 'N105847'), 'N = 105,847')
    tap(310, 100, 'a tap at one billion'); t = shot('n1e9'); V.must(has(t, 'N1000000000'), 'N = one billion')
    tap(160, 100, 'a tap at 10,000'); t = shot('n10000'); V.must(has(t, 'N10000prior'), 'N = 10,000')
    press('Down', 'Down: 105,847'); press('Down', 'Down: 40,479'); t = shot('n40479'); V.must(has(t, 'N40479'), 'N = 40,479 again')
    press('Esc', 'Esc: back'); t = shot('chart'); V.must(has(t, CASE, '987'), 'the chart, 98.7%')
elif STAGE == 'help':
    menu(5, 'Help')
    for i in range(1, 13):
        t = shot('help_%d' % i); V.must(has(t, 'IDLabhelp%d12' % i), 'help page %d of 12' % i)
        press('Enter', 'the next page')
    t = shot('chart'); V.must(has(t, CASE), 'back on the chart')
elif STAGE == 'quit':
    press('Esc', 'Esc: quit'); time.sleep(1.0); t = shot('returned')
    V.must(boxed(t, 'IDLabLR316millionfrom5of5', 'seeIDVALS'), 'the returned line')
    ok_box('OK on the returned box')
elif STAGE == 'seeded':
    seed('IdSeedA_beta1', ('IdSeedAD1holds4LRs',))
    start_idlab()
    menu(2, 'My LRs in D1'); t = shot('mine'); V.must(has(t, 'MyLRsinD14of4inuse'), 'four LRs from D1')
    press('Down', 'Down: LR 2'); press('Down', 'Down: LR 3'); t = shot('lr3'); V.must(has(t, 'LR3ofD10500favorssomeoneelse'), 'LR 3, 0.500')
    soft(1, 'Drop LR 3'); t = shot('drop3'); V.must(has(t, '3of4inuse'), 'LR 3 left out')
    soft(2, 'Detail: refused'); time.sleep(0.5); t = shot('refuse_detail')
    V.must(boxed(t, 'LR3camefromD1', 'nopageofitsown'), 'no page for an LR from D1')
    ok_box(); t = shot('after_refuse'); V.must(has(t, '3of4inuse'), 'nothing changed')
    press('Esc', 'Esc: quit'); time.sleep(1.0); t = shot('returned_a')
    V.must(boxed(t, 'IDLabLR30000from3of4', 'seeIDVALS'), 'the returned line')
    ok_box('OK on the returned box')
    seed('IdSeedZ_beta1', ('IdSeedZD1holds10LRsof1E20',))
    start_idlab()
    menu(2, 'My LRs in D1'); t = shot('mine_z'); V.must(has(t, 'MyLRsinD110of10inuse', 'Productof10LR100E200'), 'ten LRs of 1E20')
    soft(3, 'Prior'); tap(310, 100, 'a tap at one billion'); t = shot('prior_z'); V.must(has(t, 'N1000000000'), 'N = one billion')
    press('Esc', 'Esc: back'); t = shot('chart_z'); V.must(has(t, 'Ifheis1of1000000000'), 'the chart with N = one billion')
    press('Esc', 'Esc: quit'); time.sleep(1.0); t = shot('returned_z')
    V.must(boxed(t, 'IDLabLR100E200from10of10', 'seeIDVALS'), 'the returned line')
    ok_box('OK on the returned box')
else:
    sys.exit('stage?')
print('%s: done' % STAGE)
