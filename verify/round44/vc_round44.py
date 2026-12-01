# -*- coding: utf-8 -*-
"""vc_round44.py -- round 44: the seven new files on the cloud Virtual Calculator (tools/vc_cloud_v2), each run from the
Program Catalog from its Checked file; every screen is captured into verify/round44/vc/ and the log says what tesseract
read.  Round 43's vc_IDLab.py was the model.

    VC=/tmp/vc python3 verify/round44/vc_round44.py NAME
        LRLab, GlassLab, NetLab, ProfileLab, TippettLab, LineupLab or IDLab

Each stage opens the program (its opening page must say its new version), and then shows every help page, one key
at a time, with the help page's own title read on each (the pages with the Handbook's year are among them).  ProfileLab
also opens the form for theta, whose help line names Weir (2021).  IDLab instead opens the stature page, whose two
curves are the point of its new version, and then its help pages.  Each stage leaves the program with Esc and reads the
returned box.  A step that does not do what it should stops the tour (vcdrive.must).
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.environ.get('R44_VCD', os.path.join(HERE, 'vc')) + os.sep
os.makedirs(OUT, exist_ok=True)
STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
LAST = ['']
# name: (file, help item in the menu, number of help pages, version on the opening page)
PROG = {'LRLab': ('LRLab_beta_ver03', 7, 8, 'betaver03'), 'GlassLab': ('GlassLab_beta_ver02', 6, 9, 'betaver02'),
        'NetLab': ('NetLab_beta_ver02', 7, 10, 'betaver02'), 'ProfileLab': ('ProfileLab_beta_ver02', 6, 8, 'betaver02'),
        'TippettLab': ('TippettLab_beta_ver02', 6, 8, 'betaver02'), 'LineupLab': ('LineupLab_beta_ver02', 6, 8, 'betaver02'),
        'IDLab': ('IDLab_beta_ver02', 5, 12, 'betaver02')}


def shot(name, say=None):
    LAST[0] = name
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    print('%-10s %-14s %s' % (STAGE, name, (say + ': ' if say else '') + t[:170]), flush=True)
    return t


def press(k, what=None, change=True):
    V.must(V.act(V.key, k, must_change=change) or not change, what or k)
    time.sleep(0.6); V.settle(25)


def soft(n, what):
    V.must(V.act(V.soft, n), what)
    time.sleep(0.8); V.settle(25)


def has(t, *words):
    return all(w.lower() in t.lower() for w in words)


f, helpi, npages, ver = PROG[STAGE]
V.must(V.catalog(), 'the Program Catalog')
V.must(V.run_program(f), '%s highlighted, and Run' % f)
time.sleep(2.5); V.settle(25)
t = shot('welcome'); V.must(has(t, STAGE) and has(t, ver), 'the opening page says %s' % ver)
press('Enter', 'a key on the opening page'); time.sleep(1.0); V.settle(25)
t = shot('main')
if STAGE == 'ProfileLab':
    soft(3, 'the soft key for theta'); t = shot('theta_form'); V.must(has(t, 'Weir2021'), 'the form for theta names Weir (2021)')
    press('Esc', 'Esc: the form closes'); t = shot('main_again')
if STAGE == 'IDLab':
    press('Down', 'Down: Age'); press('Down', 'Down: Stature')
    soft(2, 'Detail: Stature'); t = shot('stature'); V.must(has(t, 'Femur476mm', 'ifhim'), 'the stature page, 476 mm')
    press('Esc', 'Esc: back'); t = shot('chart')
press('Enter', 'Enter: the menu')
V.must(V.pick(helpi), 'Help in the menu'); time.sleep(1.0); V.settle(25)
for i in range(1, npages + 1):
    t = shot('help_%d' % i); V.must(has(t, '%shelp%d%d' % (STAGE, i, npages)), 'help page %d of %d' % (i, npages))
    press('Enter', 'the next page')
t = shot('back')
press('Esc', 'Esc: quit'); time.sleep(1.0); t = shot('returned')
V.must(V.act(V.key, 'Enter'), 'OK on the returned box'); time.sleep(0.8); V.settle(25)
print('%-10s DONE' % STAGE, flush=True)
