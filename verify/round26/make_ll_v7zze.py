#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zze.py -- round 26 (29 Nov 2026): Lessons Learned v7zze from v7zzd, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zze" block at the top; in section 3
two values for MIN and MAX and powers by repeated products; in section 5 one spelling for two things, the names that the
calculator tells apart by case, and the glyphs that were never measured; in section 10 what the Prime's own apps do for
regression; in section 11 least squares by Householder reflections, a model of 12 digits, and a fit through every point;
in section 14 rule 44 with case_scan_v2 and rule 46; in section 15 RegressLab on the candidates' line; in section 16
what the Virtual Calculator showed of RegressLab.  Then it removes v7zzd (git keeps it).

Run from the repository's root:   python3 verify/round26/make_ll_v7zze.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'docs/lessons-learned_v7zzd.md', 'docs/lessons-learned_v7zze.md'
s = subprocess.run(['git', 'show', 'origin/main:' + OLD], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
assert s, OLD


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1: sys.exit('BUILD STOPPED: %s: %d matches (wanted 1)' % (what, c))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zzd · 28 November 2026, late night, the second candidate: the Beta curve from the Prime\'s own F commands, and an end that the formula gives exactly (v7zzc ',
    '*Roger Metcalf & Claude · v7zze · 29 November 2026, the third candidate: one spelling for two things, an exact reference, and a model of 12 digits '
    '(v7zzd 28 November 2026, late night, the second candidate: the Beta curve from the Prime\'s own F commands, and an end that the formula gives exactly; v7zzc ', 'the title line')

rep('**What changed in v7zzd** (28 Nov 2026, late night; round 25, `verify/round25/README.md`:',
    '''**What changed in v7zze** (29 Nov 2026; round 26, `verify/round26/README.md`: the third candidate, RegressLab beta ver01, multiple and polynomial regression with every coefficient's test, both tails, the two bands, leverage and Cook's distance):

- **One spelling may not stand for two things in one program** (§5, §14 rule 44). RegressLab's first draft had a file-level `rgP`, the number of terms, beside the routine `rgP(v)`, a chance's format, which the build took from BayesLab (`byP`). The harness keeps routines and variables apart, so every run passed, and the gate, `fleet_names_v2` and `case_scan_v1` passed it too: `case_scan_v1` reads no file-level LOCAL line, and two names of one spelling made one entry. It was renamed before the calculator saw it, so what the calculator would have done is not known. `tools/case_scan_v2.py` reports such a pair (SAME-NAME) and a local spelled like a routine or a file-level variable (SHADOW); over the 31 programs, the candidates and the bonus it finds neither.
- **The program's own names are told apart by case on the calculator** (§5). BayesLab has a file-level `byXB`, the x̄ glyph, beside a file-level `byXb`, the sample mean, and its tour of the Virtual Calculator printed the two side by side ("Data: x̄ = 106, n = 25", `verify/round25/vc_record.txt`); four of the 31 programs have a file-level variable beside a routine that differs only in case (ChiTable's `csGRID` and `csGrid`, ErrorRate's `erlCM` and `erlCm`, GaltonBoard's `gbFOOT` and `gbFoot`, TestChooser's `tcHATCH` and `tcHatch`), and the Virtual Calculator Checked all four with no error for the starter pack. The rule that names are equal apart from case binds the built-in names (the G2 found `csC` = `CSC`) and, by the fleet's rule, a name that Home sees (`RL_HL` beside `rl_HL`); `case_scan_v2` keeps v1's reports of those.
- **Where an exact answer is cheap, the reference is exact** (§14 rule 46). statsmodels' least squares with raw powers gave Galileo's quintic (x from 100 to 1,000) R² 0.99698, where the exact answer is 0.99996: the powers reach 10¹⁵, and the matrix is nearly singular in double precision. The normal equations in rational arithmetic (`fractions.Fraction`) take about a second for 40 points and 6 terms, and the verify script compares every fit with them: 267 problems, every coefficient to 5E−12.
- **Least squares by Householder reflections keeps 12 digits enough** (§11). Centre and scale every column, take a curve's powers of that, reflect each column below its diagonal and y with it, and never form (X′X)⁻¹; then the coefficients and their standard errors go back to the data's units through one triangular matrix. RegressLab's arithmetic, written again step for step in Python's decimal module at 12 digits (`verify/round26/decimal12_model.py`), gave 267 problems right to 1E−8 and Galileo's quintic to 1E−9; on the Virtual Calculator 67 lines of numbers from the screens are the exact answer's to the digits shown.
- **A fit through every point is set by the logic of the problem** (§11, as v7zzd's ends of an interval): when the error sum of squares is at most 1E−20 of the total, s, the standard errors and the residuals are 0 and R² is 1, and the pages say that nothing is left to test. On the Virtual Calculator a quadratic through ten squares gave "R² 1.0000, adj R² 1.0000, s 0".
- **What the Prime's own apps do for regression** (§10; the Virtual Calculator, 29 Nov 2026, 00:38): the Inference app's Regression method offers Linear t test, Interval: Slope, Interval: Intercept, Interval: Mean response and Prediction interval, for a straight line only; the Statistics 2Var app fits up to a quartic with no tests; the Spreadsheet's `REGRS` fits up to a quartic with its coefficient of determination; `LSQ` gives the coefficients of several predictors. No app tests the terms of a curve or of several predictors.
- **A program can fill the calculator's lists for a tour** (§16). `diagnostics/RgSeed_beta1.txt` assigns C0 to C9 and D0 to D9 (`C1 := {...}`, as DataLoad does), and RegressLab read them on the Virtual Calculator; a list that holds 1E50 is left out with a sentence, as AnovaLab's are.
- **New data start from the simplest model** (§13). RegressLab's first tour switched the state crime data to a curve after Galileo's cubic and came up as a cubic: a setting carried over from other data is a surprise, and a tour shows it where a check of one path at a time does not.

**What changed in v7zzd** (28 Nov 2026, late night; round 25, `verify/round25/README.md`:''', 'the block at the top')

