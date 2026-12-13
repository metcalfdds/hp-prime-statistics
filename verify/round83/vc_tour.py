#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_tour.py -- round 83 (13 Dec 2026): ChaosLab beta ver03's page of bars on the cloud Virtual Calculator.

The program is started from the Program Catalog (the highlight on its labeled name, then Run) and taken to the page of
bars with the triangle (1,000, 2,000 and 3,000 points), the square (1,000 and 2,000), the fern (1,000) and the triangle
with corner A loaded (1,000); each page is captured into verify/round83/vc/.  The calculator's random numbers are its
own, so which bars end a little under their black lines differs from run to run: read_bars.py reads every capture and
says, for every bar, where the percent, the line and the bar's top are.  The steps and the runner are round 81's
(verify/round81/vc_looks.py): E = Enter, sN = soft key N, pN = item N of an open menu, cNAME = capture.

    python3 verify/round83/vc_tour.py
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round81'))
import vc_looks as L  # noqa: E402
V = L.V
L.OUT = os.path.join(HERE, 'vc') + os.sep
STEPS = ('cv3_welcome E s2 s4 cv3_bars_triangle_1000 s2 cv3_bars_triangle_2000 s2 cv3_bars_triangle_3000 s4 '
         's3 p2 s2 s4 cv3_bars_square_1000 s2 cv3_bars_square_2000 s4 '
         's3 p7 s2 s4 cv3_bars_fern_1000 s4 '
         's3 p1 s6 p2 s2 s4 cv3_bars_loaded_1000 s4')

if __name__ == '__main__':
    label = 'ChaosLab_beta_ver03'
    print('%s  %s  (%s)' % (time.strftime('%H:%M:%S'), label, STEPS), flush=True)
    if not V.catalog(): sys.exit('the Program Catalog did not open')
    if not V.run_program(label): sys.exit('%s was not found in the catalog' % label)
    time.sleep(2.0); V.settle(25); L.see('start')
    for s in STEPS.split():
        L.do(s)
    L.leave('chaoslab_ver03')
