#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r38.py -- round 38 (30 Nov 2026): the front documents for the candidate NetLab beta ver01 and Lessons
Learned v7zzq, by exact replacements (each old text must stand the number of times given, or the run stops).  The
numbers come from the round's own records: the verify script's saved output, the monkey test's, the labels' run, the
tour's captures and vc_numbers.py's output, and returned_sweep.py's output.

Changes README.md, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md, docs/test-status.md and candidates/README.md.
Run from the repository's root, after the checks, the sweep and make_ll_v7zzq.py:
    python3 verify/round38/make_docs_r38.py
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
    m = re.search(pat, text, re.S)
    if not m: sys.exit('STOPPED: no %r' % pat)
    return m.groups()


def n(x):
    return '{:,}'.format(x)


NCHK = int(grab(r'(\d+) checks, 0 failed', rd('verify/verify_NetLab_beta_ver01_output.txt').strip().split('\n')[-1])[0])
MO = rd('verify/monkey_NetLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'NetLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round38/monkey_labels_NetLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'NetLab_beta_ver01: (\d+) runs', LB)[0])
NCAP = len([f for f in os.listdir('verify/round38/vc') if f.endswith('.png')])
NCAP1 = len([f for f in os.listdir('verify/round38/vc_first_file/vc') if f.endswith('.png')])
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, '
                                               r'(\d+) to read by eye', rd('verify/round38/vc_numbers_output.txt').strip().split('\n')[-1]))
SW = rd('verify/round38/returned_sweep_output.txt')
NPROG = int(grab(r'(\d+) programs, \d+ texts that take more than five lines', SW)[0])
LONG = [(m.group(1), int(m.group(2))) for m in re.finditer(r'^programs\s+(\S+)\s+\d+ texts, at most (\d+) lines', SW, re.M)
        if int(m.group(2)) > 5]
LONGTXT = ', '.join('%s (%d lines)' % (nm.split('_beta_')[0], k) for nm, k in LONG)

for f in ('README.md', 'START_HERE.md', 'docs/README.md', 'CLAUDE.md'):
    k = rd(f).count('lessons-learned_v7zzp.md')
    if k == 0 and rd(f).count('lessons-learned_v7zzq.md') > 0:
        continue                                     # a run that stopped later had changed the links already
    edit(f, [('lessons-learned_v7zzp.md', 'lessons-learned_v7zzq.md', k)])

if '**NetLab** (beta ver01' not in rd('README.md'):          # a run that stopped later had added it already
  edit('README.md', [
    ('or the student\'s own. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** ([round 37](verify/round37/README.md)).',
     'or the student\'s own. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** ([round 37](verify/round37/README.md)).\n\n'
     '**NetLab** (beta ver01, 30 November 2026): several pieces of evidence and one question, and the sixth and last program of the plan for the '
     'second volume, for its appendix. A Bayesian network is a picture of such a problem: a box for each thing that is not known for sure, with '
     'its two possible states, and an arrow from one box to another where the first influences the second. NetLab draws two networks, the '
     '*Handbook of Forensic Statistics*\' hit-and-run cab, with an eyewitness, a flake of paint and two fleets of cabs, and a reported DNA match '
     'that a mistake in the laboratory could explain, at each row of Aitken and Taroni\'s Table 13.8. A tap on a state says that it is known, and '
     'every box works out its chances again, with a short dark line at each chance before; Steps shows the question\'s chance after each piece of '
     'evidence, with the likelihood ratio by which each piece multiplied the odds, and Tables and Every show and change every table and every '
     'row. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** ([round 38](verify/round38/README.md)).'),
])

