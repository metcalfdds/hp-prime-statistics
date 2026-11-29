# -*- coding: utf-8 -*-
"""vc_BayesLab.py -- round 25: BayesLab beta ver01 on the cloud Virtual Calculator (tools/vc_cloud_v2), run from the
Program Catalog from its Checked file, one stage at a time; every screen is captured into verify/round25/vc/, and
verify/round25/vc_record.txt says what was seen.

    VC=/tmp/vc python3 verify/round25/vc_BayesLab.py STAGE
        start, cases, prior (or level, its second half), show, refuse, examples, help, quit

Each stage begins where the stage before it ended (the chart).  A step that does not do what it should stops the tour
(vcdrive.must), because keys sent on after a miss go anywhere.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.path.join(HERE, 'vc') + os.sep
os.makedirs(OUT, exist_ok=True)
BS, BF, BR = (46, 180), (118, 180), (178, 180)          # + Success, + Failure, Reset


def shot(name, say=None):
    p = V.cap(OUT + '%s_%s.png' % (STAGE, name))
    t = V.norm(V.ocr(p, None, 6))
    print('%-9s %-22s %s' % (STAGE, name, (say + ': ' if say else '') + t[:150]), flush=True)
    return t


def soft_row():
    return V.ocr(V.cap(V.TMP + 'soft.png'), (320, 20, 0, 220), 7)


def on_chart():
    t = soft_row()
    return 'Prior' in t and 'Menu' in t


def typed(text):
    """digits and a decimal point into the field that is highlighted, then Enter"""
    for ch in text:
        V.key('Dot' if ch == '.' else ch); time.sleep(0.5)
    V.must(V.act(V.key, 'Enter'), 'Enter after %s' % text)


STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
if STAGE == 'start':
    V.must(V.catalog(), 'the Program Catalog')
    V.must(V.run_program('BayesLab_beta_ver01'), 'BayesLab_beta_ver01 highlighted, and Run')
    time.sleep(2.0); V.settle(25)
    t = shot('welcome')
    V.must('BayesLab' in t and 'betaver01' in t, 'the opening page')
    V.must(V.act(V.key, 'Enter'), 'a key on the opening page')
    shot('chart_flat')
    V.must(on_chart(), 'the chart with its soft keys')
elif STAGE == 'cases':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.tap, *BS), 'the button + Success'); shot('one_success')
    V.must(V.act(V.tap, *BS), '+ Success')
    V.must(V.act(V.tap, *BF), 'the button + Failure'); shot('two_of_three')
    for k in ('Up', 'Up', 'Up', 'Up', 'Up', 'Down', 'Down'):
        V.must(V.act(V.key, k), 'the %s key' % k)
    t = shot('seven_of_ten')
    V.must('7successesin10trials' in t, '7 successes in 10 trials')
    V.must(V.act(V.key, 'Right'), 'Right'); shot('right')
    V.must(V.act(V.tap, 60, 100), 'a tap on the chart'); shot('tap_60')
    V.must(V.act(V.soft, 4), 'soft key 4, Closer'); shot('closer')
    V.must(V.act(V.soft, 5), 'soft key 5, Wider'); shot('wider')
    V.must(on_chart(), 'the chart')
elif STAGE == 'prior':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.soft, 1), 'soft key 1, Prior'); shot('prior_menu')
    V.must(V.pick(2), 'Jeffreys'); t = shot('jeffreys')
    V.must('Beta7535' in t, 'the posterior Beta(7.5, 3.5)')
# (28 Nov 2026, 23:05: the first run of 'prior' stopped here on a check that looked for "Beta(7.5,3.5)" in text that
# vcdrive.norm had stripped of its punctuation; the screen was right.  The rest of the stage was run as 'level'.)
if STAGE in ('prior', 'level'):
    V.must(V.act(V.soft, 3), 'soft key 3, Level'); shot('level_menu')
    V.must(V.pick(3), '99%'); shot('level_99')
    V.must(V.act(V.soft, 3), 'Level'); V.must(V.pick(2), '95%')
    V.must(V.act(V.soft, 1), 'Prior'); V.must(V.pick(1), 'Flat'); t = shot('flat_again')
    V.must('Beta84' in t, 'the posterior Beta(8, 4)')
    V.must(on_chart(), 'the chart')
if STAGE == 'show':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'Enter, the menu'); shot('menu')
    V.must(V.pick(5), 'Show every number'); t = shot('show_proportion')
    V.must('Everynumber' in t, 'the page Show every number')
    V.must(V.act(V.key, 'Enter'), 'back'); V.settle(20)
    V.must(on_chart(), 'the chart')
elif STAGE == 'refuse':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.soft, 2), 'soft key 2, Data'); shot('data_form')
    typed('11'); typed('10')
    shot('data_typed')
    V.must(V.act(V.soft, 6), 'OK on the form'); t = shot('refusal_box')
    V.must('successes' in t and 'nothing' in t, 'the sentence that refuses')
    V.must(V.act(V.key, 'Enter'), 'OK on the box'); V.settle(20)
    t = shot('after_refusal')
    V.must(on_chart() and '7successesin10trials' in t, 'the chart, unchanged')
    V.must(V.act(V.soft, 1), 'Prior'); V.must(V.pick(3), 'My own a and b'); shot('own_prior_form')
    typed('1.3')
    V.must(V.act(V.soft, 6), 'OK on the form'); t = shot('refusal_half')
    V.must('wholenumbers' in t or 'endin' in t, 'the sentence about whole and half numbers')
    V.must(V.act(V.key, 'Enter'), 'OK on the box'); V.settle(20)
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.tap, 250, 120), 'a tap on the numbers at the right'); shot('marker_form')
    typed('0.25'); V.settle(20); shot('marker_025')
    V.must(on_chart(), 'the chart')
elif STAGE == 'examples':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(6), 'Load an example'); shot('examples_menu')
    V.must(V.pick(2), 'the same coin, a strong prior'); shot('coin_strong')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(6), 'Load an example')
    V.must(V.pick(3), 'Castaneda'); t = shot('castaneda')
    V.must('Beta340532' in t, 'Beta(340, 532)')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(6), 'Load an example')
    t0 = time.time()
    V.must(V.pick(4), 'Rossi'); V.settle(40); t = shot('rossi', 'after %.1f s' % (time.time() - t0))
    V.must('Beta49169' in t, 'Beta(49, 169)')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(5), 'Show every number'); shot('show_two')
    V.must(V.act(V.key, 'Enter'), 'back'); V.settle(20)
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(6), 'Load an example')
    V.must(V.pick(5), 'Made-up scores'); t = shot('mean')
    V.must('Amean' in t, 'A mean')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(5), 'Show every number'); shot('show_mean')
    V.must(V.act(V.key, 'Enter'), 'back'); V.settle(20)
    V.must(V.act(V.soft, 1), 'Prior'); shot('mean_prior_menu')
    V.must(V.pick(1), 'Flat'); shot('mean_flat')
    V.must(on_chart(), 'the chart')
elif STAGE == 'help':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Enter'), 'the menu'); V.must(V.pick(7), 'Help')
    for i in range(1, 7):
        t = shot('help_%d' % i)
        V.must('help' in t, 'help page %d' % i)
        V.must(V.act(V.key, 'Enter'), 'the next page')
    V.must(on_chart(), 'the chart')
elif STAGE == 'quit':
    V.must(on_chart(), 'the chart')
    V.must(V.act(V.key, 'Esc'), 'Esc on the chart'); V.settle(20)
    shot('returned_box')
    print('title after the run:', V.title_text())
elif STAGE not in ('start', 'cases', 'prior', 'level'):
    sys.exit(__doc__)
