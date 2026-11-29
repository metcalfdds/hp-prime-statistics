#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r26.py -- round 26 (29 Nov 2026): the front README, CLAUDE.md, START_HERE.md, docs/README.md,
verify/README.md, docs/test-status.md and candidates/README.md for the third candidate, RegressLab beta ver01, for
tools/case_scan_v2.py and for Lessons Learned v7zze, by exact replacements (each old text must stand exactly once, or
the build stops).  It reads each file as main has it, so it can be run again.

Run from the repository's root:   python3 verify/round26/make_docs_r26.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
FILES = {}


def load(path):
    if path not in FILES:
        FILES[path] = subprocess.run(['git', 'show', 'origin/main:' + path], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
        assert FILES[path], path
    return FILES[path]


def rep(path, a, b, n=1):
    s = load(path)
    c = s.count(a)
    if c != n: sys.exit('BUILD STOPPED: %s: %r: %d matches (wanted %d)' % (path, a[:60], c, n))
    FILES[path] = s.replace(a, b)


LL_OLD, LL_NEW = 'lessons-learned_v7zzd.md', 'lessons-learned_v7zze.md'

# ---- the front README
rep('README.md', 'docs/' + LL_OLD, 'docs/' + LL_NEW, 3)
rep('README.md', '[Notes](docs/changes/BayesLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n',
    '[Notes](docs/changes/BayesLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n\n'
    '**RegressLab** (beta ver01, 29 November 2026): multiple and polynomial regression. A curve of degree 1 to 5 goes through the points, or a plane through up to five predictors at once, '
    'from the student\'s own lists or from three examples, and every coefficient gets its standard error, its interval and its t-test, with the chance below each statistic beside the chance above it. '
    'The + and − keys add or take away a degree, and the Model page shows which terms earn their place: for a curve, the F-test for adding each degree; for several predictors, each one in or out at a tap, '
    'so that a student can watch one coefficient\'s test change when another predictor comes in. A red marker gives the fitted value with the band for the mean and the wider band for one new y, and View '
    'shows the residuals, where a tap on a point gives its leverage and Cook\'s distance. The examples are Galileo\'s ramp (Drake 1978), Brownlee\'s stack loss (1965) and violent crime in the 50 states '
    'and the District of Columbia (2009). Every number was checked against an exact answer in rational arithmetic. '
    '[Notes](docs/changes/RegressLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n')

# ---- CLAUDE.md
rep('CLAUDE.md', 'Read `START_HERE.md`, then `docs/lessons-learned_v7zzd.md` (or the newest letter)', 'Read `START_HERE.md`, then `docs/lessons-learned_v7zze.md` (or the newest letter)')
rep('CLAUDE.md', 'OCLab and BayesLab so far)', 'OCLab, BayesLab and RegressLab so far)')
rep('CLAUDE.md', "and on a new program `python3 tools/case_scan_v1.py FILE`: the gate does not run it, and it is the tool that reports a name spelled like another in a different case, a built-in or the program's own entry point (OCLab's first draft had a helper `ocLab`; 28 Nov 2026).",
    "and on a new program `python3 tools/case_scan_v2.py FILE`: the gate does not run it, and it is the tool that reports a name spelled like another in a different case, a built-in or the program's own entry point (OCLab's first draft had a helper `ocLab`; 28 Nov 2026), "
    "and, since v2, one spelling for a routine and a variable of the file and a local that hides one (RegressLab's first draft had a file-level `rgP` beside the routine `rgP(v)`, which the harness, the gate and v1 all passed; 29 Nov 2026).")
rep('CLAUDE.md', "round 24's (28 Nov 2026, night) is the first candidate's, OCLab, and round 25's (28 Nov 2026, late night) the second's, BayesLab: each has its Virtual Calculator tour, the numbers read from its screens, and the scripts that wrote that round's documents.",
    "round 24's (28 Nov 2026, night) is the first candidate's, OCLab, round 25's (28 Nov 2026, late night) the second's, BayesLab, and round 26's (29 Nov 2026) the third's, RegressLab: each has its Virtual Calculator tour, the numbers read from its screens, and the scripts that wrote that round's documents.")
rep('CLAUDE.md', "the calculator's values are read on the Virtual Calculator (`verify/round24/vc_numbers.py`, `verify/round25/vc_numbers.py`)",
    "the calculator's values are read on the Virtual Calculator (`verify/round24/vc_numbers.py`, `verify/round25/vc_numbers.py`, `verify/round26/vc_numbers.py`)")

# ---- START_HERE.md and docs/README.md
rep('START_HERE.md', 'docs/' + LL_OLD, 'docs/' + LL_NEW, 2)
rep('docs/README.md', '`' + LL_OLD + '`', '`' + LL_NEW + '`')

# ---- verify/README.md
rep('verify/README.md', "the numbers read from those screens beside SciPy's (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzd and the front documents.\n",
    "the numbers read from those screens beside SciPy's (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzd and the front documents.\n\n"
    "**RegressLab beta ver01, the third candidate** (29 November 2026, round 26; `candidates/RegressLab_beta_ver01.txt`): `verify_RegressLab_beta_ver01.py` and its saved output, 54 checks, 0 failures "
    "(static; the arithmetic against an exact answer, the normal equations in rational arithmetic, for Galileo's five curves, the 22 models of the examples and 240 random problems, with statsmodels as a second reference "
    "where it is well conditioned, and a 12-digit model of the program's own arithmetic, `round26/decimal12_model.py`; every key, soft key, page, form, menu, Cancel and refusal; the layout at measured glyph widths). "
    "`monkey_RegressLab_beta_ver01_output.txt`: 1,000 runs, 1,000 OK. **`round26/`** holds the program's three template parts and its build (`make_regresslab.py`, with Galileo's data in `galileo_drake1978.csv`), "
    "the diagnostic that fills the calculator's lists for the tour (`make_rgseed.py`, which writes `diagnostics/RgSeed_beta1.txt`), the Virtual Calculator's tour (`vc_RegressLab.py`, its 61 captures in `vc/`, `vc_record.txt`, "
    "`vc_same_screens.txt`, and in `vc_first_file/` the capture of the first file's fault), the numbers read from the screens beside the exact answers (`vc_numbers.py`), the Inference app's regression types "
    "(`inference_regression_types_vc.png`), and the scripts that wrote Lessons Learned v7zze and the front documents.\n")

# ---- docs/test-status.md
rep('docs/test-status.md', '**Test status, 28 November 2026.**\n\n',
    '**Test status, 29 November 2026.**\n\n'
    '- **29 November 2026, after midnight: round 26. The third candidate, RegressLab beta ver01, `tools/case_scan_v2.py` and Lessons Learned v7zze (`verify/round26/README.md`).** '
    'RegressLab fits a curve of degree 1 to 5 or up to five predictors, from the student\'s lists or three examples, with every coefficient\'s standard error, interval and t-test, both tails of every test, '
    'the band for the mean and the band for one new y, and the residuals, leverage and Cook\'s distance of every point. It stands in `candidates/` beside OCLab and BayesLab, with its checked file in a zip, '
    'and nothing that a student gets has changed (`tools/current_check_v1.py` 0 failed). **PC harness:** `verify_RegressLab_beta_ver01.py`, 54 checks, 0 failed, every number against an exact answer in rational arithmetic '
    '(statsmodels, with raw powers, fails on Galileo\'s quintic: R² 0.99698 where the exact answer is 0.99996), and a 12-digit model of the arithmetic (267 problems to 1E−8); the monkey test, 1,000 runs, 1,000 OK; '
    'the labels under random use, 300 runs, PASS; the gate PASS. **`tools/case_scan_v2.py`** reports one spelling for a routine and a variable of a file, which RegressLab\'s first draft had (`rgP`) and which the gate, '
    'the harness and v1 passed; over the fleet it finds nothing. **Virtual Calculator 2.4.2** (the cloud workspace, 00:20 to 01:02, three files): Check, "No errors in the program"; the first tour found that new data kept '
    'the last degree, fixed; every number read from the screens (67 lines) is the exact answer\'s to the decimals shown; the final file was toured whole, its lists filled by `diagnostics/RgSeed_beta1.txt`. **Not on a G1 or a G2.**\n'
    '\n**Test status, 28 November 2026.**\n\n')

# ---- candidates/README.md
rep('candidates/README.md', '\nStill to come, in this order: RegressLab, SampleLab, DescribeLab.\n',
    '| `RegressLab_beta_ver01.txt` | Multiple and polynomial regression: a curve of degree 1 to 5 or up to five predictors, from the student\'s lists (C0-C9, D0-D9) or three examples; every coefficient\'s SE, interval and t-test, '
    'both tails of every test, the F-test for adding each degree and each predictor in or out at a tap, the band for the mean and the band for one y at a dragged marker, and the residuals, leverage and Cook\'s distance of every point. '
    'Written new, after Urroz\'s MLIN and POLY for the HP 48G. '
    '| [the change note](../docs/changes/RegressLab_beta_ver01_CHANGES.md), `verify/verify_RegressLab_beta_ver01.py`, `verify/round26/` |\n'
    '\nStill to come, in this order: SampleLab, DescribeLab.\n')

for path, s in FILES.items():
    io.open(os.path.join(ROOT, path), 'w', encoding='utf-8', newline='\n').write(s)
    print('wrote', path)
