#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzd.py -- round 25 (28 Nov 2026, late night): Lessons Learned v7zzd from v7zzc, by exact replacements (each
old text must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzd" block at the top; in
section 3 the Beta curve from the F commands and an end that the formula gives exactly; in section 11 the chance that one
proportion is larger than another; in section 14 rule 45; in section 15 BayesLab on the candidates' line; in section 16
what the Virtual Calculator showed of BayesLab and of the F probe.  Then it removes v7zzc (git keeps it).

Run from the repository's root:   python3 verify/round25/make_ll_v7zzd.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'docs/lessons-learned_v7zzc.md', 'docs/lessons-learned_v7zzd.md'
s = subprocess.run(['git', 'show', 'origin/main:' + OLD], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
assert s, OLD


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1: sys.exit('BUILD STOPPED: %s: %d matches (wanted 1)' % (what, c))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zzc · 28 November 2026, night, the first candidate: a noncentral t in two forms, a tail walked out from the mode, and a reference that can fail too (v7zzb ',
    '*Roger Metcalf & Claude · v7zzd · 28 November 2026, late night, the second candidate: the Beta curve from the Prime\'s own F commands, and an end that the formula gives exactly '
    '(v7zzc 28 November 2026, night, the first candidate: a noncentral t in two forms, a tail walked out from the mode, and a reference that can fail too; v7zzb ', 'the title line')

rep('**What changed in v7zzc** (28 Nov 2026, night; round 24, `verify/round24/README.md`: the first candidate, OCLab beta ver01, operating characteristic curves and power curves):',
    '''**What changed in v7zzd** (28 Nov 2026, late night; round 25, `verify/round25/README.md`: the second candidate, BayesLab beta ver01, a prior, the data and the posterior for a proportion, for a mean and for two proportions):

- **The Beta curve from the Prime's own F commands** (§3, §11). If F has (2a, 2b) degrees of freedom, a F / (b + a F) follows Beta(a, b). So the chance below p is `FISHER_CDF(2a, 2b, b p / (a (1 − p)))`, the chance above p is `FISHER_CDF(2b, 2a, a (1 − p) / (b p))`, which is the LOWER tail of the mirror image and never 1 minus the other tail, a quantile is a f / (b + a f) with f = `FISHER_ICDF(2a, 2b, q)`, and the height at the curve's mean is `FISHER(2a, 2b, 1)` (a + b)² / (a b). A probe on the Virtual Calculator (`diagnostics/FProbe_beta1b.txt`, 28 Nov 2026, 22:22) put 362 tails at 181 points from 0.0000001 to 0.9999999, 15 pairs of a and b up to 10,500, beside SciPy: the largest relative error was 4.3E−7, on a tail of 1.2E−93; the quantiles agreed to 1.9E−12 and the heights to 1.0E−8, and no call raised an error. No log-gamma and no continued fraction are needed. Because the F commands refuse a df that is not whole (§3), a and b must be whole numbers or end in .5, and BayesLab's form says so in its refusal; for any other a and b there is StatDist's `st_betaI`.
- **The chance that one proportion is larger than another, from two Beta curves** (§11; BayesLab's `byPgt`). It is the average, over the sharper curve (the larger a + b), of the other curve's tail. In the angle t, with p = sin²t, a Beta curve is close to a normal curve with a standard deviation of 1/(2√(a + b)), so the range is found by walking out from the top in quarter steps of that until the curve's logarithm has fallen by 34, and 32 Gauss–Legendre nodes across it give 7 digits: 784 pairs from Beta(0.5, 0.5) to Beta(10,500, 500) agreed with QUADPACK to 9.6E−8. The nodes' weights are divided by their own sum, so the curve's constant is never needed. In p itself the first prototype was wrong by 0.012 for shapes below 1, and in t a shape of 0.7 still gave 2.4E−5, which is one more reason for the steps of 0.5.
- **An end that the formula gives exactly is set exactly** (§3). Wilson's interval for 1 success in 1 trial ends at exactly 1 by the algebra. On the Virtual Calculator it came out a hair below 1, and the interval, whose count of decimals follows how near its ends are to 0 and 1, was printed as "0.206549 to 1.000000" (`verify/round25/vc_first_file/`). The harness, at 16 digits, gave exactly 1 and could not show it. A value that is 0 or 1 by the logic of the problem (no failure, no success) is set to 0 or 1, as a chance that is 0 or 1 by logic already is (`ocP`, `byP`).
- **The library has nothing Bayesian, and the CAS has the Beta curve** (§9b). A search of D:\\HP-Prime for posterior, credible, conjugate, Bayes and beta-binomial found only the fleet's own BayesTree, ErrorRate, ExhibitLab and DNAMixLR. `statistic.zip` works the Beta curve out by a CAS integral, and the CAS has had `betad`, `betad_cdf` and `betad_icdf` since firmware 7820 (its page says so; hp-prime-kit lists them as CAS commands). The fleet keeps its numbers out of the CAS (§9b, rule 9), and the F commands make that easy here.
- **On the Virtual Calculator** (§16; 2.4.2, 28 Nov 2026): the text that `vcdrive.norm` gives a tour script has no punctuation and no spaces, so a tour's check string is written that way ("Beta7535" for "Beta(7.5, 3.5)"); the first tour stopped on such a check while the screen was right. Comparing two proportions (32 nodes, 64 calls of `FISHER_CDF`) took 2.6 to 2.8 s from the pick in the menu to the settled chart, on a PC; a G1 has not been timed.
- **A ladder of nice numbers must step from a value that is not on it** (§6). OCLab's `ocStep`, given a half-width of 8 (which its automatic window can choose), goes down to 2 and skips 5. BayesLab's `byStep` compares with each step of the ladder and goes to the next one below (8 to 5) or above (8 to 10). OCLab's next version takes the same routine.

**What changed in v7zzc** (28 Nov 2026, night; round 24, `verify/round24/README.md`: the first candidate, OCLab beta ver01, operating characteristic curves and power curves):''', 'the block at the top')

rep('For a fractional chi-square or F df use your own incomplete gamma or beta (StatDist v2.7b\'s `st_gammaP` / `st_betaI`).',
    'For a fractional chi-square or F df use your own incomplete gamma or beta (StatDist v2.7b\'s `st_gammaP` / `st_betaI`).\n'
    '- **The Beta curve, for whole and half shapes, comes from the F commands** (v7zzd; FProbe beta 1b, Virtual Calculator 2.4.2, 28 Nov 2026). '
    'With F on (2a, 2b) df, a F / (b + a F) follows Beta(a, b): the chance below p is `FISHER_CDF(2a, 2b, b p / (a (1 − p)))`, the chance above p is `FISHER_CDF(2b, 2a, a (1 − p) / (b p))`, '
    'a quantile is a f / (b + a f) with f = `FISHER_ICDF(2a, 2b, q)`, and the height at the mean is `FISHER(2a, 2b, 1)` (a + b)² / (a b). Tails to 4.3E−7 relative down to 1E−93, quantiles to 1.9E−12, '
    'df up to 21,001, and no error raised at p = 0.0000001 or 0.9999999 (BayesLab).\n'
    '- **A value that is 0 or 1 by the logic of the problem is set, not worked out** (v7zzd). Wilson\'s upper limit for k = n is exactly 1 by the algebra, and on the Virtual Calculator it came out a hair below 1, '
    'so a format that gives more decimals near the ends printed it as 1.000000. The harness, at 16 digits, cannot show this; set the end with `IF k == n THEN hi := 1; END;`.', 'section 3')

rep('- **A discrete tail from the mode outward** (v7zzc; `ocHyp`).',
    '- **The chance that one Beta proportion exceeds another** (v7zzd; `byPgt`). Average the other curve\'s tail over the sharper curve (larger a + b), in the angle t with p = sin²t, where the curve is '
    'close to normal with SD 1/(2√(a + b)); walk out in quarter steps of that until the logarithm has fallen by 34; 32 Gauss–Legendre nodes; divide the weights by their sum. 784 pairs: within 9.6E−8 of QUADPACK. '
    'Both chances are made and printed, side by side.\n'
    '- **A discrete tail from the mode outward** (v7zzc; `ocHyp`).', 'section 11')

i = s.index('44. **Run `tools/case_scan_v1.py` on a new program** (v7zzc).')
j = s.index('\n', i)
s = s[:j] + '''

45. **What the harness cannot see, a tour of the Virtual Calculator reads off the screen** (v7zzd). The harness counts in 16 digits, and BayesLab's 84 checks passed while the calculator printed a Wilson interval with six decimals, because a 1 came out a hair below 1 in 12 digits. Read every number on a candidate's screens after the tour (`verify/round25/vc_numbers.py`), and look at the pictures, not only at the tour's own checks.''' + s[j:]

rep('**Candidates** (v7zzc, round 24, 28 Nov 2026): **OCLab beta ver01** stands in `candidates/`, not in the table below: OC curves and power curves for a test of a mean (z, or t by the noncentral t) and for a sampling plan (one lot or an endless process), with every tail area side by side. PC harness (94 checks, the sweep of every df, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. BayesLab, RegressLab, SampleLab and DescribeLab are to follow it there.',
    '**Candidates** (v7zzc, round 24, 28 Nov 2026; v7zzd, round 25): **OCLab beta ver01** stands in `candidates/`, not in the table below: OC curves and power curves for a test of a mean (z, or t by the noncentral t) and for a sampling plan (one lot or an endless process), with every tail area side by side. PC harness (94 checks, the sweep of every df, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. '
    '**BayesLab beta ver01** stands beside it: a prior, the data and the posterior for a proportion (one case at a time), for a mean with σ known, and for two proportions, with a credible interval beside the confidence interval and both tails at a marker; the Beta curve from the F commands. PC harness (84 checks, 1,000 monkey runs) and the Virtual Calculator; not on a G1 or a G2. '
    'RegressLab, SampleLab and DescribeLab are to follow them there.', 'section 15')

rep('The t-test\'s five curves stood 2.9 s after the menu closed, on a PC; a G1 has not been timed.\n',
    '''The t-test's five curves stood 2.9 s after the menu closed, on a PC; a G1 has not been timed.

**BayesLab beta ver01 on the Virtual Calculator (v7zzd; 28 Nov 2026, 22:15 to 23:05, `verify/round25/vc_record.txt`).** First three runs of FProbe (beta 1, 1a and 1b), which settled that the F commands give the Beta curve (§3). Then BayesLab: Check, "No errors in the program" (22:54, and on the final file 23:01), the checked file collected before anything was run; run from the Program Catalog: one case at a time by the buttons and by the Up and Down keys, the marker by key, tap and form, Closer and Wider, the three priors, the three levels, the page Show every number for each study, two refusals and the five examples, the six help pages, and the end. Every number read from the final file's screens (43 lines, `verify/round25/vc_numbers.py`) is SciPy's or statsmodels' to the decimals shown. The first file printed Wilson's interval for 1 of 1 with six decimals (§3), which the harness could not show. Seen about the calculator: the √ and the subscripts ₁ and ₂ render in font 1; a returned line of 62 characters ("BayesLab: a mean, posterior mean 106.00, SD 3.000; see BY_POST") shows whole in the catalog's box, in three lines under the labeled name; a form with one field, given a typed value and Enter, closes and goes on (as `vcdrive` says).
''', 'section 16')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='\n').write(s)
if os.path.exists(os.path.join(ROOT, OLD)):
    subprocess.run(['git', 'rm', '-q', OLD], cwd=ROOT, check=True)
print('wrote %s (%d characters); %s removed (git keeps it)' % (NEW, len(s), OLD))
