#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzc.py -- round 24 (28 Nov 2026, night): Lessons Learned v7zzc from v7zzb, by exact replacements (each old
text must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzc" block at the top; in
section 11 four rules of arithmetic that OCLab taught; in section 14 rules 42 to 44; in section 15 the candidates' line;
in section 16 what the Virtual Calculator showed of OCLab.  Then it removes v7zzb (git keeps it).

Run from the repository's root:   python3 verify/round24/make_ll_v7zzc.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'docs/lessons-learned_v7zzb.md', 'docs/lessons-learned_v7zzc.md'
s = subprocess.run(['git', 'show', 'origin/main:' + OLD], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
assert s, OLD


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1: sys.exit('BUILD STOPPED: %s: %d matches (wanted 1)' % (what, c))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zzb · 28 November 2026, evening, one kind of label on every program, and what a version in the name costs (v7zza ',
    '*Roger Metcalf & Claude · v7zzc · 28 November 2026, night, the first candidate: a noncentral t in two forms, a tail walked out from the mode, and a reference that can fail too (v7zzb '
    '28 November 2026, evening, one kind of label on every program, and what a version in the name costs; v7zza ', 'the title line')

rep('**What changed in v7zzb** (28 Nov 2026, evening; round 23, `verify/round23/README.md`):',
    '''**What changed in v7zzc** (28 Nov 2026, night; round 24, `verify/round24/README.md`: the first candidate, OCLab beta ver01, operating characteristic curves and power curves):

- **A new program is a candidate first** (§14 rule 42). Everything in `programs/` goes to students: the starter pack is built from that folder, the Prime Loader from the pack, and the book counts them. So a new program means a new pack, a new Loader with new groups and new counts in its tests, and a new count in the book, all on one day, for a program that has not been on a G1 or a G2. OCLab therefore stands in `candidates/` with everything a program has (gate, verify script, monkey test, a Check and a run on the Virtual Calculator, change note, checklist) and with its checked file in a zip beside it for anyone who wants to try it. A round takes the candidates in together when the author says so.
- **The noncentral t in two forms, each where it is smooth** (§11). The Prime has no command for the noncentral t, which is what a t statistic follows when H₀ is false. With T = (Z + δ)/S and S = √(χ²ᵥ/ν): form 1 integrates over S, P(T > c) = ∫ Φ(δ − c·s) f(s) ds; form 2 is the same integral turned by parts and runs over Z, P(T > c) = ∫ φ(z) P(χ²ᵥ < ν((z + δ)/c)²) dz for z > −δ. Form 1 is smooth when c/√(2ν) ≤ 1 and form 2 when it is larger, which with α from 0.001 to 0.2 is df 1 to 10 and no others. With 32 Gauss–Legendre nodes OCLab's three areas are within 1.0E−10 of SciPy at every df from 1 to 9,999.
- **A step that is sharper than the grid is invisible to the grid** (§11). The first prototype used Simpson's rule over S alone and was wrong by 0.09 at 1 df: there t crit is 12.7, so Φ(δ − 12.7·s) falls from 1 to 0 inside one panel. Before choosing a grid, compare the width of every factor of the integrand with the grid's step, at the ends of the range of every parameter.
- **A program can work out its own Gauss–Legendre table** (§11). Newton's method on the Legendre polynomial of degree 32 from the guess cos(π(i − ¼)/32.5), the polynomial by its three-term recurrence, 16 roots mirrored: the nodes are NumPy's to 7E−18 and the weights to 4E−16 in the harness. Two things to watch: the guess takes a cosine, so the angle goes through the program's angle unit (§3); and the weight 2/((1 − x²)·P′²) wants the slope taken again at the polished root (taken at the last step but one, the weights were off by 1.5E−11). The table costs about 7,500 simple statements, so OCLab builds it once, the first time a t-test is asked for, and says so on the screen.
- **A hypergeometric tail, walked out from the most likely count** (§11). Each term comes from its neighbor by one multiplication, with the largest counted as 1, and both sums are divided by their total: no factorials, no overflow, both tails positive. The walk must not stop at "terms below 1E−17" while it is still on its way to c: OCLab's first version did, and returned a tail of 1.5E−33 as nothing. It stops when a term no longer counts in the sum that it is being added to, and otherwise only below 1E−300.
- **A reference can fail too** (§14 rule 43). SciPy's `nct` returned nan at 11 % of the first grid (at 5 and 7 df with a noncentrality near 8, and often at large df), and the verify script's first draft skipped those points without a word (`if not (b == b): continue`), so a tenth of the grid went unchecked while every check passed. The script now takes a direct integration by QUADPACK there and prints how many points needed it. statsmodels' `TTestPower.solve_power` came back with 6.1 where the answer is 8, because its root finder met the same nan; the script compares with its `power` at n and at (n − 1) instead. And in the harness `NORMALD_CDF` is SciPy's own function, so a check of a normal tail "against SciPy" there checks the formula, not the Prime's normal curve: the calculator's own values are what the Virtual Calculator's screens show.
- **A routine may not be spelled like its own program** (§14 rule 44). OCLab's first draft had a helper `ocLab(k)`, the label of curve k. On the calculator `ocLab` and `OCLab` are one name. `tools/case_scan_v1.py` reports it ("IN-FILE ... ['OCLab', 'ocLab']"); the gate does not run `case_scan`, and `fleet_names_v2.py` does not count the entry point. It came to light because the generic walk of `text_overlap_v1.py` started the program by calling `ocLab()`.
- **A note drawn straight onto the screen goes inside the chart's box, and a tick's label that is pushed in from the edge can land on its neighbor** (§6). "Working: curve 2 of 5" was first drawn in a box across the chart's right edge, and `text_overlap_v1.py` reported text across a frame's edge; it is now a small box inside the chart. The last tick's label is moved left so that it does not run into the numbers beside the chart, and at some widths of the chart that put it on top of the label before it: a label that would start within 6 pixels of the one before is left out.
- **On the Virtual Calculator** (§16; 2.4.2, 28 Nov 2026): a message box of 119 characters shows whole, in four lines; the line a program returns, 80 characters, shows whole in the catalog's box in four lines, with the labeled name in front of it; a menu, a form or a message box is drawn over the Program Catalog, not over the program's last picture; and a marker that follows the finger in a `MOUSE` loop stood at 87.0, 101.4 and 120.7 with the finger at pixels 90, 120 and 160.

**What changed in v7zzb** (28 Nov 2026, evening; round 23, `verify/round23/README.md`):''', 'the block at the top')

rep('- **Quadrature nodes are written by the build, not typed** (v7zw): FitCheck\'s 20 and CICatcher\'s 12 Gauss–Legendre nodes and weights come from NumPy through the build script, and the verify script compares what the PPL holds with NumPy to 12 digits.',
    '''- **Quadrature nodes are written by the build, not typed** (v7zw): FitCheck's 20 and CICatcher's 12 Gauss–Legendre nodes and weights come from NumPy through the build script, and the verify script compares what the PPL holds with NumPy to 12 digits. **Or the program works them out** (v7zzc; OCLab's `ocGLInit`): Newton's method on the Legendre polynomial from the guess cos(π(i − ¼)/(n + ½)), in the program's angle unit, with the slope for the weight taken again at the polished root; the verify script compares the lists with NumPy's.
- **Compare the width of every factor of an integrand with the grid's step** (v7zzc). OCLab's first prototype put Simpson's rule over S on ∫ Φ(δ − c·s) f(s) ds and was wrong by 0.09 at 1 df, where c = 12.7 and Φ falls from 1 to 0 inside one panel. The density f has a width of about 1/√(2ν) and the step in Φ a width of about 1/c, so the integral over S is smooth when c/√(2ν) ≤ 1; turned by parts it runs over Z, ∫ φ(z) P(χ²ᵥ < ν((z + δ)/c)²) dz, and is smooth when that number is above 1. OCLab uses each form where it is smooth (`ocTPrep` chooses, `ocTArea` integrates), and the verify script sweeps every df from 1 to 9,999.
- **The noncentral t's three areas as positive sums** (v7zzc; `ocTArea`). Lower tail Φ(−c·s − δ), upper tail Φ(δ − c·s), middle Φ(c·s − δ) − Φ(−c·s − δ), all for |δ| and mirrored for a negative δ, so the middle is never a difference of two numbers close to 1. In the second form the middle needs the chi-square's UPPER tail, which for a whole df is a finite sum of positive terms (`ocQChi`: e^(−x/2) Σ (x/2)^j/j! for an even df; 2Φ(−√x) + 2φ(√x) times a short sum for an odd one).
- **A discrete tail from the mode outward** (v7zzc; `ocHyp`). Count the most likely term as 1, build each neighbor by one multiplication, add the terms at or below c to one sum and the rest to the other, and divide both by their total. The walk away from the mode goes on until it has reached c, however small the terms; once past c it stops when a term no longer counts in its sum. A stop at "terms below 1E−17 of the largest" loses every tail smaller than that.''', 'section 11')

rep('41. **A bound in a test says what it is made of** (v7zzb).', '''41. **A bound in a test says what it is made of** (v7zzb).''', 'rule 41 (anchor check)')
i = s.index('41. **A bound in a test says what it is made of** (v7zzb).')
j = s.index('\n', i)
s = s[:j] + '''

42. **A new program is a candidate first** (v7zzc). It is written, gated, verified, monkey-tested, Checked and run on the Virtual Calculator in `candidates/`, with its checked file in a zip beside its source, and it goes into `programs/` (and so into the pack, the Loader and the book's count) in a round of its own, when the author has run it on a calculator and says so. `candidates/README.md` has the steps. The name check takes that folder too.

43. **A reference can fail too: count where it is silent, and never skip in silence** (v7zzc). A comparison that skips a point when the reference gives no number must print how many points it skipped, or take a second reference there. SciPy's `nct` gave nan at a tenth of OCLab's grid; statsmodels' `solve_power` gave a wrong n for the same reason. And say what a reference is: in the harness the normal, t, chi-square and binomial commands ARE SciPy's functions, so agreement with SciPy there shows that a formula is right, not that the Prime's command is.

44. **Run `tools/case_scan_v1.py` on a new program** (v7zzc). The gate does not run it, and it is the tool that reports a name spelled like another in a different case: a built-in, another routine, or the program's own entry point (`ocLab` beside `OCLab`).''' + s[j:]

rep('Each program has `_CHANGES.md` files with device checklists and a `verify_*.py`. **The 19 Oct versions were loaded',
    '**Candidates** (v7zzc, round 24, 28 Nov 2026): **OCLab beta ver01** stands in `candidates/`, not in the table below: OC curves and power curves for a test of a mean (z, or t by the noncentral t) and for a sampling plan (one lot or an endless process), with every tail area side by side. PC harness (94 checks, the sweep of every df, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. BayesLab, RegressLab, SampleLab and DescribeLab are to follow it there.\n\n'
    'Each program has `_CHANGES.md` files with device checklists and a `verify_*.py`. **The 19 Oct versions were loaded', 'section 15')

rep('\n---\n\n*Free for educational and personal use. © 2026 Roger Metcalf. Written with AI assistance (Anthropic Claude).*',
    '''
**OCLab beta ver01 on the Virtual Calculator (v7zzc; 28 Nov 2026, 21:17 to 21:47, `verify/round24/vc_record.txt`).** Check: "No errors in the program". Run from the Program Catalog from its checked file: the chart, the keys, a tap and a drag of the marker, the Tails page for three kinds of test and for plans, both Find pages, the four examples, the six help pages, a refusal and the end. Every number read from the screens (32 readings) is SciPy's to the decimals shown. Four things about the calculator itself: (1) a `MSGBOX` of 119 characters is shown whole, in four lines; (2) run from the catalog, a returned line of 80 characters is shown whole in four lines, after the program's labeled name; (3) a `CHOOSE`, an `INPUT` or a `MSGBOX` is drawn over the Program Catalog, so a note that a program draws on G0 after a dialog closes also stands over the catalog until the next blit; (4) a marker that follows the finger in a `REPEAT ... MOUSE ... UNTIL` loop kept up with a finger moved 10 pixels every 0.45 s. The t-test's five curves stood 2.9 s after the menu closed, on a PC; a G1 has not been timed.

---

*Free for educational and personal use. © 2026 Roger Metcalf. Written with AI assistance (Anthropic Claude).*''', 'section 16')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='\n').write(s)
if os.path.exists(os.path.join(ROOT, OLD)):
    subprocess.run(['git', 'rm', '-q', OLD], cwd=ROOT, check=True)
print('wrote %s (%d characters); %s removed (git keeps it)' % (NEW, len(s), OLD))