edit('CLAUDE.md', [
    ('and since round 37 (30 Nov 2026, afternoon) LineupLab, the fifth.',
     'since round 37 (30 Nov 2026, afternoon) LineupLab, the fifth, and since round 38 (30 Nov 2026, late afternoon) NetLab, the sixth and last '
     'of the plan for that volume.'),
    ('round 37\'s (30 Nov 2026, afternoon: the candidate LineupLab, the fifth program for the second volume, with its Virtual Calculator tour, '
     'the two studies\' counts read from their sources by `verify/round37/read_sources.py`, and Lessons Learned v7zzp) is the newest, round 36\'s',
     'round 38\'s (30 Nov 2026, late afternoon: the candidate NetLab, the sixth program for the second volume, with its Virtual Calculator tour, '
     'the returned line measured in the Program Catalog\'s box, `returned_lines()` in `tools/msgbox_fit_v1.py` and `verify/round38/'
     'returned_sweep.py`, and Lessons Learned v7zzq) is the newest, round 37\'s (30 Nov 2026, afternoon: the candidate LineupLab, the fifth '
     'program for the second volume, with its Virtual Calculator tour, the two studies\' counts read from their sources by '
     '`verify/round37/read_sources.py`, and Lessons Learned v7zzp) the one before it, round 36\'s'),
    ('`verify/round36/vc_numbers.py`, `verify/round37/vc_numbers.py`;',
     '`verify/round36/vc_numbers.py`, `verify/round37/vc_numbers.py`, `verify/round38/vc_numbers.py`;'),
    ('- **What a program returns must fit its box** (15 Nov 2026). Run from the Program Catalog, the calculator shows the returned line in a box '
     'of five lines of about 26 characters and drops the rest (CICatcher on the Virtual Calculator). Keep the line to about 100 characters, and lay '
     'the longest one a program can give out in the verify script (`box_lines` in `verify/verify_CICatcher_beta2l.py`).',
     '- **What a program returns must fit its box** (15 Nov 2026; measured in round 38, 30 Nov 2026). Run from the Program Catalog, the '
     'calculator shows the returned line in a box of five lines and drops the rest (CICatcher on the Virtual Calculator). The box sets the '
     'program\'s name as the catalog lists it, with its label, a space and the line in quotation marks, and wraps the words at the spaces at '
     'about 180 pixels of its 14-pixel font (on twelve returned boxes of the tours, 179 pixels shown whole and 182 broken); NetLab\'s first file '
     'lost "see NW_VALS" so, where a count of 26 characters a line had called its line five lines. Set the longest line a program can give with '
     '`tools/msgbox_fit_v1.py`\'s `returned_lines(name, line)` in the verify script (`verify/verify_NetLab_beta_ver01.py`, D8), and write "over '
     '99.9%%" there rather than "> 99.9%%", so that no line ends with a sign. `verify/round38/returned_sweep.py` sets every line that the fleet '
     'returned in the harness: %d programs of `programs/` can return a line of more than five lines (%s).' % (len(LONG), LONGTXT)),
])

edit('verify/README.md', [
    ('**LineupLab beta ver01, a fifth candidate for the second volume** (30 November 2026, afternoon, round 37;',
     '**NetLab beta ver01, a sixth candidate for the second volume** (30 November 2026, late afternoon, round 38; '
     '`candidates/NetLab_beta_ver01.txt`; `verify/round38/`, whose README is the round\'s account): `verify_NetLab_beta_ver01.py` and its saved '
     'output, %d checks, 0 failures (S, the source, with `tools/case_scan_v3.py --strict`, the fleet\'s names, every name of NetLab\'s against '
     'every word of the other programs, the helpers that are GlassLab\'s, the sources\' numbers again in exact fractions and every claim of the '
     'help; A, the arithmetic against exact fractions, `round38/net_ref.py`, and `round38/net12_model.py`, a model of the calculator\'s 12 '
     'digits; B, every key, tap, form, refusal and menu; D, the layout, with the returned line set as the Program Catalog\'s box sets it; Z, the '
     'checked file); the monkey test, %s runs, %s OK (`monkey_NetLab_beta_ver01_output.txt`); and in `round38/`, the two networks '
     '(`networks.json`), the short quotations of the sources that the help relies on, its labels under random use (%d runs, PASS), the Virtual '
     'Calculator\'s tours of three files, `vc_numbers.py` and `vc_look.py`, and `returned_sweep.py`, every line that %d programs returned in the '
     'harness, set as the Program Catalog\'s box sets it.\n\n'
     '**LineupLab beta ver01, a fifth candidate for the second volume** (30 November 2026, afternoon, round 37;' % (NCHK, n(NMON), n(NMON), NLAB, NPROG)),
])

