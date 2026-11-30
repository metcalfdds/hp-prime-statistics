#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r33.py -- round 33 (30 Nov 2026): the front documents for the candidate ProfileLab beta ver01 and Lessons
Learned v7zzl, by exact replacements (each old text must stand the number of times given, or the run stops).  The
numbers come from the round's own records: the verify script's saved output, the monkey test's, the tour's captures and
vc_numbers.py's output.

Changes README.md, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md, docs/test-status.md and
candidates/README.md.  Run from the repository's root, after the checks and after make_ll_v7zzl.py:
    python3 verify/round33/make_docs_r33.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round33/'


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def edit(path, pairs):
    s = rd(path)
    for item in pairs:
        a, b = item[0], item[1]
        want = item[2] if len(item) > 2 else 1
        c = s.count(a)
        if c != want:
            sys.exit('STOPPED: %s: %d matches (wanted %d): %r' % (path, c, want, a[:90]))
        s = s.replace(a, b)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
    print('%s: %d replacements' % (path, len(pairs)))


# ---- the numbers, from the records
assert os.path.exists('docs/lessons-learned_v7zzl.md') and not os.path.exists('docs/lessons-learned_v7zzk.md'), 'run make_ll_v7zzl.py first'
v = rd('verify/verify_ProfileLab_beta_ver01_output.txt').strip().split('\n')[-1]
m = re.match(r'(\d+) checks, 0 failed', v)
assert m, v
NCHK = int(m.group(1))
mk = rd('verify/monkey_ProfileLab_beta_ver01_output.txt')
m = re.search(r'(\d+) runs, 120 events each, (\d+) s\s+OK\s+(\d+)', mk)
assert m and m.group(1) == m.group(3), mk
NMON, TMON = int(m.group(1)), int(m.group(2))
NCAP = len([f for f in os.listdir(R + 'vc') if f.endswith('.png')])
vn = rd(R + 'vc_numbers_output.txt').strip().split('\n')[-1]
m2 = re.match(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, (\d+) to read by eye', vn)
assert m2, vn
NREAD, NTXT, NTES, NEYE = (int(x) for x in m2.groups())
lb = rd(R + 'monkey_labels_ProfileLab_output.txt')
m3 = re.search(r"(\d+) runs of 150 random events.*\{'OK': (\d+)\}\s+(\d+) different screens, (\d+) different texts", lb)
assert m3 and m3.group(1) == m3.group(2) and 'RESULT: PASS' in lb, lb
NLAB, NSCR, NTX2 = int(m3.group(1)), int(m3.group(3)), int(m3.group(4))


def n(x):
    return '{:,}'.format(x)


PROFILELAB_README = (
    '**ProfileLab** (beta ver01, 30 November 2026): how rare a DNA profile is, and the second program for the second volume. A DNA '
    'profile reads two alleles at each of several places in the DNA, called loci, and how common each pair of alleles is, multiplied '
    'across the loci, says how rare the whole profile is: the product rule. ProfileLab draws each locus as a bar on a scale of powers of '
    'ten, so that the bars climb like stairs to the whole profile\'s "1 in N", with the allele counts of NIST\'s 1,036 people of four U.S. '
    'groups at the 20 loci of the FBI\'s national database. A finger drags θ (theta), which allows for people who share ancestors, and '
    'the bars and the numbers follow it. ProfileLab also works out the paternity index for a child, its mother, and an alleged father, '
    'with the chance that he is the father for several chances before the evidence, and it shows how many matches by coincidence a '
    'search of a database of N people can expect. It has David Lucy\'s bloodstain and paternity case (2005) and searches from Aitken and '
    'Taroni (2004) and the *Handbook of Forensic Statistics* (2020), each worked again with every digit, and its help says where the '
    'printed numbers differ and why. Its numbers are written with no more digits than the calculator\'s 12 keep, a rule that its own '
    'tour on the Virtual Calculator taught. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** '
    '([round 33](verify/round33/README.md)).')

edit('README.md', [
    ('lessons-learned_v7zzk.md', 'lessons-learned_v7zzl.md', 3),
    ('### A candidate for the second volume (29 November 2026)', '### Candidates for the second volume (29 and 30 November 2026)'),
    ('Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** ([round 32](verify/round32/README.md)).',
     'Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** ([round 32](verify/round32/README.md)).\n\n'
     + PROFILELAB_README),
])

edit('CLAUDE.md', [
    ('since round 32 (29 Nov 2026, night) it holds LRLab, the first program for the second volume of the Statisticles books, on '
     'forensic statistics. Read `START_HERE.md`, then `docs/lessons-learned_v7zzk.md` (or the newest letter)',
     'since round 32 (29 Nov 2026, night) it holds LRLab, the first program for the second volume of the Statisticles books, on '
     'forensic statistics, and since round 33 (30 Nov 2026) ProfileLab, the second. Read `START_HERE.md`, then '
     '`docs/lessons-learned_v7zzl.md` (or the newest letter)'),
    ('round 32\'s (29 Nov 2026, night: the candidate LRLab, the first program for the second volume, with its Virtual Calculator '
     'tour, Lessons Learned v7zzk) is the newest, round 31\'s',
     'round 33\'s (30 Nov 2026, just after midnight: the candidate ProfileLab, the second program for the second volume, with its '
     'Virtual Calculator tour and a model of the calculator\'s 12 digits, Lessons Learned v7zzl) is the newest, round 32\'s (29 Nov '
     '2026, night: the candidate LRLab, the first program for the second volume, with its Virtual Calculator tour, Lessons Learned '
     'v7zzk) the one before it, round 31\'s'),
    ('`verify/round32/vc_numbers.py`;', '`verify/round32/vc_numbers.py`, `verify/round33/vc_numbers.py`;'),
    ('- Take a standard deviation from the deviations x − x̄ in a second pass, never from Σx² − n x̄², which loses its digits when the '
     'mean is large next to s (the Prime keeps 12); a simulated sample adds up the z behind each value (Lessons Learned v7zi §11).\n',
     '- Take a standard deviation from the deviations x − x̄ in a second pass, never from Σx² − n x̄², which loses its digits when the '
     'mean is large next to s (the Prime keeps 12); a simulated sample adds up the z behind each value (Lessons Learned v7zi §11).\n'
     '- **A number written out in full has no more digits than the Prime\'s 12 keep** (30 Nov 2026, round 33; Lessons Learned v7zzl '
     '§11, rules 56 and 57). A result worked out over many steps keeps about 10 of the 12 digits: 20 loci\'s chances multiplied keep at '
     'least 10, and their logarithms added up, then 10 to that power, as few as 9. ProfileLab\'s third file wrote 1 / (N p) = '
     '9,405,207,084 on the Virtual Calculator, where the exact number is 9,405,207,088 and the harness, which counts in 16 digits, '
     'wrote it right. So write a number from the number itself, not from 10 to the power of its logarithm, and in full only below the '
     'size at which a model of the calculator\'s arithmetic (Python\'s decimal module at 12 digits, each step in the program\'s order: '
     '`verify/round33/digits12_sweep.py`, ProfileLab\'s A16) finds a last digit that is not the exact one\'s, with a margin; ProfileLab '
     'writes a "1 in N" in full below 1,000,000 and with three significant digits and a power of ten from there (`pfIn`), and an X '
     'that the student typed, which is exact, in full up to 9,999,999,999. LRLab beta ver01 writes an LR in full up to 9,999,999,999 '
     'and has the same fault (`verify/round33/digits12_lrlab.py`).\n'),
])

edit('START_HERE.md', [('lessons-learned_v7zzk.md', 'lessons-learned_v7zzl.md', 2)])
edit('docs/README.md', [('lessons-learned_v7zzk.md', 'lessons-learned_v7zzl.md')])

edit('verify/README.md', [
    ('the Virtual Calculator\'s tours of the first file, the second file and the final file, `vc_numbers.py` and `vc_look.py`.',
     'the Virtual Calculator\'s tours of the first file, the second file and the final file, `vc_numbers.py` and `vc_look.py`.\n\n'
     '**ProfileLab beta ver01, a second candidate for the second volume** (30 November 2026, round 33; '
     '`candidates/ProfileLab_beta_ver01.txt`; `verify/round33/`, whose README is the round\'s account): '
     '`verify_ProfileLab_beta_ver01.py` and its saved output, %d checks, 0 failures (S static, with the checked file in its zip, the '
     'table of allele counts against `round33/make_pf_table.py`\'s record, and Lucy\'s and the Handbook\'s printed numbers beside the '
     'exact ones; A every genotype, profile, paternity index, chance, search and text against exact fractions, sympy and mpmath, and '
     'A16, a model of the calculator\'s 12 digits; B every key, page, tap, drag, form, menu, Cancel and refusal; D the layout, and every '
     'message box set as the calculator sets it); the monkey test, %s runs, %s OK (`monkey_ProfileLab_beta_ver01_output.txt`); and in '
     '`round33/`, its labels under random use (%d runs, PASS), the models of the calculator\'s 12 digits (`digits12_sweep.py`, '
     '`digits12_relerr.py`, and `digits12_lrlab.py` for LRLab), the Virtual Calculator\'s tours of the second, the third and the final '
     'file, `vc_numbers.py` and `vc_look.py`.' % (NCHK, n(NMON), n(NMON), NLAB)),
])

edit('docs/test-status.md', [
    ('**Test status, 29 November 2026.**', '**Test status, 30 November 2026.**'),
    ('- **29 November 2026, night: round 32. A candidate for the second volume, LRLab beta ver01,',
     '- **30 November 2026, just after midnight: round 33. A second candidate for the second volume, ProfileLab beta ver01, and '
     'Lessons Learned v7zzl (`verify/round33/README.md`).** ProfileLab shows how rare a DNA profile is: each locus a bar on a scale of '
     'powers of ten, by the product rule and with θ, which a finger drags, from NIST\'s allele counts for 1,036 people at the 20 CODIS '
     'core loci; the paternity index for a child, its mother, and an alleged father; and the matches by coincidence to expect in a '
     'search of a database; with Lucy\'s, Aitken and Taroni\'s, and the Handbook\'s examples, each worked again with every digit. Its '
     'verify script: %d checks, 0 failed; the monkey test: %s runs, %s OK; its labels under random use: %d runs, PASS (%s screens, '
     '%s texts). On the Virtual Calculator four files were Checked; the third file\'s tour showed 1 / (N p) = 9,405,207,084 where the '
     'exact number is 9,405,207,088, because numbers worked out from logarithms added up keep as few as 9 of the 12 digits, so the '
     'final file multiplies the chances and writes a number in full only below 1,000,000; the final file was toured whole, %d '
     'captures, every number of %d of them beside the harness\'s (%s texts: %s found by tesseract, %d read by eye). LRLab beta ver01 '
     'has the same fault, in a model of the calculator\'s 12 digits; its next version takes the same rule. **Not yet run on a G1 or a '
     'G2.**\n'
     '- **29 November 2026, night: round 32. A candidate for the second volume, LRLab beta ver01,'
     % (NCHK, n(NMON), n(NMON), NLAB, n(NSCR), n(NTX2), NCAP, NREAD, n(NTXT), n(NTES), NEYE)),
])

edit('candidates/README.md', [
    ('**Since round 32 (29 November 2026, night) the folder holds LRLab**, the first program for the second volume of the Statisticles '
     'books, which is to be about forensic statistics (Roger: "this is beyond awesome--let\'s get started!!!!!").',
     '**Since round 32 (29 November 2026, night) the folder holds LRLab**, the first program for the second volume of the Statisticles '
     'books, which is to be about forensic statistics (Roger: "this is beyond awesome--let\'s get started!!!!!"), **and since round 33 '
     '(30 November 2026) ProfileLab**, the second (Roger: "Well work on something").'),
    ('| [the change note](../docs/changes/LRLab_beta_ver01_CHANGES.md), `verify/verify_LRLab_beta_ver01.py`, `verify/round32/` |\n',
     '| [the change note](../docs/changes/LRLab_beta_ver01_CHANGES.md), `verify/verify_LRLab_beta_ver01.py`, `verify/round32/` |\n'
     '| `ProfileLab_beta_ver01.txt` | How rare a DNA profile is, for the second volume: each locus a bar on a scale of powers of ten, '
     'by the product rule and with θ, which a finger drags, from NIST\'s allele counts for 1,036 people of four U.S. groups at the 20 '
     'CODIS core loci and Lucy\'s Turkish frequencies; the paternity index for a child, its mother, and an alleged father, with the '
     'chance that he is the father; a search of a database, with the matches by coincidence to expect; seven examples and `PF_VALS` in '
     'Home. Numbers written with no more digits than the calculator\'s 12 keep. Written new. | '
     '[the change note](../docs/changes/ProfileLab_beta_ver01_CHANGES.md), `verify/verify_ProfileLab_beta_ver01.py`, '
     '`verify/round33/` |\n'),
])
print('numbers: %d checks; monkey %d in %d s; labels %d (%d screens, %d texts); %d captures; %d read, %d texts, %d by tesseract, %d by eye'
      % (NCHK, NMON, TMON, NLAB, NSCR, NTX2, NCAP, NREAD, NTXT, NTES, NEYE))
