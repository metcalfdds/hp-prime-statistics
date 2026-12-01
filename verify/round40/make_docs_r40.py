#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r40.py -- round 40 (30 Nov 2026): the front README, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md,
docs/test-status.md and candidates/README.md, from the round's records, by exact replacements (each old text must stand
exactly once, or the run stops).  Round 38's make_docs_r38.py was the model.
Run from the repository's root, after make_ll_v7zzs.py:   python3 verify/round40/make_docs_r40.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def edit(path, pairs):
    s = rd(path)
    for p in pairs:
        old, new = p[0], p[1]
        k = p[2] if len(p) > 2 else 1
        if s.count(old) != k:
            sys.exit('STOP: %s: %d matches (wanted %d): %r' % (path, s.count(old), k, old[:90]))
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)


def grab(pat, text):
    m = re.search(pat, text, re.M)
    if not m:
        sys.exit('STOP: no %r' % pat)
    return m.groups()


def n(x):
    return '{:,}'.format(x)


NCHK = int(grab(r'^(\d+) checks, 0 failed', rd('verify/verify_BenfordLab_beta_ver01_output.txt'))[0])
MO = rd('verify/monkey_BenfordLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'BenfordLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round40/monkey_labels_BenfordLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'BenfordLab_beta_ver01: (\d+) runs', LB)[0])
NCAP = len([f for f in os.listdir('verify/round40/vc') if f.endswith('.png')])
NCAP1 = len([f for f in os.listdir('verify/round40/vc_first_file/vc') if f.endswith('.png')])
NTXT, NEYE = (int(x) for x in grab(r'^(\d+) texts with a digit; (\d+) not found by tesseract', rd('verify/round40/vc_numbers_output.txt')))

for f in ('README.md', 'START_HERE.md', 'docs/README.md', 'CLAUDE.md'):
    k = rd(f).count('lessons-learned_v7zzr.md')
    if k == 0 and rd(f).count('lessons-learned_v7zzs.md') > 0:
        continue                                     # a run that stopped later had changed the links already
    edit(f, [('lessons-learned_v7zzr.md', 'lessons-learned_v7zzs.md', k)])

if '**BenfordLab** (beta ver01' not in rd('README.md'):
    edit('README.md', [
        ('row. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** ([round 38](verify/round38/README.md)).',
         'row. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** ([round 38](verify/round38/README.md)).\n\n'
         '**BenfordLab** (beta ver01, 30 November 2026): Benford\'s law, a seventh program for the second volume, beyond the plan. In many '
         'sets of amounts the first digit is 1 about 30% of the time and 9 less than 5% of the time, and amounts that a person makes up '
         'often do not follow that pattern, so auditors test sets of checks and invoices against it. BenfordLab draws the share of each '
         'first digit of a set of values beside the share that the law gives, and gives the tests that auditors use: chi-square with its '
         'p-value, the mean absolute deviation (MAD) with Mark Nigrini\'s words for it, and a z for the digit that a finger taps; the same '
         'for the second digit and for the first two digits; a page that multiplies every value by a factor from 1 to 10, as a change of '
         'units would; and four sets of values: the checks of a fraud in Arizona, $100 that grows 7% a year, made-up amounts, and the '
         'student\'s own values in D1. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** '
         '([round 40](verify/round40/README.md)).'),
    ])

edit('CLAUDE.md', [
    ('and since round 38 (30 Nov 2026, late afternoon) NetLab, the sixth and last of the plan for that volume.',
     'since round 38 (30 Nov 2026, late afternoon) NetLab, the sixth and last of the plan for that volume, and since round 40 (30 Nov '
     '2026, night) BenfordLab, a seventh, beyond the plan.'),
    ('round 39\'s (30 Nov 2026, evening: the lines that BayesTree, BurrLab, FitCheck and TrendTest return, each now beta ver02 and in five '
     'lines of the Program Catalog\'s box, with starter pack v33, the Prime Loader v2y, a Virtual Calculator tour that showed the four '
     'returned boxes whole, and Lessons Learned v7zzr) is the newest, and the newest of the fleet\'s,',
     'round 40\'s (30 Nov 2026, night: the candidate BenfordLab, a seventh program for the second volume, with its Virtual Calculator '
     'tours, `diagnostics/BjSeed_beta1.txt`, which puts the ends of the Prime\'s range into D1, and Lessons Learned v7zzs) is the newest, '
     'round 39\'s (30 Nov 2026, evening: the lines that BayesTree, BurrLab, FitCheck and TrendTest return, each now beta ver02 and in five '
     'lines of the Program Catalog\'s box, with starter pack v33, the Prime Loader v2y, a Virtual Calculator tour that showed the four '
     'returned boxes whole, and Lessons Learned v7zzr) the newest of the fleet\'s,'),
    ('`verify/round37/vc_numbers.py`, `verify/round38/vc_numbers.py`;',
     '`verify/round37/vc_numbers.py`, `verify/round38/vc_numbers.py`, `verify/round40/vc_numbers.py`;'),
    ('- A number a student can type is refused with a sentence before it is used when the program cannot draw it:',
     '- **A power of ten stays in the Prime\'s range** (30 Nov 2026, round 40; Lessons Learned v7zzs rules 75 and 76). The largest value '
     'the Prime holds, 9.99999999999E499, has a LOG of 500 in 12 digits, and 10^500 is beyond the range: BenfordLab\'s first file divided '
     'by it and read that value as a 1 on the Virtual Calculator, which the harness, whose doubles stop at 1.8E308, cannot hold. Keep a '
     'power of ten from FLOOR(LOG(x)) from -499 to 499; read a value\'s digits by dividing by that power, never from the fraction of its '
     'logarithm (LOG calls 200 a 1); model the ends of the range in a model of 12 digits; and put them into a list for a tour '
     '(`diagnostics/BjSeed_beta1.txt`).\n'
     '- A number a student can type is refused with a sentence before it is used when the program cannot draw it:'),
])

