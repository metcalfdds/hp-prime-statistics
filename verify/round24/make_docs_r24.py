#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r24.py -- round 24 (28 Nov 2026, night): the front documents after the first candidate, OCLab beta ver01,
by exact replacements (each old text must stand exactly once, or the build stops).  Run once, from the repository's
root, on main's own files:   python3 verify/round24/make_docs_r24.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def edit(path, pairs):
    s = subprocess.run(['git', 'show', 'origin/main:' + path], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    assert s, path
    for a, b, n in pairs:
        c = s.count(a)
        if c != n: sys.exit('BUILD STOPPED: %s: %r: %d matches (wanted %d)' % (path, a[:60], c, n))
        s = s.replace(a, b)
    io.open(os.path.join(ROOT, path), 'w', encoding='utf-8', newline='\n').write(s)
    print('wrote', path)


LL = ('lessons-learned_v7zzb.md', 'lessons-learned_v7zzc.md')

edit('README.md', [
    (LL[0], LL[1], 3),
    ('(28 November 2026, evening: every program was Checked again on the Virtual Calculator under its labeled name, and no labeled name has been on a G1 or a G2 yet.)',
     '(28 November 2026, evening: every program was Checked again on the Virtual Calculator under its labeled name, and no labeled name has been on a G1 or a G2 yet. 28 November, night: '
     'the first candidate, OCLab, was Checked and run there too; it waits in [candidates/](candidates/README.md) and is not one of the 31 yet.)', 1),
    ('\n---\n\n## For programmers: where to find a feature',
     '''
### Candidates (new, 28 November 2026)

A program that is written and checked, and has not yet been on a calculator in the author's hands, waits in [candidates/](candidates/README.md): it is not in the starter pack or on the Prime Loader page, and the book does not count it. Each one has its checked calculator file in a zip beside its source, for anyone who wants to try it.

**OCLab** (beta ver01, 28 November 2026): operating characteristic (OC) curves and power curves. For a test of a mean (a z-test, or a t-test worked out exactly by the noncentral t-distribution; two-sided, upper-tail or lower-tail) it draws one colored curve of P(do not reject H₀) for each of up to five sample sizes, with a marker to drag and the chance of not rejecting beside the chance of rejecting for every curve; one key turns the chart over to power. For a sampling plan (take n items, accept the lot with c or fewer defective ones) it draws the chance of accepting against the fraction defective, for one lot of N items (hypergeometric) or an endless process (binomial). A Tails page shows every tail area side by side for every curve; Find n gives the smallest sample for a wanted power, for the z-test and the t-test; Find gives the smallest plan that keeps a producer's and a consumer's risk. It does on the Prime what the HP-65 Stat Pac 2's programs 28 and 29 and the HP-67/97 Stat Pac 1's program 20 did, written new, and their two worked examples are among its examples, beside Student's sleep data of 1908. [Notes](docs/changes/OCLab_beta_ver01_CHANGES.md); PC harness and the Virtual Calculator, not yet a G1 or a G2.

---

## For programmers: where to find a feature''', 1),
])

edit('CLAUDE.md', [
    ('Read `START_HERE.md`, then `docs/lessons-learned_v7zzb.md` (or the newest letter) before writing any PPL.',
     'Since 28 Nov 2026 (round 24) `candidates/` holds programs that are written and checked and are not yet among the thirty-one (`candidates/README.md`; OCLab is the first). '
     'Read `START_HERE.md`, then `docs/lessons-learned_v7zzc.md` (or the newest letter) before writing any PPL.', 1),
    ('- **Fleet names**: `python3 tools/fleet_names_v2.py programs/*.txt` (all programs share one pool of routine names on the calculator).',
     '- **Fleet names**: `python3 tools/fleet_names_v2.py programs/*.txt candidates/*.txt` (all programs share one pool of routine names on the calculator), and on a new program `python3 tools/case_scan_v1.py FILE`: '
     'the gate does not run it, and it is the tool that reports a name spelled like another in a different case, a built-in or the program\'s own entry point (OCLab\'s first draft had a helper `ocLab`; 28 Nov 2026).', 1),
    ('round 23\'s (28 Nov 2026, evening) is the newest.', 'round 23\'s (28 Nov 2026, evening) is the newest of the fleet\'s, and round 24\'s (28 Nov 2026, night) is the first candidate\'s, OCLab: its Virtual Calculator tour, the numbers read from its screens, and the scripts that wrote this round\'s documents.', 1),
    ('- **The bonus** (26 Nov 2026; Roger: "maybe add this as a bonus--"just for fun""):',
     '- **A new program is a candidate first** (28 Nov 2026, round 24; Roger: "yes lets start working on these extra programs for our advanced section"). Everything in `programs/` goes to students the day it is merged: the pack is built from that folder, '
     'the Prime Loader from the pack, the Loader\'s test and the book count the programs, and `tools/current_check_v1.py` fails when they disagree. So a new program is written in `candidates/` as `<Name>_beta_ver01.txt`, with everything a program has '
     '(the gate, `case_scan`, a verify script that drives every Cancel and refusal, a sweep where a grid depends on a parameter, the monkey test, a Check and a run on the Virtual Calculator, a change note with a device checklist) and with its checked file '
     'in `<Name>_beta_ver01_checked.zip` beside it, collected before anything was run (the verify script stops when that file does not hold the source). It is taken into `programs/` by a round of its own, with the pack, the Loader, its tests and the counts '
     '(the front README, this file, the book), when the author has run it on a calculator and says so; several candidates are taken in together. **In a verify script a reference that gives no number is counted, never skipped in silence** '
     '(SciPy\'s `nct` returned nan at a tenth of OCLab\'s grid), **and in the harness the normal, t, chi-square and binomial commands are SciPy\'s own functions**, so agreement with SciPy there shows that a formula is right, not that the Prime\'s command is: '
     'the calculator\'s values are read on the Virtual Calculator (`verify/round24/vc_numbers.py`).\n'
     '- **The bonus** (26 Nov 2026; Roger: "maybe add this as a bonus--"just for fun""):', 1),
])

edit('START_HERE.md', [(LL[0], LL[1], 2)])
edit('docs/README.md', [('`lessons-learned_v7zzb.md`', '`lessons-learned_v7zzc.md`', 1)])

edit('verify/README.md', [
    ('\n**`round17/`** holds the build (`make_round17.py`)',
     '\n**OCLab beta ver01, the first candidate** (28 November 2026, round 24; `candidates/OCLab_beta_ver01.txt`): `verify_OCLab_beta_ver01.py` and its saved output, 94 checks, 0 failures (static; the arithmetic against SciPy, statsmodels, brute force and the values '
     'that HP printed in the HP-65 and HP-67/97 Stat Pacs; every key, form, menu, Cancel and refusal; the layout at measured glyph widths). `verify_OCLab_beta_ver01.py --sweep` is a run of its own, about twenty minutes: the three areas of the noncentral t at every df '
     'from 1 to 9,999 (`verify_OCLab_beta_ver01_sweep_output.txt`). `monkey_OCLab_beta_ver01_output.txt`: 1,000 runs, 1,000 OK. **`round24/`** holds the Virtual Calculator\'s tour (`vc_OCLab.py`, its 45 captures in `vc/`, `vc_record.txt`), the numbers read from those '
     'screens beside SciPy\'s (`vc_numbers.py`), and the scripts that wrote Lessons Learned v7zzc and the front documents.\n'
     '\n**`round17/`** holds the build (`make_round17.py`)', 1),
])

edit('docs/test-status.md', [
    ('**Test status, 28 November 2026.**\n\n',
     '**Test status, 28 November 2026.**\n\n'
     '- **28 November 2026, late night: round 24. The first candidate, OCLab beta ver01, and Lessons Learned v7zzc (`verify/round24/README.md`).** OCLab draws operating characteristic curves and power curves for a test of a mean (z, or t by the noncentral t) and for a sampling plan '
     '(one lot or an endless process), and shows every tail area side by side. It stands in `candidates/`, with its checked file in a zip beside it, and is not in `programs/`, the starter pack or the Prime Loader, so nothing that a student gets has changed and `tools/current_check_v1.py` '
     'still ends 0 failed. **PC harness:** `verify_OCLab_beta_ver01.py`, 94 checks, 0 failed; the sweep of the t areas at every df from 1 to 9,999 against SciPy, largest error 1.0E−10; the monkey test, 1,000 runs, 1,000 OK; the gate PASS. '
     '**Virtual Calculator 2.4.2** (the cloud workspace, 21:17 to 21:47, two passes): Check, "No errors in the program"; then run from the Program Catalog through every page, with a tap and a drag of the marker; every number read from its screens (32 readings) is SciPy\'s to the decimals shown. '
     '**Not on a G1 or a G2.** The noncentral t was the hard part: one form of the integral was wrong by 0.09 at 1 df, and the program now uses two forms, each where it is smooth.\n', 1),
])
