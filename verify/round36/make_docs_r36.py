#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r36.py -- round 36 (30 Nov 2026): the front documents for the candidate TippettLab beta ver01, fact 13 of
tools/prime_facts_v1.py and Lessons Learned v7zzo, by exact replacements (each old text must stand the number of times
given, or the run stops).  The numbers come from the round's own records: the verify script's saved output, the monkey
test's, the labels' run, the tour's captures and vc_numbers.py's output.

Changes README.md, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md, docs/test-status.md and candidates/README.md, and
fills in the numbers of docs/changes/TippettLab_beta_ver01_CHANGES.md.  Run from the repository's root, after the checks and after
make_ll_v7zzo.py:
    python3 verify/round36/make_docs_r36.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def edit(path, pairs):
    s = rd(path)
    for item in pairs:
        a, b = item[0], item[1]
        want = item[2] if len(item) > 2 else 1
        c = s.count(a)
        if c != want:
            sys.exit('STOPPED: %s: %d matches (wanted %d): %r' % (path, c, want, a[:90]))
        s = s.replace(a, b)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)


def grab(pat, text):
    m = re.search(pat, text)
    if not m: sys.exit('STOPPED: no %r' % pat)
    return m.groups()


def n(x):
    return '{:,}'.format(x)


NCHK = int(grab(r'(\d+) checks, 0 failed', rd('verify/verify_TippettLab_beta_ver01_output.txt').strip().split('\n')[-1])[0])
MO = rd('verify/monkey_TippettLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'TippettLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round36/monkey_labels_TippettLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'TippettLab_beta_ver01: (\d+) runs', LB)[0])
LSCR, LTXT = (int(x) for x in grab(r'(\d+) different screens, (\d+) different texts', LB))
NCAP = len([f for f in os.listdir('verify/round36/vc') if f.endswith('.png')])
NCAP1 = len([f for f in os.listdir('verify/round36/vc_first_file/vc') if f.endswith('.png')])
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, '
                                               r'(\d+) to read by eye', rd('verify/round36/vc_numbers_output.txt').strip().split('\n')[-1]))
VL = len([f for f in os.listdir('verify/round36') if re.match(r'vc_look_\d+\.png$', f)])
SIZE = grab(r'TippettLab_beta_ver01 at (\d+) KB', rd('verify/round36/vc_record.txt'))[0]

for f, k in (('README.md', 3), ('START_HERE.md', 2), ('docs/README.md', 1), ('CLAUDE.md', 1)):
    if rd(f).count('lessons-learned_v7zzn.md') == 0 and rd(f).count('lessons-learned_v7zzo.md') == k:
        continue                                     # a run that stopped later had changed the links already
    edit(f, [('lessons-learned_v7zzn.md', 'lessons-learned_v7zzo.md', k)])

edit('README.md', [
    ('every digit, and its help names two slips in those sources. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** '
     '([round 35](verify/round35/README.md)).',
     'every digit, and its help names two slips in those sources. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** '
     '([round 35](verify/round35/README.md)).\n\n'
     '**TippettLab** (beta ver01, 30 November 2026): testing a method, and the fourth program for the second volume. Before a laboratory '
     'uses a method of comparing items (two voices, two fingerprints, two pieces of glass), it runs the method on pairs whose answer is '
     'known, some from the same source and some from different sources, and each pair gives a likelihood ratio (LR). TippettLab draws the '
     'Tippett plot of those LRs, on which a finger drags a red line and the panel reads the share of each kind of pair whose LR is larger, '
     'in Aitken and Taroni\'s style or Morrison\'s, or as bars; it gives the rates of misleading evidence; and a second page shows what the '
     'log-likelihood-ratio cost (Cllr) charges each LR, with Cllr split into the part due to the overlap of the two kinds of LRs and the part '
     'due to calibration. Seven practice sets show a calibrated method, a biased one, an overconfident one and others; the student can load '
     'two lists of LRs, shift and stretch them, or calibrate them, and watch both pages change. Checked and run on the Virtual Calculator; '
     '**not yet run on a G1 or a G2** ([round 36](verify/round36/README.md)).'),
])

