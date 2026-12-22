#!/usr/bin/env python3
"""fix_labs.py -- round 107: mends what the Virtual Calculator showed in four of the five Labs of round 104 (the comment of
21 December 2026 on pull request 124), by exact, counted replacements on the files at BASE.  python3 verify/round107/fix_labs.py"""
import os, subprocess
BASE = 'e6c783d'; R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
def do(name, old, new, note, reps):
    f = 'math-theory-claude/%sLab_Claude.txt' % name
    t = subprocess.run(['git', 'show', BASE + ':' + f], cwd=R, capture_output=True, check=True).stdout.decode()
    nl = '\r\n' if '\r\n' in t else '\n'; t = t.replace('\r\n', '\n')
    reps = [('// Version %s, 21 Dec 2026' % old, '// Version %s, 22 Dec 2026, Roger D. Metcalf and Claude:\n%s\n// Version %s, 21 Dec 2026' % (new, note, old), 1),
            ('%sLab version %s, December 2026' % (name, old), '%sLab version %s, December 2026' % (name, new), 1)] + reps
    for a, b, n in reps:
        if t.count(a) != n: raise SystemExit('STOP %s: found %d times, not %d: %r' % (name, t.count(a), n, a[:90]))
        t = t.replace(a, b)
    open(os.path.join(R, f), 'w', encoding='utf-8', newline='').write(t.replace('\n', nl)); print(f, len(reps), 'replacements')
do('PerfectNumber', '1.02', '1.03', '''//   the touch key "Patterns" lost its last letter on the calculator; it is "Pattern" now.
//     8,192 is deficient, and the page said "2.000 times n" beside it; it says "just under
//     2n" now.  The help gives the reasons for the limits.''', [
   ('" ("+PNLFmtD(ratV,3)+" times n)."', '" ("+ratT+")."', 1),
   ('    ratV:=sigV/nVal;\n', '''    ratV:=sigV/nVal;
    ratT:=PNLFmtD(ratV,3)+" times n";
    // 1.99988 is not 2, and 1.00000001 is not 1
    IF ratV<>IP(ratV) AND ROUND(ratV,3)==ROUND(ratV,0) THEN
      IF ratV<ROUND(ratV,0) THEN ratT:="just under "; ELSE ratT:="just over "; END;
      IF ROUND(ratV,0)>1 THEN ratT:=ratT+PNLFmt(ROUND(ratV,0)); END;
      ratT:=ratT+"n";
    END;
''', 1),
   ('  LOCAL ratV, kindC, kindT;\n  LOCAL expT,', '  LOCAL ratV, ratT, kindC, kindT;\n  LOCAL expT,', 1),
   ('    "smaller (deficient).",\n    "",\n', '    "smaller (deficient).",\n    "n stops at 100,000,000: a larger one takes too long.",\n', 1),
   ('    "up. It settles near the gray line, 0.2476.",\n    "",\n', '    "up. It settles near the gray line, 0.2476.",\n    "A list on the calculator holds 10,000 numbers at most.",\n', 1),
   ('    "SD (standard deviation) = how spread out they are."', '    "SD = how spread out they are (it divides by N - 1)."', 1),
   ('    "go around in a loop, or keep growing.",\n    "",\n', '    "go around in a loop, or keep growing. The Lab stops it at",\n    "1,000,000,000, or after 80 steps: more would be slow.",\n', 1),
   ('PNLBar({"Table","Patterns","","","Help","Menu"});', 'PNLBar({"Table","Pattern","","","Help","Menu"});', 1),
   ('    "Patterns shows three things that the first four perfect",', '    "Pattern shows three things that the first four perfect",', 1)])
