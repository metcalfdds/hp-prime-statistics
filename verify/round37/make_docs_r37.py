#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r37.py -- round 37 (30 Nov 2026): the front documents for the candidate LineupLab beta ver01 and Lessons
Learned v7zzp, by exact replacements (each old text must stand the number of times given, or the run stops).  The
numbers come from the round's own records: the verify script's saved output, the monkey test's, the labels' run, the
tour's captures, log and vc_numbers.py's output, and the record of the tour.

Changes README.md, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md, docs/test-status.md and candidates/README.md,
and fills in the numbers of docs/changes/LineupLab_beta_ver01_CHANGES.md.  Run from the repository's root, after the
checks and after make_ll_v7zzp.py:
    python3 verify/round37/make_docs_r37.py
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


NCHK = int(grab(r'(\d+) checks, 0 failed', rd('verify/verify_LineupLab_beta_ver01_output.txt').strip().split('\n')[-1])[0])
MO = rd('verify/monkey_LineupLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'LineupLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round37/monkey_labels_LineupLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'LineupLab_beta_ver01: (\d+) runs', LB)[0])
LSCR, LTXT = (int(x) for x in grab(r'(\d+) different screens, (\d+) different texts', LB))
NCAP = len([f for f in os.listdir('verify/round37/vc') if f.endswith('.png')])
NCAP1 = len([f for f in os.listdir('verify/round37/vc_first_file/vc') if f.endswith('.png')])
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, '
                                               r'(\d+) to read by eye', rd('verify/round37/vc_numbers_output.txt').strip().split('\n')[-1]))
VL = len([f for f in os.listdir('verify/round37') if re.match(r'vc_look_\d+\.png$', f)])
SIZE = grab(r'LineupLab_beta_ver01 at (\d+) KB', rd('verify/round37/vc_record.txt'))[0]

for f in ('README.md', 'START_HERE.md', 'docs/README.md', 'CLAUDE.md'):
    k = rd(f).count('lessons-learned_v7zzo.md')
    if k == 0 and rd(f).count('lessons-learned_v7zzp.md') > 0:
        continue                                     # a run that stopped later had changed the links already
    edit(f, [('lessons-learned_v7zzo.md', 'lessons-learned_v7zzp.md', k)])

edit('README.md', [
    ('**not yet run on a G1 or a G2** ([round 36](verify/round36/README.md)).',
     '**not yet run on a G1 or a G2** ([round 36](verify/round36/README.md)).\n\n'
     '**LineupLab** (beta ver01, 30 November 2026): eyewitness identification, and the fifth program for the second volume. A witness to a '
     'crime is shown a lineup, the police\'s suspect among fillers who are known to be innocent, chooses someone or no one, and says how sure '
     'the choice is. LineupLab draws the ROC curve of two kinds of lineup: at each level of confidence and above, how often the culprit was '
     'chosen in lineups that held him, against how often an innocent suspect was chosen in lineups that did not, with the area under each '
     'curve shaded and red rings that Left, Right and a tap move along the curves. A second page shows how often a witness who chose the '
     'suspect was right, in each group of confidence, beside the line on which the share right equals the confidence, and the student can '
     'change how often the suspects are guilty. The counts are those of two published studies, US and UK lineups (Seale-Carlisle and '
     'Mickes, 2016) and a lineup with a look-alike innocent suspect (Mickes, Flowe and Wixted, 2012), or the student\'s own. Checked and run '
     'on the Virtual Calculator; **not yet run on a G1 or a G2** ([round 37](verify/round37/README.md)).'),
])

edit('CLAUDE.md', [
    ('and since round 36 (30 Nov 2026, late morning) TippettLab, the fourth.',
     'since round 36 (30 Nov 2026, late morning) TippettLab, the fourth, and since round 37 (30 Nov 2026, afternoon) LineupLab, the fifth.'),
    ('round 36\'s (30 Nov 2026, late morning: the candidate TippettLab, the fourth program for the second volume, with its Virtual Calculator '
     'tour, fact 13 of `tools/prime_facts_v1.py` and Lessons Learned v7zzo) is the newest',
     'round 37\'s (30 Nov 2026, afternoon: the candidate LineupLab, the fifth program for the second volume, with its Virtual Calculator tour, '
     'the two studies\' counts read from their sources by `verify/round37/read_sources.py`, and Lessons Learned v7zzp) is the newest, round '
     '36\'s (30 Nov 2026, late morning: the candidate TippettLab, the fourth program for the second volume, with its Virtual Calculator '
     'tour, fact 13 of `tools/prime_facts_v1.py` and Lessons Learned v7zzo) the one before it'),
    ('`verify/round35/vc_numbers.py`, `verify/round36/vc_numbers.py`;',
     '`verify/round35/vc_numbers.py`, `verify/round36/vc_numbers.py`, `verify/round37/vc_numbers.py`;'),
])

edit('verify/README.md', [
    ('**TippettLab beta ver01, a fourth candidate for the second volume** (30 November 2026, late morning, round 36;',
     '**LineupLab beta ver01, a fifth candidate for the second volume** (30 November 2026, afternoon, round 37; '
     '`candidates/LineupLab_beta_ver01.txt`; `verify/round37/`, whose README is the round\'s account): `verify_LineupLab_beta_ver01.py` and '
     'its saved output, %d checks, 0 failures (S, the source, with `tools/case_scan_v3.py --strict`, the fleet\'s names, the helpers that are '
     'GlassLab\'s, the two studies\' counts against their sources and every claim of the help; A, the arithmetic against exact fractions, '
     '`round37/lineup_ref.py`, and `round37/lineup12_model.py`, a model of the calculator\'s 12 digits; B, every key, tap, form, refusal and '
     'menu; D, the layout); the monkey test, %s runs, %s OK (`monkey_LineupLab_beta_ver01_output.txt`); and in `round37/`, the counts read '
     'from the sources (`read_sources.py`, with the open-access article\'s XML in `sources/`), its labels under random use (%d runs, PASS), '
     'the short quotations of the Handbook that the help relies on, the Virtual Calculator\'s tours of the first and the final file, '
     '`vc_numbers.py` and `vc_look.py`.\n\n'
     '**TippettLab beta ver01, a fourth candidate for the second volume** (30 November 2026, late morning, round 36;' % (NCHK, n(NMON), n(NMON), NLAB)),
])