edit('CLAUDE.md', [
    ('and since round 35 (30 Nov 2026, morning) GlassLab, the third.',
     'since round 35 (30 Nov 2026, morning) GlassLab, the third, and since round 36 (30 Nov 2026, late morning) TippettLab, the fourth.'),
    ('erify script\'s lookup took one for the other; 30 Nov 2026), each an error with `--strict`.',
     'erify script\'s lookup took one for the other; 30 Nov 2026), each an error with `--strict`. **Run it before a file goes to the '
     'calculator** (round 36): a variable of the file and a routine spelled exactly alike are "Syntax Error" at Check, which the harness ran '
     'and the gate passed (TippettLab\'s first file had `LOCAL tpCm` beside the routine `tpCm`; `tools/prime_facts_v1.py`, fact 13, makes the '
     'harness refuse such a file now), while the same letters in another case pass Check (ChiTable\'s `csGRID` beside `csGrid`).'),
    ('round 35\'s (30 Nov 2026, morning: the candidate GlassLab, the third program for the second volume, with its Virtual Calculator tour, '
     '`tools/case_scan_v3.py` and Lessons Learned v7zzn) is the newest, round 34\'s',
     'round 36\'s (30 Nov 2026, late morning: the candidate TippettLab, the fourth program for the second volume, with its Virtual Calculator '
     'tour, fact 13 of `tools/prime_facts_v1.py` and Lessons Learned v7zzo) is the newest, round 35\'s (30 Nov 2026, morning: the candidate '
     'GlassLab, the third program for the second volume, with its Virtual Calculator tour, `tools/case_scan_v3.py` and Lessons Learned v7zzn) '
     'the one before it, round 34\'s'),
    ('`verify/round34/vc_numbers.py`, `verify/round35/vc_numbers.py`;',
     '`verify/round34/vc_numbers.py`, `verify/round35/vc_numbers.py`, `verify/round36/vc_numbers.py`;'),
])

edit('verify/README.md', [
    ('**GlassLab beta ver01, a third candidate for the second volume** (30 November 2026, morning, round 35;',
     '**TippettLab beta ver01, a fourth candidate for the second volume** (30 November 2026, late morning, round 36; '
     '`candidates/TippettLab_beta_ver01.txt`; `verify/round36/`, whose README is the round\'s account): `verify_TippettLab_beta_ver01.py` '
     'and its saved output, %d checks, 0 failures (S, the source, with `tools/case_scan_v3.py --strict`, the fleet\'s names, the helpers that '
     'are GlassLab\'s and fact 13 of `tools/prime_facts_v1.py`; A, the arithmetic against `round36/tippett_ref.py` (mpmath, SciPy\'s '
     'minimizer, and the convex hull of the ROC curve beside PAV) and `round36/tippett12_model.py`, a model of the calculator\'s 12 digits; B, '
     'every key, tap, drag, form, refusal and menu; D, the layout); the monkey test, %s runs, %s OK (`monkey_TippettLab_beta_ver01_output.txt`); '
     'and in `round36/`, its labels under random use (%d runs, PASS), the short quotations of the Handbook that the help relies on, the Virtual '
     'Calculator\'s tours of the first and the final file, `vc_numbers.py` and `vc_look.py`.\n\n'
     '**GlassLab beta ver01, a third candidate for the second volume** (30 November 2026, morning, round 35;' % (NCHK, n(NMON), n(NMON), NLAB)),
])

edit('docs/test-status.md', [
    ('- **30 November 2026, morning: round 35. A third candidate for the second volume, GlassLab beta ver01,',
     '- **30 November 2026, late morning: round 36. A fourth candidate for the second volume, TippettLab beta ver01, fact 13 of '
     '`tools/prime_facts_v1.py`, and Lessons Learned v7zzo (`verify/round36/README.md`).** TippettLab shows whether a method\'s likelihood '
     'ratios can be trusted: the Tippett plot with a red line that a finger drags, the rates of misleading evidence, and what Cllr charges each '
     'LR, with Cllr split into overlap and calibration, and a shift, a stretch and a calibration of the LRs. Its verify script: %d checks, 0 '
     'failed; the monkey test: %s runs, %s OK; its labels under random use: %d runs, PASS. On the Virtual Calculator the first file\'s Check '
     'said "Syntax Error", because a variable and a routine were both named `tpCm`, which the harness ran and the gate passed; fact 13 of '
     '`tools/prime_facts_v1.py` makes the harness refuse such a file now. The second file was toured whole (%d captures), and its tour showed '
     'a shift written with a power of ten, a curve hidden under another for practice set 6, and help lines to reword; the final file\'s tour '
     '(%d captures, every number of %d of them beside the harness\'s: %s texts, %s found by tesseract, %d read by eye) showed each one fixed. '
     '**Not yet run on a G1 or a G2.**\n'
     '- **30 November 2026, morning: round 35. A third candidate for the second volume, GlassLab beta ver01,'
     % (NCHK, n(NMON), n(NMON), NLAB, NCAP1, NCAP, NREAD, n(NTXT), n(NTES), NEYE)),
])

