#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzk.py -- round 32 (29 Nov 2026, night): Lessons Learned v7zzk from v7zzj, by exact replacements (each old
text must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzk" block at the top; in
section 11, the roots of a quadratic as sums of numbers of one sign; in section 12, two chances that add up to 1 shown
alike, the verbal scale's sources, and two scales of words named where a student meets them; in section 14, rules 54 and 55; in section 15, the candidate LRLab; in section
16, LRLab's tour and how a box over the Program Catalog is read.  Then it removes v7zzj (git keeps it).

Run from the repository's root:   python3 verify/round32/make_ll_v7zzk.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'docs/lessons-learned_v7zzj.md', 'docs/lessons-learned_v7zzk.md'
s = io.open(os.path.join(ROOT, OLD), encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zzj · 29 November 2026, round 31: the Prime Loader\'s chapter lists read from the book, a '
    'Sample\'s limit of 1,500,000 characters, and what a page shows against what it holds (v7zzi 29 November 2026',
    '*Roger Metcalf & Claude · v7zzk · 29 November 2026, round 32: LRLab, the first program for the second volume, and '
    'what its checks found: a textbook\'s arithmetic worked again, crossing points that keep their digits, numbers that '
    'outgrow their boxes, two scales of words for an LR, and a message box read alone (v7zzj 29 November 2026, round 31: '
    'the Prime Loader\'s chapter lists '
    'read from the book, a Sample\'s limit of 1,500,000 characters, and what a page shows against what it holds; v7zzi 29 '
    'November 2026', 'the title')

rep('**What changed in v7zzj** (29 Nov 2026, evening; round 31,',
    '**What changed in v7zzk** (29 Nov 2026, night; round 32, `verify/round32/README.md`: LRLab beta ver01, the first '
    'program for the second volume of the Statisticles books, which is to be about forensic statistics; a candidate in '
    '`candidates/`, not one of the 36 *Statisticles*):\n\n'
    '- **A printed example is worked again with every digit before a program uses it** (§14 rule 54). LRLab\'s eight '
    'examples are David Lucy\'s (*Introduction to Statistics for Forensic Scientists*, 2005), and each one was worked '
    'again with exact fractions and with SciPy. Three of Lucy\'s LRs differ a little from the exact ones because Lucy '
    'rounds each step: the height is 1.947 (Lucy 1.97), the pellets 1,052 (Lucy 1,070) and the rare trousers 172.4 (Lucy '
    'about 173). One is a slip: for the shoe mark Lucy prints 2,777.3, which is 97,200,000 / 34,998 alone, because the '
    'top of the fraction, P(E | Hp) = 2/6 = 1/3, was left out of the arithmetic (p. 147, read on the page image), and '
    'the LR is 925.8. LRLab\'s help page 8 names each difference, so that a student with the book in hand does not take '
    'the program for wrong.\n'
    '- **The roots of a quadratic as sums of numbers of one sign** (§11). The points where two normal curves cross, where '
    'the LR is 1, are the roots of a quadratic. The textbook formula lost digits to a difference of two nearly equal '
    'numbers: a relative error of 2.6E−9 against mpmath at 50 digits. Written as sums of numbers of one sign, with the '
    'second root from the product of the two roots, the largest relative error is 2.4E−14 (`lrCross`).\n'
    '- **Two chances that add up to 1 are shown alike** (§12). On the Virtual Calculator the first file showed odds of 231 '
    'to 113 as P(Hp) = 0.6715 and P(Hd) = 0.328, which a reader adds up to 0.9995. Both get four decimals now (0.6715 '
    'and 0.3285), and only a chance below 0.01 gets three significant digits instead.\n'
    '- **Two scales of words for an LR, and the difference named where the student meets it** (§12). The ENFSI guideline '
    'itself (approved version 3.0, 2015) has, in its table on p. 17, a row for an LR of exactly 1 and then begins weak '
    'support at 2, so it gives no words for an LR between 1 and 2; Aitken and Taroni (*Handbook of Forensic Statistics*, '
    '2020, p. 21) begin weak support just above 1. DNAMixLR follows the guideline\'s table and LRLab follows Aitken and '
    'Taroni, so Lucy\'s eyewitness, an LR of 1.947, is "weak support for Hp" in LRLab and "about equal support for Hp and '
    'Hd" in DNAMixLR. Roger (29 Nov 2026, 20:11): "note them both and say here\'s a difference to be aware of". Both '
    'scales are kept, LRLab\'s help page 6 names the difference, and the verify script\'s B26 checks the page\'s words '
    'against DNAMixLR\'s own routine, `dmVerbal`, run in the harness from `programs/`.\n'
    '- **A number that grows takes a power of ten where its box ends, and a power of ten has an end too** (§13). The run '
    'of LRLab\'s labels under random use found, on three files one after another, numbers that no ordinary check had '
    'reached: an LR of 245,376,658,173 in the big type beside the chart (119 pixels in a box of 110), "1 in '
    '245,000,000,000" under the squares, odds of 1 to 121,578,972,671 in the table, and odds of 1 to 3.74E153067611, '
    'whose power of ten has nine digits and whose first digits mean nothing, because the calculator keeps only 12 digits '
    'of the logarithm. An LR and the N of "1 in N" take a power of ten from 1E10 now, and odds beyond 1E999 read '
    '"> 1E999", as the LR itself does.\n'
    '- **A message box over the Program Catalog is read alone** (§16). tesseract read the refusal "k must be a whole '
    'number from 0 to n, so nothing was changed." not at all, and other refusals with the catalog\'s rows between their '
    'lines. The inside of a box is the one place on the screen in RGB(232, 241, 246), so the tour now cuts a capture to '
    'that color\'s extent before tesseract reads it (`verify/round32/vc_LRLab.py`, `boxtext`). Words that stand beside '
    'other text, such as "Hp is ruled out by the evidence" beside the lines of a hint, are read from their own corner.\n'
    '- **A screen\'s state is set up by replaying its keys** (§14 rule 55). `verify/round32/vc_numbers.py` sets each '
    'capture of the tour beside the harness\'s screen for the same keys by replaying, in the harness, every key, tap and '
    'typed value that the tour sent before that capture, with no idle key, so that the harness stops with '
    '`HarnessStall` at the page the program is showing when the keys run out.\n\n'
    '**What changed in v7zzj** (29 Nov 2026, evening; round 31,', 'the block at the top')

