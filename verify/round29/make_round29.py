#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_round29.py -- round 29 (29 Nov 2026): the message boxes that the calculator cut at five lines.

A MSGBOX wraps its own words and shows five lines; a sixth is lost without a mark (Lessons Learned v7zzg, §3;
tools/msgbox_fit_v1.py, tools/prime_facts_v1.py fact 12).  Round 28's sweep of the fleet and the static reading of every
MSGBOX at its widest (verify/round29/msgbox_sweep.py, msgbox_static.py) found four programs whose boxes can need six
lines, and the Virtual Calculator showed two of them cut (verify/round29/vc_before/):

  PowerViz   the box at the end: six lines always, seven with a long n line; it lost "EP_ALPHA EP_DELTA EP_ZCRIT".
  DNAMixLR   the worked example's note with a small theta typed (0.000000025): it lost "the plots.".  (And the note on
             dmThS, which said that every theta below 0.0001 shows two significant digits: one below 0.000000001
             shows as 0.000, which the Virtual Calculator's tour of the new box found.)
  AgreeLab   the note of a tap on ICC(2,1) or ICC(3,1) with a large F or many targets (with the Shrout-Fleiss preset,
             ICC(2,1)'s note took five lines on the calculator, its fourth line 225 pixels, the widest yet seen whole).
  BiNorm3D   the timing box once the frame from above takes 1,000 ms or more: it needs six lines, and "sticky." would
             be lost (no frame time has been measured on a G1 or a G2; on the Virtual Calculator a frame takes a few
             milliseconds, so it never showed this box cut).

Each program is built from its ver01 on main by exact replacements (each old text must stand exactly once, or the build
stops), written as programs/<Name>_beta_ver02.txt, and its ver01 is removed (git keeps it).

    python3 verify/round29/make_round29.py
"""
import io, os, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R29_BASE', 'e2f1aae')       # main once round 28 (#47) was merged
H0_NOTE = ''


def build(name, reps):
    old = 'programs/%s_beta_ver01.txt' % name
    s = subprocess.run(['git', 'show', BASE + ':' + old], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    assert s, old
    for a, b, what in reps:
        c = s.count(a)
        if c != 1:
            sys.exit('BUILD STOPPED: %s, %s: %d matches (wanted 1): %r' % (name, what, c, a[:70]))
        s = s.replace(a, b)
    new = 'programs/%s_beta_ver02.txt' % name
    io.open(os.path.join(ROOT, new), 'w', encoding='utf-8', newline='\n').write(s)
    if os.path.exists(os.path.join(ROOT, old)):
        os.remove(os.path.join(ROOT, old))
    print('wrote %s (%d lines); removed %s' % (new, s.count('\n') + 1, old))


def entry(lines):
    """a "What changed" entry of the header: each line a comment of the header's width"""
    return ''.join('// ' + l + '\n' if i == 0 else '//   ' + l + '\n' for i, l in enumerate(lines))


# ---------------------------------------------------------------- PowerViz
PV_ENTRY = entry([
    'beta ver02 (29 Nov 2026): Round 29: THE BOX AT THE END, IN TWO.  A message box wraps its own words and shows',
    'five lines, and drops the rest without a mark.  The box that PowerViz shows when it ends took six lines with any',
    'test (its last line, the names put in Home, wraps in two) and seven when the line of n wraps too, as it does in',
    'tests 2 and 5 as they open (verify/round29, T3c), and the Virtual Calculator showed "Exported: EP_PWR EP_NPG"',
    'and not "EP_ALPHA EP_DELTA EP_ZCRIT" (verify/round29/vc_before/).',
    'The result is now one box of five lines, one item a line (the test and its sides; n and alpha; the effect; d or',
    'h; the power and beta), which fits with the longest values a student can give, and the names put in Home are a',
    'second box.  No other line changed.'])
PV_OLD_BOX = ''' // v2.5c: pv_Rel on alpha and POWER, and beta from pv_BetaS (never 1 - PW = 0)
 MSGBOX(pv_TName()+nl+
  pv_Cm(ns5)+"  α"+pv_Rel(pv_Cm(pv_FMTP(AL,3)))+"  "+pv_Cm(STRING(TL,1,0))+"-sided"+nl+
  "effect = "+pv_Cm(pv_FMT(M1v-M0v,4))+"   "+pv_Cm(IFTE(pv_MeanT()==1,"d","h"))+" = "+pv_Cm(pv_FMT(pv_EffSz(),3))+nl+
  "POWER"+pv_Rel(pv_Cm(pv_FMTP(PW,4)))+"   (β"+pv_Rel(pv_Cm(pv_BetaS(4)))+")"+nl+
  "Exported: EP_PWR EP_NPG EP_ALPHA EP_DELTA EP_ZCRIT");
'''
PV_NEW_BOX = ''' // v2.5c: pv_Rel on alpha and POWER, and beta from pv_BetaS (never 1 - PW = 0)
 // beta ver02 (round 29): a message box shows five lines and wraps its
 // words itself, so the result is five lines, one item a line, each
 // short enough for one line with the longest values (n = 5,000 per
 // group, an effect of -20,000.0000, a d of -2,000,000.000), and the names
 // put in Home are a second box.  The one box took six or seven lines,
 // and the calculator dropped the names after EP_NPG.
 MSGBOX(pv_TName()+", "+pv_Cm(STRING(TL,1,0))+"-sided"+nl+
  pv_Cm(ns5)+", α"+pv_Rel(pv_Cm(pv_FMTP(AL,3)))+nl+
  "effect = "+pv_Cm(pv_FMT(M1v-M0v,4))+nl+
  pv_Cm(IFTE(pv_MeanT()==1,"d","h"))+" = "+pv_Cm(pv_FMT(pv_EffSz(),3))+nl+
  "POWER"+pv_Rel(pv_Cm(pv_FMTP(PW,4)))+"   (β"+pv_Rel(pv_Cm(pv_BetaS(4)))+")");
 MSGBOX("PowerViz stored its results in Home as EP_PWR, EP_NPG, EP_ALPHA, EP_DELTA and EP_ZCRIT, for use in other calculations.");
'''
build('PowerViz', [
    ('// POWERVIZ - beta ver01\n', '// POWERVIZ - beta ver02\n', 'the title line'),
    ('// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', PV_ENTRY + '// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', 'the What changed entry'),
    (PV_OLD_BOX, PV_NEW_BOX, 'the box at the end'),
])

# ---------------------------------------------------------------- DNAMixLR
DM_ENTRY = entry([
    'beta ver02 (29 Nov 2026): Round 29: THE WORKED EXAMPLE\'S NOTE IN FIVE LINES.  A message box wraps its own',
    'words and shows five lines, and drops the rest without a mark.  With a small theta typed (0.000000025), the',
    'note that Load the worked example shows took six lines, and the Virtual Calculator showed it without "the',
    'plots." (verify/round29/vc_before/).  Its last sentence, "Now see Results and the plots.", is now a clause,',
    '"..., as Results shows.", and the note takes five lines at most with the longest theta it can show, which has',
    'ten decimals (0.0000000099).  The note on dmThS now says too that a theta below 0.000000001 shows as 0.000.',
    'No other line changed.'])
DM_THS = '''// beta ver02: a theta less than 0.000000001 from a whole thousandth
// shows as that thousandth (the first test below), so a theta below
// 0.000000001 shows as 0.000, and the longest form has ten decimals
// (0.0000000099).
'''
build('DNAMixLR', [
    ('// DNAMIXLR - beta ver01\n', '// DNAMIXLR - beta ver02\n', 'the title line'),
    ('// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', DM_ENTRY + '// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', 'the What changed entry'),
    ('.  Locus 1: victim 12/13, suspect 14/15, mixture 12,13,14,15.  Now see Results and the plots.");',
     '.  Locus 1: victim 12/13, suspect 14/15, mixture 12,13,14,15, as Results shows.");', 'the worked example\'s note'),
    ('// before STRING, so the fixed form always holds.\ndmThS(tsV)\n',
     '// before STRING, so the fixed form always holds.\n' + DM_THS + 'dmThS(tsV)\n', 'the note on dmThS'),
])

# ---------------------------------------------------------------- AgreeLab
AG_ENTRY = entry([
    'beta ver02 (29 Nov 2026): Round 29: AN ICC\'S NOTE IN TWO BOXES.  A message box wraps its own words and shows',
    'five lines, and drops the rest without a mark.  A tap on an ICC\'s row showed what the ICC measures and its',
    'F-test in one box.  For ICC(2,1) with Shrout and Fleiss\'s judges that took five lines on the Virtual',
    'Calculator, its fourth line 225 pixels wide, and with a larger F it needs six (F = 123.45 on 5 and 15 df, or',
    'F = 245.67 on 29 and 87 df), so that "0)." would be lost; ICC(3,1) needs six with a far larger F and more',
    'targets (verify/round29, T5b).  The description is now one box (ag_IWhat) and the F-test a second (ag_ITest,',
    'new), in whole sentences: "The F-test of H0: ICC = 0 gives F = 11.03 on 5 and 15 df, p = 0.0001."; "Here the',
    'ICC is undefined, because its denominator is 0."; "Here F is infinite, because its denominator, a mean square,',
    'is 0."  No other line changed.'])
AG_OLD = '''ag_IWhat(iwR)
BEGIN
  LOCAL iwS, iwT;
  iwS := "";'''
AG_NEW = '''ag_IWhat(iwR)
BEGIN
  LOCAL iwS;
  iwS := "";'''
AG_OLD_RET = '''  IF agIDf(iwR) == 0 THEN RETURN iwS + " Here it is undefined (denominator 0)."; END;
  IF agIF(iwR) == -1 THEN RETURN iwS + " F is infinite (its denominator MS is 0)."; END;
  iwT := " F = " + ag_Cm(ag_Fx(agIF(iwR), 2)) + " on " + ag_I(agID1(iwR)) + ", " + ag_I(agID2(iwR)) + " df, " + ag_PE(agIPv(iwR)) + " (" + agH0 + ": ICC = 0).";
  RETURN iwS + iwT;
END;
'''
AG_NEW_RET = '''  RETURN iwS;
END;

// An ICC's F-test (H0: ICC = 0), the second box of a tap on its row.
// beta ver02 (round 29): a box shows five lines, and the description
// and its test together need six for ICC(2,1) with a larger F (F =
// 123.45 on 5 and 15 df), so the test is a box of its own.
ag_ITest(itR)
BEGIN
  IF agIDf(itR) == 0 THEN RETURN "Here the ICC is undefined, because its denominator is 0."; END;
  IF agIF(itR) == -1 THEN RETURN "Here F is infinite, because its denominator, a mean square, is 0."; END;
  RETURN "The F-test of " + agH0 + ": ICC = 0 gives F = " + ag_Cm(ag_Fx(agIF(itR), 2)) + " on " + ag_I(agID1(itR)) + " and " + ag_I(agID2(itR)) + " df, " + ag_PE(agIPv(itR)) + ".";
END;
'''
build('AgreeLab', [
    ('// AGREELAB - beta ver01  (28 Nov 2026)\n', '// AGREELAB - beta ver02  (29 Nov 2026)\n', 'the title line'),
    ('// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', AG_ENTRY + '// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', 'the What changed entry'),
    ('ag_Band("AgreeLab - beta ver01");', 'ag_Band("AgreeLab - beta ver02");', 'the opening page\'s version'),
    (AG_OLD, AG_NEW, 'ag_IWhat\'s locals'),
    (AG_OLD_RET, AG_NEW_RET, 'ag_IWhat\'s end and the new ag_ITest'),
    ('agInfo := ag_ICIs(cvR); ag_Msg(ag_IWhat(cvR)); END;', 'agInfo := ag_ICIs(cvR); ag_Msg(ag_IWhat(cvR)); ag_Msg(ag_ITest(cvR)); END;', 'the tap on an ICC\'s row'),
])

# ---------------------------------------------------------------- BiNorm3D
BN_ENTRY = entry([
    'beta ver02 (29 Nov 2026): Round 29: THE TIMING BOX IN FIVE LINES.  A message box wraps its own words and shows',
    'five lines, and drops the rest without a mark.  The timing box needs six lines once the frame from above takes',
    '1,000 ms or more (verify/round29, T6b), and its last word, "sticky.", would be lost; no frame time has been',
    'measured on a G1 or a G2 yet (on the Virtual Calculator a frame takes a few milliseconds: verify/round29/',
    'vc_after/).  Each time is now a line of its own, and the box takes five lines with times of up to 99,999 ms:',
    '"3-D frame, slice off:", "1,234 ms at 15x15", "1,234 ms at 11x11", "From above, slice on: 1,234 ms", "A drag',
    'feels sticky over 250 ms."  No other line changed.'])
BN_OLD = '''  MSGBOX("3-D frame (slice " + tmS + "): " + bnCm(STRING(tmF, 2, 0)) + " ms at 15" + CHAR(215) + "15, " + bnCm(STRING(tmC, 2, 0)) + " ms at 11" + CHAR(215) + "11." + CHAR(10) + "From above with the slice: " + bnCm(STRING(tmP, 2, 0)) + " ms." + CHAR(10) + "Over about 250 ms a drag feels sticky.");'''
BN_NEW = '''  // beta ver02 (round 29): five lines, one time a line, because a box
  // shows five lines and wraps its words itself: once the frame from
  // above took 1,000 ms or more, the old box needed six.
  MSGBOX("3-D frame, slice " + tmS + ":" + CHAR(10) + bnCm(STRING(tmF, 2, 0)) + " ms at 15" + CHAR(215) + "15" + CHAR(10) + bnCm(STRING(tmC, 2, 0)) + " ms at 11" + CHAR(215) + "11" + CHAR(10) + "From above, slice on: " + bnCm(STRING(tmP, 2, 0)) + " ms" + CHAR(10) + "A drag feels sticky over 250 ms.");'''
build('BiNorm3D', [
    ('// BINORM3D - beta ver01\n', '// BINORM3D - beta ver02\n', 'the title line'),
    ('// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', BN_ENTRY + '// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', 'the What changed entry'),
    (BN_OLD, BN_NEW, 'the timing box'),
])
