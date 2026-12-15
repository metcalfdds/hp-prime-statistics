# -*- coding: utf-8 -*-
"""vc_tour.py -- round 88 (15 Dec 2026): CentralLimit beta ver05, an ordinary program, on the Virtual Calculator.

Start with the calculator open on the Program Catalog, with CentralLimit_beta_ver05 Checked and the app
CentralLimit_beta_ver04 still in the Application Library (the state of a calculator that had the app and is given the
program).  The tour runs the program from the Program Catalog, as a student would (the highlight moved with the arrow
keys, then Run): the opening page, the shape menu, a normal population, the dashboard, n = 25, the two full-screen
plots with their Pop, Means and Back buttons, Esc twice, and the line the Program Catalog shows.  Then the program a
second time (the population of the first run is still there), "My own data, already in D1", and the end.

    python3 verify/round88/vc_tour.py OUTDIR [--part A|B]
Each capture goes to OUTDIR with a line in OUTDIR/tour_log.txt; the tour stops at the first step that did nothing.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/vc88'
PART = sys.argv[sys.argv.index('--part') + 1] if '--part' in sys.argv else 'A'
os.makedirs(OUT, exist_ok=True)
V.TMP = OUT + os.sep
LOG = open(os.path.join(OUT, 'tour_log.txt'), 'a', encoding='utf-8')
NAME = 'CentralLimit_beta_ver05'


def shot(tag, what):
    p = V.cap(os.path.join(OUT, tag + '.png'))
    text = V.ocr(p).replace('\n', ' | ')
    line = '%s  %-28s %s\n      ocr: %s\n' % (time.strftime('%H:%M:%S'), tag + '.png', what, text[:300])
    LOG.write(line)
    LOG.flush()
    print(line, end='', flush=True)
    return text


def run_from_catalog():
    V.must(V.catalog(), 'the Program Catalog opens')
    V.must(V.run_program(NAME), 'Run on the row of ' + NAME)
    V.settle(timeout=20)


try:
    if PART == 'A':
        LOG.write('\n=== part A, %s\n' % time.strftime('%d %b %Y %H:%M'))
        shot('a00_catalog', 'the Program Catalog before the run')
        run_from_catalog()
        t = shot('a01_welcome', 'Run: the opening page')
        V.must('Central' in t or 'Limit' in t or 'population' in t, 'the opening page')
        V.must(V.act(V.key, 'Enter'), 'a key on the opening page')
        t = shot('a02_shapes', 'the shape menu, since there is no population yet')
        V.must('shape' in t.lower() or 'Uniform' in t, 'the shape menu')
        V.must(V.pick(2), 'Normal (bell)')
        shot('a03_normal_form', 'the form of the normal population')
        V.must(V.act(V.key, 'Enter', wait=40), 'Enter closes the form (OK)')
        V.settle(timeout=40)
        t = shot('a04_dashboard', 'the dashboard: a normal population, N = 500, no samples yet')
        V.must('Normal' in t or 'population' in t.lower() or 'samples' in t.lower(), 'the dashboard')
        V.must(V.act(V.key, 'Enter'), 'Enter: the dashboard\'s menu')
        shot('a05_menu', 'the dashboard\'s menu: items 6 and 7 are "Plot population" and "Plot sample means"')
        V.must(V.pick(2), 'Change sample size n')
        V.must(V.pick(5, wait=60), 'n = 25: the samples are drawn')
        V.settle(timeout=60)
        shot('a06_dashboard_n25', 'n = 25: 200 sample means on the dashboard')
        V.must(V.act(V.key, 'Enter'), 'Enter: the menu')
        V.must(V.pick(6, wait=30), 'Plot population')
        t = shot('a07_plot_population', 'the population on the whole screen, with Pop, Means and Back')
        V.must('population' in t.lower() or 'members' in t.lower(), 'the population\'s plot')
        V.must(V.act(V.tap, 80, 229, hold=0.15), 'a tap on Means')
        t = shot('a08_plot_means', 'Means: the sample means on the same x-axis')
        V.must('means' in t.lower(), 'the means\' plot')
        V.must(V.act(V.key, 'Left'), 'Left: the population again')
        shot('a09_plot_population_left', 'Left: the population')
        V.must(V.act(V.tap, 293, 229, hold=0.15), 'a tap on Back')
        shot('a10_dashboard_back', 'Back: the dashboard')
        V.must(V.act(V.key, 'Enter'), 'Enter: the menu')
        V.must(V.pick(7, wait=30), 'Plot sample means')
        shot('a11_plot_means_menu', 'menu item 7: the means\' plot')
        V.must(V.act(V.key, 'Esc'), 'Esc: back to the dashboard')
        shot('a12_dashboard_esc', 'Esc: the dashboard')
        V.must(V.act(V.key, 'Esc', wait=20), 'Esc: the program ends')
        t = shot('a13_returned', 'Esc on the dashboard: the program ends, and the Program Catalog shows the line it returned')
        LOG.write('part A ended at its last step\n')
    if PART == 'B':
        LOG.write('\n=== part B, %s\n' % time.strftime('%d %b %Y %H:%M'))
        V.key('Esc'); time.sleep(1.0)
        shot('b00_before', 'before the second run')
        run_from_catalog()
        shot('b01_welcome', 'the second run: the opening page')
        V.must(V.act(V.key, 'Enter', wait=30), 'a key on the opening page')
        t = shot('b02_dashboard_kept', 'the dashboard at once: the population and the means of the first run are kept')
        V.must(V.act(V.key, 'Enter'), 'Enter: the menu')
        V.must(V.pick(4), 'New population')
        V.must(V.pick(6, wait=30), 'My own data, already in D1')
        V.settle(timeout=30)
        t = shot('b03_own_data', 'item 6 of the shape menu: a box, or the dashboard of the data in D1')
        if 'Put at least two' in t or 'D1 first' in t or 'outside the' in t or 'too close' in t:
            V.must(V.act(V.key, 'Enter'), 'OK on the box')
            shot('b04_after_box', 'OK: the dashboard, with the population of before')
        V.must(V.act(V.key, 'Esc', wait=20), 'Esc: the program ends')
        shot('b05_returned', 'the line the Program Catalog shows')
        LOG.write('part B ended at its last step\n')
except V.TourStop as e:
    LOG.write('STOPPED: %s\n' % e)
    print('STOPPED:', e)
    sys.exit(1)
