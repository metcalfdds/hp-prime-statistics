# -*- coding: utf-8 -*-
"""make_replacements_v1.py -- writes financelab_ver06_replacements.json, the exact replacements that
make_financelab_ver06.py applies to FinanceLab beta ver05 (round 63).  Run once; the JSON is the record."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = []
def rp(old, new): R.append([old, new])

# 1. the label and what the file holds
rp("// FINANCELAB - beta ver05\n// Beyond the Iconic 12C: Doing Business with the Prime (Roger's\n//   title for the book's section, 6 Dec 2026), on six pages.",
   "// FINANCELAB - beta ver06\n// Beyond the Iconic 12C: Doing Business with the Prime (Roger's\n//   title for the book's section, 6 Dec 2026), on nine pages.")
rp("//   Interest rates and Depreciation what their ICNV and DEPRC menus\n//   do, with plots of their own.\n",
   "//   Interest rates and Depreciation what their ICNV and DEPRC menus\n//   do, with plots of their own.  Forecasting fits a line or a curve\n"
   "//   to pairs of numbers and forecasts from it, as their curve fit\n"
   "//   does; Order size works out the economic order quantity, as a\n"
   "//   Solver example of the 19BII does; and Break-even works out the\n"
   "//   units, a price, a cost or the profit, as the break-even keys of\n"
   "//   the HP 10bII+ do, each with plots.\n")
rp("verify_FinanceLab_beta_ver05.py checks every", "verify_FinanceLab_beta_ver06.py checks every")
rp("//   of HP's 12c platinum user's guide, the HP 19BII owner's manual and\n//   the HP 10bII+ user's guide.\n",
   "//   of HP's 12c platinum user's guide, the HP 17BII and 19BII owner's\n//   manuals and the HP 10bII+ user's guide.\n")
rp("//   FIN_ICNV {NOM%, EFF%, P (0 at every instant)} and FIN_DEPR {YR#,\n//   DB, SOYD, SL, then the RDV after that year by DB, SOYD and SL}.\n",
   "//   FIN_ICNV {NOM%, EFF%, P (0 at every instant)}, FIN_DEPR {YR#, DB,\n"
   "//   SOYD, SL, then the RDV after that year by DB, SOYD and SL},\n"
   "//   FIN_FCST {model, M, B, CORR, x, y}, FIN_EOQ {FIXCO, SALES, CARY%,\n"
   "//   PRICE, EOQ} and FIN_BKEV {UNITS, PRICE, COST, FIXED, PROFIT}.\n")
# 2. the beta ver06 paragraph
rp("//   FinanceLab's menu lists the six pages; Help is now its item 7 and\n//   Quit item 8 (they were 5 and 6).\n// ============================================================\n",
   "//   FinanceLab's menu lists the six pages; Help is now its item 7 and\n//   Quit item 8 (they were 5 and 6).\n//\n"
   "// beta ver06 (6 Dec 2026): round 64, the last three pages of Roger's\n"
   "//   13:58 request, each with plots:\n"
   "//   - Forecasting (the curve fit of the 17BII and 19BII, their FRCST\n"
   "//     menu): up to 50 pairs (x, y); the models LIN, LOG, EXP and PWR,\n"
   "//     with M, B and CORR; y forecast from x, or x from y; the best fit\n"
   "//     of the HP 10bII+ (the CORR farthest from 0); and a plot of the\n"
   "//     pairs and the curve, along which a finger moves x, as the\n"
   "//     19BII's PLOT key does.\n"
   "//   - Order size (the economic order quantity, a Solver example of the\n"
   "//     19BII, page 261): any one of FIXCO, SALES, CARY%, PRICE and EOQ\n"
   "//     worked out from the other four; a plot of the costs of ordering\n"
   "//     and of carrying the stock against the size of each order, and\n"
   "//     one of the stock over a year.\n"
   "//   - Break-even (the break-even keys of the HP 10bII+): any one of\n"
   "//     UNITS, PRICE, COST, FIXED and PROFIT worked out from the other\n"
   "//     four, and the break-even chart, with the loss and the profit.\n"
   "//   FinanceLab's menu keeps eight items, all in sight: item 7 opens the\n"
   "//   three new pages, Help is item 8 (it was 7), and Quit, which was\n"
   "//   item 8, has gone: Cancel or Esc on the menu ends the program, as\n"
   "//   the menu's title says.\n"
   "// ============================================================\n")
# 3. the lists in Home
rp("EXPORT FIN_DEPR;\n", "EXPORT FIN_DEPR;\nEXPORT FIN_FCST;\nEXPORT FIN_EOQ;\nEXPORT FIN_BKEV;\n")
# 4. the file-level variables of the three pages
rp("LOCAL fyDpRd, fyDpRs, fyDpRl;\n",
   "LOCAL fyDpRd, fyDpRs, fyDpRl;\n"
   "// ---- beta ver06, the forecasting page: the pairs' x and y, the model\n"
   "//      (1 LIN, 2 LOG, 3 EXP, 4 PWR), the pair chosen and the first row\n"
   "//      shown, and which value was typed (1 x, so that y is forecast;\n"
   "//      2 y, so that x is) ----\n"
   "LOCAL fyFcX, fyFcY, fyFcMd, fyFcSel, fyFcTop, fyFcLit;\n"
   "// ---- the x and the y of the forecast, whether the model fits and\n"
   "//      forecasts (1), fits only (2) or neither (0), why not, the fit\n"
   "//      (fyFcFit) and how far the value worked out may be off ----\n"
   "LOCAL fyFcXv, fyFcYv, fyFcOK, fyFcWhy, fyFcF, fyFcEv;\n"
   "// ---- the CORR of each model (2 none, 3 the model cannot be fitted),\n"
   "//      and whether the plot shows every model's curve (1), and the\n"
   "//      bound on each CORR ----\n"
   "LOCAL fyFcAll, fyFcAOn, fyFcAE;\n"
   "// ---- the order-size page: {FIXCO, SALES, CARY%, PRICE, EOQ}, how far\n"
   "//      each may be off (0 typed), the one worked out (1 to 5), and the\n"
   "//      order size tried on the plots ----\n"
   "LOCAL fyEqV, fyEqE, fyEqLit, fyEqQ;\n"
   "// ---- the break-even page: {UNITS, PRICE, COST, FIXED, PROFIT}, how\n"
   "//      far each may be off, the one worked out, whether it could be\n"
   "//      (1), could not (0) or is below 0 (2), and why ----\n"
   "LOCAL fyBeV, fyBeE, fyBeLit, fyBeOK, fyBeWhy;\n")
# 5. the block, before the help from FinanceLab's menu
rp("// ------------------------------------------------------------\n// HELP FROM FINANCELAB'S MENU: one page's help or another's\n",
   "@@BLOCK@@// ------------------------------------------------------------\n// HELP FROM FINANCELAB'S MENU: one page's help or another's\n")
# 6. the help from FinanceLab's menu
rp("  LOCAL haI;\n  haI := 0;\n  CHOOSE(haI, \"Help\", {\"Classic 12C\", \"Bonds\", \"Cash flows\", \"Amortization\", \"Interest rates\", \"Depreciation\"});\n",
   "  LOCAL haI, hbI;\n  haI := 0;\n  CHOOSE(haI, \"Help\", {\"Classic 12C\", \"Bonds\", \"Cash flows\", \"Amortization\", \"Interest rates\", \"Depreciation\",\n"
   "    \"Forecast, EOQ, break-even\"});\n")
rp("  IF haI == 6 THEN fyDpHelp(); END;\n",
   "  IF haI == 6 THEN fyDpHelp(); END;\n"
   "  IF haI == 7 THEN\n"
   "    hbI := 0;\n"
   "    CHOOSE(hbI, \"Help\", {\"Forecasting\", \"Order size (EOQ)\", \"Break-even\"});\n"
   "    fyAfter();\n"
   "    IF hbI == 1 THEN fyFcHelp(); END;\n"
   "    IF hbI == 2 THEN fyEqHelp(); END;\n"
   "    IF hbI == 3 THEN fyBeHelp(); END;\n"
   "  END;\n")
# 7. fyInit: each new page's start
rp("  FIN_BOND := {}; FIN_CFLO := {}; FIN_AMRT := {}; FIN_ICNV := {}; FIN_DEPR := {};\n",
   "  // ---- Forecasting: the 17BII's radio ads (page 126), y for 7 minutes ----\n"
   "  fyFcAOn := 0; fyFcF := {};\n"
   "  fyFcExSet({2, 1, 3, 5, 5, 4}, {1400, 920, 1100, 2265, 2890, 2200}, 1, 1, 7);\n"
   "  // ---- Order size: the 19BII's example (page 261), EOQ worked out ----\n"
   "  fyEqEx();\n"
   "  // ---- Break-even: the 10bII+'s item at 300 (page 110), UNITS worked out ----\n"
   "  fyBeV := {0, 300, 250, 150000, 10000}; fyBeLit := 1;\n"
   "  fyBeCalc();\n"
   "  FIN_BOND := {}; FIN_CFLO := {}; FIN_AMRT := {}; FIN_ICNV := {}; FIN_DEPR := {};\n"
   "  FIN_FCST := {}; FIN_EOQ := {}; FIN_BKEV := {};\n")
# 8. the opening page
rp("  TEXTOUT_P(\"beta ver05\", G1, 244, 14, 1, fyGRAY, 64);", "  TEXTOUT_P(\"beta ver06\", G1, 244, 14, 1, fyGRAY, 64);")
rp("  TEXTOUT_P(\"Six pages, from HP's business calculators:\", G1, 14, 54, 1, fyBLK, 292);\n"
   "  TEXTOUT_P(\"Classic 12C: the five numbers of a loan or savings\", G1, 14, 70, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Bonds: the price and the yield, with their curve\", G1, 14, 83, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Cash flows: NPV and every IRR%, with the NPV curve\", G1, 14, 96, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Amortization: where each payment of a loan goes\", G1, 14, 109, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Interest rates: nominal and effective, with two plots\", G1, 14, 122, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Depreciation: three methods, year by year\", G1, 14, 135, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"On each page, Ent opens its menu, with examples from\", G1, 14, 153, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"HP's own books and help pages, and Esc goes back to\", G1, 14, 166, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"FinanceLab's list of the six pages.\", G1, 14, 179, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"Any key or tap to begin\", G1, 14, 205, 2, fyFOOT, 292);\n",
   "  TEXTOUT_P(\"Nine pages, from HP's business calculators:\", G1, 14, 52, 1, fyBLK, 292);\n"
   "  TEXTOUT_P(\"Classic 12C: the five numbers of a loan or savings\", G1, 14, 66, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Bonds: the price and the yield, with their curve\", G1, 14, 79, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Cash flows: NPV and every IRR%, with the NPV curve\", G1, 14, 92, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Amortization: where each payment of a loan goes\", G1, 14, 105, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Interest rates: nominal and effective, with two plots\", G1, 14, 118, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Depreciation: three methods, year by year\", G1, 14, 131, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Forecasting: a line or a curve through pairs of numbers\", G1, 14, 144, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Order size (EOQ) and break-even, each with its plot\", G1, 14, 157, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"On each page, Ent opens its menu, with examples from\", G1, 14, 173, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"HP's own books and help pages, and Esc goes back to\", G1, 14, 186, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"FinanceLab's list; Esc there ends FinanceLab.\", G1, 14, 199, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"Any key or tap to begin\", G1, 14, 214, 2, fyFOOT, 292);\n")
# 9. FinanceLab's menu and the line it returns
rp("// MAIN: FinanceLab's menu of six pages\n", "// MAIN: FinanceLab's menu of nine pages\n")
rp("    CHOOSE(mnI, \"FinanceLab\", {\"Classic 12C (money over time)\", \"Bonds: price and yield\", \"Cash flows: NPV and IRR%\",\n"
   "      \"Amortization of a loan\", \"Interest rates: NOM% and EFF%\", \"Depreciation: DB, SOYD, SL\", \"Help\", \"Quit\"});\n",
   "    CHOOSE(mnI, \"FinanceLab: Cancel or Esc quits\", {\"Classic 12C (money over time)\", \"Bonds: price and yield\",\n"
   "      \"Cash flows: NPV and IRR%\", \"Amortization of a loan\", \"Interest rates: NOM% and EFF%\", \"Depreciation: DB, SOYD, SL\",\n"
   "      \"Forecast, EOQ, break-even\", \"Help\"});\n")
rp("    IF mnI == 7 THEN fyHelpAll(); END;\n    IF mnI == 0 OR mnI == 8 THEN mnGo := 0; END;\n",
   "    IF mnI == 7 THEN fyMore(); END;\n    IF mnI == 8 THEN fyHelpAll(); END;\n    IF mnI == 0 THEN mnGo := 0; END;\n")
rp("  // numbers are in FIN_VALS, FIN_BOND, FIN_CFLO, FIN_AMRT, FIN_ICNV and\n  // FIN_DEPR, which the line calls the FIN_ lists.\n"
   "  fyVals(); fyBdVals(); fyCfVals(); fyIcVals(); fyDpVals();\n",
   "  // numbers are in FIN_VALS, FIN_BOND, FIN_CFLO, FIN_AMRT, FIN_ICNV,\n  // FIN_DEPR, FIN_FCST, FIN_EOQ and FIN_BKEV, which the line calls the\n  // FIN_ lists.\n"
   "  fyVals(); fyBdVals(); fyCfVals(); fyIcVals(); fyDpVals(); fyFcVals(); fyEqVals(); fyBeVals();\n")
rp("\"; see the six FIN_ lists in Home\";\n", "\"; see the nine FIN_ lists in Home\";\n")
# 10. the plots' grid: fewer ticks across when their labels are too wide for the room between them
rp("  LOCAL grQ;\n  grSy := fyNice(grYb - grYa, 5);\n", "  LOCAL grQ, grN;\n  grSy := fyNice(grYb - grYa, 5);\n")
rp("  grSx := fyNice(grXb - grXa, 6);\n  FOR grV FROM CEILING(grXa / grSx) TO FLOOR(grXb / grSx) DO\n    grP := ROUND(fyGx(grV * grSx), 0);\n",
   "  // ---- beta ver06: fewer ticks across while their widest label is\n"
   "  //      too wide for the room between two of them (the forecasting\n"
   "  //      plot's x can run from -999,999,999 to 999,999,999) ----\n"
   "  grN := 6;\n"
   "  REPEAT\n"
   "    grSx := fyNice(grXb - grXa, grN);\n"
   "    grW := 0;\n"
   "    FOR grV FROM CEILING(grXa / grSx) TO FLOOR(grXb / grSx) DO\n"
   "      grW := MAX(grW, fyTW(fyAxT(grV * grSx, grSx)));\n"
   "    END;\n"
   "    grN := grN - 1;\n"
   "  UNTIL grN < 1 OR grSx / (grXb - grXa) * (312 - fyGeo(1)) >= grW + 8;\n"
   "  FOR grV FROM CEILING(grXa / grSx) TO FLOOR(grXb / grSx) DO\n    grP := ROUND(fyGx(grV * grSx), 0);\n")
json.dump(R, open(os.path.join(HERE, 'financelab_ver06_replacements.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(R), 'replacements written')
