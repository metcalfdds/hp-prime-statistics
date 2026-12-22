from pk import *
import re
S = Prg('PowerViz', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 110: the four-point standard (verify/standard/README.md).
//   * "p says whether a gap is likely to be real" is not what a p-value says.  It says how rarely a gap this
//     big turns up when the means are equal, and the page says so now.
//   * A line under the title of the plot says what the power means: "about 57 of 100 such studies reject H0".
//   * Proportions: where n is too small for the normal curve (n p or n (1 - p) below 5) the page says "rough".
//   * A proportion is shown with the decimals it was typed with (0.125 read "0.13").
//   * Dragging the critical line stops at an alpha of 0.2, the end of the ladder, as every form says.
//   * The effect page of two proportions says p1 where it said p0; "per group" only where there are groups.
//   * "Would Levene notice?" tries 100 pairs where it tried 400 (17 s, not 67 s, on a G1); when all of them or
//     none reject, it says "above 0.97" or "below 0.03" and no longer "1.00 +- 0.00".
//   * The plot is drawn in one pass where it took two, about a sixth faster, and with every second column while a
//     finger drags; the whole picture follows when it lifts.
//   * An opening page, a page of words, a page of limits and sources, Quit in the menu, Esc leaves the help.
''')
# ---- geometry, state
r('LOCAL PYT:=38, PYB:=133;', 'LOCAL PYT:=50, PYB:=133;')
r('LOCAL WHLD:=0, N80:=-1, N8K;\n', '''LOCAL WHLD:=0, N80:=-1, N8K;
// beta ver03: DRF is 1 for a quick frame, every second column, while a
// finger drags; DK0, DK1: the column step CY0 and CY1 were filled with
LOCAL DRF:=0, DK0:=1, DK1:=1;
''')
r(' N8K:={0}; N80:=-1; WHLD:=0;\n', ' N8K:={0}; N80:=-1; WHLD:=0;\n DRF:=0; DK0:=1; DK1:=1;\n')
r(''' REPEAT
  waK := GETKEY;
  waM := MOUSE;
  waM1 := waM(1);
 UNTIL waK > -1 OR SIZE(waM1) > 0;
 pv_TDrain();
 REPEAT waK := GETKEY; UNTIL waK == -1;
END;
''', ''' REPEAT
  waK := GETKEY;
  waM := MOUSE;
  waM1 := waM(1);
 UNTIL waK > -1 OR SIZE(waM1) > 0;
 pv_TDrain();
 // beta ver03: the key goes back to the caller, so that Esc can leave the help
 waM := waK;
 REPEAT waK := GETKEY; UNTIL waK == -1;
 RETURN waM;
END;
''')
# ---- what the numbers say
r('''// The alternative, as a readout cell: "μ₁ = 105" or "p₁ = 0.60".
''', '''// beta ver03: a proportion with two decimals, or with as many as were typed (up to 4)
LOCAL pv_PropS(psV)
BEGIN
 IF ABS(psV*100-ROUND(psV*100,0))<0.000001 THEN RETURN STRING(psV,2,2); END;
 IF ABS(psV*1000-ROUND(psV*1000,0))<0.000001 THEN RETURN STRING(psV,2,3); END;
 RETURN STRING(ROUND(psV,4),2,4);
END;

// beta ver03: 1 where the normal curve is a poor picture of a proportion:
// fewer than 5 cases expected on one side
LOCAL pv_Rough(rgN)
BEGIN
 IF pv_MeanT()==1 THEN RETURN 0; END;
 RETURN MIN(rgN*PP0,rgN*(1-PP0),rgN*PP1,rgN*(1-PP1))<4.999999;
END;

// beta ver03: the power in one sentence, under the title of the plot
LOCAL pv_Say()
BEGIN
 LOCAL syA, syB;
 syB:=IFTE(pv_Rough(NN)," Small n: rough.","");
 IF M1v==M0v THEN
  RETURN "No effect: about "+pv_FMT(100*AL,IFTE(FP(100*AL)==0,0,1))+" of 100 studies reject H₀ by luck."+syB;
 END;
 syA:="about "+STRING(ROUND(100*PW,0),1,0);
 IF PW<0.005 THEN syA:="fewer than 1"; END;
 IF PW>=0.995 THEN syA:="more than 99"; END;
 IF DIM(syB)>0 THEN RETURN "If H₁ is true, "+syA+" of 100 studies reject H₀."+syB; END;
 RETURN "If H₁ is true, "+syA+" of 100 such studies reject H₀.";
END;

// The alternative, as a readout cell: "μ₁ = 105" or "p₁ = 0.60".
''')
S.t = S.t.replace('pv_Cm(pv_FMT(PP0,2))', 'pv_PropS(PP0)').replace('pv_Cm(pv_FMT(PP1,2))', 'pv_PropS(PP1)')
r('lbs:=lbs+", p₀ = "+pv_PropS(PP0)', 'lbs:=lbs+IFTE(TT==3,", p₀ = ",", p₁ = ")+pv_PropS(PP0)')
r(' p5s:=pv_Cm(pv_N80S());\n', ' p5s:=pv_Cm(pv_N80S());\n IF N80>0 THEN IF pv_Rough(N80) THEN p5s:=p5s+", rough"; END; END;   // beta ver03\n')
r('"A proportion must be 0.02 to 0.98 (you entered "+pv_Cm(STRING(PP0,2,3))', '"A proportion must be 0.02 to 0.98 (you entered "+pv_Cm(STRING(ROUND(PP0,4),2,4))'); r('"A proportion must be 0.02 to 0.98 (you entered "+pv_Cm(STRING(PP1,2,3))', '"A proportion must be 0.02 to 0.98 (you entered "+pv_Cm(STRING(ROUND(PP1,4),2,4))'); r('"A proportion must be 0.02 to 0.98 (you entered "+pv_Cm(STRING(eev,2,3))', '"A proportion must be 0.02 to 0.98 (you entered "+pv_Cm(STRING(ROUND(eev,4),2,4))')
# ---- the plot: the sentence, the quick frame
r(''' // ----- pv_NiceNum step (computed early''', ''' // ----- beta ver03: what the power means, in a sentence -----
 TEXTOUT_P(pv_Say(),G1,6,30,1,cblk,308);

 // ----- pv_NiceNum step (computed early''')
r(' LOCAL tlS, tlX, tlR, hx0, hx1;', ' LOCAL tlS, tlX, tlR, hx0, hx1, cst;')
r(''' // the ghost copy happens in this frame''', ''' // beta ver03: every second column while a finger drags; a curve filled that
 // way is worked out again for the whole picture
 cst := IFTE(DRF==1,2,1);
 IF DK0>cst THEN nd0:=1; END;
 IF DK1>cst THEN nd1:=1; END;
 // the ghost copy happens in this frame''')
S.cut(' // ----- pass 1: shaded fills, pixel column by pixel column -----', ' // ----- H0 / H1 labels at the curve peaks (from PowerCalc) -----', ''' // ----- one pass: fills, ghost and outlines, pixel column by pixel column -----
 // v2.3: each curve's height is evaluated ONCE per column and kept in CY0
 // (H0) and CY1 (H1), the PIXEL y already clamped to the plot top (element
 // pxx-PXL+1 is column pxx).  beta ver03: the outlines, a pass of their own
 // until now, are drawn here, and the sums for the area labels have a short
 // loop below: a sixth of the statements of a frame are gone.
 IF gcp THEN GHOK:=1; GREQ:=0; END;
 gho:=0;                              // v2.4, the ghost: H1 before the last step
 IF GHOK==1 THEN gho:=pv_Same(GWIN,{XMN,XMX,YSC}); END;
 cxL:=PXL+(XCL-XMN)/span*(PXR-PXL);   // the critical values, in pixels
 cxU:=PXL+(XCU-XMN)/span*(PXR-PXL);
 vx:=span/(PXR-PXL);                  // data units per pixel
 y0:=PYB; y1:=PYB;
 FOR pxx FROM PXL TO PXR STEP cst DO
  cix:=pxx-PXL+1;
  pv0:=y0; pv1:=y1;
  IF nd0 THEN
   y0:=IP(MAX(PYT,PYB-NORMALD(M0v,SE0,XMN+(pxx-PXL)*vx)*YSC));
   CY0(cix):=y0;
  ELSE
   y0:=CY0(cix);                         // cached: no NORMALD
  END;
  IF nd1 THEN
   IF gcp THEN CYG(cix):=CY1(cix); IF cst==2 AND pxx<PXR THEN CYG(cix+1):=CY1(cix+1); END; END;   // the ghost: H1 as it was
   y1:=IP(MAX(PYT,PYB-NORMALD(M1v,SE1,XMN+(pxx-PXL)*vx)*YSC));
   CY1(cix):=y1;
  ELSE
   y1:=CY1(cix);                         // cached: no NORMALD
  END;
  IF pxx<=cxL OR pxx>=cxU THEN
   LINE_P(G1,pxx,y1,pxx,PYB,cpow);       // power under H1
   LINE_P(G1,pxx,y0,pxx,PYB,calp);       // alpha under H0 (on top)
  ELSE
   LINE_P(G1,pxx,y1,pxx,PYB,cbet);       // beta under H1
  END;
  IF cst==2 AND pxx<PXR THEN             // a quick frame: the column beside it is a copy
   IF nd0 THEN CY0(cix+1):=y0; END;
   IF nd1 THEN CY1(cix+1):=y1; END;
   IF pxx<=cxL OR pxx>=cxU THEN
    LINE_P(G1,pxx+1,y1,pxx+1,PYB,cpow);
    LINE_P(G1,pxx+1,y0,pxx+1,PYB,calp);
   ELSE
    LINE_P(G1,pxx+1,y1,pxx+1,PYB,cbet);
   END;
  END;
  IF pxx>PXL THEN
   IF gho THEN LINE_P(G1,pxx-cst,CYG(cix-cst),pxx,CYG(cix),cgho); END;
   LINE_P(G1,pxx-cst,pv0,pxx,y0,cnul);
   LINE_P(G1,pxx-cst,pv1,pxx,y1,calt);
  END;
 END;
 CK0:={M0v,SE0,XMN,XMX,YSC};
 CK1:={M1v,SE1,XMN,XMX,YSC};
 IF nd0 THEN DK0:=cst; END;
 IF nd1 THEN DK1:=cst; END;

 // ----- where the area labels go: every fourth column is enough -----
 FOR pxx FROM PXL TO PXR STEP 4 DO
  y0:=CY0(pxx-PXL+1); y1:=CY1(pxx-PXL+1);
  IF pxx<=cxL OR pxx>=cxU THEN
   // the green that stays visible is H1's band ABOVE H0 (y1 to y0),
   // on H1's side only (the far tail of a 2-sided test is a sliver)
   IF (DIRN>0 AND pxx>=cxU) OR (DIRN<0 AND pxx<=cxL) THEN
    hg:=MAX(0,y0-y1);
    pA:=pA+hg; pX:=pX+pxx*hg; pY:=pY+hg*(y0+y1)/2;
    IF hg>=11 THEN pWd:=pWd+4; END;
   END;
  ELSE
   hg:=PYB-y1;
   bA:=bA+hg; bX:=bX+pxx*hg; bY:=bY+hg*(y1+PYB)/2;
   IF hg>=11 THEN bW:=bW+4; END;
  END;
 END;

''')
r(' LOCAL py0, py1, pv0, pv1, hg, lw;', ' LOCAL pv0, pv1, hg, lw, gho, cxL;'); r(' LOCAL tlS, tlX, tlR, hx0, hx1, cst;', ' LOCAL tlS, tlX, tlR, hx0, hx1, cst;\n LOCAL cxU;'); r(' LOCAL pxx, vx, y0, y1, rej, span;', ' LOCAL pxx, vx, y0, y1, span;')
r('   IF nw==1 THEN pv_Setup(); pv_Draw(); END;   // from the caches', '   IF nw==1 THEN DRF:=1; pv_Setup(); pv_Draw(); DRF:=0; END;   // from the caches, a quick frame')
# ---- the live loop: Quit
r('''  IF rd THEN
   pv_Setup();''', '''  IF rd==2 THEN rd:=0; kk:=4; END;                 // Quit, from the menu
  IF rd THEN
   pv_Setup();''')
r('''    pv_MainMenu();
    pv_Drain();                                    // its Enter is spent
    pv_TDrain();                                   // v2.5i: and a finger on an item
    WFIT:=1; rd:=1;''', '''    rd:=1+pv_MainMenu();                           // 2: Quit
    pv_Drain();                                    // its Enter is spent
    pv_TDrain();                                   // v2.5i: and a finger on an item
    WFIT:=1;''')
r(' IF sl==6 THEN pv_MainMenu(); pv_Drain(); pv_TDrain(); WFIT:=1; END;    // Menu\n RETURN 1;', ' IF sl==6 THEN slQ:=pv_MainMenu(); pv_Drain(); pv_TDrain(); WFIT:=1; END;    // Menu\n RETURN 1+slQ;')
r('LOCAL pv_Soft(sl)\nBEGIN\n', 'LOCAL pv_Soft(sl)\nBEGIN\n LOCAL slQ:=0;                    // beta ver03: 1 = Quit was picked\n')
r('   "Return to plot"});', '   "Return to plot",\n   "Quit"});')
r(' IF msel==10 THEN pv_ShowHelp(); END;\nEND;', ' IF msel==10 THEN pv_ShowHelp(); END;\n RETURN IFTE(msel==12,1,0);\nEND;')
# ---- alpha, hints, forms
r('    na:=MIN(0.5,MAX(0.001,na*TL));', '    na:=MIN(0.2,MAX(0.001,na*TL));           // beta ver03: 0.2, as the forms and the ladder')
r('''HNT:="n = "+pv_Cm(STRING(NN,1,0))+" per group: drag up = larger n";''', '''HNT:="n = "+pv_Cm(STRING(NN,1,0))+IFTE(TT==2 OR TT==4," per group","")+": drag up = larger n";''')
r('"Sample size (≥2)"', '"Sample size, a whole number 2 to 5,000"', 2); r('"Per-group sample size (≥2)"', '"People in each group, 2 to 5,000"', 2)
r('"Group 1 sample size (≥2)","Group 2 sample size (≥2)"', '"Group 1 size, 2 to 5,000","Group 2 size, 0.1 to 10 times group 1"')
r('"Alternative mean","SD, above 0', '"Alternative mean, -10,000 to 10,000","SD, above 0'); r('"Group 2 mean","Common SD, at most 1,000"', '"Group 2 mean, -10,000 to 10,000","SD in both groups, above 0, at most 1,000"')
r('"Group 2 mean","Group 1 SD, at most 1,000","Group 2 SD, at most 1,000"', '"Group 2 mean, -10,000 to 10,000","Group 1 SD, above 0, at most 1,000","Group 2 SD, at most 1,000, 0.01 to 100 times σ₁"')
r('"Null proportion","Alternative proportion"', '"The proportion if H₀ is true, 0.02 to 0.98","The proportion if H₁ is true, 0.02 to 0.98"'); r('"Group 1 proportion","Group 2 proportion"', '"Group 1 proportion, 0.02 to 0.98","Group 2 proportion, 0.02 to 0.98"')
r('eeh:=IFTE(TT==1,"Alternative mean","Group 2 mean");', 'eeh:=IFTE(TT==1,"Alternative mean, -10,000 to 10,000","Group 2 mean, -10,000 to 10,000");')
r(' efs := {MM0,MM1,SG,SG2,NN,AL,PP0,PP1,NN2,KN1};\n', ' efs := {MM0,MM1,SG,SG2,NN,AL,PP0,PP1,NN2,KN1};\n pv_Drain(); pv_TDrain();          // beta ver03: the key or finger that opened the form\n')
r(' IF efok==0 THEN RETURN 0; END;   // Cancel: values untouched\n', ' IF efok==0 THEN RETURN 0; END;   // Cancel: values untouched\n pv_Drain(); pv_TDrain();          // beta ver03: OK must not close the message that may follow\n')
# ---- the formula page: a student's words
r('{"CAS, solved for "+fnl+":"}', '{"Solved for "+fnl+" (by the calculator\'s algebra, the CAS):"}'); r('"(no CAS: the formula as textbooks print it)"', '"The formula, as textbooks print it:"')
r('{"CAS, with "+fs2+":"}', '{"With "+fs2+":"}'); r('{"CAS, with "+fs2+" (z kept exact):"}', '{"With "+fs2+" (z still a letter):"}'); r('{"(no CAS) "+fs2}', '{"With "+fs2+":"}'); r('{"(no CAS line with "+fs2+")"}', '{"With "+fs2+":"}')
r('{"PPL: zα = z("', '{"zα = z("')
r('TEXTOUT_P("any key or tap = back   (CAS: "+pv_Cm(pv_IStr(FCMS))+" ms)",G1,12,226,1,cfot);', 'TEXTOUT_P("any key or tap = back",G1,12,226,1,cfot);')
# ---- Levene
r('  // simulate: 100 to 400 pairs, about 24,000 values in all\n   lps:=MIN(400,MAX(100,IP(24000/lpN)));', '  // simulate: 100 to 400 pairs, about 6,000 values in all (beta ver03: it was\n   // 24,000, about 67 s on a G1 at the starting values; 17 s now)\n   lps:=MIN(400,MAX(100,IP(6000/lpN)));')
r('''  lpc:="Levene (simulated, "+pv_Cm(STRING(pvLvR(2),1,0))+" pairs): "+pv_Cm(pv_FMT(lpp,2))+" ± "+pv_Cm(pv_FMT(lpv,2));
''', '''  lpc:="Levene (simulated, "+pv_Cm(STRING(pvLvR(2),1,0))+" pairs): "+pv_Cm(pv_FMT(lpp,2))+" ± "+pv_Cm(pv_FMT(lpv,2));
  // beta ver03: all or none of the pairs is not "1.00 ± 0.00": with 95 of 100
  // sureness the power is within 3/pairs of that end
  lpe:=3/pvLvR(2);
  IF lpp==1 THEN lpc:="Levene (all "+STRING(pvLvR(2),1,0)+" simulated pairs): above "+pv_FMT(FLOOR(100*(1-lpe))/100,2); END;
  IF lpp==0 THEN lpc:="Levene (none of "+STRING(pvLvR(2),1,0)+" simulated pairs): below "+pv_FMT(CEILING(100*lpe)/100,2); END;
''')
i = S.t.index('  TEXTOUT_P("test flags it in about "+pv_Cm(STRING(lpm,1,0))+" of 100 such studies.",G1,8,43'); j = S.t.index(' END;\n TEXTOUT_P("A non-significant Levene does NOT', i); b = S.t[i:j]
S.t = S.t[:i] + '''  IF lpm>=100 THEN
   // beta ver03: "about 100 of 100", "in the other 0" read as if it were sure
   TEXTOUT_P("test flags it in nearly every such study, so a",G1,8,43,1,cblk);
   TEXTOUT_P("'Levene first' rule would pick Welch's t-test.",G1,8,56,1,cblk);
  ELSE
''' + b.replace('\n  ', '\n   ').replace('  TEXTOUT_P("test flags', '   TEXTOUT_P("test flags', 1).rstrip(' ') + '  END;\n' + S.t[j:]
# ---- the p-value
r(''' TEXTOUT_P("p says whether a gap is likely to be real;",G1,8,182,1,cgrn);
  TEXTOUT_P("d says how big it is. Report both.",G1,8,195,1,cgrn);''', ''' TEXTOUT_P("p says how rarely a gap this big would turn up if the",G1,8,182,1,cgrn);
  TEXTOUT_P("population means were equal; d says how big the gap is.",G1,8,195,1,cgrn);
  TEXTOUT_P("Report both.",G1,8,208,1,cgrn);''')
# ---- help
i = S.t.index('LOCAL pv_ShowHelp()\nBEGIN\n'); j = S.t.index('// ---------------- Enter menu (all extra features live here)'); H = S.t[i:j]
for n in range(1, 8):
    assert H.count('help %d/7:' % n) == 1; H = H.replace('help %d/7:' % n, 'help %d/9:' % n)
H = H.replace(' TEXTOUT_P("LIVE CONTROLS (keys):",G1,12,98,1,cnul);\n', ' TEXTOUT_P("What the words mean: pages 8 and 9.",G1,12,98,1,cnul);\n')
a = ' TEXTOUT_P("LEFT/RIGHT = effect size,  UP/DOWN = n per group",G1,12,30,1,cblk);'; assert H.count(a) == 1
k = H.index(a); e = H.index('any key or tap = next page', k); blk = H[k:e]
blk2 = re.sub(r'G1,12,(\d+),1,', lambda m: 'G1,12,%d,1,' % (int(m[1]) + 13) if int(m[1]) < 200 else m[0], blk) if False else blk
import re
blk2 = re.sub(r'G1,12,(\d+),1,', lambda m: 'G1,12,%d,1,' % (int(m[1]) + 13) if int(m[1]) < 200 else m[0], blk)
H = H[:k] + ' TEXTOUT_P("KEYS ON THE PLOT:",G1,12,30,1,cnul);\n' + blk2 + H[e:]
H = H.replace('UP/DOWN = n per group', 'UP/DOWN = n').replace('  exactly (CAS), then the program puts in the z-values (PPL), giving', '  go in exactly, and last the z-values, giving').replace('  CAS with zα, zβ as symbols, then your σ and means put in', '  CAS (algebra), zα and zβ still letters; then your σ and means').replace('decimal = no CAS: the', 'decimal = it did not: the')
assert H.count(' pv_WaitAny();\n') == 7
H = H.replace(' pv_WaitAny();\n', ' IF pv_WaitAny()==4 THEN RETURN; END;\n').replace('any key or tap = back', 'any key or tap = next page').replace('any key or tap = next page', 'any key or tap = next page, Esc = leave')
def page(title, foot, L, y=30):
    o = [' DIMGROB_P(G1,320,240,cwht);', ' RECT_P(G1,2,2,317,24,cfrm,cfil);', ' TEXTOUT_P("%s",G1,8,6,2,cfrm);' % title]
    for l in L:
        if l is None: y += 4; continue
        o.append(' TEXTOUT_P(%s,G1,12,%d,1,%s,304);' % (l[1], y, l[0])); y += 13
    assert y <= 222, y
    return '\n'.join(o + [' TEXTOUT_P("%s",G1,12,222,1,cfot);' % foot, ' BLIT_P(G0,0,0,G1);']) + '\n'
W = '\n // ---- pages 8 and 9 (beta ver03): the words, the limits, the sources ----\n' + page('PowerViz help 8/9: Words', 'any key or tap = next page, Esc = leave', [
 ('cnul', '"H₀: no difference.  H₁: the difference you typed."'),
 ('ccrt', '"α: how often a study rejects H₀ when H₀ is true."'),
 ('cgry', '"β: how often a study misses the difference when H₁ is true."'),
 ('cgrn', '"Power = 1 − β: how often a study finds it. 0.80 is a usual goal."'),
 ('cgrn', 'N80L+": the smallest n that gives a power of 0.80 or more."'), None,
 ('cblk', '"zcrit: reject H₀ when z is past this value (the dashed line)."'),
 ('cblk', '"1-sided looks for a difference in one direction, 2-sided in"'),
 ('cblk', '"  both, so 2-sided needs more people."'),
 ('cblk', '"SE: how far a sample\'s mean typically is from the real one."'), None,
 ('calt', '"d: the gap between the means, counted in SDs. h: the same idea"'),
 ('calt', '"  for two proportions. 0.2 small, 0.5 medium, 0.8 large (Cohen)."'), None,
 ('cgry', '"t(df): the t-value of a sample with exactly these numbers."')]) + ' IF pv_WaitAny()==4 THEN RETURN; END;\n' + page('PowerViz help 9/9: Limits, sources', 'any key or tap = back       PowerViz beta ver03, December 2026', [
 ('cblk', '"These are z-tests: σ is taken as known. A t-test must estimate"'),
 ('cblk', '"  it, so it has a little less power: with n = 30 and d = 0.33,"'),
 ('cblk', '"  0.555 and not 0.572, and it needs 58 people, not 56."'),
 ('ccrt', '"Proportions: \'rough\' means fewer than 5 people expected on one"'),
 ('ccrt', '"  side. The normal curve fits badly there, and an exact test"'),
 ('ccrt', '"  can have much less power. For the same reason p stops at 0.02"'),
 ('ccrt', '"  and 0.98."'),
 ('cblk', '"n to 5,000, means to ±10,000, σ to 1,000, α 0.001 to 0.2: room"'),
 ('cblk', '"  for real studies, and the numbers still fit on the screen."'), None,
 ('cgry', '"Sources: Cohen 1988 (d, h, power); Welch 1947; Levene 1960;"'),
 ('cgry', '"  Brown and Forsythe 1974; Delacre and others 2017. Data:"'),
 ('cgry', '"  Fienberg 1971, Beall 1942."'),
 ('cgry', '"Written by Roger D. Metcalf with AI help (Claude)."')]) + ' pv_WaitAny();\nEND;\n\n// ---------------- the opening page (beta ver03) ----------------\nLOCAL pv_Hello()\nBEGIN\n' + page('PowerViz: How Many People Do You Need?', 'any key or tap = start      PowerViz beta ver03, December 2026', [
 ('cblk', '"A study can miss a difference that is really there, because it"'),
 ('cblk', '"has too few people. Power is how often it finds the difference."'), None,
 ('cnul', '"Two curves show it: the blue one is where the result falls if"'),
 ('cnul', '"there is no difference, the magenta one if there is. Green is"'),
 ('cnul', '"the part of the magenta curve where the study finds it."'), None,
 ('cblk', '"More people make the curves narrower, and the power larger."'), None,
 ('cgry', '"A teaching aid, not for clinical or legal use."'), None,
 ('ccrt', '"What to do: press any key, pick One-Sample Mean, press OK."'),
 ('ccrt', '"Then press the up arrow until POWER is 0.80 or more."'),
 ('ccrt', '"Menu (or Enter) has everything else, also Help and Quit."')], 34) + ' pv_WaitAny();\nEND;\n\n'
H = H.rstrip('\n'); assert H.endswith('END;'); S.t = S.t[:i] + H[:-4] + W + S.t[j:]
r(' IF pv_SelTest()==0 THEN\n  RETURN "Cancelled";', ' pv_Hello();\n IF pv_SelTest()==0 THEN\n  RETURN "Cancelled";')
r(' LOCAL tsel, tmap;\n tsel:=0;\n', ' LOCAL tsel, tmap;\n tsel:=0;\n pv_Drain(); pv_TDrain();          // beta ver03\n')
r('IF kk==42 THEN WFIT:=1; rd:=1; END;            // 0 : re-fit window', 'IF kk==47 THEN WFIT:=1; rd:=1; END;            // 0 : re-fit window (42 is the 1 key)')
S.save()
META = dict(changed=[
 ('The 0 key works.', 'It refits the window, as the help says. The program asked for key 42, which is the 1 key; the 0 key is 47 (Virtual Calculator, 22 December 2026).'),
 ('What a p-value says.', 'The data page called a small p "likely to be real". It says now how rarely a gap this big would turn up if the population means were equal.'),
 ('The power in a sentence', 'under the title: "If H₁ is true, about 57 of 100 such studies reject H₀."'),
 ('Proportions with few cases are marked "rough"', 'when n·p or n·(1 − p) is below 5, where the normal curve is a poor stand-in; proportions print as typed.'),
 ('α stops at 0.2 when it is dragged,', 'as in the form; it went to 0.5.'),
 ('Right names.', 'The effect page of two proportions says p₁, not p₀, and "per group" appears only with two groups.'),
 ('Levene by simulation: 100 pairs of samples', 'instead of 400, about 17 s on a G1 instead of 67, with its margin, and "above 0.97" or "below 0.03" where it read 1.00 ± 0.00.'),
 ('Faster pictures.', 'Each picture is drawn in one pass, and a drag draws every second column until the finger lifts.'),
 ('The forms name every limit; an opening page; nine help pages with the words, the limits and the sources; Quit in the menu.', 'Esc leaves the help at once, and the version is on the screen.')],
 fixed=[('The 0 key did nothing, and the 1 key did its work', 'The program asked for key 42, which is the 1 key; the 0 key is 47'),
  ('A small p was called "likely to be real"', 'The usual misreading of a p-value'),
  ('Dragging the critical line could take α to 0.5, which the form does not take', 'The drag had a limit of its own'),
  ('A simulated power read 1.00 ± 0.00', 'The margin of an estimate of 1 is not 0'),
  ('The effect page of two proportions named p₀ for p₁', 'One label for two tests')],
 steps=['The opening page and help 1 to 9: every line is whole, H₀, H₁, β and the arrows are drawn.', 'One mean 100, 105, 15, n 30, 0.05, one tail: power 0.572, and "about 57 of 100".', 'Drag the green line, the critical line and up and down: the picture follows, and after the lift it is whole.', 'Zoom, then the 0 key: the window fits again.', 'One proportion 0.02, 0.05, n 50: "rough" stands beside the power and beside n₈₀.', 'Two groups with unequal SDs, menu item 7, to the Levene page: note the time.'],
 choices=[('Power from the normal curve, not from the t distribution', 'one formula for five tests that a student can follow; at n = 30 it reads 0.572 where R gives 0.555, and help 9 says so'), ('100 simulated pairs for Levene', 'a compromise between time and margin')],
 limits='The times are worked out from the number of statements, not measured on a calculator. A drag was tried by sending positions, not with a finger.',
 book=['A picture of the power page needs a new capture: a sentence stands under the title.', 'Words that say the data page calls a result "likely to be real" must go.', 'The program opens with a page before the menu.'],
 same='No power, n₈₀, t, Welch or Levene number of the formula changed.')
