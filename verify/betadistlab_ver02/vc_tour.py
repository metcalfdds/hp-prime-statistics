#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_tour.py STEPS.txt OUTDIR [FROM_LINE] -- plays a list of steps on the cloud Virtual Calculator and saves its screen where a step says so.

The calculator is open and the program is in its folder, Checked.  One step a line:

    run NAME        the Program Catalog (Shift, 1), the highlight to that program by the arrow keys, Run
    key K           a key of the skin (Enter, Esc, Left, Right, Up, Down); it must change the screen
    soft N          soft key N; it must change the screen
    menu N          item N of the menu that is open
    tap X Y         a tap at that pixel of the calculator's screen
    steps K N       key K, up to N times; it stops at the first press that changes nothing
    softs N K       soft key N, up to K times; it stops at the first press that changes nothing
    num X           types X into the field of the form (~ is the +/- key) and presses Enter
    ok              soft key 6 of the form
    same K          key K, which rightly changes nothing or may change nothing
    shot NAME       waits until the screen is still and saves it as NAME.png

A press can be lost on this calculator (about one in eight where a program waits in a loop), so each press is looked at and sent again when
nothing changed; the tour stops at the first step that did nothing (tools/vc_cloud_v2/vcdrive.py)."""
import os, sys, time
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(REPO, 'tools', 'vc_cloud_v2'))
import vcdrive as V
V.KEYS['Neg'] = (399, 817)
steps = [z.rstrip() for z in open(sys.argv[1], encoding='utf-8')]; out = sys.argv[2]; first = int(sys.argv[3]) if len(sys.argv) > 3 else 1
os.makedirs(out, exist_ok=True); t0 = time.time(); shots = 0
DIG = {'~': 'Neg', '.': 'Dot'}
for i, z in enumerate(steps, 1):
    if i < first or not z or z.startswith('#'): continue
    w = z.split(); c = w[0]
    try:
        if c == 'run':
            V.must(V.catalog(), 'the Program Catalog'); time.sleep(1); V.must(V.run_program(w[1]), 'run ' + w[1]); time.sleep(2); V.settle(timeout=30)
        elif c == 'key': V.must(V.act(V.key, w[1]), z)
        elif c == 'same': V.act(V.key, w[1], must_change=False)
        elif c == 'soft': V.must(V.act(V.soft, int(w[1]), wait=60), z)
        elif c == 'ok': V.must(V.act(V.soft, 6, wait=60), z)
        elif c == 'menu': V.must(V.pick(int(w[1]), wait=60), z)
        elif c == 'tap': V.must(V.act(V.tap, int(w[1]), int(w[2])), z)
        elif c == 'steps':
            for k in range(int(w[2])):
                if not V.act(V.key, w[1], retry=2): print('      %s: press %d changed nothing' % (z, k + 1), flush=True); break
        elif c == 'softs':
            for k in range(int(w[2])):
                if not V.act(V.soft, int(w[1]), retry=2, wait=60): print('      %s: press %d changed nothing' % (z, k + 1), flush=True); break
        elif c == 'num':
            for ch in w[1]: V.must(V.act(V.key, DIG.get(ch, ch), 0.2), z + ' (' + ch + ')')
            V.must(V.act(V.key, 'Enter'), z + ' (Enter)')
        elif c == 'shot': V.settle(timeout=40); V.cap(os.path.join(out, w[1] + '.png')); shots += 1; print('%4d  %-22s %5.0f s' % (i, w[1], time.time() - t0), flush=True)
        else: raise V.TourStop('a step that this script does not know: ' + z)
    except V.TourStop as e:
        V.cap(os.path.join(out, 'STOP.png')); print('STOP at line %d: %s' % (i, e), flush=True); sys.exit(1)
print('done: %d pictures in %.0f s' % (shots, time.time() - t0))
