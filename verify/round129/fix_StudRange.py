"""fix_StudRange.py: StudRange beta ver07 from beta ver06 (round 129): three of Hewlett-Packard's published examples"""
from pk import *
P = Prg('StudRange', 6)
P.head('''// beta ver07 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples, especially in Vol 4".
//   The menu has a new item, HP's published examples, with three analyses of variance: five treatments (HP-41C), three
//   columns (HP 9100, 1969) and three rows (HP-41).  HP's programs found F, and two of HP's books name Tukey's test or
//   the studentized range as the next step, without a program for it.  Each example opens on a page with the book and
//   its page, the numbers that HP printed and the HSD that StudRange works out; then the usual page of Tukey HSD and the
//   yardstick with HP's means.  Help has a sixth page, about HP's books.  No formula and no other page changed.
''')
P.r('''// Author: Roger Metcalf, 2026.  Written with AI assistance
//   (Anthropic Claude); concept, direction and all hardware
//   testing by the author.
''', '''// Author: Roger D. Metcalf, 2026.
// Written with AI assistance. The concept, direction, decisions and all
//   hardware testing are Roger D. Metcalf's; the code, drafting and
//   source-checking were done with Anthropic's Claude, August to
//   December 2026 (beta ver07: Claude Opus 5.6).
''')
P.r('''//   legal purposes.
//
// Tested on''', '''//   legal purposes.
//
// HP'S PUBLISHED EXAMPLES (in the main menu).  The numbers are from
//   Hewlett-Packard's books of its programs; the page of each names
//   its book, HP's answer and StudRange's.  No HP program is in this
//   file.
//   1 HP-41C Users' Library Solutions: Applied Statistics I,
//     00041-90246, pages 40, 50 and 53 (data: Snedecor and Cochran,
//     page 335)
//   2 HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program VII-1,
//     page 2
//   3 HP-41 Stat Pac, 00041-90030, 1984, pages 24 and 25; HP-65 Stat
//     Pac 2, 1975, page 44; HP-67/HP-97 Stat Pac I, 00097-90021,
//     1976, page 07-05
//   Named in the help: HP 9805A Expanded Stat Operating Guide, 1973,
//     page 18
//
// Tested on''')
P.r('sr_HSDMode();\nsr_Yard();\n', 'sr_HPPg();\nsr_HSDMode();\nsr_HPEx();\nsr_Yard();\n')
P.r('''LOCAL srQueuedMs:=100;
''', '''LOCAL srQueuedMs:=100;
// beta ver07: HP's published examples: the example that is open (0 =
// none, the student's own numbers), its {k, m, MSE, df}, and the
// colours of its page
LOCAL srHX:=0;
LOCAL srHQ:={5,5,5.41,16};
LOCAL srBLUE:=#003CC8h;
LOCAL srMAG:=#C800C8h;
LOCAL srGRN:=#008C3Ch;
LOCAL srORNG:=#FF4500h;
LOCAL srLORN:=#FFF0DCh;
LOCAL srEDGE:=#3E19CBh;
LOCAL srGRAY:=#5A5A5Ah;
LOCAL srFOOT:=#1E90FFh;
LOCAL srKLim:=0;
''')
P.r('  srQS:=""; srAS:=""; srPS:="";          // beta 15b: nothing seen yet\n', '  srQS:=""; srAS:=""; srPS:="";          // beta 15b: nothing seen yet\n  srHX:=0; srKLim:=4069835;\n')
qc = '="q crit = " + sr_FmtF(EP_QCRIT, 4) + " for k = " + sr_FmtF(srHQ(1), 0) + ", " + sr_FmtF(srQV, 0) + " error df and α = 0.05"'
PAGE = '''// beta ver07: the page of HP's example hpI: the book, HP's answer,
// what StudRange has just worked out, and what there is to see.
''' + credit_page('sr_', 'StudRange', [
    ('five treatments', ["HP-41C Users' Library Solutions: Applied Statistics I, part", 'no. 00041-90246, pages 40 and 53: five treatments in five', 'blocks; error mean square 5.41 with 16 df.'],
     ['means 10.80, 6.20, 8.20, 6.60, 5.80; L.S.D. = 3.12'],
     [qc, '="HSD = q·√(5.41/5) = " + sr_FmtF(EP_HSD, 4)'],
     ['The L.S.D., the least significant difference, suits one pair', "that was chosen beforehand.  For all pairs HP's book", 'names the studentized range, and has no program for it.', '10.8 and 6.6 differ by 4.2: above the L.S.D., below HSD.'],
     'HP took the data from Snedecor and Cochran, page 335.'),
    ('three columns, HP 9100', ['HP 9100A/B Stat-Pac, Vol. I (1969), part no. 09100-70800,', 'program VII-1, page 2: three columns of five values, with', 'the means 185.6, 184.8 and 158.6.'],
     ['F = 5.01 with 2 and 12 degrees of freedom'],
     [qc, '="HSD = q·√(235.6/5) = " + sr_FmtF(EP_HSD, 4)'],
     ['F says that the means differ, not which of them do.  The', 'first two differ by 0.8 only; each of them is more than', 'one HSD above the third.  The mean square 235.6 is', "AnovaLab's, from HP's 15 values."]),
    ('three rows', ['HP-41 Stat Pac (1984), part no. 00041-90030, pages 24', "and 25; also in HP's books for the HP-65 and HP-67/HP-97:", 'three rows of four values, with the means 7, 3.5 and 4.5.'],
     ['F = 11.70 for rows; error sum of squares 6.67, 6 df'],
     [qc, '="HSD = q·√(1.1111/4) = " + sr_FmtF(EP_HSD, 4)'],
     ['The first row is more than one HSD above the two others,', 'and these differ by 1 only.  The error df is 6, not', 'k(m-1) = 9, because the columns of the table take 3 of', 'them.  The form of the HSD calculator asks for it.']),
], res='the HSD page', blue='srBLUE', gray='srGRAY', mag='srMAG', grn='srGRN', orng='srORNG', lorn='srLORN', foot='srFOOT', wait='sr_WaitAny') + '\n'
P.r('sr_HSDMode()\nBEGIN\n', PAGE + 'sr_HSDMode()\nBEGIN\n')
P.r('''  ta:=0.05; tk:=4; tm:=8; tmse:=1; tvo:=0;
  IF INPUT({{ta,[0]},{tk,[0]},{tm,[0]},{tmse,[0]},{tvo,[0]}},"Tukey HSD",''', '''  ta:=0.05; tk:=4; tm:=8; tmse:=1; tvo:=0;
  // beta ver07: an HP example brings its own numbers, without the form
  IF srHX>0 THEN
    tk:=srHQ(1); tm:=srHQ(2); tmse:=srHQ(3); tvo:=srHQ(4);
  ELSE
  IF INPUT({{ta,[0]},{tk,[0]},{tm,[0]},{tmse,[0]},{tvo,[0]}},"Tukey HSD",''')
