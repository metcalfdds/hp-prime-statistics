#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzt.py -- round 41 (1 Dec 2026): Lessons Learned v7zzt from v7zzs, by exact replacements (each old text must
stand exactly once, or the build stops).  What it adds: the "What changed in v7zzt" block at the top; in section 11, a
lineup of plots; in section 14, rules 78 (a lineup's plots in standard units, and rounded made-up samples from the data's
mean and Sheppard's SD exactly), 79 (no binomial p-value for picks of the same data), 80 (a key for a GETKEY inside a
computation is queued with anytime=True) and 81 (a large file-level list is let go at the end); in section 15, FitCheck
beta ver03; in section 16, FitCheck's tour and the reader that finds the data's plot in a capture.  The numbers are read
from the round's records.  Then it removes v7zzs (git keeps it).
Run from the repository's root, after the checks and the tour:   python3 verify/round41/make_ll_v7zzt.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzs.md', 'docs/lessons-learned_v7zzt.md'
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
V = rd('verify/verify_FitCheck_beta_ver03_output.txt')
m = re.search(r'^(\d+) checks, 0 failed', V, re.M)
if not m:
    sys.exit('BUILD STOPPED: the verify script has not ended with 0 failed')
NCHK = int(m.group(1))
MO = rd('verify/monkey_FitCheck_beta_ver03_output.txt')
k = re.search(r'^\s+OK\s+(\d+)\s*$', MO, re.M)
if not k or int(k.group(1)) != 1000 or re.search(r'^\s+(CRASH|FREEZE|STALL|STATE|GUARD|HARNESS)\s', MO, re.M):
    sys.exit('BUILD STOPPED: the monkey has not ended 1,000 OK')
SIM = rd('verify/round41/lineup_sim_output.txt')
if not re.search(r'^12 checks, 0 failed', SIM, re.M):
    sys.exit('BUILD STOPPED: the simulation has not ended 12 checks, 0 failed')
L3 = re.findall(r'8 or more of 25 do so ([0-9.]+) of the time, where the binomial distribution says ([0-9.e+-]+)', SIM)
if len(L3) != 2:
    sys.exit('BUILD STOPPED: the two L3 lines')
P8 = '%d to %d times in 100' % (round(100 * min(float(a) for a, b in L3)), round(100 * max(float(a) for a, b in L3)))
B8 = '%g times in 100,000' % round(1e5 * float(L3[0][1]), 1)
REC = rd('verify/round41/vc_record.txt')
if 'Checked at 05:27' not in REC:
    sys.exit('BUILD STOPPED: the record does not name the final Check')

# ---------------------------------------------------------------- the title and the block at the top
rep('*Roger Metcalf & Claude · v7zzs · 30 November 2026, round 40:',
    '*Roger Metcalf & Claude · v7zzt · 1 December 2026, round 41: FitCheck beta ver03, a lineup of plots, and what its '
    'design and its tour taught: plots in standard units, rounded made-up samples drawn from the data\'s mean and '
    'Sheppard\'s SD exactly, no binomial p-value for a class that looks at the same data, and a large list let go at the '
    'end (v7zzs 30 November 2026, round 40:', 'title')
rep('**What changed in v7zzs** (30 Nov 2026, night;',
    '**What changed in v7zzt** (1 Dec 2026, morning; round 41, `verify/round41/README.md`: FitCheck beta ver03, a lineup of '
    '20 plots on its normality pages, the second idea that Roger asked for from the journal *Technology Innovations in '
    'Statistics Education* (Casement and McSweeney 2022); starter pack v34 and the Prime Loader v2z):\n\n'
    '- **A lineup of plots in standard units** (§11, §14 rule 78). Twenty plots, one of the data and 19 of normal samples '
    'of the same size, each sample put in standard units with its own mean and SD. A normal sample\'s shape in standard '
    'units does not depend on its mean and SD, so when the data are normal the 20 plots are exactly alike, and any way of '
    'picking finds the data 1 time in 20 (`verify/round41/lineup_sim.py`, L1, n from 5 to 432).\n'
    '- **Rounded data need rounded made-up samples, from the data\'s mean and Sheppard\'s SD exactly** (§14 rule 78). '
    'Values written to a unit make steps on a Q-Q plot. With made-up samples that were not rounded, an automatic viewer '
    'that looked for steps found Rossi-like data (432 whole years, SD 6.5) every time; drawn the obvious way, the data\'s '
    'SD times plain normal values, rounded, the data\'s steps were too typical among the others\'. FitCheck puts each '
    'made-up sample in standard units first and then takes it to the data\'s mean plus Sheppard\'s SD, sqrt(s^2 - '
    'u^2/12), times each value, rounded: then the data\'s place among the 20 is alike for every place, by steps and by the '
    'Q-Q line\'s correlation (L2). For data that take only a few values it is not quite so.\n'
    '- **No binomial p-value for a class that looks at the same data** (§14 rule 79). A class\'s calculators each draw '
    'their own lineup of the same data (the R package nullabor\'s scenario II), so the picks are not independent: when '
    'the data happen to look odd, many people find them. In L3, 8 or more of 25 people found normal data %s, where the '
    'binomial distribution says %s. FitCheck gives no p-value for a class; Casement and McSweeney\'s app gives '
    'the binomial one, and says that it needs independence.\n'
    '- **A key for a GETKEY inside a computation is queued with anytime=True** (§14 rule 80). The harness gives a queued '
    'key to the next wait; Esc pressed while a lineup was made reached no GETKEY until it was queued with `anytime=True`, '
    'and then the refusal could be driven (`verify/verify_FitCheck_beta_ver03.py`, B21 to B23).\n'
    '- **A large file-level list is let go at the end** (§14 rule 81). File-level variables stay in the program\'s file '
    'after it ends: the first file of FitCheck beta ver03 grew in the Program Catalog from 441 KB to 533 KB with a lineup '
    'of Rossi\'s 432 ages, whose 8,208 made-up values it kept. The final file sets the list to {0} at Quit.\n\n'
    '**What changed in v7zzs** (30 Nov 2026, night;' % (P8, B8), 'the block at the top')

