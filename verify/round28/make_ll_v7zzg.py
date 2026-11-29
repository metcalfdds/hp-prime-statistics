#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzg.py -- round 28 (29 Nov 2026): Lessons Learned v7zzg from v7zzf, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzg" block at the top; in section 3
TEXTOUT_P's width argument, which must be a whole number; in section 6 rows 12 pixels apart, words that wrap and words
that must not, a note's shorter form, axis labels kept on the screen, and a table's columns left out in turn; in section
11 classes that need no margin with a unit, data of a billion units, and a mean from marks far from 0; in section 13 a
value a student may type back shown with every digit, a width's top, and a message box split in two; in section 14 rule
48 (a check that can fail), rule 49 (a string's edge looked up before a string routine) and rule 50 (a dialog's text
measured as the calculator sets it); in section 3 a message box that wraps its words; in section 15 DescribeLab on the
candidates' line; in section 16 what the Virtual Calculator showed of DescribeLab.  Then it removes v7zzf (git keeps
it).  It reads v7zzf from main once pull requests #45 and #46 were merged (R28_BASE, ac460cc, whose files are round
27's commit 6a08e9e's), as make_docs_r28.py does.

Run from the repository's root:   python3 verify/round28/make_ll_v7zzg.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R28_BASE', 'ac460cc')
OLD, NEW = 'docs/lessons-learned_v7zzf.md', 'docs/lessons-learned_v7zzg.md'
s = subprocess.run(['git', 'show', BASE + ':' + OLD], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
assert s, OLD

# what the fleet sweep and the tour found, set here once they had run
SWEEP = ('every program a student can have was then driven by the monkey with it, 100 runs each (`verify/round28/fact11_sweep.py`, '
         '`fact11_sweep_output.txt`): no run stopped on it, and the runs that were not OK are lists that DataLoad, ScatterLab, SampleLab and NormExplorer write as their job, '
         'and StudRange\'s runs past the sweep\'s 30 seconds on a shared machine, which end OK with 240 (`fact11_recheck.py`)')
VC_PARA = ('**DescribeLab beta ver01 on the Virtual Calculator (v7zzg; 29 Nov 2026, 06:29 to 07:26, `verify/round28/vc_record.txt`).** '
           'Four files were Checked ("No errors in the program"), each collected before anything ran, and run from the Program Catalog with '
           '`diagnostics/DscSeed_beta1.txt` filling the lists first. The first (06:29) stopped with "Error: Invalid input" as its first table was drawn, '
           'where the harness had drawn it, and `diagnostics/TextOutProbe_beta1.txt` found why (§3: `TEXTOUT_P`\'s width must be a whole number of 0 or more). '
           'The second (06:35) was toured whole, 82 captures. The third (06:51), with two help pages in new words and a class one unit wide named by its value, '
           'gave the second\'s screens pixel for pixel but for those, and its refusal of a start needed six lines in a box that shows five (§3: a box wraps its own words). '
           'The final file (07:15) gave the third\'s screens but for the four boxes it changed and eight new ones (`vc_same_screens_vc.txt`); every number of its '
           'pages and boxes, 2,039 on 77 captures, is the harness\'s for the same keys, 2,027 found by tesseract and 12 read in the pictures (`vc_numbers.py`), '
           'and each of its 20 boxes takes the lines that `tools/msgbox_fit_v1.py` gives, five at most (`vc_boxes.py`). '
           'The Program Catalog showed DescribeLab at 214 KB as Checked and 228 KB once it had run.')


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1: sys.exit('BUILD STOPPED: %s: %d matches (wanted 1)' % (what, c))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zzf · 29 November 2026, the fourth candidate: HP\'s random numbers, a list\'s limit, and a lab that starts afresh (v7zze ',
    '*Roger Metcalf & Claude · v7zzg · 29 November 2026, the fifth candidate: a width the Prime will not take, a message box that wraps its own words, and classes that need no margin '
    '(v7zzf 29 November 2026, the fourth candidate: HP\'s random numbers, a list\'s limit, and a lab that starts afresh; v7zze ', 'the title line')