do('PrimeSpiral', '1.01', '1.02', '''//   the touch key "Formula" lost its last letter on the calculator; it is "Choose" now.
//     Prime-Rich Formulas shows the numbers expected with the digits that give the ratio, and
//     says so when a new formula takes fewer values, to keep them below 100,000,000 (it cut
//     them without a word).  The help says what the prediction leaves out.''', [
   ('about "+PSFmtD(expN,1)+".  Found', 'about "+PSFmtD(expN,IFTE(expN<10,4,IFTE(expN<100,2,1)))+".  Found', 1),
   ('predicts about "+PSFmtD(hlC*expN,1)+".   z = "', 'predicts about "+PSFmtD(hlC*expN,1)+IFTE(hlC*expN>kN," (n too small)","")+".   z = "', 1),
   ('    "1923 formula of Hardy and Littlewood predicts.",\n    "",\n', '    "1923 formula of Hardy and Littlewood predicts, worked out",\n    "with the primes below 2,000. A value below 2 is no prime.",\n', 1),
   ('    "Values: how many values of n to try, up to 1,000.",', '    "Values: how many n to try, up to 1,000. Each answer must",\n    "stay below 100,000,000 (larger ones take too long).",', 1),
   ('    "List: read the answers. Blue is prime. After a gray one,",\n    "the smallest number that divides it. Graph: go back.",', '    "List: the answers, with what divides them. Graph: back.",', 1),
   ('      IF recalc==1 THEN\n        WHILE kN>10', '      IF recalc==1 THEN\n        tk:=kN;\n        WHILE kN>10', 1),
   ('>=100000000 DO kN:=kN-1; END;\n', '>=100000000 DO kN:=kN-1; END;\n        IF kN<tk THEN MSGBOX("The answers must stay below 100,000,000, so this formula gets "+PSFmt(kN)+" values, not "+PSFmt(tk)+"."); END;\n', 1),
   ('PSBar({"Formula","Values","List","","Help","Menu"});', 'PSBar({"Choose","Values","List","","Help","Menu"});', 1),
   ('    "Formula: pick another one, or type your own.",', '    "Choose: pick another formula, or type your own.",', 1)])
do('PrimeRace', '1.02', '1.03', '''//   with Zoom, the label "3s ahead by 4" stood under the red line at the left; it stands at
//     the right now, clear of the line.  Neighbor Pairs says that it leaves out 2 and 5, and
//     when its p is only rough (fewer than 5 pairs expected in a box).  The help says why N
//     stops at 100,000, and what is counted as evidence.''', [
   ('    "are two teams: the 1s (5, 13, 17) and the 3s (3, 7, 11).",\n    "",\n', '    "are two teams: the 1s (5, 13, 17) and the 3s (3, 7, 11).",\n', 1),
   ('    "New: type how far to count, N.",\n    "Log: give the small numbers more room. Linear: go back.",\n    "Zoom', '    "New: type how far to count, N, from 100 to 100,000: a list",\n    "on the calculator has no room for many more primes.",\n    "Log: give the small numbers more room. Linear: go back.",\n    "Zoom', 1),
   ('    "New: type how far to count, N.",\n    "Log: give the small numbers more room. Linear: go back.",\n    "Look', '    "New: type how far to count, N, from 100 to 100,000.",\n    "Log: give the small numbers more room. Linear: go back.",\n    "Look', 1),
   ('    TEXTOUT_P("Pink: a repeat, such as 1 then 1.",4,202,1,RGB(190,0,0));', '    IF expV<5 THEN TEXTOUT_P("(rough: under 5 a cell)",190,186,1,RGB(0,0,150)); END;\n    TEXTOUT_P("Pink: a repeat, such as 1 then 1.",4,202,1,RGB(190,0,0));', 1),
   ('    "evidence that they are not.",\n    "",\n', '    "evidence that they are not: the usual limit.",\n    "",\n', 1),
   ('    TEXTOUT_P("3s ahead by "+PRFmt(topV),8,47,1,RGB(90,90,90));', '    TEXTOUT_P("3s ahead by "+PRFmt(topV),IFTE(zoomOn==1,240,8),47,1,RGB(90,90,90));', 1),
   ('''    "1, column 3 counts primes ending in 1 whose next prime",
    "ends in 3. Pink boxes are repeats: the same digit twice.",
    "",
''', '''    "1, column 3 counts primes ending in 1 whose next prime",
    "ends in 3. Pink boxes are repeats: the same digit twice.",
    "2 and 5 are left out: no other prime ends in 2 or 5.",
''', 1)])
do('TwinPrime', '1.01', '1.02', '''//   Number Grid said "1 twin pairs"; it says "1 twin pair" now.  Count vs Prediction shows
//     the prediction with the digits that give the ratio (N = 10 read 2 / 4.8 = 0.414).
//     Gaps says when two sizes tie for the most common.  The help says why N stops at
//     100,000, that the gap from 2 to 3 is left out, and what the SD divides by.''', [
   ('about "+TPFmtD(hlN,1)+" predicted."', 'about "+TPFmtD(hlN,IFTE(hlN<100,3,IFTE(hlN<1000,2,1)))+" predicted."', 1),
   ('    "the number N. The first line counts them.",\n    "",\n', '    "the number N. The first line counts them. N stops at",\n    "100,000: a list has no room for many more primes.",\n', 1),
   ('    "What to do: Hist shows the bars, Table shows the counts,",\n    "and New changes N.",\n    "",\n    "Words used: the mean is the average gap. The median is the",\n    "middle gap. SD (standard deviation) says how spread out",\n    "the gaps are. A few long gaps pull the mean above the",\n    "median. The mean gap grows about as fast as LN(N), the",\n    "natural logarithm of N, which stands under the bars."', '    "The gap 2 to 3 is left out: all the others are even.",\n    "What to do: Hist shows the bars, Table shows the counts,",\n    "and New changes N.",\n    "Words used: the mean is the average gap. The median is the",\n    "middle gap. SD (standard deviation) says how spread out",\n    "the gaps are (divisor: gaps - 1). A few long gaps pull",\n    "the mean above the median. The mean gap grows about like",\n    "LN(N), the natural logarithm of N, shown under the bars."', 1),
   ('    "A gap of 2 (red) is a twin pair.",\n    "",\n', '    "A gap of 2 (red) is a twin pair.",\n', 1),
   ('      IF TP_Gaps(kk)>bigC THEN bigC:=TP_Gaps(kk); modeK:=kk; END;\n', '      IF TP_Gaps(kk)==bigC THEN tieT:=" and "+TPFmt(2*kk); END;\n      IF TP_Gaps(kk)>bigC THEN bigC:=TP_Gaps(kk); modeK:=kk; tieT:=""; END;\n', 1),
   ('sumSq:=0; bigC:=1; modeK:=1;', 'sumSq:=0; bigC:=0; modeK:=1; tieT:="";', 1),
   ('  LOCAL colX, rowY, pctTxt;', '  LOCAL colX, rowY, pctTxt, tieT;', 1),
   ('Most common gap: "+TPFmt(2*modeK)+" ("', 'Most common gap: "+TPFmt(2*modeK)+tieT+" ("', 1),
   ('+TPFmt(nPr)+" primes,  "+TPFmt(nTw)+" twin pairs",4,20', '+TPFmt(nPr)+IFTE(nPr==1," prime,  "," primes,  ")+TPFmt(nTw)+IFTE(nTw==1," twin pair"," twin pairs"),4,20', 1)])