edit('candidates/README.md', [
    ('**and since round 35 (30 November 2026, morning) GlassLab**, the third (Roger: "excellent no work on what?").',
     '**since round 35 (30 November 2026, morning) GlassLab**, the third (Roger: "excellent no work on what?"), **and since round 36 (30 '
     'November 2026, late morning) TippettLab**, the fourth (Roger: "Go!").'),
    ('[the change note](../docs/changes/GlassLab_beta_ver01_CHANGES.md), `verify/verify_GlassLab_beta_ver01.py`, `verify/round35/` |',
     '[the change note](../docs/changes/GlassLab_beta_ver01_CHANGES.md), `verify/verify_GlassLab_beta_ver01.py`, `verify/round35/` |\n'
     '| `TippettLab_beta_ver01.txt` | Testing a method, for the second volume: the Tippett plot of a validation study\'s same-source and '
     'different-source LRs, with a red line that a finger drags and the share of each kind larger than it, in Aitken and Taroni\'s style or '
     'Morrison\'s, or as bars; the rates of misleading evidence; what Cllr charges each LR (the Handbook\'s Figure 20.12), with Cllr min by PAV '
     'and Cllr cal; seven practice sets, the student\'s own lists, a shift, a stretch and Calibrate; eight help pages, and `TP_VALS` in Home. '
     'Written new. | [the change note](../docs/changes/TippettLab_beta_ver01_CHANGES.md), `verify/verify_TippettLab_beta_ver01.py`, '
     '`verify/round36/` |'),
])

VCPARA = ('Three files went to the calculator, and each Checked file was collected before anything ran. The first file\'s Check said '
          '"Syntax Error" (below). The second file, Checked at 10:11 ("No errors in the program"), was toured whole (`vc_first_file/`, %d '
          'captures), and its tour showed three things to fix. The final file was Checked at 10:35 and toured the same way, every stage from '
          'the opening page to Quit with no stop, %d captures (`vc/`), and its checked file is the one in '
          '`candidates/TippettLab_beta_ver01_checked.zip`. `vc_numbers.py` set every text with a digit of %d of those captures beside the '
          'harness\'s for the same keys: %s texts, %s found by tesseract, and the other %d read by eye in the cut-outs of `vc_look.py` (%d '
          'sheets), all as the harness drew them. The returned line was read whole in the catalog\'s box, and each refusal captured said that '
          'nothing was changed.' % (NCAP1, NCAP, NREAD, n(NTXT), n(NTES), NEYE, VL))
edit('docs/changes/TippettLab_beta_ver01_CHANGES.md', [
    ('NCHK checks, 0 failed', '%d checks, 0 failed' % NCHK),
    ('NMON runs, NMON OK, TMON s', '%s runs, %s OK, %s s' % (n(NMON), n(NMON), n(TMON))),
    ('NLAB runs, PASS: LABSCR different screens and LABTXT different texts', '%d runs, PASS: %s different screens and %s different texts'
     % (NLAB, n(LSCR), n(LTXT))),
    ('VCPARA', VCPARA),
    ('VCSIZE KB after Check', '%s KB while it ran' % SIZE),
])
print('numbers: %d checks; monkey %d in %d s; labels %d (%d screens, %d texts); %d captures (first file %d); %d read, %d texts, '
      '%d by tesseract, %d by eye; %d sheets; %s KB' % (NCHK, NMON, TMON, NLAB, LSCR, LTXT, NCAP, NCAP1, NREAD, NTXT, NTES, NEYE, VL, SIZE))
