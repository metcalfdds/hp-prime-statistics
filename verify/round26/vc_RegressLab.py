# -*- coding: utf-8 -*-
"""vc_RegressLab.py -- round 26: RegressLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from
the Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round26/vc/, and
verify/round26/vc_record.txt says what was seen.

    VC=/tmp/vc python3 verify/round26/vc_RegressLab.py STAGE
        seed (RgSeed_beta1 fills the lists first), start, curve, examples, lists, refuse, help, quit

Each stage after start begins where the stage before it ended (the chart).  A step that does not do what it should
stops the tour (vcdrive.must), because keys sent on after a miss go anywhere.  Where a tap must land on one point of
the chart, the point's pixel is worked out in the PC harness from the same numbers (it is the same arithmetic, and the
capture shows whether the tap picked the point that it should).
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep
os.makedirs(OUT, exist_ok=True)


def harness_pixel(setup, i):
    """where point i is drawn after setup(h) (the PC harness, the same program)"""
    os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
    sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.path.insert(0, os.environ['HPKIT']); sys.setrecursionlimit(20000)
    from ppl_run_v3e import Harness
    h = Harness(os.path.join(ROOT, 'candidates', 'RegressLab_beta_ver01.txt'), idle_key=4, home_minus=True, seed=1)
    h.execute('rgInit()'); setup(h); h.execute('rgBuild()')
    v = h.execute('rgPtXY(%d)' % i)
    return int(v[0]), int(min(max(v[1], 45), 163))


def G(h, n): return [k for k in h.globals_ if k.lower() == n.lower()][0]


def shot(name, say=None):
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    print('%-9s %-22s %s' % (STAGE, name, (say + ': ' if say else '') + t[:160]), flush=True)
    return t


def soft_row():
    return V.ocr(V.cap(V.TMP + 'soft.png'), (320, 20, 0, 220), 7)


def on_chart():
    t = soft_row()
    return 'Data' in t and 'Menu' in t


def typed(text):
    """digits and a decimal point into the field that is highlighted, then Enter"""
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)


SEEN_BOX = [False]


def my_lists():
    """Data's item 1, In my lists: RgSeed's D1 holds 1E50, so a box first says that D1 is left out (captured once a stage)"""
    V.must(V.pick(1), 'In my lists')
    t = V.norm(V.ocr(V.cap(V.TMP + 'box.png'), None, 6))
    if not SEEN_BOX[0]:
        t = shot('list_left_out'); SEEN_BOX[0] = True
    V.must('1E50' in t or 'holdsanumber' in t, 'the sentence that leaves D1 out')
    V.must(V.act(V.key, 'Enter'), 'OK on the box')


def back(what='back to the chart'):
    V.must(V.act(V.key, 'Enter'), what); V.settle(20)
    V.must(on_chart(), 'the chart')


STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
if STAGE == 'seed':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('RgSeed_beta1'), 'RgSeed_beta1 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('returned', 'the line RgSeed returns')
    V.must('RgSeed' in t, 'RgSeed ran')
elif STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('RegressLab_beta_ver01'), 'RegressLab_beta_ver01 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('welcome')
    V.must('RegressLab' in t and 'betaver01' in t, 'the opening page')
    V.must(V.act(V.key, 'Enter'), 'a key on the opening page')
    t = shot('chart_line')
    V.must(on_chart() and 'degree1' in t, 'the chart with its soft keys, a straight line')
elif STAGE == 'curve':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Plus'), 'the + key'); shot('degree_2')
    V.must(V.act(V.key, 'Plus'), 'the + key'); t = shot('degree_3')
    V.must('degree3' in t, 'degree 3')
    V.must(V.act(V.key, 'Minus'), 'the - key'); shot('degree_2_back')
    V.must(V.act(V.key, 'Plus'), 'the + key')
    t0 = time.time()
    V.must(V.act(V.soft, 2, wait=60), 'soft key 2, Model'); V.settle(40)
    t = shot('model_curve', 'after %.1f s' % (time.time() - t0))
    V.must('Whichdegree' in t, 'the Model page of a curve')
    V.must(V.act(V.tap, 100, 131), 'a tap on degree 4'); V.settle(20); t = shot('degree_4_from_model')
    V.must('degree4' in t, 'degree 4 from the Model page')
    V.must(V.act(V.key, 'Minus'), 'the - key'); shot('degree_3_again')
    V.must(V.act(V.soft, 3), 'soft key 3, Coefs'); t = shot('coefs_cubic')
    V.must('Coefficients' in t, 'the Coefs page'); back()
    V.must(V.act(V.soft, 4), 'soft key 4, Tails'); t = shot('tails_cubic')
    V.must('Bothtails' in t, 'the Tails page'); back()
    V.must(V.act(V.key, 'Enter'), 'Enter, the menu'); shot('menu')
    V.must(V.pick(4), 'Show every number'); t = shot('show_cubic')
    V.must('Everynumber' in t, 'Every number'); back()
    V.must(V.act(V.soft, 5), 'soft key 5, View'); t = shot('residuals')
    V.must('Residuals' in t, 'the residuals')
    def cubic_res(h): h.globals_[G(h, 'rgDeg')] = 3.0; h.globals_[G(h, 'rgView')] = 2.0; h.execute('rgFit()')
    p3 = harness_pixel(cubic_res, 3)
    V.must(V.act(V.tap, *p3), 'a tap on point 3 at %s' % (p3,)); V.settle(20); t = shot('point_3')
    V.must('Point3of7' in t, 'point 3 picked')
    V.must(V.act(V.key, 'Right'), 'Right'); shot('point_4')
    V.must(V.act(V.soft, 5), 'View again'); t = shot('fit_again')
    V.must(V.act(V.tap, 250, 120), 'a tap on the numbers at the right'); shot('marker_form')
    typed('300'); V.settle(20); t = shot('marker_300')
    V.must('Atx300' in t, 'the marker at 300')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(3), 'Level of the intervals'); shot('level_menu')
    V.must(V.pick(3), '99%'); t = shot('level_99')
    V.must('99' in t, '99% bands')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(3), 'Level'); V.must(V.pick(2), '95%')
    V.must(on_chart(), 'the chart')
elif STAGE == 'examples':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(5), 'Load an example'); shot('examples_menu')
    V.must(V.pick(2), 'Stack loss'); t = shot('stackloss')
    V.must('3inthemodel' in t, 'stack loss, 3 predictors')
    V.must(V.act(V.soft, 2), 'Model'); t = shot('model_stackloss')
    V.must('Whichpredictors' in t, 'the Model page of several predictors'); back()
    V.must(V.act(V.soft, 4), 'Tails'); shot('tails_stackloss'); back()
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(5), 'Load an example')
    V.must(V.pick(3), 'State crime'); t = shot('statecrime')
    V.must('1inthemodel' in t, 'state crime, poverty alone')
    def sc1(h): h.execute('rgLoadEx(3)')
    def sc2(h): h.execute('rgLoadEx(3)'); h.globals_[G(h, 'rgIn')] = [1., 1., 0., 0.]; h.execute('rgFit()')
    d1, d2 = harness_pixel(sc1, 9), harness_pixel(sc2, 9)
    V.must(V.act(V.tap, *d1), 'a tap on the highest point at %s' % (d1,)); V.settle(20); t = shot('dc_poverty')
    V.must('DistrictofColumbia' in t, 'the District of Columbia picked')
    V.must(V.act(V.soft, 2), 'Model'); V.must(V.act(V.tap, 60, 83), 'a tap on single'); t = shot('model_single_in')
    V.must('single' in t, 'single in'); back()
    V.must(V.act(V.tap, *d2), 'a tap on the District of Columbia at %s' % (d2,)); V.settle(20); t = shot('dc_single')
    V.must('DistrictofColumbia' in t, 'the District of Columbia picked again')
    V.must(V.act(V.soft, 3), 'Coefs'); shot('coefs_statecrime2'); back()
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(1), 'A curve'); t = shot('statecrime_curve')
    V.must('degree1' in t, 'a curve of violent on poverty')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(2), 'Several predictors'); shot('statecrime_several')
    V.must(on_chart(), 'the chart')
elif STAGE == 'lists':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(1), 'A curve'); shot('curve_mode')
    V.must(V.act(V.soft, 1), 'Data'); shot('data_menu')
    my_lists(); t = shot('y_menu')
    V.must('c5' in t.lower() and '501' in t and 'd1' not in t.lower(), 'the lists offered for y (C1 to C9; D1 and D2 not)')
    V.must(V.pick(5), 'C5'); t = shot('x_menu')
    V.must(V.pick(1), 'C6'); t = shot('own_curve')
    V.must('c6' in t.lower() and 'n10' in t, 'the curve of C5 on C6, n = 10')
    V.must(V.act(V.key, 'Plus'), 'the + key'); shot('own_quadratic')
    V.must(V.act(V.soft, 2, wait=60), 'Model'); V.settle(40); shot('model_own'); back()
    V.must(V.act(V.soft, 1), 'Data'); my_lists(); V.must(V.pick(9), 'C9')
    V.must(V.pick(2), 'C6'); t = shot('perfect_line')
    V.must('degree1' in t, 'new data start as a straight line')
    V.must(V.act(V.key, 'Plus'), 'the + key'); t = shot('perfect')
    V.must('passesthrougheverypoint' in t or 's0' in t, 'degree 2 passes through every point')
    V.must(V.act(V.soft, 4), 'Tails'); t = shot('tails_perfect')
    V.must('passesthrougheverypoint' in t, 'no test for a fit through every point'); back()
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(2), 'Several predictors')
    V.must(V.act(V.soft, 1), 'Data'); my_lists(); V.must(V.pick(1), 'C1'); shot('pred1_menu')
    V.must(V.pick(1), 'C2'); V.must(V.pick(1), 'C3'); V.must(V.pick(1), 'C4'); t = shot('pred4_menu')
    V.must('Predictor4whichlist' in t, 'the fourth question (C8 or That is all)')
    V.must(V.pick(2), 'That is all'); t = shot('own_three')
    V.must('3inthemodel' in t, 'C1 on C2, C3 and C4')
    V.must(V.act(V.soft, 3), 'Coefs'); shot('coefs_own3'); back()
    V.must(V.act(V.soft, 4), 'Tails'); shot('tails_own3'); back()
elif STAGE == 'refuse':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.soft, 1), 'Data'); my_lists(); V.must(V.pick(7), 'C7, 501 numbers'); t = shot('refuse_501')
    V.must('500points' in t, 'the sentence that refuses 501 points'); back('OK on the box')
    V.must(V.act(V.soft, 1), 'Data'); my_lists(); V.must(V.pick(1), 'C1'); V.must(V.pick(1), 'C2')
    V.must(V.pick(3), 'C8'); V.must(V.pick(3), 'That is all'); t = shot('refuse_combination')
    V.must('combination' in t, 'the sentence that refuses a combination'); back('OK on the box')
    t = shot('after_refusals')
    V.must('3inthemodel' in t, 'the chart unchanged')
    V.must(V.act(V.tap, 250, 120), 'a tap on the numbers at the right'); shot('point_form')
    typed('0'); t = shot('refuse_point_0')
    V.must('numberisawhole' in t or 'wholenumber' in t, 'the sentence that refuses point 0'); back('OK on the box')
elif STAGE == 'help':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(6), 'Help')
    for i in range(1, 7):
        t = shot('help_%d' % i)
        V.must('help' in t, 'help page %d' % i)
        V.must(V.act(V.key, 'Enter'), 'the next page')
    V.settle(20)
    V.must(on_chart(), 'the chart')
elif STAGE == 'quit':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Esc'), 'Esc on the chart'); V.settle(20)
    shot('returned_box')
    print('title after the run:', V.title_text())
else:
    sys.exit(__doc__)
