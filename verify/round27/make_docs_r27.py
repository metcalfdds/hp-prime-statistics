#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r27.py -- round 27 (29 Nov 2026): the front README, CLAUDE.md, START_HERE.md, docs/README.md,
verify/README.md, docs/test-status.md and candidates/README.md for the fourth candidate, SampleLab beta ver01, and for
Lessons Learned v7zzf, by exact replacements (each old text must stand exactly once, or the build stops).  It reads
each file as round 26 left it (the commit R27_BASE, round 26's, by default: pull request #45 was not merged when this
round began), so it can be run again.

Run from the repository's root:   python3 verify/round27/make_docs_r27.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R27_BASE', '3312514')
FILES = {}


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


LL_OLD, LL_NEW = 'lessons-learned_v7zze.md', 'lessons-learned_v7zzf.md'

# ---- the front README
rep('README.md', 'docs/' + LL_OLD, 'docs/' + LL_NEW, 3)
rep('README.md', "and the District of Columbia (2009). Every number was checked against an exact answer in rational arithmetic. "
    "[Notes](docs/changes/RegressLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n",
    "and the District of Columbia (2009). Every number was checked against an exact answer in rational arithmetic. "
    "[Notes](docs/changes/RegressLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n\n"
    "**SampleLab** (beta ver01, 29 November 2026): random samples, random assignment and synthetic data. It draws a simple random sample the way the book's Chapter 1 tells a student to draw one in Home, "
    "with `RANDINT` and the repeats skipped, shows every unit chosen in the population's picture, and, 100 samples at a time, shows that every unit has the same chance n/N of being chosen. "
    "It deals subjects to two to four treatments at random and re-runs the random assignment of the Rossi experiment (432 men released from prison, half of them given financial aid) up to 1,000 times, "
    "so that a student can see that chance made the two groups alike in age and in prior convictions, with both tails of the re-runs counted. "
    "It samples a made-up town of 400 homes in six ways, simple random, systematic, stratified, cluster, a convenience sample and a self-selected one, 100 samples at a time, "
    "so that bias (where the means center) and spread (how far they scatter) stand side by side; and it makes synthetic data from a normal, uniform, exponential, binomial or Poisson model "
    "or from the student's own table, draws its histogram under the model's curve, and stores it in D1 to D9 for the other *Statisticles*. "
    "A seed makes every calculator draw the same numbers. Every sampler was checked value for value against an exact replica, and every chance against its exact answer. "
    "[Notes](docs/changes/SampleLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.\n")

# ---- CLAUDE.md
rep('CLAUDE.md', 'Read `START_HERE.md`, then `docs/lessons-learned_v7zze.md` (or the newest letter)', 'Read `START_HERE.md`, then `docs/lessons-learned_v7zzf.md` (or the newest letter)')
rep('CLAUDE.md', 'OCLab, BayesLab and RegressLab so far)', 'OCLab, BayesLab, RegressLab and SampleLab so far)')
rep('CLAUDE.md', "round 25's (28 Nov 2026, late night) the second's, BayesLab, and round 26's (29 Nov 2026) the third's, RegressLab: each has its Virtual Calculator tour, the numbers read from its screens, and the scripts that wrote that round's documents.",
    "round 25's (28 Nov 2026, late night) the second's, BayesLab, round 26's (29 Nov 2026) the third's, RegressLab, and round 27's (29 Nov 2026, before dawn) the fourth's, SampleLab: each has its Virtual Calculator tour, the numbers read from its screens, and the scripts that wrote that round's documents.")
rep('CLAUDE.md', "the calculator's values are read on the Virtual Calculator (`verify/round24/vc_numbers.py`, `verify/round25/vc_numbers.py`, `verify/round26/vc_numbers.py`)",
    "the calculator's values are read on the Virtual Calculator (`verify/round24/vc_numbers.py`, `verify/round25/vc_numbers.py`, `verify/round26/vc_numbers.py`, `verify/round27/vc_numbers.py`; "
    "where a candidate draws at random, the calculator's random numbers are HP's own and the harness's are Python's, so the harness checks a sampler against an exact replica that draws the same numbers, "
    "and the tour checks each screen against itself: what it lists against what it draws, read off its pixels)")

# ---- START_HERE.md and docs/README.md
rep('START_HERE.md', 'docs/' + LL_OLD, 'docs/' + LL_NEW, 2)
rep('docs/README.md', '`' + LL_OLD + '`', '`' + LL_NEW + '`')