# ---------------------------------------------------------------- section 11
rep('- **The first and second digits of a value** (v7zzs; BenfordLab\'s `bjDig`).',
    '- **A lineup of plots** (v7zzt; FitCheck\'s `fc_LuMake`, `fc_LuDraw`). The data\'s plot at a random place, MIN(20, 1 + '
    'IP(RANDOM * 20)); 19 samples of n normal values by Marsaglia\'s polar method, each put in standard units with its own '
    'mean and SD (two passes), and, when the data are written to a unit u, taken to the data\'s mean less its whole part '
    'plus Sheppard\'s SD times each value, ROUND(fr + q z, 0) in units of u, q = sqrt(s^2 - u^2/12)/u, and put in standard '
    'units again; the unit is the largest power of ten that every value is a whole number of, from s/10,000 up. All 19 in '
    'one list of 19 n values (n at most 500: a list holds 10,000); the 20 plots drawn once into G2 and copied from there; '
    'a tap on a plot is read from the same boxes the drawing uses.\n'
    '- **The first and second digits of a value** (v7zzs; BenfordLab\'s `bjDig`).', 'section 11')

# ---------------------------------------------------------------- section 14
rep('77. **TYPE first where the harness stops** (v7zzs).',
    '78. **A lineup\'s plots in standard units; rounded data, rounded made-up samples** (v7zzt). Put every plot\'s sample, '
    'the data\'s too, in standard units with its own mean and SD, so that only the shape differs and normal data are '
    'exactly one of 20 alike plots. When the data are written to a unit, round the made-up samples to it, from the data\'s '
    'mean and Sheppard\'s SD exactly (each sample in standard units first), or the steps give the data away. Try the '
    'design with an automatic viewer before it goes to the calculator (`verify/round41/lineup_sim.py`).\n'
    '79. **No binomial p-value for picks of the same data** (v7zzt). People who each look at a lineup of the same data do '
    'not pick independently; the binomial distribution makes many finds look far rarer than they are. Give the one '
    'person\'s p (1/20), and no p for a class.\n'
    '80. **A key that must reach a GETKEY inside a computation is queued with anytime=True** (v7zzt). The harness hands a '
    'queued key to the next wait for input; a press meant for a check of Esc inside a loop (a busy box) needs '
    '`h.press(\'Esc\', anytime=True)`.\n'
    '81. **Let a large file-level list go at the end** (v7zzt). File-level variables are kept in the program\'s file after '
    'it ends, and a full calculator has no room to spare: set a list of thousands of values to {0} at Quit when the next '
    'run makes it again anyway.\n'
    '77. **TYPE first where the harness stops** (v7zzs).', 'section 14')
i77 = s.index('77. **TYPE first where the harness stops** (v7zzs).')
e77 = s.index('\n', i77)
r78 = s.index('78. **A lineup\'s plots in standard units;')
block = s[r78:i77]
s = s[:r78] + s[i77:e77 + 1] + block + s[e77 + 1:]
assert s.index('77. **TYPE first') < s.index('78. **A lineup') < s.index('79. **No binomial') < s.index('80. **A key that') < s.index('81. **Let a large')

# ---------------------------------------------------------------- section 15
rep('| **FitCheck** | beta ver02 | **30 Nov, evening (round 39), beta ver02:**',
    '| **FitCheck** | beta ver03 | **1 Dec, morning (round 41), beta ver03:** a lineup of 20 plots on the normality pages '
    '(the sixth soft key is More; the second row holds Lineup and Menu): one plot of the data and 19 of normal samples of '
    'the same size, all in standard units, rounded like the data when the data are written to a unit; a tap picks a plot '
    'and the data\'s plot is framed in red (found: p = 0.05); Q-Q, Hist, New, Show, Why; no p-value for a class; a sample '
    'in bins or of more than 500 values refused; the made-up values let go at Quit; help 14 pages. Its verify script: %d '
    'checks, 0 failed; the monkey: 1,000 runs, 1,000 OK. Virtual Calculator: Checked and toured. **30 Nov, evening (round '
    '39), beta ver02:**' % NCHK, 'section 15')

# ---------------------------------------------------------------- section 16
rep('**BenfordLab beta ver01 on the Virtual Calculator (v7zzs;',
    '**FitCheck beta ver03 on the Virtual Calculator (v7zzt; 1 Dec 2026, `verify/round41/vc_record.txt`).** Two files were '
    'Checked ("No errors in the program"; 05:16 and 05:27), each collected before anything ran. The lineup\'s made-up '
    'samples are HP\'s own random numbers, so the tour found the data\'s plot in each capture by its points '
    '(`verify/round41/vc_lineup.py`): the data\'s points stand where the data alone put them, for a scale of the values '
    'that the made-up samples set, and in every capture exactly one plot of the 20 was so (Darwin\'s 15 differences, 3 x 3 '
    'squares; Rossi\'s 432 ages, single pixels), the plot that the program framed in red. Tapped, that plot turned the '
    'three lines red. Read the soft keys from the strip at y 218 to 239, negated, with tesseract\'s single-line mode: the '
    'whole-screen reading misses them, and the orange title band is sometimes missed too.\n\n'
    '**BenfordLab beta ver01 on the Virtual Calculator (v7zzs;', 'section 16')

io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
os.remove(OLD)
print('wrote %s (%d checks; class: %s against %s); removed %s' % (NEW, NCHK, P8, B8, OLD))
