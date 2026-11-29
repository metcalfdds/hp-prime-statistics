#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r28.py -- round 28 (29 Nov 2026): the front README, CLAUDE.md, START_HERE.md, docs/README.md,
verify/README.md, docs/test-status.md and candidates/README.md for the fifth candidate, DescribeLab beta ver01, and for
Lessons Learned v7zzg, by exact replacements (each old text must stand exactly once, or the build stops).  It reads
each file as round 27 left it (the commit R28_BASE: by default ac460cc, main once Roger had merged pull requests #45
and #46 on 29 Nov 2026, whose files are round 27's commit 6a08e9e's, to the byte), so it can be run again.

Run from the repository's root:   python3 verify/round28/make_docs_r28.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R28_BASE', 'ac460cc')
FILES = {}
NCHECKS = '53'               # the verify script's count of checks, set once it had run on the final file
TEST_LINE = ("- **29 November 2026, morning: round 28. The fifth candidate, DescribeLab beta ver01, two device facts and Lessons Learned v7zzg (`verify/round28/README.md`).** "
             "DescribeLab makes a frequency table from raw values (the Rossi men's ages at release, prior convictions or weeks to re-arrest, or a list of the student's) or takes one typed as class marks and counts, "
             "draws its histogram, frequency polygon and ogive, and works the mean, s, the median, the quartiles and the mode out from the table beside the raw values', each with its work. "
             "It stands in `candidates/` beside the four others, with its checked file in a zip, and nothing that a student gets has changed (`tools/current_check_v1.py` 0 failed). "
             "**PC harness:** `verify_DescribeLab_beta_ver01.py`, 53 checks, 0 failed, every class, count and statistic against exact arithmetic over 4,156 states of 18 data sets; "
             "the monkey test, 1,000 runs, 1,000 OK; the labels under random use, 300 runs, PASS; the gate PASS. "
             "**`tools/prime_facts_v1.py`**: fact 11, `TEXTOUT_P`'s width argument must be a whole number of 0 or more (DescribeLab's first file stopped on it with \"Invalid input\" on a page the harness drew; "
             "every program a student can have and the five candidates were then driven by the monkey with it, and no run stopped on it); fact 12, a message box wraps its own words and shows five lines "
             "(the third file's refusal of a start needed six, and the box lost its last words; the new `tools/msgbox_fit_v1.py` gives the calculator's count of lines for all 44 boxes the tours captured). "
             "**Virtual Calculator 2.4.2** (the cloud workspace, 06:29 to 07:26, four files): `diagnostics/TextOutProbe_beta1.txt`; Check, \"No errors in the program\", for each; "
             "the second, third and final files toured whole; the final file's screens are the third's but for the boxes it changed, and every number on them is the harness's for the same keys "
             "(`vc_numbers.py`, 2,039 numbers). **Not on a G1 or a G2.**")


