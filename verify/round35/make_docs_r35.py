#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r35.py -- round 35 (30 Nov 2026): the front documents for the candidate GlassLab beta ver01, tools/case_scan_v3.py
and Lessons Learned v7zzn, by exact replacements (each old text must stand the number of times given, or the run stops).  The
numbers come from the round's own records: the verify script's saved output, the monkey test's, the labels' run, the tour's
captures and vc_numbers.py's output.

Changes README.md, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md, docs/test-status.md and candidates/README.md, and
fills in the numbers of docs/changes/GlassLab_beta_ver01_CHANGES.md.  Run from the repository's root, after the checks and after
make_ll_v7zzn.py:
    python3 verify/round35/make_docs_r35.py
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


NCHK = int(grab(r'(\d+) checks, 0 failed', rd('verify/verify_GlassLab_beta_ver01_output.txt').strip().split('\n')[-1])[0])
MO = rd('verify/monkey_GlassLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'GlassLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round35/monkey_labels_GlassLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'GlassLab_beta_ver01: (\d+) runs', LB)[0])
LSCR, LTXT = (int(x) for x in grab(r'(\d+) different screens, (\d+) different texts', LB))
NCAP = len([f for f in os.listdir('verify/round35/vc') if f.endswith('.png')])
NCAP1 = len([f for f in os.listdir('verify/round35/vc_first_file/vc') if f.endswith('.png')])
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, '
                                               r'(\d+) to read by eye', rd('verify/round35/vc_numbers_output.txt').strip().split('\n')[-1]))
VL = len([f for f in os.listdir('verify/round35') if re.match(r'vc_look_\d+\.png$', f)])

for f, k in (('README.md', 3), ('START_HERE.md', 2), ('docs/README.md', 1), ('CLAUDE.md', 1)):
    if rd(f).count('lessons-learned_v7zzm.md') == 0 and rd(f).count('lessons-learned_v7zzn.md') == k:
        continue                                     # a run that stopped later had changed the links already
    edit(f, [('lessons-learned_v7zzm.md', 'lessons-learned_v7zzn.md', k)])

edit('README.md', [
    ('its help says where the printed numbers differ and why. Its numbers are written with no more digits than the calculator\'s 12 keep, a rule that '
     'its own tour on the Virtual Calculator taught. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** '
     '([round 33](verify/round33/README.md)).',
     'its help says where the printed numbers differ and why. Its numbers are written with no more digits than the calculator\'s 12 keep, a rule that '
     'its own tour on the Virtual Calculator taught. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** '
     '([round 33](verify/round33/README.md)).\n\n'
     '**GlassLab** (beta ver01, 30 November 2026): glass, and the third program for the second volume. A window is broken at a crime '
     'scene, and fragments of glass are found on a suspect\'s clothing; an examiner measures both and can answer in one of two ways. '
     'The first way is the match interval of the ASTM standards, which gives a yes or a no: for each element of the glass, an interval '
     'around the mean of the window\'s measurements, and the glasses are called distinguishable if the mean of the glass found falls '
     'outside any interval. GlassLab draws a row for each element of the *Handbook of Forensic Statistics*\' Table 18.1, a finger '
     'drags k, the number of SDs on each side of the mean, and the answer changes from "distinguishable" to "not distinguishable" '
     'at k = 6.62, though no measurement has changed. A second page shows how often the interval calls two windows that truly '
     'differ by a few percent the same. The second way is the likelihood ratio for the refractive index (how much glass bends '
     'light), with Aitken and Taroni\'s formula and Lambert and Evett\'s 2,269 windows drawn as a sum of small bumps, whose width a '
     'finger drags, beside Evett\'s two-stage approach and its coincidence probability. It has seven examples from the Handbook, '
     'Aitken and Taroni (2004) and Lucy (2005), each worked again with every digit, and its help names two slips in those sources. '
     'Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** ([round 35](verify/round35/README.md)).'),
])

