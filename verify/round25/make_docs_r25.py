#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r25.py -- round 25 (28 Nov 2026, late night): the front README, CLAUDE.md, START_HERE.md, docs/README.md,
verify/README.md, docs/test-status.md and candidates/README.md for the second candidate, BayesLab beta ver01, and for
Lessons Learned v7zzd, by exact replacements (each old text must stand exactly once, or the build stops).  It reads each
file as main has it, so it can be run again.

Run from the repository's root:   python3 verify/round25/make_docs_r25.py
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


LL_OLD, LL_NEW = 'lessons-learned_v7zzc.md', 'lessons-learned_v7zzd.md'

# ---- the front README
rep('README.md', 'docs/' + LL_OLD, 'docs/' + LL_NEW, 3)
rep('README.md', '[Notes](docs/changes/OCLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n',
    '[Notes](docs/changes/OCLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n\n'
    '**BayesLab** (beta ver01, 28 November 2026): Bayes\' rule as a picture. Before the data there is a prior, a curve that says how believable each value of a proportion is; '
    'the data have a curve of their own; and the posterior is the two multiplied together. The student adds one case at a time with the buttons + Success and + Failure under the chart '
    'and watches the posterior move towards the data and grow narrower, with its credible interval beside Wilson\'s confidence interval and the data\'s weight in the posterior mean. '
    'It does the same for a mean with σ known (a normal prior, or a flat one), and for two proportions, where the chance that p₁ < p₂ stands beside the chance that p₁ > p₂. '
    'A red marker to drag gives the chance below it beside the chance above it on every chart. The areas under the Beta curve come from the Prime\'s own F commands, measured on the calculator first; '
    'the examples are a made-up coin, the grand juries of *Castaneda v. Partida* (1977) and the Rossi re-arrest experiment (1980). '
    '[Notes](docs/changes/BayesLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n')

# ---- CLAUDE.md
rep('CLAUDE.md', 'Read `START_HERE.md`, then `docs/lessons-learned_v7zzc.md` (or the newest letter)', 'Read `START_HERE.md`, then `docs/lessons-learned_v7zzd.md` (or the newest letter)')
rep('CLAUDE.md', '(`candidates/README.md`; OCLab is the first)', '(`candidates/README.md`; OCLab and BayesLab so far)')
rep('CLAUDE.md', "and round 24's (28 Nov 2026, night) is the first candidate's, OCLab: its Virtual Calculator tour, the numbers read from its screens, and the scripts that wrote this round's documents.",
    "round 24's (28 Nov 2026, night) is the first candidate's, OCLab, and round 25's (28 Nov 2026, late night) the second's, BayesLab: each has its Virtual Calculator tour, the numbers read from its screens, and the scripts that wrote that round's documents.")
rep('CLAUDE.md', "the calculator's values are read on the Virtual Calculator (`verify/round24/vc_numbers.py`).",
    "the calculator's values are read on the Virtual Calculator (`verify/round24/vc_numbers.py`, `verify/round25/vc_numbers.py`). **The tour finds what 16 digits cannot** "
    "(round 25: Wilson's upper limit for 1 success in 1 trial came out a hair below 1 in the calculator's 12 digits and printed with six decimals, while the harness gave exactly 1 and every check passed), "
    "so read every number on a candidate's screens after its tour, and set a value that is 0 or 1 by the logic of the problem instead of working it out. "
    "**The Beta curve, for whole and half shapes, comes from the F commands** (round 25, `diagnostics/FProbe_beta1b.txt` on the Virtual Calculator: Lessons Learned v7zzd §3).")

# ---- START_HERE.md and docs/README.md
rep('START_HERE.md', 'docs/' + LL_OLD, 'docs/' + LL_NEW, 2)
rep('docs/README.md', '`' + LL_OLD + '`', '`' + LL_NEW + '`')

# ---- verify/README.md
rep('verify/README.md', "the numbers read from those screens beside SciPy's (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzc and the front documents.\n",
    "the numbers read from those screens beside SciPy's (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzc and the front documents.\n\n"
    "**BayesLab beta ver01, the second candidate** (28 November 2026, round 25; `candidates/BayesLab_beta_ver01.txt`): `verify_BayesLab_beta_ver01.py` and its saved output, 84 checks, 0 failures "
    "(static; the arithmetic against SciPy, statsmodels, QUADPACK, brute force and simulation, where the harness's F commands are SciPy's own; every key, button, form, menu, Cancel and refusal; "
    "the layout at measured glyph widths). `monkey_BayesLab_beta_ver01_output.txt`: 1,000 runs, 1,000 OK. **`round25/`** holds the F probe that measured the Prime's own F commands as the Beta curve "
    "(`make_fprobe.py`, which writes `diagnostics/FProbe_beta1b.txt`), the Virtual Calculator's tour (`vc_BayesLab.py`, its 40 captures in `vc/`, `vc_record.txt`, and in `vc_first_file/` the capture of the "
    "first file's fault), the numbers read from those screens beside SciPy's (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzd and the front documents.\n")

# ---- docs/test-status.md
rep('docs/test-status.md', '**Test status, 28 November 2026.**\n\n',
    '**Test status, 28 November 2026.**\n\n'
    '- **28 November 2026, late night: round 25. The second candidate, BayesLab beta ver01, and Lessons Learned v7zzd (`verify/round25/README.md`).** '
    'BayesLab draws a prior, the data alone and the posterior for a proportion (one case at a time), for a mean with σ known and for two proportions, with a credible interval beside a confidence interval '
    'and both tails at a marker. It stands in `candidates/` beside OCLab, with its checked file in a zip, and nothing that a student gets has changed (`tools/current_check_v1.py` 0 failed). '
    '**First a probe:** `diagnostics/FProbe_beta1b.txt` on the Virtual Calculator measured the Prime\'s own F commands as the Beta curve: 362 tails down to 1E−93 within 4.3E−7 relative, quantiles to 1.9E−12, no error. '
    '**PC harness:** `verify_BayesLab_beta_ver01.py`, 84 checks, 0 failed; the monkey test, 1,000 runs, 1,000 OK; the labels under random use, 300 runs, PASS; the gate PASS. '
    '**Virtual Calculator 2.4.2** (the cloud workspace, 22:54 to 23:05, two passes): Check, "No errors in the program"; the first tour found Wilson\'s interval for 1 of 1 printed with six decimals '
    '(a 1 that came out a hair below 1 in 12 digits, which the harness cannot show), fixed; the final file was Checked and toured through every page, and every number read from its screens (43 lines) '
    'is SciPy\'s or statsmodels\' to the decimals shown. **Not on a G1 or a G2.**\n')

# ---- candidates/README.md
rep('candidates/README.md', '\nStill to come, in this order: BayesLab, RegressLab, SampleLab, DescribeLab.\n',
    '| `BayesLab_beta_ver01.txt` | A prior, the data and the posterior: for a proportion (Beta curves, one case at a time by buttons under the chart), for a mean with σ known (normal curves) and for two proportions; '
    'the credible interval beside the confidence interval, the data\'s weight, both tails at a marker, and the chance that p₁ < p₂ beside the chance that p₁ > p₂. The Beta curve comes from the Prime\'s own F commands. Written new. '
    '| [the change note](../docs/changes/BayesLab_beta_ver01_CHANGES.md), `verify/verify_BayesLab_beta_ver01.py`, `verify/round25/` |\n'
    '\nStill to come, in this order: RegressLab, SampleLab, DescribeLab.\n')

for path, s in FILES.items():
    io.open(os.path.join(ROOT, path), 'w', encoding='utf-8', newline='\n').write(s)
    print('wrote', path)
