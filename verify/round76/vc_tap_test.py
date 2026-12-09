#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_tap_test.py -- round 76 (9 Dec 2026): what a tap on a program's name does in the Program Catalog of the Virtual
Calculator, step by step, with a capture and a line of the record for each step.

    1  the Program Catalog as it opens: which row is highlighted
    2  one tap on a name that is NOT highlighted          -> which screen?
    3  Esc                                                -> the catalog again?  which row is highlighted now?
    4  one tap on the name that IS highlighted            -> which screen?
    5  Esc
    6  Enter, with that row highlighted                   -> which screen?
    7  Esc
    8  Run (soft key 6), with that row highlighted        -> the program's own first page?

A screen is called the editor when its soft keys read Cmds, Tmplt, Page, More and Check, and the catalog when its title
reads Program Catalog.  The calculator must be running at its Home screen (tools/vc_cloud_v2/README.md).

    VC=/tmp/vc python3 verify/round76/vc_tap_test.py > verify/round76/vc_record_r76.txt
"""
import datetime, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V

OUT = os.path.join(HERE, 'vc_tap')
os.makedirs(OUT, exist_ok=True)


def now():
    return datetime.datetime.now().strftime('%H:%M:%S')


def look(tag):
    """capture the screen and say what it is: its title, its soft keys, and, in the catalog, the highlighted name"""
    V.settle(15)
    p = V.cap(os.path.join(OUT, tag + '.png'))
    title = V.norm(V.title_text(p))
    keys = V.norm(V.ocr(p, (320, 22, 0, 218), 7))
    kind = 'other'
    hi = ''
    if 'Check' in keys and ('Cmds' in keys or 'Tmplt' in keys or 'Page' in keys):
        kind = 'EDITOR'
    elif 'Catalog' in title:
        kind = 'CATALOG'
        rows, y = V.catalog_state()
        if rows and y is not None:
            hi = min(rows, key=lambda r: abs(r[1] - y))[0].replace(' ', '')
    print('%s  %-22s %-8s title [%s]  soft keys [%s]%s' % (now(), tag, kind, title[:40], keys[:60], ('  highlighted: ' + hi) if hi else ''), flush=True)
    return kind, title, hi


print('vc_tap_test.py, %s' % datetime.datetime.now().strftime('%d %b %Y'))
V.must(V.catalog(), 'the Program Catalog did not open')
kind, title, hi0 = look('1_catalog')
V.must(kind == 'CATALOG' and hi0, 'step 1: no catalog, or no highlighted row')
rows, y0 = V.catalog_state()
others = [r for r in rows if abs(r[1] - y0) > 12 and 'beta' in r[0].replace(' ', '')]
V.must(others, 'step 2: no other row to tap')
target = others[min(2, len(others) - 1)]
print('%s  step 2: one tap on the name in the row at y = %.0f, which reads [%s] and is not highlighted (the highlighted row is at y = %.0f)'
      % (now(), target[1], target[0], y0), flush=True)
V.tap(70, int(round(target[1]))); time.sleep(1.5)
k2, t2, _ = look('2_tap_not_highlighted')
V.key('Esc'); time.sleep(1.5)
k3, t3, hi3 = look('3_esc')
rows, y3 = V.catalog_state()
if k3 == 'CATALOG' and y3 is not None:
    print('%s  step 4: one tap on the highlighted name, in the row at y = %.0f' % (now(), y3), flush=True)
    V.tap(70, int(round(y3))); time.sleep(1.5)
    k4, t4, _ = look('4_tap_highlighted')
    if k4 != 'CATALOG':
        V.key('Esc'); time.sleep(1.5)
    k5, t5, hi5 = look('5_esc')
    print('%s  step 6: Enter, with the row highlighted' % now(), flush=True)
    V.key('Enter'); time.sleep(1.5)
    k6, t6, _ = look('6_enter')
    if k6 != 'CATALOG':
        V.key('Esc'); time.sleep(1.5)
    k7, t7, hi7 = look('7_esc')
    print('%s  step 8: Run (soft key 6), with the row highlighted' % now(), flush=True)
    V.soft(6); time.sleep(4.0)
    k8, t8, _ = look('8_run')
    print('%s  SUMMARY: a tap on a name that is not highlighted -> %s; Esc -> %s, highlighted: %s; a tap on the highlighted name -> %s; '
          'Enter on the highlighted row -> %s; Run -> %s' % (now(), k2, k3, hi3, k4, k6, k8), flush=True)
else:
    print('%s  SUMMARY: a tap on a name that is not highlighted -> %s; Esc -> %s (the test stopped here)' % (now(), k2, k3), flush=True)