edit('CLAUDE.md', [
    ('and since round 33 (30 Nov 2026) ProfileLab, the second.',
     'since round 33 (30 Nov 2026) ProfileLab, the second, and since round 35 (30 Nov 2026, morning) GlassLab, the third.'),
    ('and on a new program `python3 tools/case_scan_v2.py FILE`: the gate does not run it,',
     'and on a new program `python3 tools/case_scan_v3.py --strict FILE`: the gate does not run it,'),
    ('which the harness, the gate and v1 all passed; 29 Nov 2026).',
     'which the harness, the gate and v1 all passed; 29 Nov 2026), and, since v3, any two names of the file that differ only in case, '
     'of any kind (GlassLab\'s first draft had the variables `glOd` and `glOD`, which v2 did not compare and the verify script\'s '
     'lookup took one for the other; 30 Nov 2026), each an error with `--strict`.'),
    ('(15 Nov 2026; v2 of 28 Nov 2026 tells two labeled names apart).',
     '(15 Nov 2026; v2 of 28 Nov 2026 tells two labeled names apart, and since 30 Nov 2026 it finds the last rows of a Program '
     'Catalog whose number of rows is a multiple of five).'),
    ('round 34\'s (30 Nov 2026, night: the candidate LRLab beta ver02, with the fixes that a model of the calculator\'s 12 digits found '
     'in beta ver01, and its Virtual Calculator tour, Lessons Learned v7zzm) is the newest, round 33\'s',
     'round 35\'s (30 Nov 2026, morning: the candidate GlassLab, the third program for the second volume, with its Virtual Calculator '
     'tour, `tools/case_scan_v3.py` and Lessons Learned v7zzn) is the newest, round 34\'s (30 Nov 2026, night: the candidate LRLab beta '
     'ver02, with the fixes that a model of the calculator\'s 12 digits found in beta ver01, and its Virtual Calculator tour, Lessons '
     'Learned v7zzm) the one before it, round 33\'s'),
    ('`verify/round33/vc_numbers.py`, `verify/round34/vc_numbers.py`;',
     '`verify/round33/vc_numbers.py`, `verify/round34/vc_numbers.py`, `verify/round35/vc_numbers.py`;'),
])

edit('verify/README.md', [
    ('**LRLab beta ver02** (30 November 2026, night, round 34;',
     '**GlassLab beta ver01, a third candidate for the second volume** (30 November 2026, morning, round 35; '
     '`candidates/GlassLab_beta_ver01.txt`; `verify/round35/`, whose README is the round\'s account): `verify_GlassLab_beta_ver01.py` '
     'and its saved output, %d checks, 0 failures (S, the source, with `tools/case_scan_v3.py --strict` and the fleet\'s names; A, the '
     'arithmetic against `round35/glass_ref.py`, Aitken and Taroni\'s Table 10.6, an adaptive integral and `round35/glass12_model.py`, '
     'a model of the calculator\'s 12 digits; B, every key, tap, drag, form, refusal and menu; D, the layout); the monkey test, %s '
     'runs, %s OK (`monkey_GlassLab_beta_ver01_output.txt`); and in `round35/`, its labels under random use (%d runs, PASS), the '
     'record of Lambert and Evett\'s windows, the Virtual Calculator\'s tours of the first and the final file, `vc_numbers.py` and '
     '`vc_look.py`.\n\n'
     '**LRLab beta ver02** (30 November 2026, night, round 34;' % (NCHK, n(NMON), n(NMON), NLAB)),
])

edit('docs/test-status.md', [
    ('- **30 November 2026, night: round 34. LRLab beta ver02, and Lessons Learned v7zzm (`verify/round34/README.md`).**',
     '- **30 November 2026, morning: round 35. A third candidate for the second volume, GlassLab beta ver01, `tools/case_scan_v3.py`, '
     'and Lessons Learned v7zzn (`verify/round35/README.md`).** GlassLab compares glass two ways: the match interval of the ASTM '
     'standards, a row for each element with k dragged by a finger, with how often the interval calls two different windows the '
     'same; and the likelihood ratio for the refractive index, with a sum of bumps over Lambert and Evett\'s 2,269 windows. Its verify '
     'script: %d checks, 0 failed; the monkey test: %s runs, %s OK; its labels under random use: %d runs, PASS. On the Virtual '
     'Calculator two files were Checked and toured whole: the first file\'s tour (%d captures) showed a column of distances with zeros '
     'that were never worked out, a sum of bumps squeezed into the bottom of its chart, and help pages with abbreviations that they '
     'did not explain, and the final file\'s (%d captures, every number of %d of them beside the harness\'s: %s texts, %s found by '
     'tesseract, %d read by eye) showed each one fixed. The round also wrote `tools/case_scan_v3.py`, which reports any two names '
     'of a program that differ only in case, and fixed the Virtual Calculator\'s driver, which could not reach the last rows of a '
     'Program Catalog of 45 rows. **Not yet run on a G1 or a G2.**\n'
     '- **30 November 2026, night: round 34. LRLab beta ver02, and Lessons Learned v7zzm (`verify/round34/README.md`).**'
     % (NCHK, n(NMON), n(NMON), NLAB, NCAP1, NCAP, NREAD, n(NTXT), n(NTES), NEYE)),
])

