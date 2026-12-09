# -*- coding: utf-8 -*-
"""make_financelab_ver10.py -- builds candidates/FinanceLab_beta_ver10.txt from candidates/FinanceLab_beta_ver09.txt (round 67,
e340ccf) by exact replacements, each of which must match exactly once (round 70, 8 Dec 2026).

Roger, 8 Dec 2026, 09:52, after he had run beta ver09 on his G1: "Ok I tried FinanceLab on our G1 and it runs acceptably fast
enough--one small suggestion--for all the plots use soft key "Plot" for consistency...some use "Curve"".  In beta ver09 five of the
ten pages opened their plot from soft key 6 by the name Plot (Depreciation, Forecasting, Order size, Linear programming) or had
no key for it (Amortization, whose page is its plot; Classic 12C has no plot), and four used other names:
  - Bonds: Curve (soft key 6)                          -> Plot
  - Cash flows: NPV (soft key 5) and Flows (6)         -> Plot (6), which opens the NPV plot; Flows is soft key 5 of that plot
  - Interest rates: Curve (5) and Grow (6)             -> Plot (6), which opens the EFF% plot; Grow is soft key 5 of that plot
  - Break-even: Chart (soft key 6)                     -> Plot
So every plot opens from soft key 6, Plot.  A page with two plots opens the second from soft key 5 of the first, as Order size's
plot already opened its second plot, Stock; Esc or Back on the second plot goes back to the first.  Two blocks of code move so
that each second plot is defined before the first plot that now calls it (MOVES, below).  The help pages that named the
old keys, and the break-even menu's "Chart: revenue and cost", say Plot.  Nothing that a page works out changed.

    python3 verify/round70/make_financelab_ver10.py        (writes candidates/FinanceLab_beta_ver10.txt)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver09.txt')
OUT = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver10.txt')

R = [
    # ---- 1-4: the label, the firmware paragraph and the verify script's name, the paragraph, the opening page
    ("// FINANCELAB - beta ver09\n", "// FINANCELAB - beta ver10\n"),
    ("//   note for what has run on the HP Prime Virtual Calculator.  Not yet\n"
     "//   on a G1 or a G2.  verify_FinanceLab_beta_ver09.py checks every\n",
     "//   note for what has run on the HP Prime Virtual Calculator.  Beta\n"
     "//   ver09 ran on Roger's G1 on 8 Dec 2026, fast enough; this version\n"
     "//   has not run on a G1 or a G2.  verify_FinanceLab_beta_ver10.py\n"
     "//   checks every\n"),
    ("//   a limit, the page says so and names no best mix.\n"
     "// ============================================================\n",
     "//   a limit, the page says so and names no best mix.\n"
     "// beta ver10 (8 Dec 2026): round 70.  Roger, 8 Dec 2026, 09:52, after\n"
     "//   running beta ver09 on his G1: \"for all the plots use soft key\n"
     "//   'Plot' for consistency...some use 'Curve'\".  Every plot now opens\n"
     "//   from soft key 6, Plot: Bonds' Curve and Break-even's Chart became\n"
     "//   Plot, and so did NPV and Flows on Cash flows and Curve and Grow on\n"
     "//   Interest rates.  A page with two plots opens the second from soft\n"
     "//   key 5 of the first, as Stock does on the order-size plot: Flows\n"
     "//   on the NPV plot, and Grow on the EFF% plot.  Esc or Back on the\n"
     "//   second plot goes back to the first.  The help pages and the\n"
     "//   break-even menu say Plot.  Nothing that a page works out changed.\n"
     "// ============================================================\n"),
    ('  TEXTOUT_P("beta ver09", G1, 244, 14, 1, fyGRAY, 64);\n', '  TEXTOUT_P("beta ver10", G1, 244, 14, 1, fyGRAY, 64);\n'),
    # ---- 5-6: Bonds: Curve -> Plot
    ('  DRAWMENU({"SETT", "MAT", "CPN%", "YLD%", "PRICE", "Curve"});\n',
     '  DRAWMENU({"SETT", "MAT", "CPN%", "YLD%", "PRICE", "Plot"});\n'),
    ('  fyLn("Curve draws the price at every yield.  Drag a finger", 100, fyBLUE);\n',
     '  fyLn("Plot draws the price at every yield.  Drag a finger", 100, fyBLUE);\n'),
    # ---- 7-13: Cash flows: NPV and Flows -> Plot; Flows on the NPV plot
    ('  DRAWMENU({"Insert", "Delete", "I%", "IRR%", "NPV", "Flows"});\n',
     '  DRAWMENU({"Insert", "Delete", "I%", "IRR%", "", "Plot"});\n'),
    ("    // clAct: 1 to 6 a soft key, 7 the menu, 8 type the chosen flow\n",
     "    // clAct: 1 to 6 a soft key (6 is Plot; 5 has none since beta\n"
     "    // ver10), 7 the menu, 8 type the chosen flow\n"),
    ("    IF clAct == 5 THEN fyCfCurve(); END;\n"
     "    IF clAct == 6 THEN fyCfDiag(); END;\n",
     "    IF clAct == 6 THEN fyCfCurve(); END;\n"),
    ('  DRAWMENU({IFTE(fyCfWide == 1, "Near", "Wide"), "", "", "", "", "Back"});\n',
     '  DRAWMENU({IFTE(fyCfWide == 1, "Near", "Wide"), "", "", "", "Flows", "Back"});\n'),
    ("// The NPV curve's page (the 19BII manual draws it on pages 125 and 126).\n",
     "// The NPV curve's page (the 19BII manual draws it on pages 125 and 126):\n"
     "// soft key 6 of the cash-flow page, Plot.  Its soft key 5, Flows,\n"
     "// opens the diagram of the flows (beta ver10), which goes back here.\n"),
    ("        IF ncK == 1 THEN fyCfWide := 1 - fyCfWide; fyCfCvSet(); END;\n",
     "        IF ncK == 1 THEN fyCfWide := 1 - fyCfWide; fyCfCvSet(); END;\n"
     "        IF ncK == 5 THEN fyCfDiag(); END;\n"),
    ('  fyLn("takes the chosen one away.  Flows draws them as arrows:", 157, fyGRN);\n'
     '  fyLn("up for money in, down for money out.", 170, fyGRN);\n',
     '  fyLn("takes the chosen one away.  On the plot, Flows draws the", 157, fyGRN);\n'
     '  fyLn("flows as arrows: up for money in, down for money out.", 170, fyGRN);\n'),
    ('  fyLn("at which the NPV is 0.  NPV draws the NPV at every rate,", 43, fyBLK);\n',
     '  fyLn("at which the NPV is 0.  Plot draws the NPV at every rate,", 43, fyBLK);\n'),
    # ---- 14-19: Interest rates: Curve and Grow -> Plot; Grow on the EFF% plot
    ('  DRAWMENU({"P", "NOM%", "EFF%", "Cont", "Curve", "Grow"});\n',
     '  DRAWMENU({"P", "NOM%", "EFF%", "Cont", "", "Plot"});\n'),
    ("    // icAct: 1 to 3 a row, 4 Cont, 5 the curve, 6 the growth, 7 the menu\n",
     "    // icAct: 1 to 3 a row, 4 Cont, 6 the plot (soft key 5 has none since\n"
     "    // beta ver10), 7 the menu\n"),
    ("    IF icAct == 5 THEN fyIcCurve(); END;\n"
     "    IF icAct == 6 THEN fyIcGrow(); END;\n",
     "    IF icAct == 6 THEN fyIcCurve(); END;\n"),
    ('  TEXTOUT_P("Drag = move P, Left/Right = next P, Esc = back", G1, 6, 204, 1, fyFOOT, 308);\n'
     '  BLIT_P(G0, 0, 0, G1);\n'
     '  DRAWMENU({"", "", "", "", "", "Back"});\n',
     '  TEXTOUT_P("Drag = move P, Left/Right = next P, Esc = back", G1, 6, 204, 1, fyFOOT, 308);\n'
     '  BLIT_P(G0, 0, 0, G1);\n'
     '  DRAWMENU({"", "", "", "", "Grow", "Back"});\n'),
    ("// The curve's page: a drag or Left and Right move P; Esc, Enter or Back\n"
     "// go back to the rate page, which keeps P.  The nominal rate stays as\n"
     "// it is (NOM% becomes the typed row), and EFF% follows P.\n"
     "fyIcCurve()\n"
     "BEGIN\n"
     "  LOCAL cuGo, cuK;\n",
     "// The curve's page, soft key 6 of the rate page, Plot: a drag or Left\n"
     "// and Right move P; Esc, Enter or Back go back to the rate page, which\n"
     "// keeps P.  The nominal rate stays as it is (NOM% becomes the typed\n"
     "// row), and EFF% follows P.  Soft key 5, Grow, opens the growth of 100\n"
     "// over a year (beta ver10), which goes back here; the curve is set\n"
     "// again then, because the growth's grid takes the place of its own.\n"
     "fyIcCurve()\n"
     "BEGIN\n"
     "  LOCAL cuGo, cuK, cuA;\n"),
    ("        IF MIN(6, IP(fyTX / 53.4) + 1) == 6 THEN cuGo := 0; END;\n"
     "      ELSE\n"
     "        fyIcDrag();\n",
     "        cuA := MIN(6, IP(fyTX / 53.4) + 1);\n"
     "        IF cuA == 5 THEN fyIcGrow(); fyIcCvSet(); END;\n"
     "        IF cuA == 6 THEN cuGo := 0; END;\n"
     "      ELSE\n"
     "        fyIcDrag();\n"),
    ('  fyLn("Curve draws EFF% against P, from 1 to 10,000 times a", 30, fyBLUE);\n',
     '  fyLn("Plot draws EFF% against P, from 1 to 10,000 times a", 30, fyBLUE);\n'),
    ('  fyLn("Grow draws 100 over one year: a step each time interest", 87, fyMAG);\n'
     '  fyLn("is paid (blue), the smooth curve of interest at every", 100, fyMAG);\n'
     '  fyLn("instant (magenta), and the straight line of simple interest", 113, fyMAG);\n'
     '  fyLn("(gray), which never earns interest on interest.", 126, fyMAG);\n',
     '  fyLn("On the plot, Grow draws 100 over one year: a step each", 87, fyMAG);\n'
     '  fyLn("time interest is paid (blue), the smooth curve of interest", 100, fyMAG);\n'
     '  fyLn("at every instant (magenta), and the straight line of simple", 113, fyMAG);\n'
     '  fyLn("interest (gray), which never earns interest on interest.", 126, fyMAG);\n'),
    # ---- 20-23: Break-even: Chart -> Plot
    ('  DRAWMENU({"UNITS", "PRICE", "COST", "FIXED", "PROFIT", "Chart"});\n',
     '  DRAWMENU({"UNITS", "PRICE", "COST", "FIXED", "PROFIT", "Plot"});\n'),
    ('  fyLn("Chart draws the revenue (blue) and the cost (magenta)", 74, fyMAG);\n',
     '  fyLn("Plot draws the revenue (blue) and the cost (magenta)", 74, fyMAG);\n'),
    ('  CHOOSE(bmI, "Break-even", {"Examples", "Chart: revenue and cost", "Help"});\n',
     '  CHOOSE(bmI, "Break-even", {"Examples", "Plot: revenue and cost", "Help"});\n'),
    ("    // beAct: 1 to 5 a soft key (work that one out), 6 the chart, 7 the\n",
     "    // beAct: 1 to 5 a soft key (work that one out), 6 the plot, 7 the\n"),
]


# ---- two blocks of code move, because each second plot is now opened from its first plot, and the fleet's rule is that a
#      routine is defined before its first call (the verify script's S9): the diagram of the flows (fyCfAt, fyCfDgDraw, fyCfDiag)
#      goes before the NPV curve, and the growth of 100 (fyIcGrDraw, fyIcGrow) before the EFF% curve.  Each move is (the block's
#      first line, the line after its last, the line it goes before), each matching once; the block itself is not changed.
MOVES = [
    ("// ------------------------------------------------------------\n// CASH FLOWS: THE DIAGRAM\n",
     "// Three help pages for the cash-flow page.\n",
     "// ------------------------------------------------------------\n// CASH FLOWS: THE NPV CURVE\n"),
    ("// The growth of 100 over one year (across, 0 to 1 year): a step each\n",
     "// Two help pages for the rate page; Esc goes back from either.\n",
     "// The curve: EFF% (up) against P (across, from 1 to 10,000 times a year,\n"),
]


def build(src_text):
    s = src_text
    for k, (old, new) in enumerate(R, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new)
    for k, (first, after, before) in enumerate(MOVES, 1):
        if s.count(first) != 1 or s.count(after) != 1 or s.count(before) != 1:
            sys.exit('move %d: a marker does not match once' % k)
        a, b = s.index(first), s.index(after)
        block = s[a:b]
        s = s[:a] + s[b:]
        c = s.index(before)
        s = s[:c] + block + s[c:]
    return s, len(R) + len(MOVES)


def ver09_text():
    """beta ver09 (round 67, e340ccf): the file in candidates/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    import subprocess
    return subprocess.run(['git', '-C', ROOT, 'show', 'e340ccf:candidates/FinanceLab_beta_ver09.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n = build(ver09_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('%d replacements and moves, each matched once: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
