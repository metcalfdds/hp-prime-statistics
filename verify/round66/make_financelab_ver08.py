# -*- coding: utf-8 -*-
"""make_financelab_ver08.py -- builds candidates/FinanceLab_beta_ver08.txt from candidates/FinanceLab_beta_ver07.txt (round 65,
bdc9092, on the branch claude/round65-financelab-ver07) by exact replacements, each of which must match exactly once (round 66,
7 Dec 2026).

Roger, 7 Dec 2026, 06:12: "Yes add drag the price".  On the break-even chart a finger moved only the units sold.  Now:
  - the soft keys Units and Price choose what a finger moves: the units sold (as in beta ver06), or the PRICE, by swinging the
    blue line of the revenue about 0 so that it passes under the finger (the PRICE is then the money at the finger over the
    units at the finger);
  - Up and Down step the PRICE, Left and Right the units, whichever the soft keys chose;
  - the chart's top line gives the PRICE, and a break-even point that beta ver07 keeps off the chart (round 65 draws it only
    inside) is named as off the chart;
  - the label (beta ver08), a "beta ver08" paragraph, the file-level variable fyBeDM, and help page 2 of the break-even page;
  - (after Codex's review of pull request #88, 7 Dec 2026) every step of the chart, for the PRICE and for the units, is at
    least 0.0001, the smallest step that four decimals keep, and is worked out by one routine for each, fyBeChSp and fyBeChSu,
    which the keys and the rounding both use.  With UNITS = 10,000 and PRICE = 0.001 the step had been 0.00002, which the
    rounding to four decimals undid, so Up and Down changed nothing.

    python3 verify/round66/make_financelab_ver08.py        (writes candidates/FinanceLab_beta_ver08.txt)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver07.txt')
OUT = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver08.txt')

R = [
    # ---- 1-4: the label, the verify script's name, the paragraph, the opening page
    ("// FINANCELAB - beta ver07\n", "// FINANCELAB - beta ver08\n"),
    ("//   on a G1 or a G2.  verify_FinanceLab_beta_ver07.py checks every\n",
     "//   on a G1 or a G2.  verify_FinanceLab_beta_ver08.py checks every\n"),
    ("//     million dashes long.  The chart is now refused, as the page\n"
     "//     already says that no business has such a value.\n"
     "// ============================================================\n",
     "//     million dashes long.  The chart is now refused, as the page\n"
     "//     already says that no business has such a value.\n"
     "// beta ver08 (7 Dec 2026): round 66.  Roger, 7 Dec 2026, 06:12: \"Yes\n"
     "//   add drag the price\".  On the break-even chart the soft keys Units\n"
     "//   and Price choose what a finger moves: the units sold, as in beta\n"
     "//   ver07, or the PRICE.  With Price, the blue line of the revenue\n"
     "//   swings about 0 to pass under the finger, and the PRICE is the\n"
     "//   money there over the units there.  Up and Down step the PRICE,\n"
     "//   Left and Right the units.  The chart's top line gives the PRICE,\n"
     "//   and a break-even point beyond the chart's right edge is named\n"
     "//   and not drawn.  PROFIT is worked out at each step, and each\n"
     "//   step is at least 0.0001, which four decimals keep (Codex's\n"
     "//   review of pull request #88).\n"
     "// ============================================================\n"),
    ('  TEXTOUT_P("beta ver07", G1, 244, 14, 1, fyGRAY, 64);\n', '  TEXTOUT_P("beta ver08", G1, 244, 14, 1, fyGRAY, 64);\n'),
    # ---- 5: the file-level variable fyBeDM
    ("//      (1), could not (0) or is below 0 (2), and why ----\n"
     "LOCAL fyBeV, fyBeE, fyBeLit, fyBeOK, fyBeWhy;\n",
     "//      (1), could not (0) or is below 0 (2), and why, and what a\n"
     "//      finger moves on the chart (0 the units sold, 1 the PRICE;\n"
     "//      beta ver07) ----\n"
     "LOCAL fyBeV, fyBeE, fyBeLit, fyBeOK, fyBeWhy, fyBeDM;\n"),
    # ---- 6: the chart's top line gives the PRICE
    ('  TEXTOUT_P("Money (up) against the units sold (across)", G1, 1, 1, 1, fyBLUE, 319);\n'
     '  fyGridP(fyCvR(1), fyCvR(2), fyCvR(3), fyCvR(4), 32, 176);\n',
     '  TEXTOUT_P("Money against units sold, at a PRICE of " + fyV4(fyBeV(2), 0), G1, 1, 1, 1, fyBLUE, 319);\n'
     '  fyGridP(fyCvR(1), fyCvR(2), fyCvR(3), fyCvR(4), 32, 176);\n'),
    # ---- 7: a break-even point off the chart is named (beta ver07 draws it only inside the chart)
    ("      fyDash(chX, chY, chX, 176, fyGRN);\n"
     "      fyDot(chX, chY, 4, fyGRN);\n"
     "    END;\n"
     "    chS := \"Break-even at \" + fyV4(chE, 0.0000000003 * chE) + \" units (green): revenue = cost\";\n",
     "      fyDash(chX, chY, chX, 176, fyGRN);\n"
     "      fyDot(chX, chY, 4, fyGRN);\n"
     "      chS := \"Break-even at \" + fyV4(chE, 0.0000000003 * chE) + \" units (green): revenue = cost\";\n"
     "    ELSE\n"
     "      // a PRICE dragged near COST takes the point off the chart (beta\n"
     "      // ver08): it is named and not drawn.  A FIXED worked out below\n"
     "      // 0, and then PROFIT worked out from it, puts it below 0 units.\n"
     "      IF chE < 0 THEN\n"
     "        chS := \"No break-even: FIXED is below 0\";\n"
     "      ELSE\n"
     "        chS := \"Break-even at \" + fyV4(chE, 0.0000000003 * chE) + \" units (off the chart)\";\n"
     "      END;\n"
     "    END;\n"),
    # ---- 8: the footer and the soft keys
    ('  TEXTOUT_P("Drag = units sold, Left/Right = step, Esc = back", G1, 6, 204, 1, fyFOOT, 308);\n'
     '  BLIT_P(G0, 0, 0, G1);\n'
     '  DRAWMENU({"", "", "", "", "", "Back"});\n',
     '  TEXTOUT_P("Drag = " + IFTE(fyBeDM == 1, "the price", "units sold") + ", Left/Right = units, Up/Down = price", G1, 6, 204, 1, fyFOOT, 308);\n'
     '  BLIT_P(G0, 0, 0, G1);\n'
     '  DRAWMENU({"Units", "Price", "", "", "", "Back"});\n'),
    # ---- 9: PRICE on the chart, and a finger that moves it
    ("// A finger across the chart: UNITS follows it.\n"
     "fyBeChDrag()\n"
     "BEGIN\n"
     "  LOCAL bgT, bgM, bgM1, bgU;\n"
     "  bgT := TICKS;\n"
     "  REPEAT\n"
     "    bgM := MOUSE;\n"
     "    bgM1 := bgM(1);\n"
     "    IF SIZE(bgM1) > 0 THEN\n"
     "      bgU := fyBeV(1);\n"
     "      fyBeChU(fyGv(bgM1(1)));\n"
     "      IF fyBeV(1) <> bgU THEN fyBeChDraw(); END;\n"
     "    END;\n"
     "  UNTIL SIZE(bgM1) == 0 OR TICKS - bgT > 20000;\n"
     "END;\n",
     "// PRICE on the chart (beta ver07): from 0 to twice the PRICE whose\n"
     "// revenue reaches the chart's top right corner, and to 999,999,999\n"
     "// at most, as the page takes it, and at least one step; in the steps\n"
     "// of fyBeChSp, at most four decimals.  PROFIT is then worked out.\n"
     "fyBeChPr(cpV)\n"
     "BEGIN\n"
     "  LOCAL cpM, cpS;\n"
     "  cpM := fyCvR(4) / fyCvR(2);\n"
     "  cpS := fyBeChSp();\n"
     "  cpV := MAX(0, MIN(MIN(MAX(2 * cpM, cpS), 999999999), cpV));\n"
     "  fyBeV(2) := ROUND(ROUND(cpV / cpS, 0) * cpS, 4);\n"
     "  fyBeLit := 5;\n"
     "  fyBeCalc();\n"
     "END;\n"
     "\n"
     "// A finger across the chart: UNITS follows it, or, after the soft\n"
     "// key Price, the PRICE: the blue line of the revenue swings about 0\n"
     "// to pass under the finger, so the PRICE is the money at the finger\n"
     "// over the units at the finger.  Near the left edge, where the units\n"
     "// are less than a twentieth of the chart, the finger moves nothing.\n"
     "fyBeChDrag()\n"
     "BEGIN\n"
     "  LOCAL bgT, bgM, bgM1, bgU, bgP, bgQ;\n"
     "  bgT := TICKS;\n"
     "  REPEAT\n"
     "    bgM := MOUSE;\n"
     "    bgM1 := bgM(1);\n"
     "    IF SIZE(bgM1) > 0 THEN\n"
     "      IF fyBeDM == 1 THEN\n"
     "        bgU := fyGv(bgM1(1));\n"
     "        IF bgU >= 0.05 * fyCvR(2) THEN\n"
     "          bgP := fyBeV(2);\n"
     "          bgQ := fyGeo(7) + (fyGeo(4) - bgM1(2)) / (fyGeo(4) - fyGeo(3)) * (fyGeo(8) - fyGeo(7));\n"
     "          fyBeChPr(bgQ / bgU);\n"
     "          IF fyBeV(2) <> bgP THEN fyBeChDraw(); END;\n"
     "        END;\n"
     "      ELSE\n"
     "        bgU := fyBeV(1);\n"
     "        fyBeChU(fyGv(bgM1(1)));\n"
     "        IF fyBeV(1) <> bgU THEN fyBeChDraw(); END;\n"
     "      END;\n"
     "    END;\n"
     "  UNTIL SIZE(bgM1) == 0 OR TICKS - bgT > 20000;\n"
     "END;\n"),
    # ---- 10: the chart's page: Units, Price, Up and Down
    ("// The chart's page: a drag or Left and Right change UNITS (and work out\n",
     "// The chart's page: a drag changes UNITS, or the PRICE after the soft\n"
     "// key Price (Units goes back); Left and Right step UNITS, Up and Down\n"
     "// the PRICE (beta ver07); each works out the profit.  As before, a drag\n"
     "// or Left and Right change UNITS (and work out\n"),
    ("        fyDrain();\n"
     "        IF MIN(6, IP(fyTX / 53.4) + 1) == 6 THEN bkGo := 0; END;\n",
     "        fyDrain();\n"
     "        bkS := MIN(6, IP(fyTX / 53.4) + 1);\n"
     "        IF bkS == 6 THEN bkGo := 0; END;\n"
     "        IF bkS == 1 THEN fyBeDM := 0; END;\n"
     "        IF bkS == 2 THEN fyBeDM := 1; END;\n"),
    ("        bkS := fyNice(fyCvR(2) - fyCvR(1), 6) / 10;\n"
     "        fyBeChU(fyBeV(1) + IFTE(bkK == 8, bkS, -bkS));\n"
     "      END;\n",
     "        bkS := fyBeChSu();\n"
     "        fyBeChU(fyBeV(1) + IFTE(bkK == 8, bkS, -bkS));\n"
     "      END;\n"
     "      IF bkK == 2 OR bkK == 12 THEN\n"
     "        bkS := fyBeChSp();\n"
     "        fyBeChPr(fyBeV(2) + IFTE(bkK == 2, bkS, -bkS));\n"
     "      END;\n"),
    # ---- 13: help page 2 of the break-even page
    ('  fyLn("Drag a finger across the chart to change UNITS: PROFIT is", 131, fyBLUE);\n'
     '  fyLn("then the orange row, worked out at each step.", 144, fyBLUE);\n',
     '  fyLn("Drag a finger across the chart to change UNITS.  Tap Price,", 131, fyBLUE);\n'
     '  fyLn("and the blue line of the revenue follows a finger instead,", 144, fyBLUE);\n'
     '  fyLn("which changes the PRICE; Units goes back to moving UNITS.", 157, fyBLUE);\n'
     '  fyLn("Up and Down step the PRICE.  PROFIT is the orange row,", 170, fyBLUE);\n'
     '  fyLn("worked out at each step.", 183, fyBLUE);\n'),
    # ---- 14: the steps of the chart, at least 0.0001 (Codex's review of pull request #88), and UNITS in them
    ("// UNITS on the chart: a tenth of the grid's step, at most four\n"
     "// decimals, inside the chart; PROFIT is then worked out.\n",
     "// The steps of the chart (beta ver08): for the units, a tenth of a\n"
     "// tidy step of the chart's units; for the PRICE, a tenth of a tidy\n"
     "// step of the PRICE whose revenue reaches the chart's top right\n"
     "// corner.  Each is at least 0.0001, because a value keeps four\n"
     "// decimals: a smaller step would be rounded away, and Up and Down\n"
     "// would change nothing (Codex's review of pull request #88: with\n"
     "// UNITS = 10,000 and PRICE = 0.001 the step was 0.00002).  The keys\n"
     "// and the rounding both take their step from here.\n"
     "fyBeChSu()\n"
     "BEGIN\n"
     "  RETURN MAX(0.0001, fyNice(fyCvR(2) - fyCvR(1), 6) / 10);\n"
     "END;\n"
     "\n"
     "fyBeChSp()\n"
     "BEGIN\n"
     "  RETURN MAX(0.0001, fyNice(fyCvR(4) / fyCvR(2), 6) / 10);\n"
     "END;\n"
     "\n"
     "// UNITS on the chart: in the steps of fyBeChSu, at most four\n"
     "// decimals, inside the chart (or one step, where the chart is\n"
     "// narrower than that); PROFIT is then worked out.\n"),
    ("  cuS := fyNice(fyCvR(2) - fyCvR(1), 6) / 10;\n"
     "  cuV := MAX(0, MIN(fyCvR(2), cuV));\n",
     "  cuS := fyBeChSu();\n"
     "  cuV := MAX(0, MIN(MAX(fyCvR(2), cuS), cuV));\n"),
]


def build(src_text):
    s = src_text
    for k, (old, new) in enumerate(R, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new)
    return s, len(R)


def ver07_text():
    """beta ver07 (round 65, bdc9092): the file in candidates/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    import subprocess
    return subprocess.run(['git', '-C', ROOT, 'show', 'bdc9092:candidates/FinanceLab_beta_ver07.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n = build(ver07_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('wrote %s: %d replacements, %d lines' % (os.path.relpath(OUT, ROOT), n, text.count('\n')))