rep('- **`!=` is a factorial and a test, not "not equal"**',
    '- **One spelling for one thing** (v7zze). A file-level variable and a routine of one spelling in one program (RegressLab\'s first draft: `rgP` beside `rgP(v)`) pass the harness, which keeps routines and variables apart, and passed the gate, `fleet_names_v2` and `case_scan_v1`. Run `tools/case_scan_v2.py` on every new program: it reports that (SAME-NAME) and a local spelled like a routine or a file-level variable (SHADOW). The program\'s own names that differ only in case are told apart by the calculator (BayesLab\'s `byXB` beside `byXb`, and ChiTable\'s `csGRID` beside its routine `csGrid`, on the Virtual Calculator); the built-in names are not (above).\n'
    '- **`!=` is a factorial and a test, not "not equal"**', 'section 5, names')

rep('- **Subscript digits render:** `CHAR(8322)` = subscript 2, paired with `CHAR(956)` = μ for labels like μ₂.',
    '- **Subscript digits render:** `CHAR(8322)` = subscript 2, paired with `CHAR(956)` = μ for labels like μ₂.\n'
    '- **Not measured on the screen, so not used** (v7zze): the superscripts ³ ⁴ ⁵ (179, 8308, 8309), the subscripts ₃ ₄ ₅ (8323 to 8325) and the calculator\'s own small E (7431). RegressLab writes a power as `x^3` and a number as `5.477E−7`, with a plain capital E and the minus sign (8722), both measured.', 'section 5, glyphs')

rep('## 10 · Reaching the built-in apps\n',
    '## 10 · Reaching the built-in apps\n\n'
    '**What the Prime\'s own apps do for regression** (v7zze; the Virtual Calculator, 29 Nov 2026, `verify/round26/inference_regression_types_vc.png`): the Inference app\'s Regression method offers Linear t test, Interval: Slope, Interval: Intercept, Interval: Mean response and Prediction interval, all for a straight line (HP\'s *AP Statistics Summer Institute*, 2015, pages 17 to 19, works the first two); the Statistics 2Var app fits a quadratic, a cubic or a quartic, with no standard errors and no tests; the Spreadsheet\'s `REGRS` fits up to a quartic with its coefficient of determination, and the matrix command `LSQ` gives the coefficients of several predictors (HP Prime User Guide). RegressLab adds the tests of every term of a curve and of several predictors.\n', 'section 10')

