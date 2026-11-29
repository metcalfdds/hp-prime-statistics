#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_fprobe.py -- round 25 (28 Nov 2026): writes diagnostics/FProbe_beta1.txt, a probe that asks the calculator's own
FISHER_CDF and FISHER_ICDF for the Beta tails and quantiles that BayesLab needs, and compares each answer with SciPy's
value, which this script writes into the probe.  If X is Beta(a, b), then (X/a)/((1 - X)/b) is F with 2a and 2b df, so
    P(X <= x) = FISHER_CDF(2a, 2b, b x / (a (1 - x)))        the lower tail
    P(X >  x) = FISHER_CDF(2b, 2a, a (1 - x) / (b x))        the upper tail, as the lower tail of the mirror image
    quantile  = a f / (b + a f),  f = FISHER_ICDF(2a, 2b, q)
(the F commands take whole df only, Lessons Learned s3, so a and b are whole or half numbers).  The harness's F commands
ARE SciPy's, so only a calculator can answer this question; the probe is run on the Virtual Calculator.

    python3 verify/round25/make_fprobe.py
"""
import math, os
from scipy import special, stats
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SHAPES = [(0.5, 0.5), (1, 1), (1.5, 1), (8, 14), (0.5, 20.5), (49, 169), (340, 532), (689.5, 183.5), (1, 3000), (1000.5, 1.5),
          (5000.5, 5000.5), (0.5, 10000.5), (10000.5, 0.5), (2500, 7501), (10500, 500.5)]
tails, quants = [], []
for a, b in SHAPES:
    m = a / (a + b); sd = math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1)))
    xs = sorted(set([round(min(1 - 1e-7, max(1e-7, m + k * sd)), 9) for k in (-6, -3, -1, 0, 1, 3, 6)] + [1e-7, 0.001, 0.01, 0.5, 0.99, 0.999, 1 - 1e-7]))      # beta 1b: far from the mean too
    for x in xs:
        tails.append((a, b, x, special.betainc(a, b, x), special.betaincc(a, b, x), stats.beta.pdf(x, a, b)))
    for q in (0.005, 0.025, 0.5, 0.975, 0.995):
        quants.append((a, b, q, stats.beta.ppf(q, a, b)))


def num(v):
    if abs(v) < 1e-300: return '0'            # the Prime reads exponents down to -499; a tail this small is 0 to the probe
    s = '%.13E' % v
    return s.replace('E-0', 'E-').replace('E+0', 'E').replace('E+', 'E')


def lst(name, vals, per=6):
    out = []
    for i in range(0, len(vals), per):
        out.append('  ' + ', '.join(vals[i:i + per]))
    return '  %s := {\n%s};' % (name, ',\n'.join(out))


L = []
L.append('#pragma mode( separator(.,;) integer(h32) )')
L.append('')
L.append('// ============================================================')
L.append('// FPROBE - beta 1b (28 Nov 2026): a diagnostic, not a Statisticle')
L.append('// Does the calculator\'s own FISHER_CDF and FISHER_ICDF give the')
L.append('// Beta tails and quantiles that BayesLab needs?  Each answer is')
L.append('// compared with SciPy\'s value, written in by')
L.append('// verify/round25/make_fprobe.py (%d tails twice, %d quantiles).' % (len(tails), len(quants)))
L.append('// Run FProbe() from the Program Catalog and read the line returned.')
L.append('// FP_T holds the relative error of every tail (lower, upper, lower,')
L.append('// ...), FP_Q the absolute error of every quantile, -1 = an error.')
L.append('// beta 1a: the Beta DENSITY too, as FISHER(2a, 2b, F) b / (a (1-x)^2);')
L.append('// FP_D holds its relative errors.  beta 1b: points far from the mean')
L.append('// too (0.0000001, 0.001, 0.01, 0.5, 0.99, 0.999, 0.9999999), where a')
L.append('// tail or a density can be far below 1E-300: does the command give 0?')
L.append('// (C) 2026 Roger D. Metcalf.  Written with AI assistance (Anthropic')
L.append('// Claude).  Free for educational and personal use.')
L.append('// ============================================================')
L.append('')
L.append('EXPORT FP_T, FP_Q, FP_D;')
L.append('')
L.append('EXPORT FProbe()')
L.append('BEGIN')
L.append('  LOCAL fpA, fpB, fpX, fpL, fpU, fpI;')
L.append('  LOCAL fpG, fpE, fpW, fpV, fpT0, fpN;')
L.append('  LOCAL fpQ, fpR, fpZ, fpY, fpBad, fpK;')
L.append('  LOCAL fpP, fpDW, fpDV, fpF;')
L.append('  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;')
L.append(lst('fpA', [num(2 * t[0]) for t in tails]))
L.append(lst('fpB', [num(2 * t[1]) for t in tails]))
L.append(lst('fpX', [num(t[2]) for t in tails]))
L.append(lst('fpL', [num(t[3]) for t in tails]))
L.append(lst('fpU', [num(t[4]) for t in tails]))
L.append(lst('fpP', [num(t[5]) for t in tails]))
L.append('  FP_T := {}; FP_Q := {}; FP_D := {};')
L.append('  fpDW := 0; fpDV := 0;')
L.append('  fpW := 0; fpV := 0; fpBad := 0;')
L.append('  fpT0 := TICKS;')
L.append('  fpN := SIZE(fpX);')
L.append('  FOR fpI FROM 1 TO fpN DO')
L.append('    // the lower tail, then the upper tail as the mirror image\'s lower tail')
L.append('    fpG := -1;')
L.append('    IFERR fpG := FISHER_CDF(fpA(fpI), fpB(fpI), fpB(fpI) * fpX(fpI) / (fpA(fpI) * (1 - fpX(fpI)))); THEN fpG := -1; END;')
L.append('    fpE := -1;')
L.append('    IF fpG >= 0 AND fpL(fpI) > 1E-200 THEN fpE := ABS(fpG - fpL(fpI)) / fpL(fpI); END;')
L.append('    IF fpG >= 0 AND fpL(fpI) <= 1E-200 THEN fpE := ABS(fpG - fpL(fpI)); END;')
L.append('    IF fpE < 0 THEN fpBad := fpBad + 1; END;')
L.append('    IF fpE > fpW THEN fpW := fpE; fpV := 2 * fpI - 1; END;')
L.append('    FP_T := CONCAT(FP_T, {fpE});')
L.append('    fpG := -1;')
L.append('    IFERR fpG := FISHER_CDF(fpB(fpI), fpA(fpI), fpA(fpI) * (1 - fpX(fpI)) / (fpB(fpI) * fpX(fpI))); THEN fpG := -1; END;')
L.append('    fpE := -1;')
L.append('    IF fpG >= 0 AND fpU(fpI) > 1E-200 THEN fpE := ABS(fpG - fpU(fpI)) / fpU(fpI); END;')
L.append('    IF fpG >= 0 AND fpU(fpI) <= 1E-200 THEN fpE := ABS(fpG - fpU(fpI)); END;')
L.append('    IF fpE < 0 THEN fpBad := fpBad + 1; END;')
L.append('    IF fpE > fpW THEN fpW := fpE; fpV := 2 * fpI; END;')
L.append('    FP_T := CONCAT(FP_T, {fpE});')
L.append('  END;')
L.append('  fpT0 := TICKS - fpT0;')
L.append('  FOR fpI FROM 1 TO fpN DO')
L.append('    // the Beta density from the F density')
L.append('    fpG := -1;')
L.append('    fpF := fpB(fpI) * fpX(fpI) / (fpA(fpI) * (1 - fpX(fpI)));')
L.append('    IFERR fpG := FISHER(fpA(fpI), fpB(fpI), fpF) * fpB(fpI) / (fpA(fpI) * (1 - fpX(fpI)) ^ 2); THEN fpG := -1; END;')
L.append('    fpE := -1;')
L.append('    IF fpG >= 0 AND fpP(fpI) > 1E-200 THEN fpE := ABS(fpG - fpP(fpI)) / fpP(fpI); END;')
L.append('    IF fpG >= 0 AND fpP(fpI) <= 1E-200 THEN fpE := ABS(fpG - fpP(fpI)); END;')
L.append('    IF fpE < 0 THEN fpBad := fpBad + 1; END;')
L.append('    IF fpE > fpDW THEN fpDW := fpE; fpDV := fpI; END;')
L.append('    FP_D := CONCAT(FP_D, {fpE});')
L.append('  END;')
L.append(lst('fpA', [num(2 * t[0]) for t in quants]))
L.append(lst('fpB', [num(2 * t[1]) for t in quants]))
L.append(lst('fpQ', [num(t[2]) for t in quants]))
L.append(lst('fpR', [num(t[3]) for t in quants]))
L.append('  fpZ := 0; fpY := 0;')
L.append('  fpK := TICKS;')
L.append('  FOR fpI FROM 1 TO SIZE(fpQ) DO')
L.append('    fpG := -1;')
L.append('    IFERR fpG := FISHER_ICDF(fpA(fpI), fpB(fpI), fpQ(fpI)); THEN fpG := -1; END;')
L.append('    fpE := -1;')
L.append('    IF fpG >= 0 THEN fpE := ABS(fpA(fpI) * fpG / (fpB(fpI) + fpA(fpI) * fpG) - fpR(fpI)); END;')
L.append('    IF fpE < 0 THEN fpBad := fpBad + 1; END;')
L.append('    IF fpE > fpZ THEN fpZ := fpE; fpY := fpI; END;')
L.append('    FP_Q := CONCAT(FP_Q, {fpE});')
L.append('  END;')
L.append('  fpK := TICKS - fpK;')
L.append('  RETURN "tails " + STRING(fpW, 3, 2) + " #" + STRING(fpV) + ", quant " + STRING(fpZ, 3, 2) + " #" + STRING(fpY) + ", dens " + STRING(fpDW, 3, 2) + " #" + STRING(fpDV) + ", err " + STRING(fpBad) + ", ms " + STRING(fpT0) + " " + STRING(fpK);')
L.append('END;')
open(os.path.join(ROOT, 'diagnostics', 'FProbe_beta1b.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
print('wrote diagnostics/FProbe_beta1b.txt: %d tails (each both ways), %d quantiles' % (len(tails), len(quants)))