def load(path):
    if path not in FILES:
        FILES[path] = subprocess.run(['git', 'show', BASE + ':' + path], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
        assert FILES[path], path
    return FILES[path]


def rep(path, a, b, n=1):
    s = load(path)
    c = s.count(a)
    if c != n: sys.exit('BUILD STOPPED: %s: %r: %d matches (wanted %d)' % (path, a[:60], c, n))
    FILES[path] = s.replace(a, b)


LL_OLD, LL_NEW = 'lessons-learned_v7zzf.md', 'lessons-learned_v7zzg.md'

# ---- the front README
rep('README.md', 'docs/' + LL_OLD, 'docs/' + LL_NEW, 3)
rep('README.md', "Every sampler was checked value for value against an exact replica, and every chance against its exact answer. "
    "[Notes](docs/changes/SampleLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n",
    "Every sampler was checked value for value against an exact replica, and every chance against its exact answer. "
    "[Notes](docs/changes/SampleLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n\n"
    "**DescribeLab** (beta ver01, 29 November 2026): grouped data. A textbook often gives data only as a table of classes and counts, and DescribeLab makes such a table from raw values "
    "(the Rossi men's ages at release, their prior convictions or their weeks to re-arrest, or any list of the student's) or takes one typed as class marks and counts: "
    "each class's limits, boundaries and mark, its count, and the relative and cumulative counts, with Sturges' rule for the first classes. "
    "It draws the histogram with its frequency polygon, and the ogive with the raw values' own cumulative percent in gray steps under it, from which a percentile is read by a finger dragged up the plot. "
    "It works the mean, s, the median, the quartiles and the mode out from the table alone, shows each one worked out number by number, and sets the same statistics from the raw values beside them, "
    "with Sheppard's correction for s, so that a student sees what grouping costs; + and − change the width of the classes and the arrows move their start, so that the same data give different pictures. "
    "Every class, count and statistic was checked against exact arithmetic. "
    "[Notes](docs/changes/DescribeLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n")

# ---- CLAUDE.md
rep('CLAUDE.md', 'Read `START_HERE.md`, then `docs/lessons-learned_v7zzf.md` (or the newest letter)', 'Read `START_HERE.md`, then `docs/lessons-learned_v7zzg.md` (or the newest letter)')
rep('CLAUDE.md', 'OCLab, BayesLab, RegressLab and SampleLab so far)', 'OCLab, BayesLab, RegressLab, SampleLab and DescribeLab, all five)')
rep('CLAUDE.md', "round 27's (29 Nov 2026, before dawn) the fourth's, SampleLab: each has its Virtual Calculator tour",
    "round 27's (29 Nov 2026, before dawn) the fourth's, SampleLab, and round 28's (29 Nov 2026, morning) the fifth's, DescribeLab: each has its Virtual Calculator tour")
rep('CLAUDE.md', "`verify/round27/vc_numbers.py`; where a candidate draws at random",
    "`verify/round27/vc_numbers.py`, `verify/round28/vc_numbers.py`; where a candidate draws at random")
rep('CLAUDE.md', 'Nothing is reported as device-tested unless it ran on the Virtual Calculator, a G1 or a G2; the harness is a PC model.',
    'Nothing is reported as device-tested unless it ran on the Virtual Calculator, a G1 or a G2; the harness is a PC model '
    '(round 28: DescribeLab\'s first file stopped on the calculator with "Invalid input" on a page the harness drew, because `TEXTOUT_P` takes only a whole number of 0 or more as its width, `tools/prime_facts_v1.py` fact 11; '
    'and its third file refused a start in a sentence of six lines, of which the box showed five, where the harness keeps a box\'s text as one line, fact 12).')
rep('CLAUDE.md', '- **Text overlap** (since 28 Oct 2026): `python3 tools/text_overlap_v1.py --run verify/verify_<Name>.py` or `--walk programs/<Name>.txt`; no firm overlaps, straddles or overruns on any page.\n',
    '- **Text overlap** (since 28 Oct 2026): `python3 tools/text_overlap_v1.py --run verify/verify_<Name>.py` or `--walk programs/<Name>.txt`; no firm overlaps, straddles or overruns on any page.\n'
    '- **Message boxes** (since 29 Nov 2026, round 28): a MSGBOX wraps its own words, at 223 pixels of its 14-pixel font, and shows five lines; a sixth is lost without a mark (DescribeLab\'s third file lost "most." so). '
    '`tools/msgbox_fit_v1.py` sets a box\'s words as the calculator does (it gives the count of lines of every box of DescribeLab\'s tours), fact 12 of `tools/prime_facts_v1.py` makes `MsgBox.over_five` count those lines, '
    'and a new program\'s verify script checks every MSGBOX of its source with its numbers at their widest (`verify/verify_DescribeLab_beta_ver01.py`, D11).\n')

# ---- START_HERE.md and docs/README.md
rep('START_HERE.md', 'docs/' + LL_OLD, 'docs/' + LL_NEW, 2)
rep('docs/README.md', '`' + LL_OLD + '`', '`' + LL_NEW + '`')

# ---- verify/README.md
rep('verify/README.md', "the numbers on the screens checked against each screen's own picture and against the exact answers (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzf and the front documents.\n",
    "the numbers on the screens checked against each screen's own picture and against the exact answers (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzf and the front documents.\n\n"
    "**DescribeLab beta ver01, the fifth candidate** (29 November 2026, round 28; `candidates/DescribeLab_beta_ver01.txt`): `verify_DescribeLab_beta_ver01.py` and its saved output, " + NCHECKS + " checks, 0 failures "
    "(static, with the checked file in its zip; every class, count and statistic against exact arithmetic in Python's fractions over 4,156 states of 18 data sets, the width ladder and the 40-class cap against brute force over every start, typed tables, the ogive's readout; "
    "every key, soft key, page, tap, drag, work page and its arithmetic from the page itself, form, menu, Cancel and refusal; the layout at measured glyph widths). "
    "`monkey_DescribeLab_beta_ver01_output.txt`: 1,000 runs, 1,000 OK. **`round28/`** holds the program's four template parts and its build (`make_describelab.py`, which writes the Rossi data from the fleet's `rossi.csv`), "
    "the probe of `TEXTOUT_P`'s width (`../diagnostics/TextOutProbe_beta1.txt`, `textoutprobe_vc.png`; `tools/prime_facts_v1.py` fact 11) and the sweep of every program with it (`fact11_sweep.py`), "
    "the diagnostic that fills the lists for the tour (`../diagnostics/DscSeed_beta1.txt`), the Virtual Calculator's tours (`vc_DescribeLab.py`, `vc/`, `vc_record.txt`; `vc_first_file/`, where the first file stopped with \"Invalid input\"; `vc_second_file/`; `vc_third_file/`, whose refusal of a start needed six lines in a box that shows five; `vc_same_screens.py`), "
    "the boxes' lines against the model of `tools/msgbox_fit_v1.py` (`vc_boxes.py`), "
    "the numbers on the screens beside the harness's for the same keys (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzg and the front documents.\n")

# ---- docs/test-status.md
rep('docs/test-status.md', '**Test status, 29 November 2026.**\n\n', '**Test status, 29 November 2026.**\n\n' + TEST_LINE + '\n', 1)

# ---- candidates/README.md
rep('candidates/README.md', '\nStill to come: DescribeLab.\n',
    '| `DescribeLab_beta_ver01.txt` | Grouped data: a frequency table made from raw values (the Rossi data, or a list of the student\'s) or typed as marks and counts, with limits, boundaries, marks and cumulative counts, Sturges\' rule, '
    'and + and − and the arrows for the width and the start; the histogram and frequency polygon; the ogive over the raw values\' steps, read by a finger; the mean, s, the median, the quartiles and the mode from the table, '
    'each worked out, beside the raw values\', with Sheppard\'s correction. Written new, after Urroz\'s HISTO and GRSTA for the HP 48G. '
    '| [the change note](../docs/changes/DescribeLab_beta_ver01_CHANGES.md), `verify/verify_DescribeLab_beta_ver01.py`, `verify/round28/` |\n'
    '\nAll five are written. One round takes them into `programs/`, with the pack, the Loader, their tests and the counts, when Roger has run them on a calculator and says so.\n')

for path, s in FILES.items():
    if 'NCHECKS' in s or 'TEST_LINE' in s:
        sys.exit('BUILD STOPPED: the count of checks or the test-status line is not set yet (%s)' % path)
for path, s in FILES.items():
    io.open(os.path.join(ROOT, path), 'w', encoding='utf-8', newline='\n').write(s)
    print('wrote', path)
