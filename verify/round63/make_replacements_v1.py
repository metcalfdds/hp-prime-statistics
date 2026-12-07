# -*- coding: utf-8 -*-
"""make_replacements_v1.py -- writes financelab_ver05_replacements.json, the exact replacements that
make_financelab_ver05.py applies to FinanceLab beta ver04 (round 62).  Run once; the JSON is the record."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = []
def rp(old, new): R.append([old, new])

# 1. the label and what the file holds
rp("// FINANCELAB - beta ver04\n// Beyond the Iconic 12C: Doing Business with the Prime (Roger's\n//   title for the book's section, 6 Dec 2026), on four pages.",
   "// FINANCELAB - beta ver05\n// Beyond the Iconic 12C: Doing Business with the Prime (Roger's\n//   title for the book's section, 6 Dec 2026), on six pages.")
rp("//   flows and Amortization do what the BOND, CFLO and AMRT menus\n//   of HP's 17BII and 19BII calculators do, each with a plot.\n",
   "//   flows and Amortization do what the BOND, CFLO and AMRT menus\n//   of HP's 17BII and 19BII calculators do, each with a plot, and\n"
   "//   Interest rates and Depreciation what their ICNV and DEPRC menus\n//   do, with plots of their own.\n")
rp("verify_FinanceLab_beta_ver04.py checks every", "verify_FinanceLab_beta_ver05.py checks every")
rp("//   then each IRR% found}, and FIN_AMRT {first payment, last payment,\n//   interest, principal, balance} of the amortization bar chosen.\n",
   "//   then each IRR% found}, FIN_AMRT {first payment, last payment,\n//   interest, principal, balance} of the amortization bar chosen,\n"
   "//   FIN_ICNV {NOM%, EFF%, P (0 at every instant)} and FIN_DEPR {YR#,\n//   DB, SOYD, SL, then the RDV after that year by DB, SOYD and SL}.\n")
# 2. the beta ver05 paragraph
rp("//   was typed in a form of three fields, which wrote the year as\n//   \"2,020\" with the book's digit grouping.\n// ============================================================\n",
   "//   was typed in a form of three fields, which wrote the year as\n//   \"2,020\" with the book's digit grouping.\n//\n"
   "// beta ver05 (6 Dec 2026): round 63, the next two pages of Roger's\n"
   "//   13:58 request, each from the menus of the HP 17BII and 19BII:\n"
   "//   - Interest rates (ICNV): the nominal rate a year (NOM%) and the\n"
   "//     effective rate (EFF%), compounded P times a year (PER) or at\n"
   "//     every instant (CONT), either one worked out from the other;\n"
   "//     a curve of EFF% against P from 1 to 10,000, which levels off at\n"
   "//     the rate at every instant, and 100 growing over a year, in steps\n"
   "//     beside the smooth curve and the line of simple interest.\n"
   "//   - Depreciation (DEPRC): declining balance (DB), the sum of the\n"
   "//     years' digits (SOYD) and straight line (SL), year by year, each\n"
   "//     remaining value rounded to the cent as the 17BII rounds it, with\n"
   "//     a plot of the book value, or of each year's amount as bars.\n"
   "//   FinanceLab's menu lists the six pages; Help is now its item 7 and\n"
   "//   Quit item 8 (they were 5 and 6).\n"
   "// ============================================================\n")
# 3. the lists in Home
rp("EXPORT FIN_AMRT;\n", "EXPORT FIN_AMRT;\nEXPORT FIN_ICNV;\nEXPORT FIN_DEPR;\n")
# 4. the file-level variables of the two pages
rp("LOCAL fyAmOK, fyAmPv, fyAmPm, fyAmWhy;\n",
   "LOCAL fyAmOK, fyAmPv, fyAmPm, fyAmWhy;\n"
   "// ---- beta ver05, the rate page: P (times a year), whether at every\n"
   "//      instant (1) or not (0), NOM% and EFF% (% a year), the row typed\n"
   "//      (2 NOM%, 3 EFF%; the other one is worked out), and how far the\n"
   "//      one worked out may be off ----\n"
   "LOCAL fyIcP, fyIcCo, fyIcN, fyIcE, fyIcLit, fyIcEr;\n"
   "// ---- the depreciation page: BASIS and SALV (money), LIFE (years),\n"
   "//      FACT% (whole), the year shown, the plot's kind (0 lines, 1\n"
   "//      bars), and the RDV after each year from 0 to LIFE, in cents, by\n"
   "//      DB, SOYD and SL ----\n"
   "LOCAL fyDpB, fyDpS, fyDpL, fyDpF, fyDpY, fyDpBar;\n"
   "LOCAL fyDpRd, fyDpRs, fyDpRl;\n")
# 5. the block, before the help from FinanceLab's menu
rp("// ------------------------------------------------------------\n// HELP FROM FINANCELAB'S MENU: one page's help or another's\n",
   "@@BLOCK@@// ------------------------------------------------------------\n// HELP FROM FINANCELAB'S MENU: one page's help or another's\n")
# 6. the help from FinanceLab's menu
rp("  CHOOSE(haI, \"Help\", {\"Classic 12C\", \"Bonds\", \"Cash flows\", \"Amortization\"});\n",
   "  CHOOSE(haI, \"Help\", {\"Classic 12C\", \"Bonds\", \"Cash flows\", \"Amortization\", \"Interest rates\", \"Depreciation\"});\n")
rp("  IF haI == 4 THEN fyAmHelp(); END;\n", "  IF haI == 4 THEN fyAmHelp(); END;\n  IF haI == 5 THEN fyIcHelp(); END;\n  IF haI == 6 THEN fyDpHelp(); END;\n")
# 7. fyInit: each new page's start
rp("  FIN_BOND := {}; FIN_CFLO := {}; FIN_AMRT := {};\n",
   "  // ---- Interest rates: the 17BII's first bank (page 76) ----\n"
   "  fyIcP := 4; fyIcN := 6.7; fyIcE := 0; fyIcCo := 0; fyIcLit := 2; fyIcEr := 0;\n"
   "  fyIcCalc();\n"
   "  // ---- Depreciation: the 12C's machine (page 84), year 1 ----\n"
   "  fyDpBar := 0;\n"
   "  fyDpExSet(10000, 500, 5, 200, 1);\n"
   "  FIN_BOND := {}; FIN_CFLO := {}; FIN_AMRT := {}; FIN_ICNV := {}; FIN_DEPR := {};\n")
# 8. the opening page
rp("  TEXTOUT_P(\"beta ver04\", G1, 244, 14, 1, fyGRAY, 64);", "  TEXTOUT_P(\"beta ver05\", G1, 244, 14, 1, fyGRAY, 64);")
rp("  TEXTOUT_P(\"Four pages, from HP's business calculators:\", G1, 14, 54, 1, fyBLK, 292);\n",
   "  TEXTOUT_P(\"Six pages, from HP's business calculators:\", G1, 14, 54, 1, fyBLK, 292);\n")
rp("  TEXTOUT_P(\"Amortization: where each payment of a loan goes\", G1, 14, 109, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"On each page, Ent opens its menu, with examples from\", G1, 14, 127, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"HP's own books and help pages, and Esc goes back to\", G1, 14, 140, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"FinanceLab's list of the four pages.\", G1, 14, 153, 1, fyGRN, 292);\n",
   "  TEXTOUT_P(\"Amortization: where each payment of a loan goes\", G1, 14, 109, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Interest rates: nominal and effective, with two plots\", G1, 14, 122, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"Depreciation: three methods, year by year\", G1, 14, 135, 1, fyBLUE, 292);\n"
   "  TEXTOUT_P(\"On each page, Ent opens its menu, with examples from\", G1, 14, 153, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"HP's own books and help pages, and Esc goes back to\", G1, 14, 166, 1, fyGRN, 292);\n"
   "  TEXTOUT_P(\"FinanceLab's list of the six pages.\", G1, 14, 179, 1, fyGRN, 292);\n")
# 9. FinanceLab's menu and the line it returns
rp("// MAIN: FinanceLab's menu of four pages\n", "// MAIN: FinanceLab's menu of six pages\n")
rp("    CHOOSE(mnI, \"FinanceLab\", {\"Classic 12C (money over time)\", \"Bonds: price and yield\", \"Cash flows: NPV and IRR%\",\n"
   "      \"Amortization of a loan\", \"Help\", \"Quit\"});\n",
   "    CHOOSE(mnI, \"FinanceLab\", {\"Classic 12C (money over time)\", \"Bonds: price and yield\", \"Cash flows: NPV and IRR%\",\n"
   "      \"Amortization of a loan\", \"Interest rates: NOM% and EFF%\", \"Depreciation: DB, SOYD, SL\", \"Help\", \"Quit\"});\n")
rp("    IF mnI == 5 THEN fyHelpAll(); END;\n    IF mnI == 0 OR mnI == 6 THEN mnGo := 0; END;\n",
   "    IF mnI == 5 THEN fyIcnv(); END;\n    IF mnI == 6 THEN fyDeprc(); END;\n    IF mnI == 7 THEN fyHelpAll(); END;\n"
   "    IF mnI == 0 OR mnI == 8 THEN mnGo := 0; END;\n")
rp("  // numbers are in FIN_VALS, FIN_BOND, FIN_CFLO and FIN_AMRT.\n  fyVals(); fyBdVals(); fyCfVals();\n"
   "  mnS := \"FinanceLab: \" + IFTE(DIM(fyLast) > 0, \"last answer, \" + fyLast, \"no answer worked out\") + \"; see FIN_VALS, FIN_BOND, FIN_CFLO and FIN_AMRT\";\n",
   "  // numbers are in FIN_VALS, FIN_BOND, FIN_CFLO, FIN_AMRT, FIN_ICNV and\n  // FIN_DEPR, which the line calls the FIN_ lists.\n"
   "  fyVals(); fyBdVals(); fyCfVals(); fyIcVals(); fyDpVals();\n"
   "  mnS := \"FinanceLab: \" + IFTE(DIM(fyLast) > 0, \"last answer, \" + fyLast, \"no answer worked out\") + \"; see the six FIN_ lists in Home\";\n")
json.dump(R, open(os.path.join(HERE, 'financelab_ver05_replacements.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(R), 'replacements written')