edit('candidates/README.md', [
    ('**and since round 33 (30 November 2026) ProfileLab**, the second (Roger: "Well work on something").',
     '**since round 33 (30 November 2026) ProfileLab**, the second (Roger: "Well work on something"), **and since round 35 (30 '
     'November 2026, morning) GlassLab**, the third (Roger: "excellent no work on what?").'),
    ('o expect; seven examples and `PF_VALS` in Home. Numbers written with no more digits than the calculator\'s 12 keep. Written new. | '
     '[the change note](../docs/changes/ProfileLab_beta_ver01_CHANGES.md), `verify/verify_ProfileLab_beta_ver01.py`, `verify/round33/` |',
     'o expect; seven examples and `PF_VALS` in Home. Numbers written with no more digits than the calculator\'s 12 keep. Written new. | '
     '[the change note](../docs/changes/ProfileLab_beta_ver01_CHANGES.md), `verify/verify_ProfileLab_beta_ver01.py`, `verify/round33/` |\n'
     '| `GlassLab_beta_ver01.txt` | Glass, for the second volume: the match interval of the ASTM standards, a row for each element of '
     'the *Handbook of Forensic Statistics*\' Table 18.1 with k dragged by a finger, the smallest k that puts every element inside, and '
     'a page of how often the interval calls two windows that truly differ the same; the likelihood ratio for the refractive index '
     '(Aitken and Taroni\'s equation 10.13) with a sum of bumps over Lambert and Evett\'s 2,269 windows, whose width a finger drags, '
     'beside Evett\'s two-stage approach; seven examples, nine help pages, and `GL_VALS` in Home. Written new. | '
     '[the change note](../docs/changes/GlassLab_beta_ver01_CHANGES.md), `verify/verify_GlassLab_beta_ver01.py`, `verify/round35/` |'),
])

VCPARA = ('Two files were Checked ("No errors in the program"), each collected before anything ran; the first Check stopped at once, '
          'because the driver could not reach the last rows of the Program Catalog (below). The first file (08:22) was toured whole '
          '(`vc_first_file/`, %d captures). The final file (08:48) was toured the same way, every stage from the opening page to Quit '
          'with no stop, %d captures (`vc/`), and its checked file is the one in `candidates/GlassLab_beta_ver01_checked.zip`. '
          '`vc_numbers.py` set every text with a digit of %d of those captures beside the harness\'s for the same keys: %s texts, '
          '%s found by tesseract, and the other %d read by eye in the cut-outs of `vc_look.py` (%d sheets), all as the harness drew '
          'them. The returned line was read whole in the catalog\'s box, and each refusal captured said that nothing was changed.'
          % (NCAP1, NCAP, NREAD, n(NTXT), n(NTES), NEYE, VL))
edit('docs/changes/GlassLab_beta_ver01_CHANGES.md', [
    ('NCHK checks, 0 failed', '%d checks, 0 failed' % NCHK),
    ('NMON runs, NMON OK, TMON s', '%s runs, %s OK, %s s' % (n(NMON), n(NMON), n(TMON))),
    ('NLAB runs, PASS: LABSCR different screens and LABTXT different texts', '%d runs, PASS: %s different screens and %s different texts'
     % (NLAB, n(LSCR), n(LTXT))),
    ('VCPARA', VCPARA),
    ('VCSIZE KB after Check', '225 KB after Check and 224 KB after a run'),
])
print('numbers: %d checks; monkey %d in %d s; labels %d (%d screens, %d texts); %d captures (first file %d); %d read, %d texts, '
      '%d by tesseract, %d by eye; %d sheets' % (NCHK, NMON, TMON, NLAB, LSCR, LTXT, NCAP, NCAP1, NREAD, NTXT, NTES, NEYE, VL))
