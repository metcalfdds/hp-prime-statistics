# -*- coding: utf-8 -*-
"""make_financelab_ver09.py -- builds candidates/FinanceLab_beta_ver09.txt from candidates/FinanceLab_beta_ver08.txt (round 66,
merged as pull request #88, 29617c9) by exact replacements, each of which must match exactly once (round 67, 7 Dec 2026).

Roger, 7 Dec 2026, 14:14: "go for it all~".  The plan that he approved, after the review of Larry Schroeder's HP Prime Guide:
Finite Mathematics (2022), was a linear-programming page for FinanceLab, for "Beyond the Iconic 12C", with our own example (a
crime lab deciding how many DNA cases and how many toxicology cases to take each week), colored regions, the corners listed, and
a line of equal profit that a finger can drag until it leaves the region.  Nothing of Schroeder's text, problems or numbers is
used: the page, its examples and its help are written new.

  - the block financelab_ver09_lp_block.txt (the routines fyOp..., put in before fyMore): the goal P = a x + b y, MAX or MIN,
    with x >= 0, y >= 0 and up to three limits, each <=, >= or off; every corner of the region that keeps every limit, with a
    bound on its error; the best corner, a tie, no region, or a P that grows without end; a plot of the region, the limits'
    lines, the corners and a red line of equal P that a finger or Up and Down move; five examples and three help pages;
  - FinanceLab's item 7 opens four pages (the new one is its item 4), and Help's item 7 four helps;
  - FIN_LP {x, y, P} in Home, the label (beta ver09), the header, the opening page and the line FinanceLab returns;
  - (after Codex's review of pull request #89) a corner tested without dividing, exact for numbers of few digits, bounds of
    2E-11 of the rounding of 12 digits, and a fourth outcome, "12 digits cannot decide this problem", where a corner keeps a
    limit only within that rounding: MAX P = x + y with x <= 999,998.9999, x >= 999,999 and y <= 1 had given the best mix
    (999,998.9999, 1), which keeps no limit x >= 999,999.

    python3 verify/round67/make_financelab_ver09.py        (writes candidates/FinanceLab_beta_ver09.txt)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver08.txt')
OUT = os.path.join(ROOT, 'candidates', 'FinanceLab_beta_ver09.txt')
BLOCK = '@@BLOCK@@'

R = [
    # ---- 1-6: the label, the header's first paragraph, the verify script's name, FIN_LP, the paragraph of beta ver09
    ("// FINANCELAB - beta ver08\n", "// FINANCELAB - beta ver09\n"),
    ("//   title for the book's section, 6 Dec 2026), on nine pages.\n",
     "//   title for the book's section, 6 Dec 2026), on ten pages.\n"),
    ("//   the HP 10bII+ do, each with plots.\n"
     "// ============================================================\n",
     "//   the HP 10bII+ do, each with plots.  Linear programming, written\n"
     "//   new for FinanceLab, finds the best mix of two things, x and y,\n"
     "//   under up to three limits, by the corner-point method, with a\n"
     "//   plot whose line of equal profit a finger can drag.\n"
     "// ============================================================\n"),
    ("//   on a G1 or a G2.  verify_FinanceLab_beta_ver08.py checks every\n",
     "//   on a G1 or a G2.  verify_FinanceLab_beta_ver09.py checks every\n"),
    ("//   PRICE, EOQ} and FIN_BKEV {UNITS, PRICE, COST, FIXED, PROFIT}, which\n"
     "//   is {} when the value asked for could not be worked out.\n",
     "//   PRICE, EOQ}, FIN_BKEV {UNITS, PRICE, COST, FIXED, PROFIT}, which\n"
     "//   is {} when the value asked for could not be worked out, and FIN_LP\n"
     "//   {x, y, P} of the best mix, which is {} when there is no best mix.\n"),
    ("//   step is at least 0.0001, which four decimals keep (Codex's\n"
     "//   review of pull request #88).\n"
     "// ============================================================\n",
     "//   step is at least 0.0001, which four decimals keep (Codex's\n"
     "//   review of pull request #88).\n"
     "// beta ver09 (7 Dec 2026): round 67.  Roger, 7 Dec 2026, 14:14: \"go\n"
     "//   for it all~\", after the review of Schroeder's HP Prime Guide:\n"
     "//   Finite Mathematics (2022).  A tenth page, Linear programming,\n"
     "//   item 4 of FinanceLab's item 7: the best mix of x and y, MAX or\n"
     "//   MIN, under up to three limits, each <=, >= or off, by the corner-\n"
     "//   point method, with every corner listed, ties, no region and a P\n"
     "//   with no end named, a plot whose red line of equal P a finger\n"
     "//   drags, five examples of our own (a crime lab's week of DNA and\n"
     "//   toxicology cases) and three help pages; FIN_LP in Home.  After\n"
     "//   Codex's review of pull request #89, a corner is tested without\n"
     "//   dividing, which is exact for numbers of few digits, with bounds\n"
     "//   of 2E-11, and where 12 digits cannot tell whether a corner keeps\n"
     "//   a limit, the page says so and names no best mix.\n"
     "// ============================================================\n"),
    # ---- 7: FIN_LP
    ("EXPORT FIN_BKEV;\n", "EXPORT FIN_BKEV;\nEXPORT FIN_LP;\n"),
    # ---- 8: the file-level variables of the new page
    ("LOCAL fyBeV, fyBeE, fyBeLit, fyBeOK, fyBeWhy, fyBeDM;\n",
     "LOCAL fyBeV, fyBeE, fyBeLit, fyBeOK, fyBeWhy, fyBeDM;\n"
     "// ---- the linear-programming page (beta ver09): the goal {a, b},\n"
     "//      MAX (1) or MIN (0), the limits {c1, c2, d} of C1, C2 and C3\n"
     "//      in one list, each one's sign (1 <=, 2 >=, 0 off), the gray\n"
     "//      notes of the four rows, and whether there is a best corner\n"
     "//      (1), no region (0), no best P (2), or 12 digits cannot tell\n"
     "//      (3) ----\n"
     "LOCAL fyOpG, fyOpMx, fyOpC, fyOpS, fyOpNt, fyOpOK;\n"
     "// ---- the corners: x, y and P, and the bound on each one's error ----\n"
     "LOCAL fyOpKx, fyOpKy, fyOpKp, fyOpQx, fyOpQy, fyOpQp;\n"
     "// ---- the best corner, a corner tied with it (0 none), whether the\n"
     "//      region goes on forever, whether P grows or falls without end\n"
     "//      on it, and the level of the plot's red line ----\n"
     "LOCAL fyOpB, fyOpT, fyOpUb, fyOpUp, fyOpDn, fyOpL;\n"
     "// ---- the red line: at the best P (1) or not, its step, and the\n"
     "//      range of P over the plot's frame {from, to}; each corner\n"
     "//      certain (1) or within the rounding of 12 digits (2), and\n"
     "//      whether P might grow without end where 12 digits cannot tell\n"
     "//      (after Codex's review of pull request #89) ----\n"
     "LOCAL fyOpLB, fyOpLs, fyOpLr, fyOpRl, fyOpAm;\n"),
    # ---- 9: the block, and FinanceLab's item 7 with four pages
    ("// FinanceLab's item 7: the three pages of beta ver06.\n"
     "fyMore()\n"
     "BEGIN\n"
     "  LOCAL moI;\n"
     "  moI := 0;\n"
     "  CHOOSE(moI, \"Forecast, EOQ, break-even\", {\"Forecasting: curve fits\", \"Order size: EOQ\", \"Break-even: units and profit\"});\n"
     "  fyAfter();\n"
     "  IF moI == 1 THEN fyFcst(); END;\n"
     "  IF moI == 2 THEN fyEoq(); END;\n"
     "  IF moI == 3 THEN fyBrkev(); END;\n",
     BLOCK +
     "// FinanceLab's item 7: the three pages of beta ver06, and Linear\n"
     "// programming (beta ver09), its item 4.\n"
     "fyMore()\n"
     "BEGIN\n"
     "  LOCAL moI;\n"
     "  moI := 0;\n"
     "  CHOOSE(moI, \"Forecast, EOQ, break-even, LP\", {\"Forecasting: curve fits\", \"Order size: EOQ\", \"Break-even: units and profit\",\n"
     "    \"Linear programming: best mix\"});\n"
     "  fyAfter();\n"
     "  IF moI == 1 THEN fyFcst(); END;\n"
     "  IF moI == 2 THEN fyEoq(); END;\n"
     "  IF moI == 3 THEN fyBrkev(); END;\n"
     "  IF moI == 4 THEN fyOpPage(); END;\n"),
    # ---- 10: Help's item 7
    ("    \"Forecast, EOQ, break-even\"});\n", "    \"Forecast, EOQ, break-even, LP\"});\n"),
    ("    CHOOSE(hbI, \"Help\", {\"Forecasting\", \"Order size (EOQ)\", \"Break-even\"});\n"
     "    fyAfter();\n"
     "    IF hbI == 1 THEN fyFcHelp(); END;\n"
     "    IF hbI == 2 THEN fyEqHelp(); END;\n"
     "    IF hbI == 3 THEN fyBeHelp(); END;\n",
     "    CHOOSE(hbI, \"Help\", {\"Forecasting\", \"Order size (EOQ)\", \"Break-even\", \"Linear programming\"});\n"
     "    fyAfter();\n"
     "    IF hbI == 1 THEN fyFcHelp(); END;\n"
     "    IF hbI == 2 THEN fyEqHelp(); END;\n"
     "    IF hbI == 3 THEN fyBeHelp(); END;\n"
     "    IF hbI == 4 THEN fyOpHelp(); END;\n"),
    # ---- 11: the start: the crime lab's week, worked out
    ("  fyBeV := {0, 300, 250, 150000, 10000}; fyBeLit := 1;\n"
     "  fyBeCalc();\n"
     "  FIN_BOND := {}; FIN_CFLO := {}; FIN_AMRT := {}; FIN_ICNV := {}; FIN_DEPR := {};\n"
     "  FIN_FCST := {}; FIN_EOQ := {}; FIN_BKEV := {};\n",
     "  fyBeV := {0, 300, 250, 150000, 10000}; fyBeLit := 1;\n"
     "  fyBeCalc();\n"
     "  // ---- Linear programming: the crime lab's week (our own example) ----\n"
     "  fyOpL := 0; fyOpLB := 0; fyOpLs := 1; fyOpLr := {0, 1};\n"
     "  fyOpExSet(1, {700, 600}, {6, 4, 240, 2, 4, 160, 1, 0, 30}, {1, 1, 1},\n"
     "    {\"x DNA, y toxicology cases\", \"analyst hours\", \"instrument hours\", \"DNA test kits\"});\n"
     "  FIN_BOND := {}; FIN_CFLO := {}; FIN_AMRT := {}; FIN_ICNV := {}; FIN_DEPR := {};\n"
     "  FIN_FCST := {}; FIN_EOQ := {}; FIN_BKEV := {}; FIN_LP := {};\n"),
    # ---- 12-14: the opening page's label and list
    ('  TEXTOUT_P("beta ver08", G1, 244, 14, 1, fyGRAY, 64);\n', '  TEXTOUT_P("beta ver09", G1, 244, 14, 1, fyGRAY, 64);\n'),
    ('  TEXTOUT_P("Nine pages, from HP\'s business calculators:", G1, 14, 52, 1, fyBLK, 292);\n',
     '  TEXTOUT_P("Ten pages, most of them from HP\'s business calculators:", G1, 14, 52, 1, fyBLK, 292);\n'),
    ('  TEXTOUT_P("Order size (EOQ) and break-even, each with its plot", G1, 14, 157, 1, fyBLUE, 292);\n',
     '  TEXTOUT_P("Order size, break-even, and linear programming, with plots", G1, 14, 157, 1, fyBLUE, 292);\n'),
    # ---- 15: the opening page's last lines: our own examples on the new page (the Virtual Calculator's tour, round 67)
    ('  TEXTOUT_P("On each page, Ent opens its menu, with examples from", G1, 14, 173, 1, fyGRN, 292);\n'
     '  TEXTOUT_P("HP\'s own books and help pages, and Esc goes back to", G1, 14, 186, 1, fyGRN, 292);\n'
     '  TEXTOUT_P("FinanceLab\'s list; Esc there ends FinanceLab.", G1, 14, 199, 1, fyGRN, 292);\n',
     '  TEXTOUT_P("On each page, Ent opens its menu, with help and examples", G1, 14, 173, 1, fyGRN, 292);\n'
     '  TEXTOUT_P("(from HP\'s own books, and our own for linear programming),", G1, 14, 186, 1, fyGRN, 292);\n'
     '  TEXTOUT_P("and Esc goes back to FinanceLab\'s menu, where Esc quits.", G1, 14, 199, 1, fyGRN, 292);\n'),
    # ---- 16-19: FinanceLab's menu and the line it returns
    ("// MAIN: FinanceLab's menu of nine pages\n", "// MAIN: FinanceLab's menu of ten pages\n"),
    ('      "Forecast, EOQ, break-even", "Help"});\n', '      "Forecast, EOQ, break-even, LP", "Help"});\n'),
    ("  // FIN_DEPR, FIN_FCST, FIN_EOQ and FIN_BKEV, which the line calls the\n"
     "  // FIN_ lists.\n"
     "  fyVals(); fyBdVals(); fyCfVals(); fyIcVals(); fyDpVals(); fyFcVals(); fyEqVals(); fyBeVals();\n",
     "  // FIN_DEPR, FIN_FCST, FIN_EOQ, FIN_BKEV and FIN_LP, which the line\n"
     "  // calls the FIN_ lists.\n"
     "  fyVals(); fyBdVals(); fyCfVals(); fyIcVals(); fyDpVals(); fyFcVals(); fyEqVals(); fyBeVals(); fyOpVals();\n"),
    ('"; see the nine FIN_ lists in Home";\n', '"; see the ten FIN_ lists in Home";\n'),
]


def build(src_text):
    block = open(os.path.join(HERE, 'financelab_ver09_lp_block.txt'), encoding='utf-8').read()
    s = src_text
    for k, (old, new) in enumerate(R, 1):
        n = s.count(old)
        if n != 1:
            sys.exit('replacement %d matches %d times, not once: %r' % (k, n, old[:80]))
        s = s.replace(old, new.replace(BLOCK, block))
    return s, len(R)


def ver08_text():
    """beta ver08 (pull request #88, merged as 29617c9): the file in candidates/ while it is there, else git's"""
    if os.path.exists(SRC):
        return open(SRC, encoding='utf-8').read()
    import subprocess
    return subprocess.run(['git', '-C', ROOT, 'show', '29617c9:candidates/FinanceLab_beta_ver08.txt'], capture_output=True,
                          check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    text, n = build(ver08_text())
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    print('%d replacements, each matched once: %s written (%d lines)' % (n, os.path.relpath(OUT, ROOT), text.count('\n')))