do('Goldbach', '1.01', '1.02', '''//   the expected number is shown with the digits that give the ratio beside it (n = 8 read
//     1 / 1.6 = 0.64); the comet's expected numbers are read off a smoother table, so the smallest
//     and largest ratios are right to both decimals (4 to 5,000: 0.72, it read 0.71); the
//     help says why n stops at 20,000 and 5,000, and why the mean is for the right half.''', [
   ('expects about "+GDBFmt1(estV)+"', 'expects about "+STRING(estV,2,IFTE(estV<10,3,IFTE(estV<100,2,1)))+"', 1),
   ('them by straight-line interpolation (within 0.2% of the exact value).', 'them by straight-line interpolation, after a division by n, which leaves a\n        // flatter curve (within 0.05% of the exact value in the right half).', 1),
   ('jVal:=jyL(ti+1)+(jyL(ti+2)-jyL(ti+1))*(tt-ti);', 'jVal:=nn*(jyL(ti+1)/jxL(ti+1)+(jyL(ti+2)/jxL(ti+2)-jyL(ti+1)/jxL(ti+1))*(tt-ti));', 1),
   ('    "Pairs: read the pairs as a list.",\n    "",\n', '    "Pairs: read the pairs as a list.",\n    "The Lab\'s table of primes ends at 20,000.",\n', 1),
   ('    "Its mean is for the right half of the picture; the",\n    "smallest and largest ratios there are in brackets.",\n    "Comet: go back. New: type a range, from 4 to 5,000."', '    "The mean, and the smallest and largest ratio in brackets,",\n    "are for the right half: the formula is for large n.",\n    "New: a range from 4 to 5,000; more would be slow."', 1)])
