#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 28: the numbers on the Virtual Calculator's screens of DescribeLab beta ver01's tour
(verify/round28/vc/*.png, vc_DescribeLab.py), each beside what the PC harness draws for the same keys.

DescribeLab draws no random numbers, so every screen of the tour has a twin in the harness: the same program, the same
lists (diagnostics/DscSeed_beta1.txt's, made again here), the same keys, taps, menu picks and typed values.  For each
capture this script runs the harness to the same place and takes the page it drew there (or the message box it showed),
then reads the capture with tesseract (tools/vc_cloud_v2/vcdrive.py: ocr, then norm, which keeps letters and digits)
and looks for every number of the harness's page, its digits in order, in what the calculator's screen reads.  A number
that is not found is listed with the capture, and the capture is looked at: tesseract misreads a digit now and then,
and then the picture decides (the lines marked LOOKED below, each with what the picture shows).

    python3 verify/round28/vc_numbers.py
"""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
os.chdir(ROOT)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.path.insert(0, os.environ['HPKIT']); sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
sys.setrecursionlimit(20000)
import prime_facts_v1  # noqa: E402
R = prime_facts_v1.apply()
import vcdrive as V  # noqa: E402
VC = os.path.join(HERE, 'vc')
K = {1: (26, 228), 2: (80, 228), 3: (133, 228), 4: (186, 228), 5: (240, 228), 6: (293, 228)}
LISTS = ['C%d' % i for i in range(10)] + ['D%d' % i for i in range(10)]

# DscSeed beta1's lists, made again
SEED = {n: [] for n in LISTS}
SEED.update({'D2': [24.5, 34.5, 44.5, 54.5], 'D3': [3., 7., 12., 5.],
             'D4': [float(100000000 + (7919 * i) % 501) for i in range(1, 201)],
             'D5': [100000000000., 100000000001.], 'D6': [round(50 + i / 7, 6) for i in range(1, 101)], 'C3': [1e50, 2.]})

# the tour's steps, in the harness's terms: ('k', key) a key, ('s', n) a soft key, ('t', x, y) a tap, ('c', n) a menu
# pick, ('a', {...}) a form's answer; a capture is ('shot', name, 'page' or 'box')
STEPS = {
    'start': [('shot', 'start_table', 'page', 'Table:')],
    'pages': [('s', 2), ('shot', 'pages_histo', 'page', 'Histogram:'), ('s', 3), ('shot', 'pages_ogive', 'page', 'Ogive:'), ('s', 4), ('shot', 'pages_stats', 'page', 'Statistics:'),
              ('s', 1), ('shot', 'pages_table', 'page', 'Table:')],
    'work': [('s', 4), ('k', 'Up'), ('k', 'Enter'), ('shot', 'work_n_box', 'box')]
    + sum([[('k', 'Down'), ('k', 'Enter'), ('shot', 'work_' + nm, 'page', {'mean': 'How the mean', 'median': 'How the median', 'mode': 'How the mode', 'q1': 'How Q1', 'q3': 'How Q3'}[nm]), ('t', 160, 120)] for nm in ('mean', 'median', 'mode', 'q1', 'q3')], [])
    + [('k', 'Down'), ('k', 'Enter'), ('shot', 'work_iqr_box1', 'box1'), ('shot', 'work_iqr_box2', 'box'),
       ('k', 'Down'), ('k', 'Enter'), ('shot', 'work_s', 'page', 'How s'), ('t', 160, 120),
       ('k', 'Down'), ('k', 'Enter'), ('shot', 'work_s2', 'page', 'How s'), ('t', 160, 120),
       ('k', 'Down'), ('k', 'Enter'), ('shot', 'work_range_box1', 'box1'), ('shot', 'work_range_box2', 'box'),
       ('k', 'Down'), ('k', 'Enter'), ('shot', 'work_sheppard_box', 'box'), ('shot', 'work_stats_after', 'page', 'Statistics:'), ('s', 1)],
    'keys': [('k', 'Plus'), ('shot', 'keys_plus_4', 'page', 'Table:'), ('k', 'Minus'), ('shot', 'keys_minus_3', 'page', 'Table:'),
             ('k', 'Minus'), ('k', 'Minus'), ('shot', 'keys_width_1', 'page', 'Table:')] + [('k', 'Down')] * 12
    + [('shot', 'keys_down_12', 'page', 'Table:'), ('k', 'Minus'), ('shot', 'keys_unit_note', 'page', 'Table:'), ('k', 'Plus'), ('k', 'Plus'),
       ('shot', 'keys_back_3', 'page', 'Table:'), ('k', 'Right'), ('shot', 'keys_right_1', 'page', 'Table:'), ('k', 'Right'), ('k', 'Right'),
       ('shot', 'keys_right_3', 'page', 'Table:'), ('k', 'Left'), ('shot', 'keys_left_1', 'page', 'Table:'), ('s', 2), ('t', 100, 100),
       ('shot', 'keys_histo_tap', 'page', 'Histogram:'), ('k', 'Down'), ('shot', 'keys_histo_down', 'page', 'Histogram:'), ('s', 3), ('k', 'Up'), ('k', 'Up'),
       ('shot', 'keys_ogive_52', 'page', 'Ogive:'), ('t', 150, 60), ('shot', 'keys_ogive_77', 'page', 'Ogive:'), ('s', 6), ('c', 2),
       ('shot', 'keys_sturges_again', 'page', 'Ogive:'), ('s', 1)],
    'rossi': [('s', 5), ('c', 2), ('shot', 'rossi_prio', 'page', 'Table:'), ('s', 4), ('shot', 'rossi_prio_stats', 'page', 'Statistics:'), ('s', 5), ('c', 3),
              ('shot', 'rossi_week', 'page', 'Statistics:'), ('s', 2), ('shot', 'rossi_week_histo', 'page', 'Histogram:'), ('s', 4), ('shot', 'rossi_week_stats', 'page', 'Statistics:'),
              ('s', 5), ('c', 1), ('shot', 'rossi_age', 'page', 'Statistics:'), ('s', 1)],
    'mylist': [('s', 5), ('c', 4), ('shot', 'mylist_c3_box', 'box'), ('c', 3), ('shot', 'mylist_d4', 'page', 'Table:'), ('s', 2),
               ('shot', 'mylist_d4_histo', 'page', 'Histogram:'), ('s', 3), ('shot', 'mylist_d4_ogive', 'page', 'Ogive:'), ('s', 4), ('shot', 'mylist_d4_stats', 'page', 'Statistics:'),
               ('k', 'Down'), ('k', 'Down'), ('k', 'Enter'), ('shot', 'mylist_d4_mode', 'page', 'How the mode'), ('t', 160, 120), ('k', 'Down'),
               ('k', 'Enter'), ('shot', 'mylist_d4_q1', 'page', 'How Q1'), ('t', 160, 120),
               ('k', 'Down'), ('k', 'Down'), ('k', 'Enter'), ('shot', 'mylist_d4_iqr_box1', 'box1'), ('shot', 'mylist_d4_iqr_box2', 'box'),
               ('k', 'Down'), ('k', 'Down'), ('k', 'Down'), ('k', 'Enter'), ('shot', 'mylist_d4_range_box1', 'box1'), ('shot', 'mylist_d4_range_box2', 'box'),
               ('k', 'Down'), ('k', 'Enter'), ('shot', 'mylist_d4_sheppard_box', 'box'),
               ('s', 5), ('c', 4), ('c', 4), ('shot', 'mylist_d5_box', 'box'),
               ('s', 5), ('c', 1), ('s', 1)],
    'mytable': [('s', 5), ('c', 5), ('c', 1), ('c', 1), ('shot', 'mytable_table', 'page', 'Table:'), ('s', 3), ('shot', 'mytable_ogive', 'page', 'Ogive:'),
                ('s', 4), ('shot', 'mytable_stats', 'page', 'Statistics:'), ('k', 'Enter'), ('shot', 'mytable_mean', 'page', 'How the mean'), ('t', 160, 120), ('s', 1),
                ('k', 'Plus'), ('shot', 'mytable_plus_note', 'page', 'Table:'), ('s', 6), ('c', 1), ('shot', 'mytable_classes_box', 'box'),
                ('s', 5), ('c', 1), ('s', 1)],
    'forms': [('s', 6), ('c', 1), ('a', {'cfA': 15., 'cfW': 2.5}), ('shot', 'forms_width_2_5', 'box'), ('s', 6), ('c', 1),
              ('a', {'cfA': 18., 'cfW': 3.}), ('shot', 'forms_limit_18', 'box1'), ('shot', 'forms_limit_18_box2', 'box'), ('s', 6), ('c', 1), ('a', {'cfA': 14., 'cfW': 4.}),
              ('shot', 'forms_width_4', 'page', 'Table:'), ('s', 6), ('c', 2), ('shot', 'forms_sturges', 'page', 'Table:'), ('s', 6), ('c', 3),
              ('a', {'pfP': 90.}), ('shot', 'forms_ogive_90', 'page', 'Ogive:'), ('s', 6), ('c', 3), ('a', {'pfP': 0.}), ('shot', 'forms_pct_0', 'box'),
              ('s', 1)],
    'fine': [('s', 5), ('c', 4), ('c', 5), ('shot', 'fine_d6', 'page', 'Table:'), ('s', 4), ('shot', 'fine_d6_stats', 'page', 'Statistics:'), ('s', 6), ('c', 1),
             ('a', {'cfA': 52., 'cfW': 5.}), ('shot', 'fine_start_52', 'box1'), ('shot', 'fine_start_52_box2', 'box'), ('s', 5), ('c', 1), ('s', 1)],
    'help': [('s', 6), ('c', 4)] + sum([[('shot', 'help_help_%d' % k, 'page', 'DescribeLab help %d/8' % k), ('k', 'Enter')] for k in range(1, 9)], []),
}
ORDER = ['start', 'pages', 'work', 'keys', 'rossi', 'mylist', 'mytable', 'forms', 'fine', 'help']
# the captures whose numbers tesseract did not all find, looked at in the picture (the final file's tour, 29 Nov 2026)
LOOKED = {
    'work_iqr_box2': 'the box reads "From the raw values, IQR = Q3 - Q1 = 27.00 - 20.00 = 7.00."',
    'work_range_box1': 'the box reads "The classes run from 14.5 to 44.5, so the values span 30 at most."',
    'rossi_week_histo': 'the axis of counts reads 0, 5, 10, 15, 20, and the bars stand on -0.5, 7.5, 15.5, 23.5, 31.5, 39.5, 47.5, 55.5',
    'mylist_d4_histo': 'the axis of counts reads 0, 10, 20, 30, 40, and the bars stand on 99,999,999.5 and 100,000,399.5',
    'mylist_d4_range_box2': 'the box reads "The raw values run from 100,000,010 to 100,000,500, a range of 490."',
}


def harness_at(steps):
    """the harness run through the steps; returns its pages and message boxes"""
    h = R.Harness(os.path.join('candidates', 'DescribeLab_beta_ver01.txt'), idle_key=4, home_minus=True, seed=1, app_data=dict(SEED))
    h.max_screens = 20000
    h.press('Enter')
    for st in steps:
        if st[0] == 'k': h.press(st[1])
        elif st[0] == 's': h.tap(*K[st[1]])
        elif st[0] == 't': h.tap(st[1], st[2])
        elif st[0] == 'c': h.choose(st[1])
        elif st[0] == 'a': h.answer(st[1])
    h.execute('DescribeLab()')
    return h


def digits_of(texts):
    """the numbers of a page as digit strings, in reading order (two digits or more, as the OCR keeps them)"""
    out = []
    for t in texts:
        for m in re.finditer(r'[0-9][0-9.,]*[0-9]', t):
            d = re.sub(r'[^0-9]', '', m.group(0))
            if len(d) >= 2: out.append(d)
    return out


bad, n_found, n_all, rows = [], 0, 0, []
done = []
for stage in ORDER:
    for i, st in enumerate(STEPS[stage]):
        if st[0] != 'shot': continue
        name, kind = st[1], st[2]
        tprefix = st[3] if len(st) > 3 else None
        png = os.path.join(VC, name + '.png')
        if not os.path.exists(png):
            rows.append('%-26s no capture' % name); continue
        h = harness_at(done + [s for s in STEPS[stage][:i] if s[0] != 'shot'])
        if kind.startswith('box'):
            bx = [' '.join(m.lines) for m in h.msgboxes]
            texts = [bx[-2] if kind == 'box1' else bx[-1]] if bx else []
        else:
            # the last page with the capture's title: after the steps the harness presses Esc, which leaves a work or
            # help page for the page under it, so the page of the capture is the last one of its kind
            cand = [p for p in h.pages if p.texts and p.texts[0].text.startswith(tprefix)]
            texts = [t.text for t in cand[-1].texts] if cand else []
        seen = V.norm(V.ocr(png, None, 6)) + V.norm(V.ocr(png, None, 4))
        want = digits_of(texts)
        miss = [d for d in want if d not in seen]
        n_all += len(want); n_found += len(want) - len(miss)
        rows.append('%-26s %3d numbers, %3d found%s' % (name, len(want), len(want) - len(miss), ('   not found: ' + ' '.join(miss[:12])) if miss else ''))
        if miss and name in LOOKED: rows.append('%-26s LOOKED: %s' % ('', LOOKED[name]))
        if miss: bad.append((name, miss))
    done += [s for s in STEPS[stage] if s[0] != 'shot']
print('\n'.join(rows))
print('\n%d numbers on %d captures; %d found by tesseract in the calculator\'s screen, %d read in the pictures of the %d captures'
      ' marked LOOKED%s' % (n_all, sum(1 for r in rows if 'LOOKED' not in r), n_found, n_all - n_found, len(bad),
                           '' if all(b[0] in LOOKED for b in bad) else '; NOT LOOKED AT: %s' % [b[0] for b in bad if b[0] not in LOOKED]))
