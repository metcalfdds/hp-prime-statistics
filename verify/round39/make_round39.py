#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_round39.py -- round 39 (30 Nov 2026): four returned lines that the Program Catalog's box cut at five lines.

Run from the Program Catalog, the calculator shows what a program returns in a box of five lines, after the program's
name with its label, and drops the rest without a mark.  Round 38 measured the box (179 pixels of its 14-pixel font shown
whole, 182 broken: tools/msgbox_fit_v1.py's returned_lines()) and ran every program in the harness
(verify/round38/returned_sweep.py), and four programs of programs/ can return a line of more than five lines:

  BayesTree  after two tests: "BayesTree: PPV = 0.954 = 11,638/12,205, NPV = 0.898 (prior 0.572, sens 0.920, spec 0.940),
             after 2 tests from prior 0.055" took six lines, and "from prior 0.055" was lost.
  BurrLab    after a fit: the data set's full name, C, K, S, ln L, AIC, the engine and the time took up to eight lines, and
             everything after S was lost.
  FitCheck   the chi-square fit beside Dixon's test or a binned sample took six or seven lines, and the last test was lost;
             the fit beside a sample and the binomial test took six when the chi-square was 10,000,000 or more.
  TrendTest  with the scores set to 1,2,3... or midranks and the counts edited: six lines, and "edited" was lost.

Each program is built from its ver01 on main by renames (a name, matched whole and in its exact case, must stand exactly
as many times as listed, or the build stops), then by exact replacements (each old text must stand exactly once, or the
build stops), written as programs/<Name>_beta_ver02.txt, and its ver01 is removed (git keeps it).  The renames are the
pairs of names that tools/case_scan_v3.py --strict reports in BayesTree and FitCheck, two names of one file with the
same letters in a different case, which round 35 left in the programs that had run, to change "with each program's next
version" (verify/round35/README.md); the calculator tells such names apart, so nothing runs differently.  The renames
come first, so that the header's entry, which names the old names, keeps them.

verify/verify_round39_returned_v1.py imports make() and the tables below without building anything: T1 builds each
file again in memory and compares it with programs/, and T3 sets every line each program can return, with the widest
numbers that the program allows, as the Program Catalog's box sets it.

    python3 verify/round39/make_round39.py
"""
import io, os, re, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R39_BASE', '6ffccc2')       # main once round 37 (#57) was merged; round 38 changed no program


def old_source(name):
    """the program's ver01, as main had it before this round"""
    old = 'programs/%s_beta_ver01.txt' % name
    s = subprocess.run(['git', 'show', BASE + ':' + old], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    assert s, old
    return s


def rename_pattern(a):
    """a name matched whole (no letter, digit or _ on either side) and in its exact case"""
    return re.compile(r'(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])' % re.escape(a))


def make(name, s):
    """ver02 from ver01's text: the renames, then the exact replacements"""
    reps, renames = PROGRAMS[name]
    for a, b, n, what in renames:
        pat = rename_pattern(a)
        c = len(pat.findall(s))
        if c != n:
            raise SystemExit('BUILD STOPPED: %s, %s: %s stands %d times (wanted %d)' % (name, what, a, c, n))
        s = pat.sub(b, s)
    for a, b, what in reps:
        c = s.count(a)
        if c != 1:
            raise SystemExit('BUILD STOPPED: %s, %s: %d matches (wanted 1): %r' % (name, what, c, a[:70]))
        s = s.replace(a, b)
    return s


def entry(lines):
    """a "What changed" entry of the header: each line a comment of the header's width"""
    return ''.join('// ' + l + '\n' if i == 0 else '//   ' + l + '\n' for i, l in enumerate(lines))


R23 = '// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.'
BOX = ['Run from the Program Catalog, the calculator shows what a program returns in a box of five lines, after the',
       'program\'s name with its label, and drops the rest without a mark (round 38 measured the box: 179 pixels of',
       'its 14-pixel font shown whole, 182 broken; tools/msgbox_fit_v1.py, returned_lines()).']
CASE = ['tools/case_scan_v3.py --strict reports as an error; the calculator tells such names apart, so nothing ran',
        'differently.']
PROGRAMS = {}

# ---------------------------------------------------------------- BayesTree
BT_ENTRY = entry(['beta ver02 (30 Nov 2026): Round 39: THE LINE AFTER TWO TESTS IN FIVE LINES.  ' + BOX[0]] + BOX[1:] + [
    'After two tests BayesTree\'s line gave the PPV with its exact fraction, the NPV, test 2\'s prior, sensitivity and',
    'specificity, and the first prior, and took six lines, so that "from prior 0.055" was lost.  After two tests the',
    'line now gives the PPV and the NPV, the first prior, and test 2\'s sensitivity and specificity, with no exact',
    'fraction ("BayesTree: PPV = 0.954, NPV = 0.898 after 2 tests from prior 0.055 (test 2: sens 0.920, spec',
    '0.940)"), which takes five lines at most; test 2\'s prior is test 1\'s PPV, which the tree shows.  With one test',
    'the line is as before, and takes five lines at most with the widest numbers.  The parameter cbL of bt_Crumb is',
    'cbLs now, because the local variable cBl of bt_ExactView had the same letters in a different case, which',
    CASE[0], CASE[1] + '  No other line changed.'])
BT_OLD = '''  // beta 8d: bt_Eq -- the relation without "=" ("PPV < 0.001")
  RETURN "BayesTree: PPV" + bt_Eq(bt_Cm(bt_fmtp(ppv,3))) + xS + ", NPV" + bt_Eq(bt_Cm(bt_fmtp(npv,3))) +'''
BT_NEW = '''  // beta ver02 (round 39): the Program Catalog's box shows five lines,
  // and after two tests the line below took six, so that "from prior
  // ..." was lost.  After two tests the line gives the PPV and the NPV,
  // the first prior, and test 2's sensitivity and specificity, with no
  // exact fraction; test 2's prior is test 1's PPV, which the tree shows.
  IF btNS > 1 THEN
    RETURN "BayesTree: PPV" + bt_Eq(bt_Cm(bt_fmtp(ppv,3))) + ", NPV" + bt_Eq(bt_Cm(bt_fmtp(npv,3))) +
      " after 2 tests from prior " + bt_Cm(bt_fmtp(prior,3)) + " (test 2: sens " + bt_Cm(bt_fmtp(sens,3)) +
      ", spec " + bt_Cm(bt_fmtp(spec,3)) + ")";
  END;
  // beta 8d: bt_Eq -- the relation without "=" ("PPV < 0.001")
  RETURN "BayesTree: PPV" + bt_Eq(bt_Cm(bt_fmtp(ppv,3))) + xS + ", NPV" + bt_Eq(bt_Cm(bt_fmtp(npv,3))) +'''
PROGRAMS['BayesTree'] = ([
    ('// BAYESTREE - beta ver01\n', '// BAYESTREE - beta ver02\n', 'the title line'),
    (R23, BT_ENTRY + R23, 'the What changed entry'),
    (BT_OLD, BT_NEW, 'the line after two tests'),
], [
    ('cbL', 'cbLs', 2, 'bt_Crumb\'s list of three values, beside bt_ExactView\'s cBl (blue)'),
])

# ---------------------------------------------------------------- BurrLab
BU_ENTRY = entry(['beta ver02 (30 Nov 2026): Round 39: THE RETURNED LINE IN FIVE LINES.  ' + BOX[0]] + BOX[1:] + [
    'After a fit BurrLab\'s line named the data set in full and gave C, K, S, ln L, AIC, the engine and the time,',
    'and took up to eight lines, so that everything after S was lost.  The line now names the data set by its',
    'short name and gives C, K, S and the fit\'s time ("BurrLab: Danish 2,156 binned: Burr XII C = 1.138, K = 1.228,',
    'S = 1.023 (0.6 s)"), and leaves the time out when S is written with more than 11 characters (1,000,000,000 or',
    'more) or the fit took 10,000 seconds or more, so that it takes five lines at most with the widest numbers that a',
    'fit can give (C from 0.0183 to 1,097 and K from 0.000006 to 1,202,604, the edges of the search); ln L and AIC',
    'are BU_LL and BU_AIC in Home, as help page 5 says, and the engine is BU_ENGINE.  No other line changed but the',
    'version on the opening page.'])
BU_OLD = '''  buSum := buName + ": Burr XII C = " + bu_Num(buFC) + ", K = " + bu_Num(buFK) + ", S = " + bu_Num(buFS)
           + ", ln L = " + bu_Cm(bu_Fx(buFLL, 2)) + ", AIC = " + bu_Cm(bu_Fx(buFAIC, 2)) + ", engine: " + BU_ENGINE
           + " (" + bu_Cm(bu_Fx(buTFit, 1)) + " s)";'''
BU_NEW = '''  // beta ver02 (round 39): the Program Catalog's box shows five lines,
  // and the line returned at Quit took up to eight.  It names the data
  // set by its short name and gives C, K, S and the fit's time, and leaves
  // the time out for an S written with more than 11 characters
  // (1,000,000,000 or more) or a fit of 10,000 seconds or more, so that
  // it takes five lines at most; ln L, AIC and the engine are BU_LL,
  // BU_AIC and BU_ENGINE in Home.
  buSum := buShort + ": Burr XII C = " + bu_Num(buFC) + ", K = " + bu_Num(buFK) + ", S = " + bu_Num(buFS);
  IF DIM(bu_Num(buFS)) <= 11 AND buTFit < 10000 THEN buSum := buSum + " (" + bu_Cm(bu_Fx(buTFit, 1)) + " s)"; END;'''
PROGRAMS['BurrLab'] = ([
    ('// BurrLab - beta ver01  (28 Nov 2026) -- the credits in the words of what was done.\n',
     '// BurrLab - beta ver02  (30 Nov 2026) -- the returned line in the Program Catalog\'s box.\n', 'the title line'),
    (R23, BU_ENTRY + R23, 'the What changed entry'),
    (BU_OLD, BU_NEW, 'the line returned after a fit'),
    ('bu_Frame("BurrLab beta ver01: the long right tail")', 'bu_Frame("BurrLab beta ver02: the long right tail")', 'the version on the page'),
], [])

# ---------------------------------------------------------------- FitCheck
FC_ENTRY = entry(['beta ver02 (30 Nov 2026): Round 39: THE RETURNED LINE IN FIVE LINES.  ' + BOX[0]] + BOX[1:] + [
    'With the chi-square fit beside Dixon\'s test or a binned sample, FitCheck\'s line took six or seven lines, and the',
    'last test was lost; with the fit, a sample and the binomial test it took six when the chi-square was 10,000,000',
    'or more.  In those cases the line now gives each test\'s p-value alone ("FitCheck: χ² fit p = 0.1234;',
    'Shapiro-Wilk p = 0.0978; Dixon p = 0.0456 (either end); binomial p < 0.0001"), which takes five lines at most,',
    'and the numbers are in Home (FC_X2, FC_DF, FC_W, FC_R and the rest, which the help\'s page of Home variables',
    'lists); every other line is as before, and takes five lines at most with the widest numbers.  The file-level',
    'variable fcPr (the expected proportions) is fcPrp now, and the parameters lhn of fc_LHyp and fhn and fhk of',
    'fc_Fisher are lhSn, fhSn and fhSk, because each had the same letters as another name of the file in a different',
    'case (fcPR, the plot\'s right edge; lhN, fhN and fhK), which', CASE[0],
    CASE[1] + '  No other line changed but the version on the opening page and two comments that say which',
    'parameter is n and which is k.'])
FC_OLD = '''  IF mnS == "FitCheck:" THEN mnS := "FitCheck: nothing computed"; END;
  RETURN mnS;'''
FC_NEW = '''  // beta ver02 (round 39): the Program Catalog's box shows five lines,
  // and with the chi-square fit beside a sample and Dixon's test, a
  // binned sample or the binomial test, the line above can take six or
  // seven.  Then it gives each test's p-value alone (the fit with no
  // p-value says "no test", as its page does); the numbers are FC_X2,
  // FC_DF, FC_W, FC_R and the rest, in Home.
  IF fcHasF == 1 AND fcHasN == 1 AND (fcBin == 1 OR fcDxOK == 1 OR fcHasT == 1) THEN
    mnS := "FitCheck: " + fcX2S + " fit";
    IF fcDF >= 1 AND fcBad == 0 THEN mnS := mnS + " " + fc_PStr(fcP); ELSE mnS := mnS + ": no test"; END;
    IF fcBin == 0 THEN
      mnS := mnS + "; Shapiro-Wilk " + fc_PStr(fcPW);
      IF fcDxOK == 1 THEN mnS := mnS + "; Dixon " + fc_PStr(MIN(1, 2 * fcDxP)) + " (either end)"; END;
    ELSE
      mnS := mnS + "; binned, skewness " + fc_Cm(fc_Sgn(fcSkw, 3)) + ", excess kurtosis " + fc_Cm(fc_Sgn(fcKur, 3));
    END;
    IF fcHasT == 1 THEN mnS := mnS + "; binomial " + fc_PStr(fcTp2); END;
  END;
  IF mnS == "FitCheck:" THEN mnS := "FitCheck: nothing computed"; END;
  RETURN mnS;'''
PROGRAMS['FitCheck'] = ([
    ('// FITCHECK - beta ver01  (28 Nov 2026)\n', '// FITCHECK - beta ver02  (30 Nov 2026)\n', 'the title line'),
    (R23, FC_ENTRY + R23, 'the What changed entry'),
    (FC_OLD, FC_NEW, 'the line returned at Quit'),
    ('fc_Frame("FitCheck - beta ver01")', 'fc_Frame("FitCheck - beta ver02")', 'the version on the page'),
    ('// ln P(j) for the hypergeometric (N, K, n).\n',
     '// ln P(j) for the hypergeometric (N, K, n): lhN is N, lhK is K and lhSn is n.\n', 'which parameter is n (fc_LHyp)'),
    ('// Fisher\'s two-sided p for k marked among n drawn: fcFshP, and its log\n',
     '// Fisher\'s two-sided p for k marked (fhSk) among n drawn (fhSn): fcFshP, and its log\n',
     'which parameters are k and n (fc_Fisher)'),
], [
    ('fcPr', 'fcPrp', 6, 'the expected proportions, beside fcPR (the plot\'s right edge)'),
    ('lhn', 'lhSn', 5, 'fc_LHyp\'s n, beside lhN'),
    ('fhn', 'fhSn', 7, 'fc_Fisher\'s n, beside fhN'),
    ('fhk', 'fhSk', 2, 'fc_Fisher\'s k, beside fhK'),
])

# ---------------------------------------------------------------- TrendTest
TR_ENTRY = entry(['beta ver02 (30 Nov 2026): Round 39: THE RETURNED LINE IN FIVE LINES.  ' + BOX[0]] + BOX[1:] + [
    'With the scores set to 1,2,3... or midranks and the counts edited, TrendTest\'s line took six lines, and',
    '"edited" was lost.  The line keeps its form when it fits; with a note about the scores or the counts it leaves',
    'the Pearson chi-square to TR_X2 ("TrendTest: χ² trend = 65.7755, p < 0.0001; scores 1,2,3...; counts edited;',
    'Pearson χ² in TR_X2"), which takes five lines at most with the largest numbers that TrendTest allows (a',
    'level\'s total is at most 99,999).  No other line changed.'])
TR_OLD = '''    IF trScM <> 0 THEN mnS := mnS + "; scores " + trScName(); END;
    IF trEdit == 1 THEN mnS := mnS + "; counts edited"; END;
    RETURN mnS;'''
TR_NEW = '''    // beta ver02 (round 39): the Program Catalog's box shows five lines,
    // and with a note about the scores or the counts the line above took
    // six.  With a note, the line leaves the Pearson chi-square to TR_X2,
    // so that it fits with the largest numbers (a level's total is at most
    // 99,999).
    IF trScM <> 0 OR trEdit == 1 THEN
      mnS := "TrendTest: χ² trend = " + trCm(trFx(trX2T, 4)) + ", " + trCm(trPStr(trPT));
      IF trScM <> 0 THEN mnS := mnS + "; scores " + trScName(); END;
      IF trEdit == 1 THEN mnS := mnS + "; counts edited"; END;
      mnS := mnS + "; Pearson χ² in TR_X2";
    END;
    RETURN mnS;'''
PROGRAMS['TrendTest'] = ([
    ('// TRENDTEST - beta ver01\n', '// TRENDTEST - beta ver02\n', 'the title line'),
    (R23, TR_ENTRY + R23, 'the What changed entry'),
    (TR_OLD, TR_NEW, 'the line returned at Quit'),
], [])


if __name__ == '__main__':
    for name in PROGRAMS:
        s = make(name, old_source(name))
        new = 'programs/%s_beta_ver02.txt' % name
        io.open(os.path.join(ROOT, new), 'w', encoding='utf-8', newline='\n').write(s)
        old = os.path.join(ROOT, 'programs/%s_beta_ver01.txt' % name)
        if os.path.exists(old):
            os.remove(old)
        print('wrote %s (%d lines)' % (new, s.count('\n') + 1))