# ---- verify/README.md
rep('verify/README.md', "the Inference app's regression types "
    "(`inference_regression_types_vc.png`), and the scripts that wrote Lessons Learned v7zze and the front documents.\n",
    "the Inference app's regression types "
    "(`inference_regression_types_vc.png`), and the scripts that wrote Lessons Learned v7zze and the front documents.\n\n"
    "**SampleLab beta ver01, the fourth candidate** (29 November 2026, round 27; `candidates/SampleLab_beta_ver01.txt`): `verify_SampleLab_beta_ver01.py` and its saved output, 88 checks, 0 failures "
    "(static, with the checked file in its zip; every sampler value for value against an exact replica that draws the same numbers, since the harness's random numbers are Python's; the chances against exact answers, "
    "every way of sampling the town against finite-population theory, every model against its own distribution; every key, soft key, page, form, menu, Cancel and refusal; the layout at measured glyph widths). "
    "`monkey_SampleLab_beta_ver01_output.txt`: 1,000 runs, 1,000 OK. **`round27/`** holds the program's four template parts and its build (`make_samplelab.py`, which writes the Rossi data from the fleet's `rossi.csv` and makes the town), "
    "the probes of the Prime's random numbers (`../diagnostics/RandProbe_beta1.txt`, `RandProbe_beta1a.txt`) and the diagnostic that fills the lists for the tour (`../diagnostics/SmpSeed_beta1.txt`), "
    "the Virtual Calculator's tour (`vc_SampleLab.py`, its captures in `vc/`, `vc_record.txt`, `vc_same_screens.txt`, and in `vc_first_file/` the first file's tour, which found \"max 10\"), "
    "the numbers on the screens checked against each screen's own picture and against the exact answers (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzf and the front documents.\n")

# ---- docs/test-status.md
rep('docs/test-status.md', '**Test status, 29 November 2026.**\n\n',
    '**Test status, 29 November 2026.**\n\n'
    '- **29 November 2026, before dawn: round 27. The fourth candidate, SampleLab beta ver01, and Lessons Learned v7zzf (`verify/round27/README.md`).** '
    'SampleLab draws a simple random sample with `RANDINT` as the book\'s Chapter 1 does, assigns subjects to treatments at random and re-runs the Rossi experiment\'s assignment, samples a made-up town in six ways '
    'side by side, and makes synthetic data from six models, with a seed that makes the numbers repeat. It stands in `candidates/` beside OCLab, BayesLab and RegressLab, with its checked file in a zip, '
    'and nothing that a student gets has changed (`tools/current_check_v1.py` 0 failed). **PC harness:** `verify_SampleLab_beta_ver01.py`, 88 checks, 0 failed; the monkey test, 1,000 runs, 1,000 OK; the labels under random use, 300 runs, PASS; the gate PASS. '
    '**`tools/prime_facts_v1.py`**: fact 8 gives the Prime\'s zero for a negative value that rounds to zero (the harness printed "-0.00", the Prime "0.00"), and facts 9 and 10 record that a list holds at most 10,000 elements and that the random numbers are HP\'s own; '
    'the three earlier candidates\' verify scripts give the same results with it. **Virtual Calculator 2.4.2** (the cloud workspace, 02:00 to 04:24): `diagnostics/RandProbe_beta1a.txt` measured `RANDSEED`, `RANDOM`, `RANDINT`, `randperm` (which counts from 1, where HP\'s documents say 0) and the list\'s limit; '
    'Check, "No errors in the program"; the first tour found that four digits showed the greatest of 2,000 values from Uniform(0, 10) as "max 10", fixed; the final file, toured from the same seed, gave the same screens but for those lines; '
    'every page\'s numbers agree with its own picture and with the exact answers (`vc_numbers.py`). **Not on a G1 or a G2.**\n', 1)

# ---- candidates/README.md
rep('candidates/README.md', '\nStill to come, in this order: SampleLab, DescribeLab.\n',
    '| `SampleLab_beta_ver01.txt` | Random samples, random assignment and synthetic data: a simple random sample with `RANDINT` and the repeats skipped, and every unit\'s chance n/N over 100 samples at a time; '
    'subjects dealt at random to 2 to 4 treatments, and the Rossi experiment\'s assignment re-run up to 1,000 times, with both tails; a made-up town sampled six ways side by side (bias and spread); '
    'synthetic data from six models under the model\'s curve, stored in D1 to D9; a seed. Written new, after Urroz\'s SIMUL, SIMH and SIMUC for the HP 48G and HP\'s Technology Corner 10. '
    '| [the change note](../docs/changes/SampleLab_beta_ver01_CHANGES.md), `verify/verify_SampleLab_beta_ver01.py`, `verify/round27/` |\n'
    '\nStill to come: DescribeLab.\n')

for path, s in FILES.items():
    io.open(os.path.join(ROOT, path), 'w', encoding='utf-8', newline='\n').write(s)
    print('wrote', path)
