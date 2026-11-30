#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzp.py -- round 37 (30 Nov 2026): Lessons Learned v7zzp from v7zzo, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzp" block at the top; in section 5,
the case scan that ran before the calculator and found two pairs; in section 11, the area under an ROC curve by
trapezoids, and a chart's top of at least 1%; in section 12, the share right among suspect choices and the share of
guilty suspects; in section 14, rules 69 to 71; in section 15, the candidate LineupLab beta ver01; in section 16,
LineupLab's tour.  The numbers are read from the round's records (the verify script's output, the monkey test's, the
labels' run, the tour's captures and log, and vc_numbers.py's output).  Then it removes v7zzo (git keeps it).

Run from the repository's root, after the checks and the tour:   python3 verify/round37/make_ll_v7zzp.py
"""
import io, os, re, sys, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzo.md', 'docs/lessons-learned_v7zzp.md'
s = io.open(OLD, encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


def n(x):
    return '{:,}'.format(x)


def rd(p):
    return io.open(p, encoding='utf-8').read()


def grab(pat, text):
    m = re.search(pat, text, re.S)
    if not m: sys.exit('BUILD STOPPED: no %r' % pat)
    return m.groups()


NCHK = int(grab(r'(\d+) checks, 0 failed', rd('verify/verify_LineupLab_beta_ver01_output.txt').strip().split('\n')[-1])[0])
MO = rd('verify/monkey_LineupLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'LineupLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round37/monkey_labels_LineupLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'LineupLab_beta_ver01: (\d+) runs', LB)[0])
NCAP = len([f for f in os.listdir('verify/round37/vc') if f.endswith('.png')])
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, '
                                               r'(\d+) to read by eye', rd('verify/round37/vc_numbers_output.txt').strip().split('\n')[-1]))
TOUR0, TOUR1 = grab(r'=== start (\d\d:\d\d):\d\d.*=== end (\d\d:\d\d):\d\d', rd('verify/round37/vc_tour_log.txt'))
CHECK1, CHECKT = '12:43', '12:56'

# ---------------------------------------------------------------- the title, and what changed
rep('*Roger Metcalf & Claude · v7zzo · 30 November 2026, round 36: TippettLab, the fourth program for the second volume, and what its checks found:',
    '*Roger Metcalf & Claude · v7zzp · 30 November 2026, round 37: LineupLab, the fifth program for the second volume, and what its sources '
    'taught: a table read cell by cell from an article\'s XML, counts recovered from a table of rates, and a case scan that ran before the '
    'calculator (v7zzo 30 November 2026, round 36: TippettLab, the fourth program for the second volume, and what its checks found:', 'title')
rep('**What changed in v7zzo** (30 Nov 2026, late morning;',
    '**What changed in v7zzp** (30 Nov 2026, afternoon; round 37, `verify/round37/README.md`: LineupLab beta ver01, the fifth program for the '
    'second volume of the Statisticles books, on eyewitness identification: ROC curves for police lineups, and how often a witness who chose '
    'the suspect was right at each level of confidence; a candidate in `candidates/`, not one of the 36 *Statisticles*):\n\n'
    '- **A study\'s counts come from its table\'s cells** (§14 rule 69). The counts of Seale-Carlisle and Mickes (2016), an open-access '
    'article (CC BY 4.0), were read cell by cell from its full text as Europe PMC serves it in XML, and they add up to the four numbers of '
    'lineups that the article\'s text gives and give back every rate of its Table 2. A web page\'s summary of a table is not the table: the '
    'web reader\'s copy of another article\'s table matched that article\'s total but could not be trusted cell by cell, and the PDF itself '
    'came back as a page that checks for a person ("Just a moment"), which is not to be got around.\n'
    '- **Counts can be recovered from a table of rates, when only one set fits** (§14 rule 70). Mickes, Flowe and Wixted (2012) give rates '
    'with three decimals and the number of participants, 556. Of all the numbers of lineups of each kind from 1 to 556, only 135, 141, 132 '
    'and 148 give whole counts that reproduce all 40 rates of Experiment 2 and add up to 556; for Experiment 1 more than one set fits, so '
    'it was not used. The help says where the counts come from.\n'
    '- **The case scan before the calculator found two pairs** (§5, rule 67). `tools/case_scan_v3.py --strict` found the variables `luK` '
    'and `luOf` beside the routines `luK` and `luOf` (GlassLab\'s helper for a power of ten, and the routine that writes "220 of 571") in '
    'the first build, before any calculator saw it, and the first file\'s Check said "No errors in the program".\n'
    '- **An area worked out another way than the article\'s is named for what it is** (§11, §14 rule 71). LineupLab adds up trapezoids '
    'under the ROC points: 0.0163 and 0.00927 for US and UK lineups, where the article, with the statistics package pROC, gave 0.017 and '
    '0.010; why they differ is not known. Both say that the US lineups are better, and the help gives neither number.\n'
    '- **A chart\'s top of at least 1%%** (§11). A step of 1, 2 or 5 times a power of ten from a tiny rate made tick labels like '
    '"0.0002%%" that would have run off the left edge; the top is at least 1%% now.\n\n'
    '**What changed in v7zzo** (30 Nov 2026, late morning;'.replace('%%', '%'), 'what changed')

# ---------------------------------------------------------------- section 5
rep('so rule 58 stands for the verify scripts, which look names up ignoring case, and because two '
    'variables that differ only in case have not been tried on the calculator. `case_scan_v3.py --strict` reports both kinds; run it before a '
    'file goes to the calculator (rule 67).',
    'so rule 58 stands for the verify scripts, which look names up ignoring case, and because two '
    'variables that differ only in case have not been tried on the calculator. `case_scan_v3.py --strict` reports both kinds; run it before a '
    'file goes to the calculator (rule 67).\n'
    '- **The helpers that a new program copies bring their names with them** (v7zzp). LineupLab copied GlassLab\'s small routines with the '
    'prefix changed, and two of its own variables, `luK` (the number of levels) and `luOf` (a lineup size of the student\'s form), were then '
    'spelled like two routines, `luK` (GlassLab\'s `glK`, a power of ten) and `luOf` (its own "220 of 571"). The case scan found both before '
    'the file went to the calculator; they are `luNL` and `luW1` to `luW6` now.', 'section 5')

# ---------------------------------------------------------------- section 11
rep('\n## 12 · Statistical wording',
    '\n- **The area under an ROC curve, by trapezoids** (v7zzp; LineupLab\'s `luArea`, `luYat`). From (0, 0) along the points from the '
    'highest level of confidence down, each piece of the curve a straight line, up to q, the smaller of the two curves\' last false ID '
    'rates (the article\'s choice), with the height at q on the line between the points on either side. A piece that goes straight up (two '
    'points with the same false ID rate) has no width and adds nothing, and the height of the curve at a column of the shading is read on '
    'the first piece that reaches it and is not upright. The verify script checks both against exact fractions.\n'
    '- **A chart\'s top of at least 1%%** (v7zzp; `luNew`). The top is the first multiple of a step of 1, 2 or 5 times a power of ten at or '
    'above the largest value; for a tiny largest value the tick labels would be long ("0.0002%%"), so the largest value is taken as at least '
    '1%% first.\n'
    '\n## 12 · Statistical wording'.replace('%%', '%'), 'section 11')

# ---------------------------------------------------------------- section 12
rep('\n## 13 · House style',
    '\n- **The share right among suspect choices, and the share of guilty suspects** (v7zzp; LineupLab\'s `luShare`). Of the witnesses who '
    'chose the suspect with a level of confidence, the share who chose the culprit is c / (c + i) as a study gives it, where i is the '
    'innocent-suspect choices (the choices of anyone divided by the lineup\'s size when no one was named as the innocent suspect). It '
    'depends on how often the suspect is guilty, which in a study is about half and in real cases is not known: p h / (p h + (1 − p) f), '
    'Bayes\' theorem, with h and f the group\'s correct and false ID rates. Say "how often suspects are guilty" on the screen, not "base '
    'rate", and give the counts behind each share, because a group of few witnesses moves far by chance.\n'
    '\n## 13 · House style', 'section 12')

# ---------------------------------------------------------------- section 14
rep('which at 40 digits loses an x below 1E−40; and a check of numbers below 1E−300 stops there, because the PC harness counts in binary '
    'floats, whose numbers end near 1E−308, where the calculator\'s go on to 1E−499.',
    'which at 40 digits loses an x below 1E−40; and a check of numbers below 1E−300 stops there, because the PC harness counts in binary '
    'floats, whose numbers end near 1E−308, where the calculator\'s go on to 1E−499.\n'
    '69. **A study\'s counts come from the cells of its table** (v7zzp). Read them from the article\'s own text (an open-access article\'s '
    'XML, cell by cell), keep that text with the round when its licence allows, and check the counts against every number the article prints '
    '(its totals, its rates); never type them from a picture, and never take them from a web reader\'s summary.\n'
    '70. **Counts from a table of rates only when one set fits** (v7zzp). Search every number of lineups that the article\'s total allows; '
    'use the counts only when one combination gives back every rate and the total, and say on the screen where they come from.\n'
    '71. **A number worked out another way than the article\'s is the program\'s own** (v7zzp). Name the method (LineupLab\'s trapezoids, the '
    'article\'s pROC) and do not print the article\'s number as the program\'s; say what both show.', 'section 14')

# ---------------------------------------------------------------- section 15
rep('**A fourth candidate, not one of the 36** (round 36, v7zzo, 30 Nov 2026):',
    '**A fifth candidate, not one of the 36** (round 37, v7zzp, 30 Nov 2026): **LineupLab** beta ver01 (`candidates/LineupLab_beta_ver01.txt`), '
    'the fifth program for the second volume: is a sure witness a right one? The ROC curves of two kinds of lineup, with the area under '
    'each shaded and red rings that Left, Right and a tap move along them, and a panel with both rates, their ratio and the area; and, on a '
    'second page, how often a witness who chose the suspect was right in each group of confidence, beside the dotted line on which the share '
    'right equals the confidence, at the study\'s own share of guilty suspects or one that the student sets. Two published studies, '
    'Seale-Carlisle and Mickes (2016), US and UK lineups, and Mickes, Flowe and Wixted (2012), a lineup with a look-alike innocent suspect, and '
    'the student\'s own counts. Its verify script: %d checks, 0 failed; the monkey test: %s runs, %s OK; its labels under random use: %d runs, '
    'PASS. Checked file: `candidates/LineupLab_beta_ver01_checked.zip`. Not yet run on a G1 or a G2.\n\n'
    '**A fourth candidate, not one of the 36** (round 36, v7zzo, 30 Nov 2026):' % (NCHK, n(NMON), n(NMON), NLAB), 'section 15')

# ---------------------------------------------------------------- section 16
rep('**TippettLab beta ver01 on the Virtual Calculator (v7zzo; 30 Nov 2026, 10:35 to 10:46,',
    '**LineupLab beta ver01 on the Virtual Calculator (v7zzp; 30 Nov 2026, %s to %s, `verify/round37/vc_record.txt`).** The first file was '
    'Checked at %s ("No errors in the program") and toured whole, and its tour showed three wordings to make plainer. The final file was '
    'Checked at %s, collected before anything ran, and toured whole from the Program Catalog, every stage with no stop, %d captures; '
    '`vc_numbers.py` set every text with a digit of %d of them beside the harness\'s for the same keys: %s texts, %s found by tesseract, and '
    'the other %d read by eye in the cut-outs of `vc_look.py`, all as the harness drew them.\n\n'
    '**TippettLab beta ver01 on the Virtual Calculator (v7zzo; 30 Nov 2026, 10:35 to 10:46,' % (CHECKT, TOUR1, CHECK1, CHECKT, NCAP, NREAD, n(NTXT), n(NTES), NEYE),
    'section 16')

io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['git', 'rm', '-q', OLD], check=True)
print('wrote %s (%d lines); removed %s' % (NEW, s.count('\n'), OLD))