rep('**What changed in v7zzf** (29 Nov 2026, before dawn;',
    '''**What changed in v7zzg** (29 Nov 2026, morning; round 28, `verify/round28/README.md`: the fifth candidate, DescribeLab beta ver01, grouped data: a frequency table made from raw values or typed as marks and counts, its histogram, polygon and ogive, and the statistics worked out from the table beside the raw values'):

- **`TEXTOUT_P`'s width argument must be a whole number of 0 or more** (§3, §6; `diagnostics/TextOutProbe_beta1.txt`, the Virtual Calculator, 29 Nov 2026). DescribeLab's first file stopped with "Error: Invalid input" as its first table was drawn, right after its opening page (`verify/round28/vc_first_file/start_table_invalid_input.png`); the PC harness had drawn it. Asked one thing at a time inside `IFERR`, the calculator refused a width of 100.5 and a width of −5, and took a width of 0, an empty text, an x of 10.5 and an x of 330. The table right-aligned each cell at x minus the fleet's estimate of its width, which runs in steps of 0.5, and gave `TEXTOUT_P` the width 320 minus that x. `tools/prime_facts_v1.py` fact 11 makes the harness refuse such a width now, and with it the harness gives the probe's own answer, "T1 ok T2 ok T3 ERR T4 ok T5 ERR T6 ok"; the four other candidates' verify scripts give the same results with it (94, 84, 54 and 88 checks, 0 failed), and ''' + SWEEP + '''.
- **A message box wraps its words itself, and shows five lines** (§3, §14 rule 50; `tools/msgbox_fit_v1.py`, `tools/prime_facts_v1.py` fact 12). DescribeLab's third file refused a start with a sentence of 165 characters and four numbers, and the Virtual Calculator showed five lines of it, without its last word, "most." (`verify/round28/vc_third_file/fine_start_52.png`). The harness keeps a box's text as one line and `MsgBox.over_five` counted its line breaks; the verify script counted 38 characters a line; neither saw it. The 24 boxes of DescribeLab's second and third tours fixed the rule: a long text is set in the 14-pixel font (the third column of `verify/round11/glyph_widths_vc.json`), its words wrapped at a space at 223 to 228 pixels (223 shown whole, 229 broken), and `tools/msgbox_fit_v1.py` gives the calculator's count of lines for all 24. Fact 12 makes `MsgBox.over_five` count those lines, and DescribeLab's verify script checks every box it sees and every MSGBOX of the source with its numbers at their widest (a value of 12 digits with a power of ten, 147 pixels), which the third file failed three times: the IQR (six lines with values near a hundred million) and the start refusals now take two boxes, as the range did, and Sheppard's box a shorter last sentence.
- **Classes with a unit need no margin** (§11). For data in steps of a unit every boundary lies half a unit from the values, so a value is never on one, and a count below a boundary, the number of classes and the first start can all be worked so that no last digit decides them (the first start as FLOOR((min + u/2)/w) × w, so that 0.3/0.1 cannot floor to 2). DescribeLab's first draft took each boundary a billionth of a width lower, as finer data need, and that put a value in the wrong class once the width reached 500,000,000 units; data of a billion units or more now get boundaries only, because a half unit there would need more than 12 digits.
- **A mean from marks far from 0 loses its digits** (§11): for data near 1E30 the mean of the marks came out 1E14 in 16 digits where it is 0, and one class gave s² = 1.19E-38 where it is 0. The mean is now the first mark plus the mean of the marks' distances from it, and s² is worked from those distances, so that one class gives exactly 0.
- **Rows 12 pixels apart in font 1** (§6): DescribeLab's table had twelve rows 11 pixels apart, which `text_overlap_v1` calls tight (font 1's ink is 10 pixels, and the fleet keeps 2 between rows); it shows ten rows of 12 now.
- **Words that wrap, and words that must not** (§6): a work page that names a class of 12-digit limits, or a large n, ran past its 296 pixels. DescribeLab's `dscPara` wraps a paragraph at the page's width, measured by the fleet's estimate, and a "~" between two words keeps them on one line and is drawn as a space (n × 25/100 = 108; a class such as −51 to −42). A note under a page has a shorter form for when the full one does not fit (`dscFit`), a message box of 189 characters became two boxes, and an axis label is as wide as it is, kept on the screen and left out when it would touch the one before.
- **A value a student may type back shows every digit** (§13): DescribeLab's class limits for data near a hundred million read "1.000E8-1.000E8" at four significant digits; they show up to 12 now (`dscV`), so that a start typed from a sentence ("its lower limit is then from 15 to 17") is the one the sentence meant.
- **A width has a top** (§13): the monkey typed a width of 1E300, whose square the harness could not form; a width is now at most ten times the range of the data, where one class can already hold every value, and the form says so.
- **Rule 48, a check that can fail** (§14): a check of a page's arithmetic read from the page itself is run once more on a copy whose result has one digit changed, and must report it (DescribeLab's B12a).
- **Rule 49, a string's edge looked up first** (§14): DescribeLab's first paragraph routine took `LEFT(s, 0)` for "" at a double space and drew the rest of the paragraph on one line; §3 has said since round 2 that `LEFT(s, 0)` is the whole string, and the harness models it, so a painted page showed it at once.

**What changed in v7zzf** (29 Nov 2026, before dawn;''', 'the block at the top')

