# -*- coding: utf-8 -*-
"""vc_OCLab.py -- round 24: OCLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the Program
Catalog from its Checked file, one stage at a time; every screen is captured into verify/round24/vc/, and
verify/round24/vc_record.txt says what was seen.

    VC=/tmp/vc python3 verify/round24/vc_OCLab.py STAGE      start, test, ttest, find, plan, lot, help, refuse, quit

Each stage begins where the stage before it ended (the chart).  A step that does not do what it should stops the tour
(vcdrive.must), because keys sent on after a miss go anywhere.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep
os.makedirs(OUT, exist_ok=True)
N = [0]


def shot(name, say=None):
    N[0] += 1
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    print('%-8s %-22s %s' % (STAGE, name, (say + ': ' if say else '') + t[:150]), flush=True)
    return t


def soft_row():
    return V.ocr(V.cap(V.TMP + 'soft.png'), (320, 20, 0, 220), 7)


def on_chart():
    t = soft_row()
    return 'Setup' in t and 'Menu' in t


STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('OCLab_beta_ver01'), 'OCLab_beta_ver01 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('welcome')
    V.must('OCLab' in t and 'betaver01' in t, 'the opening page')
    V.must(V.act(V.key, 'Enter'), 'a key on the opening page')
    shot('chart_z')
    V.must(on_chart(), 'the chart with its soft keys')
elif STAGE == 'test':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Right'), 'Right'); shot('right')
    V.must(V.act(V.tap, 80, 110), 'a tap on the chart'); shot('tap_80')
    V.must(V.act(V.soft, 3), 'soft key 3, Power'); shot('power')
    V.must(V.act(V.soft, 3), 'soft key 3, OC')
    V.must(V.act(V.key, 'Plus'), 'the + key'); shot('plus')
    V.must(V.act(V.key, 'Minus'), 'the - key')
    V.must(V.act(V.soft, 4), 'soft key 4, Tails'); t = shot('tails_z2')
    V.must('lowertail' in t and 'uppertail' in t, 'the Tails page')
    V.must(V.act(V.key, 'Enter'), 'a key on the Tails page')
    V.must(on_chart(), 'the chart again')
elif STAGE == 'ttest':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.soft, 1), 'soft key 1, Setup'); shot('setup_menu')
    V.must(V.pick(2), 'item 2, z-test or t-test'); shot('kind_menu')
    t0 = time.time()
    V.must(V.pick(2), 'item 2, the t-test')
    V.settle(40)
    t = shot('chart_t', 'the t-test\'s five curves after %.1f s' % (time.time() - t0))
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.soft, 4), 'Tails'); shot('tails_t2')
    V.must(V.act(V.key, 'Enter'), 'back')
    V.must(V.act(V.soft, 1), 'Setup'); V.must(V.pick(3), 'Sides of the test'); shot('sides_menu')
    V.must(V.pick(2), 'Upper tail'); V.settle(40); shot('chart_t_upper')
    V.must(V.act(V.soft, 4), 'Tails'); shot('tails_t_upper')
    V.must(V.act(V.key, 'Enter'), 'back')
    V.must(on_chart(), 'the chart')
elif STAGE == 'find':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.soft, 5), 'soft key 5, Find n'); shot('findn_form')
    V.must(V.act(V.soft, 6), 'OK on the form'); V.settle(40); t = shot('findn_page')
    V.must('smallestn' in t, 'the page of the sample size')
    V.must(V.act(V.key, 'Enter'), 'Enter: draw the curve'); V.settle(40); shot('chart_with_n')
    V.must(on_chart(), 'the chart')
elif STAGE == 'plan':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'Enter, the menu'); shot('menu')
    V.must(V.pick(2), 'Sampling plan'); V.settle(30); shot('chart_plan')
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.soft, 2), 'soft key 2, Plans'); shot('plans_form')
    V.must(V.act(V.key, 'Esc'), 'Esc on the form'); V.settle(20)
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.soft, 5), 'soft key 5, Find'); shot('findplan_form')
    V.must(V.act(V.soft, 6), 'OK on the form'); V.settle(40); t = shot('findplan_page')
    V.must('accept' in t and 'reject' in t, 'the page of the plan')
    V.must(V.act(V.key, 'Enter'), 'Enter: draw the plan'); V.settle(30); shot('chart_two_plans')
    V.must(V.act(V.soft, 4), 'Tails'); shot('tails_plan')
    V.must(V.act(V.key, 'Enter'), 'back')
    V.must(on_chart(), 'the chart')
elif STAGE == 'lot':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(4), 'Load an example'); shot('examples_menu')
    t0 = time.time()
    V.must(V.pick(3), 'HP-65: one lot of 200'); V.settle(40); shot('chart_hp65_lot', 'after %.1f s' % (time.time() - t0))
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.soft, 4), 'Tails'); shot('tails_hp65_lot')
    V.must(V.act(V.key, 'Enter'), 'back')
    V.must(V.act(V.soft, 1), 'Setup'); shot('lot_menu')
    V.must(V.act(V.key, 'Esc'), 'Esc'); V.settle(20)
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(4), 'Load an example')
    V.must(V.pick(4), 'HP-65: a process'); V.settle(30); shot('chart_hp65_process')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(4), 'Load an example')
    V.must(V.pick(2), 'Student\'s sleep data'); V.settle(40); shot('chart_sleep')
    V.must(on_chart(), 'the chart')
elif STAGE == 'help':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(5), 'Help')
    for i in range(1, 7):
        t = shot('help_%d' % i)
        V.must('OCLabhelp%d/6' % i in t or 'help' in t, 'help page %d' % i)
        V.must(V.act(V.key, 'Enter'), 'the next page')
    V.must(on_chart(), 'the chart')
elif STAGE == 'refuse':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(4), 'Load an example'); V.must(V.pick(1), 'Made-up scores'); V.settle(30)
    shot('chart_note')
    V.must(V.act(V.soft, 5), 'Find n')
    for k in ('1', '0', '0'):
        V.key(k); time.sleep(0.5)
    V.must(V.act(V.key, 'Enter'), 'Enter after 100'); shot('findn_form_100')
    V.must(V.act(V.soft, 6), 'OK'); t = shot('refusal_box')
    V.must('nodifference' in t or 'difference' in t, 'the sentence that refuses')
    V.must(V.act(V.key, 'Enter'), 'OK on the box'); V.settle(20)
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.tap, 260, 120), 'a tap on the numbers at the right'); shot('marker_form')
    V.must(V.act(V.key, 'Esc'), 'Esc'); V.settle(20)
    V.must(on_chart(), 'the chart')
elif STAGE == 'quit':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Esc'), 'Esc on the chart'); V.settle(20)
    shot('returned_box')
    print('title after the run:', V.title_text())
else:
    sys.exit(__doc__)