rep('## 11 · Numerical methods\n\n',
    '## 11 · Numerical methods\n\n'
    '- **Least squares by Householder reflections** (v7zze; RegressLab\'s `rgFit`). Centre and scale every column (a curve\'s powers are taken of the scaled x), reflect each column below its diagonal and y with it, back-substitute for the coefficients and for the inverse of the triangle R, and take the error and model sums of squares from the reflected y; never form (X′X)⁻¹. The coefficients go back to the data\'s units through a triangular T (binomial coefficients for a curve), and their standard errors through the rows of T R⁻¹; the leverage is ‖R⁻ᵀa‖². A column that keeps less than a millionth of its own length after the columns before it is (nearly) a combination of them, and is refused. In a 12-digit model of the arithmetic (`verify/round26/decimal12_model.py`) 267 problems came out right to 1E−8, Galileo\'s quintic of x near 1,000 among them.\n'
    '- **A fit through every point** (v7zze): when the error sum of squares is at most 1E−20 of the total, set s, the standard errors and the residuals to 0 and R² to 1 by the logic of the problem, rather than print the last digits of nothing.\n'
    '- **MIN and MAX take two values** (HP Prime User Guide: `MAX(value1,value2)`); nest them for three. **Write a whole power by repeated products** (RegressLab\'s `rgPw`), so that v⁰ is 1 for v = 0 too; what the Prime gives for `0^0` has not been measured.\n', 'section 11')

rep('44. **Run `tools/case_scan_v1.py` on a new program** (v7zzc). The gate does not run it, and it is the tool that reports a name spelled like another in a different case: a built-in, another routine, or the program\'s own entry point (`ocLab` beside `OCLab`).',
    '44. **Run `tools/case_scan_v2.py` on a new program** (v7zzc; v2 since v7zze). The gate does not run it, and it is the tool that reports a name spelled like another in a different case (a built-in, another routine, or the program\'s own entry point: `ocLab` beside `OCLab`), and, since v2, one spelling for a routine and a variable of the file (RegressLab\'s first `rgP`) and a local that hides a routine or a file-level variable.', 'rule 44')

i = s.index('45. **What the harness cannot see, a tour of the Virtual Calculator reads off the screen** (v7zzd).')
j = s.index('\n', i)
s = s[:j] + '''

46. **Where an exact answer is cheap, the reference is exact** (v7zze). A reference can fail (rule 43): statsmodels' least squares with raw powers gave Galileo's quintic R² 0.99698, where the exact answer is 0.99996. RegressLab's verify script solves the normal equations in rational arithmetic (`fractions.Fraction`) and compares every fit with them, and uses statsmodels only where it is well conditioned, as a second reference.''' + s[j:]

rep('**Candidates** (v7zzc, round 24, 28 Nov 2026; v7zzd, round 25):', '**Candidates** (v7zzc, round 24, 28 Nov 2026; v7zzd, round 25; v7zze, round 26, 29 Nov 2026):', 'section 15, the candidates')
rep('PC harness (84 checks, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. RegressLab, SampleLab and DescribeLab are to follow them there.',
    'PC harness (84 checks, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. **RegressLab beta ver01**: multiple and polynomial regression, a curve of degree 1 to 5 or up to five predictors from the student\'s lists or three examples, with every coefficient\'s test, both tails, the band for the mean and the band for one y, and residuals, leverage and Cook\'s distance. PC harness (54 checks against an exact answer, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. SampleLab and DescribeLab are to follow them there.', 'section 15, RegressLab')

rep('\n---\n\n*Free for educational and personal use. © 2026 Roger Metcalf. Written with AI assistance (Anthropic Claude).*',
    '\n\n**RegressLab beta ver01 on the Virtual Calculator (v7zze; 29 Nov 2026, 00:20 to 01:02, `verify/round26/vc_record.txt`).** '
    'First `diagnostics/RgSeed_beta1.txt` filled C1 to C9, D1 and D2 by assignment from a program, and RegressLab read them. Three files were Checked ("No errors in the program") and toured: the first found that new data kept the last degree; '
    'the second gave the 59 screens whose numbers were read (`vc_numbers.py`, 67 lines, 0 differ); the final file, which adds one sentence, gave the same screens pixel for pixel, the clock and the catalog\'s column of sizes behind a dialog apart (`vc_same_screens.txt`). '
    'The Model page of a curve, five fits of seven points, took 3.0 to 3.2 s from the tap to the settled page. A `CHOOSE` or a `MSGBOX` opened by a program that was run from the Program Catalog shows the catalog behind it, as BayesLab\'s did. '
    'tesseract reads a list\'s name in its own case ("c5" for "C5") and missed a highlighted menu row, so a tour\'s check string is written for what it reads, and the picture is looked at.'
    '\n\n---\n\n*Free for educational and personal use. © 2026 Roger Metcalf. Written with AI assistance (Anthropic Claude).*', 'section 16')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='\n').write(s)
if os.path.exists(os.path.join(ROOT, OLD)): os.remove(os.path.join(ROOT, OLD))
print('wrote %s (%d lines); removed %s' % (NEW, s.count('\n') + 1, OLD))
