#!/usr/bin/env python3
"""vc_explore.py NAME STEP... -- run a program on the cloud Virtual Calculator and print what each step shows (OCR).
Steps: E = Enter, X = Esc, D U L R = the arrow keys, sN = soft key N, pN = pick menu item N, tX,Y = a tap, cNAME = capture to vc/NAME.png, w = wait 3 s.
With NAME "-" the program is not started (the steps go to whatever is on the screen)."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V
OUT = os.path.join(HERE, 'vc') + os.sep
name, steps = sys.argv[1], sys.argv[2:]
def see(tag):
    t = V.norm(V.ocr(V.cap(V.TMP + 'explore.png'), None, 6)); print('%-8s %s' % (tag, t[:330]), flush=True)
if name != '-':
    V.must(V.catalog(), 'the Program Catalog'); V.must(V.run_program(name), name + ' highlighted, and Run'); time.sleep(2.0); V.settle(25); see('start')
for s in steps:
    if s == 'E': V.key('Enter')
    elif s == 'X': V.key('Esc')
    elif s == 'w': time.sleep(3)
    elif s in ('D', 'U', 'L', 'R'): V.key({'D': 'Down', 'U': 'Up', 'L': 'Left', 'R': 'Right'}[s])
    elif s[0] == 's': V.soft(int(s[1:]))
    elif s[0] == 'p': V.pick(int(s[1:]))
    elif s[0] == 't': x, y = s[1:].split(','); V.tap(int(x), int(y))
    elif s[0] == 'c': time.sleep(0.5); V.cap(OUT + s[1:] + '.png'); print('captured', s[1:]); continue
    time.sleep(1.0); V.settle(20); see(s)