P.r('''      "df error, 1 to 1,000 (0 = auto: k(m-1))"})==0 THEN RETURN 0; END;
''', '''      "df error, 1 to 1,000 (0 = auto: k(m-1))"})==0 THEN RETURN 0; END;
  END;
''')
P.r('''  xb:=CHAR(57344);
  // beta 15d (fleet review S3)''', '''  IF srHX>0 THEN sr_HPPg(srHX); END;
  xb:=CHAR(57344);
  // beta 15d (fleet review S3)''')
P.r('''  yok:=0;
  IF yn==2 THEN
''', '''  yok:=0;
  // beta ver07: the means of an HP example are in srYM already: no form
  IF srHX>0 THEN yok:=1; yn:=0; END;
  IF yn==2 THEN
''')
P.r('''  IF yok==0 THEN RETURN 0; END;
''', '''  IF yok==0 THEN RETURN 0; END;
  IF yn==0 THEN yn:=MIN(6,MAX(2,ydK)); END;
''')
P.r('''// ------------------------------------------------------------
// The HSD yardstick (beta 15)''', '''// beta ver07: HP's published examples: the HSD of three analyses of
// variance, and the yardstick with their means.  The student's own
// means for the yardstick come back afterwards.
sr_HPEx()
BEGIN
  LOCAL hxI,hxY;
  hxI:=0;
  CHOOSE(hxI,"HP's published examples",{"Five treatments (HP-41C)","Three columns (HP 9100)","Three rows (HP-41)"});
  IF hxI<1 OR hxI>3 THEN RETURN 0; END;
  hxY:=srYM;
  IF hxI==1 THEN srHQ:={5,5,5.41,16}; srYM:={10.8,6.2,8.2,6.6,5.8,0}; END;
  IF hxI==2 THEN srHQ:={3,5,235.6,12}; srYM:={185.6,184.8,158.6,0,0,0}; END;
  // the error mean square of the third: (20/3)/6
  IF hxI==3 THEN srHQ:={3,4,20/18,6}; srYM:={7,3.5,4.5,0,0,0}; END;
  srHX:=hxI;
  sr_HSDMode();
  srHX:=0; srYM:=hxY;
  RETURN hxI;
END;

// ------------------------------------------------------------
// The HSD yardstick (beta 15)''')
for i in range(1, 6): P.r('StudRange help %d/5' % i, 'StudRange help %d/6' % i)
P.r('''     "grid, close but not exact."},
    "any key or tap = menu",0);
''', '''     "grid, close but not exact."},
    "any key or tap = next, Esc = menu",0);
  IF hk==4 THEN RETURN 0; END;
  hk:=sr_ShowRes("StudRange help 6/6: HP's old books",
    {"HP's programs give the F of an ANOVA. For",
     "the means that differ, HP's guide of 1973 for",
     "the 9805A names Tukey's H.S.D. and Duncan's",
     "test, and an HP-41C book the studentized",
     "range. Neither has a program for it.",
     "The main menu has three data sets from HP's",
     "books, each with its book and page. The data",
     "and the F are HP's; the HSD is StudRange's."},
    "any key or tap = menu",0);
''')
P.r('''      "Distribution plot",
      "Diagnostics (Python)",''', '''      "Distribution plot",
      "HP's published examples",
      "Diagnostics (Python)",''')
P.r('''      IF ch==5 THEN sr_DiagMode(); END;
      IF ch==6 THEN sr_HelpMode(); END;
      IF ch==7 THEN done:=1; END;
''', '''      IF ch==5 THEN sr_HPEx(); END;
      IF ch==6 THEN sr_DiagMode(); END;
      IF ch==7 THEN sr_HelpMode(); END;
      IF ch==8 THEN done:=1; END;
''')
P.save()
