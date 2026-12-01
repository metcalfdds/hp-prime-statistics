#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzv.py -- round 43 (1 Dec 2026): Lessons Learned v7zzv from v7zzu, by exact replacements (each old text must
stand exactly once, or the build stops).  What it adds: the "What changed in v7zzv" block at the top; in section 11,
likelihood ratios that multiply and the chance for N; in section 14, rules 89 (the soft keys after the page), 90 (a
sentence about how a number behaves checked by a sweep), 91 (a name checked against every word of the fleet and the
CAS's own names), 92 (a range that keeps every number made from it inside the harness too), 93 (a paper's numbers worked
again from its inputs) and 94 (a reference holds a test value as the decimal that the calculator holds); in section 15,
IDLab beta ver01, a ninth candidate; in section 16, IDLab's tour.  The numbers are read from the round's records.  Then it
removes v7zzu (git keeps it).
Run from the repository's root, after the checks and the tour:   python3 verify/round43/make_ll_v7zzv.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzu.md', 'docs/lessons-learned_v7zzv.md'
s = io.open(OLD, encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


def rd(p):
    return io.open(p, encoding='utf-8').read()


# ---------------------------------------------------------------- the records
V = rd('verify/verify_IDLab_beta_ver01_output.txt')
m = re.search(r'^(\d+) checks, 0 failed', V, re.M)
if not m:
    sys.exit('BUILD STOPPED: the verify script has not ended with 0 failed')
NCHK = int(m.group(1))
MO = rd('verify/monkey_IDLab_beta_ver01_output.txt')
k = re.search(r'^\s+OK\s+(\d+)\s*$', MO, re.M)
if not k or int(k.group(1)) != 1000 or re.search(r'^\s+(CRASH|FREEZE|STALL|STATE|GUARD|HARNESS)\s', MO, re.M):
    sys.exit('BUILD STOPPED: the monkey has not ended 1,000 OK')
if 'RESULT: PASS' not in rd('verify/round43/monkey_labels_IDLab_output.txt'):
    sys.exit('BUILD STOPPED: the labels under random use have not passed')
NUM = rd('verify/round43/vc_numbers_output.txt')
mn = re.search(r'^(\d+) texts found on the captures, 0 not found', NUM, re.M)
mc = re.search(r'^(\d+) captures;', NUM, re.M)
if not mn or not mc:
    sys.exit('BUILD STOPPED: the numbers of the tour')
NTXT, NCAP = int(mn.group(1)), int(mc.group(1))
REC = rd('verify/round43/vc_record.txt')
mk = re.search(r'The final file, [^\n]*?was Checked at (\d+:\d+)', REC)
if not mk:
    sys.exit('BUILD STOPPED: the record does not name the final Check')
TCHK = mk.group(1)

# ---------------------------------------------------------------- the title and the block at the top
rep('*Roger Metcalf & Claude · v7zzu · 1 December 2026, round 42:',
    '*Roger Metcalf & Claude · v7zzv · 1 December 2026, round 43: IDLab, a ninth program for the second volume, and what its '
    'checks and its tour found: soft keys drawn under the page, a sentence about a number that a sweep proved wrong, a name '
    'that another program uses for a parameter, a range kept inside the harness, a paper\'s printed numbers worked again, and '
    'a test value held as the calculator holds it (v7zzu 1 December 2026, round 42:', 'title')
rep('**What changed in v7zzu** (1 Dec 2026, morning;',
    '**What changed in v7zzv** (1 Dec 2026, late morning; round 43, `verify/round43/README.md`: IDLab beta ver01, a ninth '
    'program for the second volume of the Statisticles books, beyond the plan: the likelihood ratios of a positive '
    'identification, from the case of Steadman, Adams and Konigsberg (2006), their product, and the chance that a skeleton is '
    'the missing person for a number N of people who could be him; a candidate in `candidates/`, not one of the 36 '
    '*Statisticles*):\n\n'
    '- **The soft keys are drawn after the page is copied onto the screen** (§6, §14 rule 89). IDLab\'s chart called '
    '`DRAWMENU` before the `BLIT_P` that copies the whole page onto the screen, and the page painted over the soft keys. The '
    'harness keeps both calls and showed nothing wrong; `tools/page_render_v1.py`, which paints what the calls draw, drew a '
    'chart with no soft keys. The verify script now checks the order.\n'
    '- **A sentence about how a number behaves is checked by a sweep** (§14 rule 90). A draft of a help page and of the stature '
    'page said that the stature LR "grows" for a femur far from the middle. The reference, run at every millimetre from 380 to '
    '560, found it over 1 only from 476 to 543 mm, largest (7.6) at 509 mm, and below 1 at both ends.\n'
    '- **A name is checked against every word of the fleet and against the CAS\'s own names** (§14 rule 91). The helper '
    '`idS` was spelled like a parameter of TestChooser beta ver01\'s `tcIdFor`, a word in the one pool of names, and N was '
    'first `idN`, spelled like `idn`, the CAS\'s identity matrix, which the fleet\'s list of built-ins does not have.\n'
    '- **A range a student can type keeps every number made from it inside the harness too** (§14 rule 92). Ten LRs of up '
    'to 1E30 made odds of up to 1E309 with N of one billion: inside the Prime\'s range, outside the harness\'s doubles. The '
    'range is 1E−20 to 1E20, so that the verify script can check every number the program can show.\n'
    '- **A paper\'s printed numbers are worked again from its inputs** (§14 rule 93). The paper multiplied rounded LRs and '
    'gave 3.14 million where its numbers give 3.16 million, rounded densities and a mean of 434 mm (433.5 from its own '
    'regression) gave 1.08 where they give 1.09, Table 3 prints 28.5 for 257/9 = 28.56, and a total of Table 1 has two digits '
    'swapped (4,693 for 4,963). IDLab works from the inputs, and its help says where the paper differs and why.\n'
    '- **A reference holds a test value as the decimal that the calculator holds** (§14 rule 94). The verify script first '
    'gave the reference 0.0015 as a binary double, a hair below the decimal, and the reference wrote 0.1% where the '
    'calculator, rounding 0.15 half away from zero, writes 0.2%; it now passes each value as its decimal text and works 100p '
    'in decimal.\n'
    '- **A chance that is not 1 stays below 1, again** (§14 rule 74). In a model of 12 digits, LR/(LR + N − 1) came out as '
    'exactly 1 for an LR of about a trillion times N, and IDLab wrote "100%"; it writes "over 99.9%" from 0.9995, since with N '
    'of 2 or more the chance is never 1.\n\n'
    '**What changed in v7zzu** (1 Dec 2026, morning;', 'the block at the top')

# ---------------------------------------------------------------- section 11
rep('- **A meta-analysis** (v7zzu; MetaLab\'s `mqEffects`, `mqPool`, `mqEgger`).',
    '- **Likelihood ratios that multiply, and the chance for N** (v7zzv; IDLab\'s `idProd`, `idPost`, `idStatD`). The LR of '
    'independent pieces of evidence is the product of their LRs; the chance that the skeleton is the missing person, if he is '
    '1 of N people each as likely as the others, is LR/(LR + N − 1), from posterior odds = LR × 1/(N − 1). The stature LR '
    'is a ratio of two normal densities of the femur\'s length: for him, from the regression of femur on stature at his '
    'stature, with the residual variance; for someone else, an equal mixture of men and women, each at the femur that the '
    'regression gives at the survey\'s mean stature. An LR over a product of up to ten LRs from 1E−20 to 1E20 stays inside '
    'the range of both the Prime and the harness; in a model of 12 digits every text is the exact numbers\' text.\n'
    '- **A meta-analysis** (v7zzu; MetaLab\'s `mqEffects`, `mqPool`, `mqEgger`).', 'section 11')

# ---------------------------------------------------------------- section 14
i88 = s.index('88. **A refusal reads alone** (v7zzu).')
e88 = s.index('\n', i88)
new_rules = (
    '\n89. **Draw the soft keys after the page** (v7zzv). `DRAWMENU` draws on the screen, G0; a `BLIT_P` of a whole page from G1 '
    'afterwards paints over it. Call `DRAWMENU` after the page\'s last `BLIT_P`; the harness does not show the fault, so the '
    'verify script checks the order and the renderer shows it.\n'
    '90. **Check by a sweep any sentence that says how a number behaves** (v7zzv). "Grows", "falls", "is largest at" and '
    '"is over 1 from ... to ..." are claims about a function: work it out at every value the student can set, and write what '
    'the sweep shows.\n'
    '91. **Check a new name against every word of the fleet and against the CAS** (v7zzv). A routine of the one pool of names '
    'must not be spelled like another program\'s routine, variable or parameter, ignoring case, nor like a CAS command that '
    'the list of built-ins lacks (`idn`); the verify script compares every name with every word of every other program.\n'
    '92. **Set a range so that every number made from it stays inside the harness too** (v7zzv). The harness\'s doubles stop '
    'at 1.8E308 where the Prime goes to 9.99E499; a range whose products or odds go beyond the doubles cannot be checked on '
    'the PC, so narrow it unless the larger range is needed, and then model it in decimal.\n'
    '93. **Work a paper\'s printed numbers again from its inputs** (v7zzv). Rounding before multiplying, a rounded mean, a '
    'truncated quotient and a misprinted total all appear in print; a program works from the inputs, and its help says where '
    'its numbers differ from the printed ones and why.\n'
    '94. **Hold a test value as the decimal that the calculator holds** (v7zzv). A binary double such as 0.0015 is a hair below '
    'the decimal, so a reference that rounds it can differ from the calculator at a half; give the reference the decimal text '
    '(`mp.mpf(repr(x))`) and work the rounding in decimal.')
s = s[:e88] + new_rules + s[e88:]
assert s.index('88. **A refusal reads alone**') < s.index('89. **Draw the soft keys') < s.index('94. **Hold a test value') < s.index('## 15 · Current fleet')

# ---------------------------------------------------------------- section 15
rep('**An eighth candidate, not one of the 36** (round 42, v7zzu, 1 Dec 2026):',
    '**A ninth candidate, not one of the 36** (round 43, v7zzv, 1 Dec 2026): **IDLab** beta ver01 '
    '(`candidates/IDLab_beta_ver01.txt`), a program for the second volume beyond the plan: the statistics of a positive '
    'identification, from the case of Steadman, Adams and Konigsberg (2006). A chart of the LRs of five pieces of evidence '
    '(sex, age, stature, teeth and a healed leg fracture) on a scale of powers of ten, with their product and the chance that '
    'the skeleton is the missing man if he is 1 of N people; a tap picks a piece and Drop leaves it out; Detail shows how each '
    'LR was found, with what-ifs for the femur, the teeth and the fracture sample; Prior draws the chance against N; My LRs in '
    'D1 multiplies the student\'s own; twelve help pages; `ID_VALS` in Home. Its verify script: %d checks, 0 failed; the '
    'monkey: 1,000 runs, 1,000 OK. Checked and toured on the Virtual Calculator; not yet run on a G1 or a G2.\n\n'
    '**An eighth candidate, not one of the 36** (round 42, v7zzu, 1 Dec 2026):' % NCHK, 'section 15')

# ---------------------------------------------------------------- section 16
rep('**MetaLab beta ver01 on the Virtual Calculator (v7zzu;',
    '**IDLab beta ver01 on the Virtual Calculator (v7zzv; 1 Dec 2026, `verify/round43/vc_record.txt`).** The final file was '
    'Checked at %s ("No errors in the program") and collected before anything ran, then toured whole from the Program Catalog '
    '(%d captures): the chart with Drop, Put in and the refusal of the last drop, the five pages of the pieces with their '
    'what-ifs, the prior page with keys and taps, the twelve help pages and Esc, and then `diagnostics/IdSeedA_beta1.txt` and '
    '`IdSeedZ_beta1.txt` put four LRs and ten LRs of 1E20 into D1 for My LRs in D1. Every text with a number, %d in all, was '
    'the exact numbers\' text, at the top of the range too (a product of 1E200, odds of 1.00E191 to 1). tesseract reads the '
    'times sign as a letter x or not at all, so a line with it is compared with the letter set aside. An earlier tour of the '
    'same code, before a comment of the header changed, had shown the same.\n\n'
    '**MetaLab beta ver01 on the Virtual Calculator (v7zzu;' % (TCHK, NCAP, NTXT), 'section 16')

io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
os.remove(OLD)
print('wrote %s (%d checks; %d captures, %d texts; Checked at %s); removed %s' % (NEW, NCHK, NCAP, NTXT, TCHK, OLD))
