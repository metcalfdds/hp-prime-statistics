#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzq.py -- round 38 (30 Nov 2026): Lessons Learned v7zzq from v7zzp, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzq" block at the top; in section 5,
a prefix chosen against every word of the other programs; in section 7, the Program Catalog's box for a returned line,
measured; in section 11, a Bayesian network by its rows, and a chance that 12 digits make 1; in section 14, rules 72 to
74, and rule 34's count of a returned line; in section 15, the candidate NetLab beta ver01; in section 16, NetLab's
tour and the result box.  The numbers are read from the round's records (the verify script's output, the monkey test's,
the labels' run, the tour's captures, vc_numbers.py's output and returned_sweep.py's output).  Then it removes v7zzp
(git keeps it).

Run from the repository's root, after the checks, the tour and the sweep:   python3 verify/round38/make_ll_v7zzq.py
"""
import io, os, re, sys, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzp.md', 'docs/lessons-learned_v7zzq.md'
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


VO = rd('verify/verify_NetLab_beta_ver01_output.txt')
NCHK = int(grab(r'(\d+) checks, 0 failed', VO.strip().split('\n')[-1])[0])
NTIE, NON = (int(x) for x in grab(r'but for (\d+) near ties .*?\((\d+) of them exactly on it', VO))
MO = rd('verify/monkey_NetLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'NetLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round38/monkey_labels_NetLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'NetLab_beta_ver01: (\d+) runs', LB)[0])
NCAP = len([f for f in os.listdir('verify/round38/vc') if f.endswith('.png')])
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, '
                                               r'(\d+) to read by eye', rd('verify/round38/vc_numbers_output.txt').strip().split('\n')[-1]))
SW = rd('verify/round38/returned_sweep_output.txt')
NPROG = int(grab(r'(\d+) programs, \d+ texts that take more than five lines', SW)[0])
over = [(m.group(1), m.group(2), int(m.group(3))) for m in re.finditer(r'^(programs|extras|sudoku|candidates)\s+(\S+)\s+\d+ texts, at most (\d+) lines', SW, re.M)]
LONG = [(f, nm, k) for f, nm, k in over if k > 5]
if any(f == 'candidates' for f, nm, k in LONG):
    sys.exit('BUILD STOPPED: a candidate returns a line of more than five lines: %r' % LONG)
LONGTXT = ', '.join('%s (%d lines)' % (nm.split('_beta_')[0], k) for f, nm, k in LONG)
NLONG = len(LONG)

# ---------------------------------------------------------------- the title, and what changed
rep('*Roger Metcalf & Claude · v7zzp · 30 November 2026, round 37: LineupLab, the fifth program for the second volume, and what its sources taught:',
    '*Roger Metcalf & Claude · v7zzq · 30 November 2026, round 38: NetLab, the sixth program for the second volume, and what its checks and its '
    'tour found: a returned line set after the program\'s name with its label, at 179 pixels, a sign alone at the end of a line, a chance that 12 '
    'digits make 1, and near ties within one unit after all (v7zzp 30 November 2026, round 37: LineupLab, the fifth program for the second volume, '
    'and what its sources taught:', 'title')
rep('**What changed in v7zzp** (30 Nov 2026, afternoon;',
    '**What changed in v7zzq** (30 Nov 2026, late afternoon; round 38, `verify/round38/README.md`: NetLab beta ver01, the sixth and last program '
    'of the plan for the second volume of the Statisticles books, for its appendix: small Bayesian networks drawn as boxes and arrows, in which a '
    'tap says what is known and every box works out its chances again; a candidate in `candidates/`, not one of the 36 *Statisticles*):\n\n'
    '- **What a program returns is set after its name with its label, at 179 pixels a line** (§7, §14 rule 72). NetLab\'s first file returned '
    '"NetLab (A reported DNA match): suspect > 99.9%% now, 66.7%% before, LR 1,000,000,000; see NW_VALS", and the Program Catalog\'s box set it in '
    'six lines and showed five, so that "NW_VALS"" was lost. The verify script had counted 26 characters a line and had set the line after '
    '"NetLab()", where the box sets the name as the catalog lists it, NetLab_beta_ver01, a space and the line in quotation marks. On the twelve '
    'returned boxes of the tours of rounds 24 to 38 the widest line shown whole was 179 pixels of the box\'s 14-pixel font and the narrowest that '
    'broke was 182; `tools/msgbox_fit_v1.py`\'s new `returned_lines()` sets a line at 179 pixels, and for NetLab\'s final line it gave the '
    'calculator\'s five lines, line for line. `verify/round38/returned_sweep.py` ran %d programs (the fleet, the bonus and the candidates) in the '
    'harness, once with Esc at the first wait and 100 times under the monkey, and set every line they returned: %d of the fleet can return a line '
    'of more than five lines, %s.\n'
    '- **A sign alone at the end of a line** (§14 rule 73). The box breaks its lines at spaces, so "> 99.9%%" can end one line with ">" and '
    'begin the next with "99.9%%". NetLab\'s returned line writes "over 99.9%%" and "under 0.1%%" where its screens write "> 99.9%%" and "< 0.1%%".\n'
    '- **A chance that is not 1 by the tables stays below 1** (§11, §14 rule 74). The model of the calculator\'s 12 digits found chances printed '
    'as "100%%" that are not 1 by the tables (the other state\'s rows still had chances above 0), because 12 digits had rounded them to 1; NetLab '
    'keeps such a chance at 0.99999999999 (`nwUnder1`), so that the screen says "> 99.9%%".\n'
    '- **Near ties within one unit after all** (§11, rule 62 stands). Over 300 random sets of tables, %d of 406,812 texts (0.10%%) were written by '
    'the model differently from the exact numbers\' texts, and every one of them lies within one unit of its 12th digit of a place where the text '
    'changes, %d of them exactly on it (a half-way point, which typed chances with few decimals often give). The model\'s numbers were off by up to '
    '8.6 units of their 12th digit, and the check first counted texts within 10 units apart for that reason; one unit is enough.\n'
    '- **A prefix free of every word of the other programs** (§5). The first choices for NetLab\'s prefix, `nl` and `nt`, begin locals of '
    'RankLab and of others (`nlCm`, `nlK`, `ntK`), the very names that GlassLab\'s helpers would have become; `nw` matches no word of another '
    'program, and the verify script checks every name of NetLab\'s against every word of the other 41 programs and the bonus.\n'
    '- **Tesseract\'s capitals** (§16). Tesseract read the note "Tap a state ..." as "TapaState", and the tour stopped at its own check; a '
    'tour\'s checks of what tesseract read ignore case.\n\n'
    '**What changed in v7zzp** (30 Nov 2026, afternoon;' % (NPROG, NLONG, LONGTXT, NTIE, NON), 'what changed')

# ---------------------------------------------------------------- section 5
rep('The case scan found both before '
    'the file went to the calculator; they are `luNL` and `luW1` to `luW6` now.',
    'The case scan found both before '
    'the file went to the calculator; they are `luNL` and `luW1` to `luW6` now.\n'
    '- **A new program\'s prefix is chosen against every word of the other programs** (v7zzq). The helpers that a new program copies take its '
    'prefix (GlassLab\'s `glCm` became LineupLab\'s `luCm`), so a prefix whose helpers would spell a word that another program uses, even a '
    'local of another program, puts two things of one spelling into the one pool of names. For NetLab, `nl` and `nt` were the first choices, '
    'and `nlCm`, `nlK` and `ntK` are locals of RankLab and of others; whether the calculator would mix a routine up with another program\'s '
    'local is not known, so they were kept apart, and NetLab\'s prefix is `nw`. Its verify script (S8) checks every routine and every variable '
    'of NetLab against every word of every other program.', 'section 5')

# ---------------------------------------------------------------- section 7
rep('A line of 104 characters was whole there; one of 145 lost its end. Keep it to about 100, and look at the longest one the program can give.',
    'A line of 104 characters was whole there; one of 145 lost its end. Keep it to about 100, and look at the longest one the program can give. '
    '**Measured in round 38** (v7zzq): the box sets the program\'s name as the catalog lists it, with its label (NetLab_beta_ver01), a space and '
    'the line in quotation marks, in its 14-pixel font, and wraps at the spaces; on twelve returned boxes the widest line shown whole was 179 '
    'pixels and the narrowest that broke 182. Set the longest line with `tools/msgbox_fit_v1.py`\'s `returned_lines(name, line)`, which wraps '
    'at 179 pixels; 26 characters a line is too many for wide characters (NetLab\'s "suspect > 99.9% now, 66.7%", 26 characters, broke), and '
    'the label makes the name long.', 'section 7')

# ---------------------------------------------------------------- section 11
rep('\n## 12 · Statistical wording',
    '\n- **A small Bayesian network by its rows** (v7zzq; NetLab\'s `nwRowP`, `nwSums`, `nwWork`). With up to four boxes of two states each, '
    'every combination of states (a row, 16 at most) is worked out: its chance is the product of one number from each box\'s table, the chance '
    'of the box\'s state given the state of the box above (the chain rule, Aitken and Taroni, p. 434). The chance of what is known is the sum of '
    'the rows that agree with it, and a state\'s chance now is its agreeing rows\' sum over that. The odds now are P(known and for) / P(known and '
    'against), and the LR of what is known is [P(known and for) / P(for)] / [P(known and against) / P(against)], the chances before taken from '
    'all the rows. No division by a chance of 0 happens: a state whose chance with what is known is 0 is refused before it is made known, and so '
    'is a table that would make what is known impossible.\n'
    '- **A chance that is not 1 by the tables is kept below 1** (v7zzq; `nwUnder1`). When the other state\'s rows still have chances above 0 '
    'but 12 digits round a chance to 1, keep it at 0.99999999999, so that a percent with one decimal says "> 99.9%" and never "100%" for a state '
    'that is not certain. The model of 12 digits found it; the PC\'s 16 digits hid it.\n'
    '\n## 12 · Statistical wording', 'section 11')

# ---------------------------------------------------------------- section 14
rep('the line a program returns (five lines of about 26 characters)',
    'the line a program returns (five lines of 179 pixels, after the name with its label: `returned_lines()`, v7zzq)', 'rule 34')
rep('71. **A number worked out another way than the article\'s is the program\'s own** (v7zzp). Name the method (LineupLab\'s trapezoids, the '
    'article\'s pROC) and do not print the article\'s number as the program\'s; say what both show.',
    '71. **A number worked out another way than the article\'s is the program\'s own** (v7zzp). Name the method (LineupLab\'s trapezoids, the '
    'article\'s pROC) and do not print the article\'s number as the program\'s; say what both show.\n'
    '72. **A returned line is set as the Program Catalog\'s box sets it** (v7zzq). The program\'s name as the catalog lists it, with its label, a '
    'space and the line in quotation marks, wrapped at 179 pixels of the 14-pixel font (`tools/msgbox_fit_v1.py`\'s `returned_lines()`), in '
    'five lines or fewer, for the longest line the program can give; a verify script sets every line it saw returned, and the widest ones that '
    'the program\'s own routines can build.\n'
    '73. **Words, not a sign, where a box breaks its lines at spaces** (v7zzq). "over 99.9%" and "under 0.1%" in a returned line or a message '
    'box, so that no line ends with a sign whose number is on the next.\n'
    '74. **A chance that is not 1 stays below 1** (v7zzq). When 12 digits round a chance to 1 while the other state can still happen, keep it at '
    '0.99999999999; a screen never says 100% for what is not certain.', 'section 14')

# ---------------------------------------------------------------- section 15
rep('**A fifth candidate, not one of the 36** (round 37, v7zzp, 30 Nov 2026):',
    '**A sixth candidate, not one of the 36** (round 38, v7zzq, 30 Nov 2026): **NetLab** beta ver01 (`candidates/NetLab_beta_ver01.txt`), the '
    'sixth and last program of the plan for the second volume, for its appendix: how several pieces of evidence bear on one question. Small '
    'Bayesian networks drawn as boxes and arrows, each box with its two states, a bar for each state\'s chance now and a short dark line at its '
    'chance before; a tap on a state says that it is known, and every box works out its chances again. Two networks: the *Handbook of Forensic '
    'Statistics*\' hit-and-run cab, with an eyewitness, a flake of paint and two fleets (Dawid and Mortera, Example 8.1), and a reported DNA match '
    'that a mistake in the laboratory could explain, at each row of Aitken and Taroni\'s Table 13.8. Steps, the question\'s chance after each '
    'piece with each piece\'s LR; Tables, every table, changed by a tap; Every, every row and how the rows add up; ten help pages, and `NW_VALS` '
    'in Home. Its verify script: %d checks, 0 failed; the monkey test: %s runs, %s OK; its labels under random use: %d runs, PASS. Checked file: '
    '`candidates/NetLab_beta_ver01_checked.zip`. Not yet run on a G1 or a G2.\n\n'
    '**A fifth candidate, not one of the 36** (round 37, v7zzp, 30 Nov 2026):' % (NCHK, n(NMON), n(NMON), NLAB), 'section 15')

# ---------------------------------------------------------------- section 16
rep('- **The result box after Run** (v7zw): five lines of about 26 characters (§7).',
    '- **The result box after Run** (v7zw): five lines of about 26 characters (§7); measured in round 38 (v7zzq), 179 pixels a line after the '
    'program\'s name with its label (`returned_lines()`).', 'section 16, the result box')
rep('**LineupLab beta ver01 on the Virtual Calculator (v7zzp; 30 Nov 2026, 12:56 to 13:02,',
    '**NetLab beta ver01 on the Virtual Calculator (v7zzq; 30 Nov 2026, 16:05 to 16:44, `verify/round38/vc_record.txt`).** Three files were '
    'Checked ("No errors in the program") and toured whole, each Checked file collected before anything ran. The first file\'s returned line '
    'took six lines of the Program Catalog\'s box and lost its last words (§7); the second file\'s line was shown whole, in the five lines that '
    '`returned_lines()` gives, and reading its help pages whole showed six sentences to make plainer. The final file was Checked at 16:38 and '
    'toured from the Program Catalog, every stage with no stop, %d captures; `vc_numbers.py` set every text with a digit of %d of them beside '
    'the harness\'s for the same keys: %s texts, %s found by tesseract, and the other %d read by eye in the cut-outs of `vc_look.py`, all as the '
    'harness drew them. Tesseract read "Tap a state" as "TapaState": a tour\'s checks of what tesseract read ignore case.\n\n'
    '**LineupLab beta ver01 on the Virtual Calculator (v7zzp; 30 Nov 2026, 12:56 to 13:02,' % (NCAP, NREAD, n(NTXT), n(NTES), NEYE), 'section 16')

io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['git', 'rm', '-q', OLD], check=True)
print('wrote %s (%d lines); removed %s.  %d checks; monkey %d in %d s; labels %d; %d captures; %d read, %d texts, %d by tesseract, '
      '%d by eye; near ties %d (%d on the place); sweep %d programs, %d of the fleet over five lines: %s'
      % (NEW, s.count('\n'), OLD, NCHK, NMON, TMON, NLAB, NCAP, NREAD, NTXT, NTES, NEYE, NTIE, NON, NPROG, NLONG, LONGTXT))
