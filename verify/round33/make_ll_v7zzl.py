#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzl.py -- round 33 (30 Nov 2026): Lessons Learned v7zzl from v7zzk, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzl" block at the top; in section 6,
a soft key's width and a note drawn after its line; in section 11, numbers written from the numbers themselves with no
more digits than the calculator's 12 keep, and a tie that 12 digits cannot see; in section 12, "for most profiles" and
a column of odds headed like a chance; in section 14, rules 56 to 59; in section 15, the candidate ProfileLab; in
section 16, ProfileLab's tour.  The numbers of the tour are read from the round's records.  Then it removes v7zzk (git
keeps it).

Run from the repository's root:   python3 verify/round33/make_ll_v7zzl.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'docs/lessons-learned_v7zzk.md', 'docs/lessons-learned_v7zzl.md'
s = io.open(os.path.join(ROOT, OLD), encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


# ---- the numbers of the final tour, from the round's records
R33 = os.path.join(ROOT, 'verify', 'round33')
NCAP = len([f for f in os.listdir(os.path.join(R33, 'vc')) if f.endswith('.png')])
_vn = io.open(os.path.join(R33, 'vc_numbers_output.txt'), encoding='utf-8').read().strip().split('\n')[-1]
_m = re.match(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, (\d+) to read by eye', _vn)
assert _m, _vn
NREAD, NTXT, NTES, NEYE = (int(x) for x in _m.groups())
_vf = io.open(os.path.join(ROOT, 'verify', 'verify_ProfileLab_beta_ver01_output.txt'), encoding='utf-8').read().strip().split('\n')[-1]
_m = re.match(r'(\d+) checks, 0 failed', _vf)
assert _m, _vf
NCHK = int(_m.group(1))


def n(x):
    return '{:,}'.format(x)


rep('*Roger Metcalf & Claude · v7zzk · 29 November 2026, round 32: LRLab, the first program for the second volume, and '
    'what its checks found: a textbook\'s arithmetic worked again, crossing points that keep their digits, numbers that '
    'outgrow their boxes, two scales of words for an LR, and a message box read alone (v7zzj 29 November 2026, round 31:',
    '*Roger Metcalf & Claude · v7zzl · 30 November 2026, round 33: ProfileLab, the second program for the second volume, '
    'and what its checks found: numbers written with no more digits than the calculator\'s 12 keep, a tie that 12 digits '
    'cannot see, a soft key\'s width, and a note drawn after its line (v7zzk 29 November 2026, round 32: LRLab, the first '
    'program for the second volume, and what its checks found: a textbook\'s arithmetic worked again, crossing points that '
    'keep their digits, numbers that outgrow their boxes, two scales of words for an LR, and a message box read alone; '
    'v7zzj 29 November 2026, round 31:', 'the title')

rep('**What changed in v7zzk** (29 Nov 2026, night; round 32,',
    '**What changed in v7zzl** (30 Nov 2026, just after midnight; round 33, `verify/round33/README.md`: ProfileLab beta '
    'ver01, the second program for the second volume of the Statisticles books, on how rare a DNA profile is; a candidate '
    'in `candidates/`, not one of the 36 *Statisticles*):\n\n'
    '- **A number on the screen is written from the number itself, with no more digits than the calculator\'s 12 keep** '
    '(§11, §14 rule 56). ProfileLab\'s third file added up the logarithms of the loci\'s chances, took 10 to that power, '
    'and wrote every "1 in N" below 1E10 in full. On the Virtual Calculator it wrote 1 / (N p) = 9,405,207,084 for the '
    'common types at 20 loci (African American, θ = 0.049, 18,000,000 people), where the exact number is 9,405,207,087.89. '
    'A sum of logarithms near 17 keeps only 10 decimals in 12 digits, so 20 of them keep as few as 9 digits of the number '
    '(the largest relative error over 20,000 random profiles: 1.0E−9). Multiplied, the chances keep at least 10 (6.6E−11). '
    'The final file multiplies them for its numbers and keeps the logarithms for the chart, writes each number from the '
    'number itself, in full below 1,000,000 and with three significant digits and a power of ten from there ("9.41E9"), '
    'and writes an X that the student typed, which is exact, in full up to 9,999,999,999. Over 50,000 random profiles in '
    'a model of the calculator\'s arithmetic, the third file\'s way wrote 1,149 of 17,299 numbers of 1/(N p) below 1E10 '
    'with another last digit than the exact one\'s, and the final file\'s way none below 10,000,000. LRLab beta ver01 '
    'writes an LR in full up to 9,999,999,999 and has the same fault (`verify/round33/digits12_lrlab.py`).\n'
    '- **A tie that 12 digits cannot see** (§11). An exact number can lie exactly between two texts: D3S1358 14, 18 for '
    'the African American people at θ = 0.088 is 1 in 26.775, and 62/684 has no end as a decimal, so the calculator\'s 12 '
    'digits make it 26.7749999999 and the text 26.77, half a unit from the exact number, as 26.78 would be. A typed X '
    'divided by a typed N keeps its tie, and ROUND rounds it up; a logarithm and back again broke 154 such ties the wrong '
    'way in the sweep.\n'
    '- **A model of the calculator\'s 12 digits finds what the harness\'s 16 cannot** (§14 rule 57). The harness wrote '
    '9,405,207,088, the exact number\'s text, where the calculator wrote 9,405,207,084; Python\'s decimal module at 12 '
    'digits, each step in the program\'s order, gave the calculator\'s own number. ProfileLab\'s verify script runs that '
    'model on the tour\'s screen and on 3,000 random profiles (A16), as RegressLab\'s did in round 26 '
    '(`verify/round26/decimal12_model.py`).\n'
    '- **A soft key\'s label has about 53 pixels** (§6). "Chances" on ProfileLab\'s paternity page was cut to "Chance:" '
    'at the edge of its slot on the Virtual Calculator; "Chance" fits.\n'
    '- **Draw a note after the lines that it sits on** (§6). The red line of N on ProfileLab\'s page of a database search '
    'ran through the note "The blue curve stays on 0: even ..."; the note is drawn after the line now, on a white box of '
    'its own.\n'
    '- **Two names that differ only in case confuse the tools** (§14 rule 58). ProfileLab\'s first draft had `pfTH`, a '
    'list, beside `pfTh`, theta; the verify script looks a name up ignoring case, as the calculator does, and took one for '
    'the other. `tools/case_scan_v2.py` found a routine `pfXR` beside the plot box\'s variable `pfXR`.\n'
    '- **A table of data is checked against a second publication of the same samples** (§14 rule 59). ProfileLab\'s allele '
    'counts are NIST\'s sequence data for 1,036 people, added up by length by a script; NIST\'s earlier length-based typing '
    'of the same people (R\'s forensicpopdata 1.0.4) agrees at 79 of the 80 pairs of group and locus, and the one '
    'difference, one allele at D5S818 typed 7 by length and 8 by sequence, is named in the script.\n'
    '- **"For most profiles"** (§12). θ makes a profile more common, and the LR smaller, for most profiles but not for '
    'every one: for a heterozygote of two common alleles (p = q = 0.5) the Balding-Nichols formula falls below 2pq.\n\n'
    '**What changed in v7zzk** (29 Nov 2026, night; round 32,', 'the block at the top')

rep('## 6 · Graphics\n\n',
    '## 6 · Graphics\n\n'
    '- **A soft key\'s label has about 53 pixels** (v7zzl). `DRAWMENU` cuts a label at the edge of its slot, a sixth of '
    'the screen: "Chances" showed as "Chance:" on the Virtual Calculator (ProfileLab\'s second file), and "Chance" fits. '
    'Measure a label at the glyph widths of `verify/round11/glyph_widths_vc.json` before it goes in.\n'
    '- **Draw a note after the lines that it sits on, on a box of its own** (v7zzl). A note drawn first is crossed by any '
    'line drawn later: the red line of N ran through ProfileLab\'s note of a flat curve. Draw the lines, then a white '
    'box, then the note.\n', 'section 6')

rep('## 11 · Numerical methods\n\n',
    '## 11 · Numerical methods\n\n'
    '- **A number written out in full has no more digits than the Prime\'s 12 keep** (v7zzl; ProfileLab\'s `pfIn`). '
    'A product worked out over many steps keeps about 10 of the 12 digits: 20 loci\'s chances multiplied keep at least 10 '
    '(a relative error of at most 6.6E−11 over 20,000 random profiles), and their logarithms added up, then 10 to that '
    'power, as few as 9 (1.0E−9), because a sum near 17 keeps only 10 decimals. So keep logarithms for a chart and for '
    'what can overflow, but write a number from the number itself, and write it in full only where every digit shown is '
    'right: ProfileLab writes a "1 in N" in full below 1,000,000 and with three significant digits and a power of ten '
    'from there, and an X that the student typed, which is exact, in full up to 9,999,999,999. The digits are rounded '
    'from the number (dividing by a power of ten changes none of them), so `ROUND` rounds a tie up. The model that '
    'counted all this is `verify/round33/digits12_sweep.py`.\n'
    '- **A tie that 12 digits cannot see** (v7zzl). An exact number that lies exactly between two texts (26.775 with four '
    'digits) is held as 26.7749999999 or 26.7750000001 when one of its inputs has no end as a decimal (62/684), so its '
    'last digit is the one the calculator\'s digits give, half a unit from the exact number either way. A check that '
    'compares texts counts such ties apart (ProfileLab\'s A16), and allows nothing else.\n', 'section 11')

rep('## 12 · Statistical wording\n\n',
    '## 12 · Statistical wording\n\n'
    '- **θ makes a match more likely "for most profiles"** (v7zzl; ProfileLab\'s help page 3). The Balding-Nichols '
    'formulas give a larger chance than the product rule, and so a smaller LR, which favors the defense, for most '
    'profiles, but for a heterozygote of two common alleles (p = q = 0.5) the chance falls below 2pq = 0.5: it is 0.4858 at θ = 0.03.\n'
    '- **A column of odds headed like a chance** (v7zzl). The column headed 0.1 in Aitken and Taroni\'s Table 9.11 (2004, '
    'p. 316) holds the chances after the evidence for odds before of 0.1 (a chance of 1/11), where the other columns are '
    'chances before; ProfileLab\'s Chance page uses chances before, and the note is for the book.\n', 'section 12')

rep('the program is showing when the keys run out (`verify/round32/vc_numbers.py`). Setting the program\'s variables '
    'instead would skip what the keys do on the way, which is part of what is being checked.\n',
    'the program is showing when the keys run out (`verify/round32/vc_numbers.py`). Setting the program\'s variables '
    'instead would skip what the keys do on the way, which is part of what is being checked.\n'
    '56. **A number written out in full has no more digits than the calculator\'s 12 keep** (v7zzl). Write a number from '
    'the number itself, not from 10 to the power of its logarithm, and with a power of ten from the size at which a model '
    'of the calculator\'s arithmetic finds a last digit that is not the exact one\'s, with a margin (ProfileLab: from '
    '1,000,000, where the model\'s first fault came at 100,000,000). An exact number, such as one the student typed, '
    'may be written in full farther.\n'
    '57. **A program whose numbers pass through many steps gets a model of the calculator\'s 12 digits in its verify '
    'script** (v7zzl). Python\'s decimal module at 12 digits, each step in the program\'s order, gave the calculator\'s '
    'own 9,405,207,084 where the harness gave the exact 9,405,207,088. Run it on the tour\'s screens and on random '
    'inputs, and compare every text with the text of the exact number, worked from fractions so that a tie stays a tie.\n'
    '58. **No two names of a program differ only in case** (v7zzl). The calculator matches names ignoring case, and so '
    'does a verify script that looks names up the calculator\'s way; ProfileLab\'s `pfTH` and `pfTh` were taken one for '
    'the other. Run `tools/case_scan_v2.py`, which also finds a routine with the name of a variable.\n'
    '59. **A table of data is written by a script from the publication\'s own file, and checked against a second '
    'publication of the same samples** (v7zzl). ProfileLab\'s counts come from NIST\'s spreadsheet through '
    '`verify/round33/make_pf_table.py`, whose record keeps the file\'s sha256, and they agree with NIST\'s earlier typing of '
    'the same people at 79 of 80 pairs of group and locus, the one difference named.\n', 'section 14')

rep('**A candidate, not one of the 36** (round 32, v7zzk, 29 Nov 2026, night): **LRLab** beta ver01',
    '**A second candidate, not one of the 36** (round 33, v7zzl, 30 Nov 2026): **ProfileLab** beta ver01 '
    '(`candidates/ProfileLab_beta_ver01.txt`), the second program for the second volume: how rare a DNA profile is, '
    'locus by locus on a scale of powers of ten, by the product rule and with θ, which a finger drags; the paternity index '
    'for a child, its mother, and an alleged father, with the chance that he is the father; and a search of a database, '
    'with the matches by coincidence to expect. NIST\'s allele counts for 1,036 people of four U.S. groups at the 20 CODIS '
    'core loci, Lucy\'s Turkish frequencies, seven examples from Lucy, Aitken and Taroni, and the *Handbook of Forensic '
    'Statistics*, and `PF_VALS` in Home. Checked and toured on the Virtual Calculator; not yet run on a G1 or a G2.\n\n'
    '**A candidate, not one of the 36** (round 32, v7zzk, 29 Nov 2026, night): **LRLab** beta ver01', 'section 15')

VC_PARAGRAPH = ('**ProfileLab beta ver01 on the Virtual Calculator (v7zzl; 29 Nov 2026, 22:58, to 30 Nov 2026, 00:18, '
    '`verify/round33/vc_record.txt`).** Four files were Checked ("No errors in the program"), each collected before anything ran. '
    'The second (23:02) and the third (23:17) were toured whole, 93 captures each. The second showed the soft key "Chances" cut to '
    '"Chance:" and the red line of N through a note (§6). On the third, every text with a digit of 82 captures, 1,353 in all, was set '
    'beside the harness\'s for the same keys, and 70 of the 71 different pictures that tesseract did not read were the harness\'s; the '
    'other was 1 / (N p) = 9,405,207,084 for 9,405,207,088 (§11), which a model of the calculator\'s 12 digits gave too. The final file '
    '(00:07) was toured the same way, every stage with no stop, %d captures: every text with a digit of %d of them, %s in all, is the '
    'harness\'s for the same keys, %s found by tesseract and %d read by eye in cut-outs made where the harness drew each text '
    '(`vc_look.py`, which leaves out the empty text now, because an empty text is inside every string); "1 / (N p) = 9.41E9" among '
    'them. Each of its nine message boxes took the lines that `tools/msgbox_fit_v1.py` gives, the longest five, all shown. The Virtual '
    'Calculator\'s mouse taps but does not drag, so the θ track and the chart of a search were tapped. The Program Catalog showed the '
    'final file at 182 KB before Check and 201 KB once it had run. Its verify script: %d checks, 0 failed.'
    % (NCAP, NREAD, n(NTXT), n(NTES), NEYE, NCHK))
rep('\n\n---\n\n*Free for educational and personal use.',
    '\n\n' + VC_PARAGRAPH + '\n\n---\n\n*Free for educational and personal use.', 'section 16')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='').write(s)
os.remove(os.path.join(ROOT, OLD))
print('wrote %s (%d characters) and removed %s' % (NEW, len(s), OLD))
