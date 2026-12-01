#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzs.py -- round 40 (30 Nov 2026): Lessons Learned v7zzs from v7zzr, by exact replacements (each old text must
stand exactly once, or the build stops).  What it adds: the "What changed in v7zzs" block at the top; in section 11, the
digits of a value by division and the counts at every factor of a change of units; in section 14, rules 75 (a power of ten
at the end of the Prime's range), 76 (a value's digits by division, not from its logarithm) and 77 (a value's TYPE before
IFERR where the harness cannot follow); in section 15, BenfordLab, a seventh candidate; in section 16, BenfordLab's tours.
The numbers are read from the round's records (the verify script's output, the monkey's outputs, vc_numbers.py's output).
Then it removes v7zzr (git keeps it).
Run from the repository's root, after the checks and the tour:   python3 verify/round40/make_ll_v7zzs.py
"""
import io, os, re, sys, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzr.md', 'docs/lessons-learned_v7zzs.md'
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


# ---------------------------------------------------------------- the records
V = rd('verify/verify_BenfordLab_beta_ver01_output.txt')
m = re.search(r'^(\d+) checks, 0 failed', V, re.M)
if not m:
    sys.exit('BUILD STOPPED: the verify script has not ended with 0 failed')
NCHK = int(m.group(1))
a3 = re.search(r'reads every one of (\d+) values right .* is wrong for (\d+) of them', V)
NMOD, NLOG = int(a3.group(1)), int(a3.group(2))
MO = rd('verify/monkey_BenfordLab_beta_ver01_output.txt')
k = re.search(r'^\s+OK\s+(\d+)\s*$', MO, re.M)
if not k or int(k.group(1)) != 1000 or re.search(r'^\s+(CRASH|FREEZE|STALL|STATE|GUARD|HARNESS)\s', MO, re.M):
    sys.exit('BUILD STOPPED: the monkey has not ended 1,000 OK')
LB = rd('verify/round40/monkey_labels_BenfordLab_output.txt')
if 'RESULT: PASS' not in LB:
    sys.exit('BUILD STOPPED: the labels under random use did not pass')
VN = rd('verify/round40/vc_numbers_output.txt')
t = re.search(r'^(\d+) texts with a digit; (\d+) not found by tesseract', VN, re.M)
NTXT, NEYE = int(t.group(1)), int(t.group(2))
NCAP = len([f for f in os.listdir('verify/round40/vc') if f.endswith('.png')])

# ---------------------------------------------------------------- the title and the block at the top
rep('*Roger Metcalf & Claude · v7zzr · 30 November 2026, round 39:',
    '*Roger Metcalf & Claude · v7zzs · 30 November 2026, round 40: BenfordLab, a seventh program for the second volume, and '
    'what its checks and its tour found: a power of ten at the end of the Prime\'s range, the digits of a value read by '
    'division rather than from its logarithm, and a value\'s TYPE checked where the harness cannot reach an IFERR (v7zzr 30 '
    'November 2026, round 39:', 'title')
rep('**What changed in v7zzr** (30 Nov 2026, evening;',
    '**What changed in v7zzs** (30 Nov 2026, night; round 40, `verify/round40/README.md`: BenfordLab beta ver01, a seventh '
    'program for the second volume of the Statisticles books, beyond the plan: Benford\'s law and the tests that auditors use, '
    'chi-square, the mean absolute deviation (MAD) with Nigrini\'s words, and a z for each digit, for the first digit, the '
    'second digit and the first two digits, with a page that changes the units; a candidate in `candidates/`, not one of the '
    '36 *Statisticles*):\n\n'
    '- **A power of ten at the end of the Prime\'s range** (§2, §14 rule 75). The largest value that the Prime holds, '
    '9.99999999999E499, has a LOG of 500 in 12 digits, so BenfordLab\'s first file worked out 10^500, which is beyond the '
    'range. On the Virtual Calculator 10^500 gave 9.99999999999E499, the value divided by it was 1, and the value was read as '
    'a 1 (a page of 20 values counted 10 first digits of 1 where there are 9). BenfordLab keeps the power from -499 to 499 '
    'now. The PC harness cannot hold such a value (a double stops at 1.8E308), and the model of 12 digits had modelled the '
    'digits but not the ends of the range; `verify/round40/digits12.py` models 10^500 as the calculator gave it, and '
    '`diagnostics/BjSeed_beta1.txt` puts the ends of the range into D1 for a tour.\n'
    '- **A value\'s digits by division, not from its logarithm** (§11, §14 rule 76). In 12 digits the fraction of LOG(200) is '
    'a hair below LOG(2), so a first digit read from the logarithm calls 200 a 1; in the model of 12 digits that reading is '
    'wrong for %s of %s values (999.999999999, 9.99999999999 and 8.99999999999 among them). BenfordLab\'s bjDig takes only '
    'the power of ten from LOG, divides by it, which is exact in decimal, and reads the digits of the result: right for all of '
    'them, and on the calculator for every value that the tour put into D1.\n'
    '- **A value\'s TYPE before IFERR, where the harness cannot follow** (§14 rule 77). The harness stops ("Unsupported") at a '
    'comparison of text with a number, where the calculator raises an error that IFERR catches, so a refusal guarded by IFERR '
    'alone cannot be driven in a verify script. BenfordLab checks each value\'s TYPE first (0 a real number, 1 an integer) and '
    'keeps IFERR around the rest.\n'
    '- **The name with its label can take the returned box\'s first line alone** (§14 rule 72). "BenfordLab_beta_ver01" and '
    'the first word of the line did not fit 179 pixels together, so the box gave the name a line of its own and the text four, '
    'as `returned_lines()` sets it. BenfordLab\'s first line could take eight; it says the test, the MAD and Nigrini\'s words '
    '(for the second digit, which has no words, the p-value), and N, chi-square and its df are in `BJ_VALS`.\n'
    '- **A verify script writes numbers as PPL reads them** (§14). Python\'s repr writes 1e-09 and 1e+299; PPL reads a '
    'lowercase e as the constant e, so a verify script that calls a routine with a number writes a capital E and no plus sign '
    '(`num()` in `verify/verify_BenfordLab_beta_ver01.py`).\n\n'
    '**What changed in v7zzr** (30 Nov 2026, evening;' % (n(NLOG), n(NMOD)), 'the block at the top')

# ---------------------------------------------------------------- section 11
rep('- **A small Bayesian network by its rows** (v7zzq; NetLab\'s `nwRowP`, `nwSums`, `nwWork`).',
    '- **The first and second digits of a value** (v7zzs; BenfordLab\'s `bjDig`). e := FLOOR(LOG(x)), kept from -499 to 499; '
    'm := x / 10^e, which is exact in decimal; if m >= 10, m / 10; if m < 1, m * 10; ROUND(m, 11) (no change on the Prime, '
    'whose m has at most 11 decimals; it puts right the harness\'s binary arithmetic, where 0.3 / 0.1 is 2.9999999999999996); '
    'then the first digit is IP(m) and the second IP(ROUND((m - IP(m)) * 10, 10)). A value is read as it is written in '
    'scientific notation: 0.0523 has the digits 5 and 2, and 7 counts as 7.0.\n'
    '- **Counts at every factor of a change of units** (v7zzs; `bjShift`, `bjBelow`). Sort the logarithms of the values\' '
    'mantissas once; at a factor 10^s a value\'s first digit is d when its logarithm plus s (less 1 past 1) is from LOG(d) up '
    'to LOG(d + 1), so each digit\'s count is a difference of two binary searches, about 14 steps for 10,000 values, fast '
    'enough for a finger on a track. At s = 0 count the digits read by division instead, because two 12-digit logarithms can '
    'round to one number at a boundary (LOG(8.99999999999) and LOG(9)).\n'
    '- **A small Bayesian network by its rows** (v7zzq; NetLab\'s `nwRowP`, `nwSums`, `nwWork`).', 'section 11')

# ---------------------------------------------------------------- section 14
rep('74. **A chance that is not 1 stays below 1** (v7zzq).',
    '75. **A power of ten stays in the Prime\'s range** (v7zzs). FLOOR(LOG(x)) is 500 for 9.99999999999E499, and 10^500 is '
    'beyond the range (the Virtual Calculator gave 9.99999999999E499 for it, so BenfordLab\'s first file read that value as a '
    '1). Keep a power of ten from -499 to 499 and put right a power that is one off after the division. A model of 12 digits '
    'models the ends of the range too, and a tour puts them into a list (`diagnostics/BjSeed_beta1.txt`), because the harness '
    'cannot hold them.\n'
    '76. **A digit by division, not from a logarithm** (v7zzs). The fraction of a 12-digit LOG can fall a hair on the wrong '
    'side of LOG(d): LOG(200) calls 200 a 1. Take only the power of ten from LOG, divide by it (exact in decimal) and read the '
    'digits of the quotient.\n'
    '77. **TYPE first where the harness stops** (v7zzs). The harness raises "Unsupported", which IFERR does not catch, where the '
    'calculator raises an error that it does (text compared with a number); check a value\'s TYPE before using it, so that the '
    'refusal can be driven in a verify script, and keep IFERR around the rest.\n'
    '74. **A chance that is not 1 stays below 1** (v7zzq).', 'section 14')
# rule 74 must stay before 75 in the list: move the new rules after it
i74 = s.index('74. **A chance that is not 1 stays below 1** (v7zzq).')
e74 = s.index('\n', i74)
r75 = s.index('75. **A power of ten stays in the Prime\'s range** (v7zzs).')
block = s[r75:i74]
s = s[:r75] + s[i74:e74 + 1] + block + s[e74 + 1:]
assert s.index('74. **A chance') < s.index('75. **A power') < s.index('76. **A digit') < s.index('77. **TYPE first')

# ---------------------------------------------------------------- section 15
rep('**A sixth candidate, not one of the 36** (round 38, v7zzq, 30 Nov 2026):',
    '**A seventh candidate, not one of the 36** (round 40, v7zzs, 30 Nov 2026): **BenfordLab** beta ver01 '
    '(`candidates/BenfordLab_beta_ver01.txt`), a program for the second volume beyond the plan: Benford\'s law and the tests '
    'that auditors use. Bars for the share of each first digit (or second digit, or first two digits) of a set of values, dots '
    'for the law\'s shares, and under them chi-square with its p-value, the MAD with Nigrini\'s words, and the tapped bar\'s '
    'count, shares and z; a page that multiplies every value by a factor from 1 to 10; every number; four sets of values '
    '(the checks of Arizona v. Nelson, $100 growing 7%% a year, made-up amounts, the student\'s own in D1); eight help pages; '
    '`BJ_VALS` in Home. Its verify script: %d checks, 0 failed; the monkey: 1,000 runs, 1,000 OK. Checked and toured on the '
    'Virtual Calculator; not yet run on a G1 or a G2.\n\n'
    '**A sixth candidate, not one of the 36** (round 38, v7zzq, 30 Nov 2026):' % NCHK, 'section 15')

# ---------------------------------------------------------------- section 16
rep('**Round 39\'s four programs on the Virtual Calculator (v7zzr; 30 Nov 2026, 18:21 to 18:44,',
    '**BenfordLab beta ver01 on the Virtual Calculator (v7zzs; 30 Nov 2026, 21:51 to 22:30, `verify/round40/vc_record.txt`).** '
    'Three files were Checked ("No errors in the program"; 21:54, 22:10, 22:23), each collected before anything ran, and each '
    'was toured whole from the Program Catalog, from the opening page to Quit, and then again with D1 filled by '
    '`diagnostics/BjSeed_beta1.txt` (23 values: two zeros and a negative, values next to a boundary of a digit, and the ends of '
    'the range, 1E499, 9.99999999999E499 and 1E-499). The first file read 9.99999999999E499 as a 1 (§14 rule 75); the second '
    'read it right, and its help pages, read whole, had sentences to make plainer; the final file\'s tour, %d captures, showed '
    'every text with a digit of 52 of them, %s in all, as the exact numbers give them, %s found by tesseract and %d read by eye '
    'in cut-outs (rows that begin with a 7, a 9 or 41, two help lines with signs, and the returned box). The made-up amounts are '
    'HP\'s own random numbers, so their page was checked against itself: the nine counts of its page of every number add up to '
    '200 and give the chart\'s chi-square and MAD. Every refusal\'s box and the form stood over the Program Catalog, as on every '
    'tour since round 24.\n\n'
    '**Round 39\'s four programs on the Virtual Calculator (v7zzr; 30 Nov 2026, 18:21 to 18:44,'
    % (NCAP, n(NTXT), n(NTXT - NEYE), NEYE), 'section 16')

io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['git', 'rm', '-q', OLD], check=True)
print('wrote %s (%d lines); removed %s.  %d checks; LOG alone wrong for %d of %d; %d captures, %d texts, %d by eye'
      % (NEW, s.count('\n'), OLD, NCHK, NLOG, NMOD, NCAP, NTXT, NEYE))
