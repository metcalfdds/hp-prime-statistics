#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzr.py -- round 39 (30 Nov 2026): Lessons Learned v7zzr from v7zzq, by exact replacements (each old text must
stand exactly once, or the build stops).  What it adds: the "What changed in v7zzr" block at the top; in section 7, the four
lines that round 39 shortened; in section 14, rule 5 (rename first), rule 42 (nothing has gone to students yet) and rule 72
(every combination of a line's parts); in section 15, BayesTree, BurrLab, FitCheck and TrendTest beta ver02; in section 16,
the cable's deletes and the Samples as the Prime Loader v2y makes them, and round 39's tour.  The numbers are read from the
round's records (the verify script's output, the monkey's outputs, the Loader's build output, the tour's harness run).
Then it removes v7zzq (git keeps it).

Run from the repository's root, after the checks and the tour:   python3 verify/round39/make_ll_v7zzr.py
"""
import io, os, re, sys, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzq.md', 'docs/lessons-learned_v7zzr.md'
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
V = rd('verify/verify_round39_returned_v1_output.txt')
m = re.search(r'^(\d+) checks, 0 failed\s*$', V, re.M)
if not m:
    sys.exit('BUILD STOPPED: the verify script has not ended with 0 failed')
NCHK = int(m.group(1))
MON = {}
for name in ('BayesTree', 'BurrLab', 'FitCheck', 'TrendTest'):
    t = rd('verify/monkey_%s_beta_ver02_output.txt' % name)
    k = re.search(r'^\s+OK\s+(\d+)\s*$', t, re.M)
    if not k or int(k.group(1)) != 1000 or re.search(r'^\s+(CRASH|FREEZE|STALL|STATE|GUARD|HARNESS)\s', t, re.M):
        sys.exit('BUILD STOPPED: the monkey of %s has not ended 1,000 OK' % name)
    MON[name] = int(k.group(1))
B = rd('verify/round39/build_loader_v2y_output.txt')
SAMP = {int(a): int(c.replace(',', '')) for a, c in re.findall(r'^Sample (\d), [^:]+: \d+ programs?, ([\d,]+) characters', B, re.M)}
assert sorted(SAMP) == list(range(1, 9)), SAMP
DRY = rd('verify/round39/vc_returned_dry_output.txt')
LINES = {}
for name, ver, k in re.findall(r'^(\w+)\s+(ver0[12])\s+.*\n\s+(\d+) lines in the box', DRY, re.M):
    LINES[(name, ver)] = int(k)
assert len(LINES) == 8, LINES
OLDL = ', '.join('%s %d' % (nm, LINES[(nm, 'ver01')]) for nm in ('BayesTree', 'BurrLab', 'FitCheck', 'TrendTest'))

# ---------------------------------------------------------------- the title, and what changed
rep('*Roger Metcalf & Claude · v7zzq · 30 November 2026, round 38:',
    '*Roger Metcalf & Claude · v7zzr · 30 November 2026, round 39: the lines that BayesTree, BurrLab, FitCheck and TrendTest '
    'return, each in five lines of the Program Catalog\'s box, set at the widest values of every combination of their parts '
    'and shown whole on the Virtual Calculator (v7zzq 30 November 2026, round 38:', 'title')
rep('**What changed in v7zzq** (30 Nov 2026, late afternoon;',
    '**What changed in v7zzr** (30 Nov 2026, evening; round 39, `verify/round39/README.md`: the lines that four programs of '
    '`programs/` return, each now beta ver02, with starter pack v33 and the Prime Loader v2y):\n\n'
    '- **The four lines that round 38\'s sweep found over five are five lines or fewer** (§7, §14 rule 72, §15). Run from the '
    'Program Catalog, the calculator shows what a program returns in a box of five lines and drops the rest. BayesTree after two '
    'tests gives the PPV and the NPV, the prior before test 1 and test 2\'s sensitivity and specificity, without the exact '
    'fraction; BurrLab after a fit names the data set by its short name and gives C, K, S and the fit\'s time; FitCheck, when a '
    'session has a chi-square fit and a sample and also Dixon\'s test, a sample in bins or the binomial test, gives each test\'s '
    'p-value alone; TrendTest, with a note about its scores or its counts, leaves Pearson\'s chi-square to TR_X2. What a line '
    'leaves out is still on the program\'s pages and in Home. For the tour\'s steps, beta ver01\'s lines need more than five '
    'lines of the box (' + OLDL + '), and beta ver02\'s five or fewer; on the Virtual Calculator each of the four boxes showed the whole line, in the '
    'lines that `returned_lines()` gives. The round\'s verify script: %d checks, 0 failed; the monkey: 1,000 runs of each, '
    '1,000 OK.\n'
    '- **The widest values of every combination of a line\'s parts** (§14 rule 72). FitCheck\'s first rule for a shorter line '
    'covered Dixon\'s test and a sample in bins. Running the line\'s own code at the widest values of every combination of tests '
    'found that a fit, a sample and the binomial test take six lines when the chi-square is 10,000,000 or more, and BurrLab\'s '
    'first line kept a fit\'s time of 10,000 seconds or more beside the widest S; both rules were widened before the files went '
    'to the calculator.\n'
    '- **Rename first, then replace** (§14 rule 5). A build that renames names and also writes new text that names the old '
    'names (a header\'s history: "The parameter cbL of bt_Crumb is cbLs now") renames first, because a rename run afterwards '
    'renames the old name in the new text too. Round 39\'s build renames five names that differed from another name of the '
    'same file only in case (BayesTree\'s `cbL`; FitCheck\'s `fcPr`, `lhn`, `fhn` and `fhk`), as round 35 planned for each '
    'program\'s next version.\n'
    '- **BayesTree opens its Options menu first, by design** (§16). Its main routine sets `kk := 30;   // seed Enter so the '
    'options menu pops up first`; round 18 saw the menu at the start, and round 39\'s first tour pressed Enter there, which chose '
    '"Enter values". A tour takes the menu as it comes.\n'
    '- **Nothing has gone to students yet** (§14 rule 42). What is merged is on the public site the same day, and the book is '
    'not published, so no page and no note says that students have or get the programs (Roger, 30 Nov 2026, 17:46).\n\n'
    '**What changed in v7zzq** (30 Nov 2026, late afternoon;' % NCHK, 'what changed')

# ---------------------------------------------------------------- section 7
rep('and the label makes the name long.',
    'and the label makes the name long. Round 39 (v7zzr) shortened the four lines of `programs/` that round 38\'s sweep found '
    'over five (BayesTree, BurrLab, FitCheck and TrendTest, each beta ver02), and the Virtual Calculator showed each of them '
    'whole.', 'section 7')

# ---------------------------------------------------------------- section 14
rep('Identifier rewrites must also skip string literals, or `"x = "` gets renamed along with `x`.',
    'Identifier rewrites must also skip string literals, or `"x = "` gets renamed along with `x`. A build that renames and '
    'also writes new text naming the old names does the renames first (v7zzr): renamed afterwards, a new history entry\'s '
    '"cbL" would become "cbLs" too.', 'rule 5')
rep('because `programs/` holds sources only.)',
    'because `programs/` holds sources only. v7zzr: what is merged is on the public site the same day, and nothing has gone '
    'to students yet, so no page and no note says that students have or get the programs; Roger, 30 Nov 2026: "REMEMBER--'
    'student\'s don\'t have anything yet--we haven\'t published yet--the only people who might see the Statisticles are folks '
    'who go to our GitHub site".)', 'rule 42')
rep('and the widest ones that the program\'s own routines can build.',
    'and the widest ones that the program\'s own routines can build, in every combination of the line\'s parts (v7zzr): '
    'FitCheck\'s first shorter line missed a fit, a sample and the binomial test, which take six lines only when the '
    'chi-square is 10,000,000 or more (`verify/verify_round39_returned_v1.py`, T3).', 'rule 72')

# ---------------------------------------------------------------- section 15
ROWS = {
    'BayesTree': ('8l', 'after two tests, the line it returns gives the PPV and the NPV, the prior before test 1 and test 2\'s '
                  'sensitivity and specificity, without the exact fraction (six lines of the Program Catalog\'s box before, five '
                  'now); the parameter `cbL` of `bt_Crumb` is `cbLs`. Virtual Calculator: Check clean, and the returned box whole '
                  'after a second test'),
    'TrendTest': ('3o', 'with a note about the scores or the counts, the line it returns leaves Pearson\'s chi-square to TR_X2 '
                  '(six lines of the Program Catalog\'s box before, five now). Virtual Calculator: Check clean, and the returned '
                  'box whole with the scores 1,2,3... and a count edited'),
    'BurrLab': ('1s', 'after a fit, the line it returns names the data set by its short name and gives C, K, S and the fit\'s '
                'time (up to eight lines of the Program Catalog\'s box before, five at most now); ln L, AIC and the engine stay on '
                'the page of results and in Home. Virtual Calculator: Check clean, and the returned box whole after a fit of the '
                '2,156 Danish fire losses in bins'),
    'FitCheck': ('1k', 'when a session has a chi-square fit and a sample and also Dixon\'s test, a sample in bins or the binomial '
                 'test, the line it returns gives each test\'s p-value alone (six or seven lines of the Program Catalog\'s box '
                 'before, five now); `fcPr` is `fcPrp`, and the parameters `lhn`, `fhn` and `fhk` are `lhSn`, `fhSn` and `fhSk`. '
                 'Virtual Calculator: Check clean, and the returned box whole after a fit and all three tests'),
}
for name, (was, what) in ROWS.items():
    rep('| **%s** | beta ver01 (was beta %s) | **28 Nov, evening (round 23):**' % (name, was),
        '| **%s** | beta ver02 | **30 Nov, evening (round 39), beta ver02:** %s. **28 Nov, evening (round 23), beta ver01 (was '
        'beta %s):**' % (name, what, was), 'section 15, ' + name)

# ---------------------------------------------------------------- section 16
rep('- **The cable takes off (74 − c) names before a Sample of c programs** (v7zzi; 64 − c in v7zzh,',
    '- **The cable takes off (78 − c) names before a Sample of c programs** (v7zzr, when round 39\'s four programs gained a '
    'second older name; 74 − c from v7zzi; 64 − c in v7zzh,', 'section 16, the deletes')
i = s.index('- **The Samples of the Prime Loader v2x, and the limit** (v7zzj).')
j = s.index('\n', i)
line = s[i:j]
OLDS = {1: '615,365', 2: '1,007,794', 3: '1,343,428', 4: '1,201,399', 5: '933,817', 6: '293,172', 7: '736,327', 8: '784,190'}
new = line.replace('- **The Samples of the Prime Loader v2x, and the limit** (v7zzj).',
                   '- **The Samples of the Prime Loader v2x and v2y, and the limit** (v7zzj; the sizes of v2y, v7zzr).')
for k, old in OLDS.items():
    if line.count(old) != 1:
        sys.exit('BUILD STOPPED: Sample %d\'s size %s stands %d times in its line' % (k, old, line.count(old)))
    new = new.replace(old, n(SAMP[k]))
new = new.replace('**None of these eight Samples, as v2x makes them, has been sent to a G1 or a G2.**',
                  '**None of these eight Samples, as v2x or v2y makes them, has been sent to a G1 or a G2.**')
assert 'as v2x or v2y makes them' in new
s = s[:i] + new + s[j:]
rep('**NetLab beta ver01 on the Virtual Calculator (v7zzq; 30 Nov 2026, 16:05 to 16:44,',
    '**Round 39\'s four programs on the Virtual Calculator (v7zzr; 30 Nov 2026, 18:21 to 18:44, '
    '`verify/round39/vc_record.txt`).** Each new file was Checked ("No errors in the program"; BayesTree 18:21, BurrLab 18:24, '
    'FitCheck 18:25, TrendTest 18:28) and collected before anything ran, then run from the Program Catalog to the case that its '
    'beta ver01 could not show (`verify/round39/vc_returned.py`): TrendTest with the scores 1,2,3... and a count raised on the '
    'plot, BayesTree after a second test, BurrLab after a fit of the Danish losses in bins (with Python, 0.4 s), and FitCheck '
    'after a fit, Darwin\'s sample with Dixon\'s test, and the binomial test. Each returned box showed the whole line, its '
    'closing quotation mark at the end, in the lines that `returned_lines()` gives for the harness\'s line for the same steps '
    '(five, five, four and five). The fill of the four boxes was 212 to 229 pixels wide. The first try of BayesTree\'s stage '
    'pressed Enter in the Options menu that BayesTree opens first, which chose "Enter values"; the stage was run again.\n\n'
    '**NetLab beta ver01 on the Virtual Calculator (v7zzq; 30 Nov 2026, 16:05 to 16:44,', 'section 16, the tour')

io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['git', 'rm', '-q', OLD], check=True)
print('wrote %s (%d lines); removed %s.  %d checks; the monkey %s; ver01 lines %s; Samples %s'
      % (NEW, s.count('\n'), OLD, NCHK, MON, OLDL, ', '.join(n(SAMP[k]) for k in sorted(SAMP))))