rep('- **`ROUND` rounds halves away from zero**, and a negative value that rounds to zero prints without a sign:',
    '- **`TEXTOUT_P`\'s width argument must be a whole number of 0 or more** (v7zzg; Virtual Calculator, `diagnostics/TextOutProbe_beta1.txt`, each call inside `IFERR`): a width of 100.5 and a width of −5 are "Invalid input"; a width of 0, an empty text, an x of 10.5 and an x of 330 are not. A width worked out from a measured text (x minus a width in steps of 0.5) must go through `IP` or `CEILING` first. `tools/prime_facts_v1.py` fact 11.\n'
    '- **`ROUND` rounds halves away from zero**, and a negative value that rounds to zero prints without a sign:', 'section 3')

rep('- **Room for what follows a number** (v7zzf).',
    '- **Rows 12 pixels apart in font 1** (v7zzg). Font 1\'s ink is 10 pixels tall and the fleet keeps 2 pixels between rows (`text_overlap_v1`\'s clearance): a table whose rows stand 11 apart is "tight". DescribeLab shows ten rows of 12.\n'
    '- **Wrap the words, keep an expression whole** (v7zzg; DescribeLab\'s `dscPara`). A paragraph is wrapped at its width by the fleet\'s estimate, word by word, two spaces after a sentence kept; a "~" between two words keeps them on one line and is drawn as a space, so that "n × 25/100 = 108" or a class "−51 to −42" never breaks. Lines that hold numbers of any size (a work page of 12-digit limits) wrap so, and a note under a page has a shorter form for when the full one does not fit.\n'
    '- **An axis label as wide as it is** (v7zzg). A boundary label of 15 characters was cut at a width argument of 60; it takes its own width now, kept on the screen at either end, and a label that would then touch the one before it is left out.\n'
    '- **Leave columns out in turn** (v7zzg). DescribeLab\'s table leaves out the boundaries, then the marks, Cum f, Cum % and %, until it fits, so that a class\'s name and f always stay; a table of nine-digit counts ran past the screen when only three could go.\n'
    '- **Room for what follows a number** (v7zzf).', 'section 6')

rep('## 11 · Numerical methods\n\n',
    '## 11 · Numerical methods\n\n'
    '- **Classes with a unit need no margin** (v7zzg; DescribeLab). For data in steps of a unit u, a class\'s boundaries lie half a unit outside its limits, so no value lies on one: count the values below each boundary as it is, and work k = FLOOR((max − B0)/w) + 1 and the first start FLOOR((min + u/2)/w) × w, quotients that are never whole, so that no last digit decides them. A margin of a billionth of a width, which finer data need, put a value in the wrong class once the width reached 5E8 units. Data of a billion units or more get boundaries only: a boundary half a unit off needs more than 12 digits there.\n'
    '- **A mean from marks far from 0** (v7zzg). Σ f m / n for marks near 1E30 loses everything to cancellation; take the first mark plus the mean of the marks\' distances from it, and s² from those distances, so that one class gives exactly 0.\n'
    '- **Classes and statistics against exact arithmetic** (v7zzg; DescribeLab\'s verify script, A1). Python\'s fractions give every class of every value, every count and every statistic exactly, for every width and start the keys reach (4,156 states of 18 data sets), and each number on the screen is checked as the exact value rounded to its own decimals.\n', 'section 11')

rep('**A lab starts afresh when it opens** (v7zzf; SampleLab).',
    '**A value a student may type back shows every digit** (v7zzg; DescribeLab\'s `dscV`): up to 12 significant digits, the zeros at the end taken off, with commas, from 0.000001 to 10^12, and a power of ten after up to 12 digits outside that. A sentence that gives the range of starts a form will take must give numbers that type back to themselves.\n\n'
    '**A width has a top** (v7zzg): at most ten times the range of the data, where one class can already hold every value; the form refuses a wider one with a sentence that says so, and + stops there.\n\n'
    '**A message box of numbers is split, not cut** (v7zzg): five lines of 38 characters hold about 170 characters of words, and two 12-digit numbers can take a third of that; DescribeLab\'s range gives the table\'s span in one box and the raw values\' in the next.\n\n'
    '**A lab starts afresh when it opens** (v7zzf; SampleLab).', 'section 13')

