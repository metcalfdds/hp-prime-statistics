#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_tour.py [NAME...] -- round 82 (13 Dec 2026): the changed places of ChaosLab and LorenzLab beta ver02, looked at on
the cloud Virtual Calculator.  Each program is started from the Program Catalog (the highlight on its labeled name, then
Run), taken to each place by the steps below, and captured into verify/round82/vc/; the text that OCR reads at each step
is printed, so that a step that went somewhere else is seen.  Then the program is left by Esc and the box with the
returned line is captured.  The steps and the runner are round 81's (verify/round81/vc_looks.py).

Steps: E = Enter, X = Esc, sN = soft key N, pN = item N of an open menu, cNAME = capture to vc/NAME.png.

    python3 verify/round82/vc_tour.py
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round81'))
import vc_looks as L  # noqa: E402
V = L.V
L.OUT = os.path.join(HERE, 'vc') + os.sep

PLAN = [
  # the opening page; Step; +1,000; the page of bars (soft key 4, "Bars"); the menu; corner A loaded; the menu again; the fern, a
  # step of it, and its refusal of the loading; the square with no corner twice and its refusal; the five help pages
  ('ChaosLab', 'ChaosLab_beta_ver02', 'cchaos_welcome E cchaos_first s1 cchaos_step s2 cchaos_1001 s4 cchaos_bars s4 s6 cchaos_menu p2 s2 '
   'cchaos_loaded s6 cchaos_menu2 X s3 p7 s1 cchaos_fern_step s6 p2 cchaos_note_fern s3 p3 s6 p2 cchaos_note_norepeat '
   's5 cchaos_help1 E cchaos_help2 E cchaos_help3 E cchaos_help4 E cchaos_help5 E'),
  # the opening page; Help, pages 1 to 3
  ('LorenzLab', 'LorenzLab_beta_ver02', 'clorenz_welcome E clorenz_first s5 clorenz_help1 E clorenz_help2 E clorenz_help3 X'),
]

if __name__ == '__main__':
    want = sys.argv[1:]
    for name, label, steps in PLAN:
        if want and name not in want: continue
        print('%s  %s  (%s)' % (time.strftime('%H:%M:%S'), label, steps), flush=True)
        if not V.catalog():
            print('   !! the Program Catalog did not open', flush=True); continue
        if not V.run_program(label):
            print('   !! %s was not found in the catalog' % label, flush=True); continue
        time.sleep(2.0); V.settle(25); L.see('start')
        for s in steps.split():
            L.do(s)
        L.leave(name.lower())