rep('## 11 · Numerical methods\n\n',
    '## 11 · Numerical methods\n\n'
    '- **The roots of a quadratic as sums of numbers of one sign** (v7zzk; LRLab\'s `lrCross`). Two normal curves, means '
    'μp and μd and SDs σp and σd, cross where ln σp + zp²/2 = ln σd + zd²/2, a quadratic in u = x − μp. With D = μp − μd, '
    'V = (σd − σp)(σd + σp) (never σd² − σp²), L = ln(σd/σp) and E = D² + 2VL (a sum of two numbers of one sign, since V '
    'and L have the same sign), the root farther from μp is u = D σp²/V ± σp σd √E / |V|, taken with the sign that adds '
    'two numbers of one sign, and the other root comes from the product of the roots, −σp²(D² + 2σd² L)/V divided by '
    'the first. The textbook formula lost digits to a difference of two nearly equal numbers (a relative error of 2.6E−9 '
    'against mpmath at 50 digits); this one keeps them (2.4E−14). Equal SDs are their own case: one crossing, halfway '
    'between the means.\n'
    '- **A density as a logarithm, and a ratio of densities as a difference of logarithms** (v7zzk; LRLab\'s `lrCalc`). '
    'log₁₀ f = −log₁₀ σ − log₁₀ √(2π) − z²/(2 ln 10), and log₁₀ LR = log₁₀(σd/σp) + (zd − zp)(zd + zp)/(2 ln 10), with '
    'the difference of squares written as a product, so that a height far out in a tail never becomes 0 and an LR of '
    '1E546 still has its four digits. The Prime\'s 12 digits of the two constants, 0.399089934179 and 0.217147240952, are '
    'checked to 12 digits.\n', 'section 11')

rep('## 12 · Statistical wording\n\n',
    '## 12 · Statistical wording\n\n'
    '- **Two chances that add up to 1 are shown alike** (v7zzk; LRLab\'s `lrPrL`). P(Hp) = 0.6715 beside P(Hd) = 0.328 '
    'reads as a sum of 0.9995; with four decimals each, 0.6715 and 0.3285 add up to 1 as shown. A chance below 0.01 gets '
    'three significant digits instead, so that a small chance shows what is left of it, and a chance that is not 1 never '
    'prints as 1 ("> 0.9999").\n'
    '- **A verbal scale for an LR is quoted with its source and its date** (v7zzk). LRLab uses the scale of ENFSI (2015) '
    'as Aitken and Taroni give it in the *Handbook of Forensic Statistics* (2020, p. 21): weak, moderate, moderately '
    'strong, strong, very strong and extremely strong support, for log₁₀ LR from 0 to 1, 1 to 2, 2 to 3, 3 to 4, 4 to 6 '
    'and above 6, read the other way for an LR below 1. Evett and others (2000) called the first step "limited support" '
    '(Lucy 2005, Table 11.4; Aitken and Taroni 2004, Table 3.10). The words have changed over the years, so a program '
    'gives the number with them.\n'
    '- **When two programs put an LR into words on two scales, a help page names the difference** (v7zzk; LRLab\'s help '
    'page 6). The ENFSI guideline itself (approved version 3.0, 2015) has, in its table on p. 17, a row for an LR of '
    'exactly 1 and then begins weak support at 2, so it gives no words for an LR between 1 and 2, and it says on p. 18 '
    'that its ranges are indicative, one continuous scale of the strength of support. DNAMixLR follows that table (its '
    '`dmVerbal` calls an LR from 1/2 to 2 "about equal support for Hp and Hd"), and LRLab follows Aitken and Taroni, who '
    'begin weak support just above 1. So Lucy\'s eyewitness, an LR of 1.947, is "weak support for Hp" in LRLab and "about '
    'equal support for Hp and Hd" in DNAMixLR. Roger kept both (29 Nov 2026, 20:11: "note them both and say here\'s a '
    'difference to be aware of"), and the page ends by telling the student to look, in any report that puts an LR into '
    'words, for the LR itself and for the scale that its words came from.\n', 'section 12')