edit('docs/test-status.md', [
    ('- **30 November 2026, late morning: round 36. A fourth candidate for the second volume, TippettLab beta ver01,',
     '- **30 November 2026, afternoon: round 37. A fifth candidate for the second volume, LineupLab beta ver01, and Lessons Learned v7zzp '
     '(`verify/round37/README.md`).** LineupLab shows ROC curves for police lineups and how often a witness who chose the suspect was right at '
     'each level of confidence, for two published studies and the student\'s own counts. The counts of Seale-Carlisle and Mickes (2016) were '
     'read cell by cell from the open-access article\'s XML and checked against its totals and its rates; those of Mickes, Flowe and Wixted '
     '(2012), whose table gives rates, are the only whole numbers that give back its 40 rates and its 556 witnesses. Its verify script: %d '
     'checks, 0 failed; the monkey test: %s runs, %s OK; its labels under random use: %d runs, PASS. `tools/case_scan_v3.py --strict`, run '
     'before the calculator, found two variables spelled like routines, and the first file passed Check. Its tour (%d captures) showed three '
     'wordings to make plainer; the final file\'s tour (%d captures, every number of %d of them beside the harness\'s: %s texts, %s found by '
     'tesseract, %d read by eye) showed them fixed. **Not yet run on a G1 or a G2.**\n'
     '- **30 November 2026, late morning: round 36. A fourth candidate for the second volume, TippettLab beta ver01,'
     % (NCHK, n(NMON), n(NMON), NLAB, NCAP1, NCAP, NREAD, n(NTXT), n(NTES), NEYE)),
])

edit('candidates/README.md', [
    ('**and since round 36 (30 November 2026, late morning) TippettLab**, the fourth (Roger: "Go!").',
     '**since round 36 (30 November 2026, late morning) TippettLab**, the fourth (Roger: "Go!"), **and since round 37 (30 November 2026, '
     'afternoon) LineupLab**, the fifth (Roger: "go ahead with any program you want to work on, don\'t wait for me!").'),
    ('[the change note](../docs/changes/TippettLab_beta_ver01_CHANGES.md), `verify/verify_TippettLab_beta_ver01.py`, `verify/round36/` |',
     '[the change note](../docs/changes/TippettLab_beta_ver01_CHANGES.md), `verify/verify_TippettLab_beta_ver01.py`, `verify/round36/` |\n'
     '| `LineupLab_beta_ver01.txt` | Eyewitness identification, for the second volume: the ROC curves of two kinds of lineup, with the area '
     'under each shaded and red rings that move along them, and how often a witness who chose the suspect was right in each group of '
     'confidence, at the study\'s own share of guilty suspects or one that the student sets; two published studies (US and UK lineups, 2016, '
     'and a look-alike suspect, 2012) and the student\'s own counts; eight help pages, and `LU_VALS` in Home. Written new. | '
     '[the change note](../docs/changes/LineupLab_beta_ver01_CHANGES.md), `verify/verify_LineupLab_beta_ver01.py`, `verify/round37/` |'),
])

VCPARA = ('Two files went to the calculator, and each Checked file was collected before anything ran. The first file, Checked at 12:43 '
          '("No errors in the program"), was toured whole (`vc_first_file/`, %d captures), and its tour showed three wordings to make '
          'plainer, which were changed, with a fourth that the tour did not reach. The final file was Checked at 12:56 and toured the same way, every stage from the opening page to Quit with no stop, %d '
          'captures (`vc/`), and its checked file is the one in `candidates/LineupLab_beta_ver01_checked.zip`. `vc_numbers.py` set every '
          'text with a digit of %d of those captures beside the harness\'s for the same keys: %s texts, %s found by tesseract, and the other '
          '%d read by eye, in the cut-outs of `vc_look.py` (%d sheets) or in their captures, all as the harness drew them. The returned line '
          'was read whole in the catalog\'s box, and each refusal captured said that nothing was changed.' % (NCAP1, NCAP, NREAD, n(NTXT), n(NTES), NEYE, VL))
edit('docs/changes/LineupLab_beta_ver01_CHANGES.md', [
    ('NCHK checks, 0 failed', '%d checks, 0 failed' % NCHK),
    ('NMON runs, NMON OK, TMON s', '%s runs, %s OK, %s s' % (n(NMON), n(NMON), n(TMON))),
    ('NLAB runs, PASS: LABSCR different screens and LABTXT different texts', '%d runs, PASS: %s different screens and %s different texts'
     % (NLAB, n(LSCR), n(LTXT))),
    ('VCPARA', VCPARA),
    ('VCSIZE KB while it ran', '%s KB while it ran' % SIZE),
])
print('numbers: %d checks; monkey %d in %d s; labels %d (%d screens, %d texts); %d captures (first file %d); %d read, %d texts, '
      '%d by tesseract, %d by eye; %d sheets; %s KB' % (NCHK, NMON, TMON, NLAB, LSCR, LTXT, NCAP, NCAP1, NREAD, NTXT, NTES, NEYE, VL, SIZE))