edit('docs/test-status.md', [
    ('- **30 November 2026, afternoon: round 37. A fifth candidate for the second volume, LineupLab beta ver01,',
     '- **30 November 2026, late afternoon: round 38. A sixth candidate for the second volume, NetLab beta ver01, and Lessons Learned v7zzq '
     '(`verify/round38/README.md`).** NetLab draws small Bayesian networks, the *Handbook*\'s hit-and-run cab and a reported DNA match at each '
     'row of Aitken and Taroni\'s Table 13.8, and works out every box\'s chances again when a state is made known. Its verify script: %d checks, '
     '0 failed; the monkey test: %s runs, %s OK; its labels under random use: %d runs, PASS. Its first file\'s tour (%d captures) found that '
     'the line NetLab returns took six lines of the Program Catalog\'s box, which shows five; the box was measured on twelve returned boxes, '
     '`tools/msgbox_fit_v1.py` sets a returned line as the box does now, and NetLab\'s line is shorter. The final file\'s tour (%d captures, '
     'every number of %d of them beside the harness\'s: %s texts, %s found by tesseract, %d read by eye) showed it whole. A sweep of what %d '
     'programs return found %d programs of `programs/` that can return a line of more than five lines: %s. **Not yet run on a G1 or a G2.**\n'
     '- **30 November 2026, afternoon: round 37. A fifth candidate for the second volume, LineupLab beta ver01,'
     % (NCHK, n(NMON), n(NMON), NLAB, NCAP1, NCAP, NREAD, n(NTXT), n(NTES), NEYE, NPROG, len(LONG), LONGTXT)),
])

edit('candidates/README.md', [
    ('**and since round 37 (30 November 2026, afternoon) LineupLab**, the fifth (Roger: "go ahead with any program you want to work on, don\'t '
     'wait for me!").',
     '**since round 37 (30 November 2026, afternoon) LineupLab**, the fifth (Roger: "go ahead with any program you want to work on, don\'t '
     'wait for me!"), **and since round 38 (30 November 2026, late afternoon) NetLab**, the sixth and last of the plan for that volume (Roger: '
     '"go ahead with another Statisticle").'),
    ('[the change note](../docs/changes/LineupLab_beta_ver01_CHANGES.md), `verify/verify_LineupLab_beta_ver01.py`, `verify/round37/` |',
     '[the change note](../docs/changes/LineupLab_beta_ver01_CHANGES.md), `verify/verify_LineupLab_beta_ver01.py`, `verify/round37/` |\n'
     '| `NetLab_beta_ver01.txt` | Bayesian networks, for the second volume\'s appendix: boxes and arrows, each box with its two states, a bar '
     'for each state\'s chance now and a short dark line at its chance before; a tap says what is known, and every box works out its chances '
     'again; the *Handbook*\'s hit-and-run cab (an eyewitness, a flake of paint, two fleets) and a reported DNA match at each row of Aitken and '
     'Taroni\'s Table 13.8; Steps, Tables and Every; ten help pages, and `NW_VALS` in Home. Written new. | '
     '[the change note](../docs/changes/NetLab_beta_ver01_CHANGES.md), `verify/verify_NetLab_beta_ver01.py`, `verify/round38/` |'),
])
print('numbers: %d checks; monkey %d in %d s; labels %d; %d captures (first file %d); %d read, %d texts, %d by tesseract, %d by eye; '
      'sweep %d programs, %d of the fleet over five lines: %s' % (NCHK, NMON, TMON, NLAB, NCAP, NCAP1, NREAD, NTXT, NTES, NEYE, NPROG, len(LONG), LONGTXT))