rep('verify/round31/see_page.js` is the model). Round 31 began with a report of words that only a hidden menu held.\n',
    'verify/round31/see_page.js` is the model). Round 31 began with a report of words that only a hidden menu held.\n'
    '54. **A printed example is worked again with every digit before a program uses it** (v7zzk). Work each number of a '
    'textbook\'s example again with exact fractions or with SciPy, read the page image where the scan\'s text is unclear, '
    'and name every difference where the student will meet it (a help page), with its reason: rounding at each step, or a '
    'slip. Lucy\'s shoe mark (2,777.3 for 925.8) would otherwise have looked like LRLab\'s mistake to a student with the '
    'book open.\n'
    '55. **A screen\'s state is set up by replaying its keys** (v7zzk). To set a capture of the calculator beside the '
    'harness\'s screen for the same state, replay in the harness every key, tap and typed value that the tour sent before '
    'that capture, with no idle key: `Harness(idle_key=None)` stops with `HarnessStall` at the page that the program is '
    'showing when the keys run out (`verify/round32/vc_numbers.py`). Setting the program\'s variables instead would skip '
    'what the keys do on the way, which is part of what is being checked.\n', 'section 14')

rep('**One current set, 29 November 2026, afternoon**',
    '**A candidate, not one of the 36** (round 32, v7zzk, 29 Nov 2026, night): **LRLab** beta ver01 '
    '(`candidates/LRLab_beta_ver01.txt`), the first program for the second volume of the Statisticles books, on forensic '
    'statistics. It shows the likelihood ratio three ways: two normal curves and the ratio of their heights at the value '
    'that was seen, with a strip of the LR at every value; counted evidence with 1,000 squares; and a ladder of odds, with '
    'a table of one LR against many starting odds. It has Lucy\'s eight examples, the ENFSI scale\'s words, a help page '
    'on how DNAMixLR\'s words for an LR differ, and `LR_VALS` in Home. Checked and toured on the Virtual Calculator; not '
    'yet run on a G1 or a G2.\n\n'
    '**One current set, 29 November 2026, afternoon**', 'section 15')

import re as _re
R32 = os.path.join(ROOT, 'verify', 'round32')
NCAP = len([f for f in os.listdir(os.path.join(R32, 'vc')) if f.endswith('.png')])
_vn = io.open(os.path.join(R32, 'vc_numbers_output.txt'), encoding='utf-8').read().strip().split('\n')[-1]
_m = _re.match(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, (\d+) to read by eye', _vn)
assert _m, _vn
NREAD, NTXT, NTES, NEYE = (int(x) for x in _m.groups())
VC_PARAGRAPH = ('**LRLab beta ver01 on the Virtual Calculator (v7zzk; 29 Nov 2026, 19:01 to 20:33, `verify/round32/vc_record.txt`).** '
    'Three files were Checked ("No errors in the program"), each collected before anything ran, and each was toured whole from the '
    'Program Catalog. The first (19:01) worked on the firmware page by page, and its ladder showed P(Hp) = 0.6715 beside P(Hd) = 0.328, '
    'which is why both chances get four decimals now (§12). The second (19:35) was toured from its opening page to Quit with no stop, '
    '83 captures, and every text with a digit of 75 of them, 912 in all, was the harness\'s for the same keys. The final file (20:21), '
    'which adds help page 6 on the two scales of words (§12), was toured the same way, %d captures: every text with a digit of %d of '
    'them, %s in all, is the harness\'s for the same keys, %s found by tesseract and %d read by eye in cut-outs made where the harness '
    'drew each text (`vc_look.py`); set beside the second file\'s tour, 55 of the 83 captures that both tours have are the same pixel '
    'for pixel, and the other 28 differ only in the clock, the program\'s size in the Program Catalog, and the words and page numbers '
    'that the new help page changed; and each of its seven message boxes took the lines that `tools/msgbox_fit_v1.py` gives. **A box over the Program '
    'Catalog is read alone:** tesseract did not read the refusal "k must be a whole number from 0 to n, so nothing was changed." at all '
    'over the catalog\'s rows, so the tour cuts a capture to the box\'s fill, RGB(232, 241, 246), the one place on the screen in that '
    'color, before it reads the box (`vc_LRLab.py`, `boxtext`), and words that stand beside other text are read from their own corner. '
    'The Program Catalog showed the second file at 160 KB before Check and 181 KB once it had run, and the final file at 185 KB once '
    'it had run.' % (NCAP, NREAD, '{:,}'.format(NTXT), '{:,}'.format(NTES), NEYE))
rep('\n\n---\n\n*Free for educational and personal use.',
    '\n\n' + VC_PARAGRAPH + '\n\n---\n\n*Free for educational and personal use.', 'section 16')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='').write(s)
os.remove(os.path.join(ROOT, OLD))
print('wrote %s (%d characters) and removed %s' % (NEW, len(s), OLD))