edit('verify/README.md', [
    ('**NetLab beta ver01, a sixth candidate for the second volume** (30 November 2026, late afternoon, round 38;',
     '**BenfordLab beta ver01, a seventh candidate for the second volume** (30 November 2026, night, round 40; '
     '`candidates/BenfordLab_beta_ver01.txt`; `verify/round40/`, whose README is the round\'s account): `verify_BenfordLab_beta_ver01.py` '
     'and its saved output, %d checks, 0 failures (S, the source, with `tools/case_scan_v3.py --strict`, the fleet\'s names, every name of '
     'BenfordLab\'s against every word of the other programs, the helpers that are NetLab\'s, Nelson\'s amounts the same as FitCheck\'s, '
     'the p-value routine the same as TrendTest\'s, and every claim of the help against `round40/source_quotes.json`; A, the arithmetic '
     'against `round40/benford_ref.py` (mpmath and SciPy) and `round40/digits12.py`, a model of the calculator\'s 12 digits with the ends '
     'of its range; B, every key, tap, form, refusal and menu; D, the layout, with the returned line set as the Program Catalog\'s box sets '
     'it; Z, the checked file); the monkey test, %s runs, %s OK (`monkey_BenfordLab_beta_ver01_output.txt`); and in `round40/`, its '
     'labels under random use (%d runs, PASS), `make_bjseed.py`, which writes `diagnostics/BjSeed_beta1.txt`, and the Virtual '
     'Calculator\'s tours of three files with `vc_numbers.py` and `vc_look.py`.\n\n'
     '**NetLab beta ver01, a sixth candidate for the second volume** (30 November 2026, late afternoon, round 38;'
     % (NCHK, n(NMON), n(NMON), NLAB)),
])

edit('docs/test-status.md', [
    ('- **30 November 2026, evening: round 39.',
     '- **30 November 2026, night: round 40. A seventh candidate for the second volume, BenfordLab beta ver01, and Lessons Learned '
     'v7zzs (`verify/round40/README.md`).** BenfordLab draws the share of each first digit (or second digit, or first two digits) of a '
     'set of values beside Benford\'s law, with chi-square, the MAD and Nigrini\'s words, and a z for each digit, and a page that changes '
     'the units. Its verify script: %d checks, 0 failed; the monkey test: %s runs, %s OK; its labels under random use: %d runs, PASS. '
     'Its first file\'s tour (%d captures) found that the largest value the Prime holds, 9.99999999999E499, was read as a 1, because '
     '10^500 is beyond the range; the power of ten stays in the range now. The final file\'s tour (%d captures, every text with a digit '
     'of 52 of them beside the exact numbers: %s texts, %s found by tesseract, %d read by eye) showed every number right, the ends of the '
     'range among them. **Not yet run on a G1 or a G2.**\n'
     '- **30 November 2026, evening: round 39.' % (NCHK, n(NMON), n(NMON), NLAB, NCAP1, NCAP, n(NTXT), n(NTXT - NEYE), NEYE)),
])

edit('candidates/README.md', [
    ('**and since round 38 (30 November 2026, late afternoon) NetLab**, the sixth and last of the plan for that volume (Roger: "go ahead '
     'with another Statisticle").',
     '**since round 38 (30 November 2026, late afternoon) NetLab**, the sixth and last of the plan for that volume (Roger: "go ahead '
     'with another Statisticle"), **and since round 40 (30 November 2026, night) BenfordLab**, a seventh, beyond the plan (Roger: "Very '
     'good please now continue on" and "Keep going however you want to").'),
    ('[the change note](../docs/changes/NetLab_beta_ver01_CHANGES.md), `verify/verify_NetLab_beta_ver01.py`, `verify/round38/` |',
     '[the change note](../docs/changes/NetLab_beta_ver01_CHANGES.md), `verify/verify_NetLab_beta_ver01.py`, `verify/round38/` |\n'
     '| `BenfordLab_beta_ver01.txt` | Benford\'s law and the tests that auditors use: bars for the share of each first digit (or second '
     'digit, or first two digits) of a set of values, dots for the law\'s shares, chi-square with its p-value, the MAD with Nigrini\'s '
     'words, and a z for the tapped bar; a page that multiplies every value by a factor from 1 to 10; every number; the checks of '
     'Arizona v. Nelson, $100 growing 7% a year, made-up amounts and the student\'s own values in D1; eight help pages, and `BJ_VALS` in '
     'Home. Written new. | [the change note](../docs/changes/BenfordLab_beta_ver01_CHANGES.md), `verify/verify_BenfordLab_beta_ver01.py`, '
     '`verify/round40/` |'),
])
print('numbers: %d checks; monkey %d in %d s; labels %d; %d captures (first file %d); %d texts, %d by eye'
      % (NCHK, NMON, TMON, NLAB, NCAP, NCAP1, NTXT, NEYE))
