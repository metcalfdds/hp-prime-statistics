#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzo.py -- round 36 (30 Nov 2026): Lessons Learned v7zzo from v7zzn, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzo" block at the top; in section 5,
a variable and a routine spelled exactly alike (tools/prime_facts_v1.py, fact 13); in section 11, the cost of an LR from
its logarithm, and PAV's costs from whole numbers; in section 12, a calibration that keeps the LRs in their order; in
section 14, rules 67 and 68; in section 15, the candidate TippettLab beta ver01; in section 16, TippettLab's tour.  The
numbers are read from the round's records (the verify script's output, the monkey test's, the labels' run, the tour's
captures and vc_numbers.py's output).  Then it removes v7zzn (git keeps it).

Run from the repository's root, after the checks and the tour:   python3 verify/round36/make_ll_v7zzo.py
"""
import io, os, re, sys, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzn.md', 'docs/lessons-learned_v7zzo.md'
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


NCHK = int(grab(r'(\d+) checks, 0 failed', rd('verify/verify_TippettLab_beta_ver01_output.txt').strip().split('\n')[-1])[0])
MO = rd('verify/monkey_TippettLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'TippettLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round36/monkey_labels_TippettLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'TippettLab_beta_ver01: (\d+) runs', LB)[0])
LSCR, LTXT = (int(x) for x in grab(r'(\d+) different screens, (\d+) different texts', LB))
NCAP = len([f for f in os.listdir('verify/round36/vc') if f.endswith('.png')])
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, '
                                               r'(\d+) to read by eye', rd('verify/round36/vc_numbers_output.txt').strip().split('\n')[-1]))
TOUR0, TOUR1 = grab(r'=== start (\d\d:\d\d):\d\d.*=== end (\d\d:\d\d):\d\d', rd('verify/round36/vc_tour_log.txt'))
CHECKT = '10:35'

# ---------------------------------------------------------------- the title, and what changed
rep('*Roger Metcalf & Claude · v7zzn · 30 November 2026, round 35: GlassLab, the third program for the second volume, and what its checks found:',
    '*Roger Metcalf & Claude · v7zzo · 30 November 2026, round 36: TippettLab, the fourth program for the second volume, and what its checks '
    'found: a variable and a routine spelled exactly alike, which the calculator\'s Check calls a syntax error, a reference that lost a tiny '
    'term, and where the PC\'s numbers end (v7zzn 30 November 2026, round 35: GlassLab, the third program for the second volume, and what its '
    'checks found:', 'title')
rep('**What changed in v7zzn** (30 Nov 2026, morning;',
    '**What changed in v7zzo** (30 Nov 2026, late morning; round 36, `verify/round36/README.md`: TippettLab beta ver01, the fourth program for '
    'the second volume of the Statisticles books, on testing a method of comparing items: the Tippett plot, the rates of misleading evidence and '
    'the log-likelihood-ratio cost, Cllr; a candidate in `candidates/`, not one of the 36 *Statisticles*):\n\n'
    '- **A variable of the file and a routine spelled exactly alike are a syntax error at Check** (§5, §14 rule 67; `tools/prime_facts_v1.py`, '
    'fact 13). TippettLab\'s first file named its variable for Cllr min `tpCm`, and the routine that writes commas, copied from GlassLab\'s '
    '`glCm`, is `tpCm` too. The PC harness ran the file and the gate passed it, but the Virtual Calculator\'s Check said "Error: Syntax Error", '
    'with the editor at the routine `tpCm(cmS)`. `tools/case_scan_v3.py --strict` reports such a pair (SAME-NAME), and it had not been run '
    'before the file went to the calculator. The same letters in another case pass Check: ChiTable\'s variable `csGRID` beside its routine '
    '`csGrid` (run on a G1 and a G2), ErrorRate\'s `erlCM` beside `erlCm`, GaltonBoard\'s `gbFOOT` and TestChooser\'s `tcHATCH`. Fact 13 '
    'makes the harness refuse to load a file with such a pair.\n'
    '- **A reference that works out ln(1 + x) for a tiny x uses log1p** (§14 rule 68). The verify script first compared TippettLab\'s cost of '
    'an LR, log₂(1 + 10^−x), with mpmath\'s `log(1 + 10^-x)` at 40 digits, which for x near 41 loses the 10^−41 that it adds to 1, so that '
    'a correct program looked 39% wrong. With `mpmath.log1p` the largest difference is 4.2E−13 of the cost.\n'
    '- **The PC harness\'s numbers end near 1E−308, and the calculator\'s go on to 1E−499** (§14 rule 68). The harness counts in binary '
    'floats, so below 1E−308 a number is 0 or a few units of the smallest float; a check of very small numbers stops at 1E−300.\n'
    '- **The cost of an LR from its logarithm** (§11). log₂(1 + e^t) = (max(t, 0) + ln(1 + e^−|t|)) / ln 2 never overflows, whatever the LR, '
    'and ln(1 + e) below e = 0.0001 is its series; PAV\'s costs are worked out from whole numbers, so that a block of one kind costs exactly 0.\n'
    '- **A calibration keeps the LRs in their order** (§12). Cllr min is the cost of the best values that keep the LRs in their order, so a '
    'stretch below 0, which turns the LRs round, could go below it: practice set 7, which points the wrong way, has Cllr min 1 and would '
    'have 0.326 turned round. TippettLab\'s Calibrate refuses a best stretch of 0 or below, and its help says why.\n\n'
    '**What changed in v7zzn** (30 Nov 2026, morning;', 'what changed')

# ---------------------------------------------------------------- section 5
rep('Run it with `--strict` on a new program, which makes every CASE an error; the programs that have run keep theirs (above).',
    'Run it with `--strict` on a new program, which makes every CASE an error; the programs that have run keep theirs (above).\n'
    '- **A variable of the file and a routine spelled exactly alike** (v7zzo; `tools/prime_facts_v1.py`, fact 13). TippettLab\'s first file had '
    '`LOCAL tpCm` (its Cllr min) beside the routine `tpCm(cmS)` (its commas), and the Virtual Calculator\'s Check said "Error: Syntax Error", '
    'with the editor at that routine; the harness had run it. In another case the same letters pass Check (ChiTable\'s `csGRID` beside '
    '`csGrid` has run on a G1 and a G2), so rule 58 stands for the verify scripts, which look names up ignoring case, and because two '
    'variables that differ only in case have not been tried on the calculator. `case_scan_v3.py --strict` reports both kinds; run it before a '
    'file goes to the calculator (rule 67).', 'section 5')

# ---------------------------------------------------------------- section 11
rep('\n## 12 · Statistical wording',
    '\n- **The cost of an LR, from its logarithm** (v7zzo; TippettLab\'s `tpSp`, `tpCostS`, `tpCostD`). Cllr charges a same-source LR '
    'log₂(1 + 1/LR) and a different-source LR log₂(1 + LR). Worked out from x = log₁₀ LR as log₂(1 + e^t) = (max(t, 0) + ln(1 + e^−|t|)) / '
    'ln 2, with t = ∓x ln 10, no LR overflows and none underflows to a wrong cost; ln(1 + e) for e below 0.0001 is e − e²/2 + e³/3, because '
    '1 + e keeps few of the calculator\'s 12 digits of e. From log₁₀ LR = −500 to 500 the cost agrees with mpmath to 4.2E−13 of its size.\n'
    '- **PAV, with its costs from whole numbers** (v7zzo; `tpPAV`). The LRs of both kinds in increasing order, tied values pooled first; a '
    'block whose share of same-source LRs is not below the next block\'s is pooled with it, the shares compared as whole numbers (s₁ n₂ ≥ '
    's₂ n₁) so that no rounding decides a tie. A block of n LRs, s of them same-source, gives each LR the value (s Nd) / ((n − s) Ns), and its '
    'costs, log₂((s Nd + (n − s) Ns) / (s Nd)) and log₂(((n − s) Ns + s Nd) / ((n − s) Ns)), need no division by an LR, so a block of one '
    'kind costs exactly 0. The convex hull of the ROC curve gives the same Cllr min by another road, which is how the verify script checks it.\n'
    '\n## 12 · Statistical wording', 'section 11')

# ---------------------------------------------------------------- section 12
rep('\n## 13 · House style',
    '\n- **A calibration keeps the LRs in their order** (v7zzo; TippettLab\'s `tpFit`). Cllr min, the part of Cllr due to overlap, is the '
    'cost of the best values that keep the LRs in their order (the Handbook, Chapter 7, p. 154). A shift and a stretch above 0 keep the order, '
    'so they leave Cllr min as it is; a stretch below 0 turns the LRs round, and its Cllr can be below Cllr min (practice set 7). So '
    'TippettLab\'s Calibrate, which finds the best shift and stretch as logistic regression does, refuses a best stretch of 0 or below, and '
    'says in words that the LRs point the wrong way.\n'
    '\n## 13 · House style', 'section 12')

# ---------------------------------------------------------------- section 14
rep('so read the pages that were drawn, not only the state at the end.',
    'so read the pages that were drawn, not only the state at the end.\n'
    '67. **Run `tools/case_scan_v3.py --strict` before a file goes to the calculator** (v7zzo). A variable of the file and a routine spelled '
    'exactly alike are a syntax error at Check (TippettLab\'s `tpCm`), which neither the harness (before fact 13) nor the gate sees; the '
    'case scan does, and it costs a second.\n'
    '68. **A reference keeps the digits that it checks** (v7zzo). ln(1 + x) for a tiny x is `log1p(x)` in the reference, never `log(1 + x)`, '
    'which at 40 digits loses an x below 1E−40; and a check of numbers below 1E−300 stops there, because the PC harness counts in binary '
    'floats, whose numbers end near 1E−308, where the calculator\'s go on to 1E−499.', 'section 14')

# ---------------------------------------------------------------- section 15
rep('**A third candidate, not one of the 36** (round 35, v7zzn, 30 Nov 2026):',
    '**A fourth candidate, not one of the 36** (round 36, v7zzo, 30 Nov 2026): **TippettLab** beta ver01 (`candidates/TippettLab_beta_ver01.txt`), '
    'the fourth program for the second volume: can a method\'s likelihood ratios be trusted? The Tippett plot of a validation study\'s '
    'same-source and different-source LRs, with a red line that a finger drags and the share of each kind larger than it, in Aitken and '
    'Taroni\'s style or Morrison\'s, or as bars; the rates of misleading evidence; and what Cllr, the log-likelihood-ratio cost, charges each LR '
    '(the Handbook\'s Figure 20.12), with its two parts, from overlap (Cllr min, by PAV) and from calibration; seven practice sets, the '
    'student\'s own lists, a shift and a stretch of the LRs, and Calibrate, the best shift and stretch. Its verify script: %d checks, 0 failed; '
    'the monkey test: %s runs, %s OK; its labels under random use: %d runs, PASS. Checked file: `candidates/TippettLab_beta_ver01_checked.zip`. '
    'Not yet run on a G1 or a G2.\n\n'
    '**A third candidate, not one of the 36** (round 35, v7zzn, 30 Nov 2026):' % (NCHK, n(NMON), n(NMON), NLAB), 'section 15')

# ---------------------------------------------------------------- section 16
rep('**GlassLab beta ver01 on the Virtual Calculator (v7zzn; 30 Nov 2026, 08:48 to 08:58,',
    '**TippettLab beta ver01 on the Virtual Calculator (v7zzo; 30 Nov 2026, %s to %s, `verify/round36/vc_record.txt`).** The first file\'s '
    'Check said "Syntax Error" (§5: a variable and a routine spelled `tpCm`). The second file was Checked at 10:11 ("No errors in the '
    'program") and toured whole, and its tour showed three things to fix. The final file was Checked at %s, collected before anything ran, '
    'and toured whole from the Program Catalog, every stage with no stop, %d captures; `vc_numbers.py` set every text with a digit of %d of '
    'them beside the harness\'s for the same keys: %s texts, %s found by tesseract, and the other %d read by eye in the cut-outs of '
    '`vc_look.py`, all as the harness drew them.\n\n'
    '**GlassLab beta ver01 on the Virtual Calculator (v7zzn; 30 Nov 2026, 08:48 to 08:58,' % (CHECKT, TOUR1, CHECKT, NCAP, NREAD, n(NTXT), n(NTES), NEYE),
    'section 16')

io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['git', 'rm', '-q', OLD], check=True)
print('wrote %s (%d lines); removed %s' % (NEW, s.count('\n'), OLD))
