"""fix_a.py: StudRange ver05, AnovaLab ver06, TDist3D ver05, StatDist ver05 (round 126)"""
from pk import *
# ---------------- StudRange
S = Prg('StudRange', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 126: A CRITICAL VALUE THAT WAS WRONG.  With about 36 means or more q crit and the HSD
//   could be far too large (alpha = .01, k = 40, df = 120: 7.0748, true 6.3156).  The MicroPython engine looked for
//   the answer with a secant line that could leave it and not come back, and after 30 rounds it gave its last guess
//   without a word.  The new search keeps the answer between two values.  Up to 34 means nothing was found wrong.
//   - MORE THAN 10 MEANS: both use twice the intervals, so its four decimals are right (alpha = .001,
//     k = 100, df = 60 was off by 0.0002; k = 100, df = 4 by 0.1), and so are the five of a p-value (k = 100 could be
//     off by 0.00001).  It takes about three times as long.
//   - THE SIMULATION starts from the clock.  The calculator's MicroPython starts every day with the same random
//     numbers, so a class that had just switched on could all get the same samples.
''')
i = S.t.index('def qsolve(k, v, target, no, ni):'); j = S.t.index('def qcrit(k, v, alpha):')
S.t = S.t[:i] + '''def qsolve(k, v, target, no, ni):
    # Solve scdf(q) = target.  The root is kept between a, where F is
    # too small, and b, where F is large enough.  The next q comes from
    # a line through g = ln(1 - F) - ln(1 - target), which is nearly
    # straight; an end that stays twice counts half (the Illinois rule).
    # Until beta ver04 a secant without a bracket did this; with about
    # 36 means or more it could leave the root and not come back.
    lt = log(1.0 - target)
    a = 0.0
    ga = -lt
    b = 0.0
    gb = 0.0
    side = 0
    q = 2.0 + 0.5 * pow(k, 0.6) * (1.0 + 4.0 / max(v, 1.0))
    j = 0
    while j < 60:
        f = scdf(q, k, v, no, ni)
        if abs(f - target) < 1e-9:
            break
        g = log(max(1.0 - f, 1e-15)) - lt
        if f < target:
            a = q
            ga = g
            if side == 1:
                gb = 0.5 * gb
            side = 1
        else:
            b = q
            gb = g
            if side == 2:
                ga = 0.5 * ga
            side = 2
        if b == 0.0:
            q = q * 1.5
        else:
            c = a + (b - a) * ga / (ga - gb)
            if b - a < 5e-6 or abs(c - q) < 1e-7:
                q = c
                break
            q = c
        j += 1
    return q

''' + S.t[j:]
r('''def qcrit(k, v, alpha):
    return qsolve(k, v, 1.0 - alpha, 64, 96)
''', '''def grid(k):
    # beta ver05: finer grids for more than 10 means
    if k <= 10:
        return 64, 96
    return 128, 192

def qcrit(k, v, alpha):
    no, ni = grid(k)
    if v < 4.0:
        no = 64      # outer2 takes four times as many there already
    return qsolve(k, v, 1.0 - alpha, no, ni)
''')
r('''        p = 1.0 - scdf(num("SR_Q"), k, v)
''', '''        no, ni = grid(k)
        p = 1.0 - scdf(num("SR_Q"), k, v, no, ni)
''')
r('''    from urandom import random as rnd
    df = k * (m - 1)
''', '''    from urandom import random as rnd
    # beta ver05: start from the clock (milliseconds); without it the
    # first numbers after the calculator is started are always the same
    try:
        from urandom import seed
        seed(1 + int(round(num("TICKS"))) % 1000000007)
    except Exception:
        pass
    df = k * (m - 1)
''')
r('// qcrit) are StudRangePy beta 14c\'s, pasted whole and unchanged --', '// qcrit) are StudRangePy beta 14c\'s, pasted whole; qsolve is new in beta ver05 --')
r('"  about 1.5 s on a G2)",', '"  about 1.5 s on a G2, more for k > 10)",')
S.save()
# ---------------- AnovaLab
A = Prg('AnovaLab', 5); r = A.r
A.head('''// beta ver06 (22 Dec 2026): Round 126: "TUKEY P FOR THIS PAIR" SHOWED ANOTHER p.  The Tukey p was worked out, but
//   the page came back with the method it had before, so the Holm p stood there (Beautiful and Average: 0.6601; the
//   Tukey p is 0.8985).  The page now changes to Tukey, as "Tukey p for every pair" always did.  No formula changed.
''')
r('''  IF avPTk(t1R) >= 0 THEN RETURN 0; END;
  av_PrgPage(''', '''  // beta ver06: the page shows Tukey's p from here on, not the p of the
  // method it had; q crit is not asked for on top of it (Method does that)
  IF avPTk(t1R) >= 0 THEN avMeth := 1; av_T1Qc(); RETURN 0; END;
  av_PrgPage(''')
r('''  IF avStop == 0 THEN avPTk(t1R) := MAX(0, 1 - t1F); END;
  av_KDrain();
  RETURN 0;
END;
''', '''  IF avStop == 0 THEN avPTk(t1R) := MAX(0, 1 - t1F); avMeth := 1; av_T1Qc(); END;
  av_KDrain();
  RETURN 0;
END;
''')
r('''// Tukey-Kramer p for ONE pair (the Dots page's pair): one CDF.
''', '''// beta ver06: the Dots page opens without asking for q crit
av_T1Qc()
BEGIN
  IF avQc == -1 THEN avQc := -2; END;
END;

// Tukey-Kramer p for ONE pair (the Dots page's pair): one CDF.
''')
r('av_Band("AnovaLab - beta ver05");', 'av_Band("AnovaLab - beta ver06");')
A.t = A.t.replace('// ANOVALAB - beta ver04  (22 Dec 2026)', '// ANOVALAB - beta ver06  (22 Dec 2026)')
A.save()
# ---------------- TDist3D
D = Prg('TDist3D', 4); r = D.r
D.head('''// beta ver05 (22 Dec 2026): Round 126: FEWER THAN 1 DEGREE OF FREEDOM stopped the program ("Error: Invalid input"),
//   though it offers 0.5 itself: the calculator's STUDENT_CDF and STUDENT_ICDF take 1 or more.  Below 1 the program
//   now works out the two numbers itself (t crit 164.558 at 0.5).  Found on the Virtual Calculator.
''')
r('''// The slice: the row nu = nu0 at 49 values of t, its peak, its
''', '''// beta ver05: P(T > tlT) for the slice's nu and tlT of 2 or more.  The
// calculator's own function takes 1 degree of freedom or more; below 1
// this is half the incomplete beta I_x(nu/2, 1/2), x = nu/(nu + t^2), by
// its series, whose terms fall at least as fast as 0.2^n here.  B(nu/2,
// 1/2) comes from the peak: f(0) = 1/(sqrt(nu) B).
tdTail(tlT)
BEGIN
  LOCAL tlX, tlA, tlS, tlM, tlN;
  IF tdNu >= 1 THEN RETURN STUDENT_CDF(tdNu, -tlT); END;
  tlX := tdNu / (tdNu + tlT^2); tlA := tdNu / 2;
  tlS := 1 / tlA; tlM := 1; tlN := 0;
  WHILE tlM > 1E-13 DO
    tlM := tlM * (tlN + 0.5) / (tlN + 1) * tlX;
    tlN := tlN + 1;
    tlS := tlS + tlM / (tlA + tlN);
  END;
  RETURN 0.5 * tlX^tlA * tlS * SQRT(tdNu) * tdSPk;
END;

// beta ver05: the t with 2.5 % above it.  Below 1 degree of freedom by
// halving on the logarithm of t: it lies between 12.7 (nu = 1) and 164.6
// (nu = 0.5).
tdCrit()
BEGIN
  LOCAL crA, crB, crM, crI;
  // the mirrored form: never ICDF(1 - alpha) (Lessons Learned s3)
  IF tdNu >= 1 THEN RETURN -STUDENT_ICDF(tdNu, 0.025); END;
  crA := LN(12); crB := LN(170);
  FOR crI FROM 1 TO 36 DO
    crM := (crA + crB) / 2;
    IF tdTail(EXP(crM)) > 0.025 THEN crA := crM; ELSE crB := crM; END;
  END;
  RETURN EXP((crA + crB) / 2);
END;

// The slice: the row nu = nu0 at 49 values of t, its peak, its
''')
r('''  // the mirrored form: never ICDF(1 - alpha) (Lessons Learned s3)
  tdSCr := -STUDENT_ICDF(tdNu, 0.025);
''', '''  tdSCr := tdCrit();
''')
r('  tdSP2 := 2 * STUDENT_CDF(tdNu, -2);', '  tdSP2 := 2 * tdTail(2);')
r('TDist3D beta ver04, December 2026', 'TDist3D beta ver05, December 2026', 2)
D.save()