rep('reads the texts on the captured page.\n\n## 15 · Current fleet',
    'reads the texts on the captured page.\n'
    '48. **A check that can fail** (v7zzg). A check that reads a page\'s arithmetic from the page itself is run once more on a copy of the page with one digit of its result changed, and must report it (DescribeLab\'s B12a), so that a check that parses nothing cannot pass in silence.\n'
    '49. **Look up a string command\'s edge before writing a string routine** (v7zzg). DescribeLab\'s first paragraph routine took `LEFT(s, 0)` for the empty string; §3 has said since round 2 that it is the whole string, and the harness models it, so the first painted work page showed a line run off the screen. A routine that cuts a string guards a count of 0.\n'
    '50. **Measure a dialog\'s text as the calculator sets it** (v7zzg). A message box wraps its own words and shows five lines; the fleet counted its lines by its line breaks (`MsgBox.over_five`) or at 38 characters, and a sentence of six lines passed until a tour showed five (DescribeLab\'s refusal of a start). Set a box\'s words with `tools/msgbox_fit_v1.py`, which the calculator\'s own boxes fixed, and check each MSGBOX of a program with its numbers at their widest, not only the boxes a run happened to show.\n\n## 15 · Current fleet', 'section 14, rules 48 to 50')

rep('(v7zzc, round 24, 28 Nov 2026; v7zzd, round 25; v7zze, round 26, 29 Nov 2026; v7zzf, round 27)',
    '(v7zzc, round 24, 28 Nov 2026; v7zzd, round 25; v7zze, round 26, 29 Nov 2026; v7zzf, round 27; v7zzg, round 28)', 'section 15, the candidates\' dates')
rep('PC harness (88 checks, every sampler against a replica and every chance against exact theory, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. DescribeLab is to follow them there.',
    'PC harness (88 checks, every sampler against a replica and every chance against exact theory, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. '
    '**DescribeLab beta ver01**: grouped data: a frequency table made from raw values (the Rossi data, or a list of the student\'s) or typed as marks and counts, its histogram and frequency polygon, its ogive with the raw values\' steps under it, '
    'and the statistics worked out from the table beside the raw values\', each with its work; Sturges\' rule, and + and − and the arrows for the width and the start. PC harness (every class, count and statistic against exact arithmetic, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. '
    'The five candidates wait for the round that takes them into `programs/`.', 'section 15, DescribeLab')

rep('A program\'s file grows with the lists it keeps: the Program Catalog showed SampleLab at 234 KB before the tour and 316 KB after 1,000 re-runs and six ways\' means.',
    'A program\'s file grows with the lists it keeps: the Program Catalog showed SampleLab at 234 KB before the tour and 316 KB after 1,000 re-runs and six ways\' means.\n\n' + VC_PARA, 'section 16')

rep('- **`MSGBOX` shows 5 lines.** A 6th line was lost (PyProbe beta 1, 1 Oct 2026); ten lines showed lines 1\u20135 (GfxProbe T13, emulator, 17 Oct 2026). Keep message boxes to 5 lines; put longer output on a screen of your own.',
    '- **`MSGBOX` shows 5 lines.** A 6th line was lost (PyProbe beta 1, 1 Oct 2026); ten lines showed lines 1\u20135 (GfxProbe T13, emulator, 17 Oct 2026). Keep message boxes to 5 lines; put longer output on a screen of your own. '
    '**The lines are the box\'s own** (v7zzg): it wraps its words at a space, at 223 to 228 pixels of its 14-pixel font, so a sentence with no line break can need six, and the sixth is lost without a mark (DescribeLab\'s third file lost "most." so). '
    'Count a box\'s lines with `tools/msgbox_fit_v1.py` (fact 12 of `tools/prime_facts_v1.py` makes `MsgBox.over_five` do it), never by line breaks or by characters, and check each MSGBOX with its numbers at their widest; a sentence that holds several numbers of 12 digits goes in two boxes.', 'section 3, MSGBOX')

if 'SWEEP_RESULT' in s or 'VC_PARAGRAPH' in s:
    sys.exit('BUILD STOPPED: the sweep\'s result or the tour\'s paragraph is not set yet')
io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='\n').write(s)
if os.path.exists(os.path.join(ROOT, OLD)):
    os.remove(os.path.join(ROOT, OLD))
print('wrote', NEW, len(s.split('\n')), 'lines; removed', OLD)
